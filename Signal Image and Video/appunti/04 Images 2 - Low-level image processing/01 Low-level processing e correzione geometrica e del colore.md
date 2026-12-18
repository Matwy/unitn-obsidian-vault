---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Low-level processing, correzione geometrica e del colore
Slide: [[04-images-2.pdf#page=2|slide 2]] → [[04-images-2.pdf#page=11|slide 11]] · [[00 Indice Images 2|↑ Indice]]

## Cosa vedremo ([[04-images-2.pdf#page=2|slide 2]])
- **Pre-processing**: calibrazione e correzione geometrica/colore; calcolo e manipolazione dell'**istogramma**
- **Filtri lineari** (FIR, IIR): kernel di convoluzione (LPF, HPF, BPF), filtraggio **autoregressivo**
- **Filtri non lineari**: **adattivi** (edge-preserving), **rank-order** (mediana)
- **Operazioni con più immagini**

## Low-level image processing ([[04-images-2.pdf#page=3|slide 3]])
Tecniche di base che agiscono a **basso livello**: modificano la rappresentazione nel **dominio dei pixel** senza introdurre rappresentazioni di livello superiore (oggetti, contorni come entità, ecc.).

**Scopo**: migliorare l'immagine → correggere problemi di **acquisizione**, rimuovere **rumore**, migliorare la **qualità percettiva**.

Due famiglie:

| Famiglia           | Cosa usa per calcolare il pixel in uscita           |
| ------------------ | --------------------------------------------------- |
| **Pre-processing** | solo il **pixel stesso** (operatori *pixelwise*)    |
| **Filtering**      | una **regione spaziale** attorno al pixel elaborato |

> [!info] Nota
> In realtà la correzione geometrica (sotto) non è strettamente pixelwise: il pixel in uscita viene da un'altra posizione ed è **interpolato** dai vicini. La slide la classifica comunque nel pre-processing perché è una correzione "a monte" dei difetti di acquisizione.

## Pre-processing ([[04-images-2.pdf#page=4|slide 4]])
Insieme di algoritmi di basso livello per **rimuovere artefatti** (es. distorsione geometrica) e **migliorare l'aspetto visivo** (es. aumentare il contrasto). Immagine in ingresso → immagine (modificata) in uscita.

Tre operazioni:
1. correzione della **distorsione geometrica**
2. correzione della **distorsione del colore**
3. **manipolazione dell'istogramma** → [[02 Istogramma e statistiche dell'immagine]]

## Distorsione geometrica ([[04-images-2.pdf#page=5|slide 5]])
Fenomeno causato dalla **geometria delle lenti** usate per la formazione dell'immagine. Tipica di certe lenti (es. **fish-eye**), ma può dipendere anche da **difetti di costruzione**.

| Tipo                          | Aspetto di una griglia                  | Lente tipica          |
| ----------------------------- | --------------------------------------- | --------------------- |
| **Barrel** (a barile)         | le linee si curvano **verso l'esterno** | fish-eye, grandangolo |
| **Pincushion** (a cuscinetto) | le linee si curvano **verso il centro** | teleobiettivo         |

## Calibrazione geometrica ([[04-images-2.pdf#page=6|slide 6]] → [[04-images-2.pdf#page=7|slide 7]])
Per togliere la distorsione bisogna prima **misurarla**: questo processo si chiama **calibrazione** e consiste nello stimare una **funzione di distorsione 2D** a partire da:
- un **modello geometrico parametrico** della distorsione;
- un certo numero di **punti corrispondenti** (*matching points*) per determinare i parametri.

Il modello lega le posizioni (incognite) degli oggetti reali alle coordinate sul piano immagine:
$$
\begin{cases}
x_d = x + \delta_x(x,y)\\
y_d = y + \delta_y(x,y)
\end{cases}
$$
- $(x_d,y_d)$: coordinate **distorte** (quelle osservate);
- $(x,y)$: coordinate **ideali**; sono modellate come **funzioni polinomiali** di $x_d,y_d$ che tengono conto di vari fenomeni: distorsione **radiale**, di **decentramento** (*decentering*), a **prisma**.
- Il modello va adattato alla singola camera stimando i **coefficienti** dei polinomi (**10 o più**).

**Come si stimano i parametri**:
- si stabilisce un numero sufficiente di **termini noti** e si risolve un sistema;
- di solito i termini noti sono **più delle incognite** (sistema sovradeterminato) → si risolve con **ottimizzazione numerica** (es. minimi quadrati), per evitare problemi di **mal condizionamento**;
- i termini noti si ottengono da un'**immagine di calibrazione** con corrispondenze di punti ben riconoscibili, tipicamente una **scacchiera** (gli angoli delle caselle hanno posizione nota).

> [!example] Il modello radiale (non nelle slide, per capire)
> La componente principale è spesso radiale: con $r^2=x^2+y^2$ (rispetto al centro ottico),
> $x_d = x(1+k_1r^2+k_2r^4+\dots)$, e lo stesso per $y$. Con $k_1<0$ si ha barrel, con $k_1>0$ pincushion. La distorsione cresce allontanandosi dal centro, per questo i bordi sono i più deformati.

## Correzione geometrica: dewarping ([[04-images-2.pdf#page=8|slide 8]])
Noto il modello, lo si **inverte** per correggere l'immagine: si mappano le coordinate distorte in quelle non distorte → **dewarping**.

Effetto collaterale: compare **sfocatura** (*blurring*) perché serve **interpolare**:
- dopo il dewarping le nuove coordinate **non cadono più sulla griglia** dei pixel;
- i valori sulla griglia vanno quindi interpolati dai **vicini più prossimi**, che in alcune zone (tipicamente ai bordi, dove l'immagine viene "stirata") possono essere **radi**.

> [!info] Perché l'interpolazione sfoca
> Interpolare = fare una media pesata dei vicini = un filtraggio **passa-basso**. Dove i campioni sono radi, si "inventano" molti pixel a partire da pochi → l'immagine appare più morbida.

## Distorsione del colore ([[04-images-2.pdf#page=9|slide 9]])
I sistemi possono introdurre **alterazioni non lineari delle componenti di colore**, cambiando la percezione cromatica.
- Può accadere in **acquisizione**, **elaborazione** e **rendering** → lungo tutta la catena si accumulano più modifiche.
- Risultato: ciò che vediamo su un monitor o su una stampa può avere **colori molto diversi** dall'originale.

## Calibrazione del colore ([[04-images-2.pdf#page=10|slide 10]])
Come per la geometria: **misurare** il fenomeno è fondamentale per correggerlo. La calibrazione usa **modelli** e un insieme di **valori noti** (es. un target con patch di colori di riferimento) per determinarne i parametri.

## Correzione del colore: white balancing ([[04-images-2.pdf#page=11|slide 11]])
Meccanismo semplice ma efficace usato nelle fotocamere.
- **Idea**: se i colori sono calibrati, i colori **neutri** (livelli di grigio, e in particolare il **bianco**) devono apparire neutri.
- **Procedura**:
  1. si inquadra un'**immagine bianca**;
  2. si manipola il **mix dei colori** (con opportune curve sui canali R, G, B) finché l'immagine acquisita "**sembra bianca**";
  3. lo **stesso mix** si applica a tutti gli altri colori.
- **NB**: corregge anche i problemi dovuti a una **cattiva illuminazione** (es. luce calda a incandescenza che rende tutto giallastro).

> [!example] Versione più semplice: guadagni per canale
> Se il bianco viene acquisito come $(R_w,G_w,B_w)=(230,200,150)$, si applicano i guadagni $g_R=255/230$, $g_G=255/200$, $g_B=255/150$ a tutti i pixel: il bianco torna $(255,255,255)$ e la dominante gialla sparisce.

## Autoverifica
> [!question]- Cosa si intende per low-level processing e quali sono le due famiglie?
> Elaborazione che modifica direttamente i pixel senza costruire rappresentazioni di alto livello, per correggere difetti di acquisizione, ridurre il rumore e migliorare la qualità percepita. Pre-processing (operatori pixelwise) e filtering (operatori su un intorno del pixel).

> [!question]- Come si corregge una distorsione geometrica?
> Calibrazione: si sceglie un modello parametrico ($x_d=x+\delta_x$, $y_d=y+\delta_y$ con polinomi per distorsione radiale, decentering, prisma, 10+ coefficienti) e lo si stima da corrispondenze note (scacchiera) con ottimizzazione numerica su un sistema sovradeterminato. Poi si inverte il modello (dewarping), interpolando i valori sulla griglia.

> [!question]- Perché l'immagine corretta (dewarped) risulta sfocata?
> Le nuove coordinate non cadono sulla griglia: i valori dei pixel vanno interpolati dai vicini, che in alcune zone sono radi. L'interpolazione agisce da passa-basso.

> [!question]- Come funziona il white balancing?
> Si inquadra una superficie bianca e si regolano le curve dei canali finché appare bianca; la stessa correzione si applica a tutti i colori. Corregge anche le dominanti dovute all'illuminazione.
