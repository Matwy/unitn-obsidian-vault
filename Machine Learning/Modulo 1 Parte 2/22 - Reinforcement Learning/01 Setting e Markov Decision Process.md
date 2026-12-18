---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Setting e Markov Decision Process
Slide: [[22_reinforcement_learning.pdf#page=2|2]]–[[22_reinforcement_learning.pdf#page=7|7]] · Indice: [[00 Indice Reinforcement Learning]] · Dopo: [[02 Utilità e policy ottima]]

> [!abstract] In breve
> Nel reinforcement learning nessuno dice all'agente quale sia l'azione giusta. L'agente riceve solo una **ricompensa** numerica dopo ogni azione e deve imparare una **policy** che massimizzi la ricompensa **complessiva**, futuro compreso. Due difficoltà tipiche: la **ricompensa ritardata** (una mossa buona si vede solo molte mosse dopo) e il compromesso **esplorazione/sfruttamento**. Il modello formale è il **Markov Decision Process**: stati $S$, stati terminali $S_G$, azioni $A$, modello di transizione $P(s'\mid s,a)$ e ricompensa $R(s,a,s')$.

---

## 1. Il setting
([[22_reinforcement_learning.pdf#page=2|slide 2]])

- L'agente ha un insieme di **stati** possibili $S$ e, per ogni stato, un insieme di **azioni** $A$ che lo portano in un nuovo stato.
- Facendo l'azione $a$ nello stato $s$ riceve una **ricompensa immediata** $r(s,a)$.
- **Obiettivo**: imparare una **policy**, cioè una regola che per ogni stato $s$ sceglie l'azione $a$ che massimizza la ricompensa **totale** (incluse le mosse future).
- Due problemi specifici:
  - **delayed reward**: il merito di un'azione può dipendere da ricompense che arrivano molto dopo (a scacchi si sa solo alla fine se una mossa era buona). Bisogna capire a quale azione passata attribuire una ricompensa (*credit assignment*);
  - **exploitation vs exploration**: conviene usare le azioni che sembrano buone oppure provarne di nuove che potrebbero essere migliori? (nota 05)
- Applicazioni: policy di movimento per **robot**, problemi di **scheduling sequenziale**, **giochi** ([[22_reinforcement_learning.pdf#page=4|slide 4]]: robotica e game playing, es. Backgammon, Go, Atari).

### Differenza con il supervised learning (non nelle slide)

| | Supervised | Reinforcement |
|---|---|---|
| Segnale | etichetta corretta $y$ per ogni $\mathbf x$ | solo una ricompensa scalare, spesso ritardata |
| Dati | i.i.d., fissati prima | dipendono dalle azioni dell'agente |
| Obiettivo | predire $y$ | massimizzare la ricompensa cumulata |
| Errore | "la risposta giusta era $y$" | "questa azione è andata bene/male", non dice quale era la migliore |

Lo schema della [[22_reinforcement_learning.pdf#page=3|slide 3]] è il ciclo agente–ambiente:

```mermaid
graph LR
  AG[Agente<br/>policy π] -->|azione a_t| ENV[Ambiente]
  ENV -->|stato s_t+1| AG
  ENV -->|ricompensa r_t+1| AG
```

---

## 2. Decisioni sequenziali
([[22_reinforcement_learning.pdf#page=5|slide 5]])

- L'agente prende una **sequenza** di decisioni (es. mosse in un labirinto).
- Vuole massimizzare una **funzione di utilità** (es. evitare i buchi, uscire dal labirinto).
- C'è **incertezza** sull'esito di ogni decisione (es. il pavimento è scivoloso: provo ad andare avanti ma scivolo di lato).

L'incertezza è la differenza rispetto alla ricerca classica di Fondamenti di IA: lì una sequenza di azioni (un piano) basta, qui no. Non so in che stato finirò, quindi serve una regola per **ogni** stato possibile, cioè una policy.

---

## 3. Markov Decision Process
([[22_reinforcement_learning.pdf#page=6|slide 6]])

Un **MDP** è formato da:
- un insieme di **stati** $S$ in cui l'agente può trovarsi a ogni istante;
- un insieme (eventualmente vuoto) di **stati terminali** $S_G\subset S$: quando l'agente ci arriva, l'episodio finisce;
- un insieme di **azioni** $A$;
- un **modello di transizione**
$$
P(s'\mid s,a)\qquad s,s'\in S,\ a\in A
$$
  cioè la probabilità di finire in $s'$ facendo $a$ in $s$. Per ogni $(s,a)$: $\sum_{s'}P(s'\mid s,a)=1$;
- una **ricompensa** $R(s,a,s')$ per aver fatto $a$ in $s$ ed essere arrivati in $s'$.

**Markov**: la probabilità del prossimo stato dipende **solo** dallo stato corrente e dall'azione, non da come ci si è arrivati ([[00a Prerequisiti Reinforcement Learning#3. Proprietà di Markov e catene di Markov|prerequisiti §3]]). Lo stato deve quindi contenere tutto ciò che serve a prevedere il futuro.

> [!note] Ricompensa sullo stato
> Da [[22_reinforcement_learning.pdf#page=9|slide 9]] in poi le slide usano la versione semplificata $R(s)$: la ricompensa dipende solo dallo stato. La riceve chi è **in** $s$ (nelle formule è $R(s_0)+\gamma R(s_1)+\cdots$, quindi anche lo stato iniziale conta). Il caso generale $R(s_t,a_t,s_{t+1})$ cambia le formule solo spostando la ricompensa dentro la somma su $s'$.

---

## 4. L'esempio della griglia 4×3
([[22_reinforcement_learning.pdf#page=7|slide 7]], da Russell & Norvig)

```
 3 |     |     |     | +1  |
 2 |     |#####|     | -1  |
 1 |START|     |     |     |
      1     2     3     4
```

- **Stato**: la cella occupata. Le coordinate sono (colonna, riga); la cella (2,2) è un muro.
- **Stati terminali**: (4,2) con ricompensa $-1$ e (4,3) con $+1$.
- **Azioni**: UP, DOWN, LEFT, RIGHT.
- **Transizioni**: con $0.8$ ci si muove nella direzione voluta, con $0.1$ in ciascuna delle due direzioni **perpendicolari**. Se si sbatte contro un muro o il bordo, si resta fermi.
- **Ricompense**: $R((4,2))=-1$, $R((4,3))=+1$, tutte le altre $R(s)=r$ (tipicamente $r=-0.04$, un piccolo costo per ogni passo).

Esempio di transizione: da (1,1) con UP si va in (1,2) con $0.8$; con $0.1$ si va a destra in (2,1); con $0.1$ si va a sinistra, si sbatte sul bordo e si resta in (1,1).

> [!example] Perché il piano fisso non basta
> Il piano UP, UP, RIGHT, RIGHT, RIGHT da (1,1) arriva a $+1$ solo con probabilità $0.8^5\approx0.328$ (più $0.1^4\cdot0.8\approx0.0001$ dalla strada che per caso gira attorno dal basso: in totale circa $0.328$, conti di Russell & Norvig). Una policy invece reagisce: se scivolo, in ogni cella so cosa fare.

### Il corridoio degli appunti
L'esempio che uso nei conti ([[00 Indice Reinforcement Learning#Esempio che uso in tutti gli appunti (non nelle slide)|indice]]) è lo stesso schema in piccolo: stati $A,B,T$, $T$ terminale con $+1$, $r=-0.1$, $0.8$ nella direzione voluta e $0.2$ in quella opposta.

---

> [!question] Autoverifica
> 1. Quali sono i cinque ingredienti di un MDP? → $S$, $S_G\subset S$, $A$, $P(s'\mid s,a)$, $R(s,a,s')$.
> 2. Cosa significa "Markov" in MDP? → Il prossimo stato dipende solo dallo stato e dall'azione correnti, non dalla storia.
> 3. Perché in un ambiente stocastico serve una policy e non un piano? → Non so in che stato finirò dopo ogni azione: serve una decisione per ogni stato possibile.
> 4. Che cos'è il problema della ricompensa ritardata? → La ricompensa di un'azione può arrivare molti passi dopo; bisogna attribuirla alle azioni giuste.
