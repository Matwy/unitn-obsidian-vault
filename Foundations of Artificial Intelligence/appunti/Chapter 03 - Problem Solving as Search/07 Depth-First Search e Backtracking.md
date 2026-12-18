---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 07 – Depth-First Search (DFS) e Backtracking
Slide: [[HANDOUTS-03-search.pdf#page=90|slide 59]] → [[HANDOUTS-03-search.pdf#page=119|slide 66]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Idea ([[HANDOUTS-03-search.pdf#page=90|slide 59]])
> [!info] Idea
> Espandi per primi i nodi **più profondi** (*deepest*) non ancora espansi.
> - **Implementazione**: frontier = **coda LIFO** (aka *stack*)
> - ⟹ i nuovi successori vanno **in cima** allo stack

Nella figura: albero binario di profondità 3. DFS scende subito a sinistra fino in fondo ($A,B,D,H,\dots$), e i sottoalberi completamente esplorati (nodi neri) possono essere **dimenticati**: resta in memoria solo il path corrente con i fratelli non ancora espansi (es. arrivato a $F$, in memoria ci sono solo $C$, $F$, $G$ e i figli di $F$).

## Pseudocodice (graph version) ([[HANDOUTS-03-search.pdf#page=101|slide 60]])
Uguale a BFS con accesso **LIFO** invece che FIFO (tree version: senza `reached`).
```
function DEPTH-FIRST-SEARCH(problem) returns a solution node or failure
    node ← NODE(problem.INITIAL)
    if problem.IS-GOAL(node.STATE) then return node          // early test
    frontier ← a LIFO queue, with node as an element
    reached ← {problem.INITIAL}
    while not IS-EMPTY(frontier) do
        node ← POP(frontier)
        for each child in EXPAND(problem, node) do
            s ← child.STATE
            if problem.IS-GOAL(s) then return child           // early test
            if s is not in reached then
                add s to reached
                add child to frontier
    return failure
```
Anche DFS usa l'**early test** ⟹ soluzione rilevata un livello prima.

## Remark: DFS come UCS? ([[HANDOUTS-03-search.pdf#page=102|slide 61]])
Come per BFS ([[06 Breadth-First Search|remark BFS]], [[HANDOUTS-03-search.pdf#page=74|slide 52]]): si potrebbe usare UCS con la **profondità negata** come costo, ma LIFO è $O(1)$ contro $O(\log n)$ e UCS fa late test mentre DFS fa early test ⟹ **molto meno efficiente**.

## Esempio sul grafo Berkeley ([[HANDOUTS-03-search.pdf#page=103|slide 62]])
Tree search, figli in ordine alfabetico: $S\to d\to b\to a$ (vicolo cieco), poi $c\to a$, poi $e\to h\to p\to q$, $q$; poi $r\to f\to c\to a$, poi $G$ ✓. DFS trova $S,d,e,r,f,G$: segue sempre il **ramo più a sinistra** fino in fondo prima di tornare indietro.

## Esempio: DFS sull'8-puzzle ([[HANDOUTS-03-search.pdf#page=104|slide 63]])
Stesso stato iniziale dell'esempio BFS (`4 1 3 / 7 2 6 / _ 5 8`), ordine di generazione **up, left, right, down**. DFS scende lungo **un solo ramo** alla volta; i fratelli non espansi (triangoli tratteggiati nella figura) restano nello stack. Qui la discesa arriva al goal a profondità 6 (riquadro rosso, rilevato alla **generazione** grazie all'early test), ma è **fortuna**: con un ordine diverso delle mosse DFS potrebbe scendere per un ramo lunghissimo (nell'8-puzzle tree version anche infinito, rimbalzando avanti e indietro tra due stati).

## Esercizi ([[HANDOUTS-03-search.pdf#page=117|slide 64]]) ✍️
1. Come l'esempio sopra, con **DFS graph search**.
2. Grafo $0\dots17$ (start 0, goal 17): DFS **tree** e **graph**, figli in ordine numerico.
3. **4-queens** (incrementale) con DFS, figli in ordine di riga. *Tree e graph differiscono?* → No, come per BFS (ogni stato ha un solo path che lo raggiunge).

## Proprietà ([[HANDOUTS-03-search.pdf#page=118|slide 65]]) ⚠️
| | |
|---|---|
| **Tempo** | può processare **tutto l'albero**! ⟹ se $m$ è finito, $O(b^m)$ |
| **Spazio** | solo i **fratelli lungo il path** verso la radice ⟹ $O(bm)$ |
| **Completa?** | state space **infinito**: **no**. State space finito: **graph version sì**; **tree version** solo se si **prevengono i loop** (test sui cicli, poco costoso) |
| **Ottima?** | **No**, indipendentemente da profondità e costo ⟹ restituisce la soluzione **"più a sinistra"** |

> [!tip] Perché DFS è di solito preferita a BFS
> Memoria **$O(bm)$ vs $O(b^d)$**: lineare invece che esponenziale.

> [!example] Da dove viene $O(bm)$
> A ogni livello del path corrente (al massimo $m$ livelli) lo stack contiene i $b-1$ fratelli ancora da esplorare del nodo corrente, più il nodo stesso ⟹ $\le bm$ nodi. Con $b=10$, $m=16$: **160 nodi** (≈ 160 KB) contro i **10 exabyte** di BFS a profondità 16.

> [!warning] Attenzione a $m$ vs $d$
> Il tempo di DFS dipende da $m$ (profondità **massima**), non da $d$: se $m\gg d$ (o $m=\infty$) DFS può essere molto peggio di BFS anche se la soluzione è a poca profondità.

> [!note] Graph DFS e memoria
> Nella **graph version** l'explored set può crescere fino alla dimensione dello state space: il vantaggio di memoria di DFS vale soprattutto per la **tree version** (con controllo dei cicli sul solo path corrente).

## Variante: Backtracking Search ([[HANDOUTS-03-search.pdf#page=119|slide 66]])
> [!info] Idea
> Si genera **un solo successore alla volta** invece di tutti:
> - ogni nodo parzialmente espanso **ricorda quale successore generare dopo**
> - il successore si genera **modificando** la descrizione dello stato corrente, invece di **copiarla** prima (e si **annulla** la modifica tornando indietro)
>
> ⟹ serve solo **$O(m)$ memoria** invece di $O(bm)$.

Applicata in **CSP**, **SAT/SMT** e **Logic Programming** (Prolog). Vedi [[HANDOUTS-05-CSPs.pdf|Chapter 05]].

## Autoverifica
> [!question]- Come funziona DFS e come si implementa?
> Espande prima i nodi più profondi; frontier LIFO (stack); early test.

> [!question]- Proprietà di DFS?
> Non completa in generale (sì su spazi finiti in versione graph, o tree con loop check); non ottima; tempo $O(b^m)$; spazio $O(bm)$.

> [!question]- Perché DFS è preferita a BFS nonostante non sia né completa né ottima?
> Per la memoria: $O(bm)$ lineare contro $O(b^d)$ esponenziale.

> [!question]- Cos'è il backtracking search e quanta memoria usa?
> DFS che genera un successore alla volta modificando lo stato in place e ricordando il prossimo successore da generare: $O(m)$ memoria.

> [!question]- Perché DFS non è ottima?
> Restituisce la prima soluzione trovata sul ramo più a sinistra, indipendentemente da profondità e costo.
