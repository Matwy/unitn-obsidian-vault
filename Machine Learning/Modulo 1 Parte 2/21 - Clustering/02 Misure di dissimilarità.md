---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Misure di (dis)similarità
Slide: [[21_clustering.pdf#page=4|4]] · Indice: [[00 Indice Clustering]] · Prima: [[01 Setting e k-means]] · Dopo: [[03 GMM ed EM - le medie di k Gaussiane]]

> [!abstract] In breve
> Il clustering dipende da cosa vuol dire "simili". Le slide danno tre misure: la **distanza euclidea**, la sua generalizzazione **di Minkowski** con esponente $p\ge1$, e la **cosine similarity**, che guarda solo l'angolo tra i vettori e ignora la lunghezza. Distanza = dissimilarità (piccola se simili), similarità = il contrario (grande se simili).

---

## 1. Le tre misure della slide
([[21_clustering.pdf#page=4|slide 4]])

**Distanza euclidea** in $\mathbb R^d$:
$$
d(\mathbf x,\mathbf x')=\sqrt{\sum_{i=1}^d(x_i-x_i')^2}
$$

**Metrica di Minkowski** per $p\ge1$:
$$
d(\mathbf x,\mathbf x')=\Big(\sum_{i=1}^d|x_i-x_i'|^p\Big)^{1/p}
$$
Casi particolari (non nelle slide):
- $p=1$: **Manhattan** (city block), $\sum_i|x_i-x_i'|$;
- $p=2$: **euclidea**;
- $p\to\infty$: **Chebyshev**, $\max_i|x_i-x_i'|$ (vince solo la coordinata con la differenza più grande).

Perché $p\ge1$: con $p<1$ non vale la disuguaglianza triangolare, quindi non è una metrica.

**Cosine similarity** (coseno dell'angolo tra i vettori):
$$
s(\mathbf x,\mathbf x')=\frac{\mathbf x^T\mathbf x'}{\lVert\mathbf x\rVert\,\lVert\mathbf x'\rVert}\in[-1,1]
$$
È una **similarità**: vale 1 se i vettori puntano nella stessa direzione, 0 se ortogonali, −1 se opposti. Non dipende dalla lunghezza: $s(\mathbf x,2\mathbf x)=1$. Per avere una dissimilarità si usa $1-s$.

---

## 2. Esempio numerico
(Non nelle slide.) $\mathbf x=(0,0)$, $\mathbf x'=(3,4)$:

| Misura | Calcolo | Valore |
|---|---|---|
| Manhattan ($p=1$) | $3+4$ | 7 |
| Euclidea ($p=2$) | $\sqrt{9+16}$ | 5 |
| $p=3$ | $(27+64)^{1/3}$ | ≈ 4.50 |
| Chebyshev ($p\to\infty$) | $\max(3,4)$ | 4 |

Più $p$ cresce, più la distanza si avvicina alla differenza massima.

Coseno: $\mathbf a=(1,0)$, $\mathbf b=(1,1)$, $\mathbf c=(10,10)$:
- $s(\mathbf a,\mathbf b)=\dfrac{1}{1\cdot\sqrt2}\approx0.71$ (angolo di 45°);
- $s(\mathbf b,\mathbf c)=1$ anche se la distanza euclidea è $\sqrt{162}\approx12.7$.

---

## 3. Quando usare quale (non nelle slide)
- **Euclidea**: feature numeriche con scale simili. È quella "naturale" per k-means (la media minimizza proprio la somma delle euclidee al quadrato).
- **Scalatura**: se una feature è in metri e un'altra in millimetri, la seconda domina la distanza. Prima di fare clustering si **standardizzano** le feature (media 0, varianza 1).
- **Manhattan**: più robusta agli outlier su singole coordinate.
- **Coseno**: dati in cui conta la **direzione** e non la lunghezza, tipicamente **documenti** come vettori di conteggi di parole: un documento lungo e uno corto sullo stesso argomento hanno vettori quasi paralleli ma lontani in euclidea. Vedi l'esempio in [[11 Unsupervised Learning#5. Issues con K-Means: la distanza|triennale]].
- Se i vettori sono **normalizzati** ($\lVert\mathbf x\rVert=1$), coseno ed euclidea sono legati: $\lVert\mathbf x-\mathbf x'\rVert^2=2-2\,s(\mathbf x,\mathbf x')$. Quindi k-means su vettori normalizzati raggruppa per angolo.

> [!question] Autoverifica
> 1. Che distanza si ottiene con Minkowski $p=1$? E con $p\to\infty$? → Manhattan; Chebyshev (massimo delle differenze).
> 2. $s((1,2),(2,4))$? → 1: i vettori sono paralleli.
> 3. Perché standardizzare le feature prima del clustering? → altrimenti le feature con scala grande dominano la distanza.
