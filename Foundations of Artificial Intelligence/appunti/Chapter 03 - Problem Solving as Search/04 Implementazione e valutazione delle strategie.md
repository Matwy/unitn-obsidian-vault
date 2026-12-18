---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 04 – Implementazione e valutazione delle strategie
Slide: [[HANDOUTS-03-search.pdf#page=51|slide 36]] → [[HANDOUTS-03-search.pdf#page=56|slide 41]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## States vs Nodes ([[HANDOUTS-03-search.pdf#page=51|slide 36]])
> [!warning] Uno **stato** non è un **nodo**
> - **State** = rappresentazione di una **configurazione fisica** del mondo
> - **Node** = **struttura dati** che fa parte di un search tree, con i campi:
> 	- `state` — lo stato a cui corrisponde
> 	- `parent` — il nodo padre nell'albero
> 	- `action` — l'azione che dal padre porta qui
> 	- `path-cost` $g(x)$ — costo del path dalla radice al nodo
> 	- (spesso anche `depth`)
>
> ⟹ **node ≠ state**: due nodi **diversi** possono avere lo **stesso stato** (raggiunto per path diversi, con costi diversi).

Dato un problema, deve essere **facile** calcolare un nodo figlio dal padre + l'azione eseguita:
```
function CHILD-NODE(problem, parent, action) returns a node
    return a node with
        STATE     = problem.RESULT(parent.STATE, action),
        PARENT    = parent,
        ACTION    = action,
        PATH-COST = parent.PATH-COST + problem.STEP-COST(parent.STATE, action)
```

> [!tip] Come si ricostruisce la soluzione
> Quando il goal test ha successo si ha solo il **nodo goal**. La sequenza di azioni si ottiene risalendo i puntatori `parent` fino alla radice e leggendo i campi `action` al contrario.

> [!example] Figura della slide
> Uno stato dell'8-puzzle è puntato da un nodo con `depth = 6`, `g = 6` (ogni mossa costa 1). Un altro nodo, arrivato allo stesso stato con un giro più lungo, avrebbe lo stesso `state` ma `g` diverso.

## Frontier ed Explored ([[HANDOUTS-03-search.pdf#page=52|slide 37]])
### Frontier / Fringe → una **coda** (`Queue`)
Il **tipo di coda determina la strategia**:

| Tipo di coda | Accesso | Strategia risultante |
|---|---|---|
| **FIFO** (*queue*) | $O(1)$ | **BFS** |
| **LIFO** (*stack*) | $O(1)$ | **DFS** |
| **Best-First-out** (*priority queue*) | $O(\log n)$ | **UCS**, **Greedy**, **A\*** |

Tre primitive:
- `IS-EMPTY(queue)`: true sse non ci sono più elementi
- `POP(queue)`: rimuove e restituisce il primo elemento
- `INSERT(element, queue)`: inserisce un elemento

### Explored → una **hash table** ($O(1)$)
Due primitive:
- `IS-THERE(element, hash)`: true sse l'elemento è nella hash
- `INSERT(element, hash)`: inserisce l'elemento

> [!note] La **scelta della funzione hash** è critica per l'efficienza (stati "simili" non devono collidere tutti nello stesso bucket).

→ ripasso delle strutture in [[00a Prerequisiti FAI Chapter 03#4. Strutture dati|prerequisiti]].

## Uninformed vs Informed ([[HANDOUTS-03-search.pdf#page=53|slide 38]])
| | Conoscenza usata | Comportamento |
|---|---|---|
| **Uninformed** (aka *blind*) | **nessuna** domain knowledge | applica le regole **arbitrariamente**, ricerca **esaustiva** ⟹ impraticabile per problemi complessi |
| **Informed** | usa **domain knowledge** | applica le regole seguendo **euristiche** ⟹ praticabile per molti problemi complessi |

## Valutare una strategia ([[HANDOUTS-03-search.pdf#page=55|slide 40]]) ⚠️
Ogni strategia si valuta su **4 dimensioni**:

| Dimensione | Domanda |
|---|---|
| **Completeness** | trova **sempre** una soluzione, se esiste? |
| **Time complexity** | quanti **passi** servono per trovarla? |
| **Space complexity** | quanta **memoria** serve? |
| **Optimality** | trova sempre la soluzione **a costo minimo**? |

Tempo e spazio si misurano in funzione di:
> [!info] Parametri
> - $b$ = **branching factor** massimo del search tree
> - $d$ = **profondità della soluzione meno costosa**
> - $m$ = **profondità massima** dello state space (può essere $+\infty$)
>
> Numero di nodi di un albero di profondità $m$ ($m$ "tiers"):
> $$1+b+b^2+\dots+b^m=O(b^m)$$

> [!tip] Come leggere i "triangoli" delle slide
> In tutte le slide sulle proprietà (Berkeley) l'albero è un triangolo: in alto la radice, livello $k$ con $b^k$ nodi, in fondo $b^m$ nodi. I pallini rossi sono le soluzioni. La zona grigia è **ciò che l'algoritmo esplora** prima di trovare la soluzione: una fascia orizzontale per BFS, una striscia verticale a sinistra per DFS, un "cono" verso il goal per A\*.

## Uninformed search strategies ([[HANDOUTS-03-search.pdf#page=56|slide 41]])
- Usano **solo** l'informazione disponibile nella **definizione del problema**.
- Strategie: Best-first/Uniform-cost, Breadth-first, Depth-first, Depth-limited e Iterative-deepening.
- Sono definite dalla **strategia di accesso alla frontier** (= l'ordine di espansione dei nodi); anche la **strategia di goal test** può variare (early/late).

```mermaid
graph LR
  F[Frontier] -->|FIFO| BFS
  F -->|LIFO| DFS
  F -->|priority queue su g| UCS
  F -->|priority queue su h| Greedy
  F -->|priority queue su g+h| AS[A*]
```

## Autoverifica
> [!question]- Differenza tra stato e nodo? Quali campi ha un nodo?
> Lo stato è una configurazione del mondo; il nodo è una struttura dati del search tree con state, parent, action, path-cost $g$. Più nodi possono avere lo stesso stato.

> [!question]- Come si implementano frontier ed explored? Costi di accesso?
> Frontier: coda FIFO/LIFO ($O(1)$) o priority queue ($O(\log n)$). Explored: hash table ($O(1)$).

> [!question]- Quali sono i 4 criteri di valutazione? In funzione di quali parametri si misurano tempo e spazio?
> Completeness, time, space, optimality; parametri $b$, $d$, $m$.

> [!question]- Cosa distingue le strategie uninformed tra loro?
> L'ordine di estrazione dalla frontier (tipo di coda) e la strategia di goal test.
