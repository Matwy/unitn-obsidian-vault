---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima del clustering
Indice: [[00 Indice Clustering]] · Slide: [[21_clustering.pdf]]

> [!info] Come usare questo file
> La lezione usa quattro blocchi di strumenti: (1) **norme e distanze** tra vettori; (2) il fatto che la **media** è il punto che minimizza la somma dei quadrati, che regge sia k-means sia l'M-step di EM; (3) **Gaussiana, teorema di Bayes e valore atteso** per l'E-step; (4) **massima verosimiglianza** con il logaritmo e la derivata posta a zero. In fondo due righe su covarianza e autovettori (PCA) e su cosa sia una rete neurale (autoencoder).

---

## 1. Norme e distanze
Per $\mathbf x\in\mathbb R^d$:
- **Norma euclidea**: $\lVert\mathbf x\rVert=\sqrt{\sum_{i=1}^dx_i^2}=\sqrt{\mathbf x^T\mathbf x}$.
- **Distanza euclidea**: $\lVert\mathbf x-\mathbf x'\rVert$; al quadrato $\lVert\mathbf x-\mathbf x'\rVert^2=\sum_i(x_i-x_i')^2$.
- **Prodotto scalare e angolo**: $\mathbf x^T\mathbf x'=\lVert\mathbf x\rVert\,\lVert\mathbf x'\rVert\cos\theta$, quindi $\cos\theta=\dfrac{\mathbf x^T\mathbf x'}{\lVert\mathbf x\rVert\lVert\mathbf x'\rVert}$ (è la cosine similarity della slide 4).
- Una **metrica** $d$ soddisfa: $d\ge0$, $d(\mathbf x,\mathbf x')=0\iff\mathbf x=\mathbf x'$, simmetria, disuguaglianza triangolare $d(\mathbf x,\mathbf z)\le d(\mathbf x,\mathbf y)+d(\mathbf y,\mathbf z)$.
- Distanza al quadrato con soli prodotti scalari: $\lVert\mathbf x-\mathbf x'\rVert^2=\mathbf x^T\mathbf x-2\mathbf x^T\mathbf x'+\mathbf x'^T\mathbf x'$ (già usata in [[00a Prerequisiti Kernel Machines#2. Prodotto scalare, norma, distanza|Kernel Machines]]; permette un k-means con kernel).

---

## 2. La media minimizza la somma dei quadrati
**Fatto chiave** per k-means: dato un insieme di punti $D=\{\mathbf x_1,\dots,\mathbf x_n\}$, il punto $\mathbf c$ che minimizza
$$
J(\mathbf c)=\sum_{\mathbf x\in D}\lVert\mathbf x-\mathbf c\rVert^2
$$
è la **media campionaria** $\boldsymbol\mu=\frac1n\sum_{\mathbf x\in D}\mathbf x$.

**Dimostrazione** (derivata a zero): $\nabla_{\mathbf c}J=\sum_{\mathbf x\in D}-2(\mathbf x-\mathbf c)=-2\big(\sum\mathbf x-n\mathbf c\big)=\mathbf 0\Rightarrow\mathbf c=\frac1n\sum\mathbf x$. È un minimo perché $J$ è una parabola (convessa) in $\mathbf c$.

**Versione pesata** (serve nell'M-step di EM): con pesi $w_i\ge0$,
$$
\arg\min_c\sum_iw_i(x_i-c)^2=\frac{\sum_iw_ix_i}{\sum_iw_i}
\qquad\text{(media pesata)}
$$
stessa dimostrazione: $-2\sum_iw_i(x_i-c)=0$.

Esempio: $\{1,2,3\}$ → media 2, somma dei quadrati $1+0+1=2$. Con $c=2.5$ verrebbe $2.25+0.25+0.25=2.75>2$.

---

## 3. Gaussiana univariata
$$
\mathcal N(x\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\Big(-\frac{(x-\mu)^2}{2\sigma^2}\Big)
$$
- Il fattore davanti dipende solo da $\sigma$: se tutte le Gaussiane hanno **la stessa $\sigma$** (come nelle slide), nei rapporti si semplifica e restano solo gli esponenziali.
- $\ln\mathcal N(x\mid\mu,\sigma^2)=-\tfrac12\ln(2\pi\sigma^2)-\dfrac{(x-\mu)^2}{2\sigma^2}$: massimizzare la log-densità in $\mu$ significa **minimizzare $(x-\mu)^2$**. È il ponte tra EM e k-means.
- Per la versione multivariata con covarianza $\Sigma$: [[04 Modelli statistici e modello Gaussiano]] e [[05 Appendice - ML della Gaussiana multivariata]].

---

## 4. Mixture di distribuzioni e teorema di Bayes
Una **mixture** di $k$ componenti ha densità
$$
p(x)=\sum_{j=1}^k\pi_j\,p(x\mid j),\qquad \pi_j\ge0,\ \sum_j\pi_j=1
$$
Interpretazione generativa: prima scegli la componente $j$ con probabilità $\pi_j$, poi generi $x$ da $p(x\mid j)$.

**Probabilità a posteriori della componente** (Bayes):
$$
P(j\mid x)=\frac{\pi_j\,p(x\mid j)}{\sum_{l=1}^k\pi_l\,p(x\mid l)}
$$
Con componenti **equiprobabili** ($\pi_j=1/k$) i $\pi$ si semplificano: $P(j\mid x)=p(x\mid j)/\sum_lp(x\mid l)$. È esattamente la formula di $E[z_{ij}]$ nelle slide 10 e 14.

Nella parte 1: [[08 EM Algorithm]] (sezione "Esempio tipico: mixture di Gaussiane").

---

## 5. Variabili indicatrici e valore atteso
- Una variabile **binaria** $z\in\{0,1\}$ ha $E[z]=0\cdot P(z=0)+1\cdot P(z=1)=P(z=1)$. **Il valore atteso di un'indicatrice è la probabilità dell'evento.** Per questo $E[z_{ij}]$ = probabilità che $x_i$ venga dalla Gaussiana $j$.
- **Codifica one-hot**: $z_{i1},\dots,z_{ik}$ con esattamente un 1. Allora $\sum_jz_{ij}f_j=f_{j^*}$ (seleziona il termine della componente vera) e $\sum_jE[z_{ij}]=1$.
- **Linearità del valore atteso**: $E[aX+bY+c]=aE[X]+bE[Y]+c$, anche se $X,Y$ non sono indipendenti. Se un'espressione è **lineare nelle $z_{ij}$**, il suo valore atteso si ottiene sostituendo $z_{ij}\to E[z_{ij}]$. È il passaggio chiave della slide 14.

---

## 6. Massima verosimiglianza
Con dati i.i.d. $x_1,\dots,x_n$ e parametri $h$:
$$
h_{ML}=\arg\max_h\prod_ip(x_i\mid h)=\arg\max_h\sum_i\ln p(x_i\mid h)
$$
- Il **logaritmo** trasforma prodotti in somme ed è crescente, quindi non sposta il massimo.
- $\arg\max_h\big(-f(h)\big)=\arg\min_hf(h)$; le costanti additive e i fattori positivi non cambiano l'argmax.
- Ricetta: derivata rispetto al parametro, poni uguale a zero, risolvi.
- Esempio: ML della media di una Gaussiana con $\sigma$ nota = media campionaria (§2 + §3). Visto in [[03 Maximum Likelihood Estimation]] e [[01 ML, MAP e stima Bayesiana completa]].

---

## 7. Per la seconda parte della lezione
- **Covarianza e autovettori** (PCA): la matrice di covarianza $\Sigma=\frac1n\sum_i(\mathbf x_i-\boldsymbol\mu)(\mathbf x_i-\boldsymbol\mu)^T$ è simmetrica p.s.d.; i suoi **autovettori** sono le direzioni principali, gli **autovalori** la varianza lungo ognuna. Ripasso completo: [[06 PCA - Principal Component Analysis]].
- **Grafo dei vicini** ($k$-NN graph): ogni punto collegato ai suoi $k$ vicini più prossimi. Base di UMAP. Vicini più prossimi: [[06 Stima non parametrica e K-NN]].
- **Rete neurale** (autoencoder): una funzione parametrica $f_\theta$ fatta di strati (prodotto per matrice + non linearità), addestrata minimizzando una loss con discesa del gradiente. Basta questo; i dettagli sono nel modulo 2 ([[DeepLearning.pdf]]).
