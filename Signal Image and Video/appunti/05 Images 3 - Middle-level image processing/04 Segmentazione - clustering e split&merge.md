---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – Segmentazione: regole, clustering (K-means) e split&merge
Slide: [[05-images-3.pdf#page=46|slide 46]] → [[05-images-3.pdf#page=66|slide 66]] · [[00 Indice Images 3|↑ Indice]]

## Regioni ([[05-images-3.pdf#page=46|slide 46]] → [[05-images-3.pdf#page=47|slide 47]])
Anche per le regioni l'espressività del descrittore è evidente. Tre fasi, come per i contorni:
1. **Region detection / segmentazione**: immagine → **mappa di regioni omogenee**.
2. **Region representation**: ogni regione è descritta come **forma 2D**.
3. **Feature extraction**: si associano **parametri** a ogni regione.

## Regole della segmentazione ([[05-images-3.pdf#page=48|slide 48]])
| Regola | Significato | Formula |
|---|---|---|
| **Intersezione** | le regioni **non si sovrappongono** | $R_i\cap R_j=\emptyset\ \ \forall i\neq j$ |
| **Unione** | le regioni **coprono tutta** l'immagine | $\bigcup_i R_i=I$ |
| **Connessione** | i punti di una regione sono **4-connessi** | $\forall x_i,x_j\in R\ \Rightarrow\exists$ cammino in $R$ da $x_i$ a $x_j$ |
| **Omogeneità** | i pixel rispettano regole di omogeneità | $H_k(R_i)<T_k\ \ \forall R_i,k$ |

($H_k$, $k=1\dots K$: parametri di omogeneità; $T_k$: soglie relative.)

## Qualità della segmentazione ([[05-images-3.pdf#page=49|slide 49]])
- È **difficile** definire la qualità: il problema è **mal posto** (**non c'è soluzione unica**), difficile anche definire un **benchmark**.
- **Sovra-segmentazione** (*over*): una regione chiaramente omogenea è **divisa** in più segmenti.
- **Sotto-segmentazione** (*under*): una sola regione contiene **più oggetti distinti** o oggetto + sfondo.
- Tipicamente un risultato mostra **entrambi** i problemi.

## Approcci ([[05-images-3.pdf#page=50|slide 50]])
| | Top-down | Bottom-up |
|---|---|---|
| Parte da | grandi regioni non strutturate (al limite **tutta l'immagine**) | piccole regioni elementari (al limite **singoli pixel**) |
| Procede per | **suddivisioni** progressive | **aggregazioni** progressive |
| Velocità / accuratezza | più **veloce**, meno accurato | più **accurato**, più lento |

A volte i due approcci sono **combinati** nella stessa tecnica (es. split&merge).

## Segmentazione per clustering ([[05-images-3.pdf#page=51|slide 51]])
- Si raggruppano i pixel secondo un **criterio di omogeneità** (es. colore simile).
- Il **clustering** è classificazione **non supervisionata**; l'algoritmo più popolare è il **K-means**: si fissa **a priori** il numero di cluster $K$, e ogni pixel viene associato a uno di essi.
- **Attenzione**: associa ogni pixel a un cluster ma **non produce una vera segmentazione** (la regola di **connessione** non è soddisfatta). Serve una fase di **labelling**.

## Algoritmo K-means ([[05-images-3.pdf#page=52|slide 52]])
1. Si definiscono $K$ e il **vettore di feature** di ogni pixel (es. $R,G,B$).
2. Si creano $K$ **prototipi** (stesso tipo di vettore) inizializzati a valori **casuali**.
3. Ogni pixel è associato al **prototipo più vicino** (distanza **euclidea** tra vettori).
4. Ogni prototipo è aggiornato alla **media** dei pixel associati.
5. Si torna al passo 3 finché i prototipi sono **stabili**.
6. Ogni pixel è sostituito dal **numero del cluster**.

Esempi: [[05-images-3.pdf#page=53|slide 53]] ($K=4$, spazio 2D), [[05-images-3.pdf#page=54|slide 54]] ($K=2$ su immagine).

> [!example] Mini-esempio 1D (non nelle slide)
> Pixel $\{1,2,3,10,11,12\}$, $K=2$, prototipi iniziali $2$ e $3$. Passo 3: $1,2\to2$; $3,10,11,12\to3$. Passo 4: nuovi prototipi $1.5$ e $9$. Passo 3: $1,2,3\to1.5$; $10,11,12\to9$. Nuovi prototipi $2$ e $11$: stabili. Due cluster: scuro e chiaro.

## Labelling ([[05-images-3.pdf#page=55|slide 55]])
Si passa dall'immagine clusterizzata a quella **segmentata** etichettando le **componenti connesse**: ogni gruppo di pixel connessi dello stesso cluster diventa una **regione** con un'etichetta propria. Così la regola di connessione è soddisfatta.

## Clustering: pro e contro ([[05-images-3.pdf#page=56|slide 56]])
| PRO | CONTRO |
|---|---|
| facile da implementare | **non** è una vera segmentazione |
| bassa complessità | forte **sovra-segmentazione** con rumore e **contorni deboli** (aree di transizione) |
| punto di partenza per metodi più complessi | |

## Split&merge ([[05-images-3.pdf#page=57|slide 57]])
Tecnica più sofisticata, **cascata di due metodi**:
- **SPLIT** (top-down): l'immagine è decomposta ricorsivamente in blocchi sempre più piccoli finché ognuno soddisfa l'**omogeneità** richiesta;
- **MERGE** (bottom-up): coppie di blocchi vicini sono **fuse** se la fusione soddisfa l'omogeneità.

## Fase di split ([[05-images-3.pdf#page=58|slide 58]])
Suddivisione ricorsiva **dicotomica**:
1. si definisce una regola di omogeneità $H(R)\to\{T,F\}$;
2. $R_{curr}$ = tutta l'immagine;
3. se $H(R_{curr})=$ TRUE → **STOP**;
4. altrimenti si divide $R_{curr}$ in **4 regioni uguali** $R_i$ (split in $x$ e $y$) e per ogni $i$ si torna al passo 3 con $R_{curr}=R_i$.

## Il quadtree ([[05-images-3.pdf#page=59|slide 59]] → [[05-images-3.pdf#page=60|slide 60]])
- La ricorsione genera un albero con **4 figli per nodo**: il **quadtree**.
- Il quadtree suddivide **di più** (blocchi più piccoli) dove ci sono **bordi, texture e dettagli**.

## Perché serve il merge ([[05-images-3.pdf#page=61|slide 61]])
- Lo split è **rigido**: se un dettaglio o un contorno richiede un'ulteriore suddivisione, si generano **4 blocchi** **indipendentemente da dove sia** il dettaglio.
- Molti blocchi **frammentano aree omogenee** e sono dovuti solo alla struttura quadtree (es. sfondo spezzato dal bordo di una cornice o dal cappello di Lena) → forte **sovra-segmentazione**.

## Fase di merge e RAG ([[05-images-3.pdf#page=62|slide 62]] → [[05-images-3.pdf#page=63|slide 63]])
Si fondono i blocchi **adiacenti** la cui unione è **omogenea** secondo $H(R)$. Il quadtree **non basta più** (non dà informazione di **prossimità**): si usa il **Region Adjacency Graph (RAG)**.
- **Nodi**: le regioni segmentate $R_i$.
- **Link**: puntatori a coppie di nodi di regioni **adiacenti**.
- A ogni link $L_k$ è associato un **costo** $C_k$ = **perdita di omogeneità** causata dalla fusione delle due regioni.

## Processo di merge ([[05-images-3.pdf#page=64|slide 64]])
Iterativo:
1. si seleziona il link $L_{min}$ a **costo minimo** $C_{min}$;
2. se $H(R_i\cup R_j)=$ FALSE → **STOP** ($R_i,R_j$ regioni puntate da $L_{min}$);
3. altrimenti: si **fondono** $R_i,R_j$ in $R_{ij}$, si **aggiornano** i link che puntavano a $R_i$ e $R_j$ perché puntino a $R_{ij}$, si **ricalcolano** i costi dei link aggiornati, e si torna al passo 1.

Esempio: $R_1,R_2$ con $C_1=C_{min}$ → nodo $R_{12}$; i link $L_2,L_4$ hanno costi aggiornati $C'_2,C'_4$.

## Esempio e problemi ([[05-images-3.pdf#page=65|slide 65]])
Nel risultato (etichetta = **livello di grigio medio** della regione) si vedono **sovra-segmentazione**, **sotto-segmentazione** ed **effetto scalinata** (*staircase*) sui contorni, dovuto ai blocchi quadrati.

## Split&merge: pro e contro ([[05-images-3.pdf#page=66|slide 66]])
| PRO | CONTRO |
|---|---|
| calcolo **ragionevolmente basso** (specie lo split) | **molta memoria** (soprattutto per il RAG) |
| facile da implementare | merge **lento**, soprattutto con alberi di split profondi |
| **pochi parametri**, facile da usare | accuratezza **accettabile ma non alta** (over/under-segmentation, scalinata) |

## Autoverifica
> [!question]- Quali regole deve rispettare una segmentazione?
> Regioni disgiunte, la cui unione copre tutta l'immagine, ognuna 4-connessa e omogenea secondo parametri $H_k<T_k$.

> [!question]- Perché la segmentazione è un problema mal posto? Cosa sono over e under-segmentation?
> Non c'è una soluzione unica né un benchmark ovvio. Over: una regione omogenea è spezzata. Under: una regione contiene più oggetti, o oggetto e sfondo. Di solito coesistono.

> [!question]- Top-down vs bottom-up?
> Top-down parte da regioni grandi e suddivide (più veloce, meno accurato); bottom-up parte da regioni piccole e aggrega (più accurato). Si possono combinare.

> [!question]- Descrivi il K-means per la segmentazione. Perché serve il labelling?
> $K$ prototipi casuali, assegnazione al più vicino (distanza euclidea sul vettore di feature, es. RGB), aggiornamento alla media, ripeto fino a stabilità, poi ogni pixel prende il numero del cluster. Il clustering non garantisce la connessione: il labelling per componenti connesse produce le regioni vere.

> [!question]- Spiega split&merge: quadtree, RAG, costo dei link.
> Split ricorsivo in 4 blocchi finché omogenei (quadtree, più fitto dove ci sono dettagli) → merge sul RAG (nodi = regioni, link = adiacenze con costo = perdita di omogeneità) fondendo ripetutamente il link a costo minimo finché $H(R_i\cup R_j)$ è falsa.

> [!question]- Perché dopo lo split serve il merge?
> Lo split è rigido: un dettaglio genera 4 blocchi a prescindere dalla posizione, frammentando aree omogenee. Il merge ricompone i blocchi adiacenti omogenei.

> [!question]- Pro e contro di clustering e split&merge?
> Clustering: semplice e leggero ma non è vera segmentazione e sovrasegmenta con rumore e transizioni. Split&merge: pochi parametri e calcolo basso ma memoria alta (RAG), merge lento, effetto scalinata.
