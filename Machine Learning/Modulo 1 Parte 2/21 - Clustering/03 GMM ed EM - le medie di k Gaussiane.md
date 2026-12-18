---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – GMM ed EM: le medie di k Gaussiane
Slide: [[21_clustering.pdf#page=6|6]]–[[21_clustering.pdf#page=10|10]] · Indice: [[00 Indice Clustering]] · Prima: [[02 Misure di dissimilarità]] · Dopo: [[04 EM formale e derivazione]]

> [!abstract] In breve
> Un **Gaussian Mixture Model** (GMM) vede i dati come generati da $k$ Gaussiane: ogni cluster è una Gaussiana. La massima verosimiglianza diretta non si può fare perché **non sappiamo quale Gaussiana ha generato ogni esempio**. **EM** alterna: (E) calcola, con i parametri attuali, la **probabilità** che ogni esempio venga da ogni Gaussiana; (M) ristima i parametri come se quelle probabilità fossero vere, cioè con **medie pesate**. Rispetto a k-means l'assegnamento è **soft**; con varianza che tende a 0 si ritrova esattamente k-means.

---

## 1. Il modello
([[21_clustering.pdf#page=6|slide 6]])

**Setting**:
- si raggruppano gli esempi con una **mixture di Gaussiane**;
- il **numero di Gaussiane** è dato;
- si stimano la **media** e, se serve, la **varianza** di ogni Gaussiana.

Densità del modello (forma generale, non scritta nelle slide):
$$
p(\mathbf x)=\sum_{j=1}^k\pi_j\,\mathcal N(\mathbf x\mid\boldsymbol\mu_j,\Sigma_j)
$$
con pesi di mixture $\pi_j$ (somma 1), medie $\boldsymbol\mu_j$ e covarianze $\Sigma_j$.

### La figura: quattro tipi di covarianza
La slide mostra il dataset **Iris** (tre specie: setosa, versicolor, virginica) con quattro GMM a 3 componenti, che differiscono per la forma consentita alle covarianze (sono i valori di `covariance_type` in scikit-learn):

| Tipo | Covarianza | Forma dei cluster | Train / test acc. |
|---|---|---|---|
| spherical | $\Sigma_j=\sigma_j^2I$ | cerchi, raggio diverso per cluster | 90.2 / 86.8 |
| diag | $\Sigma_j$ diagonale | ellissi allineate agli assi | 93.8 / 86.8 |
| tied | $\Sigma_j=\Sigma$ uguale per tutti | ellissi uguali, inclinate | 99.1 / 94.7 |
| full | $\Sigma_j$ qualsiasi | ellissi libere | 87.5 / 94.7 |

Più parametri = cluster più flessibili, ma più rischio di overfitting e più dati necessari. L'accuracy si misura confrontando i cluster con le specie vere, che l'algoritmo non ha usato.

---

## 2. Perché serve EM
([[21_clustering.pdf#page=7|slide 7]])

- La **massima verosimiglianza** non si può applicare direttamente perché **l'assegnamento degli esempi ai cluster è sconosciuto**. Se sapessi che $x_i$ viene dalla Gaussiana $j$, stimerei $\mu_j$ come media degli esempi della Gaussiana $j$. Ma non lo so.
- Approccio **Expectation-Maximization**:
  1. calcola l'**assegnamento atteso** dei cluster con i parametri attuali;
  2. stima i parametri dato l'assegnamento;
  3. ripeti.

È lo stesso schema di k-means (assegna, poi aggiorna), ma l'assegnamento è una **probabilità** invece di una scelta netta.

---

## 3. Il caso delle slide: medie di k Gaussiane univariate
([[21_clustering.pdf#page=8|slide 8]])

- Si osserva un dataset $x_1,\dots,x_n$ (numeri reali).
- Per ogni esempio $x_i$ l'assegnamento al cluster è modellato da $k$ variabili **latenti** (non osservate) binarie $z_{i1},\dots,z_{ik}$:
$$
z_{ij}=\begin{cases}1&\text{se la Gaussiana } j \text{ ha generato } x_i\\0&\text{altrimenti}\end{cases}
$$
  (esattamente una $z_{ij}$ vale 1 per ogni $i$: codifica one-hot).
- I parametri da stimare sono le sole **medie** $\mu_1,\dots,\mu_k$.
- Tutte le Gaussiane hanno la **stessa varianza** $\sigma^2$, **nota**.
- Implicitamente (non detto nelle slide) le Gaussiane sono **equiprobabili**: $\pi_j=1/k$.

---

## 4. L'algoritmo
([[21_clustering.pdf#page=9|slide 9]]–[[21_clustering.pdf#page=10|10]])

1. Inizializza $h=\langle\mu_1,\dots,\mu_k\rangle$.
2. Ripeti finché la variazione della verosimiglianza scende sotto una soglia:
   - **E-step**: calcola il valore atteso $E[z_{ij}]$ di ogni variabile latente, assumendo vera l'ipotesi attuale $h$;
   - **M-step**: calcola una nuova ipotesi di massima verosimiglianza $h'=\langle\mu_1',\dots,\mu_k'\rangle$ assumendo che le variabili latenti valgano i loro valori attesi appena calcolati. Poi $h\leftarrow h'$.

**E-step**. Il valore atteso di $z_{ij}$ è la probabilità che $x_i$ sia stato generato dalla Gaussiana $j$ (valore atteso di un'indicatrice = probabilità, e poi Bayes con prior uniforme: [[00a Prerequisiti Clustering#4. Mixture di distribuzioni e teorema di Bayes|prerequisiti §4–5]]):
$$
\boxed{\;E[z_{ij}]=\frac{p(x_i\mid\mu_j)}{\sum_{l=1}^kp(x_i\mid\mu_l)}=\frac{\exp\!\big(-\frac{1}{2\sigma^2}(x_i-\mu_j)^2\big)}{\sum_{l=1}^k\exp\!\big(-\frac{1}{2\sigma^2}(x_i-\mu_l)^2\big)}\;}
$$
Il fattore $1/\sqrt{2\pi\sigma^2}$ è uguale per tutte le Gaussiane e si semplifica. $E[z_{ij}]$ si chiama anche **responsabilità** della Gaussiana $j$ per $x_i$; per ogni $i$ le responsabilità sommano a 1.

**M-step**. La media di massima verosimiglianza è la **media campionaria pesata**, con ogni esempio pesato dalla probabilità di essere stato generato dalla Gaussiana $j$:
$$
\boxed{\;\mu_j'=\frac{\sum_{i=1}^nE[z_{ij}]\,x_i}{\sum_{i=1}^nE[z_{ij}]}\;}
$$
La derivazione di entrambe le formule è nella nota 04.

> [!note] Confronto con k-means (non nelle slide)
> | | k-means | EM per GMM |
> |---|---|---|
> | Assegnamento | hard: $z_{ij}\in\{0,1\}$ | soft: $E[z_{ij}]\in[0,1]$ |
> | Aggiornamento | media degli assegnati | media pesata con $E[z_{ij}]$ |
> | Criterio | SSE | log-verosimiglianza |
> | Forma dei cluster | sferici | sferici (qui), ellittici con $\Sigma_j$ piena |
>
> **k-means come limite**: se $\sigma\to0$, nell'E-step l'esponenziale della media più vicina domina tutti gli altri, quindi $E[z_{ij}]\to1$ per la media più vicina e $\to0$ per le altre. L'E-step diventa il passo (a) di k-means e l'M-step il passo (b).

---

## 5. Esempio numerico
(Non nelle slide.) $X=\{1,2,3,7,9\}$, $k=2$, $\sigma=1$, medie iniziali $\mu_1=2$, $\mu_2=3$ (come in [[01 Setting e k-means#4. Esempio completo|01 §4]]).

**Iterazione 1 – E-step.** Con due Gaussiane la formula si semplifica. Dividendo numeratore e denominatore per il numeratore:
$$
E[z_{i1}]=\frac{1}{1+\exp\!\Big(\frac{(x_i-\mu_1)^2-(x_i-\mu_2)^2}{2}\Big)}
$$
Con $\mu_1=2$, $\mu_2=3$: $(x-2)^2-(x-3)^2=2x-5$, quindi $E[z_{i1}]=1/(1+e^{x_i-2.5})$.

| $x_i$ | 1 | 2 | 3 | 7 | 9 |
|---|---|---|---|---|---|
| $E[z_{i1}]$ | 0.818 | 0.622 | 0.378 | 0.011 | 0.0015 |
| $E[z_{i2}]$ | 0.182 | 0.378 | 0.622 | 0.989 | 0.9985 |

Il punto 2 sta proprio su $\mu_1$, ma $\mu_2$ è vicina: il punto è diviso circa 62/38 tra le due Gaussiane, non assegnato tutto a una.

**Iterazione 1 – M-step.**
$$
\mu_1'=\frac{0.818\cdot1+0.622\cdot2+0.378\cdot3+0.011\cdot7+0.0015\cdot9}{0.818+0.622+0.378+0.011+0.0015}=\frac{3.286}{1.830}\approx1.80
$$
$$
\mu_2'=\frac{\sum_iE[z_{i2}]x_i}{\sum_iE[z_{i2}]}=\frac{22-3.286}{5-1.830}=\frac{18.714}{3.170}\approx5.90
$$
(trucco: $E[z_{i2}]=1-E[z_{i1}]$, quindi i numeratori sommano a $\sum x_i=22$ e i denominatori a $n=5$).

**Iterazioni successive** (stessi calcoli):

| Iter. | $E[z_{i1}]$ per $1,2,3,7,9$ | $\mu_1$ | $\mu_2$ |
|---|---|---|---|
| 1 | 0.818, 0.622, 0.378, 0.011, 0.002 | 1.80 | 5.90 |
| 2 | 1.000, 0.9995, 0.970, 0.000, 0.000 | 1.99 | 7.93 |
| 3 | ≈1, ≈1, ≈1, ≈0, ≈0 | 2.00 | 8.00 |

Converge alla stessa soluzione di k-means, perché i gruppi sono ben separati rispetto a $\sigma=1$. Con $\sigma$ grande (es. $\sigma=5$) le responsabilità resterebbero più sfumate e le medie diverse.

> [!question] Autoverifica
> 1. Perché non si può fare direttamente la massima verosimiglianza? → non si sa quale Gaussiana ha generato ogni esempio (le $z_{ij}$ sono latenti).
> 2. Cosa rappresenta $E[z_{ij}]$? → la probabilità a posteriori che $x_i$ sia stato generato dalla Gaussiana $j$, dati i parametri attuali.
> 3. Somma su $j$ di $E[z_{ij}]$? → 1.
> 4. In che senso k-means è un caso particolare? → è EM con varianze uguali e $\sigma\to0$: le responsabilità diventano 0/1.
