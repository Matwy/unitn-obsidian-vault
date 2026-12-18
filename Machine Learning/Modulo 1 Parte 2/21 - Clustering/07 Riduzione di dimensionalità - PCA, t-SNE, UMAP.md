---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Riduzione di dimensionalità: PCA, t-SNE, UMAP
Slide: [[21_clustering.pdf#page=26|26]]–[[21_clustering.pdf#page=29|29]] · Indice: [[00 Indice Clustering]] · Prima: [[06 Clustering gerarchico]] · Dopo: [[08 Representation learning - autoencoder, contrastive, embedding]]

> [!abstract] In breve
> Un altro compito non supervisionato: rappresentare dati ad alta dimensione con poche coordinate, per visualizzarli o come preprocessing. **PCA** proietta **linearmente** sul sottospazio di **massima varianza**: veloce, interpretabile, preserva la struttura globale. **t-SNE** è **non lineare** e pensato per la **visualizzazione**: preserva i **vicinati locali** ("chi è vicino a chi"), ma le distanze tra cluster lontani non hanno significato. **UMAP** costruisce un **grafo dei vicini** sulla varietà e cerca un embedding 2D che lo preservi: più veloce e scalabile di t-SNE, tiene anche un po' di struttura globale.

> [!info] Livello di dettaglio
> Le slide danno solo l'idea, con figure. Le parti segnate "non nelle slide" servono a capire, ma all'orale basta saper dire cosa preserva ogni metodo e quando usarlo (tabella della slide 29).

---

## 1. PCA
([[21_clustering.pdf#page=26|slide 26]])

**Figura**: dati in 3D che stanno vicino a un piano inclinato. Le tre direzioni principali PC1, PC2, PC3 sono ortogonali; PC1 è lungo la direzione di massima dispersione. Proiettando su PC1 e PC2 si ottiene una nuvola 2D: $\mathbf x\in\mathbb R^3\to\mathbf z=(z_1,z_2)\in\mathbb R^2$, la **proiezione lineare a varianza massima**.

**Idea chiave**: PCA trova il **sottospazio lineare bidimensionale che conserva più varianza**. Proiettando i dati 3D su PC1 e PC2 si ottiene una rappresentazione bidimensionale allineata agli assi.

Ripasso rapido (fatto per bene nella parte 1, [[06 PCA - Principal Component Analysis]]):
1. centra i dati: $\mathbf x\leftarrow\mathbf x-\boldsymbol\mu$;
2. matrice di covarianza $\Sigma=\frac1n\sum_i(\mathbf x_i-\boldsymbol\mu)(\mathbf x_i-\boldsymbol\mu)^T$;
3. autovettori di $\Sigma$ ordinati per autovalore decrescente: sono PC1, PC2, ...;
4. $z_j=\mathbf u_j^T(\mathbf x-\boldsymbol\mu)$ per le prime $m$ componenti.

La varianza conservata è $\sum_{j\le m}\lambda_j\big/\sum_j\lambda_j$. PCA è **non supervisionata** (a differenza di LDA, [[08 PCA vs LDA]]).

---

## 2. t-SNE
([[21_clustering.pdf#page=27|slide 27]])

**Figura**: in 3D quattro gruppi di punti colorati immersi in punti grigi sparsi; t-SNE li mappa in 2D come quattro gruppi ben separati. Slogan: *preserve who is near whom*. Utile per visualizzare cluster e struttura locale.

**Idea chiave**: t-SNE (*t-distributed Stochastic Neighbor Embedding*) è fatto per la **visualizzazione**: preserva i **vicinati locali**, quindi punti vicini in 3D restano vicini in 2D.

> [!warning] Attenzione
> Le **distanze tra cluster ben separati spesso non hanno significato**. Anche le dimensioni apparenti dei cluster in 2D non riflettono quelle vere. Due gruppi lontani nel plot non sono per forza più diversi di due gruppi vicini.

Come funziona (non nelle slide):
- in alta dimensione, per ogni coppia una probabilità di "essere vicini" $p_{ij}$, ricavata da una Gaussiana centrata su ogni punto (la larghezza si regola con il parametro **perplexity**, circa il numero di vicini effettivi);
- in 2D, probabilità $q_{ij}$ ricavate da una **t di Student** (code pesanti);
- si spostano i punti 2D con discesa del gradiente per minimizzare la divergenza KL $\sum p_{ij}\ln(p_{ij}/q_{ij})$.

La KL penalizza molto mettere lontani in 2D punti vicini in alta dimensione ($p$ grande, $q$ piccola), poco il contrario: per questo il locale è preservato e il globale no. Le code pesanti della t permettono ai gruppi di separarsi bene. Costo quadratico in $n$ (circa $O(n\log n)$ con approssimazioni); **non c'è una mappa** per punti nuovi, bisogna rifare tutto.

---

## 3. UMAP
([[21_clustering.pdf#page=28|slide 28]])

**Figura**: uno "Swiss roll" (un foglio arrotolato in 3D, colorato a gradiente). UMAP ci costruisce sopra un **grafo dei vicini fuzzy**, poi lo **srotola** in un rettangolo 2D in cui il gradiente di colore è conservato: preserva la struttura locale e la geometria della varietà.

**Idea chiave**: UMAP (*Uniform Manifold Approximation and Projection*) costruisce un **grafo dei vicini** sulla varietà (manifold) tridimensionale e trova un embedding bidimensionale che preserva la struttura di questo grafo.
- Spesso **più veloce e più scalabile** di t-SNE.
- Preserva i **vicinati locali** e **parte dell'organizzazione globale**.

Perché la PCA fallirebbe sullo Swiss roll (non nelle slide): proiettare linearmente un foglio arrotolato sovrappone gli strati, mettendo vicini punti che lungo il foglio sono lontani. Serve un metodo che segua la varietà, cioè le distanze "lungo il foglio" e non in linea d'aria.

---

## 4. Confronto
([[21_clustering.pdf#page=29|slide 29]])

| | **PCA** | **t-SNE** | **UMAP** |
|---|---|---|---|
| Tipo | lineare | non lineare | non lineare |
| Cosa preserva | varianza globale (struttura lineare) | struttura locale (vicinati) | locale + un po' di globale (struttura della varietà) |
| Cattura i cluster | a volte (se lineari) | eccellente | molto bene |
| Velocità | molto veloce | lenta | veloce |
| Scalabilità | eccellente | limitata | eccellente |
| Estensione a punti nuovi (*out-of-sample*) | sì | no | sì |
| Uso migliore | preprocessing, riduzione del rumore, interpretabilità | visualizzare cluster e relazioni locali | visualizzare varietà complesse, grandi dataset, scelta bilanciata |

**Takeaway**: PCA per struttura lineare e preprocessing; t-SNE per scoprire cluster e struttura locale; UMAP per una visualizzazione scalabile che preserva pattern sia locali sia globali.

> [!tip] Legame con il clustering (non nelle slide)
> Si fa spesso PCA **prima** di k-means o GMM: meno dimensioni, meno rumore, distanze più significative (maledizione della dimensionalità, [[01 Introduzione e Hughes Effect]]). t-SNE e UMAP si usano invece per **guardare** i cluster trovati. Fare clustering direttamente sull'output di t-SNE è rischioso, perché le distanze globali sono distorte.

> [!question] Autoverifica
> 1. Cosa massimizza PCA? → la varianza dei dati proiettati sul sottospazio.
> 2. Perché non fidarsi delle distanze tra cluster in un plot t-SNE? → t-SNE preserva solo i vicinati locali; le distanze tra gruppi lontani sono distorte.
> 3. Quale metodo non permette di proiettare un nuovo punto senza rifare tutto? → t-SNE.
> 4. Perché la PCA fallisce sullo Swiss roll? → è lineare: la proiezione sovrappone parti del foglio lontane lungo la varietà.
