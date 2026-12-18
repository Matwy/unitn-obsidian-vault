"use strict";

// Plugin locale (non pubblicato nella community).
// Aggiunge "Traduci" al menu del tasto destro quando c'è del testo selezionato
// (note in modifica, PDF, vista di lettura) e mostra la traduzione in un piccolo popup.

const {
	Plugin,
	PluginSettingTab,
	Setting,
	Menu,
	Notice,
	MarkdownView,
	requestUrl,
	setIcon,
} = require("obsidian");

const DEFAULT_SETTINGS = {
	targetLang: "it", // lingua in cui tradurre
	fallbackLang: "en", // usata se il testo è già nella lingua di destinazione
	maxLength: 2000, // caratteri massimi tradotti
};

const LANGS = {
	it: "Italiano",
	en: "English",
	fr: "Français",
	de: "Deutsch",
	es: "Español",
	pt: "Português",
	nl: "Nederlands",
	ru: "Русский",
	zh: "中文",
	ja: "日本語",
	ko: "한국어",
	ar: "العربية",
};

// ---------- Provider di traduzione (nessuna API key richiesta) ----------

function postForm(url, text) {
	return requestUrl({
		url,
		method: "POST",
		contentType: "application/x-www-form-urlencoded;charset=UTF-8",
		body: "q=" + encodeURIComponent(text),
	});
}

// Endpoint usato dall'estensione Google Dictionary: risposta [["traduzione","lingua"]]
async function googleDict(text, target) {
	const url = `https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl=${encodeURIComponent(target)}`;
	const data = (await postForm(url, text)).json;
	if (!Array.isArray(data) || data.length === 0) return null;
	if (Array.isArray(data[0])) {
		return { text: data.map((x) => x[0]).join(""), from: data[0][1] };
	}
	return { text: data.join(""), from: "?" };
}

// Endpoint "gtx": risposta [[["trad","orig",...],...], null, "lingua", ...]
async function googleGtx(text, target) {
	const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=${encodeURIComponent(target)}&dt=t`;
	const data = (await postForm(url, text)).json;
	if (!Array.isArray(data) || !Array.isArray(data[0])) return null;
	return { text: data[0].map((chunk) => chunk[0]).join(""), from: data[2] };
}

// MyMemory: max ~500 caratteri per richiesta
async function myMemory(text, target) {
	const url =
		"https://api.mymemory.translated.net/get" +
		`?q=${encodeURIComponent(text.slice(0, 500))}&langpair=Autodetect|${encodeURIComponent(target)}`;
	const data = (await requestUrl({ url })).json;
	if (!data || data.responseStatus !== 200) return null;
	return { text: data.responseData.translatedText, from: data.responseData.detectedLanguage };
}

const PROVIDERS = [googleDict, googleGtx, myMemory];

// ---------- Utilità ----------

// pdf.js spezza ogni riga della slide: ricuci le frasi
function cleanPdfText(text) {
	return text
		.replace(/(\w)-\s*\n\s*(\w)/g, "$1$2") // sillabazione a fine riga
		.replace(/\s*\n\s*/g, " ")
		.replace(/[ \t]{2,}/g, " ")
		.trim();
}

function rectFromSelection(sel) {
	if (!sel || sel.rangeCount === 0) return null;
	const r = sel.getRangeAt(0).getBoundingClientRect();
	return r.width || r.height ? r : null;
}

function rectFromPoint(x, y) {
	return { left: x, right: x, top: y, bottom: y };
}

function editorSelectionRect(editor) {
	try {
		const cm = editor.cm;
		const from = cm.coordsAtPos(editor.posToOffset(editor.getCursor("from")));
		const to = cm.coordsAtPos(editor.posToOffset(editor.getCursor("to")));
		if (!from || !to) return null;
		return {
			left: Math.min(from.left, to.left),
			right: Math.max(from.right, to.right),
			top: Math.min(from.top, to.top),
			bottom: Math.max(from.bottom, to.bottom),
		};
	} catch (e) {
		return null;
	}
}

const MENU_TITLE = "Traduci";
const MENU_ICON = "languages";

// ---------- Plugin ----------

class UnitnSelectionTranslatePlugin extends Plugin {
	async onload() {
		this.cache = new Map();
		this.popup = null;
		this.requestId = 0;
		await this.loadSettings();

		this.addSettingTab(new UnitnSelectionTranslateSettingTab(this.app, this));

		// 1) Note in modifica: evento ufficiale del menu dell'editor
		this.registerEvent(
			this.app.workspace.on("editor-menu", (menu, editor) => {
				const text = editor.getSelection().trim();
				if (!text) return;
				menu.addItem((item) =>
					item
						.setSection("selection")
						.setTitle(MENU_TITLE)
						.setIcon(MENU_ICON)
						.onClick(() => this.showTranslation(text, editorSelectionRect(editor)))
				);
			})
		);

		// 2) PDF e vista di lettura: Obsidian non espone un evento per questi menu,
		//    quindi aggiungiamo la voce subito prima che il menu venga mostrato.
		this.patchContextMenus();

		// Comando (assegnabile a un hotkey) come alternativa al tasto destro
		this.addCommand({
			id: "translate-selection",
			name: "Traduci selezione",
			callback: () => this.translateFromCommand(),
		});

		// Chiusura del popup
		this.registerDomEvent(document, "mousedown", (evt) => {
			if (this.popup && !this.popup.contains(evt.target)) this.hidePopup();
		}, { capture: true });
		this.registerDomEvent(document, "keydown", (evt) => {
			if (evt.key === "Escape" && this.popup) this.hidePopup();
		});
		this.registerDomEvent(window, "resize", () => this.hidePopup());
	}

	onunload() {
		this.hidePopup();
	}

	patchContextMenus() {
		const plugin = this;
		const proto = Menu.prototype;
		const original = proto.showAtMouseEvent;

		const patched = function (evt) {
			try {
				plugin.addItemForDomSelection(this, evt);
			} catch (e) {
				console.error("Traduci selezione (locale):", e);
			}
			return original.apply(this, arguments);
		};
		proto.showAtMouseEvent = patched;

		this.register(() => {
			// ripristina solo se nessun altro plugin ha sovrascritto dopo di noi
			if (proto.showAtMouseEvent === patched) proto.showAtMouseEvent = original;
		});
	}

	addItemForDomSelection(menu, evt) {
		if (!evt || evt.type !== "contextmenu") return;
		const target = evt.target;
		if (!target || typeof target.closest !== "function") return;
		// l'editor è già gestito da "editor-menu"
		if (target.closest(".cm-editor")) return;
		if (menu._utsTranslateAdded) return;

		const win = evt.view || window;
		const sel = win.getSelection();
		let text = sel ? sel.toString() : "";
		if (!text.trim()) return;

		const inPdf = !!target.closest(".pdf-viewer-container, .pdf-container, .textLayer");
		text = inPdf ? cleanPdfText(text) : text.trim();
		const rect = rectFromSelection(sel) || rectFromPoint(evt.clientX, evt.clientY);

		menu._utsTranslateAdded = true;
		menu.addItem((item) =>
			item
				.setSection("selection")
				.setTitle(MENU_TITLE)
				.setIcon(MENU_ICON)
				.onClick(() => this.showTranslation(text, rect))
		);
	}

	translateFromCommand() {
		// prima l'editor (funziona anche con la visual mode di Vim)
		const view = this.app.workspace.getActiveViewOfType(MarkdownView);
		if (view && view.getMode() === "source") {
			const text = view.editor.getSelection().trim();
			if (text) return this.showTranslation(text, editorSelectionRect(view.editor));
		}
		// poi qualsiasi selezione nel DOM (PDF, vista di lettura)
		const sel = window.getSelection();
		let text = sel ? sel.toString() : "";
		if (!text.trim()) {
			new Notice("Nessun testo selezionato");
			return;
		}
		const anchor = sel.anchorNode && (sel.anchorNode.closest ? sel.anchorNode : sel.anchorNode.parentElement);
		const inPdf = !!(anchor && anchor.closest(".textLayer, .pdf-viewer-container"));
		text = inPdf ? cleanPdfText(text) : text.trim();
		const rect = rectFromSelection(sel) || rectFromPoint(window.innerWidth / 2, window.innerHeight / 3);
		this.showTranslation(text, rect);
	}

	async showTranslation(text, rect) {
		if (!text) return;
		if (text.length > this.settings.maxLength) text = text.slice(0, this.settings.maxLength);
		if (!rect) rect = rectFromPoint(window.innerWidth / 2, window.innerHeight / 3);

		const body = this.showPopup(rect, text);
		const id = ++this.requestId;
		body.setText("Traduzione…");
		body.addClass("uts-loading");

		try {
			const result = await this.translate(text);
			if (id !== this.requestId || !this.popup) return; // richiesta superata
			body.removeClass("uts-loading");
			body.setText(result.text);
			this.popupLangEl.setText(`${result.from.toUpperCase()} → ${result.to.toUpperCase()}`);
			this.popupResult = result.text;
		} catch (e) {
			if (id !== this.requestId || !this.popup) return;
			console.error("Traduci selezione (locale):", e);
			body.removeClass("uts-loading");
			body.addClass("uts-error");
			body.setText("Errore di traduzione (sei offline?)");
		}
	}

	async translate(text) {
		const target = this.settings.targetLang;
		let res = await this.fetchTranslation(text, target);
		// Se il testo è già nella lingua di destinazione, traduci nella lingua alternativa
		if (res.from === target && this.settings.fallbackLang && this.settings.fallbackLang !== target) {
			res = await this.fetchTranslation(text, this.settings.fallbackLang);
		}
		return res;
	}

	async fetchTranslation(text, target) {
		const key = `${target}\u0000${text}`;
		if (this.cache.has(key)) return this.cache.get(key);

		// Prova più provider gratuiti in ordine, finché uno risponde
		let lastError = null;
		for (const provider of PROVIDERS) {
			try {
				const out = await provider(text, target);
				if (out && out.text) {
					const result = {
						text: out.text,
						from: String(out.from || "?").toLowerCase().split("-")[0],
						to: target,
					};
					if (this.cache.size > 300) this.cache.clear();
					this.cache.set(key, result);
					return result;
				}
			} catch (e) {
				lastError = e;
			}
		}
		throw lastError || new Error("Nessun provider di traduzione disponibile");
	}

	showPopup(rect, original) {
		this.hidePopup();

		const popup = document.body.createDiv({ cls: "uts-popup" });
		const header = popup.createDiv({ cls: "uts-header" });
		this.popupLangEl = header.createSpan({ cls: "uts-lang", text: "…" });
		const actions = header.createDiv({ cls: "uts-actions" });

		const copyBtn = actions.createEl("button", { cls: "uts-btn clickable-icon", attr: { "aria-label": "Copia traduzione" } });
		setIcon(copyBtn, "copy");
		copyBtn.addEventListener("click", async () => {
			if (!this.popupResult) return;
			await navigator.clipboard.writeText(this.popupResult);
			new Notice("Traduzione copiata");
		});

		const closeBtn = actions.createEl("button", { cls: "uts-btn clickable-icon", attr: { "aria-label": "Chiudi" } });
		setIcon(closeBtn, "x");
		closeBtn.addEventListener("click", () => this.hidePopup());

		const body = popup.createDiv({ cls: "uts-body" });
		popup.setAttr("title", original.length > 300 ? original.slice(0, 300) + "…" : original);

		this.popup = popup;
		this.popupResult = null;
		this.positionPopup(rect);
		// riposiziona quando il contenuto cambia dimensione
		this.resizeObserver = new ResizeObserver(() => this.positionPopup(rect));
		this.resizeObserver.observe(popup);
		return body;
	}

	positionPopup(rect) {
		const popup = this.popup;
		if (!popup) return;
		const margin = 8;
		const w = popup.offsetWidth;
		const h = popup.offsetHeight;
		const vw = window.innerWidth;
		const vh = window.innerHeight;

		let left = (rect.left + rect.right) / 2 - w / 2;
		left = Math.max(margin, Math.min(left, vw - w - margin));

		let top = rect.bottom + margin; // sotto la selezione
		if (top + h > vh - margin) top = rect.top - h - margin; // altrimenti sopra
		top = Math.max(margin, top);

		popup.style.left = `${left}px`;
		popup.style.top = `${top}px`;
	}

	hidePopup() {
		this.requestId++;
		if (this.resizeObserver) {
			this.resizeObserver.disconnect();
			this.resizeObserver = null;
		}
		if (this.popup) {
			this.popup.remove();
			this.popup = null;
		}
	}

	async loadSettings() {
		this.settings = Object.assign({}, DEFAULT_SETTINGS, await this.loadData());
	}

	async saveSettings() {
		await this.saveData(this.settings);
		this.cache.clear();
	}
}

class UnitnSelectionTranslateSettingTab extends PluginSettingTab {
	constructor(app, plugin) {
		super(app, plugin);
		this.plugin = plugin;
	}

	display() {
		const { containerEl } = this;
		containerEl.empty();
		const s = this.plugin.settings;
		const save = () => this.plugin.saveSettings();

		new Setting(containerEl)
			.setName("Lingua di destinazione")
			.setDesc("Il testo selezionato viene tradotto in questa lingua.")
			.addDropdown((d) => d.addOptions(LANGS).setValue(s.targetLang).onChange(async (v) => { s.targetLang = v; await save(); }));

		new Setting(containerEl)
			.setName("Lingua alternativa")
			.setDesc("Se il testo è già nella lingua di destinazione, viene tradotto in questa.")
			.addDropdown((d) => d.addOptions(LANGS).setValue(s.fallbackLang).onChange(async (v) => { s.fallbackLang = v; await save(); }));

		new Setting(containerEl)
			.setName("Lunghezza massima")
			.setDesc("Numero massimo di caratteri tradotti.")
			.addText((t) =>
				t.setValue(String(s.maxLength)).onChange(async (v) => {
					const n = parseInt(v, 10);
					if (n > 0) { s.maxLength = n; await save(); }
				})
			);
	}
}

module.exports = UnitnSelectionTranslatePlugin;
