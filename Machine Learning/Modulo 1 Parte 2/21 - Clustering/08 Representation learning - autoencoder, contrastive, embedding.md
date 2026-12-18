---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 08 – Representation learning: autoencoder, contrastive learning, embedding
Slide: [[21_clustering.pdf#page=30|30]]–[[21_clustering.pdf#page=33|33]] · Indice: [[00 Indice Clustering]] · Prima: [[07 Riduzione di dimensionalità - PCA, t-SNE, UMAP]] · Formulario: [[99 Formulario e domande Clustering]]

> [!abstract] In breve
> Invece di progettare le feature a mano, si **imparano dai dati** con una rete neurale (*representation learning*), anche **senza etichette**. Un **autoencoder** comprime l'input in un vettore latente piccolo e lo ricostruisce: per ricostruire bene, il codice latente deve catturare le informazioni importanti. Il **contrastive learning** impara uno spazio in cui due versioni modificate della stessa immagine sono vicine e immagini diverse sono lontane. Il risultato è un **embedding**: un vettore continuo in cui oggetti simili sono punti vicini. Ci si fa ricerca dei vicini, raccomandazione, retrieval, ricerca semantica, LLM, e anche clustering.

> [!info] Livello di dettaglio
> Quattro slide di sole figure: è un ponte verso il modulo 2 (deep learning). All'orale servono le idee, non le architetture.

---

## 1. Dalle feature alle rappresentazioni
([[21_clustering.pdf#page=30|slide 30]])

| ML tradizionale | Representation learning moderno |
|---|---|
| dati grezzi → **feature progettate a mano** → modello ML classico | dati grezzi → **rete neurale** → **rappresentazione appresa** → predizione |
| feature progettate da umani | impara rappresentazioni utili dai dati |
| flessibilità limitata | più flessibile |
| può non generalizzare bene | generalizza meglio |

Nella figura, a destra, la rappresentazione appresa raggruppa già da sola cani, auto, aerei, sedie: nello spazio appreso le classi formano **cluster**. È il legame con il resto della lezione: con una buona rappresentazione anche k-means funziona bene.

---

## 2. Autoencoder
([[21_clustering.pdf#page=31|slide 31]])

**Figura**: input (una cifra "2" scritta a mano) → **encoder** (strati sempre più piccoli: *compressione*) → **rappresentazione latente** (pochi numeri) → **decoder** (strati sempre più grandi: *ricostruzione*) → ricostruzione della cifra.

**Representation learning**: la rete è addestrata a **ricostruire il proprio input** $x\to\hat x$ comprimendo l'informazione in una **rappresentazione latente a bassa dimensione**.
- L'encoder impara **feature compatte**.
- Il decoder **ricostruisce** l'input.
- **Non servono etichette**: il "target" è l'input stesso.

In formule (non nelle slide): encoder $\mathbf z=f_\theta(\mathbf x)$, decoder $\hat{\mathbf x}=g_\phi(\mathbf z)$, con $\dim\mathbf z\ll\dim\mathbf x$ (il **collo di bottiglia**). Si minimizza l'errore di ricostruzione
$$
\min_{\theta,\phi}\sum_i\lVert\mathbf x_i-g_\phi(f_\theta(\mathbf x_i))\rVert^2
$$
Il collo di bottiglia è essenziale: se il latente fosse grande quanto l'input, la rete potrebbe imparare la funzione identità senza imparare nulla di utile.

> [!note] Legame con PCA (non nelle slide)
> Un autoencoder con encoder e decoder **lineari** e errore quadratico impara lo **stesso sottospazio della PCA**. Con strati non lineari è una sua generalizzazione non lineare: il latente può seguire una varietà curva.

---

## 3. Contrastive learning
([[21_clustering.pdf#page=32|slide 32]])

**Figura**: ogni immagine (cane, auto, sedia) viene trasformata con due **augmentation casuali** A e B (ritaglio, colori, luce, ...). Entrambe passano per lo **stesso encoder** $f$ (pesi condivisi) e diventano due embedding.
- **Coppia positiva** (due versioni della stessa immagine): gli embedding vengono **avvicinati** (attrazione).
- **Coppia negativa** (immagini diverse): gli embedding vengono **allontanati** (repulsione).

**Imparare per confronto**: il contrastive learning scopre uno spazio di embedding in cui esempi simili sono vicini ed esempi diversi sono lontani.

Perché funziona senza etichette (non nelle slide): le augmentation definiscono cosa **non** deve contare (posizione, colore, luce); l'encoder è costretto a ignorare queste variazioni e a codificare il contenuto. La loss tipica (InfoNCE, usata ad esempio in SimCLR e CLIP) è una softmax che, per ogni esempio, deve riconoscere il suo positivo tra tutti i negativi del batch, usando come punteggio la cosine similarity ([[02 Misure di dissimilarità]]).

---

## 4. Embedding
([[21_clustering.pdf#page=33|slide 33]])

**Definizione**: un **embedding** è una rappresentazione vettoriale continua in cui **oggetti simili sono mappati in punti vicini**.

**Figura**: in uno spazio 2D cani e lupi stanno vicini, come gatti, auto e camion; aerei e cavalli altrove. La vicinanza riflette la somiglianza semantica.

**Applicazioni**:
- ricerca dei vicini più prossimi (*nearest neighbor search*);
- raccomandazione;
- retrieval (recupero di immagini o documenti);
- LLM (le parole e i token sono embedding);
- ricerca semantica (cercare per significato, non per parole uguali).

Legame con il resto della lezione: su uno spazio di embedding si possono applicare direttamente **k-means** o il clustering **gerarchico**, e lo si **visualizza** con t-SNE o UMAP (nota 07). La similarità tipica tra embedding è il **coseno**.

> [!question] Autoverifica
> 1. Perché un autoencoder non richiede etichette? → il target da ricostruire è l'input stesso.
> 2. Perché serve il collo di bottiglia? → senza, la rete potrebbe imparare l'identità; la compressione la obbliga a tenere solo l'informazione essenziale.
> 3. Cos'è una coppia positiva nel contrastive learning? → due augmentation diverse della stessa immagine.
> 4. Cos'è un embedding? → un vettore continuo in cui oggetti simili sono vicini.
