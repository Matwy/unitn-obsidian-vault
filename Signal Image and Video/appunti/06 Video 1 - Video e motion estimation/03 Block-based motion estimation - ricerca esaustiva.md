---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Block-based motion estimation: ricerca esaustiva
Slide: [[06-video-1.pdf#page=27|slide 27]] → [[06-video-1.pdf#page=38|slide 38]] · [[00 Indice Video 1|↑ Indice]]

## Metodi block-based ([[06-video-1.pdf#page=27|slide 27]])
- Per risolvere l'equazione dell'optical flow servono **vincoli** aggiuntivi; ogni metodo di stima usa vincoli (di **regolarizzazione**) diversi.
- Uno dei più semplici è la **block-based motion estimation (BBME)**.
- La BBME aggiunge l'ipotesi del **modello traslazionale**:
  - si osservano solo le componenti del moto su un **piano parallelo al piano della camera**;
  - **non** si considerano moto perpendicolare al piano della camera, **zoom** e **rotazioni** degli oggetti (eventualmente emergono osservando **insieme** i vettori di moto locali).

## BBME: idea ([[06-video-1.pdf#page=28|slide 28]])
Si divide l'immagine in **blocchi** (di forma arbitraria) e si cerca la **corrispondenza** fra i blocchi di due frame successivi.
- Un blocco può essere un **pixel**, una piccola **patch** o una **regione**. Di solito: **blocchi regolari piccoli**.
  - **Pixel singoli**: rumorosi e soggetti al **problema dell'apertura**.
  - **Aree grandi**: possono contenere oggetti diversi con moto **incoerente**.
- Si assume che il moto dei blocchi piccoli sia **coerente**:
  - **coerenza spaziale**: punti vicini appartengono di solito alla stessa superficie → moto simile;
  - **coerenza temporale**: il contenuto di un blocco è fortemente correlato con quello che viene prima e dopo.

## Scelta dei blocchi ([[06-video-1.pdf#page=29|slide 29]])

| Blocco | Vettori di moto | Nome |
|---|---|---|
| **pixel** | uno per pixel | ME **densa** (*fine-grained*) |
| **patch regolare** | uno per blocco | ME **grossolana** (*coarse*) |
| **regione** (da segmentazione) | uno per regione con moto coerente | ME **region-based** |

## Notazione ([[06-video-1.pdf#page=30|slide 30]] → [[06-video-1.pdf#page=31|slide 31]])
- **Target frame** $I(x,y,t_1)$: il frame di cui si vuole calcolare il campo di moto.
- **Anchor frame** $I(x,y,t_2)$: il frame usato come **riferimento**.
  - $t_1<t_2$ → **backward** motion estimation (riferimento **futuro**, si analizza il moto all'indietro nel tempo);
  - $t_1>t_2$ → **forward** motion estimation (riferimento **passato**, si analizza il moto nel verso del tempo).
- **Motion vector** (MV): lo spostamento $(\Delta x,\Delta y)$ del blocco $B_{xy}$ centrato in $(x,y)$.
- **Motion field** $W_1(x,y)$: l'insieme di tutti i motion vector relativi a un frame.

> [!note]
> La slide 30 dice "relativo a un dato anchor frame $I(x,y,t_1)$", ma $t_1$ è il **target**: il campo di moto è quello del frame target rispetto all'anchor.

## Criterio: la DFD ([[06-video-1.pdf#page=32|slide 32]] → [[06-video-1.pdf#page=33|slide 33]])
La stima migliore dello spostamento è la traslazione che **minimizza la differenza** fra blocco anchor e blocco target (**massima somiglianza**). Questa differenza è la **DFD** (*Displaced Frame Difference*), di solito una distanza in **norma $p$**:
$$
E_{DFD}(x,y,\Delta x,\Delta y)=\sum_{\Lambda}\left|I_\Lambda(x+\Delta x,\,y+\Delta y,\,t_2)-I_\Lambda(x,y,t_1)\right|^p
$$
dove $I_\Lambda(x,y,t)$ è un blocco di dimensione $\Lambda$ del frame $I$, centrato in $(x,y)$.

Valori tipici:

| $p$ | Nome | Formula | Caratteristica |
|---|---|---|---|
| 1 | **MAE** (*Mean Absolute Error*) | $\sum_\Lambda\lvert I_\Lambda(x+\Delta x,y+\Delta y,t_2)-I_\Lambda(x,y,t_1)\rvert$ | **meno accurata, più veloce** |
| 2 | **MSE** (*Mean Square Error*) = distanza euclidea | $\sum_\Lambda[I_\Lambda(x+\Delta x,y+\Delta y,t_2)-I_\Lambda(x,y,t_1)]^2$ | **più accurata** |

(Le slide scrivono "Mean Absolute/Square Value" e una somma senza dividere per il numero di pixel: per trovare il minimo la normalizzazione non cambia nulla.)

## Strategie di ricerca ([[06-video-1.pdf#page=34|slide 34]])
Definiti la **funzione di costo** (DFD) e l'**obiettivo** (il MV che la minimizza per ogni blocco), serve un **algoritmo**: è un **problema di ottimizzazione**. Tre approcci:
- **Ricerca esaustiva**: forza bruta, si esplorano **tutte** le soluzioni nello spazio di ricerca.
- **Ricerca basata sul gradiente**: assume che la funzione di costo abbia un **unico minimo globale** e che valga un **criterio di località**.
- **Ricerca gerarchica**: assume che la funzione di costo sia **auto-consistente a scale diverse** (vale ancora la località).

Le ultime due sono in [[04 BBME veloce e ricerca gerarchica]].

## Ricerca esaustiva (EBBME) ([[06-video-1.pdf#page=35|slide 35]])
1. Si divide il frame in **blocchi uguali** (es. $16\times16$).
2. Per ogni blocco si fissa una **finestra di ricerca** nell'anchor frame, centrata nella posizione del blocco target.
3. La finestra si scorre in **raster**; in ogni posizione si calcola la **DFD** fra blocco target e blocco anchor spostato.
4. Si sceglie la posizione con la **DFD minima**.

- **Garantisce sempre l'ottimo globale** (nella finestra).
- Difetto principale: la **complessità computazionale**. Con blocchi $N\times N$ e finestra $M\times M$, per **ogni blocco**:
  - $N^2\times M^2$ sottrazioni e moltiplicazioni (con MSE);
  - $M^2$ confronti.

> [!example] Esempio numerico (slide 35)
> 512×512 @ 30 FPS, $N=16$, $M=16$ → $2{,}85\cdot10^8$ operazioni/frame → **8,55 GOPS**.
>
> Il conto torna se $M=16$ è il **raggio** di ricerca ($\pm16$, quindi $33\times33=1089$ posizioni): $\frac{512^2}{16^2}=1024$ blocchi, $1024\cdot256\cdot1089\approx2{,}85\cdot10^8$; per 30 FPS $\approx8{,}55\cdot10^9$ op/s.

## EBBME: esempio ([[06-video-1.pdf#page=36|slide 36]])
Frame $8\times8$, oggetto chiaro (valori ~30) su fondo scuro (valori 0–3) che si sposta fra anchor e target. Si calcola la **MAE** del blocco di ricerca in ognuna delle $5\times5$ posizioni della finestra:

| | | | | |
|---|---|---|---|---|
| 72 | **9** | 92 | 150 | 153 |
| 98 | 68 | 126 | 153 | 179 |
| 125 | 130 | 182 | 184 | 178 |
| 155 | 183 | 207 | 178 | 150 |
| 123 | 121 | 122 | 124 | 124 |

Il minimo è **9**: quella posizione dà il motion vector del blocco. Nota che il minimo è **netto** perché il blocco contiene un oggetto molto contrastato.

## Pseudo-codice ([[06-video-1.pdf#page=37|slide 37]])
```c
int N,M,W,B                        // dimensioni di immagine, finestra e blocco
int target[N][M], anchor[N][M]     // frame corrente e di riferimento
int DFD[W][W], MF[N/B][M/B][2]     // DFD e motion field
load(target), load(anchor)
for bx in 0...N/B {                // scorre i blocchi del frame
 for by in 0...M/B {
  for wx in -W/2...W/2 {           // scorre la finestra di ricerca
   for wy in -W/2...W/2 {
    DFD[wx+W/2][wy+W/2] = 0        // init DFD
    for n in 0...B-1 {             // scorre il blocco
     for m in 0...B-1 {
      DFD[wx+W/2][wy+W/2] +=       // MAE
        ABS(anchor[bx*B+wx+n][by*B+wy+m] - target[bx*B+n][by*B+m])
   }}}}
  MF[bx][by][0] = MinX(DFD)        // coordinata x della DFD minima
  MF[bx][by][1] = MinY(DFD)        // coordinata y della DFD minima
}}
```
Sei cicli annidati: 2 sui blocchi, 2 sulla finestra, 2 sui pixel del blocco. (Nella slide gli indici sono `[wx+B/2]` e `...+wy+n]`: qui corretti in `W/2` e `+wy+m`.)

## Pro e contro della EBBME ([[06-video-1.pdf#page=38|slide 38]])

| PRO | CONTRO |
|---|---|
| **semplice**: niente modelli di moto complessi (matematica complicata, molti parametri) | non gestisce **rotazioni**, **scalature** (oggetti che si avvicinano alla camera), **deformazioni** (anche da moto 3D) |
| facile da implementare, adatta a processori **paralleli/vettoriali** | non funziona su **grandi aree uniformi** (DFD quasi nulla ovunque, piccole variazioni dovute al rumore) |
| trova l'**ottimo globale** | ignora **cambi di illuminazione**, **ombre** e **occlusioni** |
| | **molto costosa** (può servire hardware dedicato) |

## Autoverifica
> [!question]- Quale ipotesi aggiunge la BBME e cosa non riesce a modellare?
> Il modello traslazionale: solo moto su un piano parallelo a quello della camera. Non modella moto lungo l'asse ottico, zoom, rotazioni.

> [!question]- Come si sceglie la dimensione dei blocchi?
> Pixel singoli sono rumorosi e soffrono il problema dell'apertura; blocchi grandi possono contenere oggetti con moti diversi. Si usano blocchi piccoli regolari, contando su coerenza spaziale e temporale.

> [!question]- Cosa sono target, anchor, motion vector e motion field? Forward vs backward?
> Target: frame di cui si calcola il moto; anchor: riferimento. MV: spostamento di un blocco; motion field: insieme dei MV. Forward se il riferimento è passato ($t_1>t_2$), backward se è futuro ($t_1<t_2$).

> [!question]- Cos'è la DFD? MAE vs MSE?
> Displaced Frame Difference: distanza in norma $p$ fra blocco target e blocco anchor spostato. MAE ($p=1$): più veloce, meno accurata. MSE ($p=2$): più accurata.

> [!question]- Descrivi la ricerca esaustiva e la sua complessità.
> Per ogni blocco si prova ogni posizione della finestra e si tiene la DFD minima: ottimo globale. Costo per blocco $N^2M^2$ operazioni + $M^2$ confronti; per 512×512@30 FPS con blocchi 16×16 e ricerca ±16 servono ~8,55 GOPS.

> [!question]- Limiti della EBBME?
> Niente rotazioni, scalature, deformazioni; fallisce sulle aree uniformi; ignora illuminazione, ombre, occlusioni; costosissima.
