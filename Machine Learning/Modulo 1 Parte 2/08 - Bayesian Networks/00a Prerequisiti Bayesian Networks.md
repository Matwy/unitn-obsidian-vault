---
date: 2026/10/06
tags:
  - ML/modulo1
  - ML/parte2
  - ML/bayesian-networks
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima delle Bayesian Networks
Appunti: [[01 Bayesian Networks]] · Slide: [[08_bayesian_networks.pdf]]

> [!info] Come usare questo file
> Le slide sulle reti bayesiane usano senza spiegarli alcuni strumenti di probabilità e di teoria dei grafi. Qui ci sono solo quelli che servono, ognuno con un esempio. Le stesse regole tornano in [[10_learning_bn.pdf]] e [[11_naive_bayes.pdf]].

---

## 1. Distribuzione congiunta
Con più variabili casuali $X_1,\dots,X_m$, la **congiunta** $p(X_1,\dots,X_m)$ assegna una probabilità a **ogni combinazione** di valori.

> [!example] Due variabili binarie
> | $A$ | $B$ | $p(A,B)$ |
> |---|---|---|
> | 0 | 0 | 0.30 |
> | 0 | 1 | 0.20 |
> | 1 | 0 | 0.10 |
> | 1 | 1 | 0.40 |
>
> Le righe sommano a 1.

### Quanti parametri servono per una congiunta "libera"?
Con $m$ variabili binarie le combinazioni sono $2^m$ (ogni variabile raddoppia le righe). Però la somma deve fare 1, quindi l'ultima riga si ricava dalle altre:
$$
\#\text{parametri liberi}=2^m-1
$$
Nell'esempio sopra $m=2$: $2^2-1=3$ (se conosco 0.30, 0.20, 0.10, l'ultima è per forza 0.40).

In generale, se le variabili hanno $r_1,\dots,r_m$ valori: $\prod_i r_i-1$. Cresce **esponenzialmente** con $m$: è il problema che le reti bayesiane risolvono.

---

## 2. Le tre regole che si usano sempre

### 2.1 Regola della somma (marginalizzazione)
Per togliere una variabile dalla congiunta si **somma su tutti i suoi valori**:
$$
p(A)=\sum_{b}p(A,B=b)
$$
> [!example]
> Dalla tabella: $p(A=1)=0.10+0.40=0.50$.

Nelle slide compare come $\sum_{B\in\{0,1\}}$: "somma sui due valori possibili di $B$".

### 2.2 Regola del prodotto
$$
p(A,B)=p(A\mid B)\,p(B)=p(B\mid A)\,p(A)
$$
Vale anche "dentro" un condizionamento (aggiungendo la stessa $C$ ovunque dopo la barra):
$$
p(A,B\mid C)=p(A\mid B,C)\,p(B\mid C)
$$
Questa versione condizionata è proprio quella usata nella derivazione dell'esempio del carburante ([[08_bayesian_networks.pdf#page=24|slide 24]]).

### 2.3 Teorema di Bayes
Si ottiene uguagliando le due forme della regola del prodotto:
$$
p(A\mid B)=\frac{p(B\mid A)\,p(A)}{p(B)},\qquad p(B)=\sum_a p(B\mid A=a)\,p(A=a)
$$
Il denominatore si calcola con la regola della somma. È lo strumento del **ragionamento diagnostico** (dall'effetto alla causa).

---

## 3. Chain rule (regola della catena)
Applicando la regola del prodotto più volte si scompone **qualsiasi** congiunta, in **qualsiasi** ordine delle variabili:
$$
p(x_1,\dots,x_m)=p(x_1)\,p(x_2\mid x_1)\,p(x_3\mid x_1,x_2)\cdots p(x_m\mid x_1,\dots,x_{m-1})=\prod_{i=1}^m p(x_i\mid x_1,\dots,x_{i-1})
$$
> [!example] Tre variabili
> $p(a,b,c)=p(a)\,p(b\mid a)\,p(c\mid a,b)$.
>
> Nessuna ipotesi: è sempre vera. Il problema è che l'ultimo fattore condiziona su **tutte** le altre variabili → tabelle enormi. Le reti bayesiane "accorciano" questi condizionamenti.

---

## 4. Indipendenza e indipendenza condizionata

### Indipendenza
$X$ e $Y$ sono indipendenti ($X\perp Y$) se
$$
p(x,y)=p(x)\,p(y)\quad\Longleftrightarrow\quad p(x\mid y)=p(x)
$$
Cioè: sapere $Y$ non cambia nulla su $X$.

### Indipendenza condizionata
$X$ e $Y$ sono indipendenti **dato** $Z$ ($X\perp Y\mid Z$) se
$$
p(x\mid y,z)=p(x\mid z)\quad\Longleftrightarrow\quad p(x,y\mid z)=p(x\mid z)\,p(y\mid z)
$$
Cioè: **una volta che conosco $Z$**, $Y$ non aggiunge informazione su $X$.

> [!example] Le due cose sono diverse
> - Altezza dei bambini e numero di parole che conoscono **non** sono indipendenti (i più alti sono più grandi e sanno più parole).
> - Però **dato l'età** diventano indipendenti: a parità di età, essere alti non dice nulla sul vocabolario.
>
> Il contrario può succedere: due variabili indipendenti possono diventare dipendenti condizionando su una terza (è il caso del **collider**/explaining away negli appunti).

### Notazione
- $\perp$ (a volte $\perp\!\!\!\perp$): "indipendente da".
- $T\perp\{I,F,C\}\mid P$: $T$ è indipendente da **tutte** le variabili $I,F,C$ insieme, dato $P$.

---

## 5. Un po' di teoria dei grafi
Le reti bayesiane sono **DAG**: *Directed Acyclic Graph* = grafo **orientato** (archi con freccia) e **aciclico** (seguendo le frecce non si torna mai al punto di partenza).

Sull'esempio medico delle slide ($I\to F$, $I\to C$, $P\to F$, $P\to C$, $P\to T$):

| Termine | Definizione | Esempio |
|---|---|---|
| **Genitori** $Pa(X)$ | nodi con una freccia che entra in $X$ | $Pa(F)=\{I,P\}$, $Pa(T)=\{P\}$ |
| **Figli** | nodi in cui entra una freccia uscente da $X$ | figli di $P$: $F,C,T$ |
| **Radice** | nodo senza genitori | $I$, $P$ |
| **Antenati** | genitori, genitori dei genitori, … | |
| **Discendenti** | figli, figli dei figli, … | discendenti di $P$: $F,C,T$ |
| **Non-discendenti** | tutti tranne $X$ stesso e i suoi discendenti | $NonDesc(T)=\{I,P,F,C\}$ |
| **Percorso** (path) | sequenza di nodi collegati da archi, **ignorando il verso** delle frecce | $I\to F\leftarrow P$ è un percorso tra $I$ e $P$ |

### Ordine topologico
Un ordinamento dei nodi in cui **ogni genitore viene prima dei suoi figli**. In un DAG esiste sempre (proprio perché non ci sono cicli).

> [!example]
> $I,P,F,C,T$ è topologico. Anche $P,T,I,C,F$ lo è. Invece $F,I,P,\dots$ **non** lo è ($F$ viene prima del suo genitore $I$).
>
> Non è unico: conta solo che le frecce vadano sempre "in avanti" nella lista.

Serve per due cose nelle slide: scrivere la chain rule in modo che i genitori siano tra i predecessori ([[08_bayesian_networks.pdf#page=10|slide 10]]) e campionare la rete ([[08_bayesian_networks.pdf#page=11|slide 11]]).

---

## 6. Tabelle di probabilità condizionata (CPT)
Una **CPT** $p(X\mid Pa(X))$ ha **una distribuzione di $X$ per ogni combinazione di valori dei genitori**.

> [!example] $p(F\mid I,P)$, tutto binario
> I genitori $I,P$ hanno $2^2=4$ combinazioni. Per ognuna serve solo $p(F=1\mid\cdot)$, perché $p(F=0\mid\cdot)=1-p(F=1\mid\cdot)$.
> → **4 parametri**.

Regola generale: se $X$ ha $r$ valori e i genitori hanno in tutto $q$ combinazioni,
$$
\#\text{parametri di }p(X\mid Pa(X))=q\,(r-1)
$$
Per variabili binarie con $k$ genitori: $2^k\cdot 1=2^k$. Una radice binaria ha $2^0=1$ parametro.

> [!warning] Le colonne non sommano a 1
> In una CPT è **ogni riga** (una configurazione dei genitori) a essere una distribuzione. Nella tabella $p(F=1\mid I,P)$ delle slide i valori .05, .82, .73, .97 non devono sommare a 1: sono 4 distribuzioni diverse.
