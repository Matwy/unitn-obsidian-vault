---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 11 – Memory-bounded Search e Heuristic Functions
Slide: [[HANDOUTS-03-search.pdf#page=175|slide 100]] → [[HANDOUTS-03-search.pdf#page=185|slide 110]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Memory-bounded heuristic search [cenni] ([[HANDOUTS-03-search.pdf#page=175|slide 100]])
Soluzioni al problema di **spazio** di A\* che **mantengono completezza e ottimalità**:

| Algoritmo | Idea |
|---|---|
| **IDA\*** (Iterative-Deepening A\*) | come IDS, ma il **cutoff è l'$f$-cost** ($g+h$) invece della profondità |
| **RBFS** (Recursive Best-First Search) | cerca di imitare la best-first search standard usando solo **spazio lineare** |
| **(S)MA\*** ((Simplified) Memory-bounded A\*) | quando la memoria è piena, **scarta la foglia peggiore** (quella con $f$ più alto) |

> [!tip] IDA\* in due righe
> Iterazione 1: cutoff $=f(\text{radice})$. DFS che taglia ogni nodo con $f>$ cutoff. Se non trova il goal, il nuovo cutoff è il **minimo $f$ tra i nodi tagliati**. Memoria lineare come DFS, stesso ordine di esplorazione "a contorni" di A\*. È lo stesso rapporto che c'è tra IDS e BFS ([[08 Depth-Limited, Iterative Deepening e Bidirectional]]).

## Il problema principale ([[HANDOUTS-03-search.pdf#page=177|slide 102]])
> [!question] Qual è la **migliore** euristica ammissibile/consistente?

## Dominance ([[HANDOUTS-03-search.pdf#page=178|slide 103]])
> [!info] Definizione
> Siano $h_1(n)$, $h_2(n)$ **ammissibili**. $h_2$ **domina** $h_1$ sse
> $$h_2(n)\ge h_1(n)\qquad\forall n$$
> ⟹ **$h_2$ è migliore per la ricerca**: è **più vicina a $h^*(n)$** (stima più alta ma sempre ottimistica).

Perché è migliore: A\* espande tutti i nodi con $f(n)<C^*$, cioè con $h(n)<C^*-g(n)$. Con un'$h$ più alta **meno nodi** soddisfano questa condizione ⟹ **pruning più aggressivo**. Ogni nodo espanso con $h_2$ è espanso anche con $h_1$.

> [!tip] Combinare euristiche
> Date $h_1,h_2$ ammissibili, sia $h_{12}(n)\stackrel{\text{def}}{=}\max(h_1(n),h_2(n))$:
> - $h_{12}$ è **ancora ammissibile** (il massimo di due sottostime è ancora una sottostima)
> - $h_{12}$ **domina entrambe** $h_1$ e $h_2$
>
> Utile quando nessuna delle due domina l'altra: si prende la migliore **nodo per nodo**.

## Esempio 8-puzzle
Slide [[HANDOUTS-03-search.pdf#page=179|slide 104]]. Due euristiche classiche:
- $h_1(n)$ = **numero di tessere fuori posto** (*misplaced tiles*)
- $h_2(n)$ = **somma delle distanze di Manhattan** di tutte le tessere (numero di caselle dalla posizione desiderata)

Start state `7 2 4 / 5 _ 6 / 8 3 1`, goal `1 2 3 / 4 5 6 / 7 8 _`.

| Tessera | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Fuori posto? | sì | no | sì | sì | sì | no | sì | sì |
| Manhattan | 4 | 0 | 3 | 3 | 1 | 0 | 2 | 1 |

- $h_1(S)=6$
- $h_2(S)=4+0+3+3+1+0+2+1=14$
- $h^*(S)=26$ (costo reale)
- entrambe **ammissibili** ($\le$ numero di passi reali per risolvere): ogni tessera fuori posto richiede almeno 1 mossa ($h_1$), e almeno tante mosse quanta è la sua distanza di Manhattan ($h_2$), perché ogni mossa sposta una tessera di una casella
- **$h_2$ domina $h_1$**: ogni tessera fuori posto ha distanza di Manhattan $\ge1$

> [!example] Come si calcola la Manhattan di una tessera
> Tessera 1 in basso a destra, posizione $(2,2)$; nel goal sta in $(0,0)$: $|2-0|+|2-0|=4$. Tessera 3 in $(2,1)$, goal $(0,2)$: $2+1=3$.

## Quality of heuristics: effective branching factor ([[HANDOUTS-03-search.pdf#page=181|slide 106]])
> [!info] Effective branching factor $b^*$
> Il branching factor che dovrebbe avere un **albero uniforme di profondità $d$** per contenere $N+1$ nodi:
> $$N+1=1+b^*+(b^*)^2+\dots+(b^*)^d$$
> con $N$ = **numero di nodi generati** dalla ricerca A\*.

- es. $d=5$, $N=52$ ⟹ $b^*=1.92$ (verifica: $1+1.92+3.69+7.08+13.59+26.09\approx53.4\approx53$ ✓)
- la misura sperimentale di $b^*$ è **abbastanza costante** sui problemi difficili ⟹ è una **buona guida** all'utilità complessiva dell'euristica
- **valore ideale** di $b^*$: **1** (si genera solo il path della soluzione)

## Performance: IDS vs A\* ([[HANDOUTS-03-search.pdf#page=182|slide 107]])
Media su 100 istanze random dell'8-puzzle per ogni profondità $d$:

| $d$ | IDS (nodi) | A\*($h_1$) | A\*($h_2$) | $b^*$ IDS | $b^*$ A\*($h_1$) | $b^*$ A\*($h_2$) |
|---|---|---|---|---|---|---|
| 2 | 10 | 6 | 6 | 2.45 | 1.79 | 1.79 |
| 4 | 112 | 13 | 12 | 2.87 | 1.48 | 1.45 |
| 6 | 680 | 20 | 18 | 2.73 | 1.34 | 1.30 |
| 8 | 6 384 | 39 | 25 | 2.80 | 1.33 | 1.24 |
| 10 | 47 127 | 93 | 39 | 2.79 | 1.38 | 1.22 |
| 12 | 3 644 035 | 227 | 73 | 2.78 | 1.42 | 1.24 |
| 14 | – | 539 | 113 | – | 1.44 | 1.23 |
| 16 | – | 1 301 | 211 | – | 1.45 | 1.25 |
| 18 | – | 3 056 | 363 | – | 1.46 | 1.26 |
| 20 | – | 7 276 | 676 | – | 1.47 | 1.27 |
| 22 | – | 18 094 | 1 219 | – | 1.48 | 1.28 |
| 24 | – | 39 135 | 1 641 | – | 1.48 | 1.26 |

> [!important] ⟹ Miglioramento **drammatico**
> A $d=12$: IDS genera $3.6$ milioni di nodi, A\*($h_1$) 227, A\*($h_2$) **73** (50 000 volte meno). E $h_2$ batte sempre $h_1$, come previsto dalla **dominanza**. Nota come $b^*$ resta quasi costante al variare di $d$ per ogni metodo.

## Euristiche ammissibili da problemi rilassati ([[HANDOUTS-03-search.pdf#page=183|slide 108]]) ⚠️
> [!info] Idea chiave
> Un'euristica ammissibile si può ricavare dal **costo della soluzione esatta di una versione rilassata** (*relaxed*) del problema, cioè con **meno vincoli** sulle azioni.

| Rilassamento dell'8-puzzle | Soluzione più corta data da |
|---|---|
| una tessera può muoversi da **qualsiasi** casella a **qualsiasi** altra | $h_1$ (misplaced tiles): una mossa per ogni tessera fuori posto |
| una tessera può muoversi in **qualsiasi casella adiacente** (anche occupata) | $h_2$ (Manhattan): ogni tessera fa il suo percorso minimo indipendentemente |

**Perché funziona**:
1. il problema rilassato **aggiunge archi** allo state space
2. ⟹ ogni soluzione ottima del problema originale è **anche** soluzione del problema rilassato
3. ⟹ il costo ottimo del rilassato è $\le$ quello dell'originale ⟹ è un'**euristica ammissibile**
4. inoltre l'euristica derivata è un **costo esatto** per il problema rilassato ⟹ deve rispettare la **disuguaglianza triangolare** ⟹ è **consistente**

## Inferire euristiche automaticamente ([[HANDOUTS-03-search.pdf#page=184|slide 109]])
Se la definizione del problema è scritta in un **linguaggio formale**, si possono costruire i problemi rilassati **automaticamente**.

> [!example] Azioni dell'8-puzzle
> Una tessera può muoversi dalla casella $A$ alla casella $B$ **se**
> 1. $A$ è **adiacente** (orizzontalmente o verticalmente) a $B$, **e**
> 2. $B$ è **vuota**
>
> Rimuovendo una o entrambe le condizioni si ottengono **3 problemi rilassati**:
> - **(a)** una tessera può muoversi da $A$ a $B$ se $A$ è adiacente a $B$ → corrisponde a $h_2$ (Manhattan)
> - **(b)** una tessera può muoversi da $A$ a $B$ se $B$ è vuota → (euristica di Gaschnig, non nelle slide: conta gli scambi con la casella vuota)
> - **(c)** una tessera può muoversi da $A$ a $B$ → corrisponde a $h_1$ (misplaced tiles)

Il tool **ABSolver** genera euristiche di questo tipo automaticamente.

> [!warning] Il rilassato deve essere **facile**
> Il rilassamento serve solo se il problema rilassato si risolve **senza ricerca** (in forma chiusa, come Manhattan). Altrimenti calcolare $h$ costerebbe quanto risolvere il problema.

## Imparare euristiche ammissibili ([[HANDOUTS-03-search.pdf#page=185|slide 110]])
Un altro modo per trovare un'euristica: **learning from experience**.
- *Experience* = risolvere **tantissimi** 8-puzzle (si ottengono coppie stato → costo reale $h^*$)
- un algoritmo di **inductive learning** può poi **predire i costi** per gli altri stati che si incontrano durante la ricerca

> [!note] Non c'è garanzia di ammissibilità: un'euristica imparata può sovrastimare, quindi A\* perde la garanzia di ottimalità (ma spesso trova comunque ottime soluzioni, molto velocemente).

## Autoverifica
> [!question]- Cita tre algoritmi memory-bounded e la loro idea.
> IDA\*: IDS con cutoff su $f=g+h$. RBFS: best-first ricorsiva in spazio lineare. (S)MA\*: A\* che, a memoria piena, scarta la foglia peggiore.

> [!question]- Cosa vuol dire che $h_2$ domina $h_1$? Perché è meglio?
> $h_2(n)\ge h_1(n)$ per ogni $n$ (entrambe ammissibili). È più vicina a $h^*$ ⟹ A\* espande meno nodi.

> [!question]- Come combini due euristiche ammissibili?
> $h_{12}=\max(h_1,h_2)$: ammissibile e domina entrambe.

> [!question]- Calcola $h_1$ e $h_2$ per lo stato `7 2 4 / 5 _ 6 / 8 3 1`.
> $h_1=6$, $h_2=14$ ($h^*=26$).

> [!question]- Cos'è l'effective branching factor? Qual è il valore ideale?
> Il $b^*$ tale che un albero uniforme di profondità $d$ abbia $N+1$ nodi; ideale 1.

> [!question]- Perché il costo ottimo di un problema rilassato è un'euristica ammissibile e consistente?
> Il rilassato aggiunge archi, quindi le soluzioni originali sono ancora soluzioni: il suo ottimo è $\le$ di quello vero (ammissibile). È un costo esatto, quindi rispetta la disuguaglianza triangolare (consistente).

> [!question]- Quali rilassamenti dell'8-puzzle danno $h_1$ e $h_2$?
> Nessuna condizione ($A\to B$ sempre) → $h_1$. Solo adiacenza → $h_2$.
