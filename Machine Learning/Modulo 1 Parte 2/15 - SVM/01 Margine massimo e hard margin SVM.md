---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Margine massimo e hard margin SVM
Slide: [[15_svm.pdf#page=2|2]]–[[15_svm.pdf#page=8|8]] · Indice: [[00 Indice SVM]] · Prerequisiti: [[00a Prerequisiti SVM]] · Dopo: [[02 Ottimizzazione vincolata - Lagrangiana e KKT]]

> [!abstract] In breve
> Tra tutti gli iperpiani che separano i dati, la SVM sceglie quello più lontano dai punti di entrambe le classi. Sfruttando il fatto che $(\mathbf w,w_0)$ e $\alpha(\mathbf w,w_0)$ descrivono lo stesso iperpiano, si fissa il margine funzionale minimo a 1; allora il margine geometrico è $1/\lVert\mathbf w\rVert$ e massimizzarlo equivale a minimizzare $\frac12\lVert\mathbf w\rVert^2$ sotto i vincoli $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$.

---

## 1. SVM in breve
([[15_svm.pdf#page=2|slide 2]])

- Classificatori **lineari** che scelgono l'iperpiano che **massimizza il margine di separazione** tra le classi (*large margin classifiers*).
- La soluzione dipende solo da un **piccolo sottoinsieme** degli esempi di training: i **support vector** ([[05 KKT e support vector]]).
- **Teoria della generalizzazione** solida (bound sull'errore basati sul margine, [[08 Bound sull'errore di margine]]).
- Si estendono facilmente alla separazione **non lineare** (*kernel machines*, lezione 17).

---

## 2. Tanti iperpiani separano i dati
([[15_svm.pdf#page=3|slide 3]])

La figura mostra cerchi rossi e quadrati blu linearmente separabili e un **fascio di rette** grigie, tutte separatrici perfette. In nero quella scelta dalla SVM, con una freccia che indica la distanza dal punto più vicino.

Il perceptron si ferma sulla **prima** che trova (§6 lezione 14). Quale scegliere? Intuizione: quella **più lontana da entrambe le classi**. Un nuovo punto un po' spostato rispetto ai dati di training (rumore) ha meno probabilità di finire dalla parte sbagliata.

---

## 3. Margine del classificatore
([[15_svm.pdf#page=4|slide 4]])

Dato un training set $D$, il **margine di confidenza** del classificatore è
$$
\rho=\min_{(\mathbf x,y)\in D}y\,f(\mathbf x)
$$
cioè la **minima confidenza** (nel predire l'etichetta vera) tra gli esempi di training: il margine funzionale del punto "peggiore".

Il **margine geometrico** del classificatore è
$$
\frac{\rho}{\lVert\mathbf w\rVert}=\min_{(\mathbf x,y)\in D}\frac{y\,f(\mathbf x)}{\lVert\mathbf w\rVert}
$$
la distanza dall'iperpiano del punto **più vicino** (moltiplicare per $y$ rende positiva la distanza dei punti classificati bene).

> [!example] Sull'esempio $A,B,C$
> Con $\mathbf w=(1,1)$, $w_0=-1$: $y f(A)=(-1)(-1)=1$, $yf(B)=2-1=1$, $yf(C)=1$. Quindi $\rho=1$ e il margine geometrico è $1/\sqrt2\approx0.707$.
>
> Con $\mathbf w=(2,2)$, $w_0=-2$ (stessa retta): $\rho=2$, margine geometrico $2/\sqrt8=1/\sqrt2$. **Uguale**: il margine geometrico non dipende dalla scala.

---

## 4. L'iperpiano canonico
([[15_svm.pdf#page=5|slide 5]])

Lo stesso iperpiano ha **infinite** formulazioni equivalenti:
$$
\mathbf w^T\mathbf x+w_0=0\iff\alpha(\mathbf w^T\mathbf x+w_0)=0\qquad\forall\alpha\neq0
$$
Per toglierne l'ambiguità si sceglie l'**iperpiano canonico**, quello con margine di confidenza uguale a 1:
$$
\rho=\min_{(\mathbf x,y)\in D}y\,f(\mathbf x)=1
$$
Il suo margine geometrico è quindi
$$
\boxed{\;\frac{\rho}{\lVert\mathbf w\rVert}=\frac{1}{\lVert\mathbf w\rVert}\;}
$$

> [!tip] Perché si può fare
> Se un iperpiano separa con $\rho=5$, divido $\mathbf w$ e $w_0$ per 5: stesso iperpiano, $\rho=1$. La scala di $\mathbf w$ è un grado di libertà "inutile", e lo si usa per fissare $\rho=1$. Il margine geometrico, che è quello che conta, non cambia.

---

## 5. La figura
([[15_svm.pdf#page=6|slide 6]])

Tre rette parallele:
- $\mathbf w^T\mathbf x+w_0=0$: la frontiera di decisione (continua);
- $\mathbf w^T\mathbf x+w_0=+1$ e $\mathbf w^T\mathbf x+w_0=-1$: gli iperpiani di **confidenza minima** (tratteggiati), passano per i punti più vicini di ciascuna classe;
- $\mathbf w$ è perpendicolare a tutte e tre;
- la distanza tra le due tratteggiate è $\dfrac{2}{\lVert\mathbf w\rVert}$ ([[00a Prerequisiti SVM#Distanza tra due iperpiani paralleli|prerequisiti §1]]).

Nessun punto di training sta **dentro** la "striscia" tra le due tratteggiate.

---

## 6. Hard margin SVM: il problema primale
([[15_svm.pdf#page=7|slide 7]]; la [[15_svm.pdf#page=8|slide 8]] è identica)

$$
\boxed{\;\min_{\mathbf w,w_0}\ \frac12\lVert\mathbf w\rVert^2\qquad\text{soggetto a}\quad y_i(\mathbf w^T\mathbf x_i+w_0)\ge1\quad\forall(\mathbf x_i,y_i)\in D\;}
$$

Note:
- i **vincoli** garantiscono che tutti i punti siano **classificati correttamente** ($y_if(\mathbf x_i)>0$), e in più impongono la **forma canonica** (margine di confidenza almeno 1). All'ottimo il minimo sarà **esattamente** 1: se tutti i punti avessero $yf\ge1.2$, potrei dividere $\mathbf w,w_0$ per 1.2, rispettare ancora i vincoli e avere $\lVert\mathbf w\rVert$ più piccola;
- **minimizzare** $\frac12\lVert\mathbf w\rVert^2$ equivale a **massimizzare** il margine $1/\lVert\mathbf w\rVert$ (si usa il quadrato perché è derivabile e convesso, il $\frac12$ semplifica la derivata);
- è un problema di **ottimizzazione quadratica**: obiettivo quadratico, e i punti che soddisfano i vincoli formano un **insieme convesso** → un solo ottimo, globale ([[00a Prerequisiti SVM#2. Ottimizzazione convessa e programmazione quadratica|prerequisiti §2]]).

"Hard" = i vincoli sono rigidi: nessun punto può violare il margine. Funziona solo se i dati sono **linearmente separabili** (altrimenti nessun $\mathbf w$ soddisfa i vincoli). La versione che tollera violazioni è in [[06 Soft margin SVM e hinge loss]].

### Il problema nella forma "standard" dell'ottimizzazione
Per applicare la teoria delle note 02–03 conviene riconoscere i pezzi:

| Pezzo generico | Nella hard margin SVM |
|---|---|
| variabili $\mathbf z$ | $(\mathbf w,w_0)$, cioè $d+1$ numeri |
| obiettivo $f(\mathbf z)$ | $\frac12\lVert\mathbf w\rVert^2$ (convesso) |
| vincoli $g_i(\mathbf z)\ge0$ | $g_i(\mathbf w,w_0)=y_i(\mathbf w^T\mathbf x_i+w_0)-1\ge0$, uno per esempio ($m$ vincoli) |

Ogni $g_i$ è **lineare** in $(\mathbf w,w_0)$: $\mathbf x_i$ e $y_i$ sono numeri fissati (i dati), le incognite sono $\mathbf w,w_0$.

> [!question] Perché non risolvo direttamente?
> Si potrebbe: è un QP e un solver lo risolve. Ma passando per Lagrangiana e duale (note 02–04) si ottengono tre cose che il primale non mostra: $\mathbf w$ è combinazione degli esempi, solo pochi esempi contano (support vector), e i dati compaiono solo come prodotti scalari (→ kernel).
