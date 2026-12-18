---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 08 – Depth-Limited, Iterative Deepening e Bidirectional Search
Slide: [[HANDOUTS-03-search.pdf#page=121|slide 68]] → [[HANDOUTS-03-search.pdf#page=131|slide 75]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Depth-Limited Search (DLS) ([[HANDOUTS-03-search.pdf#page=121|slide 68]])
> [!info] Idea
> DFS con un **limite di profondità $l$**: i nodi a profondità $l$ sono trattati come **senza successori**.
> - DFS = DLS con $l=+\infty$

- **Risolve il problema dei path infiniti** di DFS ⟹ permette a DFS di gestire state space infiniti.
- Utile anche quando la **profondità massima è nota** per domain knowledge
	- es. se si conosce il **diametro** del grafo (massima distanza minima fra due nodi) — Romania: **9 passi**.

> [!warning] Svantaggi (con $d$ = profondità del goal più superficiale)
> - se $d>l$ ⟹ **incompleto** (il goal è oltre il limite, non lo trova mai)
> - se $d<l$ ⟹ costa $O(b^l)$ invece di $O(b^d)$ (lavoro sprecato) e non è ottimo (come DFS)

### Pseudocodice (tree version) ([[HANDOUTS-03-search.pdf#page=122|slide 69]])
```
function DEPTH-LIMITED-SEARCH(problem, ℓ) returns a node or failure or cutoff
    frontier ← a LIFO queue (stack) with NODE(problem.INITIAL) as an element
    result ← failure
    while not IS-EMPTY(frontier) do
        node ← POP(frontier)
        if problem.IS-GOAL(node.STATE) then return node
        if DEPTH(node) > ℓ then
            result ← cutoff
        else if not IS-CYCLE(node) do
            for each child in EXPAND(problem, node) do
                add child to frontier
    return result
```

> [!important] Tre esiti diversi
> - **node**: soluzione trovata
> - **failure**: nessuna soluzione **in assoluto** (tutto l'albero esplorato senza mai toccare il limite)
> - **cutoff**: nessuna soluzione **entro il limite** $l$, ma potrebbe essercene una più in profondità
>
> IDS usa questa distinzione per decidere se continuare ad aumentare $l$.

- `IS-CYCLE(node)` controlla se lo stato compare già **lungo il path** verso la radice: è il "cheap loop test" della tree version.
- Nota: qui la distinzione tra early e late goal test è **poco rilevante** (vedi IDS: al più si sposta di uno il limite a cui la soluzione viene trovata).

## Iterative-Deepening Search (IDS) ([[HANDOUTS-03-search.pdf#page=123|slide 70]], [[HANDOUTS-03-search.pdf#page=124|slide 71]])
> [!info] Idea
> Chiama **iterativamente DLS** con limite crescente $l=0,1,2,3,\dots$ finché non trova una soluzione.

```
function ITERATIVE-DEEPENING-SEARCH(problem) returns a solution, or failure
    for depth = 0 to ∞ do
        result ← DEPTH-LIMITED-SEARCH(problem, depth)
        if result ≠ cutoff then return result
```

Combina i vantaggi di BFS e DFS:

| Proprietà | Come |
|---|---|
| **Completa** | come BFS |
| **Tempo $O(b^d)$** | come BFS |
| **Memoria $O(bd)$** | come DFS |
| Esplora **un ramo alla volta** | come DFS |
| **Ottima** | solo se step cost $=1$ (esistono varianti ottime: *iterative-lengthening search*, vedi AIMA) |

> [!tip] È la strategia uninformed **preferita** quando lo spazio di ricerca è **molto grande** e la **profondità della soluzione non è nota**.

La figura di [[HANDOUTS-03-search.pdf#page=124|slide 71]] mostra le iterazioni $l=0,1,2,3$ su un albero binario: a ogni iterazione si **riparte dalla radice** e si esegue una DFS completa fino al nuovo limite (nodi neri = già esplorati e dimenticati).

### Perché "solo" $O(b^d)$ passi? ([[HANDOUTS-03-search.pdf#page=128|slide 72]]) ⚠️
Sembra uno spreco rigenerare gli stessi stati più volte, **ma** solo una **piccola frazione** di nodi viene rigenerata molte volte: il numero di nodi rigenerati **decresce esponenzialmente** col numero di ripetizioni.

- nodi a profondità $1$ ($b$ nodi): generati $d$ volte
- nodi a profondità $2$ ($b^2$ nodi): generati $d-1$ volte
- …
- nodi a profondità $d$ ($b^d$ nodi): generati **1 volta**

$$N(\text{IDS})=d\,b^1+(d-1)\,b^2+\dots+1\cdot b^d=O(b^d)$$
$$N(\text{BFS})=b^1+b^2+\dots+b^d=O(b^d)$$

> [!example] Con $b=10$, $d=5$
> $N(\text{IDS})=50+400+3\,000+20\,000+100\,000=123\,000$
> $N(\text{BFS})=10+100+1\,000+10\,000+100\,000=111\,110$
> ⟹ **non significativamente peggiore di BFS** (solo +11%): i livelli profondi dominano il conto (→ [[00a Prerequisiti FAI Chapter 03#2.3 Branching factor e numero di nodi ⚠️|prerequisiti]]).

> [!note] Rapporto tra i due
> Per $b$ grande $N(\text{IDS})/N(\text{BFS})\approx\frac{b}{b-1}$: con $b=10$ circa $1.11$, con $b=2$ circa $2$. Più l'albero è "largo", meno pesa la ripetizione.

### Esercizi ([[HANDOUTS-03-search.pdf#page=129|slide 73]]) ✍️
1. Grafo $0\dots17$ (start 0, goal 17): IDS **tree** e **graph**, figli in ordine numerico.
2. **4-queens** (incrementale) con IDS, figli in ordine di riga.
3. **8-puzzle** con IDS (max 3–4 livelli).

## Bidirectional Search [cenni] ([[HANDOUTS-03-search.pdf#page=130|slide 74]])
> [!info] Idea
> **Due ricerche simultanee**:
> - **forward** dal nodo iniziale
> - **backward** dal nodo goal
>
> Prima di espandere un nodo si controlla se appartiene **all'altra frontier** (se sì, i due mezzi path si uniscono in una soluzione).

**Rationale**:
$$b^{d/2}+b^{d/2}\ll b^d\quad\Rightarrow\quad\text{passi e memoria}\approx2b^{d/2}$$

> [!example] Numeri
> $b=10$, $d=6$: BFS genera $\approx10^6$ nodi; bidirectional $2\cdot10^3=2000$.

> [!warning] Quando non si può usare
> La ricerca **all'indietro** può essere difficile: serve saper calcolare i **predecessori** di uno stato e avere un goal **esplicito**. Es. **8-queens**: il goal è implicito (qualunque configurazione valida), quindi non si sa da quale stato partire all'indietro.

## Confronto delle strategie uninformed ([[HANDOUTS-03-search.pdf#page=131|slide 75]]) ⚠️
Valutazione delle versioni **tree search**:

| Criterio | BFS | UCS | DFS | DLS | IDS | Bidirectional |
|---|---|---|---|---|---|---|
| **Completa?** | Sì $^a$ | Sì $^{a,b}$ | No | No | Sì $^a$ | Sì $^{a,d}$ |
| **Tempo** | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(b^m)$ | $O(b^l)$ | $O(b^d)$ | $O(b^{d/2})$ |
| **Spazio** | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(bm)$ | $O(bl)$ | $O(bd)$ | $O(b^{d/2})$ |
| **Ottima?** | Sì $^c$ | Sì | No | No | Sì $^c$ | Sì $^{c,d}$ |

> $^a$ completa se $b$ è finito
> $^b$ completa se gli step cost sono $\ge\epsilon$ per qualche $\epsilon>0$
> $^c$ ottima se gli step cost sono tutti identici
> $^d$ se entrambe le direzioni usano BFS

> [!note] Per le versioni **graph search** le differenze principali sono:
> - **DFS diventa completa** per state space **finiti**
> - tempo e spazio sono **limitati dalla dimensione dello state space**

## Autoverifica
> [!question]- Cos'è DLS? Quali problemi risolve e quali introduce?
> DFS con limite di profondità $l$. Risolve i path infiniti; è incompleta se $d>l$ e spreca lavoro ($O(b^l)$) se $d<l$.

> [!question]- Che differenza c'è tra `failure` e `cutoff` in DLS?
> Failure: nessuna soluzione in assoluto. Cutoff: nessuna soluzione entro il limite (potrebbe essercene una più in profondità).

> [!question]- Descrivi IDS e le sue proprietà.
> DLS ripetuta con $l=0,1,2,\dots$. Completa, tempo $O(b^d)$, memoria $O(bd)$, ottima con costi unitari.

> [!question]- Perché rigenerare i nodi non peggiora l'ordine di complessità di IDS? Fai il conto con $b=10$, $d=5$.
> I nodi rigenerati molte volte sono quelli dei livelli alti, pochi. $N(\text{IDS})=123\,000$ vs $N(\text{BFS})=111\,110$.

> [!question]- Idea e limiti della bidirectional search?
> Due BFS, dallo start e dal goal, che si incontrano: $2b^{d/2}\ll b^d$. Serve poter cercare all'indietro (predecessori, goal esplicito): difficile ad es. per le 8 regine.

> [!question]- Riempi la tabella di confronto delle strategie uninformed.
> Vedi sopra: BFS/IDS complete e ottime (costi uguali), UCS completa e ottima, DFS/DLS né l'una né l'altra; memoria lineare per DFS/DLS/IDS.
