---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Chapter 03 – Problem Solving as Search

Slide: [[HANDOUTS-03-search.pdf]] (Sebastiani, 110 slide, versione del 18/09/2026; HANDOUTS = senza animazioni. Con animazioni: [[03-search.pdf]])

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella slide negli HANDOUTS (senza animazioni).

> [!tip] Parti da qui
> Il capitolo usa grafi, alberi, notazione $O(\cdot)$, serie geometriche e strutture dati (queue, stack, priority queue, hash table). Se ti mancano, leggi prima [[00a Prerequisiti FAI Chapter 03]]: tutto spiegato da zero con esempi. Le proprietà dell'ambiente (fully observable, deterministic, …) vengono dal [[HANDOUTS-02-IntelligentAgents.pdf|Chapter 02]].

> [!info] Fonti
> Questi appunti riorganizzano e completano quelli già scritti in [[Foundations of Artificial Intelligence#Lezione 3]] (slide 4–21) e in [[03 Problem Solving as Search]] (slide 22–110).

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti FAI Chapter 03]] | – |
| 1 | [[01 Problem-Solving Agents e formulazione del problema]] | 4–12 |
| 2 | [[02 Esempi di problemi]] | 14–21 |
| 3 | [[03 Tree Search e Graph Search]] | 23–34 |
| 4 | [[04 Implementazione e valutazione delle strategie]] | 36–41 |
| 5 | [[05 Uniform-Cost Search]] | 43–48 |
| 6 | [[06 Breadth-First Search]] | 50–57 |
| 7 | [[07 Depth-First Search e Backtracking]] | 59–66 |
| 8 | [[08 Depth-Limited, Iterative Deepening e Bidirectional]] | 68–75 |
| 9 | [[09 Informed Search e Greedy Best-First]] | 77–86 |
| 10 | [[10 A-star Search]] | 88–98 |
| 11 | [[11 Memory-bounded Search e Heuristic Functions]] | 100–110 |
| ★ | [[99 Formulario e domande FAI Chapter 03]] | ripasso |

(Le slide 1–3, 13, 22, 24, 30, 35, 39, 42, 49, 58, 67, 76, 81, 87, 99, 101 sono copertina e outline.)

## Mappa del capitolo
```mermaid
graph TD
  A[Problema: goal + formulazione] --> B[State space implicito]
  B --> C[Search: genero un search tree]
  C --> D[Tree search: può ripetere stati]
  C --> E[Graph search: explored set]
  C --> F[La strategia = ordine di estrazione dalla frontier]
  F --> G[Uninformed]
  F --> H[Informed: usa h n]
  G --> G1[UCS: priority queue su g]
  G --> G2[BFS: FIFO]
  G --> G3[DFS: LIFO]
  G3 --> G4[DLS: DFS con limite l]
  G4 --> G5[IDS: DLS con l = 0,1,2,...]
  G --> G6[Bidirectional]
  H --> H1[Greedy: f = h]
  H --> H2[A*: f = g + h]
  H2 --> H3[Memory-bounded: IDA*, RBFS, SMA*]
  H2 --> H4[Euristiche: admissible, consistent, dominance, relaxed problems]
```

## Il filo logico in 5 righe
1. Un agente che conosce **cosa** vuole (goal) ma non **come** ottenerlo deve **cercare**: formula il problema con 5 componenti (initial state, ACTIONS, RESULT, goal test, path cost) che definiscono **implicitamente** lo state space.
2. La ricerca costruisce un **search tree** a partire dallo stato iniziale espandendo nodi; le foglie correnti formano la **frontier**. Tree search può ripetere stati, graph search li ricorda (**explored set**) pagando in memoria.
3. **Tutti** gli algoritmi del capitolo sono lo stesso schema: cambia solo **quale nodo estraggo dalla frontier** (FIFO → BFS, LIFO → DFS, priority queue su $g$ → UCS) e **quando faccio il goal test** (early vs late).
4. Le strategie si confrontano su **completeness, time, space, optimality** in funzione di $b$, $d$, $m$ (e $C^*$, $\epsilon$). IDS è il miglior compromesso uninformed: tempo $O(b^d)$ e memoria $O(bd)$.
5. Con una **euristica** $h(n)$ la ricerca si orienta verso il goal: **Greedy** ($f=h$) è veloce ma non ottima; **A\*** ($f=g+h$) è ottima se $h$ è **admissible** (tree) o **consistent** (graph). Le buone euristiche si ottengono da **problemi rilassati**; il problema che resta è la **memoria**.
