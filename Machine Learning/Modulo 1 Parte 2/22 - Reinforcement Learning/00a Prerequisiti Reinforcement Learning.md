---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima del reinforcement learning
Indice: [[00 Indice Reinforcement Learning]] · Slide: [[22_reinforcement_learning.pdf]]

> [!info] Come usare questo file
> La lezione usa sei strumenti: (1) **valore atteso** e la sua linearità; (2) la **serie geometrica**, che spiega perché lo sconto $\gamma<1$ rende finita l'utilità; (3) la **proprietà di Markov**; (4) **sistemi lineari** piccoli (policy evaluation); (5) **punto fisso** di una funzione e contrazione (perché value iteration converge); (6) **stima per conteggio** e **media incrementale**, da cui nasce la regola TD; (7) **discesa del gradiente stocastica** per l'ultima parte. Se li conosci già, salta alla nota 01.

---

## 1. Valore atteso
Per una variabile discreta $X$ con valori $x_i$ e probabilità $p_i$:
$$
E[X]=\sum_ip_i\,x_i
$$
- **Linearità**: $E[aX+bY]=aE[X]+bE[Y]$, anche se $X$ e $Y$ sono dipendenti.
- **Funzione di una variabile**: $E[f(X)]=\sum_ip_i\,f(x_i)$.
- **Valore atteso condizionato**: $E[X\mid Y=y]=\sum_xx\,p(x\mid y)$.
- **Legge delle aspettative iterate**: $E[X]=E\big[E[X\mid Y]\big]$. Nel RL serve per spezzare "utilità di tutta la storia" in "ricompensa adesso + utilità attesa dallo stato successivo" (equazione di Bellman, nota 03).

Esempio: dallo stato $B$ con l'azione $\rightarrow$ si va in $T$ (utilità 1) con probabilità $0.8$ e in $A$ (utilità $0.5$) con $0.2$. L'utilità attesa del prossimo stato è $0.8\cdot1+0.2\cdot0.5=0.9$.

---

## 2. Serie geometrica
Per $|\gamma|<1$:
$$
\sum_{t=0}^\infty\gamma^t=\frac{1}{1-\gamma}
$$
Conseguenza: se ogni ricompensa è limitata, $|R(s)|\le R_{\max}$, l'utilità scontata è limitata:
$$
\Big|\sum_{t=0}^\infty\gamma^tR(s_t)\Big|\le\frac{R_{\max}}{1-\gamma}
$$
Esempio: ricevere $-0.1$ per sempre con $\gamma=0.9$ vale $-0.1/(1-0.9)=-1$. Con $\gamma=1$ (somma semplice) la stessa storia varrebbe $-\infty$: per questo con orizzonte infinito si usa lo sconto (nota 02).

Interpretazione utile di $\gamma$: è come se a ogni passo il mondo "finisse" con probabilità $1-\gamma$. L'orizzonte medio è allora $1/(1-\gamma)$ passi (10 passi con $\gamma=0.9$).

---

## 3. Proprietà di Markov e catene di Markov
Una sequenza di stati $S_0,S_1,S_2,\dots$ ha la **proprietà di Markov** se il futuro dipende dal passato solo attraverso il presente:
$$
P(S_{t+1}\mid S_t,S_{t-1},\dots,S_0)=P(S_{t+1}\mid S_t)
$$
Una **catena di Markov** è descritta da una matrice di transizione $P_{ss'}=P(s'\mid s)$, con righe che sommano a 1. Un MDP (nota 01) è una catena di Markov in cui la matrice dipende anche dall'**azione** scelta: $P(s'\mid s,a)$. Fissata una policy $\pi$, l'MDP torna una catena di Markov normale con $P(s'\mid s,\pi(s))$.

Collegamento con le Bayesian Networks: è la stessa idea di indipendenza condizionata di [[01 Bayesian Networks]], con una catena $S_0\to S_1\to S_2\to\cdots$.

---

## 4. Sistemi lineari piccoli
La policy evaluation (nota 03) richiede di risolvere un sistema con un'equazione per stato. Con due incognite si risolve per sostituzione. Esempio:
$$
\begin{cases}x=0.62+0.18\,y\\ y=-0.1+0.72\,x+0.18\,y\end{cases}
$$
Dalla seconda: $0.82y=-0.1+0.72x$. Sostituisco la prima: $0.82y=-0.1+0.4464+0.1296y$, quindi $0.6904y=0.3464$ e $y=0.5017$; poi $x=0.62+0.18\cdot0.5017=0.7103$.

In forma matriciale: $U=R+\gamma P_\pi U\Rightarrow(I-\gamma P_\pi)U=R$, da cui $U=(I-\gamma P_\pi)^{-1}R$. La matrice è invertibile per $\gamma<1$. Costo $O(n^3)$ con $n$ stati.

---

## 5. Punto fisso e contrazione
Un **punto fisso** di una funzione $F$ è un $x$ con $F(x)=x$. Le equazioni di Bellman dicono che il vettore delle utilità è punto fisso di un operatore $B$: $U=BU$.

$F$ è una **contrazione** di fattore $\gamma<1$ se avvicina sempre due punti:
$$
\lVert F(x)-F(y)\rVert\le\gamma\,\lVert x-y\rVert
$$
**Teorema del punto fisso di Banach** (versione da ricordare): una contrazione ha **un unico** punto fisso, e l'iterazione $x_{i+1}=F(x_i)$ **converge** a quel punto da qualunque punto di partenza. L'errore si riduce almeno di un fattore $\gamma$ a ogni passo.

Esempio in una dimensione: $F(x)=0.5x+1$ è una contrazione con fattore $0.5$; punto fisso $x=2$. Partendo da 0: $1,\ 1.5,\ 1.75,\ 1.875,\dots\to2$.

L'operatore di Bellman è una contrazione nella norma del massimo, $\lVert U\rVert_\infty=\max_s|U(s)|$: è il motivo per cui value iteration converge e la soluzione è unica (nota 03).

---

## 6. Stima per conteggio (massima verosimiglianza)
Se un evento ha $k$ esiti possibili e su $N$ prove ho visto l'esito $j$ esattamente $N_j$ volte, la stima di massima verosimiglianza della sua probabilità è la **frequenza relativa**:
$$
\hat p_j=\frac{N_j}{N}
$$
È il risultato della multinomiale in [[04 Multinomiale e Dirichlet - il dado]]. L'ADP (nota 04) fa esattamente questo per ogni coppia $(s,a)$: $\hat p(s'\mid s,a)=N_{s'|sa}/N_{sa}$.

---

## 7. Media incrementale
La media dei primi $n$ valori si può aggiornare senza ricordare i valori passati:
$$
\mu_n=\mu_{n-1}+\frac1n\big(x_n-\mu_{n-1}\big)
$$
Prova: $\mu_n=\frac{(n-1)\mu_{n-1}+x_n}{n}=\mu_{n-1}+\frac{x_n-\mu_{n-1}}{n}$.

Forma generale: **nuova stima = vecchia stima + passo × (bersaglio − vecchia stima)**. Se al posto di $1/n$ si usa un passo costante $\alpha$, si ottiene una **media mobile esponenziale**, che pesa di più i dati recenti. La regola TD (nota 04) è questa formula con bersaglio $R(s)+\gamma U(s')$.

Esempio: $\mu=0$, arrivano $4$ e poi $2$ con $\alpha=0.5$: $\mu=0+0.5(4-0)=2$, poi $\mu=2+0.5(2-2)=2$.

---

## 8. Discesa del gradiente stocastica
Per minimizzare $E(\theta)$ si fa un passo contro il gradiente:
$$
\theta\leftarrow\theta-\alpha\,\nabla_\theta E(\theta)
$$
**Stocastica** (SGD): invece del gradiente sull'intero dataset si usa quello calcolato su un solo esempio, qui una sola transizione $s\to s'$.

**Regola della catena** per il quadrato: se $E=\frac12(y-f_\theta)^2$ allora
$$
\nabla_\theta E=(y-f_\theta)\cdot(-\nabla_\theta f_\theta)
$$
Per un modello lineare $f_\theta(\mathbf x)=\theta^T\mathbf x$ il gradiente è $\nabla_\theta f_\theta=\mathbf x$, quindi l'aggiornamento è $\theta\leftarrow\theta+\alpha(y-\theta^T\mathbf x)\,\mathbf x$ (la regola LMS / delta rule). L'ultima parte della lezione (nota 07) la applica con $y$ = bersaglio TD.

---

## 9. max e argmax
- $\max_af(a)$ è il **valore** più alto; $\arg\max_af(a)$ è **l'argomento** che lo realizza.
- Esempio: $f(\rightarrow)=0.67$, $f(\leftarrow)=0.54$ → $\max=0.67$, $\arg\max=\rightarrow$.
- Il $\max$ non è lineare: $\max(a+b)\ne\max a+\max b$. Per questo le equazioni di Bellman non sono un sistema lineare (nota 03), mentre quelle per una policy fissata sì.
