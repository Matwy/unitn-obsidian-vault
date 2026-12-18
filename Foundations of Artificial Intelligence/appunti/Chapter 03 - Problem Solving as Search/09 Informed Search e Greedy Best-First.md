---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 09 – Informed Search e Greedy Best-First Search
Slide: [[HANDOUTS-03-search.pdf#page=133|slide 77]] → [[HANDOUTS-03-search.pdf#page=148|slide 86]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Principi generali ([[HANDOUTS-03-search.pdf#page=133|slide 77]])
> [!quote]
> - L'intelligenza di un sistema non si misura solo in **capacità di ricerca**, ma nella capacità di **usare conoscenza sul problema** per ridurre/mitigare l'**esplosione combinatoria**.
> - Se il sistema ha un certo controllo sull'**ordine** in cui genera le soluzioni candidate, conviene usare un ordine in cui le **soluzioni vere** abbiano alta probabilità di **comparire presto**.
> - Per un sistema con capacità di calcolo limitata: **l'intelligenza è la scelta saggia di cosa fare dopo**.

## Heuristic search e heuristic functions ([[HANDOUTS-03-search.pdf#page=134|slide 78]])
- La strategia uninformed UCS **ignora il goal** quando sceglie i nodi ⟹ **idea**: non ignorarlo.
- Intuizione: spesso c'è **conoscenza extra** che può guidare la ricerca verso il goal: le **euristiche**.
- Un'**euristica** è una funzione $h(n)$ che **stima quanto uno stato $n$ è vicino al goal**; è progettata per il **problema specifico**.
	- es. **distanza di Manhattan** o **distanza euclidea** per problemi di pathing (→ [[00a Prerequisiti FAI Chapter 03#6. Distanze e disuguaglianza triangolare|prerequisiti]]).

## Best-first search: lo schema generale ([[HANDOUTS-03-search.pdf#page=135|slide 79]])
> [!info] Best-first search
> Il nodo da espandere è scelto in base a una **evaluation function $f(n)$** (una stima di costo) ⟹ si sceglie il nodo che **sembra migliore**.
> - implementata **come UCS**, con $f$ al posto di $g$ ([[05 Uniform-Cost Search|BEST-FIRST-SEARCH]], [[HANDOUTS-03-search.pdf#page=62|slide 44]])
> - frontier = **priority queue** ordinata per $f(n)$ (si estrae il minimo)
> - esistono versioni **tree-based** e **graph-based**
> - quasi sempre $f$ **include** una funzione euristica $h(n)$

> [!info] Heuristic function $h(n)\in\mathbb{R}^+$
> - **stima del costo del path più economico** dallo stato del nodo $n$ a uno stato goal
> - $h(n)\ge0\;\;\forall n$
> - se $G$ è un goal, allora $h(G)=0$
> - implementa **domain knowledge extra**
> - dipende **solo dallo stato**, non dal nodo (quindi è **indipendente dal path** percorso)

Strategie principali:

| Strategia | $f(n)$ | Guarda |
|---|---|---|
| **UCS** (uninformed) | $g(n)$ | solo il passato (*backward cost*) |
| **Greedy Best-First** | $h(n)$ | solo il futuro (*forward cost*) |
| **A\*** | $g(n)+h(n)$ | entrambi |

## Esempio: Straight-Line Distance $h_{SLD}(n)$ ([[HANDOUTS-03-search.pdf#page=136|slide 80]])
$h(n)\stackrel{\text{def}}{=}h_{SLD}(n)$: **distanza in linea d'aria** da $n$ a Bucharest.
- **diversa** dalla distanza minima reale sulle strade
- **non può essere calcolata dalla descrizione del problema**: è conoscenza esterna (serve conoscere le coordinate delle città)

| Città | $h_{SLD}$ | Città | $h_{SLD}$ | Città | $h_{SLD}$ |
|---|---|---|---|---|---|
| Arad | 366 | Hirsova | 151 | Rimnicu Vilcea | 193 |
| Bucharest | 0 | Iasi | 226 | Sibiu | 253 |
| Craiova | 160 | Lugoj | 244 | Timisoara | 329 |
| Dobreta | 242 | Mehadia | 241 | Urziceni | 80 |
| Eforie | 161 | Neamt | 234 | Vaslui | 199 |
| Fagaras | 176 | Oradea | 380 | Zerind | 374 |
| Giurgiu | 77 | Pitesti | 98 | | |

## Greedy Best-First Search (GBFS) ([[HANDOUTS-03-search.pdf#page=138|slide 82]])
*aka Greedy Search.*
> [!info] Idea
> Espandi per primo il nodo $n$ con la **stima di costo minima verso il goal più vicino**, $h(n)$.
> - Implementazione: come UCS, con $g(n)\stackrel{\text{def}}{=}h(n)$
> - ⟹ espande il nodo che **sembra** più vicino al goal
> - versioni tree e graph

### Esempio: Arad → Bucharest ([[HANDOUTS-03-search.pdf#page=139|slide 83]])
| # | Estraggo | Aggiungo (con $h$) |
|---|---|---|
| 1 | Arad (366) | Sibiu 253, Timisoara 329, Zerind 374 |
| 2 | Sibiu (253) | Arad 366, Fagaras 176, Oradea 380, Rimnicu Vilcea 193 |
| 3 | Fagaras (176) | Sibiu 253, Bucharest 0 |
| 4 | Bucharest (0) | goal ✓ |

Soluzione trovata: `Arad, Sibiu, Fagaras, Bucharest`, costo $140+99+211=\mathbf{450}$.
Path ottimo: `Arad, Sibiu, Rimnicu Vilcea, Pitesti, Bucharest`, costo **418**.

> [!tip] Il lato positivo
> GBFS ha espanso solo **3 nodi** oltre al goal (UCS ne ha estratti 13, vedi [[05 Uniform-Cost Search]]): quando l'euristica è buona è **velocissima**, ma senza garanzie.

## (Non-)Optimality ([[HANDOUTS-03-search.pdf#page=146|slide 84]])
> [!danger] GBFS **non è ottima**
> - non garantisce di trovare la **soluzione migliore**
> - non garantisce di trovare il **path migliore** verso una soluzione
>
> Sceglie il nodo con **minima distanza stimata dal goal, indipendentemente dal costo per raggiungerlo**.
> Es.: a Sibiu sceglie **Fagaras** (176) invece di **Rimnicu Vilcea** (193), ma Sibiu→Fagaras→Bucharest costa $99+211=310$ mentre Sibiu→RV→Pitesti→Bucharest costa $80+97+101=278$.

## (In-)Completeness ([[HANDOUTS-03-search.pdf#page=147|slide 85]])
> [!warning] GBFS **tree-based non è completa**: può entrare in **loop infiniti**
> - La versione **graph-based è completa** (se lo state space è finito).
> - Sostanzialmente gli **stessi problemi di completezza di DFS**.

La figura della slide mostra un ciclo di nodi (rossi) tutti con $h$ bassa: GBFS tree ci gira dentro per sempre, anche se il goal $g$ è raggiungibile da un'altra parte.

> [!example] Loop sulla Romania modificata
> Togli gli archi Fagaras–Bucharest e Pitesti–Bucharest (è la mappa dell'[[10 A-star Search#Esercizio A-star sulla Romania modificata|esercizio su A\*]]). GBFS tree da Arad: Arad → Sibiu → Fagaras (vicolo cieco) → Rimnicu Vilcea (193) → **Pitesti (98)** → **Craiova (160)** → **Pitesti (98)** → Craiova → … Pitesti e Craiova hanno le $h$ più basse della frontier e si generano a vicenda: **loop infinito**. La graph version li mette nell'explored set e prima o poi trova il path (lunghissimo) via Oradea–Neamt.

## Proprietà ([[HANDOUTS-03-search.pdf#page=148|slide 86]])
| | |
|---|---|
| **Tempo** | nel caso peggiore può esplorare tutti gli stati ⟹ $O(b^d)$ (slide); con **buone euristiche** grossi miglioramenti |
| **Spazio** | max frontier size $b^d$ (come UCS) ⟹ $O(b^d)$ |
| **Completa?** | tree: **no** · graph: **sì** se lo spazio è finito |
| **Ottima?** | **No** |

> [!note] $O(b^d)$ o $O(b^m)$?
> Le slide riportano $O(b^d)$; AIMA (3ª ed.) indica $O(b^m)$ per la tree version, dove $m$ è la profondità massima: nel caso peggiore greedy può scendere lungo un ramo profondo e sbagliato come DFS. Se all'esame chiedono la tabella, cita quella delle slide e, se serve, spiega la differenza.

> [!danger] La **memoria** è un problema principale anche per GBFS

## Autoverifica
> [!question]- Cos'è una funzione euristica? Quali proprietà deve avere?
> Stima $h(n)\ge0$ del costo del path più economico da $n$ a un goal, con $h(\text{goal})=0$; dipende solo dallo stato; codifica conoscenza di dominio.

> [!question]- Cos'è la best-first search? Come si ottengono UCS, Greedy e A\*?
> Schema che espande il nodo con $f(n)$ minima (priority queue). UCS: $f=g$; Greedy: $f=h$; A\*: $f=g+h$.

> [!question]- Perché $h_{SLD}$ non si può calcolare dalla definizione del problema?
> Richiede le coordinate geografiche delle città, informazione esterna al grafo delle strade.

> [!question]- Esegui GBFS da Arad a Bucharest. È ottima la soluzione?
> Arad → Sibiu → Fagaras → Bucharest, costo 450; non ottima (ottimo 418 via RV e Pitesti).

> [!question]- GBFS è completa?
> Tree: no (loop). Graph: sì su state space finiti.
