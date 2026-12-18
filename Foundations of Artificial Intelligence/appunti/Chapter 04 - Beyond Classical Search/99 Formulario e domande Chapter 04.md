---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
  - ripasso
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 99 – Formulario e domande d'esame (Chapter 04)
[[00 Indice Chapter 04|↑ Indice]]

## Formulario

### Mappa delle ipotesi
| Ipotesi classica rilassata | Tecnica | Forma della soluzione |
|---|---|---|
| 4. soluzione = sequenza | local search | uno **stato** |
| 2. deterministico | AND-OR search | **contingency plan** (anche ciclico) |
| 1. observable (nessuna osservazione) | sensorless search sui belief state | **sequenza** di azioni |
| 1. observable (osservazioni parziali) | AND-OR search sui belief state | **piano condizionale** |
| 3. known environment | online search | azioni decise passo per passo |

### Local search
| | Formula / regola |
|---|---|
| N-queens | stato = riga di ogni regina; $h$ = coppie in attacco; mossa = sposta una regina nella colonna; goal $h=0$ |
| TSP | stato = permutazione; $h$ = lunghezza del tour; mossa = 2-swap |
| Hill-climbing | vai al vicino migliore; stop se `neighbor.VALUE ≤ current.VALUE`; memoria $O(1)$; incompleto |
| Trappole | local optima, flat local optima / shoulders (plateaux), ridges |
| Sideways moves | limite di mosse consecutive (es. 100); 8-queens: $14\%\to94\%$ |
| Varianti H.C. | stochastic (a caso tra le salite), first-choice (primo vicino migliore generato a caso), random-restart |
| Random restart | n° atteso di run $=1/p$ |
| Simulated annealing | accetta bad move ($\Delta E<0$) con prob. $e^{\Delta E/T}$; $T$ decresce secondo `schedule(t)`; $T$ abbastanza lento ⟹ ottimo globale con prob. $\to1$ |
| Local beam | $k$ stati; genera tutti i successori; tieni i $k$ migliori complessivi; stochastic: scelta ∝ valore |
| Genetic algorithm | fitness → selezione di coppie ∝ fitness → crossover in punto casuale → mutazione a bassa probabilità |
| Selezione ∝ fitness | $P(i)=f_i/\sum_jf_j$ (es. $24/78=31\%$) |
| Crossover 8-queens | $327\vert52411+247\vert48552=327\vert48552$ |

### Azioni non deterministiche
| | Formula / regola |
|---|---|
| Transition model | $\text{RESULTS}(s,a)$ = **insieme** di stati |
| OR node / AND node | stati (scelgo **una** azione) / azioni (gestisco **tutti** gli esiti) |
| Soluzione AND-OR | sottoalbero: goal in ogni foglia, un'azione per OR node, tutti gli esiti per AND node |
| Cicli | stato già nel path ⟹ failure; completo su spazi finiti |
| Soluzione ciclica | ogni foglia goal + foglia raggiungibile da ogni punto; ogni esito prima o poi si verifica |
| Erratic, da 1 | `[Suck, if State=5 then [Right, Suck] else []]` |
| Slippery, da 1 | `[Suck, while State=5 do Right, Suck]` = `[Suck, L1: Right, if State=5 then L1 else Suck]` |

### Belief state (sensorless)
| | Formula |
|---|---|
| N° belief state | fino a $2^N$ |
| Initial | tutti gli stati fisici |
| Actions | $\text{Actions}(b)=\bigcup_{s\in b}\text{Actions}_P(s)$ |
| Predict (det.) | $b'=\{s'\mid s'=\text{Result}_P(s,a),\;s\in b\}$ |
| Predict (non det.) | $b'=\bigcup_{s\in b}\text{Result}_P(s,a)$ |
| Goal test | $\text{GoalTest}_P(s)\;\forall s\in b$ |
| Step cost | $\text{StepCost}(a,b)=\text{StepCost}_P(a,s)\;\forall s\in b$ |
| Monotonia | $b\subseteq b'\Rightarrow\text{Result}(b,a)\subseteq\text{Result}(b',a)$ |
| Azioni det. | $\lvert\text{Result}(b,a)\rvert\le\lvert b\rvert$ |
| Pruning | soluzione per $b$ ⟹ soluzione per ogni $b'\subseteq b$; $b'\subseteq b$ scartato ⟹ scarta $b$ |
| Sensorless vacuum | `[Right, Suck, Left, Suck]`: $\{1..8\}\to\{2,4,6,8\}\to\{4,8\}\to\{3,7\}\to\{7\}$ |

### Osservazioni parziali
| | Formula |
|---|---|
| Prediction | $\hat b=\text{Predict}(b,a)$ |
| Observation prediction | $\text{PossiblePercepts}(\hat b)=\{o\mid o=\text{Percept}(s),\;s\in\hat b\}$ |
| Update | $b_o=\text{Update}(\hat b,o)=\{s\in\hat b\mid o=\text{Percept}(s)\}$ |
| Transition | $\text{Result}(b,a)=\{b_o\mid o\in\text{PossiblePercepts}(\hat b)\}$ (insieme, **non** unione); $b_o$ disgiunti, $b_o\subseteq\hat b$ |
| State estimation | $b'=\text{Update}(\text{Predict}(b,a),o)$ con $o$ dato dall'ambiente |
| Esempi | det.: $\text{Result}(\{1,3\},Right)=\{\{2\},\{4\}\}$; slippery: $\{\{2\},\{1,3\},\{4\}\}$ |
| Piano da [A, Dirty] | `[Suck, Right, if Bstate={6} then Suck else []]` |

### Online search
| | Formula / regola |
|---|---|
| Competitive ratio | costo percorso / costo ottimo con spazio noto ($\infty$ se deadend) |
| Safely explorable | da ogni stato raggiungibile è raggiungibile un goal |
| Online DFS | tabelle `result`, `untried`, `unbacktracked`; azioni reversibili; ogni link $\le2$ volte |
| Random walk | completo su spazi finiti; può richiedere tempo esponenziale |
| LRTA\* | $H(s)\leftarrow h(s)$ all'inizio; $H(s):=\min_b[c(s,b,s')+H(s')]$; azioni non provate costano $h(s)$ |
| LRTA\* garanzia | trova il goal in ogni ambiente finito e safely explorable |

## Possibili domande orali
Prova a rispondere ad alta voce, poi controlla nel file indicato.

1. Quali ipotesi della ricerca classica rilassa il capitolo e con quali tecniche? → [[01 Local Search - idee generali]]
2. Cos'è la local search? Vantaggi, quando si usa, esempi (N-queens, TSP). → [[01 Local Search - idee generali]]
3. Disegna lo state-space landscape e spiega massimi locali, plateaux, shoulders. → [[01 Local Search - idee generali]]
4. Hill-climbing: algoritmo, perché è incompleto, sideways moves, numeri sull'8-queens. → [[02 Hill-Climbing]]
5. Varianti di hill-climbing: stochastic, first-choice, random-restart. → [[02 Hill-Climbing]]
6. Simulated annealing: idea, probabilità di accettazione, ruolo di $T$, garanzia. → [[03 Simulated Annealing]]
7. Local beam search: differenza con $k$ ricerche parallele, problema della diversità. → [[04 Local Beam Search e Genetic Algorithms]]
8. Algoritmi genetici: passi, esempio sull'8-queens, ruolo degli operatori, pro e contro. → [[04 Local Beam Search e Genetic Algorithms]]
9. Perché con azioni non deterministiche serve un contingency plan? Cos'è `RESULTS`? → [[05 Azioni non deterministiche e AND-OR Search]]
10. AND-OR trees: OR node, AND node, definizione di soluzione. → [[05 Azioni non deterministiche e AND-OR Search]]
11. Scrivi l'AND-OR search ricorsiva; come gestisce i cicli; è completa? → [[05 Azioni non deterministiche e AND-OR Search]]
12. Soluzioni cicliche: quando sono accettabili, esempio slippery vacuum; differenza tra non deterministico e parzialmente osservabile. → [[05 Azioni non deterministiche e AND-OR Search]]
13. Cos'è un belief state? Quanti ne esistono? Partial states e disgiunzioni. → [[06 Belief State e Sensorless Search]]
14. Formula un problema sensorless sui belief state; esempio del vacuum. → [[06 Belief State e Sensorless Search]]
15. Proprietà dei belief state che permettono di potare la ricerca. → [[06 Belief State e Sensorless Search]]
16. Descrivi prediction – observation prediction – update; perché i $b_o$ sono disgiunti. → [[07 Ricerca con osservazioni parziali]]
17. Calcola `Result({1,3}, Right)` per il local-sensing vacuum, deterministico e slippery. → [[07 Ricerca con osservazioni parziali]]
18. Come si risolve un problema parzialmente osservabile? Com'è fatto l'agente (state estimation)? → [[07 Ricerca con osservazioni parziali]]
19. Kindergarten vacuum e robot localization: esegui i passi di update. → [[07 Ricerca con osservazioni parziali]]
20. Online vs offline search; cosa sa l'agente; competitive ratio. → [[08 Online Search - Online DFS e LRTA]]
21. Perché i deadend sono inevitabili (adversary argument)? Cos'è uno spazio safely explorable? → [[08 Online Search - Online DFS e LRTA]]
22. Online DFS: perché DFS, tabelle, backtracking fisico, proprietà. → [[08 Online Search - Online DFS e LRTA]]
23. Online hill-climbing, random walk e LRTA\*: regola di aggiornamento ed esempio monodimensionale. → [[08 Online Search - Online DFS e LRTA]]

## Esercizi delle slide (riepilogo)
- **AND-OR** ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=45|slide 45]]): slippery vacuum da ⟨B, Dirty, Clean⟩ a ⟨A, Clean, Clean⟩, tracciando tutte le chiamate ricorsive; variante difettosa; altre coppie iniziale/goal. → [[05 Azioni non deterministiche e AND-OR Search]]
- **Sensorless** ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=57|slide 57]]): graph/tree BFS o DFS (ordine L, R, S) sul sensorless vacuum, slippery, erratic, difettoso. → [[06 Belief State e Sensorless Search]]
- **Partial observability** ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=67|slide 67]]): graph AND-OR search sul local-sensing vacuum (det., slippery, difettoso) con diversi belief state iniziali. → [[07 Ricerca con osservazioni parziali]]
- Disegnare il **secondo livello** dell'albero AND-OR di [[HANDOUTS-04-beyond-classicalsearch.pdf#page=63|slide 63]]. → [[07 Ricerca con osservazioni parziali]]
