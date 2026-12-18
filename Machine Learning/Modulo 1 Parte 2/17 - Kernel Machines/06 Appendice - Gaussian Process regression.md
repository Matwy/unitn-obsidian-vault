---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
  - ML/gaussian-process
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – Appendice: regressione con Gaussian Process
Slide: appendice [[17_kernel_machines.pdf#page=27|27]]–[[17_kernel_machines.pdf#page=31|31]] · Indice: [[00 Indice Kernel Machines]] · Prima: [[05 Kernel su dati strutturati - stringhe e grafi]] · Ripasso: [[99 Formulario e domande Kernel Machines]]

> [!info] Materiale di riferimento
> Nelle slide queste pagine sono in **appendice** ("additional reference material"), dopo le references. Nella lezione i Gaussian Process non hanno una parte principale.

> [!abstract] In breve
> Prior $f\sim\mathcal{GP}(0,k)$: sui punti di training $\mathbf f\sim\mathcal N(\mathbf 0,K)$ con $K$ la matrice di Gram. Osservazioni con rumore Gaussiano: $\mathbf y\sim\mathcal N(\mathbf 0,K+\sigma_n^2I)$. Dati e valore in un punto nuovo sono congiuntamente Gaussiani; **condizionando** si ottiene la predittiva $\mathcal N(\mu_*,\sigma_*^2)$ con $\mu_*=\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf y$ e $\sigma_*^2=k_{**}-\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf k_*$.

---

## 1. Il prior sui punti di training
([[17_kernel_machines.pdf#page=27|slide 27]])

Si assume un **prior Gaussian Process**:
$$
f(\mathbf x)\sim\mathcal{GP}\big(m(\mathbf x),k(\mathbf x,\mathbf x')\big)
$$
Per semplicità $m(\mathbf x)=0$. Sugli input di training
$$
X=\begin{bmatrix}\mathbf x_1^T\\\vdots\\\mathbf x_n^T\end{bmatrix},\qquad
\mathbf f=\begin{bmatrix}f(\mathbf x_1)\\\vdots\\f(\mathbf x_n)\end{bmatrix}
$$
il prior GP implica
$$
\mathbf f\sim\mathcal N(\mathbf 0,K),\qquad K_{ij}=k(\mathbf x_i,\mathbf x_j)
$$
Il kernel fa da **covarianza** tra i valori della funzione. Per questo deve essere un kernel valido: una covarianza deve essere p.s.d. per qualunque insieme di punti ([[03 Kernel validi - Gram e positive definiteness#4. Kernel definiti positivi|nota 03 §4]]).

---

## 2. Osservazioni rumorose
([[17_kernel_machines.pdf#page=28|slide 28]])

Le osservazioni sono corrotte da rumore Gaussiano indipendente:
$$
\mathbf y=\mathbf f+\boldsymbol\epsilon,\qquad\boldsymbol\epsilon\sim\mathcal N(\mathbf 0,\sigma_n^2I)
$$
quindi
$$
\mathbf y\sim\mathcal N(\mathbf 0,\ K+\sigma_n^2I)
$$
(somma di Gaussiane indipendenti: le covarianze si sommano, [[00a Prerequisiti Kernel Machines#4. Gaussiana multivariata - marginali e condizionate|prerequisiti §4]].)

---

## 3. La congiunta tra dati e punto di test
([[17_kernel_machines.pdf#page=29|slide 29]])

Nuovo input $\mathbf x_*$, $f_*=f(\mathbf x_*)$:
$$
\mathbf k_*=\begin{bmatrix}k(\mathbf x_1,\mathbf x_*)\\\vdots\\k(\mathbf x_n,\mathbf x_*)\end{bmatrix},\qquad k_{**}=k(\mathbf x_*,\mathbf x_*)
$$
Ogni collezione finita di valori di un GP è congiuntamente Gaussiana:
$$
\begin{bmatrix}\mathbf y\\f_*\end{bmatrix}\sim\mathcal N\left(\begin{bmatrix}\mathbf 0\\0\end{bmatrix},\begin{bmatrix}K+\sigma_n^2I&\mathbf k_*\\\mathbf k_*^T&k_{**}\end{bmatrix}\right)
$$
**Perché la covarianza incrociata è $\mathbf k_*$?** Il rumore di osservazione è indipendente dalla funzione latente:
$$
\operatorname{Cov}(\mathbf y,f_*)=\operatorname{Cov}(\mathbf f+\boldsymbol\epsilon,f_*)=\operatorname{Cov}(\mathbf f,f_*)=\mathbf k_*
$$

---

## 4. Condizionare una Gaussiana congiunta
([[17_kernel_machines.pdf#page=30|slide 30]])

Se
$$
\begin{bmatrix}\mathbf a\\\mathbf b\end{bmatrix}\sim\mathcal N\left(\begin{bmatrix}\boldsymbol\mu_a\\\boldsymbol\mu_b\end{bmatrix},\begin{bmatrix}A&C\\C^T&B\end{bmatrix}\right)
$$
allora
$$
\mathbf b\mid\mathbf a\sim\mathcal N\big(\boldsymbol\mu_b+C^TA^{-1}(\mathbf a-\boldsymbol\mu_a),\ B-C^TA^{-1}C\big)
$$
(spiegazione e caso scalare: [[00a Prerequisiti Kernel Machines#Condizionamento (la formula che regge i GP)|prerequisiti §4]].)

Per la GP regression:

| blocco | valore |
|---|---|
| $\mathbf a$ | $\mathbf y$ |
| $\mathbf b$ | $f_*$ |
| $\boldsymbol\mu_a$, $\mu_b$ | $\mathbf 0$, $0$ |
| $A$ | $K+\sigma_n^2I$ |
| $C$ | $\mathbf k_*$ |
| $B$ | $k_{**}$ |

Condizionando sui valori osservati $\mathbf y=\mathbf y_{\text{obs}}$ si ottiene la distribuzione predittiva a posteriori.

---

## 5. Media e varianza a posteriori
([[17_kernel_machines.pdf#page=31|slide 31]])

Applicando l'identità:
$$
\boxed{\;f_*\mid X,\mathbf y,\mathbf x_*\sim\mathcal N(\mu_*,\sigma_*^2),\qquad
\mu_*=\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf y,\qquad
\sigma_*^2=k_{**}-\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf k_*\;}
$$

---

## 6. Esempi numerici
(Non nelle slide.) Kernel RBF con $\sigma=1$: $k(x,x')=e^{-(x-x')^2/2}$, quindi $k_{**}=1$.

### Un solo punto, senza rumore
Training: $x_1=0$, $y_1=1$, $\sigma_n^2=0$. Allora $K=1$, $k_*=e^{-x_*^2/2}$:
$$
\mu_*=e^{-x_*^2/2},\qquad\sigma_*^2=1-e^{-x_*^2}
$$

| $x_*$ | $\mu_*$ | $\sigma_*^2$ |
|---|---|---|
| 0 | 1 | 0 |
| 1 | 0.61 | 0.63 |
| 3 | 0.01 | ≈ 1 |

Sul punto osservato la predizione è esatta e l'incertezza nulla; lontano, media e varianza tornano a quelle del prior (0 e 1).

### Un solo punto, con rumore $\sigma_n^2=0.25$
In $x_*=0$: $\mu_*=\dfrac{1}{1.25}=0.8$, $\sigma_*^2=1-\dfrac{1}{1.25}=0.2$. Con dati rumorosi il modello non interpola: la media è tirata verso il prior.

### Due punti, senza rumore
Training: $x_1=-1$, $y_1=1$; $x_2=1$, $y_2=-1$. $k(x_1,x_2)=e^{-2}\approx0.135$:
$$
K=\begin{pmatrix}1&0.135\\0.135&1\end{pmatrix},\quad K^{-1}=\frac{1}{1-0.018}\begin{pmatrix}1&-0.135\\-0.135&1\end{pmatrix}
$$
Test in $x_*=0$: $\mathbf k_*\approx(0.607,0.607)$.
- $K^{-1}\mathbf y\approx(1.157,-1.157)$ → $\mu_*=0$ (per simmetria);
- $K^{-1}\mathbf k_*\approx(0.534,0.534)$ → $\sigma_*^2=1-2\cdot0.607\cdot0.534\approx0.35$.

In $x_*=2$: $\mu_*\approx-0.69$, $\sigma_*^2\approx0.63$.

> [!question] Autoverifica
> 1. Che distribuzione ha $\mathbf y$ sotto il prior GP con rumore? → $\mathcal N(\mathbf 0,K+\sigma_n^2I)$.
> 2. Perché la covarianza tra $\mathbf y$ e $f_*$ è $\mathbf k_*$ e non $\mathbf k_*+\sigma_n^2$? → il rumore è indipendente da $f_*$.
> 3. Quali sono $A$, $B$, $C$ nella formula del condizionamento? → $K+\sigma_n^2I$, $k_{**}$, $\mathbf k_*$.
