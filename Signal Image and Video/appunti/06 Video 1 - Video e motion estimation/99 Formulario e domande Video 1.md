---
date: 2026/10/27
tags:
  - SIV/video1
  - ripasso
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Video 1
[[00 Indice Video 1|↑ Indice]] · Slide riassuntiva: [[06-video-1.pdf#page=59|slide 59]]

## Cosa abbiamo imparato ([[06-video-1.pdf#page=59|slide 59]])
- Un **segnale video** è una sequenza di immagini fisse acquisite e riprodotte a una frequenza temporale **sufficientemente alta**.
- Il **video processing** estende l'image processing ma può sfruttare **molta più informazione** (**ridondanza temporale**).
- Per usarla bene bisogna stimare il **movimento** nella scena (**motion analysis**).
- La motion analysis è complessa perché **mescola** moto **globale** (camera) e **locale** (scena).
- Si può osservare solo il **moto apparente** (**optical flow**).
- Esistono vari algoritmi per stimare l'optical flow, con un **trade-off accuratezza/complessità** (BBME, gerarchico).
- Anche il moto della camera si può stimare, con metodi **diretti** (sui pixel) e **indiretti** (sul campo di moto).

## Formulario

| Concetto | Formula | Appunti |
|---|---|---|
| Video digitale | $I(x,y,t_i)$, $x\in1..N$, $y\in1..M$, $I$ vettore colore | [[01 Segnale video - analogico e digitale]] |
| Costanza della luminosità | $I(x,y,t)=I(x+\Delta x,y+\Delta y,t+\Delta t)$ | [[02 Motion analysis e optical flow]] |
| Equazione dell'optical flow | $I_xV_x+I_yV_y+I_t=0$ (2 incognite, 1 equazione) | |
| DFD | $E_{DFD}=\sum_\Lambda\lvert I_\Lambda(x+\Delta x,y+\Delta y,t_2)-I_\Lambda(x,y,t_1)\rvert^p$ | [[03 Block-based motion estimation - ricerca esaustiva]] |
| MAE / MSE | $p=1$ (veloce) / $p=2$ (accurata) | |
| Costo EBBME per blocco | $N^2M^2$ operazioni + $M^2$ confronti | |
| Three-step | $9+8+8=25$ match vs $(2R+1)^2=225$ ($R=7$) → speed-up 9 | [[04 BBME veloce e ricerca gerarchica]] |
| Gerarchica | $\tilde d_l=2d_{l-1}$, $d_l=\tilde d_l+q_l$ | |
| Traslazione | $u=a_1$, $v=a_2$ | [[05 Global motion estimation]] |
| Affine | $u=a_1x+a_2y+a_3$, $v=a_4x+a_5y+a_6$ | |
| Omografia | $u=\frac{a_1x+a_2y+a_3}{a_7x+a_8y+a_9}-x$, $v=\frac{a_4x+a_5y+a_6}{a_7x+a_8y+a_9}-y$ | |
| Stima diretta | $I_x\Delta x+I_y\Delta y=-I_t\Delta t$ con $\Delta x=u(x,y;\mathbf a)$, $\Delta y=v(x,y;\mathbf a)$ | |
| Stima indiretta | $E=\sum_i[(dx_i-u(x_i,y_i))^2+(dy_i-v(x_i,y_i))^2]$ | |

## Numeri e fatti da ricordare

| Cosa | Valore |
|---|---|
| Soglia percezione di immagini separate | < 12 FPS |
| Distanza fra due field a 25 FPS | ~20 ms |
| Banda di 50 field/s interlacciati | = 25 frame interi/s |
| PAL | 625/50, 576 righe visibili, 720×576 @ 25 fps, 4:3, YCbCr |
| Full HD (1080p) | 1920×1080 a 25 o 50 FPS progressivi |
| TV ad alto refresh | 100 Hz (stesso frame ridisegnato più volte) |
| Blocchi tipici BBME | 16×16 |
| EBBME 512×512 @ 30 FPS, $N=16$, ricerca ±16 | $2{,}85\cdot10^8$ op/frame, 8,55 GOPS |
| MAE minima nell'esempio di slide 36 | 9 |
| Three-step | passi 4, 2, 1; 25 match; speed-up 9 |
| 2D-log | 4 direzioni (N, S, W, E); esempio 21 match |
| Esempio gerarchico | $d_1=(3,3)\to d_2=(7,5)\to d_3=(13,11)$ |
| Test gerarchico | 3 livelli, blocchi 16×16, raggio 4 |
| Parametri: traslazione / affine / omografia | 2 / 6 / 9 |

## Mappa dei metodi di motion estimation
```mermaid
graph TD
  ME[Motion estimation] --> L[Moto locale<br/>optical flow]
  ME --> G[Moto globale<br/>camera]
  L --> B[BBME<br/>modello traslazionale + DFD]
  B --> E[Esaustiva<br/>ottimo globale, costosa]
  B --> F[Veloci<br/>three-step, 2D-log<br/>minimo locale]
  B --> H[Gerarchica<br/>piramide, campo regolare]
  G --> D[Diretta<br/>pixel + minimi quadrati<br/>+ scarto outlier]
  G --> I[Indiretta<br/>campo di moto → fit del modello]
  B -. fornisce il campo di moto .-> I
```

## Domande da orale
> [!question]- Cos'è un video e in cosa differisce l'analogico dal digitale?
> Un segnale $I(x,y,t)$ fatto di frame a intervalli brevi e regolari. L'analogico è un segnale 1D da scansione raster, continuo solo lungo $x$ (es. PAL, interlacciato); il digitale è campionato e quantizzato in tutte le dimensioni, ottenuto da frame grabber o sensore diretto, di solito progressivo.

> [!question]- Cos'è l'interlacciamento? Pro e contro.
> Trasmissione alternata di righe dispari e pari (field): frame rate percepito doppio a parità di banda. Contro: combing sugli oggetti in moto, perché i field sono presi a ~20 ms di distanza.

> [!question]- Perché il video processing non è solo image processing frame per frame?
> Perché c'è la ridondanza temporale da sfruttare (es. denoising temporale) e ci sono problemi propri (motion blur, interlacciamento). Per sfruttarla serve stimare il moto.

> [!question]- Cos'è l'optical flow? Ricava la sua equazione e spiega perché è mal posta.
> Il campo delle velocità apparenti dei pattern di luminosità. Da costanza della luminosità + Taylor: $I_xV_x+I_yV_y+I_t=0$. Una equazione e due incognite per pixel; in più c'è il problema dell'apertura.

> [!question]- Cos'è il problema dell'apertura?
> Su un contorno rettilineo la derivata lungo il contorno è nulla: si stima solo la componente del moto ortogonale all'edge. Servono vincoli (analisi congiunta, regolarizzazione).

> [!question]- Descrivi la BBME: ipotesi, blocchi, criterio.
> Modello traslazionale (moto parallelo al piano della camera). Blocchi piccoli regolari (pixel: rumore e apertura; blocchi grandi: moti misti), coerenza spaziale e temporale. Si cerca lo spostamento che minimizza la DFD (MAE o MSE) fra target e anchor.

> [!question]- Confronta ricerca esaustiva, three-step, 2D-log e gerarchica.
> Esaustiva: ottimo globale, costosissima. Three-step: passi 4-2-1, 25 match, speed-up 9, sub-ottima. 2D-log: centro + 4 vicini, passo dimezzato solo se il centro vince, numero di passi variabile, in media migliore. Gerarchica: piramide, stima grossolana e raffinamento $d_l=2d_{l-1}+q_l$, campo di moto più regolare.

> [!question]- Limiti della BBME?
> Niente rotazioni, zoom, deformazioni; aree uniformi (DFD piatta, rumore); illuminazione, ombre, occlusioni; costo elevato.

> [!question]- Cos'è il moto globale, a cosa serve, con quali modelli si descrive?
> Il moto della camera, che coinvolge tutta la scena. Serve a separare moto della camera e degli oggetti, stabilizzare, stimare l'ego-motion. Modelli 2D: traslazione (2 par.), affine (6), omografia (9).

> [!question]- Stima diretta vs indiretta del moto globale.
> Diretta: il modello entra nell'equazione dell'optical flow, un'equazione per pixel, sistema sovradeterminato ai minimi quadrati, con raffinamento iterativo che scarta gli outlier. Indiretta: campo di moto (es. BBME a blocchi piccoli) e fit dei parametri minimizzando la distanza fra MV osservati e previsti. Entrambe soffrono il troppo moto locale e il dolly.
