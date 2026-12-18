---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
  - ripasso
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 99 – Formulario e domande d'esame (Chapter 03)
[[00 Indice FAI Chapter 03|↑ Indice]]

## Formulario

### Formulazione del problema
| | Formula / definizione |
|---|---|
| Componenti | initial state $s_0$; $\text{ACTIONS}(s)$; $\text{RESULT}(s,a)=s'$; goal test (explicit/implicit); path cost |
| Path cost | $\sum_i c(s_{i-1},a_i,s_i)$, step cost $\ge0$ |
| State space | definito implicitamente da $s_0$ + ACTIONS + RESULT; grafo diretto, ogni stato una volta |
| Soluzione ottima | path $s_0\to$ goal con path cost minimo |
| Abstraction | **valid**: ogni soluzione astratta si espande in una reale; **useful**: azioni astratte più facili |
| Assunzioni | atomic, fully observable, discrete, known, deterministic |
| Vacuum | $2\cdot2^2=8$ stati |
| 8-puzzle (slide) | $8!/2=20160$ stati raggiungibili; N-puzzle NP-complete |
| 8-queens | qualsiasi casella: $64\cdots57\approx1.8\cdot10^{14}$; incrementale una per colonna: 2057 |

### Search generalities
| | |
|---|---|
| Nodo | state, parent, action, path-cost $g$ (node ≠ state) |
| Frontier | FIFO → BFS; LIFO → DFS; priority queue ($O(\log n)$) → UCS/Greedy/A\* |
| Explored | hash table $O(1)$; graph search non espande stati già esplorati |
| Early test | alla generazione: BFS, DFS (soluzione un livello prima) |
| Late test | all'estrazione: UCS, Greedy, A\* (necessario per l'ottimalità) |
| Separation property | la frontier separa regione esplorata e inesplorata |
| Nodi in un albero | $1+b+\dots+b^m=O(b^m)$ |

### Strategie uninformed (tree search)
| Criterio | BFS | UCS | DFS | DLS | IDS | Bidirectional |
|---|---|---|---|---|---|---|
| **Completa?** | Sì $^a$ | Sì $^{a,b}$ | No | No | Sì $^a$ | Sì $^{a,d}$ |
| **Tempo** | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(b^m)$ | $O(b^l)$ | $O(b^d)$ | $O(b^{d/2})$ |
| **Spazio** | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(bm)$ | $O(bl)$ | $O(bd)$ | $O(b^{d/2})$ |
| **Ottima?** | Sì $^c$ | Sì | No | No | Sì $^c$ | Sì $^{c,d}$ |

$^a$ $b$ finito · $^b$ step cost $\ge\epsilon>0$ · $^c$ step cost tutti uguali · $^d$ entrambe le direzioni BFS.
Graph search: DFS completa su spazi finiti; tempo e spazio limitati dalla dimensione dello state space.

| | Formula |
|---|---|
| UCS effective depth | $1+\lfloor C^*/\epsilon\rfloor$ |
| Backtracking | memoria $O(m)$ |
| IDS | $N(\text{IDS})=d\,b+(d-1)b^2+\dots+1\cdot b^d$; $b=10,d=5$: $123\,000$ vs BFS $111\,110$ |
| Bidirectional | $b^{d/2}+b^{d/2}\ll b^d$ |

### Strategie informed
| | Formula |
|---|---|
| Best-first | frontier ordinata per $f(n)$ crescente |
| UCS / Greedy / A\* | $f=g$ / $f=h$ / $f=g+h$ |
| Euristica | $h(n)\ge0$, $h(\text{goal})=0$, dipende solo dallo stato |
| Admissible | $h(n)\le h^*(n)$ |
| Consistent | $h(n)\le c(n,a,n')+h(n')$ (disuguaglianza triangolare) |
| Relazione | consistent ⟹ admissible |
| Ottimalità A\* | tree: $h$ ammissibile; graph: $h$ consistente |
| Monotonia di $f$ | $h$ consistente ⟹ $f(n')\ge f(n)$ lungo ogni path |
| Contorni | espande tutti i nodi con $f<C^*$, alcuni con $f=C^*$, nessuno con $f>C^*$ |
| Completezza A\* | step cost $\ge\epsilon>0$, $b$ finito |
| Complessità A\* | $\epsilon=(h^*-h)/h^*$; tempo e spazio $O((b^\epsilon)^d)$ |
| GBFS | tempo e spazio $O(b^d)$ (slide; AIMA $O(b^m)$); tree non completa, graph completa se finito; non ottima |
| Dominance | $h_2\ge h_1\;\forall n$ (entrambe ammissibili) ⟹ $h_2$ migliore |
| Max di euristiche | $h_{12}=\max(h_1,h_2)$ ammissibile e domina entrambe |
| Effective branching factor | $N+1=1+b^*+(b^*)^2+\dots+(b^*)^d$; ideale $b^*=1$; es. $d=5$, $N=52\Rightarrow b^*=1.92$ |
| 8-puzzle | $h_1$ = misplaced tiles; $h_2$ = somma Manhattan; start slide: $h_1=6$, $h_2=14$, $h^*=26$ |
| Relaxed problem | costo esatto del rilassato ⟹ ammissibile e consistente |
| Memory-bounded | IDA\* (cutoff su $f$), RBFS (spazio lineare), (S)MA\* (scarta la foglia peggiore) |

### Numeri Romania da sapere
| | |
|---|---|
| Ottimo Arad → Bucharest | Arad, Sibiu, Rimnicu Vilcea, Pitesti, Bucharest = **418** |
| Greedy | Arad, Sibiu, Fagaras, Bucharest = **450** |
| A\* | ordine di estrazione: Arad 366, Sibiu 393, RV 413, Fagaras 415, Pitesti 415, Bucharest 418 |
| $h_{SLD}$ utili | Arad 366, Sibiu 253, Fagaras 176, RV 193, Pitesti 98, Timisoara 329, Zerind 374, Oradea 380, Craiova 160 |

## Possibili domande orali
Prova a rispondere ad alta voce, poi controlla nel file indicato.

1. Descrivi il paradigma del problem solving as search e le sue 4 fasi. → [[01 Problem-Solving Agents e formulazione del problema]]
2. Quali assunzioni sull'ambiente fa questo capitolo? → [[01 Problem-Solving Agents e formulazione del problema]]
3. Quali sono le 5 componenti di un problema? Formula il viaggio in Romania. → [[01 Problem-Solving Agents e formulazione del problema]]
4. Cos'è lo state space? Perché non lo si costruisce esplicitamente? → [[01 Problem-Solving Agents e formulazione del problema]]
5. Cos'è l'abstraction? Quando è valida e quando utile? → [[01 Problem-Solving Agents e formulazione del problema]]
6. Formula il vacuum world, l'8-puzzle e le 8 regine. Perché la formulazione incrementale delle regine è migliore? → [[02 Esempi di problemi]]
7. Differenza tra state space graph e search tree. → [[03 Tree Search e Graph Search]]
8. Tree search vs graph search: algoritmo, pro e contro, soluzione intermedia proposta dal prof. → [[03 Tree Search e Graph Search]]
9. Early vs late goal test: chi usa cosa e perché. → [[03 Tree Search e Graph Search]], [[05 Uniform-Cost Search]]
10. Redundant path e repeated state: perché sono pericolosi? → [[03 Tree Search e Graph Search]]
11. Separation property. → [[03 Tree Search e Graph Search]]
12. Stato vs nodo; come si implementano frontier ed explored. → [[04 Implementazione e valutazione delle strategie]]
13. Quali sono i criteri di valutazione di una strategia e i parametri $b$, $d$, $m$? → [[04 Implementazione e valutazione delle strategie]]
14. UCS: idea, implementazione, i due accorgimenti critici, proprietà. Esempio in cui l'early test sbaglia. → [[05 Uniform-Cost Search]]
15. BFS: idea, proprietà, perché la memoria è il problema principale. → [[06 Breadth-First Search]]
16. Perché BFS/DFS non vanno implementate come UCS? → [[06 Breadth-First Search]], [[07 Depth-First Search e Backtracking]]
17. DFS: proprietà e perché è preferita a BFS. Backtracking search. → [[07 Depth-First Search e Backtracking]]
18. DLS: idea, esiti failure/cutoff, svantaggi. → [[08 Depth-Limited, Iterative Deepening e Bidirectional]]
19. IDS: proprietà; dimostra che il tempo è $O(b^d)$ con il conto dei nodi rigenerati. → [[08 Depth-Limited, Iterative Deepening e Bidirectional]]
20. Bidirectional search: idea e limiti. → [[08 Depth-Limited, Iterative Deepening e Bidirectional]]
21. Tabella di confronto delle strategie uninformed. → [[08 Depth-Limited, Iterative Deepening e Bidirectional]]
22. Cos'è un'euristica? Cos'è la best-first search? → [[09 Informed Search e Greedy Best-First]]
23. Greedy best-first: esegui l'esempio della Romania; è ottima? È completa? → [[09 Informed Search e Greedy Best-First]]
24. A\*: definizione di $f$, esempio della Romania. → [[10 A-star Search]]
25. Euristiche ammissibili e consistenti: definizioni, relazione, controesempio. → [[10 A-star Search]]
26. Quando A\* è ottimo (tree e graph)? Perché? → [[10 A-star Search]]
27. f-contours; UCS vs A\*; quali nodi espande A\*. → [[10 A-star Search]]
28. Completezza e complessità di A\*. → [[10 A-star Search]]
29. Memory-bounded search: IDA\*, RBFS, SMA\*. → [[11 Memory-bounded Search e Heuristic Functions]]
30. Dominanza tra euristiche; $\max$ di euristiche; esempio 8-puzzle con $h_1$ e $h_2$. → [[11 Memory-bounded Search e Heuristic Functions]]
31. Effective branching factor: definizione e uso. → [[11 Memory-bounded Search e Heuristic Functions]]
32. Come si costruiscono euristiche ammissibili da problemi rilassati (anche automaticamente)? → [[11 Memory-bounded Search e Heuristic Functions]]

## Esercizi tipo
- UCS / BFS / DFS / IDS, tree e graph, su un grafo dato (figli in ordine numerico/alfabetico): scrivere la **sequenza di estrazioni** e lo stato della **frontier** a ogni passo. Modello: [[05 Uniform-Cost Search#Esercizio UCS sulla Romania|UCS sulla Romania]].
- 4-queens incrementale con BFS/DFS/IDS: tree e graph coincidono (ogni stato ha un solo path).
- A\* sulla Romania modificata → [[10 A-star Search#Esercizio A-star sulla Romania modificata]] (soluzione: costo 802 via Zerind, Oradea, Neamt, Iasi, Vaslui, Urziceni).
- Calcolo di $h_1$, $h_2$ su uno stato dell'8-puzzle; verifica di ammissibilità/consistenza di una $h$ data su un grafo (controlla $h(n)\le c+h(n')$ **arco per arco**).
