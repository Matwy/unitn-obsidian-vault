---
date: 2026/10/13
tags:
  - SIV/images2
  - ripasso
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Images 2
[[00 Indice Images 2|↑ Indice]] · Slide riassuntiva: [[04-images-2.pdf#page=65|slide 65]]

## Cosa abbiamo imparato ([[04-images-2.pdf#page=65|slide 65]])
- Il **low-level image processing** riguarda i filtri usati per **migliorare** le caratteristiche dell'immagine, rimuovendo gli **artefatti di acquisizione**.
- Con gli **operatori puntuali** si possono correggere in parte artefatti **geometrici** e di **colore**, oltre a **cattive regolazioni** della camera (esposizione, contrasto).
- I **filtri lineari** con kernel di convoluzione opportuni servono a **togliere rumore** e modificare il **contenuto in frequenza** dell'immagine.
- I **filtri non lineari** servono a rimuovere **tipi specifici di rumore** o a evidenziare certe **caratteristiche** dell'immagine.
- I filtri non lineari sono **molto più facili** da implementare nel **digitale**.
- Si possono **combinare** immagini con operatori **algebrici** o **booleani**, per comporle o per evidenziare caratteristiche comuni.

## Formulario
| Concetto | Formula | Appunti |
|---|---|---|
| Modello di distorsione | $x_d=x+\delta_x(x,y)$, $y_d=y+\delta_y(x,y)$ (polinomi, 10+ coeff.) | [[01 Low-level processing e correzione geometrica e del colore]] |
| Istogramma | $h(p)=\frac{\#\{(x,y):i(x,y)=p\}}{N\cdot M}$, $2^b$ bin | [[02 Istogramma e statistiche dell'immagine]] |
| Istogramma cumulativo | $C_h(\alpha)=\Pr\{i<\alpha\}=\sum_{i=0}^{\alpha}h(i)$ | |
| Media | $\mu=\sum_{i=0}^{2^b-1}i\,h(i)$ | |
| Varianza | $\sigma^2=\sum_{i=0}^{2^b-1}(i-\mu)^2h(i)$ | |
| Stretching | $\alpha i_{in}$; $\beta(i_{in}-a)+v_a$; $\gamma(i_{in}-b)+v_b$ ($\alpha,\gamma<1$, $\beta>1$) | [[03 Operatori sull'istogramma ed equalizzazione]] |
| Clipping | come stretching con $\alpha=\gamma=0$ | |
| Thresholding | $i_{out}=0$ se $i_{in}<a$, altrimenti 1 | |
| Negativo | $i_{out}=1-i_{in}$ | |
| Equalizzazione | $i_{out}=C_h(i_{in})$ (teorema: $F_u(u)$ è uniforme) | |
| LPF progettato 5×5 | $\frac1{54}[\dots]$, centro 10 | [[04 Filtri lineari FIR - progetto del kernel, LPF, HPF]] |
| Media mobile 3×3 | $\frac19\mathbf{1}_{3\times3}$ | |
| Gaussiano | $h(n,m)=\frac{1}{2\pi\sigma^2}e^{-(n^2+m^2)/2\sigma^2}$; 5×5, $\sigma=1$: $\frac1{273}[\dots]$, centro 41 | |
| HPF | $h_{HP}=\delta-h_{LP}$ → $[-1\ -1\ -1;\ -1\ 8\ -1;\ -1\ -1\ -1]$, somma 0 | |
| Crispening | $[-1\ -1\ -1;\ -1\ 9\ -1;\ -1\ -1\ -1]$, somma 1 | |
| Direzionale | $\frac15[1\ 1\ 1\ 1\ 1]$ (smussa i bordi verticali) | |
| Iterazione | $k$ passate di $h$ = convoluzione con $h*h*\dots*h$ | [[05 Filtri iterativi e IIR autoregressivi]] |
| ARMA | uscita scritta sulla stessa immagine → riuso dei valori filtrati | |
| ROF | $i^*=\sum_k a_k\,p_{(k)}$, $p_{(k)}$ ordinati | [[06 Filtri non lineari - adattivi e rank-order]] |
| Min / Max / Mediana | peso 1 su primo / ultimo / centrale | |
| Mediana: radici | invariate le sequenze costanti di lunghezza $\ge(N+1)/2$ | |
| Mascheratura | $i_{out}=m\,i_1+(1-m)\,i_2$ | [[07 Operazioni tra più immagini]] |

## Numeri e fatti da ricordare
| Cosa | Valore |
|---|---|
| Coefficienti del modello di distorsione | 10 o più |
| Bin dell'istogramma a $b$ bpp | $2^b$ |
| Normalizzazione LPF | somma coefficienti = 1 (54 per il 5×5, 9 per la media 3×3, 273 per il gaussiano) |
| Somma coefficienti HPF | 0 |
| Somma coefficienti sharpening | 1 |
| Outlier max eliminabile (mediana) | metà della maschera |
| Complessità sort | $O(N^2)$ semplice, $O(N\log N)$ quicksort |
| FIR generale / separabile | $K\cdot L$ / $K+L$ operazioni per pixel |

## Domande da orale
> [!question]- Cos'è il low-level processing? Distingui pre-processing e filtering.
> Elaborazione direttamente sui pixel, senza rappresentazioni di alto livello, per correggere difetti, ridurre rumore, migliorare la qualità. Pre-processing: operatori pixelwise (correzioni, istogramma). Filtering: operatori su un intorno (lineari e non lineari).

> [!question]- Come si calibra e corregge una camera con distorsione geometrica?
> Modello parametrico (polinomi per distorsione radiale, decentering, prisma), punti noti da una scacchiera, sistema sovradeterminato risolto con ottimizzazione numerica. Poi dewarping invertendo il modello e interpolando, il che introduce un po' di sfocatura.

> [!question]- Cos'è il white balancing?
> Si inquadra il bianco e si regolano le curve dei canali finché appare bianco; la correzione si applica a tutta l'immagine e compensa anche la dominante dell'illuminazione.

> [!question]- Definisci l'istogramma e mostra come si legge.
> Frequenza normalizzata dei livelli, approssima la PDF. A sinistra = sottoesposta, a destra = sovraesposta, stretto = poco contrasto, bimodale = oggetto e sfondo separati. Da esso si ricavano cumulativo, media e varianza.

> [!question]- Disegna le curve di stretching, clipping, thresholding, negativo e descrivi gli effetti sull'istogramma.
> Stretching: 3 segmenti, centrale con pendenza > 1 → combing. Clipping: segmenti esterni piatti → combing + impulsi in 0 e 1. Thresholding: gradino → 2 impulsi. Negativo: retta $1-i$ → istogramma ribaltato.

> [!question]- Spiega l'equalizzazione dell'istogramma.
> Si vuole un istogramma piatto (massima entropia). Se $F_u$ è la CDF di $u$, $F_u(u)$ è uniforme: nel discreto la curva è l'istogramma cumulativo. Picchi espansi, valli compresse; il risultato non è perfettamente piatto per la discretizzazione.

> [!question]- Come si progetta il kernel di un filtro FIR?
> Risposta in frequenza desiderata → IFT → PSF → campionamento → finestratura → normalizzazione (per LPF a somma 1).

> [!question]- Confronta media mobile e gaussiano.
> Entrambi LPF separabili. La media mobile ha pesi uguali, è il LPF più forte a parità di dimensione, ma ha una risposta a sinc. Il gaussiano pesa di più il centro, quindi è più dolce a parità di dimensione, e si regola con $\sigma$.

> [!question]- Come si ottiene un HPF? E uno sharpening?
> HPF = all-pass − LPF: impulso centrale meno PSF passa-basso, somma 0, uscita a media nulla. Sharpening (crispening): stesso kernel con 9 al centro, somma 1 = originale + HPF: mantiene la media ed esalta i contorni.

> [!question]- Iterare un FIR, IIR e filtraggio autoregressivo: differenze.
> Iterare allarga virtualmente il kernel ($h*h*\dots$), con effetto che svanisce asintoticamente. Un IIR ha PSF infinita: non si può fare con la convoluzione, ma col filtraggio autoregressivo (riuso delle uscite già calcolate, ricorsivo) si ottiene in una sola passata. È approssimato e dipende dalla direzione di scansione. L'ARMA sfoca molto più della media mobile con lo stesso kernel.

> [!question]- Perché servono filtri non lineari? Esempio adattivo.
> I LPF lineari riducono il rumore ma sfocano i bordi, e non gestiscono bene il rumore impulsivo. Il LPF edge-preserving prova tutte le direzioni e filtra lungo quella a varianza locale minima: è space-variant.

> [!question]- Descrivi i filtri rank-order e in particolare il mediano.
> Finestra → ordinamento → somma pesata per rango. Min/max eliminano outlier chiari/scuri e scuriscono/schiariscono l'immagine. Il mediano elimina outlier alti e bassi fino a metà maschera, preserva bordi e media, non crea nuovi livelli: ideale per il sale e pepe. Costo più alto (sort, oppure istogramma locale), non separabile.

> [!question]- Come si combinano più immagini?
> Dopo allineamento e ridimensionamento: operatori algebrici (differenza per rilevare cambiamenti, blending per dissolvenze), logici su immagini binarie o bitplane (XOR per le differenze), a maschera (composizione, stitching, chroma-key).
