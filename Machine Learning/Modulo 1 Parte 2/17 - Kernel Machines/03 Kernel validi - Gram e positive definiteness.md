---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Kernel validi: matrice di Gram e positive definiteness
Slide: [[17_kernel_machines.pdf#page=11|11]]–[[17_kernel_machines.pdf#page=14|14]] · Indice: [[00 Indice Kernel Machines]] · Prima: [[02 Kernel trick e kernel polinomiale]] · Dopo: [[04 Kernel di base - lineare, polinomiale, Gaussiano]]

> [!abstract] In breve
> Non ogni funzione di similarità è un kernel: deve esistere una $\Phi$ con $k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')$. Condizione **necessaria e sufficiente**: per qualunque insieme finito di esempi la **matrice di Gram** $K_{ij}=k(\mathbf x_i,\mathbf x_j)$ è **(semi)definita positiva**. In pratica la validità si dimostra trovando una $\Phi$ esplicita o, più spesso, combinando kernel noti con le **proprietà di chiusura** (somma, prodotto, esponenziale…).

---

## 1. Kernel valido
([[17_kernel_machines.pdf#page=11|slide 11]])

Un **kernel valido** è una funzione (di similarità) sul prodotto cartesiano dello spazio di input
$$
k:\mathcal X\times\mathcal X\to\mathbb R
$$
che corrisponde a un prodotto scalare in un (qualche) spazio di feature:
$$
k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')
$$
- Il kernel **generalizza il prodotto scalare a spazi di input arbitrari**: $\mathcal X$ non deve essere $\mathbb R^n$. Possono essere sequenze di proteine, documenti, grafi (nota 06).
- Si può vedere come una **misura di similarità** tra oggetti.

---

## 2. Matrice di Gram
([[17_kernel_machines.pdf#page=12|slide 12]])

Dati esempi $\{\mathbf x_1,\dots,\mathbf x_m\}$ e un kernel $k$, la **matrice di Gram** (o matrice dei kernel) è la matrice **simmetrica** dei kernel tra tutte le coppie:
$$
K_{ij}=k(\mathbf x_i,\mathbf x_j)\qquad\forall i,j
$$
È **tutto ciò che la SVM vede dei dati** in addestramento: il duale dipende dagli esempi solo tramite $K$ (e le etichette).

Esempio (XOR, kernel $(\mathbf x^T\mathbf x')^2$, [[02 Kernel trick e kernel polinomiale#5. Esempio completo - lo XOR col kernel quadratico|nota 02 §5]]):
$$
K=\begin{pmatrix}4&4&0&0\\4&4&0&0\\0&0&4&4\\0&0&4&4\end{pmatrix}
$$
Autovalori: $8,0,8,0$ → p.s.d. ma non strettamente (due punti hanno la stessa immagine in $\mathcal H$).

---

## 3. Matrice definita positiva
([[17_kernel_machines.pdf#page=13|slide 13]])

Una matrice simmetrica $m\times m$ $K$ è **positive definite (p.d.)** se
$$
\sum_{i,j=1}^mc_ic_jK_{ij}\ge0\qquad\forall\mathbf c\in\mathbb R^m
$$
Se l'uguaglianza vale solo per $\mathbf c=\mathbf 0$ è **strettamente** definita positiva (s.p.d.).

> [!warning] Attenzione al nome
> Con "$\ge0$" questa è quella che in algebra lineare si chiama **semidefinita positiva**. Nel mondo dei kernel si dice "positive definite" ([[00a Prerequisiti Kernel Machines#3. Matrici simmetriche e semidefinite positive|prerequisiti §3]]).

Condizioni alternative (equivalenti):
- tutti gli **autovalori** sono $\ge0$ ($>0$ per la s.p.d.);
- esiste una matrice $B$ tale che $K=B^TB$.

---

## 4. Kernel definiti positivi
([[17_kernel_machines.pdf#page=14|slide 14]])

Un **kernel definito positivo** è una funzione $k:\mathcal X\times\mathcal X\to\mathbb R$ che produce una matrice di Gram p.d. **per qualunque $m$ e qualunque scelta** di $\{\mathbf x_1,\dots,\mathbf x_m\}$.

> [!important] Teorema
> La positive definiteness è condizione **necessaria e sufficiente** perché un kernel corrisponda al prodotto scalare di qualche feature map $\Phi$.

### Necessità (una riga, da saper fare)
Se $k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')$, allora per ogni $\mathbf c$:
$$
\sum_{i,j}c_ic_jK_{ij}=\sum_{i,j}c_ic_j\Phi(\mathbf x_i)^T\Phi(\mathbf x_j)=\Big(\sum_ic_i\Phi(\mathbf x_i)\Big)^T\Big(\sum_jc_j\Phi(\mathbf x_j)\Big)=\Big\lVert\sum_ic_i\Phi(\mathbf x_i)\Big\rVert^2\ge0
$$
È la stessa cosa di "$K=B^TB$" con $B$ la matrice che ha per colonne i $\Phi(\mathbf x_i)$.

### Sufficienza (idea, non nelle slide)
Su un insieme **finito** di punti è facile: $K$ p.s.d. si scrive $K=U\Lambda U^T$ con $\lambda_k\ge0$. Definisco $\Phi(\mathbf x_i)=\Lambda^{1/2}U^T\mathbf e_i$ (la $i$-esima colonna di $\Lambda^{1/2}U^T$). Allora $\Phi(\mathbf x_i)^T\Phi(\mathbf x_j)=\mathbf e_i^TU\Lambda U^T\mathbf e_j=K_{ij}$ ✓. Il caso generale (infiniti punti, $\mathcal H$ spazio di funzioni) è il **teorema di Mercer** / la costruzione del *reproducing kernel Hilbert space*: fuori programma.

### Perché importa per la SVM (non nelle slide)
Il duale minimizza $\frac12\boldsymbol\alpha^TQ\boldsymbol\alpha-\mathbf 1^T\boldsymbol\alpha$ con $Q=\operatorname{diag}(\mathbf y)\,K\,\operatorname{diag}(\mathbf y)$. Se $K$ è p.s.d. lo è anche $Q$ (con $\mathbf c'=\operatorname{diag}(\mathbf y)\mathbf c$: $\mathbf c^TQ\mathbf c=\mathbf c'^TK\mathbf c'\ge0$) → **problema convesso**, ottimo globale. Con un "kernel" non valido il duale può essere non convesso o illimitato, e non c'è più nessun iperpiano in nessuno spazio dietro alla soluzione.

---

## 5. Come verificare che un kernel è valido
([[17_kernel_machines.pdf#page=14|slide 14]])

1. **Dimostrarne la positive definiteness** direttamente (difficile: va fatto per ogni $m$ e ogni insieme di punti).
2. **Trovare una feature map** corrispondente (come per il polinomiale, [[02 Kernel trick e kernel polinomiale#3. Kernel polinomiale omogeneo|nota 02 §3]]).
3. **Usare le proprietà di combinazione** dei kernel ([[#6. Proprietà di chiusura|§6]]).

### Dimostrare che un kernel NON è valido
Basta **un controesempio**: un insieme di punti la cui matrice di Gram ha un autovalore negativo. Trucchi veloci:
- **diagonale negativa**: se $k(\mathbf x,\mathbf x)<0$ per qualche $\mathbf x$, non è valido (per un kernel valido $k(\mathbf x,\mathbf x)=\lVert\Phi(\mathbf x)\rVert^2\ge0$). Es. $k(\mathbf x,\mathbf x')=-\mathbf x^T\mathbf x'$.
- **due punti**: la Gram $2\times2$ deve avere determinante $\ge0$, cioè $k(\mathbf x,\mathbf x')^2\le k(\mathbf x,\mathbf x)\,k(\mathbf x',\mathbf x')$ (Cauchy–Schwarz in $\mathcal H$).

**Esempio**: la distanza $k(\mathbf x,\mathbf x')=\lVert\mathbf x-\mathbf x'\rVert^2$ **non** è un kernel. Due punti a distanza $\delta>0$:
$$
K=\begin{pmatrix}0&\delta^2\\\delta^2&0\end{pmatrix},\qquad\det K=-\delta^4<0
$$
(autovalori $\pm\delta^2$). Ha senso: è una **dissimilarità**, cresce quando gli oggetti si allontanano.

---

## 6. Proprietà di chiusura
(Le slide dicono "we'll see" ma non le mostrano: le metto perché sono il modo standard di dimostrare la validità, Shawe-Taylor & Cristianini cap. 3.)

Se $k_1,k_2$ sono kernel validi, sono validi anche:

| Costruzione | Perché (idea) |
|---|---|
| $k_1+k_2$ | somma di p.s.d. è p.s.d.; $\Phi=(\Phi_1,\Phi_2)$ concatenate |
| $a\,k_1$, $a>0$ | $\mathbf c^T(aK)\mathbf c=a\,\mathbf c^TK\mathbf c\ge0$; $\Phi=\sqrt a\,\Phi_1$ |
| $k_1\cdot k_2$ | $\Phi=\Phi_1\otimes\Phi_2$ (tutti i prodotti $\Phi_{1,a}\Phi_{2,b}$); in matrice: prodotto elemento per elemento (Schur) di p.s.d. è p.s.d. |
| $f(\mathbf x)\,f(\mathbf x')$, $f$ qualsiasi a valori reali | $\Phi(\mathbf x)=f(\mathbf x)$, uno scalare |
| $f(\mathbf x)\,k_1(\mathbf x,\mathbf x')\,f(\mathbf x')$ | $\Phi=f\cdot\Phi_1$ |
| $p(k_1)$, $p$ polinomio a **coefficienti $\ge0$** | somme e prodotti delle righe sopra |
| $\exp(k_1)$ | limite di polinomi a coeff. $\ge0$ (serie di Taylor) |
| $k_1(\psi(\mathbf x),\psi(\mathbf x'))$, $\psi$ qualsiasi | è un kernel sugli oggetti trasformati |
| $\mathbf x^TA\mathbf x'$, $A$ p.s.d. | $A=B^TB$, $\Phi(\mathbf x)=B\mathbf x$ |
| $\dfrac{k_1(\mathbf x,\mathbf x')}{\sqrt{k_1(\mathbf x,\mathbf x)\,k_1(\mathbf x',\mathbf x')}}$ (normalizzazione) | caso $f(\mathbf x)k_1f(\mathbf x')$ con $f=1/\sqrt{k_1(\mathbf x,\mathbf x)}$ |

Attenzione: la **differenza** $k_1-k_2$ in generale **non** è valida.

### Applicazioni
- **Polinomiale** $(\mathbf x^T\mathbf x'+c)^d$ con $c\ge0$: il lineare è valido, $+c$ è somma con il kernel costante $c=\sqrt c\cdot\sqrt c$ (caso $f(\mathbf x)f(\mathbf x')$), poi potenza $d$ = prodotto ripetuto ✓.
- **Gaussiano** (nota 04): $\exp\!\big(-\tfrac{\lVert\mathbf x-\mathbf x'\rVert^2}{2\sigma^2}\big)=\underbrace{e^{-\lVert\mathbf x\rVert^2/2\sigma^2}}_{f(\mathbf x)}\ \underbrace{\exp\!\big(\mathbf x^T\mathbf x'/\sigma^2\big)}_{\exp(\text{lineare})}\ \underbrace{e^{-\lVert\mathbf x'\rVert^2/2\sigma^2}}_{f(\mathbf x')}$ ✓.

---

## 7. Distanze nello spazio delle feature
(Non nelle slide, ma utile.) Con il solo kernel si calcolano anche le distanze in $\mathcal H$:
$$
\lVert\Phi(\mathbf x)-\Phi(\mathbf x')\rVert^2=k(\mathbf x,\mathbf x)-2k(\mathbf x,\mathbf x')+k(\mathbf x',\mathbf x')
$$
Quindi qualunque algoritmo che usi solo prodotti scalari o distanze (K-NN, k-means, PCA…) si può **kernelizzare**.

> [!question] Autoverifica
> 1. Perché la diagonale della matrice di Gram di un kernel valido è non negativa? → $K_{ii}=\lVert\Phi(\mathbf x_i)\rVert^2$.
> 2. $k(x,x')=\min(x,x')$ su $x>0$ è valido? → Sì: $\min(x,x')=\int_0^\infty\mathbb 1[t\le x]\,\mathbb 1[t\le x']\,dt$, un prodotto scalare tra funzioni indicatrici.
> 3. $k(\mathbf x,\mathbf x')=\cos(\angle(\mathbf x,\mathbf x'))$ è valido? → Sì: è il kernel lineare normalizzato.
> 4. Dimostra che $k(x,x')=x-x'$ non è un kernel. → Non è nemmeno simmetrico: $k(1,0)=1\ne k(0,1)=-1$.
