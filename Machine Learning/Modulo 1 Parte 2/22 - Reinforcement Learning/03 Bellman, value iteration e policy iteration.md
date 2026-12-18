---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Bellman, value iteration e policy iteration
Slide: [[22_reinforcement_learning.pdf#page=14|14]]–[[22_reinforcement_learning.pdf#page=16|16]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[02 Utilità e policy ottima]] · Dopo: [[04 Agente passivo - ADP e TD]]

> [!abstract] In breve
> L'utilità di uno stato è la sua ricompensa immediata più l'utilità scontata attesa dello stato successivo, se si sceglie l'azione ottima. È l'**equazione di Bellman**, una per ogni stato. La soluzione esiste ed è unica, ma per via del $\max$ il sistema **non è lineare** e non si risolve in modo diretto. **Value iteration** parte da $U=0$ e applica ripetutamente l'equazione come regola di aggiornamento, fino a convergenza. **Policy iteration** alterna due passi: valuta la policy corrente risolvendo un sistema **lineare** (senza $\max$), poi la migliora con l'argmax a un passo. Si ferma quando la policy non cambia più. Entrambi i metodi richiedono di **conoscere** $P$ e $R$.

---

## 1. L'equazione di Bellman
([[22_reinforcement_learning.pdf#page=14|slide 14]])

"L'utilità di uno stato è la ricompensa immediata più l'utilità scontata attesa del prossimo stato, supponendo che l'agente scelga l'azione ottima":
$$
\boxed{\;U(s)=R(s)+\gamma\max_{a\in A}\sum_{s'\in S}p(s'\mid s,a)\,U(s')\;}
$$
Per uno stato terminale non c'è futuro: $U(s)=R(s)$.

### Da dove viene (non nelle slide)
Spezzo la somma scontata nel primo termine e nel resto:
$$
\sum_{t=0}^\infty\gamma^tR(S_t)=R(S_0)+\gamma\underbrace{\sum_{t=0}^\infty\gamma^tR(S_{t+1})}_{\text{utilità della storia da }S_1}
$$
Prendo il valore atteso partendo da $S_0=s$ e facendo l'azione $a$. Il secondo pezzo, condizionato a $S_1=s'$, vale in media $U(s')$ se da lì gioco in modo ottimo (proprietà di Markov). Quindi l'utilità di fare $a$ è $R(s)+\gamma\sum_{s'}p(s'\mid s,a)U(s')$. L'agente ottimo sceglie l'$a$ migliore, e da qui il $\max$.

### Proprietà
- C'è **un'equazione per ogni stato** $s\in S$: con $n$ stati, $n$ equazioni in $n$ incognite $U(s)$.
- Le utilità degli stati sono **la soluzione** del sistema di equazioni di Bellman, e la soluzione è **unica** (con $\gamma<1$; vedi §5).
- Risolverlo direttamente è difficile: il $\max$ rende le equazioni **non lineari** ([[00a Prerequisiti Reinforcement Learning#9. max e argmax|prerequisiti §9]]), quindi non basta invertire una matrice.

---

## 2. Value iteration
([[22_reinforcement_learning.pdf#page=15|slide 15]])

Idea: uso l'equazione di Bellman come **regola di aggiornamento** (*Bellman update*).

1. Inizializza $U_0(s)=0$ per ogni $s$.
2. Ripeti:
   1. per ogni stato $s$:
$$
U_{i+1}(s)\leftarrow R(s)+\gamma\max_{a\in A}\sum_{s'\in S}p(s'\mid s,a)\,U_i(s')
$$
   2. $i\leftarrow i+1$
3. finché la massima differenza $\max_s|U_{i+1}(s)-U_i(s)|$ è sotto una soglia.
4. Restituisci $U$.

Alla fine la policy ottima si ricava come in [[02 Utilità e policy ottima#5. Utilità di uno stato|02 §5]]:
$$
\pi^*(s)=\arg\max_{a\in A}\sum_{s'\in S}p(s'\mid s,a)\,U(s')
$$

```
value_iteration(S, A, P, R, gamma, eps):
    U = {s: 0 for s in S}
    repeat
        U_new = {}
        for s in S:
            U_new[s] = R[s] + gamma * max_a sum_s' P[s'|s,a] * U[s']
        delta = max_s |U_new[s] - U[s]|
        U = U_new
    until delta < eps
    return U
```

**Interpretazione** (non nelle slide): $U_i(s)$ è la miglior utilità ottenibile da $s$ se restano **$i$ passi** da giocare. A ogni iterazione l'informazione delle ricompense si propaga di un passo all'indietro: al passo 1 solo $T$ "sa" di valere $+1$, al passo 2 lo sa anche $B$, al passo 3 anche $A$.

Costo di un'iterazione: $O(|S|^2|A|)$ (per ogni stato, ogni azione, una somma su tutti gli stati successivi).

---

## 3. Una regola utile: i terminali
Nel corridoio $T$ è terminale: il Bellman update gli dà sempre $U(T)=R(T)=1$, senza $\max$. Per gli stati non terminali applico la formula normale.

---

## 4. Esempio - value iteration
Corridoio, $r=-0.1$, $\gamma=0.9$. Per comodità scrivo $Q_i(s,a)=\sum_{s'}p(s'\mid s,a)U_i(s')$.

**Iterazione 1** (da $U_0=0$): tutte le somme valgono 0, quindi $U_1(A)=U_1(B)=-0.1$ e $U_1(T)=1$.

**Iterazione 2** (da $U_1=(-0.1,\ -0.1,\ 1)$):
- $A$: $\rightarrow$: $0.8(-0.1)+0.2(-0.1)=-0.1$; $\leftarrow$: anche $-0.1$. $U_2(A)=-0.1+0.9(-0.1)=-0.19$.
- $B$: $\rightarrow$: $0.8\cdot1+0.2(-0.1)=0.78$; $\leftarrow$: $0.8(-0.1)+0.2\cdot1=0.12$. $U_2(B)=-0.1+0.9\cdot0.78=0.602$.

**Iterazione 3** (da $U_2=(-0.19,\ 0.602,\ 1)$):
- $A$: $\rightarrow$: $0.8\cdot0.602+0.2(-0.19)=0.4436$; $\leftarrow$: $0.8(-0.19)+0.2\cdot0.602=-0.0316$. $U_3(A)=-0.1+0.9\cdot0.4436=0.299$.
- $B$: $\rightarrow$: $0.8+0.2(-0.19)=0.762$. $U_3(B)=-0.1+0.9\cdot0.762=0.586$.

| $i$ | $U_i(A)$ | $U_i(B)$ | $\max\lvert U_i-U_{i-1}\rvert$ |
|---|---|---|---|
| 0 | 0 | 0 | – |
| 1 | $-0.100$ | $-0.100$ | 1 (per $T$) |
| 2 | $-0.190$ | $0.602$ | 0.702 |
| 3 | $0.299$ | $0.586$ | 0.489 |
| 4 | $0.376$ | $0.674$ | 0.088 |
| 5 | $0.453$ | $0.688$ | 0.077 |
| $\infty$ | $0.5017$ | $0.7103$ | 0 |

Note:
- $U(B)$ al passo 3 **scende** un po' ($0.602\to0.586$): lo scivolone verso $A$ ora pesa $U_2(A)=-0.19$ invece di $-0.1$. La convergenza non è per forza monotona.
- La policy $\rightarrow,\rightarrow$ è già quella giusta dal passo 3 in poi, molto prima che i valori convergano. Questo motiva la policy iteration (§6).

---

## 5. Perché converge (non nelle slide)
Chiamo $B$ l'operatore che fa un Bellman update su tutti gli stati: $U_{i+1}=BU_i$. Vale
$$
\lVert BU-BU'\rVert_\infty\le\gamma\,\lVert U-U'\rVert_\infty
$$
cioè $B$ è una **contrazione** di fattore $\gamma$. Il motivo: la $R(s)$ si cancella nella differenza, la differenza tra due $\max$ è al massimo il $\max$ delle differenze, e una media pesata di differenze è al massimo la differenza più grande. Resta solo il fattore $\gamma$.

Per il teorema del punto fisso ([[00a Prerequisiti Reinforcement Learning#5. Punto fisso e contrazione|prerequisiti §5]]):
- il sistema di Bellman ha **un'unica soluzione** $U$ (ecco l'"unique" della slide 14);
- value iteration **converge** a $U$ da qualunque inizializzazione, con errore che si riduce almeno di un fattore $\gamma$ a ogni passo.

Con $\gamma$ vicino a 1 la convergenza è lenta: con $\gamma=0.9$ servono circa 22 iterazioni per ridurre l'errore di 10 volte ($0.9^{22}\approx0.1$).

---

## 6. Policy iteration
([[22_reinforcement_learning.pdf#page=16|slide 16]])

1. Inizializza $\pi_0$ a caso.
2. Ripeti:
   1. **Policy evaluation**: risolvi il sistema di equazioni **lineari**
$$
U_i(s)=R(s)+\gamma\sum_{s'\in S}p(s'\mid s,\pi_i(s))\,U_i(s')\qquad\forall s\in S
$$
      dove $\pi_i(s)$ è l'azione che la policy $\pi_i$ prescrive nello stato $s$;
   2. **Policy improvement**:
$$
\pi_{i+1}(s)\leftarrow\arg\max_{a\in A}\sum_{s'\in S}p(s'\mid s,a)\,U_i(s')\qquad\forall s\in S
$$
   3. $i\leftarrow i+1$
3. finché la policy non migliora più.
4. Restituisci $\pi$.

**Perché la valutazione è lineare.** La policy è fissata, quindi l'azione in ogni stato è nota e il $\max$ sparisce. Restano $n$ equazioni lineari in $n$ incognite, che si risolvono esattamente in $O(n^3)$ ([[00a Prerequisiti Reinforcement Learning#4. Sistemi lineari piccoli|prerequisiti §4]]). In forma matriciale: $U=(I-\gamma P_\pi)^{-1}R$.

**Perché termina** (non nelle slide): ogni passo di improvement dà una policy almeno buona quanto la precedente. Se nessuno stato cambia azione, l'utilità soddisfa Bellman ed è ottima. Le policy deterministiche sono un numero finito ($|A|^{|S|}$), quindi l'algoritmo si ferma.

**Variante pratica** (modified policy iteration): invece di risolvere il sistema esattamente, si fanno pochi aggiornamenti $U(s)\leftarrow R(s)+\gamma\sum_{s'}p(s'\mid s,\pi(s))U(s')$, cioè un Bellman update **senza max**. È ciò che fa `POLICYEVALUATION` nell'ADP della nota 04.

---

## 7. Esempio - policy iteration
Corridoio, $r=-0.1$, $\gamma=0.9$, policy iniziale "sempre a sinistra" $\pi_0=(\leftarrow,\leftarrow)$.

**Valutazione di $\pi_0$** (con $U(T)=1$):
$$
\begin{cases}U(A)=-0.1+0.9\big(0.8\,U(A)+0.2\,U(B)\big)\\ U(B)=-0.1+0.9\big(0.8\,U(A)+0.2\cdot1\big)\end{cases}
$$
Dalla seconda $U(B)=0.08+0.72\,U(A)$. Sostituisco nella prima: $0.28\,U(A)=-0.1+0.18(0.08+0.72\,U(A))$, cioè $0.1504\,U(A)=-0.0856$. Quindi $U(A)=-0.569$ e $U(B)=-0.330$.

**Miglioramento**:

| Stato | $\rightarrow$ | $\leftarrow$ | $\pi_1$ |
|---|---|---|---|
| $A$ | $0.8(-0.330)+0.2(-0.569)=-0.378$ | $0.8(-0.569)+0.2(-0.330)=-0.521$ | $\rightarrow$ |
| $B$ | $0.8\cdot1+0.2(-0.569)=0.686$ | $0.8(-0.569)+0.2\cdot1=-0.255$ | $\rightarrow$ |

**Valutazione di $\pi_1=(\rightarrow,\rightarrow)$**: il sistema di [[00a Prerequisiti Reinforcement Learning#4. Sistemi lineari piccoli|prerequisiti §4]] dà $U(A)=0.5017$, $U(B)=0.7103$.

**Miglioramento**: la tabella di [[02 Utilità e policy ottima#Esempio - utilità del corridoio|02 §5]] dà di nuovo $(\rightarrow,\rightarrow)$. La policy non cambia → **stop** dopo 2 iterazioni, con le stesse utilità trovate da value iteration.

---

## 8. Esempio - ricompensa positiva
Stesso corridoio, ma $r=+0.5$: ogni passo **guadagna**. Value iteration converge a $U(A)=4.138$, $U(B)=3.660$.

| Stato | $\rightarrow$ | $\leftarrow$ | $\pi^*$ |
|---|---|---|---|
| $A$ | $0.8\cdot3.660+0.2\cdot4.138=3.755$ | $0.8\cdot4.138+0.2\cdot3.660=4.043$ | $\leftarrow$ |
| $B$ | $0.8\cdot1+0.2\cdot4.138=1.628$ | $0.8\cdot4.138+0.2\cdot1=3.511$ | $\leftarrow$ |

L'agente **scappa dall'uscita**, come nella griglia con $r>0$ ([[02 Utilità e policy ottima#4. Come cambia la policy ottima al variare di r|02 §4]]). Il $+1$ finale vale meno di qualche passo in più a $+0.5$. Grazie allo sconto i valori sono finiti: senza scivolate varrebbero $0.5/(1-0.9)=5$; sono un po' meno perché ogni tanto si scivola in $T$ e l'episodio finisce.

---

## 9. Value iteration contro policy iteration (non nelle slide)

| | Value iteration | Policy iteration |
|---|---|---|
| Cosa aggiorna | utilità, con il $\max$ | policy; utilità solo per valutarla |
| Un passo | economico: $O(\lvert S\rvert^2\lvert A\rvert)$ | costoso: sistema lineare $O(\lvert S\rvert^3)$ + improvement |
| Numero di passi | molti, soprattutto con $\gamma\approx1$ | pochi (spesso una manciata) |
| Arresto | soglia sulla variazione delle utilità: risultato approssimato | policy invariata: risultato esatto |

Entrambi richiedono di conoscere **tutto** l'MDP. Togliere questa ipotesi è il lavoro del reinforcement learning vero e proprio (nota 04).

---

> [!question] Autoverifica
> 1. Scrivi l'equazione di Bellman e spiegane i termini. → $U(s)=R(s)+\gamma\max_a\sum_{s'}p(s'\mid s,a)U(s')$: ricompensa immediata + utilità scontata attesa del prossimo stato con l'azione migliore.
> 2. Perché non si risolve come un sistema lineare? → Per il $\max$, che non è lineare.
> 3. Cosa garantisce la convergenza di value iteration? → Il Bellman update è una contrazione di fattore $\gamma<1$: punto fisso unico, convergenza da qualunque $U_0$.
> 4. Perché nella policy evaluation il sistema è lineare? → La policy fissa l'azione in ogni stato: niente $\max$.
> 5. Quando si ferma policy iteration? → Quando l'improvement non cambia nessuna azione; il numero di policy è finito, quindi succede sempre.
