---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Segnale video: analogico e digitale
Slide: [[06-video-1.pdf#page=2|slide 2]] → [[06-video-1.pdf#page=13|slide 13]] · [[00 Indice Video 1|↑ Indice]]

## Cosa vedremo ([[06-video-1.pdf#page=2|slide 2]])
- Cos'è un segnale video
- Video **analogico** vs **digitale**
- **Motion analysis**
- **Optical flow**
- **Block-based motion estimation**
- **Global motion estimation**

## Segnale video ([[06-video-1.pdf#page=4|slide 4]])
- Il video è un segnale **multidimensionale** con variabili di **spazio e tempo**: $I(x,y,t)$.
- È un'**immagine che varia nel tempo** (*moving pictures*, contrapposte alle *still pictures*).
- In pratica è una **sequenza di immagini fisse** catturate a intervalli **brevi e regolari**.
- Ogni immagine della sequenza si chiama **frame** e si può elaborare con tutte le tecniche viste per le immagini statiche.
- Però il video ha **caratteristiche proprie** da sfruttare con tecniche **dedicate**.

## Analogico vs digitale ([[06-video-1.pdf#page=5|slide 5]])
- Come le immagini, il video può essere **analogico** o **digitale**. Esempi di analogico: vecchi standard TV **PAL** e **NTSC**.
- Anche nel caso analogico **non** si ha un continuo di immagini nel tempo: bisogna **campionare lungo il tempo**. L'immagine al tempo $t_i$ è il **video frame**.
- Servono abbastanza **frame al secondo (FPS)** perché l'occhio non percepisca la discontinuità del movimento (**flickering**).

## Video analogico: scansione raster ([[06-video-1.pdf#page=6|slide 6]])
- Il video analogico è in realtà un **segnale 1D**, ottenuto **scansionando** un'immagine 2D variabile nel tempo lungo una traiettoria.
- **Scansione raster**: da sinistra a destra (orizzontale, $x$), dall'alto in basso (verticale, $y$); finito un frame si riparte dall'angolo in alto a sinistra.
- Il segnale è **continuo solo lungo $x$**: sia il **numero di righe** sia la **frequenza di frame** sono **discreti**.

## Interlacciamento ([[06-video-1.pdf#page=7|slide 7]] → [[06-video-1.pdf#page=8|slide 8]])
- Serve a **limitare il frame rate** senza artefatti percettivamente fastidiosi.
- Si trasmettono **alternativamente** le righe **dispari** e quelle **pari**: ogni metà è un **semiquadro** (*field*).
- Il frame rate è **virtualmente raddoppiato**: 50 field/s richiedono la **stessa banda** di 25 frame interi/s.

**Effetto collaterale**: il contenuto può cambiare tra due field successivi (a 25 FPS distano circa **20 ms**). Unire 2 field in un unico frame produce l'artefatto di **combing** ("a pettine") sugli oggetti in movimento.

## Esempio: PAL ([[06-video-1.pdf#page=9|slide 9]])
**PAL** (*Phase Alternate Line*): usato in Italia (e parte d'Europa) fino all'arrivo del **Digital Video Broadcasting**.

| Caratteristica | Valore |
|---|---|
| Scansione | **interlacciata**, 2 field per frame |
| Field / frame rate | **50 field/s** (25 FPS) |
| Righe di scansione | **625** (sigla **625/50**) |
| Righe visibili | **576** su 625 |
| Risoluzione massima | **720×576 @ 25 fps** |
| Aspect ratio | **4:3** (orizzontale : verticale) |
| Colore | **YCbCr** |
| Diffusione | Europa, parte dell'Asia; varianti PAL-N, PAL-M in Sud America |

## Video progressivo ([[06-video-1.pdf#page=10|slide 10]])
- Contrapposto all'interlacciato: produce un **frame intero** a ogni istante di campionamento.
- Tipico della trasmissione **digitale**. Es. **Full HD**: frame **1920×1080** (circa 2 Mpixel) a 25 o 50 FPS progressivi = **1080p**.
- Il data rate è enorme → serve la **compressione** (si vedrà più avanti nel corso).

> [!warning] Frame rate ≠ refresh rate
> - **Frame rate**: numero di frame **reali** al secondo codificati nel segnale video.
> - **Refresh rate**: quante volte al secondo il **monitor ridisegna** l'immagine.
>
> Spesso il refresh rate è **più alto** del frame rate (es. TV a **100 Hz**): lo stesso frame viene disegnato più volte per **ridurre il flickering**.

> [!note] Nota sul numero
> La slide scrive "1920x1080 (0,92 Mp)", ma $1920\cdot1080\approx2{,}07$ Mpixel; 0,92 Mpixel corrisponde a 1280×720.

## Video digitale ([[06-video-1.pdf#page=11|slide 11]])
Si ottiene in due modi:
1. **Conversione A/D di un video analogico** (*frame grabber*): camera analogica + convertitore A/D (**campionamento + quantizzazione**).
2. **Acquisizione digitale diretta** (*fotocamere/videocamere digitali*): il segnale è campionato già durante l'acquisizione (**sensore a matrice**); la **quantizzazione** serve comunque.

In teoria il campionamento dovrebbe considerare sia le frequenze **spaziali** sia quelle **temporali**:
- **spaziali**: già viste nel campionamento delle immagini;
- **temporali**: legate all'**intensità delle variazioni nel tempo** in una piccola area spaziale del frame.

C'è una **relazione complessa** fra le due: le variazioni temporali dipendono dal **contenuto locale**.

## Campionamento temporale ([[06-video-1.pdf#page=12|slide 12]])
- Il frame rate **non** si sceglie in base alle frequenze temporali (come imporrebbe Nyquist), ma per **evitare artefatti di movimento** (*jagging*, flickering).
- Sotto i **12 FPS** l'occhio percepisce **immagini separate**.
- Sopra questa soglia nasce l'**illusione del movimento**, ma possono restare effetti fastidiosi (conta anche l'**illuminazione**).

## Formato del video digitale ([[06-video-1.pdf#page=13|slide 13]])
Il campionamento del **singolo frame** segue le stesse regole delle immagini fisse. Il video digitale è un segnale discreto $I(x,y,t_i)$:
- $t_i$: indice temporale dell'$i$-esimo frame, in un intervallo potenzialmente **infinito**;
- $x,y$: coordinate spaziali dei pixel, in $1\dots N$ e $1\dots M$ ($N\times M$ = **risoluzione** del frame);
- $I(\cdot)$: valore del pixel $(x,y)$ al tempo $t_i$, di solito un **vettore** di componenti colore (RGB o YUV).

## Riepilogo: interlacciato vs progressivo

| | Interlacciato | Progressivo |
|---|---|---|
| Cosa trasmette per istante | metà righe (un **field**) | frame **intero** |
| Vantaggio | frame rate percepito doppio a parità di banda | nessun artefatto da field |
| Difetto | **combing** sugli oggetti in moto | più banda a parità di rate |
| Uso tipico | TV analogica (PAL, NTSC) | trasmissione digitale (1080p) |

## Autoverifica
> [!question]- Cos'è un segnale video e cos'è un frame?
> Un segnale multidimensionale $I(x,y,t)$, cioè un'immagine che varia nel tempo, realizzata come sequenza di immagini fisse a intervalli brevi e regolari. Ogni immagine è un frame.

> [!question]- Perché il video analogico è un segnale 1D? In quale direzione è continuo?
> Perché si ottiene scansionando l'immagine 2D lungo una traiettoria (raster). È continuo solo lungo $x$: righe e frame sono discreti.

> [!question]- Cos'è l'interlacciamento e quale artefatto produce?
> Si trasmettono alternativamente righe dispari e pari (field): 50 field/s con la banda di 25 frame/s. Poiché i due field distano ~20 ms, unirli in un frame produce il combing sugli oggetti in moto.

> [!question]- Caratteristiche del PAL?
> Interlacciato, 50 field/s (25 FPS), 625 righe (576 visibili), 720×576, 4:3, YCbCr.

> [!question]- Differenza fra frame rate e refresh rate?
> Frame rate: frame reali codificati al secondo. Refresh rate: ridisegni al secondo del monitor; spesso maggiore (100 Hz) per ridurre il flickering.

> [!question]- Come si sceglie il frame rate?
> Non in base alle frequenze temporali, ma per evitare artefatti di movimento: sotto 12 FPS si vedono immagini separate.
