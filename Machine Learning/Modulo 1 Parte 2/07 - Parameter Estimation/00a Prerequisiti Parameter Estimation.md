---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima di Parameter Estimation
[[00 Indice Parameter Estimation|↑ Indice]]

> [!info] Come usare questo file
> Le slide di Passerini sono molto compatte e danno per scontati alcuni strumenti. Qui trovi solo quelli che servono davvero, con un esempio per ciascuno. Per la notazione base (sommatorie, produttorie, $\arg\max$, Gaussiana) vedi anche [[00a Prerequisiti Chapter 2]].

---

## 1. Notazione di Passerini (diversa da Melgani!)
| Simbolo | Significa | In Melgani era |
|---|---|---|
| $D$ | il dataset (training set) | $X$ |
| $n$ (o $N$) | numero di **campioni** | $N$ |
| $d$ | numero di **dimensioni** (feature) | $n$ |
| $\theta^*$, $\hat\theta$ | parametro stimato | $\hat\theta$ |
| $y_i$, $D_i$ | la classe $i$ e i suoi esempi | $\omega_i$ |
| $h$, $t$ | numero di **teste** (head) e **croci** (tail) | – |
| $N_k$ | quante volte è uscito lo stato $k$ | – |
| $\lambda = 1/\sigma^2$ | **precisione** (inverso della varianza) | – |
| $\Lambda=\Sigma^{-1}$ | **matrice di precisione** | – |

> [!warning] Attenzione
> In Passerini $n$ = numero di campioni e $d$ = dimensione. In Melgani era il contrario ($N$ campioni, $n$ feature).

---

## 2. Il simbolo $\propto$ ("proporzionale a")
$f(\theta)\propto g(\theta)$ vuol dire $f(\theta)=c\cdot g(\theta)$ con $c$ costante **che non dipende da $\theta$**.

Perché si usa: nel teorema di Bayes
$$
p(\theta\mid D)=\frac{p(D\mid\theta)\,p(\theta)}{p(D)}
$$
il denominatore $p(D)$ non dipende da $\theta$. Quindi si scrive $p(\theta\mid D)\propto p(D\mid\theta)\,p(\theta)$ e si guarda solo la **forma** in $\theta$. La costante si recupera alla fine imponendo che la pdf integri a 1.

> [!example] Esempio
> Se trovi $p(\theta\mid D)\propto\theta^4(1-\theta)^3$, riconosci la forma di una **Beta** con $\alpha=5,\ \beta=4$. Non devi calcolare nessun integrale: la costante giusta è quella della Beta.

È lo stesso motivo per cui nel $\arg\max$ le costanti si possono buttare via: non spostano il massimo.

---

## 3. La funzione Gamma $\Gamma(\cdot)$
È la generalizzazione del fattoriale ai numeri reali:
$$
\Gamma(x+1)=x\,\Gamma(x),\qquad\Gamma(1)=1\quad\Rightarrow\quad\Gamma(n)=(n-1)!\ \text{ per } n \text{ intero}
$$

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\Gamma(x)$ | 1 | 1 | 2 | 6 | 24 |

Nelle formule di Beta e Dirichlet compare solo come **costante di normalizzazione**: serve a far integrare la pdf a 1. Per gli esercizi d'esame quasi mai la devi calcolare.

---

## 4. Variabili discrete: Bernoulli e categorica
- **Bernoulli**: un esperimento con due esiti (1 = successo, 0 = fallimento). Un solo parametro $\theta$ = probabilità di successo. Trucco per scriverla in una riga:
$$
P(x\mid\theta)=\theta^x(1-\theta)^{1-x}\qquad\begin{cases}x=1:&\theta^1(1-\theta)^0=\theta\\x=0:&\theta^0(1-\theta)^1=1-\theta\end{cases}
$$
- **Categorica / multinomiale (un campione)**: $r$ esiti possibili (es. dado: $r=6$), parametri $\theta_1,\dots,\theta_r$ con $\sum_k\theta_k=1$.

### One-hot encoding
Si rappresenta l'esito come vettore di $r$ bit, con un solo 1 nella posizione dell'esito.

> [!example] Dado, esce il 3
> $z(x)=[0,0,1,0,0,0]$. Allora $\prod_k\theta_k^{z_k}=\theta_1^0\theta_2^0\theta_3^1\theta_4^0\theta_5^0\theta_6^0=\theta_3$.
>
> L'esponente 0 "spegne" tutti i fattori tranne quello dell'esito osservato: è lo stesso trucco della Bernoulli.

---

## 5. Il simplesso
I parametri di una multinomiale stanno nel **simplesso**: vettori con componenti in $[0,1]$ che sommano a 1. Con 3 esiti è un triangolo nello spazio 3D (vertici $(1,0,0)$, $(0,1,0)$, $(0,0,1)$). La **Dirichlet** è una pdf definita su questo triangolo: sono i grafici triangolari della [[07_parameter_estimation.pdf#page=15|slide 15]].

---

## 6. Valore atteso di una variabile continua
$$
E[\theta]=\int\theta\,p(\theta)\,d\theta
$$
Serve per la predizione Bayesiana della moneta: $P(x=1\mid D)=\int\theta\,p(\theta\mid D)\,d\theta=E_{p(\theta\mid D)}[\theta]$. Probabilità di testa = **media della posterior** di $\theta$.

---

## 7. Derivate per la ML
| Funzione | Derivata in $\theta$ |
|---|---|
| $h\ln\theta$ | $\frac{h}{\theta}$ |
| $t\ln(1-\theta)$ | $-\frac{t}{1-\theta}$ (catena: la derivata di $1-\theta$ è $-1$) |
| $\ln(a\cdot b)$ | $\ln a+\ln b$ → il log trasforma la produttoria in sommatoria |
| $\ln\theta^h$ | $h\ln\theta$ |

---

## 8. Strumenti di algebra delle matrici (solo per l'appendice)
| Regola | Dove serve |
|---|---|
| $\frac{\partial}{\partial\mathbf x}\mathbf x^tA\mathbf x=(A^t+A)\mathbf x=2A\mathbf x$ se $A$ simmetrica | gradiente rispetto alla media |
| $\frac{\partial}{\partial B}\operatorname{tr}(ABC)=(CA)^t$ (le slide scrivono $CA$) | gradiente rispetto alla covarianza |
| $\frac{\partial}{\partial A}\lvert A\rvert=\lvert A\rvert A^{-1}$ (per $A$ simmetrica) | derivata di $\ln\lvert\Sigma\rvert$ |
| $\operatorname{tr}(s)=s$ se $s$ è uno scalare | per riscrivere la forma quadratica come traccia |
| **traccia** $\operatorname{tr}(A)=\sum_i a_{ii}$ | somma della diagonale |

Ripasso di determinante, inversa e forma quadratica: [[00a Prerequisiti Chapter 2]].
