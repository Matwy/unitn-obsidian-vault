---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 06 – Breadth-First Search (BFS)
Slide: [[HANDOUTS-03-search.pdf#page=68|slide 50]] → [[HANDOUTS-03-search.pdf#page=88|slide 57]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Idea ([[HANDOUTS-03-search.pdf#page=68|slide 50]])
> [!info] Idea
> Espandi per primi i nodi **meno profondi** (*shallowest*) non ancora espansi.
> - **Implementazione**: frontier = **coda FIFO**
> - ⟹ i nuovi successori vanno **in fondo** alla coda

Nella figura: albero binario $A$; $B,C$; $D,E,F,G$. Ordine di espansione: $A,B,C,D,E,F,G$ (livello per livello, da sinistra a destra).

## Pseudocodice (graph version) ([[HANDOUTS-03-search.pdf#page=73|slide 51]])
Tree version: senza `reached`.
```
function BREADTH-FIRST-SEARCH(problem) returns a solution node or failure
    node ← NODE(problem.INITIAL)
    if problem.IS-GOAL(node.STATE) then return node          // early test
    frontier ← a FIFO queue, with node as an element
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

> [!important] Early test
> Il goal test si applica a ogni nodo **quando viene generato**, prima di inserirlo nella frontier, invece che quando viene estratto ⟹ la soluzione è rilevata **un livello prima**.
> È sicuro farlo perché in BFS il primo goal generato è anche il **più superficiale**: non può esistere una soluzione meno profonda ancora da scoprire.

> [!note] `reached` in BFS
> In BFS basta un **insieme di stati** (non una tabella stato → nodo come in UCS): il primo path che raggiunge uno stato è già quello con meno passi, quindi non serve mai "sostituire".

## Remark: BFS come UCS? ([[HANDOUTS-03-search.pdf#page=74|slide 52]])
- In linea di principio BFS si potrebbe implementare come UCS ("best first") usando la **profondità** come costo.
- **Ma non conviene**:
	1. accesso a FIFO $O(1)$ contro priority queue $O(\log n)$
	2. **attenzione al goal test**: UCS fa **late test** (all'estrazione), BFS fa **early test** (all'inserimento)
- ⟹ implementare BFS come UCS sarebbe **molto meno efficiente**.

## Esempio: BFS sull'8-puzzle ([[HANDOUTS-03-search.pdf#page=76|slide 54]])
Stato iniziale `4 1 3 / 7 2 6 / _ 5 8`, goal `1 2 3 / 4 5 6 / 7 8 _`. Ordine di espansione (muovendo la casella vuota): **up, left, right, down**.
- Livello 1: vuoto su → `4 1 3 / _ 2 6 / 7 5 8`; vuoto a destra → `4 1 3 / 7 2 6 / 5 _ 8`.
- Livello 2, 3, …: si generano **tutti** i figli di un livello prima di passare al successivo (la frontier, tratteggiata in verde, è un'intera "riga" dell'albero).
- La soluzione è a profondità 6 (`up, up, right, down, down, right`): BFS deve generare **tutti** i nodi dei livelli 1–5 prima di trovarla.

## Tiers ([[HANDOUTS-03-search.pdf#page=75|slide 53]])
Lo state space viene esplorato **per livelli** (*tiers*): nella slide (tree version, figli in ordine alfabetico) le fasce colorate sono i livelli 0, 1, 2, …: $S$; poi $d,e,p$; poi $b,c,e,h,r,q$; …

## Esercizi ([[HANDOUTS-03-search.pdf#page=86|slide 55]]) ✍️
1. Rifare l'esempio dell'8-puzzle con **BFS graph search** (gli stati già visti non vengono reinseriti: sparisce, ad esempio, il figlio che riporta la casella vuota dov'era).
2. Grafo $0\dots17$ (start 0, goal 17): BFS **tree** e **graph**, figli in ordine numerico.
3. **4-queens** (versione incrementale) con BFS, figli in ordine di indice di riga. *Tree e graph search differiscono?* → No: nella formulazione incrementale ogni stato (regine nelle prime $k$ colonne) è raggiungibile con **un solo** path, quindi non ci sono stati ripetuti e l'explored set non elimina nulla.

## Proprietà ([[HANDOUTS-03-search.pdf#page=87|slide 56]]) ⚠️
Sia $d$ = profondità della soluzione **più superficiale**.

| | |
|---|---|
| **Tempo** | processa tutti i nodi sopra la soluzione più superficiale ⟹ $O(b^d)$ |
| **Spazio** (tree search) | max frontier size: $b^d$ nodi ⟹ $O(b^d)$ |
| **Completa?** | se la soluzione esiste, $b^d$ è finito ⟹ **Sì** (se $b$ finito) |
| **Ottima?** | **sse tutti i costi valgono 1** (o sono uguali) ⟹ trova la soluzione **più superficiale** |

> [!danger] La **memoria** è il problema principale di BFS
> Tutta la frontier (un intero livello, $b^d$ nodi) deve stare in memoria.

## Tempo e memoria in pratica ([[HANDOUTS-03-search.pdf#page=88|slide 57]])
Ipotesi: $10^6$ nodi generati al secondo, 1000 byte per nodo, $b=10$.

| Depth | Nodi | Tempo | Memoria |
|---|---|---|---|
| 2 | 110 | 0.11 ms | 107 KB |
| 4 | 11 110 | 11 ms | 10.6 MB |
| 6 | $10^6$ | 1.1 s | 1 GB |
| 8 | $10^8$ | 2 min | 103 GB |
| 10 | $10^{10}$ | 3 ore | 10 TB |
| 12 | $10^{12}$ | 13 giorni | 1 PB |
| 14 | $10^{14}$ | 3.5 anni | 99 PB |
| 16 | $10^{16}$ | 350 anni | 10 EB |

> [!important] Morale
> Per BFS la **memoria** è un problema **più grave del tempo**: a profondità 12 aspettare 13 giorni è (forse) accettabile, ma 1 petabyte di RAM no.

## Autoverifica
> [!question]- Come funziona BFS e come si implementa?
> Espande prima i nodi meno profondi; frontier FIFO.

> [!question]- Perché BFS può usare l'early test senza perdere ottimalità (con costi unitari)?
> Perché genera i nodi in ordine di profondità: il primo goal generato è il più superficiale.

> [!question]- Proprietà di BFS?
> Completa ($b$ finito), ottima solo con costi uguali, tempo e spazio $O(b^d)$.

> [!question]- Perché non implementare BFS come UCS con costo = profondità?
> Priority queue $O(\log n)$ vs FIFO $O(1)$, e UCS fa late test (espande un livello in più).

> [!question]- Qual è il vero collo di bottiglia di BFS? Dai un numero.
> La memoria: con $b=10$, $d=12$ servono 1 PB (tempo 13 giorni).
