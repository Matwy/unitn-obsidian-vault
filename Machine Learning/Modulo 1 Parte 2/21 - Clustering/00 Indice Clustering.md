---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 21 – Unsupervised Learning: Clustering

Slide: [[21_clustering.pdf]] (33 slide, versione online del 14/10/2026) · Lezione precedente: [[00 Indice Kernel Machines]] · Triennale: [[11 Unsupervised Learning]], [[12 Clustering]]

> [!abstract] In una riga
> Senza etichette si cercano **gruppi** (cluster) di esempi simili. **k-means** rappresenta ogni cluster con la sua media e alterna due passi: assegna ogni punto alla media più vicina, poi ricalcola le medie. Così fa scendere l'**errore quadratico** (SSE). Il **Gaussian Mixture Model** è la versione probabilistica: ogni cluster è una Gaussiana, l'assegnamento è *soft* e i parametri si stimano con **Expectation-Maximization** (EM), cioè alternando valore atteso delle variabili nascoste (E) e massima verosimiglianza (M). Il numero di cluster $k$ si sceglie con il **metodo del gomito** (elbow) o con la **silhouette**. Il **clustering gerarchico** costruisce invece un albero di cluster (dendrogramma) fondendo a ogni passo i due cluster più vicini. Chiudono la lezione la **riduzione di dimensionalità** (PCA, t-SNE, UMAP) e il **representation learning** (autoencoder, contrastive learning, embedding).

> [!warning] Slide aggiornate online
> La versione del 5/10 aveva 36 slide. Quella nuova (14/10, ora in `Slides/21_clustering.pdf`) ha lo stesso contenuto con un nuovo template, ma **toglie le 3 slide su Kernel Density Estimation** ("From Points to Density", "Bandwidth Selection", "Histogram or KDE?"). Erano solo figure, e la KDE (Parzen) è già in [[07 Parzen Windows]]. I numeri di slide in questi appunti si riferiscono alla versione nuova.

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre quella pagina del PDF.

> [!tip] Parti da qui
> Il cuore della lezione è **01** (k-means), **03** (EM sull'esempio delle medie) e **04** (EM formale): all'orale la derivazione di E-step e M-step per le medie di $k$ Gaussiane è la domanda più probabile. Hai già visto EM nella parte 1, in [[08 EM Algorithm]]: qui è la stessa idea scritta con la funzione $Q$. Le slide 26–33 (riduzione di dimensionalità e representation learning) sono soprattutto figure e idee, senza formule.

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Clustering]] | – |
| 1 | [[01 Setting e k-means]] | 2–3, 5 |
| 2 | [[02 Misure di dissimilarità]] | 4 |
| 3 | [[03 GMM ed EM - le medie di k Gaussiane]] | 6–10 |
| 4 | [[04 EM formale e derivazione]] | 11–15 |
| 5 | [[05 Scegliere k - elbow e silhouette]] | 16–21 |
| 6 | [[06 Clustering gerarchico]] | 22–25 |
| 7 | [[07 Riduzione di dimensionalità - PCA, t-SNE, UMAP]] | 26–29 |
| 8 | [[08 Representation learning - autoencoder, contrastive, embedding]] | 30–33 |
| ★ | [[99 Formulario e domande Clustering]] | ripasso |

## Mappa della lezione
```mermaid
graph TD
  U[Unsupervised learning<br/>niente etichette] --> KM[k-means<br/>01]
  D[Misure di distanza<br/>02] --> KM
  KM --> SSE[Criterio SSE<br/>01]
  KM -->|versione soft,<br/>probabilistica| GMM[GMM + EM<br/>03]
  GMM --> EMF[EM formale:<br/>funzione Q, 04]
  SSE --> K[Scegliere k:<br/>elbow, silhouette 05]
  U --> H[Clustering gerarchico<br/>dendrogramma 06]
  D --> H
  U --> DR[Riduzione di dim.<br/>PCA, t-SNE, UMAP 07]
  DR --> RL[Representation learning<br/>autoencoder, contrastive 08]
```

## Esempio che uso in tutti gli appunti (non nelle slide)
Cinque numeri sulla retta reale:
$$
X=\{1,\ 2,\ 3,\ 7,\ 9\}
$$
A occhio ci sono due gruppi, $\{1,2,3\}$ e $\{7,9\}$. Risultati (ricavati nei vari file):

| Metodo | Risultato | Dove |
|---|---|---|
| k-means, $k=2$, medie iniziali 2 e 3 | converge in 2 passi a $\mu_1=2$, $\mu_2=8$, SSE $=4$ | [[01 Setting e k-means#4. Esempio completo|01 §4]] |
| EM, $k=2$, $\sigma=1$, stesse medie iniziali | $\mu\approx(1.80,\ 5.90)$ poi $(1.99,\ 7.93)$ poi $(2,\ 8)$ | [[03 GMM ed EM - le medie di k Gaussiane#5. Esempio numerico|03 §5]] |
| Elbow | SSE: 47.2, 4, 2, 0.5, 0 per $k=1..5$ → gomito a $k=2$ | [[05 Scegliere k - elbow e silhouette#3. Esempio - elbow|05 §3]] |
| Silhouette media | $0.727$ con $k=2$ contro $0.435$ con $k=3$ → $k=2$ | [[05 Scegliere k - elbow e silhouette#6. Esempio - silhouette|05 §6]] |
| Agglomerativo | tutti i linkage danno $\{1,2,3\}$ e $\{7,9\}$ a 2 cluster; cambia l'altezza delle fusioni | [[06 Clustering gerarchico#5. Esempio completo|06 §5]] |
