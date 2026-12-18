---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
  - formulario
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame: Clustering
Indice: [[00 Indice Clustering]] · Slide: [[21_clustering.pdf]]

## Formule
### k-means e distanze
| Cosa | Formula | Nota |
|---|---|---|
| Assegnamento | $c(\mathbf x)=\arg\min_i\lVert\mathbf x-\boldsymbol\mu_i\rVert$ | [[01 Setting e k-means\|01]] |
| Aggiornamento | $\boldsymbol\mu_i=\frac1{n_i}\sum_{\mathbf x\in D_i}\mathbf x$ | 01 |
| SSE | $E=\sum_{i=1}^k\sum_{\mathbf x\in D_i}\lVert\mathbf x-\boldsymbol\mu_i\rVert^2$ | 01 |
| Euclidea | $\sqrt{\sum_i(x_i-x_i')^2}$ | [[02 Misure di dissimilarità\|02]] |
| Minkowski ($p\ge1$) | $\big(\sum_i\lvert x_i-x_i'\rvert^p\big)^{1/p}$; $p=1$ Manhattan, $p\to\infty$ max | 02 |
| Coseno | $\mathbf x^T\mathbf x'/(\lVert\mathbf x\rVert\lVert\mathbf x'\rVert)$ | 02 |

### GMM ed EM
| Cosa | Formula | Nota |
|---|---|---|
| Latenti | $z_{ij}=1$ se la Gaussiana $j$ ha generato $x_i$ | [[03 GMM ed EM - le medie di k Gaussiane\|03]] |
| E-step | $E[z_{ij}]=\dfrac{\exp(-\frac{1}{2\sigma^2}(x_i-\mu_j)^2)}{\sum_l\exp(-\frac{1}{2\sigma^2}(x_i-\mu_l)^2)}$ | 03 |
| M-step | $\mu_j'=\sum_iE[z_{ij}]x_i\big/\sum_iE[z_{ij}]$ | 03 |
| Due Gaussiane, $\sigma=1$ | $E[z_{i1}]=1/\big(1+\exp\frac{(x_i-\mu_1)^2-(x_i-\mu_2)^2}{2}\big)$ | 03 |
| Funzione $Q$ | $Q(h';h)=E_Z[\ln p(X,Z\mid h')\mid h,X]$ | [[04 EM formale e derivazione\|04]] |
| M-step generico | $h\leftarrow\arg\max_{h'}Q(h';h)$ | 04 |
| Verosim. dati completi | $p(x_i,\mathbf z_i\mid h')=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\big(-\sum_jz_{ij}\frac{(x_i-\mu_j')^2}{2\sigma^2}\big)$ | 04 |
| $Q$ esplicita | $\sum_i\big(\ln\frac1{\sqrt{2\pi\sigma^2}}-\sum_jE[z_{ij}]\frac{(x_i-\mu_j')^2}{2\sigma^2}\big)$ | 04 |
| Equivalente | $\arg\min_{h'}\sum_i\sum_jE[z_{ij}](x_i-\mu_j')^2$ | 04 |
| GMM generale | $\pi_j=N_j/n$, $\boldsymbol\mu_j=\frac1{N_j}\sum\gamma_{ij}\mathbf x_i$, $\Sigma_j=\frac1{N_j}\sum\gamma_{ij}(\mathbf x_i-\boldsymbol\mu_j)(\cdot)^T$ | 04 §6 |

### Scegliere k
| Cosa | Formula | Nota |
|---|---|---|
| Elbow | SSE contro $k$, scegli il gomito | [[05 Scegliere k - elbow e silhouette\|05]] |
| Coesione | $a_i=\frac{1}{\lvert C\rvert}\sum_{j\in C}d(i,j)$ (standard: $\frac1{\lvert C\rvert-1}$, $j\ne i$) | 05 |
| Separazione | $b_i=\min_{C'\ne C}d(i,C')$ | 05 |
| Silhouette | $s_i=(b_i-a_i)/\max(a_i,b_i)\in[-1,1]$; scegli $k$ con media massima | 05 |

### Gerarchico
| Linkage | Formula | Nota |
|---|---|---|
| Single (nearest) | $\min_{\mathbf x\in D_i,\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | [[06 Clustering gerarchico\|06]] |
| Complete (farthest) | $\max_{\mathbf x\in D_i,\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | 06 |
| Average | $\frac1{n_in_j}\sum_{\mathbf x\in D_i}\sum_{\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | 06 |
| Medie | $\lVert\boldsymbol\mu_i-\boldsymbol\mu_j\rVert$ | 06 |

### Riduzione di dimensionalità e representation learning
| Metodo | Cosa preserva | Nota |
|---|---|---|
| PCA | varianza globale, lineare, out-of-sample sì | [[07 Riduzione di dimensionalità - PCA, t-SNE, UMAP\|07]] |
| t-SNE | vicinati locali, lento, out-of-sample no | 07 |
| UMAP | grafo dei vicini: locale + un po' di globale, scalabile | 07 |
| Autoencoder | $\min\sum_i\lVert\mathbf x_i-g(f(\mathbf x_i))\rVert^2$ con collo di bottiglia | [[08 Representation learning - autoencoder, contrastive, embedding\|08]] |
| Contrastive | positivi (augmentation della stessa immagine) vicini, negativi lontani | 08 |

---

## Domande d'esame (orale)
> [!question]- Descrivi k-means. Cosa minimizza? Converge?
> Fissato $k$, alterna assegnamento alla media più vicina e ricalcolo delle medie finché non cambiano. Minimizza la SSE con discesa a coordinate: entrambi i passi non la fanno salire, gli assegnamenti sono in numero finito → converge, ma a un minimo locale dipendente dall'inizializzazione. → [[01 Setting e k-means#3. Il criterio: somma degli errori quadratici (SSE)|01 §3]]

> [!question]- Quali misure di similarità conosci?
> Euclidea, Minkowski con $p\ge1$ (Manhattan, Chebyshev), coseno (solo angolo, utile per documenti). Importanza della standardizzazione. → [[02 Misure di dissimilarità|02]]

> [!question]- Cos'è un GMM e perché per stimarlo serve EM?
> Mixture di Gaussiane, una per cluster. La ML diretta non si può fare perché non si sa quale Gaussiana ha generato ogni esempio (variabili latenti $z_{ij}$). EM alterna assegnamento atteso (E) e stima ML con quegli assegnamenti (M). → [[03 GMM ed EM - le medie di k Gaussiane#2. Perché serve EM|03 §2]]

> [!question]- Ricava E-step e M-step per le medie di k Gaussiane con varianza nota.
> Verosimiglianza dei dati completi con $\sum_jz_{ij}(x_i-\mu_j)^2$ all'esponente; log → lineare nelle $z$; E-step: $z\to E[z]$, con $E[z_{ij}]$ = posterior via Bayes; M-step: minimi quadrati pesati, derivata a zero → media pesata. → [[04 EM formale e derivazione#3. Derivazione per le medie di k Gaussiane: la verosimiglianza|04 §3–5]]

> [!question]- Scrivi l'algoritmo EM generico.
> Dati osservati $X$, nascosti $Z$. E-step: $Q(h';h)=E_Z[\ln p(X,Z\mid h')\mid h,X]$. M-step: $h\leftarrow\arg\max_{h'}Q$. La verosimiglianza non diminuisce; massimo locale. → [[04 EM formale e derivazione#2. L'algoritmo generico|04 §2]]

> [!question]- Che rapporto c'è tra k-means ed EM?
> k-means è EM per GMM con varianze uguali e $\sigma\to0$: le responsabilità diventano 0/1 (assegnamento hard), la media pesata diventa la media degli assegnati. → [[03 GMM ed EM - le medie di k Gaussiane#4. L'algoritmo|03 §4]]

> [!question]- Come si sceglie il numero di cluster?
> La SSE scende sempre con $k$, quindi non si minimizza. Elbow: SSE contro $k$, si prende il gomito (ambiguo). Silhouette: $s_i=(b_i-a_i)/\max(a_i,b_i)$, si prende il $k$ con media massima. → [[05 Scegliere k - elbow e silhouette|05]]

> [!question]- Definisci il coefficiente di silhouette e interpretane il segno.
> $a_i$ = distanza media dal proprio cluster, $b_i$ = distanza media minima dagli altri cluster. $s\approx1$ ben assegnato, $\approx0$ sul confine, $<0$ assegnato male. Occhio al singleton (formula delle slide → $s=1$). → [[05 Scegliere k - elbow e silhouette#5. Il coefficiente di silhouette|05 §5]]

> [!question]- Descrivi il clustering gerarchico agglomerativo e i linkage.
> Si parte dai singoli, si fondono i due cluster più vicini fino a $k$ (o a una soglia). Il dendrogramma si taglia al livello voluto. Linkage: single (min, chaining, forme non convesse), complete (max, cluster compatti), average, distanza tra medie. → [[06 Clustering gerarchico|06]]

> [!question]- Confronta PCA, t-SNE e UMAP.
> PCA lineare, massima varianza, veloce, out-of-sample, preprocessing. t-SNE non lineare, vicinati locali, per visualizzazione, lento, distanze tra cluster non significative, niente out-of-sample. UMAP grafo dei vicini, locale + un po' di globale, veloce e scalabile. → [[07 Riduzione di dimensionalità - PCA, t-SNE, UMAP#4. Confronto|07 §4]]

> [!question]- Cos'è un autoencoder? E il contrastive learning?
> Autoencoder: encoder → latente piccolo → decoder, addestrato a ricostruire l'input, senza etichette. Contrastive: augmentation della stessa immagine vicine, immagini diverse lontane. Entrambi producono embedding, dove oggetti simili sono vicini. → [[08 Representation learning - autoencoder, contrastive, embedding|08]]

---

## Esercizi veloci
1. k-means su $\{0,1,5,6\}$ con $k=2$ e medie iniziali 0 e 1. → it. 1: $\{0\},\{1,5,6\}$, medie $0$ e $4$; it. 2: $\{0,1\},\{5,6\}$, medie $0.5$ e $5.5$; it. 3: stabile. SSE $=0.25\cdot4=1$.
2. EM, due Gaussiane, $\sigma=1$, $\mu_1=0$, $\mu_2=2$: responsabilità di $x=1$? → $0.5$ e $0.5$ (equidistante). Di $x=0$? → $1/(1+e^{-2})\approx0.881$ per la prima.
3. Silhouette standard del punto 3 nel clustering $\{1,2,3\},\{7,9\}$. → $a=1.5$, $b=5$, $s=0.7$.
4. Distanze single e complete tra $\{1,2\}$ e $\{5,9\}$. → single $3$, complete $8$; average $(4+8+3+7)/4=5.5$; medie $|1.5-7|=5.5$.
5. Minkowski tra $(1,1)$ e $(4,5)$ per $p=1,2,\infty$. → 7, 5, 4.
