---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Kernel trick e kernel polinomiale
Slide: [[17_kernel_machines.pdf#page=7|7]]–[[17_kernel_machines.pdf#page=10|10]] · Indice: [[00 Indice Kernel Machines]] · Prima: [[01 Feature map e SVM non lineari]] · Dopo: [[03 Kernel validi - Gram e positive definiteness]]

> [!abstract] In breve
> Calcolare $\Phi(\mathbf x)$ esplicitamente può costare moltissimo (o essere impossibile se $\mathcal H$ ha dimensione infinita). Ma nel **duale** della SVM $\Phi$ compare solo in prodotti scalari $\Phi(\mathbf x)^T\Phi(\mathbf x')$. Il **kernel trick** li sostituisce con una funzione $k(\mathbf x,\mathbf x')$ calcolata direttamente sugli input. Esempio: $(\mathbf x^T\mathbf x')^2$ costa $O(n)$ ed è esattamente il prodotto scalare tra le mappe quadratiche (con qualche $\sqrt2$), che hanno $O(n^2)$ componenti.

---

## 1. Il kernel trick
([[17_kernel_machines.pdf#page=7|slide 7]])

Tre osservazioni:
1. $\Phi(\cdot)$ può avere dimensione **altissima** (mappa polinomiale: [[01 Feature map e SVM non lineari#Quanto è grande lo spazio delle feature|nota 01 §3]]);
2. calcolarla esplicitamente può essere **molto costoso**;
3. nelle formulazioni **duali** $\Phi$ compare **solo dentro prodotti scalari** ([[00a Prerequisiti Kernel Machines#1. Riepilogo dalla lezione 15 - il duale della SVM|prerequisiti §1]]).

Il **kernel trick** consiste nel sostituire quei prodotti scalari con una **funzione kernel** equivalente:
$$
\boxed{\;k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')\;}
$$
Il kernel prende gli esempi **nello spazio di input** (non in quello delle feature). Se $k$ si calcola in fretta, si lavora implicitamente in $\mathcal H$ pagando il costo dello spazio di input.

> [!note] Il cambio di prospettiva
> Prima si sceglie $\Phi$ e si calcola $k$. Presto (nota 03) si farà il contrario: si sceglie direttamente una **funzione di similarità** $k$ e ci si limita a garantire che **esista** una $\Phi$ corrispondente, senza mai scriverla.

---

## 2. SVM con il kernel
([[17_kernel_machines.pdf#page=8|slide 8]])

**Problema duale**: identico alla soft margin ([[07 Il duale della soft margin SVM]]), con $\mathbf x_i^T\mathbf x_j\to k(\mathbf x_i,\mathbf x_j)$:
$$
\max_{\boldsymbol\alpha\in\mathbb R^m}\ \sum_{i=1}^m\alpha_i-\frac12\sum_{i,j=1}^m\alpha_i\alpha_jy_iy_j\underbrace{\Phi(\mathbf x_i)^T\Phi(\mathbf x_j)}_{k(\mathbf x_i,\mathbf x_j)}
\qquad\text{s.a. }0\le\alpha_i\le C,\ \ \sum_{i=1}^m\alpha_iy_i=0
$$
**Funzione di decisione duale**:
$$
f(\mathbf x)=\sum_{i=1}^m\alpha_iy_i\underbrace{\Phi(\mathbf x_i)^T\Phi(\mathbf x)}_{k(\mathbf x_i,\mathbf x)}+w_0
$$
(la slide omette $w_0$, ma c'è). Il **bias** si ricava da un support vector libero ($0<\alpha_i<C$) sempre con il solo kernel:
$$
w_0=y_i-\sum_{j}\alpha_jy_j\,k(\mathbf x_j,\mathbf x_i)
$$

Cose da notare (non nelle slide):
- **$\mathbf w$ non viene mai calcolato**: $\mathbf w=\sum_i\alpha_iy_i\Phi(\mathbf x_i)$ vive in $\mathcal H$, che può essere infinito-dimensionale. Si tengono solo gli $\alpha_i$ e i support vector.
- Il problema resta un **QP convesso** in $\boldsymbol\alpha$ **se** la matrice $Q_{ij}=y_iy_jk(\mathbf x_i,\mathbf x_j)$ è p.s.d. — ed è qui che servirà la validità del kernel (nota 03).
- **Costo**: addestramento con la matrice $m\times m$ dei kernel; predizione $O(\#SV\cdot\text{costo di }k)$. Con tanti esempi ($m$ grande) diventa pesante: è il prezzo del duale.
- La forma $f(\mathbf x)=\sum_i\beta_ik(\mathbf x_i,\mathbf x)$ è una **somma pesata di similarità** con gli esempi di training: assomiglia a un classificatore di Parzen ([[07 Parzen Windows]]), ma i pesi sono imparati e quasi tutti nulli.

---

## 3. Kernel polinomiale omogeneo
([[17_kernel_machines.pdf#page=9|slide 9]])
$$
k(\mathbf x,\mathbf x')=(\mathbf x^T\mathbf x')^d
$$
**Verifica per $d=2$, $n=2$** (sviluppo il quadrato del binomio):
$$
\begin{aligned}
k(\mathbf x,\mathbf x')&=(x_1x_1'+x_2x_2')^2\\
&=(x_1x_1')^2+(x_2x_2')^2+2x_1x_1'x_2x_2'\\
&=\underbrace{\begin{pmatrix}x_1^2&\sqrt2\,x_1x_2&x_2^2\end{pmatrix}}_{\Phi(\mathbf x)^T}\underbrace{\begin{pmatrix}x_1'^2\\\sqrt2\,x_1'x_2'\\x_2'^2\end{pmatrix}}_{\Phi(\mathbf x')}
\end{aligned}
$$
Quindi la mappa implicita è $\Phi(\mathbf x)=(x_1^2,\ \sqrt2x_1x_2,\ x_2^2)$: **la stessa della nota 01 a meno del fattore $\sqrt2$** sul termine misto. Il $\sqrt2$ serve a far tornare il "2" del doppio prodotto ($\sqrt2\cdot\sqrt2=2$). Per la SVM non cambia nulla: un riscalamento di una feature viene assorbito dal peso corrispondente in $\mathbf w$ (cambia però il margine, quindi un po' la soluzione regolarizzata).

**Caso generale** (non nelle slide): $(\mathbf x^T\mathbf x')^d=\big(\sum_jx_jx_j'\big)^d$, sviluppato col multinomio, è la somma su tutti i monomi di grado $d$ di $\binom{d}{r_1,\dots,r_n}\,\prod_jx_j^{r_j}\prod_jx_j'^{r_j}$. Quindi $\Phi$ ha una componente per ogni monomio di grado $d$, pesata con $\sqrt{\text{coeff. multinomiale}}$.

**Il guadagno**: $\mathbf x^T\mathbf x'$ costa $O(n)$, poi un'elevazione a potenza. Il prodotto scalare esplicito costerebbe $O\big(\binom{n+d-1}{d}\big)$: con $n=256$, $d=5$ sono ~10¹⁰ operazioni contro ~256.

---

## 4. Kernel polinomiale non omogeneo
([[17_kernel_machines.pdf#page=10|slide 10]])
$$
k(\mathbf x,\mathbf x')=(1+\mathbf x^T\mathbf x')^d
$$
**Verifica per $d=2$, $n=2$** (quadrato di un trinomio: tre quadrati + tre doppi prodotti):
$$
\begin{aligned}
k(\mathbf x,\mathbf x')&=(1+x_1x_1'+x_2x_2')^2\\
&=1+(x_1x_1')^2+(x_2x_2')^2+2x_1x_1'+2x_2x_2'+2x_1x_1'x_2x_2'\\
&=\Phi(\mathbf x)^T\Phi(\mathbf x'),\qquad \Phi(\mathbf x)=\big(1,\ \sqrt2x_1,\ \sqrt2x_2,\ x_1^2,\ \sqrt2x_1x_2,\ x_2^2\big)
\end{aligned}
$$
Contiene **tutti i monomi di grado 0, 1 e 2**: è la mappa non omogenea della nota 01 più la costante, con i $\sqrt2$.

In generale $(1+\mathbf x^T\mathbf x')^d=\sum_{k=0}^d\binom dk(\mathbf x^T\mathbf x')^k$: una somma pesata dei kernel omogenei di grado $0,\dots,d$ → tutti i monomi fino al grado $d$.

---

## 5. Esempio completo - lo XOR col kernel quadratico
(Non nelle slide.) Punti: $\mathbf x_1=(1,1)$, $\mathbf x_2=(-1,-1)$ con $y=+1$; $\mathbf x_3=(1,-1)$, $\mathbf x_4=(-1,1)$ con $y=-1$. Kernel $k(\mathbf x,\mathbf x')=(\mathbf x^T\mathbf x')^2$. Hard margin (o $C$ abbastanza grande).

**Passo 1 – matrice dei kernel.** Prodotti scalari: $\mathbf x_i^T\mathbf x_i=2$; $\mathbf x_1^T\mathbf x_2=\mathbf x_3^T\mathbf x_4=-2$; tutte le coppie tra classi diverse danno 0. Al quadrato:
$$
K=\begin{pmatrix}4&4&0&0\\4&4&0&0\\0&0&4&4\\0&0&4&4\end{pmatrix}
$$
$Q_{ij}=y_iy_jK_{ij}$ coincide con $K$ (dove $y_iy_j=-1$ il kernel è 0).

**Passo 2 – il duale.** Con $s_+=\alpha_1+\alpha_2$ e $s_-=\alpha_3+\alpha_4$:
$$
\boldsymbol\alpha^TQ\boldsymbol\alpha=4(\alpha_1+\alpha_2)^2+4(\alpha_3+\alpha_4)^2=4s_+^2+4s_-^2
$$
Il vincolo $\sum\alpha_iy_i=0$ dà $s_+=s_-=:s$. Obiettivo:
$$
\sum_i\alpha_i-\tfrac12\boldsymbol\alpha^TQ\boldsymbol\alpha=2s-\tfrac12\cdot8s^2=2s-4s^2
\quad\Rightarrow\quad \frac{d}{ds}=2-8s=0\ \Rightarrow\ s=\tfrac14
$$
Qualunque ripartizione con $\alpha_1+\alpha_2=\alpha_3+\alpha_4=\tfrac14$ è ottima; per simmetria scelgo $\alpha_i=\tfrac18$.

> [!note] Perché il duale non ha soluzione unica
> $\Phi(\mathbf x_1)=\Phi(\mathbf x_2)$ e $\Phi(\mathbf x_3)=\Phi(\mathbf x_4)$: nello spazio delle feature ci sono solo **due** punti distinti, ognuno "duplicato". Come dividere il peso tra i duplicati non cambia $\mathbf w$. Il **primale** invece ha soluzione unica.

**Passo 3 – bias** dal SV $\mathbf x_1$:
$$
\sum_j\alpha_jy_jk(\mathbf x_j,\mathbf x_1)=\tfrac18(4+4-0-0)=1\ \Rightarrow\ w_0=y_1-1=0
$$

**Passo 4 – funzione di decisione**, solo con il kernel:
$$
\begin{aligned}
f(\mathbf x)&=\tfrac18\Big[(x_1+x_2)^2+(-x_1-x_2)^2-(x_1-x_2)^2-(-x_1+x_2)^2\Big]\\
&=\tfrac14\Big[(x_1+x_2)^2-(x_1-x_2)^2\Big]=\tfrac14\cdot4x_1x_2=x_1x_2
\end{aligned}
$$

**Controllo nello spazio delle feature** con $\Phi(\mathbf x)=(x_1^2,\sqrt2x_1x_2,x_2^2)$:
$$
\mathbf w=\sum_i\alpha_iy_i\Phi(\mathbf x_i)=\tfrac14(1,\sqrt2,1)-\tfrac14(1,-\sqrt2,1)=\big(0,\tfrac{\sqrt2}{2},0\big)
$$
$\mathbf w^T\Phi(\mathbf x)=\frac{\sqrt2}{2}\cdot\sqrt2x_1x_2=x_1x_2$ ✓. Inoltre $\lVert\mathbf w\rVert^2=\tfrac12=\sum_i\alpha_i$ ✓ (identità del duale, [[04 Il duale della hard margin SVM]]); margine geometrico in $\mathcal H$: $1/\lVert\mathbf w\rVert=\sqrt2$.

**Verifica**: ogni punto ha $y_if(\mathbf x_i)=1$ → tutti sul margine, tutti support vector. Un punto nuovo $(2,3)$: $f=6>0$ → classe $+1$; $(0.5,-4)$: $f=-2$ → classe $-1$.

> [!question] Autoverifica
> 1. Dove si usa il kernel nella SVM? → nella matrice del duale, nella funzione di decisione e nel calcolo di $w_0$. Mai nel calcolo esplicito di $\mathbf w$.
> 2. Che feature map corrisponde a $(1+\mathbf x^T\mathbf x')^2$ in $\mathbb R^2$? → $(1,\sqrt2x_1,\sqrt2x_2,x_1^2,\sqrt2x_1x_2,x_2^2)$.
> 3. Con il kernel lineare $k=\mathbf x^T\mathbf x'$ si può risolvere lo XOR? → No. Con tutti gli $\alpha_i=a$ si ha $\sum_i\alpha_iy_i\mathbf x_i=a\big[(1,1)+(-1,-1)-(1,-1)-(-1,1)\big]=\mathbf 0$, quindi il termine quadratico si annulla e l'obiettivo $4a$ cresce senza limite: duale hard margin **illimitato** ⇔ primale senza soluzioni ammissibili (dati non separabili).
