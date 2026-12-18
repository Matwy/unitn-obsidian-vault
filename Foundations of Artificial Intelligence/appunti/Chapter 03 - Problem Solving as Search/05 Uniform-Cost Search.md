---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 05 – Uniform-Cost Search (UCS)
Slide: [[HANDOUTS-03-search.pdf#page=58|slide 43]] → [[HANDOUTS-03-search.pdf#page=66|slide 48]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Idea ([[HANDOUTS-03-search.pdf#page=58|slide 43]])
*Uniform-Cost Search, aka **best-first search** (con $f=g$).*

> [!info] Idea
> Espandi per primo il nodo con **path cost $g(n)$ minimo**.
> - **Implementazione**: frontier = **priority queue** ordinata per $g(\cdot)$
> - ⟹ i successori "più vicini" (più economici) finiscono **in cima** alla coda
> - **simile (ma non identica!)** a BFS se tutti gli step cost sono uguali (cambia il goal test)
> - il goal test è **delicato** (vedi sotto)

### Esempio della slide: perché il goal test è delicato
Grafo: $S\to A$ (1), $A\to G$ (10), $S\to B$ (5), $B\to G$ (5), $S\to C$ (15), $C\to G$ (5).

| Path | Costo |
|---|---|
| $S,A,G$ | $1+10=11$ |
| $S,B,G$ | $5+5=\mathbf{10}$ ← ottimo |
| $S,C,G$ | $15+5=20$ |

Esecuzione di UCS:
1. Frontier $\{S:0\}$ → estraggo $S$, genero $A:1$, $B:5$, $C:15$
2. Estraggo $A:1$, genero $G:11$
3. Estraggo $B:5$, genero $G:10$ → **sostituisce** $G:11$ nella frontier (stesso stato, costo migliore)
4. Estraggo $G:10$ → goal test **qui** ✓ → soluzione $S,B,G$ costo 10

> [!danger] Con l'early test
> Al passo 2 $G$ viene **generato** con costo 11: un early test restituirebbe subito $S,A,G$ con costo **11**, **sub-ottimo**. Il path migliore passa per $B$, che non era ancora stato espanso.

## Pseudocodice (graph version) ([[HANDOUTS-03-search.pdf#page=62|slide 44]])
Versione AIMA 4ª ed. (tree version: senza `reached`).
```
function UNIFORM-COST-SEARCH(problem) returns a solution node, or failure
    return BEST-FIRST-SEARCH(problem, PATH-COST)

function BEST-FIRST-SEARCH(problem, f) returns a solution node or failure
    node ← NODE(STATE = problem.INITIAL)
    frontier ← a priority queue ordered by f, with node as an element
    reached ← a lookup table, with one entry with key problem.INITIAL and value node
    while not IS-EMPTY(frontier) do
        node ← POP(frontier)
        if problem.IS-GOAL(node.STATE) then return node          // late test
        for each child in EXPAND(problem, node) do
            s ← child.STATE
            if s is not in reached or child.PATH-COST < reached[s].PATH-COST then
                reached[s] ← child                               // ri-aggiunto se raggiunto
                add child to frontier                            //   con un path più economico
    return failure

function EXPAND(problem, node) yields nodes
    s ← node.STATE
    for each action in problem.ACTIONS(s) do
        s' ← problem.RESULT(s, action)
        cost ← node.PATH-COST + problem.ACTION-COST(s, action, s')
        yield NODE(STATE=s', PARENT=node, ACTION=action, PATH-COST=cost)
```

> [!tip] BEST-FIRST-SEARCH è lo schema di tutto
> Lo stesso codice, cambiando solo $f$, dà UCS ($f=g$), Greedy ($f=h$) e A\* ($f=g+h$). Vedi [[09 Informed Search e Greedy Best-First]] e [[10 A-star Search]].

## I due accorgimenti critici di UCS ([[HANDOUTS-03-search.pdf#page=63|slide 45]])
1. **Late goal test**: il goal test si applica quando il nodo è **selezionato dalla frontier per l'espansione**, non quando viene generato.
2. **Sostituzione nella frontier**: se nella frontier c'è già un nodo con lo **stesso stato** ma **path cost peggiore**, lo si **rimpiazza** ⟹ si evita di generare path sub-ottimi (vedi esempio sopra, passo 3).

## Cost contours ([[HANDOUTS-03-search.pdf#page=64|slide 46]])
Strategia: espandi per primo il nodo più economico; fringe = priority queue con priorità = **costo cumulativo**. Nell'albero della slide i nodi vengono espansi a "fasce" di costo crescente (**cost contours**): prima tutti i nodi con $g\le1$, poi $\le2$, … Il goal $G$ viene estratto con $g=10$ lungo $S,d,e,r,f,G$.

> [!tip] Intuizione geometrica
> UCS si espande **uniformemente in tutte le direzioni** (a "cerchi" di raggio $g$ crescente attorno allo start) → esplora tanti nodi nella **direzione sbagliata**, perché **ignora dove sta il goal**. È il difetto che le euristiche correggono ([[10 A-star Search#UCS vs A-star contours|UCS vs A\*]]).

## Esercizio UCS sulla Romania
Slide [[HANDOUTS-03-search.pdf#page=65|slide 47]] ✍️.
Arad → Bucharest, graph version. Ordine di estrazione (tra parentesi $g$):

| # | Estraggo | Aggiungo / aggiorno nella frontier |
|---|---|---|
| 1 | Arad (0) | Zerind 75, Timisoara 118, Sibiu 140 |
| 2 | Zerind (75) | Oradea 146 |
| 3 | Timisoara (118) | Lugoj 229 |
| 4 | Sibiu (140) | Rimnicu Vilcea 220, Fagaras 239 (Oradea via Sibiu = 291 > 146: scartato) |
| 5 | Oradea (146) | – |
| 6 | Rimnicu Vilcea (220) | Pitesti 317, Craiova 366 |
| 7 | Lugoj (229) | Mehadia 299 |
| 8 | Fagaras (239) | **Bucharest 450** |
| 9 | Mehadia (299) | Dobreta 374 |
| 10 | Pitesti (317) | **Bucharest 418** → sostituisce 450 |
| 11 | Craiova (366) | – |
| 12 | Dobreta (374) | – |
| 13 | **Bucharest (418)** | goal test ✓ |

Soluzione: `Arad, Sibiu, Rimnicu Vilcea, Pitesti, Bucharest`, costo **418** (ottimo). Con l'early test si sarebbe restituito il path via Fagaras (450) al passo 8.

L'altro esercizio della slide chiede di eseguire UCS (tree e graph) sul grafo con nodi $0\dots17$ (start 0, goal 17): stesso procedimento, con la tabella "estraggo / aggiungo".

## Proprietà ([[HANDOUTS-03-search.pdf#page=66|slide 48]]) ⚠️
Siano:
- $C^*$ = costo della **soluzione più economica**
- $\epsilon$ = **costo minimo di un arco** ($>0$)

$$\text{"effective depth"}=1+\left\lfloor\frac{C^*}{\epsilon}\right\rfloor$$
Idea: ogni passo costa almeno $\epsilon$, quindi prima di arrivare a costo $C^*$ si possono fare al massimo $\lfloor C^*/\epsilon\rfloor$ passi: è la "profondità" fino a cui UCS si spinge ($C^*/\epsilon$ "tiers").

| | |
|---|---|
| **Tempo** | processa tutti i nodi che costano meno della soluzione più economica ⟹ $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ |
| **Spazio** | max frontier size $b^{1+\lfloor C^*/\epsilon\rfloor}$ ⟹ $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ |
| **Completa?** | **Sì**, se la soluzione esiste e ha costo finito (e gli step cost sono $\ge\epsilon>0$) |
| **Ottima?** | **Sì** |

> [!danger] La **memoria** è il problema principale di UCS

> [!example] Confronto con BFS
> Se tutti i costi valgono $\epsilon$: $C^*=\epsilon d$ ⟹ $1+\lfloor C^*/\epsilon\rfloor=d+1$ ⟹ $O(b^{d+1})$. È **un livello peggio** di BFS ($O(b^d)$) proprio per via del late test: UCS genera anche tutti i figli del livello $d$ prima di estrarre il goal.

> [!warning] Perché serve $\epsilon>0$
> Con archi di costo 0 (o costi che tendono a 0) UCS può restare bloccato in un ciclo infinito di azioni a costo nullo: non si garantisce più la completezza.

## Autoverifica
> [!question]- Come funziona UCS e come è implementata?
> Espande il nodo con $g(n)$ minimo; frontier = priority queue ordinata per $g$.

> [!question]- Perché UCS usa il late goal test? Fai un esempio.
> Perché il primo goal generato non è necessariamente il più economico. Esempio $S,A,G$ (11) vs $S,B,G$ (10): $G$ è generato prima con costo 11; solo estraendolo si è sicuri che nessun path più economico sia ancora in coda.

> [!question]- Cosa succede quando si genera un nodo il cui stato è già nella frontier?
> Se il nuovo path cost è minore, si sostituisce (o si ri-aggiunge aggiornando `reached`).

> [!question]- Proprietà di UCS?
> Completa (costi $\ge\epsilon>0$, $C^*$ finito), ottima, tempo e spazio $O(b^{1+\lfloor C^*/\epsilon\rfloor})$.

> [!question]- UCS è identica a BFS con costi uniformi?
> Espande nello stesso ordine, ma non è identica: UCS fa late test (un livello in più), BFS early test.
