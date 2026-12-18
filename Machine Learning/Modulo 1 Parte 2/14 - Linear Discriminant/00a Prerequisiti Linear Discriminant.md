---
date: 2026/10/13
tags:
  - ML/modulo1
  - ML/parte2
  - ML/linear-discriminant
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima delle Linear Discriminant Functions
Appunti: [[01 Linear Discriminant Functions]] · Slide: [[14_linear_discriminant.pdf]]

> [!info] Come usare questo file
> Con questa lezione si passa dai modelli **probabilistici** (stimare distribuzioni) ai modelli **geometrici** (trovare un iperpiano). Servono soprattutto strumenti di **algebra lineare** (prodotto scalare, iperpiani, distanze, sistemi lineari) e di **calcolo** (gradiente, regole di derivazione con vettori e matrici). Qui c'è tutto quello che le slide usano senza spiegarlo.

---

## 1. Vettori, prodotto scalare, norma
- Un esempio è un vettore colonna $\mathbf x=(x_1,\dots,x_d)^T\in\mathbb R^d$ (una componente per feature).
- **Prodotto scalare**: $\mathbf w^T\mathbf x=\sum_{i=1}^d w_ix_i$ (un numero).
- **Norma** (lunghezza): $\lVert\mathbf w\rVert=\sqrt{\mathbf w^T\mathbf w}=\sqrt{\sum_i w_i^2}$.
- **Versore** (vettore unitario nella direzione di $\mathbf w$): $\dfrac{\mathbf w}{\lVert\mathbf w\rVert}$, ha norma 1.
- **Ortogonalità**: $\mathbf a\perp\mathbf b\iff\mathbf a^T\mathbf b=0$.

### Interpretazione geometrica del prodotto scalare
$$
\mathbf w^T\mathbf x=\lVert\mathbf w\rVert\,\lVert\mathbf x\rVert\cos\varphi
$$
($\varphi$ = angolo tra i due vettori). Quindi $\dfrac{\mathbf w^T\mathbf x}{\lVert\mathbf w\rVert}$ è la **lunghezza (con segno) della proiezione** di $\mathbf x$ sulla direzione di $\mathbf w$:
- positiva se $\mathbf x$ "punta dalla stessa parte" di $\mathbf w$ ($\varphi<90°$);
- zero se perpendicolari;
- negativa se dalla parte opposta.

> [!example]
> $\mathbf w=(3,4)$, $\mathbf x=(3,1)$: $\mathbf w^T\mathbf x=9+4=13$, $\lVert\mathbf w\rVert=5$. La proiezione di $\mathbf x$ sulla direzione di $\mathbf w$ è lunga $13/5=2.6$.

---

## 2. Iperpiani
L'insieme $H=\{\mathbf x:\mathbf w^T\mathbf x+w_0=0\}$ è un **iperpiano**:
- in $\mathbb R^2$ è una **retta** ($w_1x_1+w_2x_2+w_0=0$);
- in $\mathbb R^3$ è un **piano**;
- in $\mathbb R^d$ è un "piano" di dimensione $d-1$.

Divide lo spazio in due **semispazi**: $\mathbf w^T\mathbf x+w_0>0$ (il lato verso cui punta $\mathbf w$) e $<0$.

> [!example] Da equazione a retta
> $\mathbf w=(1,1)$, $w_0=-1$: la retta è $x_1+x_2=1$. Il punto $(1,1)$ dà $1+1-1=1>0$ (lato positivo); l'origine dà $-1<0$ (lato negativo).

Il ruolo dei parametri:
- $\mathbf w$ decide l'**orientamento** (è perpendicolare all'iperpiano, dimostrato negli appunti);
- $w_0$ decide la **posizione** (sposta l'iperpiano parallelamente a sé stesso). Con $w_0=0$ l'iperpiano passa per l'origine.

---

## 3. Gradiente e derivate con vettori
Per una funzione $E(\mathbf w)$ di tanti parametri, il **gradiente** è il vettore delle derivate parziali:
$$
\nabla E(\mathbf w)=\Big(\frac{\partial E}{\partial w_1},\dots,\frac{\partial E}{\partial w_d}\Big)^T
$$
Punta nella direzione in cui $E$ **cresce più rapidamente**; nei punti di minimo (o massimo) è $\mathbf 0$.

### Le tre regole che servono
| Funzione | Gradiente rispetto a $\mathbf w$ |
|---|---|
| $\mathbf a^T\mathbf w$ (o $\mathbf w^T\mathbf a$) | $\mathbf a$ |
| $\mathbf w^T\mathbf w=\lVert\mathbf w\rVert^2$ | $2\mathbf w$ |
| $\mathbf w^TA\mathbf w$, con $A$ simmetrica | $2A\mathbf w$ |

> [!example] Verifica della prima in 2D
> $\mathbf a^T\mathbf w=a_1w_1+a_2w_2$. Derivate: $\partial/\partial w_1=a_1$, $\partial/\partial w_2=a_2$ → gradiente $(a_1,a_2)^T=\mathbf a$. ✓

### Derivata del quadrato dei residui (serve per la regressione lineare)
$$
E(\mathbf w)=(\mathbf y-X\mathbf w)^T(\mathbf y-X\mathbf w)=\mathbf y^T\mathbf y-2\mathbf y^TX\mathbf w+\mathbf w^TX^TX\mathbf w
$$
(i due termini misti $\mathbf y^TX\mathbf w$ e $\mathbf w^TX^T\mathbf y$ sono lo stesso numero, perché uno scalare è uguale al suo trasposto). Con le regole sopra ($\mathbf a=X^T\mathbf y$, $A=X^TX$ simmetrica):
$$
\nabla E=-2X^T\mathbf y+2X^TX\mathbf w=-2X^T(\mathbf y-X\mathbf w)
$$

> [!warning] Gradiente riga o colonna
> Le slide (35, 37) scrivono il gradiente come **riga**: $2(\mathbf y-X\mathbf w)^T(-X)$. È lo stesso vettore trasposto: $\big[-2(\mathbf y-X\mathbf w)^TX\big]^T=-2X^T(\mathbf y-X\mathbf w)$. Porre a zero l'uno o l'altro dà la stessa equazione.

---

## 4. Discesa del gradiente (idea)
Per **minimizzare** $E(\mathbf w)$ quando non si sa risolvere $\nabla E=\mathbf 0$ a mano:
1. parti da un $\mathbf w$ iniziale;
2. fai un passettino **contro** il gradiente: $\mathbf w\leftarrow\mathbf w-\eta\nabla E(\mathbf w)$;
3. ripeti finché il gradiente è circa zero.

$\eta>0$ = **learning rate** (passo).

> [!example] In una dimensione
> $E(w)=(w-3)^2$, $E'(w)=2(w-3)$, $\eta=0.25$, $w=0$:
> - $w\leftarrow0-0.25\cdot(-6)=1.5$
> - $w\leftarrow1.5-0.25\cdot(-3)=2.25$
> - $w\leftarrow2.25-0.25\cdot(-1.5)=2.625$ … → 3
>
> Ogni passo dimezza la distanza dal minimo. Con $\eta=1.5$ invece: $w=0\to9\to-9\to27$… diverge: **passo troppo grande**.

Visto anche nella triennale: [[7 Gradient Descent]].

---

## 5. La sigmoide e la sua derivata
$$
\sigma(a)=\frac{1}{1+e^{-a}}
$$
- $\sigma(a)\in(0,1)$; $\sigma(0)=0.5$; $\sigma(a)\to1$ per $a\to+\infty$, $\to0$ per $a\to-\infty$.
- Simmetria: $1-\sigma(a)=\sigma(-a)$.
- **Derivata** (la usa la slide 29 senza dimostrarla):
$$
\sigma'(a)=\frac{e^{-a}}{(1+e^{-a})^2}=\underbrace{\frac{1}{1+e^{-a}}}_{\sigma(a)}\cdot\underbrace{\frac{e^{-a}}{1+e^{-a}}}_{1-\sigma(a)}=\sigma(a)\big(1-\sigma(a)\big)
$$
  (il secondo fattore: $\frac{e^{-a}}{1+e^{-a}}=\frac{1+e^{-a}-1}{1+e^{-a}}=1-\sigma(a)$).

| $a$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $\sigma(a)$ | 0.119 | 0.269 | 0.5 | 0.731 | 0.881 |

---

## 6. Likelihood di etichette binarie (Bernoulli)
Se $y\in\{0,1\}$ e $P(y=1)=p$, allora in una sola formula:
$$
P(y)=p^{\,y}(1-p)^{1-y}
$$
(se $y=1$ resta $p$, se $y=0$ resta $1-p$: è lo stesso trucco "esponente che seleziona" dell'indicatore $z_k$ in [[00a Prerequisiti Naive Bayes#5. Multinomiale e notazione one-hot|Naive Bayes]]).

Prendendo $-\log$ di un prodotto su tanti esempi si ottiene la **cross-entropy**:
$$
-\sum_i\big[y_i\log p_i+(1-y_i)\log(1-p_i)\big]
$$
Ogni termine vale $-\log(\text{probabilità data alla classe giusta})$: è 0 se il modello è sicuro e ha ragione, enorme se è sicuro e ha torto.

> [!example]
> $y=1$: con $p=0.9$ il termine vale $-\log0.9\approx0.105$; con $p=0.1$ vale $-\log0.1\approx2.30$.

---

## 7. Regolarizzazione L2 = prior Gaussiano (MAP)
Stima MAP: $\arg\max_\mathbf w P(\mathbf y\mid X,\mathbf w)\,p(\mathbf w)$ ([[01 ML, MAP e stima Bayesiana completa]]). Passando a $-\log$:
$$
\arg\min_\mathbf w\big[\underbrace{-\log P(\mathbf y\mid X,\mathbf w)}_{E(\mathbf w)}\;\underbrace{-\log p(\mathbf w)}_{\text{penalità}}\big]
$$
Con prior Gaussiano a media zero $p(\mathbf w)\propto\exp\!\big(-\frac{\lVert\mathbf w\rVert^2}{2\sigma^2}\big)$:
$$
-\log p(\mathbf w)=\frac{1}{2\sigma^2}\lVert\mathbf w\rVert^2+\text{cost}
$$
→ è la penalità $\lambda\lVert\mathbf w\rVert^2$ con $\lambda=\frac{1}{2\sigma^2}$. Prior stretto (σ piccola) = regolarizzazione forte. Questo giustifica la frase della slide 28.

---

## 8. Sistemi lineari, rango, inversa
- $X\mathbf w=\mathbf y$ con $X\in\mathbb R^{n\times d}$: $n$ equazioni, $d$ incognite.
  - $n=d$ e $X$ invertibile → soluzione unica $\mathbf w=X^{-1}\mathbf y$;
  - $n>d$ (**sovradeterminato**, tipico: più esempi che feature) → in generale **nessuna** soluzione esatta;
  - $n<d$ (sottodeterminato) → infinite soluzioni.
- **Rango pieno** di $X^TX\in\mathbb R^{d\times d}$ ⇔ le colonne di $X$ (le feature) sono **linearmente indipendenti** ⇔ $X^TX$ invertibile.

> [!example] Feature ridondanti
> Se una colonna è "altezza in cm" e un'altra "altezza in m", la prima è 100 volte la seconda: colonne dipendenti, $X^TX$ singolare. Infiniti $\mathbf w$ danno le stesse predizioni (posso spostare peso da una all'altra).

> [!example] Inversa 2×2
> $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. Serve per l'esempio di regressione negli appunti.

---

## 9. Funzioni booleane e separabilità lineare
- Input binari $x_i\in\{0,1\}$. AND, OR, NOT, NAND: le tabelle di verità usuali. XOR: vale 1 se **esattamente uno** dei due input è 1.
- **Linearmente separabile**: esiste un iperpiano con tutti gli esempi positivi da una parte e tutti i negativi dall'altra.
- **Forma normale disgiuntiva (DNF)**: OR di AND di letterali, es. XOR $=(x_1\wedge\neg x_2)\vee(\neg x_1\wedge x_2)$. **Congiuntiva (CNF)**: AND di OR. Ogni formula logica si può scrivere in DNF e in CNF, ma a volte con un numero di termini **esponenziale** nel numero di variabili (es. la parità di $n$ bit in DNF ha $2^{n-1}$ termini).

Disegnando i 4 punti di XOR nel quadrato unitario, i positivi $(1,0),(0,1)$ stanno sulla diagonale e i negativi $(0,0),(1,1)$ sull'altra: **nessuna retta** li separa. Dimostrazione negli appunti.
