---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Motion analysis e optical flow
Slide: [[06-video-1.pdf#page=14|slide 14]] → [[06-video-1.pdf#page=26|slide 26]] · [[00 Indice Video 1|↑ Indice]]

## Video processing ([[06-video-1.pdf#page=14|slide 14]])
Il video è una sequenza di immagini, quindi in principio le tecniche di image processing si applicano **frame per frame**. Ma è **inefficiente**, perché:
1. il video è una fonte di informazione **molto più ricca**: si può usare l'informazione **temporale** per elaborare meglio.
   *Es.*: per togliere il rumore, se **non c'è movimento** si può filtrare **lungo il tempo**, dove le uniche variazioni sono dovute al rumore.
2. il video ha **problemi propri** che richiedono soluzioni specifiche.
   *Es.*: **motion blur** e artefatti di **interlacciamento** non esistono nelle immagini fisse.

Le tecniche di video processing usano molto l'**informazione di moto** → si parte dalla **motion analysis**.

## Motion analysis ([[06-video-1.pdf#page=15|slide 15]] → [[06-video-1.pdf#page=16|slide 16]])
- Se il frame rate è abbastanza alto, il movimento fra due frame adiacenti è **piccolo** e la loro **differenza** è molto ridotta.
- Due frame consecutivi sembrano identici a occhio; la **differenza punto a punto** (riscalata) evidenzia le variazioni.
- **Obiettivo**: capire **come si muovono gli oggetti** nella sequenza. Idealmente si vuole stimare **velocità e direzione** di **ogni punto** della scena.

## Needle diagram ([[06-video-1.pdf#page=17|slide 17]])
- Il moto si rappresenta con un **campo vettoriale**.
- Graficamente, a ogni punto si associa un **segmento** orientato come il moto, di **lunghezza proporzionale alla velocità**: è il **needle diagram** ("diagramma ad aghi").

## Moto reale e moto apparente ([[06-video-1.pdf#page=18|slide 18]] → [[06-video-1.pdf#page=19|slide 19]])
- Capire il moto **reale** non è semplice: si osserva solo il moto **relativo** fra scena e osservatore (camera).
- **Non** si può sapere se si muove la camera, la scena o entrambe. Es.: un **pan** della camera in una direzione è percepito come una **traslazione della scena** nella direzione **opposta**.
- Il moto percepito dipende anche dalla **posizione relativa** (es. distanza) e dalla **direzione di moto** degli oggetti.

## Optical flow ([[06-video-1.pdf#page=20|slide 20]])
Senza informazioni aggiuntive si può rilevare solo il **moto apparente**, cioè il moto relativo osservatore-scena.

> [!definition] Optical flow
> Distribuzione delle **velocità apparenti** dei pattern di luminosità in un'immagine (un **campo vettoriale**).

Ipotesi di lavoro:
- **Illuminazione uniforme**: costante nello spazio e nel tempo (almeno in un breve intervallo).
- **Nessuna occlusione**: si trascurano l'occlusione di un oggetto da parte di un altro e lo scoprimento dello sfondo.

## Optical flow vs motion field ([[06-video-1.pdf#page=21|slide 21]] → [[06-video-1.pdf#page=24|slide 24]])
Slide di soli esempi visivi:
- **Illuminazione** ([[06-video-1.pdf#page=21|slide 21]]): una variazione di luce crea moto apparente anche se nulla si muove.
- **Optical flow vs motion field** ([[06-video-1.pdf#page=22|slide 22]]): il **motion field** è il moto **reale** (proiezione 2D del moto 3D), l'**optical flow** è quello **osservato** sui pattern di luminosità; i due possono differire (esempio classico, non scritto nella slide: sfera che ruota con luce fissa: motion field ≠ 0, flow = 0; sfera ferma con luce in movimento: motion field = 0, flow ≠ 0).
- **Moto apparente e percezione umana** ([[06-video-1.pdf#page=23|slide 23]] → [[06-video-1.pdf#page=24|slide 24]]): illusioni in cui anche l'occhio umano percepisce un moto che non c'è.

## L'optical flow è un problema mal posto ([[06-video-1.pdf#page=25|slide 25]])
Con le ipotesi precedenti, ogni punto $I(x,y,t)$ ha un corrispondente $I(x+\Delta x,y+\Delta y,t+\Delta t)$ al tempo $t+\Delta t$ (**costanza della luminosità**). Per spostamenti **piccoli** si sviluppa con **Taylor**:
$$
I(x,y,t)=I(x+\Delta x,\,y+\Delta y,\,t+\Delta t)\approx I(x,y,t)+\frac{\partial I}{\partial x}\Delta x+\frac{\partial I}{\partial y}\Delta y+\frac{\partial I}{\partial t}\Delta t
$$
Semplificando e dividendo per $\Delta t$:
$$
\frac{\partial I}{\partial x}\frac{\Delta x}{\Delta t}+\frac{\partial I}{\partial y}\frac{\Delta y}{\Delta t}+\frac{\partial I}{\partial t}\frac{\Delta t}{\Delta t}
=\frac{\partial I}{\partial x}V_x+\frac{\partial I}{\partial y}V_y+\frac{\partial I}{\partial t}=0
$$
- $(V_x,V_y)$: componenti dell'**optical flow**;
- $\partial I/\partial x,\ \partial I/\partial y,\ \partial I/\partial t$: derivate direzionali del frame lungo $x,y,t$.

> [!important] Mal posto
> **2 incognite** $(V_x,V_y)$ e **1 equazione** per pixel → **infinite soluzioni**.

In forma compatta: $\nabla I\cdot\vec V=-I_t$, cioè si conosce solo la **proiezione** di $\vec V$ sulla direzione del gradiente.

## Problema dell'apertura ([[06-video-1.pdf#page=26|slide 26]])
- Dalle stesse equazioni nasce il **problema dell'apertura** (*aperture problem*).
- Guardando un **contorno rettilineo** attraverso una piccola apertura, la direzione del moto è **ambigua**: la componente **parallela** alla linea non si ricava dall'input visivo.
- **Perché?** La derivata **lungo** la direzione del contorno è **nulla**, quindi si può determinare solo la componente del moto **ortogonale all'edge**.
- Servono **vincoli aggiuntivi**: analizzare **insieme** il moto di parti diverse dell'oggetto, introdurre vincoli di **regolarizzazione**.

```mermaid
graph LR
  A[Costanza della luminosità<br/>+ piccoli spostamenti] --> B[Taylor al 1° ordine]
  B --> C["I_x V_x + I_y V_y + I_t = 0"]
  C --> D[2 incognite, 1 equazione<br/>mal posto]
  C --> E[Apertura: si vede solo<br/>la componente ⊥ all'edge]
  D --> F[Servono vincoli<br/>→ es. BBME]
  E --> F
```

## Autoverifica
> [!question]- Perché non conviene elaborare un video frame per frame?
> Si spreca l'informazione temporale (es. denoising lungo il tempo se la scena è ferma) e non si affrontano problemi propri del video (motion blur, interlacciamento).

> [!question]- Cos'è il needle diagram?
> La rappresentazione grafica del campo di moto: a ogni punto un segmento orientato come il moto e lungo in proporzione alla velocità.

> [!question]- Differenza fra moto reale e apparente? Fra motion field e optical flow?
> Si osserva solo il moto relativo camera-scena (un pan sembra una traslazione opposta della scena). Il motion field è il moto reale proiettato, l'optical flow è il moto apparente dei pattern di luminosità; possono differire (cambi di illuminazione, sfera rotante).

> [!question]- Ricava l'equazione dell'optical flow. Perché è mal posta?
> Costanza della luminosità $I(x,y,t)=I(x+\Delta x,y+\Delta y,t+\Delta t)$, Taylor al primo ordine, divisione per $\Delta t$: $I_xV_x+I_yV_y+I_t=0$. Due incognite e un'equazione: infinite soluzioni.

> [!question]- Cos'è il problema dell'apertura?
> Su un contorno rettilineo la derivata lungo il contorno è nulla, quindi si stima solo la componente del moto ortogonale all'edge; quella parallela è ambigua. Servono vincoli aggiuntivi.

> [!question]- Quali ipotesi richiede l'optical flow?
> Illuminazione uniforme nello spazio e nel tempo (almeno a breve termine), assenza di occlusioni e scoprimenti, piccoli spostamenti (per Taylor).
