---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – Clustering gerarchico
Slide: [[21_clustering.pdf#page=22|22]]–[[21_clustering.pdf#page=25|25]] · Indice: [[00 Indice Clustering]] · Prima: [[05 Scegliere k - elbow e silhouette]] · Dopo: [[07 Riduzione di dimensionalità - PCA, t-SNE, UMAP]]

> [!abstract] In breve
> Invece di una sola partizione si costruisce una **gerarchia** di cluster, disegnata come **dendrogramma**. Due approcci: **top-down** (divisivo: parti da un cluster unico e lo spezzi) e **bottom-up** (agglomerativo: parti da $n$ singoli e fondi). L'algoritmo agglomerativo fonde a ogni passo i **due cluster più vicini**. "Vicini" dipende dal **linkage**: distanza minima (nearest neighbour, *single*), massima (farthest neighbour, *complete*), media (*average*) o distanza tra le medie.

---

## 1. Il setting
([[21_clustering.pdf#page=22|slide 22]])

- Il clustering **non deve per forza essere piatto**.
- Spesso il raggruppamento naturale è **gerarchico**: tassonomia biologica (specie → genere → famiglia), tassonomia di argomenti (sport → calcio → serie A).
- Sugli esempi si può costruire una **gerarchia di cluster**.
- **Top-down** (divisivo):
  - si parte da un unico cluster con tutti gli esempi;
  - si dividono ricorsivamente i cluster in sottocluster.
- **Bottom-up** (agglomerativo):
  - si parte da $n$ cluster formati dai singoli esempi (*singleton*);
  - si aggregano ricorsivamente coppie di cluster.

Vantaggio: **non serve fissare $k$ in anticipo**. Si costruisce l'intera gerarchia e poi la si "taglia" al livello voluto.

---

## 2. Il dendrogramma
([[21_clustering.pdf#page=23|slide 23]])

Il **dendrogramma** è l'albero delle fusioni. In basso (nella figura in alto) le foglie $\mathbf x_1,\dots,\mathbf x_8$; ogni nodo interno è una fusione; l'**altezza** del nodo è la similarità (o la distanza) a cui avviene la fusione, letta sulla scala a destra (*similarity scale*, da 100 a 0).

Lettura della figura:
- prime fusioni a similarità alta: $\{\mathbf x_6,\mathbf x_7\}$ (~85) e $\{\mathbf x_2,\mathbf x_3\}$ (~82);
- poi $\{\mathbf x_4,\mathbf x_5\}$ (~67), che si unisce a $\{\mathbf x_6,\mathbf x_7\}$ (~63);
- $\mathbf x_1$ si unisce a $\{\mathbf x_2,\mathbf x_3\}$ (~47); $\mathbf x_8$ a $\{\mathbf x_4,\dots,\mathbf x_7\}$ (~42);
- fusione finale a ~34.

**Tagliare** il dendrogramma con una linea orizzontale dà una partizione: il numero di rami tagliati è il numero di cluster. Un taglio a similarità 50 dà 4 cluster, perché $\mathbf x_1$ (fusione a ~47) e $\mathbf x_8$ (~42) non sono ancora uniti a nessuno: $\{\mathbf x_1\},\{\mathbf x_2,\mathbf x_3\},\{\mathbf x_4,\mathbf x_5,\mathbf x_6,\mathbf x_7\},\{\mathbf x_8\}$.

> [!note] Le etichette $k$ della figura
> Le frecce $k=1,\dots,8$ indicano il **livello** (il passo dell'algoritmo), come nel libro di Duda–Hart da cui viene la figura, **non** il numero di cluster. Al livello $k=1$ ci sono 8 singleton; a ogni livello avviene una fusione, quindi al livello $k$ ci sono $n-k+1=9-k$ cluster, e al livello 8 un unico cluster.

---

## 3. Algoritmo agglomerativo
([[21_clustering.pdf#page=24|slide 24]])

1. **Inizializza**:
   - numero finale di cluster $k$ (es. $k=1$ per costruire tutta la gerarchia);
   - numero attuale di cluster $\hat k=n$;
   - cluster iniziali $D_i=\{\mathbf x_i\}$, $i\in1,\dots,n$.
2. **Finché** $\hat k>k$:
   - (a) trova la coppia di cluster più vicini $D_i,D_j$;
   - (b) fondi $D_i$ e $D_j$;
   - (c) aggiorna $\hat k=\hat k-1$.

**Nota**: come criterio di stop si può usare anche una **soglia sulla similarità**: ci si ferma quando i due cluster più vicini sono comunque troppo distanti.

Costo (non nelle slide): con la matrice delle distanze tra cluster aggiornata a ogni passo, $O(n^2)$ memoria e $O(n^3)$ tempo nella versione semplice ($n-1$ fusioni, ognuna cerca il minimo su $O(n^2)$ coppie). Si scende a $O(n^2\log n)$ con una coda di priorità. Non scala a dataset molto grandi.

---

## 4. Misure di distanza tra cluster (linkage)
([[21_clustering.pdf#page=25|slide 25]])

| Nome | Formula | Comportamento (non nelle slide) |
|---|---|---|
| **Nearest-neighbour** (single linkage) | $d_{min}(D_i,D_j)=\min_{\mathbf x\in D_i,\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | basta una coppia vicina: segue forme allungate e non convesse, ma crea "catene" (*chaining*) che uniscono gruppi diversi tramite punti intermedi |
| **Farthest-neighbour** (complete linkage) | $d_{max}(D_i,D_j)=\max_{\mathbf x\in D_i,\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | tutte le coppie devono essere vicine: cluster compatti, di diametro simile; sensibile agli outlier |
| **Average distance** (average linkage) | $d_{avg}(D_i,D_j)=\frac{1}{n_in_j}\sum_{\mathbf x\in D_i}\sum_{\mathbf x'\in D_j}\lVert\mathbf x-\mathbf x'\rVert$ | via di mezzo tra i due |
| **Distanza tra le medie** | $d_{mean}(D_i,D_j)=\lVert\boldsymbol\mu_i-\boldsymbol\mu_j\rVert$ | costa poco (si confrontano solo i centroidi); simile in spirito a k-means |

Single linkage è legato al **minimum spanning tree**: le fusioni sono gli archi dell'MST in ordine di peso crescente.

---

## 5. Esempio completo
(Non nelle slide.) $X=\{1,2,3,7,9\}$. Distanze tra punti consecutivi: $1\!-\!2:1$, $2\!-\!3:1$, $3\!-\!7:4$, $7\!-\!9:2$.

**Single linkage**
1. $\{1\}+\{2\}$ a distanza 1 (parità con $2\!-\!3$; scelgo la prima).
2. $\{1,2\}+\{3\}$: $d_{min}=|2-3|=1$.
3. $\{7\}+\{9\}$: 2.
4. $\{1,2,3\}+\{7,9\}$: $d_{min}=|3-7|=4$.

**Complete linkage**
1. $\{1\}+\{2\}$: 1.
2. Candidati: $\{1,2\}$–$\{3\}$: $d_{max}=|1-3|=2$; $\{7\}$–$\{9\}$: 2. Parità: fondo entrambi, a 2.
3. $\{1,2,3\}+\{7,9\}$: $d_{max}=|1-9|=8$.

**Average linkage**
1. $\{1\}+\{2\}$: 1.
2. $\{1,2\}$–$\{3\}$: $(2+1)/2=1.5$ → fondo.
3. $\{7\}+\{9\}$: 2.
4. $\{1,2,3\}$–$\{7,9\}$: $\frac{(6+8)+(5+7)+(4+6)}{6}=\frac{36}{6}=6$.

**Distanza tra le medie**: come average fino al passo 3 ($|1.5-3|=1.5$), poi $|2-8|=6$.

| Linkage | Altezze delle fusioni | Taglio a 2 cluster |
|---|---|---|
| single | 1, 1, 2, 4 | $\{1,2,3\},\{7,9\}$ |
| complete | 1, 2, 2, 8 | $\{1,2,3\},\{7,9\}$ |
| average | 1, 1.5, 2, 6 | $\{1,2,3\},\{7,9\}$ |
| medie | 1, 1.5, 2, 6 | $\{1,2,3\},\{7,9\}$ |

Qui i gruppi sono così netti che tutti i linkage concordano; cambiano solo le altezze. In generale i linkage danno alberi diversi.

> [!question] Autoverifica
> 1. Differenza tra top-down e bottom-up? → divisivo (un cluster che si spezza) contro agglomerativo (singleton che si fondono).
> 2. Come si ottiene una partizione da un dendrogramma? → tagliandolo a una certa altezza (o fermando l'algoritmo a $k$ cluster o a una soglia di similarità).
> 3. Quale linkage soffre di chaining? → single (nearest neighbour).
> 4. Quale serve per cluster non convessi, come due spirali? → single linkage, perché basta che i punti siano collegati da una catena di vicini.
