---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Campionamento delle immagini, pixel e risoluzione
Slide: [[03-images-1.pdf#page=17|slide 17]] → [[03-images-1.pdf#page=26|slide 26]] · [[00 Indice Images 1|↑ Indice]]

> [!tip] Ripasso 1D
> Campionare = moltiplicare per un treno di impulsi → in frequenza **repliche** dello spettro a distanza $f_S$. Nessuna perdita se $f_S\ge 2W$ (Nyquist), altrimenti **aliasing**. Vedi [[02 Campionamento, Nyquist e aliasing]].

## Passiamo al digitale ([[03-images-1.pdf#page=17|slide 17]])
Anche le immagini, per essere elaborate al computer, vanno convertite in forma binaria con la conversione **A/D**: di nuovo **campionamento → quantizzazione → codifica**, in sequenza. Vediamo cosa cambia per le immagini.

## Campionamento delle immagini ([[03-images-1.pdf#page=18|slide 18]])
Le immagini sono **teoricamente illimitate in risoluzione**: puoi zoomare all'infinito e trovare ogni volta nuovi dettagli. Quindi la "banda" della scena reale non è limitata a priori.

## Come si determina la frequenza di Nyquist? ([[03-images-1.pdf#page=19|slide 19]])
- La **frequenza massima** in un'immagine acquisita **non è una proprietà dell'immagine**, ma è **imposta dal sistema di acquisizione**: le fotocamere agiscono da **filtri passa-basso** (ottica + sensore).
- Si ricava la frequenza di Nyquist facendo la **FT dell'immagine catturata** (ancora a spazio continuo).
- In 2D otteniamo **due frequenze di taglio**, orizzontale e verticale: $(f_{x\max},\,f_{y\max})$.
- Per evitare l'aliasing, Nyquist va applicato a **entrambe**:
$$
\boxed{\,f_{sx}\ge 2f_{x\max}\qquad;\qquad f_{sy}\ge 2f_{y\max}\,}
$$

> [!warning] NB (slide 19)
> In teoria si potrebbero usare frequenze di campionamento **diverse** nelle due direzioni, ma tipicamente si usa la **stessa** (la **maggiore** delle due) per ottenere una **griglia quadrata** (pixel quadrati).

## Spettro dell'immagine campionata ([[03-images-1.pdf#page=20|slide 20]])
Il campionamento ideale genera **repliche dello spettro in entrambe le direzioni** di frequenza: lo spettro originale (supporto entro $\pm f_{x\max}$, $\pm f_{y\max}$) viene ricopiato su una **griglia** di centri $(k\,f_{sx},\ l\,f_{sy})$.
Se Nyquist è rispettato, le repliche **non si sovrappongono**.

## Sottocampionamento e aliasing ([[03-images-1.pdf#page=21|slide 21]], [[03-images-1.pdf#page=22|slide 22]])
Se la frequenza di campionamento è troppo bassa (**under-sampling**) le repliche si sovrappongono → **aliasing**.

**Effetto visivo** (slide 22): l'immagine sottocampionata sotto Nyquist mostra **pattern spuri** (es. frange/moiré, scalettature) che nella scena non c'erano.

> [!warning] NB (slide 22)
> Per evitare l'aliasing quando si **sottocampiona** un'immagine (es. per ridurne le dimensioni) serve un **pre-filtraggio** passa-basso: prima si eliminano le frequenze che la nuova griglia non può rappresentare, poi si scartano i pixel.

> [!example] Esempio tipico (non nelle slide)
> Una camicia a righe sottili fotografata o ridimensionata male mostra un **effetto moiré**: righe larghe e curve che non esistono. È l'equivalente visivo della ruota che gira al contrario.

## Pixel ([[03-images-1.pdf#page=23|slide 23]])
Dopo il campionamento l'immagine diventa una **collezione discreta 2D di campioni** su una griglia ordinata: una **matrice $N\times M$**.
- Ogni campione si chiama **pixel**, da **PICture ELement**.
- Normalmente **non vediamo i pixel** perché sono molto vicini: l'**occhio umano agisce da filtro passa-basso** e li "fonde". Se però si zooma, i pixel diventano visibili.

## Aspect ratio ([[03-images-1.pdf#page=24|slide 24]])
L'**aspect ratio** è il rapporto tra dimensione **orizzontale** e **verticale** dell'immagine ($X:Y$).

| Aspect ratio | Uso |
|---|---|
| **4:3** | vecchi televisori (SDTV, VGA) |
| **16:9** | TV più recenti (HDTV, widescreen) |
| **1.85:1** o **2.39:1** | cinema |

Aspect ratio più ampi danno un'esperienza più **"immersiva"**.

## Dimensione vs risoluzione ([[03-images-1.pdf#page=25|slide 25]])
Confusione frequente:

| | Cosa misura | Esempio |
|---|---|---|
| **Size** (dimensione) | **numero di pixel** (righe × colonne) | una fotocamera da 4 Mpixel produce immagini $2592\times1520$ (16:9) = **3 939 840 pixel** |
| **Resolution** (risoluzione) | **pixel per unità di spazio** | in **DPI** (*dots per inch*) |

- Se la stessa area viene acquisita con un sensore con **più pixel**, anche la risoluzione **aumenta**.
- La risoluzione va scelta **in base all'applicazione**:
  - **rilevare un oggetto**: serve una risoluzione che garantisca un **numero minimo di punti** sull'oggetto;
  - **stampare**: serve una risoluzione che impedisca di percepire i singoli pixel (**pixelation**).

> [!example] Calcolo (non nelle slide)
> Stampare una foto $2592\times1520$ a 300 DPI → $2592/300\approx 8.6$ pollici ≈ **22 cm** di larghezza. Stamparla a 1 m di larghezza porterebbe a ~66 DPI: pixel visibili.

## Dimensione vs qualità ([[03-images-1.pdf#page=26|slide 26]])
Altra confusione: **tanti pixel ≠ alta qualità**. Avere **troppo pochi** pixel per l'applicazione peggiora la qualità, ma averne tanti **non la garantisce**. Altri fattori determinanti:
- **Componenti ottiche**: qualità e dimensione di lenti e meccanica → **sfocatura** (*blurring*), **distorsione**;
- **Sensore**: qualità e dimensione del CCD/CMOS → effetto **passa-basso**, **rumore**.

> [!info] Collegamento con Nyquist
> Se l'ottica ha una PSF larga (passa-basso forte), $f_{\max}$ è bassa: aumentare i pixel oltre $2f_{\max}$ **non aggiunge informazione**, campiona solo più finemente un'immagine già sfocata.

## Autoverifica
> [!question]- Da cosa dipende la frequenza massima di un'immagine acquisita?
> Non dall'immagine (la scena ha dettagli a ogni scala) ma dal sistema di acquisizione, che si comporta da passa-basso. La si ricava dalla FT dell'immagine continua acquisita.

> [!question]- Come si applica Nyquist in 2D?
> Separatamente sulle due direzioni: $f_{sx}\ge2f_{x\max}$, $f_{sy}\ge2f_{y\max}$. In pratica si usa la stessa frequenza (la maggiore) per avere una griglia quadrata.

> [!question]- Cosa succede allo spettro campionando un'immagine? E se si sottocampiona?
> Si ottengono repliche su una griglia 2D di passo $(f_{sx},f_{sy})$. Sotto Nyquist si sovrappongono → aliasing (pattern spuri, moiré). Per evitarlo nel sottocampionamento bisogna pre-filtrare passa-basso.

> [!question]- Perché non vediamo i pixel?
> Sono molto vicini e l'occhio umano agisce da passa-basso, mescolandoli.

> [!question]- Differenza tra size e resolution di un'immagine? Più pixel significa più qualità?
> Size = numero di pixel (righe × colonne); resolution = pixel per unità di spazio (DPI). Più pixel non implica qualità: contano anche ottica (blur, distorsione) e sensore (passa-basso, rumore).
