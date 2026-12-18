---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 03 – Tree Search e Graph Search
Slide: [[HANDOUTS-03-search.pdf#page=27|slide 23]] → [[HANDOUTS-03-search.pdf#page=49|slide 34]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Searching for Solutions ([[HANDOUTS-03-search.pdf#page=27|slide 23]])
- **Search** = generare **sequenze di azioni**.
- **Expansion**: partendo da uno stato, applicare gli operatori (*successor function*) per **generare nuovi stati**.
- **Search strategy**: a ogni passo decide **quale stato espandere**.
- **Search tree / DAG**: rappresenta l'espansione di tutti gli stati a partire dallo stato iniziale (= la **radice**).
- Le **foglie** del tree/DAG sono:
	- stati **da espandere**
	- **soluzioni**
	- **dead-end** (vicoli ciechi)

> [!warning] State space graph ≠ search tree
> - Nello **state space graph** ogni stato compare **una sola volta**.
> - Nel **search tree** lo stesso stato può comparire **molte volte**, una per ogni path che ci arriva (→ [[00a Prerequisiti FAI Chapter 03#2.2 Albero|prerequisiti]]).
> - Il search tree può essere **infinito** anche se lo state space è finito (basta un ciclo).

## Tree Search ([[HANDOUTS-03-search.pdf#page=29|slide 25]], [[HANDOUTS-03-search.pdf#page=35|slide 26]])
> [!info] Idea base
> Esplorazione **off-line e simulata** dello state space:
> 1. parti dallo stato iniziale
> 2. scegli **una foglia** e genera i suoi successori (= **espandere** un nodo)
> 3. termina quando raggiungi un **goal**, oppure **non ci sono più candidati** da espandere (o time-out / memory-out)

- L'insieme delle foglie correnti si chiama **frontier** (aka *fringe*, *open list*).
- La **strategia di scelta** della foglia (*search strategy*) è **critica**: è ciò che distingue tutti gli algoritmi del capitolo.

```
function TREE-SEARCH(problem) returns a solution, or failure
    initialize the frontier using the initial state of problem
    loop do
        if the frontier is empty then return failure
        choose a leaf node and remove it from the frontier
        if the node contains a goal state then return the corresponding solution
        expand the chosen node, adding the resulting nodes to the frontier
```

La figura di [[HANDOUTS-03-search.pdf#page=35|slide 26]] mostra le tre regioni: **explored nodes** (neri, già espansi), **frontier** (rossi, "estremi dei path" in attesa) e **unexplored nodes** (azzurri, non ancora generati).

### Early test vs late test ⚠️
Il **goal test** su un nodo si può fare in due momenti diversi:

| | Quando si fa il test | Usato da |
|---|---|---|
| **Early test** | quando il nodo viene **generato**, *prima* di inserirlo nella frontier | BFS, DFS |
| **Late test** | quando il nodo viene **estratto** dalla frontier per l'espansione | UCS, Greedy, A\* |

- L'early test trova la soluzione **un livello prima** → risparmia un'intera espansione di livello.
- **Ma** con costi non uniformi l'early test può restituire una soluzione **sub-ottima** (esempio in [[05 Uniform-Cost Search]]) → UCS/A\* usano il **late test**.
- Nello pseudocodice di TREE-SEARCH sopra il test è fatto all'estrazione (late).

## Esempio: viaggio Arad → Bucharest ([[HANDOUTS-03-search.pdf#page=36|slide 27]], [[HANDOUTS-03-search.pdf#page=37|slide 28]])
Espansione del search tree:
1. Initial state: $\{Arad\}$
2. Espando Arad ⟹ $\{Sibiu, Timisoara, Zerind\}$
3. Scelgo ed espando Sibiu ⟹ $\{Arad, Fagaras, Oradea, Rimnicu\ Vilcea\}$
4. …

> [!danger] Beware
> Arad ↦ Sibiu ↦ **Arad**: **repeated state** ⟹ **loopy path**! Il tree search non si accorge che Arad è già stato visitato e può girare in tondo all'infinito.

## Repeated states e Redundant paths ([[HANDOUTS-03-search.pdf#page=40|slide 29]])
- **Repeated state**: lo stesso stato compare più volte nell'albero; caso particolare: **loopy path** (Arad → Sibiu → Arad).
- **Redundant path**: esistono **più modi** per andare da uno stato a un altro ⟹ lo **stesso stato e lo stesso sottoalbero** vengono esplorati più volte.
	- es. `Arad, Sibiu ⟨subtree⟩` vs `Arad, Zerind, Oradea, Sibiu ⟨same subtree⟩`

> [!danger] Conseguenze del non rilevare gli stati ripetuti
> - **loop infiniti**
> - un problema **lineare** può diventare **esponenziale**
>
> *Moral: "Algorithms that forget their history are doomed to repeat it!"*

> [!example] Da lineare a esponenziale (figura della slide)
> State space: catena $A, B, C, D$ dove da ogni stato ci sono **2 archi** verso il successivo. Lo state space ha $d+1$ stati (lineare), ma il search tree ha $2^d$ foglie: ogni livello **raddoppia** perché ogni stato è raggiunto da 2 path diversi. Con $d=20$: 21 stati, ma $\approx10^6$ nodi nell'albero.

## Graph Search ([[HANDOUTS-03-search.pdf#page=44|slide 31]])
> [!info] Idea base
> Tree search **+ una struttura dati che ricorda ogni nodo espanso**:
> - si chiama **explored set** (aka *closed list*; *reached* nella 4ª ed. AIMA)
> - tipicamente una **hash table** → accesso $O(1)$
> - **non si espande** un nodo se il suo stato è già nell'explored set

```
function GRAPH-SEARCH(problem) returns a solution, or failure
    initialize the frontier using the initial state of problem
    initialize the explored set to be empty
    loop do
        if the frontier is empty then return failure
        choose a leaf node and remove it from the frontier
        if the node contains a goal state then return the corresponding solution
        add the node to the explored set
        expand the chosen node, adding the resulting nodes to the frontier
            only if not in the frontier or explored set
```
Le differenze rispetto a TREE-SEARCH sono solo le righe sull'explored set. Anche qui il goal test può essere early o late.

### Esempio sulla Romania ([[HANDOUTS-03-search.pdf#page=47|slide 32]])
A ogni stadio ogni path viene esteso di un passo; alcuni stati diventano **dead-end** (tutti i loro vicini sono già esplorati, quindi non generano nulla di nuovo).

### Separation property ([[HANDOUTS-03-search.pdf#page=48|slide 33]])
> [!note] Proprietà di separazione
> La **frontier separa** lo state-space graph in **regione esplorata** e **regione inesplorata**: ogni path da uno stato esplorato a uno inesplorato deve **passare per la frontier**.

Esempio della slide: graph search su una **griglia rettangolare**. La regione esplorata (nodi neri) cresce "a rombo" a partire dal centro, circondata dalla frontier (nodi bianchi); i nodi grigi sono inesplorati.

## Tree vs Graph search: il trade-off ([[HANDOUTS-03-search.pdf#page=49|slide 34]])
| | Problema |
|---|---|
| **Tree search** | ricerca **meno efficiente**: path ripetuti e loop |
| **Graph search** | **consumo di memoria** elevato (fino a esponenziale: tiene tutti i nodi espansi) |

> [!tip] Osservazione personale del prof (non su AIMA)
> L'explored set può essere implementato come una **cache di dimensione limitata**:
> - si rimuovono periodicamente i nodi con meno *cache hits*
> - trade-off tra efficienza della ricerca e memoria
> - → soluzione **intermedia** tra tree e graph search: **più grande è la cache, più la ricerca è "graph-like"**

## Autoverifica
> [!question]- Cos'è la frontier? E l'explored set?
> Frontier: insieme dei nodi generati ma non ancora espansi (foglie correnti). Explored set: insieme dei nodi già espansi, usato dal graph search per non espanderli di nuovo.

> [!question]- Differenza tra state space graph e search tree?
> Nel grafo ogni stato compare una volta; nell'albero lo stesso stato compare una volta per ogni path che lo raggiunge (e l'albero può essere infinito).

> [!question]- Early vs late goal test: cosa sono e quale conviene?
> Early: test alla generazione (trova la soluzione un livello prima, BFS/DFS). Late: test all'estrazione (necessario per l'ottimalità con costi diversi, UCS/A\*).

> [!question]- Cosa sono i redundant path e perché sono pericolosi?
> Più path verso lo stesso stato: lo stesso sottoalbero viene esplorato più volte; possono causare loop infiniti e trasformare un problema lineare in esponenziale.

> [!question]- Enuncia la separation property.
> La frontier separa lo state-space graph in regione esplorata e inesplorata; ogni path tra le due passa per la frontier.

> [!question]- Tree vs graph search: pro e contro? Qual è la soluzione intermedia proposta dal prof?
> Tree: poca memoria ma ripete lavoro/loop. Graph: niente ripetizioni ma memoria fino a esponenziale. Intermedia: explored come cache di dimensione limitata che scarta i nodi con meno cache hits.
