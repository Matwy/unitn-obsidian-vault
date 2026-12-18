---
date: 2026/10/13
tags:
  - ML/modulo1
  - ML/parte2
  - ML/naive-bayes
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima del Naive Bayes
Appunti: [[01 Naive Bayes]] · Slide: [[11_naive_bayes.pdf]]

> [!info] Come usare questo file
> Le slide sono solo 9 e danno per scontati quasi tutti i passaggi. Il Naive Bayes mette insieme tre cose già viste: **classificazione MAP** (Melgani, cap. 4), **indipendenza condizionata** (reti bayesiane) e **stima di una multinomiale con prior di Dirichlet** (parameter estimation). Qui c'è un riepilogo mirato, più due cose nuove: la notazione con l'indicatore $z_k$ e il bag-of-words.

---

## 1. Teorema di Bayes e decisione MAP
Per una classe $y$ e un'istanza $x$:
$$
P(y\mid x)=\frac{P(x\mid y)\,P(y)}{P(x)}
$$
- $P(y)$ = **prior** della classe (quanto è frequente la classe prima di guardare $x$);
- $P(x\mid y)$ = **class-conditional** / likelihood (come sono fatte le istanze di quella classe);
- $P(y\mid x)$ = **posterior**;
- $P(x)=\sum_{y'}P(x\mid y')P(y')$ = evidenza, uguale per tutte le classi.

**Regola MAP** (maximum a posteriori): scegli la classe con posterior massima. È la regola che **minimizza la probabilità di errore** (dimostrato con Melgani: [[02 Classificazione Bayesiana - MAP e ML|cap. 4]]).

### Perché il denominatore sparisce
$$
\arg\max_y\frac{P(x\mid y)P(y)}{P(x)}=\arg\max_y P(x\mid y)P(y)
$$
$P(x)$ **non dipende da $y$**: dividere tutti i candidati per lo stesso numero positivo non cambia quale è il più grande.

> [!example]
> Punteggi $P(x\mid y)P(y)$: classe A = 0.02, classe B = 0.06. Dividendo per $P(x)=0.08$: 0.25 e 0.75. Vince B in entrambi i casi. Il denominatore serve solo se vuoi le **probabilità** vere (che sommano a 1), non per decidere.

---

## 2. Argmax e logaritmo
- $\arg\max_y f(y)$ = il **valore di $y$** che rende $f$ massima (non il massimo stesso).
- Il log è crescente, quindi $\arg\max_y f(y)=\arg\max_y\log f(y)$.
- Trasforma prodotti in somme: $\log\prod_j p_j=\sum_j\log p_j$.

Serve in pratica nel Naive Bayes: un prodotto di centinaia di probabilità piccole va in **underflow** (il computer lo arrotonda a 0), la somma dei log no.

---

## 3. Indipendenza condizionata
$A\perp B\mid C$ ("$A$ e $B$ indipendenti dato $C$") se
$$
P(A,B\mid C)=P(A\mid C)\,P(B\mid C)
$$
Più in generale, per tante variabili tutte indipendenti dato $C$:
$$
P(A_1,\dots,A_m\mid C)=\prod_{j=1}^m P(A_j\mid C)
$$
> [!warning] Condizionata ≠ marginale
> $A\perp B\mid C$ **non** implica $A\perp B$. Esempio: "febbre" e "tosse" sono dipendenti (se hai la febbre è più probabile che tu abbia la tosse), ma possono essere (circa) indipendenti **dato** "ho l'influenza": la dipendenza passa tutta dalla malattia.

Nella rete bayesiana è il pattern a **biforcazione** (fork) $A\leftarrow C\to B$: osservare il centro blocca il percorso ([[01 Bayesian Networks#5. Indipendenza condizionata - i tre pattern|lezione 08 §5]]). Definizione completa in [[00a Prerequisiti Bayesian Networks#Indipendenza condizionata|prerequisiti BN §4]].

---

## 4. Contare i parametri di una congiunta
Una distribuzione congiunta "libera" su $m$ variabili con $K$ valori ciascuna ha $K^m$ celle, quindi $K^m-1$ parametri liberi (l'ultima cella si ricava perché la somma è 1). Esplode esponenzialmente.
> [!example]
> 30 attributi binari: $2^{30}-1\approx10^9$ parametri **per ogni classe**. Con qualche migliaio di esempi non si stimano.

Stesso ragionamento delle reti bayesiane: [[00a Prerequisiti Bayesian Networks#Quanti parametri servono per una congiunta "libera"?|prerequisiti BN §1]].

---

## 5. Multinomiale e notazione one-hot
Variabile discreta $a$ con $K$ valori possibili $v_1,\dots,v_K$, probabilità $\theta_1,\dots,\theta_K$ ($\sum_k\theta_k=1$).

**Indicatore** (codifica *one-hot*, o *1-of-K*):
$$
z_k(a)=\begin{cases}1&\text{se }a=v_k\\0&\text{altrimenti}\end{cases}
$$
Allora la probabilità si scrive come un prodotto "compatto":
$$
P(a)=\prod_{k=1}^K\theta_k^{\,z_k(a)}
$$
**Perché funziona**: un solo $z_k$ vale 1, tutti gli altri valgono 0, e $\theta^0=1$. Il prodotto quindi "seleziona" l'unico $\theta_k$ giusto.
> [!example]
> Dado, $a=3$: $P(3)=\theta_1^0\theta_2^0\theta_3^1\theta_4^0\theta_5^0\theta_6^0=\theta_3$.

È la stessa notazione del dado in [[04 Multinomiale e Dirichlet - il dado]]. Il vantaggio: moltiplicando su tanti esempi gli esponenti si sommano e diventano **conteggi**:
$$
\prod_{i=1}^N\prod_k\theta_k^{z_k(a_i)}=\prod_k\theta_k^{\sum_i z_k(a_i)}=\prod_k\theta_k^{N_k}
$$
(e "contare quante volte $a=v_k$" si scrive $N_k=\sum_i z_k(a_i)$: le formule delle slide 7 e 9 sono esattamente questo).

---

## 6. ML e prior di Dirichlet per una multinomiale (riepilogo)
- **ML**: frequenza relativa $\theta_k=N_k/N$ (derivazione con i moltiplicatori di Lagrange in [[00a Prerequisiti Learning BN#3. Massimizzare con un vincolo - moltiplicatori di Lagrange|prerequisiti Learning BN §3]]).
- **Problema**: un valore mai visto ha $\theta_k=0$.
- **Prior di Dirichlet** $(\alpha_1,\dots,\alpha_K)$, $\alpha=\sum_k\alpha_k$: è coniugato, la posterior è Dirichlet$(\alpha_k+N_k)$, e la stima (media della posterior) è
$$
\theta_k=\frac{N_k+\alpha_k}{N+\alpha}
$$
- Gli $\alpha_k$ sono **pseudo-conteggi**. Con $\alpha_k=1$ per tutti si chiama **Laplace smoothing** (o *add-one*).

Dettagli: [[04 Multinomiale e Dirichlet - il dado]], [[01 Learning Bayesian Networks#3. Aggiungere un prior - MAP con Dirichlet|Learning BN §3]].

---

## 7. Bag-of-words
Modo di rappresentare un documento di testo per la classificazione:
- si fissa un **vocabolario** $V$ (tutte le parole possibili);
- il documento è la **sequenza** delle sue parole $x[1],\dots,x[\lvert x\rvert]$, ma si **ignora la posizione**: conta solo quante volte compare ogni parola ("un sacchetto di parole").

> [!example]
> "il gatto mangia il topo" e "il topo mangia il gatto" hanno lo **stesso** bag-of-words: {il: 2, gatto: 1, mangia: 1, topo: 1}. Il significato è diverso, ma per capire l'**argomento** (sport, politica, spam…) di solito basta.

Notazione delle slide: $x[j]$ = la $j$-esima parola del documento $x$, $\lvert x\rvert$ = numero di parole (con ripetizioni).
