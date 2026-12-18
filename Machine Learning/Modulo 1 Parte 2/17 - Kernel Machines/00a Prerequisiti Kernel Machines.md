---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima dei kernel
Indice: [[00 Indice Kernel Machines]] · Slide: [[17_kernel_machines.pdf]]

> [!info] Come usare questo file
> La lezione usa tre blocchi di strumenti: (1) il **duale della SVM** (lezione 15), perché è lì che compaiono i prodotti scalari; (2) un po' di **algebra lineare** su matrici simmetriche e semidefinite positive; (3) la **Gaussiana multivariata**, in particolare come si **condiziona**, per i Gaussian Process. In fondo due righe su grafi e stringhe per l'ultima parte.

---

## 1. Riepilogo dalla lezione 15 - il duale della SVM
Soft margin, forma duale ([[07 Il duale della soft margin SVM#5. Passo 4 – Il problema duale e il box constraint|lezione 15, nota 07 §5]]):
$$
\max_{\boldsymbol\alpha}\ \sum_{i=1}^m\alpha_i-\frac12\sum_{i,j=1}^m\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j
\qquad\text{s.a. } 0\le\alpha_i\le C,\ \ \sum_i\alpha_iy_i=0
$$
Funzione di decisione:
$$
f(\mathbf x)=\sum_{i=1}^m\alpha_iy_i\,\mathbf x_i^T\mathbf x+w_0,\qquad w_0=y_i-\sum_j\alpha_jy_j\,\mathbf x_j^T\mathbf x_i\ \text{ per un SV con }0<\alpha_i<C
$$
**Osservazione chiave**: i dati non compaiono mai da soli, **solo dentro prodotti scalari** $\mathbf x_i^T\mathbf x_j$ (nell'addestramento) e $\mathbf x_i^T\mathbf x$ (nella predizione). Anche il bias si calcola con soli prodotti scalari. Lo stesso vale per la versione duale di Pegasos ([[09 SVM su larga scala - Pegasos]]).

---

## 2. Prodotto scalare, norma, distanza
- $\mathbf x^T\mathbf x'=\sum_jx_jx'_j$; $\lVert\mathbf x\rVert^2=\mathbf x^T\mathbf x$.
- Distanza al quadrato espressa **solo con prodotti scalari**:
$$
\lVert\mathbf x-\mathbf x'\rVert^2=\mathbf x^T\mathbf x-2\,\mathbf x^T\mathbf x'+\mathbf x'^T\mathbf x'
$$
  Questo trucco serve due volte: nel kernel Gaussiano (slide 16) e per calcolare distanze nello spazio delle feature usando solo il kernel.
- Il prodotto scalare misura **similarità**: grande se i vettori puntano nella stessa direzione, 0 se ortogonali, negativo se opposti.

---

## 3. Matrici simmetriche e semidefinite positive
Sia $K$ una matrice $m\times m$ **simmetrica** ($K=K^T$).

- **Forma quadratica**: $\mathbf c^TK\mathbf c=\sum_{i,j}c_ic_jK_{ij}$ (un numero).
- $K$ è **semidefinita positiva** (p.s.d.) se $\mathbf c^TK\mathbf c\ge0$ per ogni $\mathbf c$; **definita positiva** se $>0$ per ogni $\mathbf c\ne\mathbf 0$.
- Tre caratterizzazioni equivalenti (per $K$ simmetrica):
  1. $\mathbf c^TK\mathbf c\ge0$ per ogni $\mathbf c$;
  2. tutti gli **autovalori** sono $\ge0$;
  3. esiste $B$ con $K=B^TB$.

> [!warning] Terminologia delle slide
> Le slide chiamano **"positive definite"** quella che in algebra lineare si chiama di solito **semidefinita positiva** ($\ge0$), e **"strictly positive definite"** la definita positiva ($>0$). Nella letteratura sui kernel è la convenzione standard. Negli appunti scrivo "p.d. (cioè p.s.d.)" quando può creare confusione.

**Perché 3 ⇒ 1** (una riga): $\mathbf c^TB^TB\mathbf c=(B\mathbf c)^T(B\mathbf c)=\lVert B\mathbf c\rVert^2\ge0$.

**Perché 2 ⇔ 1**: $K$ simmetrica si diagonalizza come $K=U\Lambda U^T$ con $U$ ortogonale. Posto $\mathbf z=U^T\mathbf c$: $\mathbf c^TK\mathbf c=\sum_k\lambda_kz_k^2$, che è $\ge0$ per ogni $\mathbf z$ se e solo se tutti i $\lambda_k\ge0$.

**Test rapidi per matrici 2×2** $\begin{pmatrix}a&b\\b&d\end{pmatrix}$: p.s.d. ⇔ $a\ge0$, $d\ge0$ e $ad-b^2\ge0$.

Conseguenze utili:
- la **diagonale** di una p.s.d. è $\ge0$ (prendi $\mathbf c=\mathbf e_i$);
- **somma** di p.s.d. è p.s.d.; **multiplo positivo** di p.s.d. è p.s.d.;
- una p.s.d. con autovalori tutti $>0$ è **invertibile**; aggiungere $\sigma^2I$ ($\sigma^2>0$) a una p.s.d. la rende definita positiva (autovalori $\lambda_k+\sigma^2>0$) → è il motivo per cui nei GP si inverte $K+\sigma_n^2I$ senza problemi.

Inversa 2×2: $\begin{pmatrix}a&b\\b&d\end{pmatrix}^{-1}=\dfrac{1}{ad-b^2}\begin{pmatrix}d&-b\\-b&a\end{pmatrix}$.

---

## 4. Gaussiana multivariata - marginali e condizionate
$\mathbf z\sim\mathcal N(\boldsymbol\mu,\Sigma)$ con $\Sigma$ simmetrica p.s.d. (la covarianza). Già vista in [[05 Appendice - ML della Gaussiana multivariata]].

- **Covarianza**: $\Sigma_{ij}=\operatorname{Cov}(z_i,z_j)=\mathbb E[(z_i-\mu_i)(z_j-\mu_j)]$. Ogni matrice di covarianza è p.s.d.: $\mathbf c^T\Sigma\mathbf c=\operatorname{Var}(\mathbf c^T\mathbf z)\ge0$.
- **Somma di indipendenti**: se $\mathbf f\sim\mathcal N(\mathbf 0,K)$ e $\boldsymbol\epsilon\sim\mathcal N(\mathbf 0,\sigma^2I)$ indipendenti, allora $\mathbf f+\boldsymbol\epsilon\sim\mathcal N(\mathbf 0,K+\sigma^2I)$ (le covarianze si sommano).
- **Covarianza e rumore indipendente**: $\operatorname{Cov}(f+\epsilon,g)=\operatorname{Cov}(f,g)+\underbrace{\operatorname{Cov}(\epsilon,g)}_{0}$.

### Condizionamento (la formula che regge i GP)
Spezzo il vettore in due blocchi:
$$
\begin{pmatrix}\mathbf a\\\mathbf b\end{pmatrix}\sim\mathcal N\!\left(\begin{pmatrix}\boldsymbol\mu_a\\\boldsymbol\mu_b\end{pmatrix},\begin{pmatrix}A&C\\C^T&B\end{pmatrix}\right)
\quad\Longrightarrow\quad
\mathbf b\mid\mathbf a\sim\mathcal N\big(\boldsymbol\mu_b+C^TA^{-1}(\mathbf a-\boldsymbol\mu_a),\ \ B-C^TA^{-1}C\big)
$$
Lettura:
- **media**: parto dalla media a priori $\boldsymbol\mu_b$ e la correggo in proporzione allo "scarto" osservato $\mathbf a-\boldsymbol\mu_a$; $C^TA^{-1}$ è come un coefficiente di regressione;
- **covarianza**: parto da $B$ e **sottraggo** $C^TA^{-1}C\succeq0$: osservare $\mathbf a$ non può aumentare l'incertezza su $\mathbf b$. Non dipende dal valore osservato di $\mathbf a$.

**Caso scalare** (da tenere a mente come controllo): $a,b$ con varianze $\sigma_a^2,\sigma_b^2$ e covarianza $c$:
$$
\mathbb E[b\mid a]=\mu_b+\frac{c}{\sigma_a^2}(a-\mu_a),\qquad \operatorname{Var}(b\mid a)=\sigma_b^2-\frac{c^2}{\sigma_a^2}=\sigma_b^2(1-\rho^2)
$$
con $\rho=c/(\sigma_a\sigma_b)$. Se $\rho=0$ osservare $a$ non serve; se $\lvert\rho\rvert=1$ $b$ è determinato.

---

## 5. Contare i monomi
Il numero di monomi di grado **esattamente** $d$ in $n$ variabili è $\binom{n+d-1}{d}$; quelli di grado **fino a** $d$ sono $\binom{n+d}{d}$ (stelle e barre). Esempio: $n=2$, $d=2$: $\binom{3}{2}=3$ ($x_1^2,x_1x_2,x_2^2$) e $\binom42=6$ (aggiungo $1,x_1,x_2$).

---

## 6. Due parole su stringhe e grafi
- **$k$-gramma** di una stringa: sottostringa **contigua** di lunghezza $k$. "ABAB" ha 2-grammi AB, BA, AB.
- **Grafo** $G=(V,E)$ con **etichette** sui nodi $l:V\to\Sigma$. **Vicini** di $v$: $\mathcal N(v)=\{u:(u,v)\in E\}$.
- Due grafi sono **isomorfi** se esiste una biiezione tra i nodi che conserva archi ed etichette ("sono lo stesso grafo disegnato diversamente"). Decidere l'isomorfismo è difficile in generale (non si conosce un algoritmo polinomiale).
- **Multiinsieme**: insieme in cui gli elementi possono ripetersi ($\{1,1,3\}$).
