---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 02 – Esempi di problemi
Slide: [[HANDOUTS-03-search.pdf#page=18|slide 14]] → [[HANDOUTS-03-search.pdf#page=25|slide 21]] · [[00 Indice FAI Chapter 03|↑ Indice]]

Ogni esempio è formulato con lo schema di [[01 Problem-Solving Agents e formulazione del problema|01]]: **States, Initial State, Actions, Transition Model, Goal Test, Path Cost**. L'obiettivo è saper **formulare** un problema e **contare** la dimensione dello state space.

## Toy example: Simple Vacuum Cleaner ([[HANDOUTS-03-search.pdf#page=18|slide 14]])
Due stanze $A$ e $B$, ognuna pulita o sporca; l'aspirapolvere si trova in una delle due.

| Componente | Valore |
|---|---|
| **States** | 2 posizioni × ogni stanza $\{clean, dirty\}$: $2\cdot2^2=8$ stati |
| **Initial State** | uno qualsiasi |
| **Actions** | $\{Left, Right, Suck\}$ |
| **Transition Model** | $Left$ porta in $A$, $Right$ porta in $B$; $Suck$ pulisce la stanza corrente; muoversi a sinistra in $A$ (a destra in $B$) o aspirare una stanza pulita ⟹ **nessun effetto** |
| **Goal Test** | entrambe le stanze pulite |
| **Path Cost** | ogni passo costa 1 ⟹ path cost = numero di passi |

> [!example] Perché 8 stati
> Posizione del robot: 2 possibilità. Stato di $A$: 2. Stato di $B$: 2. Totale $2\cdot2\cdot2=8$. Con $n$ stanze sarebbero $n\cdot2^n$.
> Il grafo degli stati nella slide ha archi $L$, $R$, $S$ e **self-loop** dove l'azione non ha effetto.

## Toy example: 8-Puzzle ([[HANDOUTS-03-search.pdf#page=19|slide 15]], [[HANDOUTS-03-search.pdf#page=20|slide 16]])
Griglia $3\times3$ con 8 tessere numerate e una casella vuota.

| Componente | Valore |
|---|---|
| **States** | posizione (intera) di ogni tessera; nelle slide: $8!/2=20160$ stati raggiungibili |
| **Initial State** | uno qualsiasi |
| **Actions** | muovere la **casella vuota** $\{Left, Right, Up, Down\}$ |
| **Transition Model** | la casella vuota si scambia con la tessera nella posizione di arrivo |
| **Goal Test** | lo stato corrisponde alla configurazione goal |
| **Path Cost** | ogni passo costa 1 ⟹ path cost = numero di passi |

> [!tip] Trucco di formulazione
> Invece di "muovi la tessera 5 a sinistra" (fino a $8\times4$ azioni) si muove la **casella vuota**: al massimo **4 azioni** per stato → $b\le4$.

**N-Puzzle** ($N=k^2-1$): il problema (trovare la soluzione ottima) è **NP-complete**; le slide riportano $N!/2$ stati raggiungibili, es. $k=3\Rightarrow20160$, $k=4\Rightarrow653\,837\,184\,000$.

> [!warning] Attenzione ai numeri
> Le slide contano $N!/2$. Contando anche la casella vuota come posizione, AIMA dà $9!/2=181\,440$ stati raggiungibili per l'8-puzzle (e $16!/2\approx10^{13}$ per il 15-puzzle). Il "/2" c'è perché **metà** delle permutazioni non è raggiungibile (argomento di parità). All'esame usa i numeri delle slide ma sappi da dove viene il fattore $1/2$.

La slide 16 mostra l'espansione del search tree: dallo stato iniziale si generano 2–4 figli (uno per ogni mossa possibile della casella vuota), e così via.

## Toy example: 8-Queens ([[HANDOUTS-03-search.pdf#page=21|slide 17]], [[HANDOUTS-03-search.pdf#page=22|slide 18]])
Mettere 8 regine su una scacchiera $8\times8$ in modo che nessuna ne attacchi un'altra (stessa riga, colonna o diagonale).

### Formulazione "ingenua" (incremental, qualsiasi casella)
| Componente | Valore |
|---|---|
| **States** | qualsiasi disposizione di 0–8 regine sulla scacchiera ⟹ $64\cdot63\cdots57\approx1.8\cdot10^{14}$ sequenze possibili |
| **Initial State** | scacchiera vuota |
| **Actions** | aggiungere una regina in **qualsiasi casella vuota** |
| **Transition Model** | restituisce la scacchiera con la regina aggiunta |
| **Goal Test** | 8 regine sulla scacchiera, nessuna attaccata |
| **Path Cost** | nessuno (conta solo lo stato finale, non il percorso) |

### Formulazione migliore (incremental, una per colonna) ([[HANDOUTS-03-search.pdf#page=23|slide 19]])
| Componente | Valore |
|---|---|
| **States** | $n\le8$ regine, **una per colonna** nelle $n$ colonne più a sinistra, **nessuna attaccata** ⟹ solo **2057** sequenze possibili |
| **Actions** | aggiungere una regina in una casella della **colonna vuota più a sinistra** tale che **non sia attaccata** |

> [!important] Morale
> Stesso problema, due formulazioni: da $\approx1.8\cdot10^{14}$ a $2057$. **Una buona formulazione riduce lo state space di molti ordini di grandezza**, prima ancora di scegliere l'algoritmo. Il trucco è spostare i vincoli del goal dentro le azioni (non genero mai stati "sbagliati").

> [!note] Path cost "none"
> Nelle 8 regine interessa **lo stato goal**, non il cammino: qualunque sequenza che arriva a una configurazione valida va bene. Questo tipo di problema verrà trattato meglio con la local search e i CSP ([[HANDOUTS-04-beyond-classicalsearch.pdf|Ch. 04]], [[HANDOUTS-05-CSPs.pdf|Ch. 05]]).

## Real-world example: Robotic Assembly ([[HANDOUTS-03-search.pdf#page=24|slide 20]])
| Componente | Valore |
|---|---|
| **States** | coordinate **reali** degli angoli dei giunti del robot e delle parti dell'oggetto da assemblare |
| **Initial State** | qualsiasi posizione del braccio e configurazione dell'oggetto |
| **Actions** | movimenti **continui** dei giunti |
| **Transition Model** | posizione risultante dal movimento |
| **Goal Test** | assemblaggio completo (senza il robot) |
| **Path Cost** | tempo di esecuzione |

> [!warning] Questo esempio **viola** l'assunzione *discrete*
> Stati e azioni sono continui: per applicare le tecniche del capitolo bisogna prima **discretizzare** (astrazione).

## Altri esempi reali ([[HANDOUTS-03-search.pdf#page=25|slide 21]])
- Airline travel planning
- Touring problems (es. commesso viaggiatore)
- VLSI layout
- Robot navigation
- Automatic assembly sequencing
- Protein design

## Autoverifica
> [!question]- Formula il vacuum world. Quanti stati ha?
> States: posizione × pulizia di 2 stanze = $2\cdot2^2=8$; actions Left/Right/Suck; goal: tutto pulito; costo 1 per passo.

> [!question]- Perché nell'8-puzzle si muove la casella vuota e non le tessere?
> Così ci sono al più 4 azioni per stato (branching factor piccolo) e la formulazione è più semplice.

> [!question]- Confronta le due formulazioni delle 8 regine.
> Qualsiasi casella: $\approx1.8\cdot10^{14}$ sequenze. Una regina per colonna, mai attaccata: 2057. La formulazione cambia la dimensione dello state space di ordini di grandezza.

> [!question]- Perché le 8 regine non hanno path cost?
> Interessa solo la configurazione finale, non come ci si arriva.

> [!question]- Quale assunzione del capitolo viola il robotic assembly?
> Discrete (stati e azioni continui).
