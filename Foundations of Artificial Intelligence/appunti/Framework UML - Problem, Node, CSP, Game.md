---
tags:
  - FAI
  - pseudocodice
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Framework UML – gli "oggetti" degli pseudocodici

> [!info] Come leggerla
> Gli pseudocodici del prof (AIMA) trattano `problem`, `node`, `csp`, `game` come **oggetti** con **campi** (`node.STATE`) e **metodi** (`problem.ACTIONS(s)`).
> Qui sotto c'è la "classe" di ognuno: **cosa contiene** e **chi lo usa**. Le funzioni del problema le dà chi formula il problema; gli algoritmi di ricerca le **chiamano soltanto**.

## 1. Ricerca classica (Ch. 03)

```mermaid
classDiagram
    class Problem {
        +INITIAL : State
        +ACTIONS(s) set of Action
        +RESULT(s, a) State
        +IS-GOAL(s) bool
        +ACTION-COST(s, a, s') number
    }
    class HeuristicProblem {
        +h(s) number
    }
    class Node {
        +STATE : State
        +PARENT : Node
        +ACTION : Action
        +PATH-COST : number  (g)
        +DEPTH() int
    }
    class Frontier {
        <<queue>>
        +IS-EMPTY() bool
        +POP() Node
        +TOP() Node
        +add(node)
    }
    class FIFOQueue {
        BFS
    }
    class LIFOQueue {
        DFS, DLS, IDS
    }
    class PriorityQueue {
        ordinata per f
        UCS f=g, Greedy f=h, A* f=g+h
    }
    class Reached {
        <<lookup table>>
        +reached[s] : Node
        chiave State, valore Node
    }
    class SearchAlgorithm {
        <<function>>
        +SEARCH(problem) Node | failure | cutoff
        +EXPAND(problem, node) yields Node
        +IS-CYCLE(node) bool
    }

    HeuristicProblem --|> Problem
    Node --> Node : PARENT
    Node ..> Problem : STATE generato da RESULT
    Frontier o-- Node
    FIFOQueue --|> Frontier
    LIFOQueue --|> Frontier
    PriorityQueue --|> Frontier
    Reached o-- Node
    SearchAlgorithm ..> Problem : chiama ACTIONS, RESULT, IS-GOAL, ACTION-COST
    SearchAlgorithm ..> Frontier
    SearchAlgorithm ..> Reached
```

> [!tip] La cosa da ricordare
> - **Stato ≠ Nodo**: lo **stato** è del problema; il **nodo** è della ricerca e "avvolge" lo stato con `PARENT`, `ACTION`, `PATH-COST`.
> - La **soluzione** non è un oggetto a parte: è il **nodo goal** restituito. Il cammino si ricostruisce risalendo i `PARENT` fino alla radice.
> - Il **tipo di frontier** decide l'algoritmo; `reached` serve per non rigenerare stati (graph search).

### `EXPAND`: il ponte tra Problem e Node

```
function EXPAND(problem, node) yields nodes
    s ← node.STATE
    for each action in problem.ACTIONS(s) do
        s' ← problem.RESULT(s, action)
        cost ← node.PATH-COST + problem.ACTION-COST(s, action, s')
        yield NODE(STATE=s', PARENT=node, ACTION=action, PATH-COST=cost)
```

È l'**unico** punto in cui la ricerca usa `ACTIONS`, `RESULT` e `ACTION-COST`. Il resto dell'algoritmo lavora solo su nodi, frontier e `reached`.

### Valori speciali di ritorno

| Valore | Significato | Dove |
|---|---|---|
| `node` | il nodo goal: da qui ricostruisci la soluzione | tutti |
| `failure` | non esiste soluzione | tutti |
| `cutoff` | nessuna soluzione **entro il limite** di profondità | DLS, IDS |

## 2. Oltre la ricerca classica (Ch. 04)

```mermaid
classDiagram
    class Problem {
        +INITIAL
        +ACTIONS(s)
        +RESULT(s, a)
        +IS-GOAL(s)
        +ACTION-COST(s, a, s')
    }
    class LocalSearchProblem {
        +VALUE(s) number
        successori = vicini di current
        niente PARENT, niente path
    }
    class NondeterministicProblem {
        +RESULTS(s, a) set of State
    }
    class SensorlessProblem {
        stati = belief state b
        +PREDICT(b, a) b'
        +IS-GOAL(b) tutti gli s in b sono goal
    }
    class PartiallyObservableProblem {
        +PERCEPT(s) o
        +POSSIBLE-PERCEPTS(b^) set of o
        +UPDATE(b^, o) b_o
    }
    class OnlineAgent {
        <<agente, non algoritmo offline>>
        +persistent s, a
        +persistent result[s, a]
        +persistent untried[s], unbacktracked[s]
        +persistent H[s]  (LRTA*)
    }
    class ConditionalPlan {
        [a, if s1 then plan1 else ...]
    }
    class GeneticAlgorithm {
        +population : list of Individual
        +fitness(individual) number
        +REPRODUCE(p1, p2)
        +MUTATE(child)
    }

    LocalSearchProblem --|> Problem
    NondeterministicProblem --|> Problem : RESULT diventa RESULTS
    SensorlessProblem --|> Problem : stato diventa belief state
    PartiallyObservableProblem --|> SensorlessProblem
    PartiallyObservableProblem --|> NondeterministicProblem : risultati = percept possibili
    NondeterministicProblem ..> ConditionalPlan : AND-OR-SEARCH restituisce
    OnlineAgent ..> Problem : conosce solo ACTIONS(s') e IS-GOAL(s')
```

| Variante | Cosa cambia rispetto a `Problem` | Cosa restituisce l'algoritmo |
|---|---|---|
| **Local search** (Hill-Climbing, SA, Beam) | serve `VALUE(s)`; si tiene **solo `current`**, nessun albero | uno **stato** (non un cammino) |
| **Genetic algorithm** | `population` + `fitness` al posto di `INITIAL`/`ACTIONS` | il miglior **individuo** |
| **Non deterministico** | `RESULT(s,a)` → `RESULTS(s,a)` = **insieme** di stati | **piano condizionale** (AND-OR) |
| **Sensorless** | si cerca sui **belief state**: `RESULT` → `PREDICT(b,a)` | sequenza di azioni |
| **Parzialmente osservabile** | in più `PERCEPT`, `UPDATE`: dopo `PREDICT` ci si ramifica sui percept | piano condizionale |
| **Online** (Online-DFS, LRTA\*) | l'agente **non conosce `RESULT`**: lo impara in `result[s,a]` | **una azione** per chiamata |

## 3. Constraint Satisfaction Problems (Ch. 05)

```mermaid
classDiagram
    class CSP {
        +X : list of Variable
        +D : Domain per ogni variabile
        +C : list of Constraint
    }
    class Variable {
        +Xi
        +NEIGHBORS : set of Variable
    }
    class Domain {
        +Di : set of values
    }
    class Constraint {
        +scope : tupla di variabili
        +rel : relazione ammessa
    }
    class Arc {
        +(Xi, Xj)
    }
    class Assignment {
        +var = value ...
        +è completo?
        +è consistente?
    }
    class Backtracking {
        <<function>>
        +BACKTRACK(csp, assignment)
        +SELECT-UNASSIGNED-VARIABLE(csp, assignment)  MRV, degree
        +ORDER-DOMAIN-VALUES(csp, var, assignment)  LCV
        +INFERENCE(csp, var, assignment)  FC, MAC
    }
    class AC3 {
        <<function>>
        +queue : list of Arc
        +REVISE(csp, Xi, Xj) bool
    }
    class MinConflicts {
        <<function>>
        +current : Assignment completo
        +CONFLICTS(var, v, current, csp) int
    }

    CSP *-- Variable
    CSP *-- Constraint
    Variable *-- Domain
    Constraint --> Variable : scope
    Arc --> Variable : Xi, Xj
    Backtracking ..> CSP
    Backtracking ..> Assignment : estende un passo alla volta
    AC3 ..> Arc
    AC3 ..> Domain : toglie valori da Di
    MinConflicts ..> Assignment
```

> [!note] CSP visto come `Problem`
> - **stato** = un `Assignment` (parziale)
> - **INITIAL** = assegnamento vuoto `{ }`
> - **ACTIONS** = assegnare un valore a **una** variabile non assegnata
> - **IS-GOAL** = assegnamento **completo e consistente**
>
> Per questo il backtracking è una DFS "specializzata": non usa `problem.*`, ma guarda dentro lo stato (variabili, domini, vincoli).

## 4. Giochi (Ch. 06)

```mermaid
classDiagram
    class Game {
        +S0 : State
        +PLAYER(s) MAX | MIN
        +ACTIONS(s)
        +RESULT(s, a)
        +TERMINAL-TEST(s) bool
        +UTILITY(s, p) number
    }
    class ResourceLimitedGame {
        +CUTOFF-TEST(s, d) bool
        +EVAL(s) number  stima di UTILITY
    }
    class StochasticGame {
        nodi CHANCE
        +P(r) probabilità del lancio r
    }
    class Minimax {
        <<function>>
        +MINIMAX-SEARCH(state) Action
        +MAX-VALUE(state) number
        +MIN-VALUE(state) number
    }
    class AlphaBeta {
        <<function>>
        +ALPHA-BETA-SEARCH(state) Action
        +MAX-VALUE(state, α, β)
        +MIN-VALUE(state, α, β)
    }

    ResourceLimitedGame --|> Game : TERMINAL-TEST diventa CUTOFF-TEST, UTILITY diventa EVAL
    StochasticGame --|> Game
    Minimax ..> Game
    AlphaBeta --|> Minimax : aggiunge α, β e pruning
```

| Da `Problem` | A `Game` |
|---|---|
| `INITIAL` | `S0` |
| — | `PLAYER(s)`: a chi tocca |
| `IS-GOAL(s)` | `TERMINAL-TEST(s)` (fine partita, non "vittoria") |
| `ACTION-COST` | `UTILITY(s, p)` solo sugli stati terminali |
| soluzione = cammino | soluzione = **una mossa** (la strategia si ricalcola a ogni turno) |

## 5. Dizionario dei nomi (slide vecchie ↔ nuove)

Nelle slide e nei tuoi appunti compaiono **due versioni di AIMA** (3ª e 4ª ed.). Sono la stessa cosa:

| AIMA 3ª ed. | AIMA 4ª ed. | Cos'è |
|---|---|---|
| `problem.INITIAL-STATE` | `problem.INITIAL` | stato iniziale |
| `problem.GOAL-TEST(s)` / `GOAL-TEST(s)` | `problem.IS-GOAL(s)` | goal test |
| `problem.STEP-COST(s, a)` / `c(s,a,s')` | `problem.ACTION-COST(s, a, s')` | costo di un passo |
| `CHILD-NODE(problem, parent, action)` | `EXPAND(problem, node)` | genera **uno** / **tutti** i figli |
| `MAKE-NODE(s)` | `NODE(STATE=s)` | crea un nodo |
| `explored` set | `reached` table | stati già visti |
| `TERMINAL-TEST(s)` | `IS-TERMINAL(s)` | fine partita |
| `PLAYER(s)` | `TO-MOVE(s)` | a chi tocca |

## 6. Template per scrivere uno pseudocodice di ricerca

```
function NOME-SEARCH(problem) returns a solution node or failure
    node ← NODE(STATE = problem.INITIAL)
    frontier ← <FIFO | LIFO | priority queue ordinata per f>, con node
    reached ← {problem.INITIAL: node}
    while not IS-EMPTY(frontier) do
        node ← POP(frontier)
        if problem.IS-GOAL(node.STATE) then return node        // late test
        for each child in EXPAND(problem, node) do
            s ← child.STATE
            if s not in reached (or child.PATH-COST < reached[s].PATH-COST) then
                reached[s] ← child
                add child to frontier
    return failure
```

> [!tip] Checklist quando scrivi/leggi uno pseudocodice
> 1. Cosa c'è nella **frontier** e con che **ordine** esce?
> 2. Il goal test è **early** (alla generazione) o **late** (all'estrazione)?
> 3. Si usa `reached` (graph search) o no (tree search, magari con `IS-CYCLE`)?
> 4. Cosa **restituisce**: nodo, stato, azione, piano condizionale, `failure`, `cutoff`?

Collegamenti: [[04 Implementazione e valutazione delle strategie]] · [[05 Uniform-Cost Search]] · [[05 Azioni non deterministiche e AND-OR Search]] · [[04 Backtracking Search e euristiche]] · [[02 Min-Max Search]]
