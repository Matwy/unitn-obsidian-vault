---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Feature map e SVM non lineari
Slide: [[17_kernel_machines.pdf#page=2|2]]–[[17_kernel_machines.pdf#page=6|6]] · Indice: [[00 Indice Kernel Machines]] · Dopo: [[02 Kernel trick e kernel polinomiale]]

> [!abstract] In breve
> La SVM lineare non basta quando le classi non sono separabili da un iperpiano. Invece di cambiare algoritmo si cambia **rappresentazione**: una feature map $\Phi:\mathcal X\to\mathcal H$ porta gli esempi in uno spazio più grande, dove si spera siano (quasi) linearmente separabili, e lì si usa la **stessa SVM** con $\Phi(\mathbf x)$ al posto di $\mathbf x$. Un iperpiano in $\mathcal H$ corrisponde a una frontiera **non lineare** in input.

---

## 1. Il problema
([[17_kernel_machines.pdf#page=2|slide 2]])

| Modello | Cosa sa fare |
|---|---|
| Hard margin SVM | dati **linearmente separabili** |
| Soft margin SVM | dati linearmente separabili **con qualche outlier** |
| ? | dati **non** linearmente separabili (serve una frontiera curva) |

Per l'ultimo caso serve più **potere espressivo**, cioè combinazioni di feature più complesse (prodotti, potenze…). Ma non si vogliono perdere i vantaggi dei separatori lineari:
- **margine ampio** e i bound di generalizzazione ([[08 Bound sull'errore di margine]]);
- problema di ottimizzazione **convesso** (un solo ottimo, niente inizializzazione);
- soluzione **sparsa** (support vector).

**Soluzione**: mappare gli esempi in uno spazio di dimensione maggiore e fare classificazione **lineare** lì.

---

## 2. La feature map
([[17_kernel_machines.pdf#page=3|slide 3]])
$$
\Phi:\mathcal X\to\mathcal H
$$
- $\Phi$ manda ogni esempio in uno spazio $\mathcal H$ di dimensione più alta (eventualmente infinita);
- ovunque compaia $\mathbf x$ si usa $\Phi(\mathbf x)$;
- $\Phi$ deve aumentare l'espressività, per esempio introducendo feature che sono **combinazioni** di quelle di input;
- nello spazio mappato gli esempi dovrebbero essere (approssimativamente) **linearmente separabili**.

---

## 3. Mappa polinomiale
([[17_kernel_machines.pdf#page=4|slide 4]])

Mappa le feature in tutte le **congiunzioni** (prodotti) di feature:
1. di un certo grado $d$ → **omogenea**;
2. fino a un certo grado $d$ → **non omogenea**.

Per $\mathbf x=(x_1,x_2)$ e $d=2$:
$$
\Phi_{\text{omog}}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}x_1^2\\x_1x_2\\x_2^2\end{pmatrix}
\qquad
\Phi_{\text{non omog}}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}x_1\\x_2\\x_1^2\\x_1x_2\\x_2^2\end{pmatrix}
$$
(Nella non omogenea si può aggiungere anche la costante 1, il grado 0; con il bias $w_0$ è superflua. Vedremo in [[02 Kernel trick e kernel polinomiale#4. Kernel polinomiale non omogeneo|02 §4]] che il kernel la include, insieme a dei $\sqrt2$.)

"Congiunzione" ha senso letterale con feature binarie: se $x_1,x_2\in\{0,1\}$ allora $x_1x_2=1$ ⇔ $x_1$ **e** $x_2$ sono veri.

### Quanto è grande lo spazio delle feature
Con $n$ feature di input i monomi di grado esattamente $d$ sono $\binom{n+d-1}{d}$ ([[00a Prerequisiti Kernel Machines#5. Contare i monomi|prerequisiti §5]]):

| $n$ | $d$ | dim. di $\mathcal H$ (omogenea) |
|---|---|---|
| 2 | 2 | 3 |
| 100 | 3 | 171 700 |
| 100 | 5 | ≈ 9.2·10⁷ |
| 256 (immagine 16×16) | 5 | ≈ 9.5·10⁹ |

Esplodono in fretta: è il motivo del kernel trick (nota 02).

---

## 4. Figura della slide 5
([[17_kernel_machines.pdf#page=5|slide 5]])

A sinistra, in input: quadratini neri al centro, cerchi tutt'intorno → nessuna retta li separa. A destra, dopo $\Phi$: i cerchi stanno sopra un **piano**, i quadratini sotto.

---

## 5. SVM nello spazio delle feature
([[17_kernel_machines.pdf#page=6|slide 6]])

L'algoritmo SVM è identico, si sostituisce $\mathbf x$ con $\Phi(\mathbf x)$:
$$
f(\mathbf x)=\mathbf w^T\Phi(\mathbf x)+w_0
$$
Ora $\mathbf w\in\mathcal H$ ha la dimensione dello spazio delle feature. Con la mappa omogenea di grado 2:
$$
f(\mathbf x)=\operatorname{sgn}\big(w_1x_1^2+w_2x_1x_2+w_3x_2^2+w_0\big)
$$
È **lineare in $\mathbf w$** (quindi l'ottimizzazione resta un QP convesso) ma **quadratica in $\mathbf x$**: la frontiera $f(\mathbf x)=0$ è una **conica** (ellisse, iperbole, coppia di rette…). Nella figura della slide l'iperpiano in $\mathcal H$ diventa un'ellisse attorno ai punti neri.

### Esempio 1: il cerchio
Classe $+1$ dentro il cerchio di raggio $r$, classe $-1$ fuori. In input nessuna retta funziona. In $\mathcal H$ basta $\mathbf w=(-1,0,-1)$, $w_0=r^2$:
$$
f(\mathbf x)=r^2-x_1^2-x_2^2>0\iff\lVert\mathbf x\rVert<r
$$
Un piano in $\mathcal H$ = un cerchio in input.

### Esempio 2: lo XOR (il filo conduttore)
Punti: $(1,1),(-1,-1)$ con $y=+1$; $(1,-1),(-1,1)$ con $y=-1$. Con $\Phi_{\text{omog}}$:

| $\mathbf x$ | $y$ | $\Phi(\mathbf x)=(x_1^2,\,x_1x_2,\,x_2^2)$ |
|---|---|---|
| $(1,1)$ | $+1$ | $(1,\ 1,\ 1)$ |
| $(-1,-1)$ | $+1$ | $(1,\ 1,\ 1)$ |
| $(1,-1)$ | $-1$ | $(1,-1,\ 1)$ |
| $(-1,1)$ | $-1$ | $(1,-1,\ 1)$ |

In $\mathcal H$ le classi differiscono **solo nella seconda coordinata** $x_1x_2$: il piano $x_1x_2=0$ le separa. In input è l'unione dei due assi, la frontiera dello XOR. La SVM trova proprio $f(\mathbf x)=x_1x_2$ (calcolo completo in [[02 Kernel trick e kernel polinomiale#5. Esempio completo - lo XOR col kernel quadratico|02 §5]]).

> [!question] Autoverifica
> 1. Perché non si cambia semplicemente modello (es. un albero) invece di mappare? → si vogliono tenere margine, convessità e sparsità della SVM.
> 2. Che forma ha la frontiera di una SVM con mappa polinomiale omogenea di grado 2 in $\mathbb R^2$? → una conica centrata nell'origine (più $w_0$).
> 3. Quanti monomi di grado esattamente 3 ci sono in 4 variabili? → $\binom{6}{3}=20$.
