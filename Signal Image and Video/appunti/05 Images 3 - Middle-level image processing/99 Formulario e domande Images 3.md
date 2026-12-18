---
date: 2026/10/20
tags:
  - SIV/images3
  - ripasso
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Images 3
[[00 Indice Images 3|↑ Indice]] · Slide riassuntiva: [[05-images-3.pdf#page=120|slide 120]]

## Cosa abbiamo imparato ([[05-images-3.pdf#page=120|slide 120]])
- Il **middle-level processing** estrae **descrittori** dalle immagini per l'uso successivo in **riconoscimento e classificazione**.
- Tre tipi di descrittori: **contorni** (bordi degli oggetti), **regioni** (aree uniformi probabilmente appartenenti a un oggetto), **texture** (pattern che descrivono la superficie di una regione).
- Ciascuno va **rilevato, rappresentato e associato a un insieme di feature**, con **algoritmi** appropriati.
- Gli algoritmi sono in **continua evoluzione** (non esistono soluzioni definitive, anche perché in generale l'"obiettivo ottimo" non è definito).
- Si passa da una rappresentazione di **basso livello** (dominio dei pixel) a una di **livello intermedio** (dominio delle feature): **meno dati, più significativi, maggiore astrazione**.

## Formulario
| Concetto | Formula | Appunti |
|---|---|---|
| Derivata direzionale | $D_{\vec r}i=i_x\cos\theta+i_y\sin\theta$ | [[02 Edge detection - gradiente, LoG e Canny]] |
| Gradiente: direzione e modulo | $\theta_n=\arctan\frac{i_y}{i_x}$, $\ \lvert\nabla i\rvert=\sqrt{i_x^2+i_y^2}$ | |
| Sobel | $\begin{bmatrix}1&2&1\\0&0&0\\-1&-2&-1\end{bmatrix}=\begin{bmatrix}1\\0\\-1\end{bmatrix}*[1\ 2\ 1]$ | |
| GLP | $\frac1{2\pi\sigma^2}e^{-(m^2+n^2)/2\sigma^2}$ | |
| LoG | $C\left[1-\frac{m^2+n^2}{\sigma^2}\right]e^{-(m^2+n^2)/2\sigma^2}$ | |
| Freeman | $3N$ bit per un contorno di $N$ pixel (8 direzioni) | [[03 Rappresentazione e descrizione dei contorni]] |
| Regole segmentazione | $R_i\cap R_j=\emptyset$; $\cup R_i=I$; 4-connessa; $H_k(R_i)<T_k$ | [[04 Segmentazione - clustering e split&merge]] |
| Region growing (fusione) | $\omega/p_m>\theta_1$ oppure $\omega/l>\theta_2$ | [[05 Segmentazione - region growing e watershed]] |
| Centroide | $B_x=\frac1A\sum x_i$, $B_y=\frac1A\sum y_i$ | [[06 Rappresentazione e descrizione delle regioni]] |
| Fattore di forma | $\alpha=R_{min}/R_{max}$ | |
| Momento | $m_{pq}=\sum_x\sum_y x^py^qf(x,y)$ ; area $m_{00}$, $B_x=m_{10}/m_{00}$, $B_y=m_{01}/m_{00}$ | |
| Momento centrale | $\mu_{pq}=\sum\sum(x-B_x)^p(y-B_y)^qf$ | |
| Momento normalizzato | $\eta_{pq}=\mu_{pq}/\mu_{00}^{\gamma}$, $\gamma=1+\frac{p+q}2$ | |
| Hu | $I_1=\eta_{20}+\eta_{02}$; $I_3=(\eta_{30}-3\eta_{12})^2+(3\eta_{12}-\eta_{03})^2$ | |
| ACF | $m_2(k,l)=\sum\sum u(m,n)u(m+k,n+l)$, $r=m_2/m_2(0,0)$ | [[07 Texture - modelli statistici]] |
| Memoria direzionale | $r(m_x,0)=r(0,m_y)=0.5$ | |
| Momento dell'ACF | $M_{pq}=\sum\sum(m-\bar m)^p(n-\bar n)^qr(m,n)$ | |
| Co-occorrenza | $P(r,\theta,l_a,l_b)=\frac{\#\{\text{coppie a dist. }r,\text{ dir. }\theta\text{ con valori }(l_a,l_b)\}}{\#\{\text{coppie a dist. }r,\text{ dir. }\theta\}}$ | |
| Inerzia | $I(r,\theta)=\sum\sum(l_a-l_b)^2f_{r,\theta}(l_a,l_b)$ | |
| Media / Spread | $\mu=\frac1{N_\theta}\sum_\theta f$ ; $\eta=\max_\theta f-\min_\theta f$ | |
| Regola strutturale | $S\to b\ \text{lf}\ S$ (ricorsiva) | [[08 Texture - modelli strutturali]] |

## Numeri e fatti da ricordare
| Cosa | Valore |
|---|---|
| Connettività per contorni / regioni | 8 / 4 |
| Bit per direzione nel codice di Freeman | 3 (8 direzioni) |
| Direzioni del gradiente in Canny | 4 |
| Passi di Canny | 5 (gaussiano, gradiente, NMS, doppia soglia, isteresi) |
| Kernel gaussiano di Canny | $5\times5$ |
| Kernel tipico del LoG | $31\times31$ o più |
| Figli per nodo del quadtree | 4 |
| Passi di K-means | 6 |
| Passi di LBP | 5 (celle $16\times16$, 8 bit → 256 bin) |
| dLBP | 4 vicini → 4 bit → 16 bin |
| Uniform LBP | pattern con $\le2$ transizioni |
| Bin di co-occorrenza (esempio) | $256\cdot256\cdot18\cdot20\approx23\cdot10^6$ |
| Co-occorrenza esempio $8\times8$ binaria, $d=1$, $45°$ | $\begin{bmatrix}19&4\\4&22\end{bmatrix}/49$ |
| LBP esempio | 10100111 → 167 |

## Confronti rapidi
| Edge detector | Spessore | Deboli | Rumore | Costo |
|---|---|---|---|---|
| Sobel/Prewitt | spesso | persi | sensibile | basso |
| LoG | sottile | ok | abbastanza robusto | alto |
| Canny | sottile | ok (isteresi) | molto robusto | medio-alto |

| Segmentazione | Approccio | Pro | Contro |
|---|---|---|---|
| K-means | clustering | semplice, leggero | non è vera segmentazione, sovra-seg. |
| Split&merge | top-down + bottom-up | pochi parametri | memoria (RAG), scalinata |
| Region growing | bottom-up | qualità, regole su misura | costo, molti parametri |
| Watershed | gradiente + flooding | qualità, efficiente | rumore, texture |

## Domande da orale
> [!question]- Cos'è il middle-level processing e quali descrittori produce?
> Converte l'immagine in rappresentazioni semanticamente più ricche (oggetti descritti da aspetto) senza sapere cosa siano. Descrittori: contorni, regioni, texture, strutture; fasi: detection, representation, feature extraction.

> [!question]- Confronta gradiente, LoG e Canny.
> Gradiente (Sobel): modulo + soglia, semplice ma contorni spessi e deboli persi. LoG: LPF gaussiano + Laplaciano, zero-crossing, sottile e continuo ma costoso e arrotonda. Canny: gaussiano, gradiente, NMS, doppia soglia, isteresi: ottima localizzazione e continuità, molti parametri.

> [!question]- Come si passa dall'edge map a un contorno? Quali rappresentazioni esistono?
> Chain code di Freeman (esatto, 3 bit per passo, serve thinning e 8-connettività), poligonale ricorsiva con soglia TH o spline (approssimate, vettoriali, più compatte). Poi feature (lunghezza, chiusura, concavità, angoli).

> [!question]- Cos'è la segmentazione e come si valuta?
> Partizione in regioni disgiunte, che coprono l'immagine, 4-connesse e omogenee. Problema mal posto; difetti tipici over e under-segmentation.

> [!question]- Descrivi K-means, split&merge, region growing e watershed.
> K-means: prototipi, assegnazione al più vicino, aggiornamento alla media; serve labelling. Split&merge: quadtree + merge sul RAG a costo minimo. Region growing: semi + fusione dei vicini omogenei con criteri sul contrasto di bordo. Watershed: bacini sul gradiente, flooding dai marker, merge e barriere.

> [!question]- Come si descrive una regione? Cosa sono i momenti invarianti?
> Bounding box binarizzato o contorno; area, bordo, buchi, centroide, fattore di forma, proiezioni, momenti. I momenti centrali sono invarianti alla traslazione, i normalizzati anche alla scala, quelli di Hu anche alla rotazione.

> [!question]- Cos'è una texture e come si analizza?
> Disposizione di colori con regolarità. Statistici: ACF (memoria, granularità), DFT (energia in celle, MPEG-7), LBP (istogrammi di pattern locali), co-occorrenza (inerzia, media, spread). Strutturali: primitive + regole (anche stocastiche), utili per la sintesi.

> [!question]- Come si sintetizza una texture?
> Statistico: modello (filtro decorrelatore dall'ACF + PDF) e rumore bianco a cui si impongono PDF e correlazione. Strutturale: si applicano le regole di replicazione alle primitive. In computer graphics anche modelli specifici (es. singoli fili d'erba 3D).
