---
date: 2026/10/06
tags:
  - ML/modulo1
  - ML/parte2
  - ML/bayesian-networks
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima di Learning Bayesian Networks
Appunti: [[01 Learning Bayesian Networks]] · Slide: [[10_learning_bn.pdf]]

> [!info] Come usare questo file
> Queste slide uniscono due argomenti già visti: le **reti bayesiane** ([[01 Bayesian Networks]]) e la **stima dei parametri** ([[00 Indice Parameter Estimation]]). Qui c'è un riepilogo mirato di quello che le slide usano senza rispiegarlo, più qualche strumento nuovo (moltiplicatori di Lagrange, valore atteso di un conteggio, informazione mutua, ricerca locale).

---

## 1. Cose da ricordare dalle reti bayesiane
- Fattorizzazione: $p(x_1,\dots,x_m)=\prod_j p(x_j\mid pa_j)$, dove $pa_j$ = valori dei genitori di $X_j$.
- **CPD** (*conditional probability distribution*) = la distribuzione $p(X_j\mid Pa_j)$ di un nodo; se è discreta è la **CPT** (la tabella).
- Una CPT contiene **una distribuzione di $X$ per ogni configurazione dei genitori**.

Dettagli in [[00a Prerequisiti Bayesian Networks#6. Tabelle di probabilità condizionata (CPT)|prerequisiti BN §6]].

---

## 2. Likelihood, log-likelihood, iid
- **Likelihood**: $L(\theta)=p(D\mid\theta)$, la probabilità dei dati vista come funzione dei parametri.
- Se gli esempi sono **iid** (indipendenti e identicamente distribuiti) dato $\theta$, la likelihood è un **prodotto**:
$$
p(D\mid\theta)=\prod_{i=1}^N p(x(i)\mid\theta)
$$
- Si massimizza quasi sempre il **logaritmo**, che trasforma prodotti in somme e ha lo stesso $\arg\max$ (il log è crescente):
$$
\log p(D\mid\theta)=\sum_{i=1}^N\log p(x(i)\mid\theta)
$$

### Raccogliere i termini uguali in un prodotto
Se in un prodotto lo stesso fattore compare più volte, si scrive con un esponente uguale a **quante volte compare**:
$$
\theta_a\cdot\theta_b\cdot\theta_a\cdot\theta_a\cdot\theta_b=\theta_a^{3}\,\theta_b^{2}
$$
È esattamente il passaggio della [[10_learning_bn.pdf#page=6|slide 6]] che porta a $\prod\theta_{x|u}^{N_{u,x}}$: gli esponenti sono **conteggi**.

---

## 3. Massimizzare con un vincolo - moltiplicatori di Lagrange
La [[10_learning_bn.pdf#page=7|slide 7]] dice "annullando il gradiente e considerando il vincolo di normalizzazione si ottiene…". Ecco il conto che dà per scontato.

**Problema**: massimizzare $\sum_x N_x\log\theta_x$ con il vincolo $\sum_x\theta_x=1$.

**Metodo**: si aggiunge il vincolo moltiplicato per una nuova variabile $\lambda$ e si annulla la derivata:
$$
\mathcal L=\sum_x N_x\log\theta_x+\lambda\Big(1-\sum_x\theta_x\Big)
$$
$$
\frac{\partial\mathcal L}{\partial\theta_x}=\frac{N_x}{\theta_x}-\lambda=0\quad\Rightarrow\quad\theta_x=\frac{N_x}{\lambda}
$$
Imponendo il vincolo: $\sum_x N_x/\lambda=1\Rightarrow\lambda=\sum_x N_x$. Quindi
$$
\theta_x=\frac{N_x}{\sum_{x'}N_{x'}}
$$
"Frequenza relativa". È lo stesso risultato del dado in [[04 Multinomiale e Dirichlet - il dado]].

> [!tip] Perché serve il vincolo
> Senza vincolo, $N_x\log\theta_x$ cresce all'infinito al crescere di $\theta_x$: il massimo non esiste. Il vincolo $\sum\theta_x=1$ obbliga i parametri a "spartirsi" la probabilità.

---

## 4. Dirichlet e prior coniugato (riepilogo)
- La **Dirichlet** è una distribuzione su vettori di probabilità $\boldsymbol\theta=(\theta_1,\dots,\theta_r)$ con iperparametri $\alpha_1,\dots,\alpha_r>0$, $\alpha=\sum_k\alpha_k$:
$$
p(\boldsymbol\theta)=\frac{\Gamma(\alpha)}{\prod_k\Gamma(\alpha_k)}\prod_k\theta_k^{\alpha_k-1}
$$
- È **coniugata** alla multinomiale: prior Dirichlet$(\alpha_k)$ + conteggi $N_k$ → posterior Dirichlet$(\alpha_k+N_k)$.
- **Media** della Dirichlet: $E[\theta_k]=\alpha_k/\alpha$. Quindi la **predizione** di un nuovo evento dopo i dati è
$$
P(X=x_k\mid D)=E[\theta_k\mid D]=\frac{\alpha_k+N_k}{\alpha+N}
$$
- Interpretazione: gli $\alpha_k$ sono **pseudo-conteggi** (esempi "immaginari" visti prima dei dati).

Dettagli: [[02 Statistiche sufficienti e prior coniugati]], [[04 Multinomiale e Dirichlet - il dado]].

---

## 5. Funzione Gamma e prodotti crescenti
$\Gamma(x+1)=x\,\Gamma(x)$, $\Gamma(n)=(n-1)!$ per $n$ intero.

Applicandola più volte:
$$
\Gamma(\alpha+N)=(\alpha+N-1)\,\Gamma(\alpha+N-1)=\dots=(\alpha+N-1)(\alpha+N-2)\cdots(\alpha+1)\,\alpha\,\Gamma(\alpha)
$$
quindi
$$
\boxed{\;\alpha(\alpha+1)\cdots(\alpha+N-1)=\frac{\Gamma(\alpha+N)}{\Gamma(\alpha)}\;}
$$
> [!example]
> $\alpha=2$, $N=3$: $2\cdot3\cdot4=24$ e $\Gamma(5)/\Gamma(2)=4!/1!=24$. ✓

Serve per compattare il prodotto lunghissimo della [[10_learning_bn.pdf#page=21|slide 21]] (score Bayesian-Dirichlet). Per $N=0$ il prodotto è vuoto e vale 1, coerente con $\Gamma(\alpha)/\Gamma(\alpha)=1$.

---

## 6. Valore atteso di un conteggio
Un conteggio è una **somma di indicatori**: $N=\sum_l \mathbb 1[\text{evento nell'esempio }l]$, dove $\mathbb 1[\cdot]$ vale 1 se l'evento è vero e 0 altrimenti.

Il valore atteso di un indicatore è la probabilità dell'evento: $E[\mathbb 1[A]]=1\cdot P(A)+0\cdot(1-P(A))=P(A)$. Per linearità:
$$
E[N]=\sum_l P(\text{evento nell'esempio }l)
$$
> [!example] Conteggio con dati mancanti
> 3 esempi, devo contare quante volte $A=1$. Negli esempi 1 e 2 vedo $A=1$ e $A=0$; nell'esempio 3 $A$ manca, ma so che vale 1 con probabilità 0.7.
> $$E[N_{A=1}]=1+0+0.7=1.7$$
> Un **conteggio atteso** può non essere intero: è normale.

È esattamente la formula dell'E-step ([[10_learning_bn.pdf#page=12|slide 12]]). Il resto dell'EM è già stato visto con Melgani: [[08 EM Algorithm]].

---

## 7. Marginal likelihood (evidence)
Nello structure learning compare $P(D\mid S)$: la probabilità dei dati data **solo la struttura**, cioè **mediata su tutti i parametri** possibili pesati dal prior:
$$
P(D\mid S)=\int P(D\mid S,\theta)\,P(\theta\mid S)\,d\theta
$$
Differenza con la likelihood:

| | Likelihood $P(D\mid S,\theta)$ | Marginal likelihood $P(D\mid S)$ |
|---|---|---|
| parametri | fissati | integrati (mediati) |
| come si usa per scegliere $S$ | $\max_\theta$ → premia sempre i modelli più complessi | penalizza da sola la complessità |

Il perché della penalizzazione è spiegato negli appunti (Occam's razor bayesiano).

---

## 8. Informazione mutua ed entropia (solo l'idea)
- **Entropia** $H(X)=-\sum_x p(x)\log p(x)$: incertezza su $X$.
- **Informazione mutua** $I(X;Y)=\sum_{x,y}p(x,y)\log\dfrac{p(x,y)}{p(x)p(y)}$: quanto sapere $Y$ riduce l'incertezza su $X$.
- $I(X;Y)\ge0$, e $I(X;Y)=0$ **se e solo se** $X\perp Y$.
- **Empirica**: si calcola con le frequenze del training set al posto delle probabilità vere. Per il rumore di campionamento è quasi sempre $>0$ anche se le variabili sono indipendenti (es. lanci 10 volte due monete indipendenti: le frequenze congiunte non saranno mai esattamente il prodotto delle marginali).

Serve per capire la [[10_learning_bn.pdf#page=18|slide 18]].

---

## 9. Ricerca locale (heuristic search)
Quando lo spazio delle soluzioni è troppo grande per provarle tutte:
- **Hill climbing**: parti da una soluzione, prova tutte le **mosse** che la modificano di poco, prendi la migliore se migliora lo score, ripeti finché nessuna mossa migliora (ci si ferma in un **massimo locale**).
- **Best-first**: tiene una lista di soluzioni candidate ed espande sempre la più promettente (può tornare indietro).
- **Simulated annealing**: come hill climbing, ma accetta a volte anche mosse **peggiorative** (con probabilità che cala nel tempo) per uscire dai massimi locali.

Visto anche in FAI: [[02 Hill-Climbing]], [[03 Simulated Annealing]].

**NP-hard**: non si conosce un algoritmo che trovi sempre la soluzione ottima in tempo polinomiale → si usano euristiche.
