---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Video 1 – Segnale video e motion estimation

Slide: [[06-video-1.pdf]] (59 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa devi già sapere
> - Da [[00 Indice Theory 2|Theory 2]]: **campionamento**, **quantizzazione**, ADC
> - Da [[00 Indice Images 1|Images 1]]: campionamento delle immagini, spazi colore (**RGB, YCbCr/YUV**)
> - Da [[00 Indice Images 2|Images 2]] / [[00 Indice Images 3|Images 3]]: **derivate parziali** e **gradiente**, **LPF** e sottocampionamento, problema **mal posto**
> - Un minimo di ottimizzazione: **minimi quadrati**, sistema **sovradeterminato**
>
> Il video aggiunge la dimensione **tempo**: la novità vera è stimare il **movimento**.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Segnale video - analogico e digitale]] | 2–13 |
| 2 | [[02 Motion analysis e optical flow]] | 14–26 |
| 3 | [[03 Block-based motion estimation - ricerca esaustiva]] | 27–38 |
| 4 | [[04 BBME veloce e ricerca gerarchica]] | 39–50 |
| 5 | [[05 Global motion estimation]] | 51–58 |
| ★ | [[99 Formulario e domande Video 1]] | 59 + ripasso |

## Mappa della sezione
```mermaid
graph LR
  V["Video I(x,y,t)"] --> A[Analogico<br/>raster, interlacciato, PAL]
  V --> D[Digitale<br/>progressivo, A/D o sensore]
  V --> M[Motion analysis]
  M --> OF[Optical flow<br/>moto apparente, mal posto,<br/>apertura]
  OF --> B[BBME<br/>blocchi + DFD]
  B --> B1[Esaustiva]
  B --> B2[Veloci<br/>3-step, 2D-log]
  B --> B3[Gerarchica<br/>piramide]
  M --> G[Global motion<br/>moto della camera]
  G --> G1[Modelli<br/>traslazione, affine, omografia]
  G --> G2[Stima diretta / indiretta]
```

## Il filo logico in 6 righe
1. Un **video** è un segnale $I(x,y,t)$: una sequenza di **frame** presi a intervalli brevi e regolari; il **frame rate** si sceglie per evitare artefatti di movimento (sotto ~12 FPS si vedono immagini separate).
2. Il video **analogico** è un segnale 1D ottenuto per **scansione raster**; con l'**interlacciamento** (righe pari/dispari in due **field**) si raddoppia virtualmente il frame rate a parità di banda, al prezzo del **combing** (es. **PAL**: 625/50, 720×576, 4:3). Il **digitale** è di solito **progressivo**.
3. Il video processing può sfruttare la **ridondanza temporale**, ma per farlo serve stimare il **movimento**: si osserva solo il moto **apparente** (camera + scena), cioè l'**optical flow**.
4. L'equazione dell'optical flow $I_xV_x+I_yV_y+I_t=0$ ha **2 incognite e 1 equazione** (mal posto) e soffre del **problema dell'apertura**: servono vincoli aggiuntivi.
5. La **BBME** aggiunge il modello **traslazionale**: divide il frame in blocchi e cerca lo spostamento che minimizza la **DFD** (MAE o MSE). La ricerca **esaustiva** trova l'ottimo globale ma costa moltissimo; **3-step** e **2D-log** sono veloci ma sub-ottime; la ricerca **gerarchica** (piramide) dà campi di moto più regolari.
6. Il **global motion** (moto della camera) si descrive con modelli parametrici 2D (**traslazione** 2 par., **affine** 6, **omografia** 9) e si stima in modo **diretto** (pixel, minimi quadrati, con raffinamento iterativo) o **indiretto** (dal campo di moto).
