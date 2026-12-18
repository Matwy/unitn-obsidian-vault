---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 10 – A\* Search
Slide: [[HANDOUTS-03-search.pdf#page=150|slide 88]] → [[HANDOUTS-03-search.pdf#page=173|slide 98]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Idea ([[HANDOUTS-03-search.pdf#page=150|slide 88]])
> [!info] A\* Search
> La forma **più nota** di best-first search. **Idea**: evitare di espandere path che sono **già costosi**.
> Combina **Uniform-Cost** e **Greedy**:
> $$f(n)=g(n)+h(n)$$
> - $g(n)$ = costo **già pagato** per raggiungere $n$
> - $h(n)$ = costo **stimato** da $n$ al goal
> - $f(n)$ = **costo totale stimato** del path che passa per $n$ fino al goal
>
> ⟹ espandi per primo il nodo con il **minimo costo stimato della soluzione più economica passante per $n$**.
> Implementazione: come UCS ([[05 Uniform-Cost Search|BEST-FIRST-SEARCH]]), con $g(n)+h(n)$ al posto di $g(n)$; **late goal test**.

## Esempio: UCS vs Greedy vs A\* ([[HANDOUTS-03-search.pdf#page=151|slide 89]])
Grafo: $S\xrightarrow1a$, $a\xrightarrow1b$, $b\xrightarrow1c$, $a\xrightarrow3d$, $d\xrightarrow2G$, $a\xrightarrow8e$, $e\xrightarrow1d$.
Euristica: $h(S)=6$, $h(a)=5$, $h(b)=6$, $h(c)=7$, $h(d)=2$, $h(e)=1$, $h(G)=0$.

| Strategia | Ordina per | Cosa succede | Soluzione |
|---|---|---|---|
| **UCS** | *backward cost* $g$ | espande $S,a,b,c,d$ (anche $b,c$ inutili) | $S,a,d,G$ costo **6** ✓ |
| **Greedy** | *forward cost* $h$ | da $a$ sceglie $e$ ($h=1$), attirato dall'euristica | $S,a,e,d,G$ costo **12** ✗ |
| **A\*** | $g+h$ | $S(0+6)$, $a(1+5)$, poi $d(4+2=6)$ batte $b(2+6=8)$ ed $e(9+1=10)$ | $S,a,d,G$ costo **6** ✓ |

A\* non spreca espansioni su $b,c$ (UCS) e non si fa ingannare da $e$ (Greedy).

## Esempio: Arad → Bucharest ([[HANDOUTS-03-search.pdf#page=152|slide 90]]) ⚠️
Con $h_{SLD}$ ([[09 Informed Search e Greedy Best-First|tabella]], [[HANDOUTS-03-search.pdf#page=136|slide 80]]). Notazione $f=g+h$.

| # | Estraggo | Aggiungo alla frontier |
|---|---|---|
| 1 | Arad $366=0+366$ | Sibiu $393=140+253$, Timisoara $447=118+329$, Zerind $449=75+374$ |
| 2 | Sibiu 393 | Arad $646=280+366$, Fagaras $415=239+176$, Oradea $671=291+380$, Rimnicu Vilcea $413=220+193$ |
| 3 | Rimnicu Vilcea 413 | Craiova $526=366+160$, Pitesti $415=317+98$, Sibiu $553=300+253$ |
| 4 | Fagaras 415 | Sibiu $591=338+253$, **Bucharest $450=450+0$** |
| 5 | Pitesti 415 | **Bucharest $418=418+0$**, Craiova $615=455+160$, Rimnicu Vilcea $607=414+193$ |
| 6 | **Bucharest 418** | goal ✓ **Optimal path!** |

> [!important] Osserva
> - Al passo 4 Bucharest è già nella frontier con $f=450$, ma **non viene estratto** perché Pitesti ($415$) è più promettente: è il **late test** che salva l'ottimalità (con l'early test si restituirebbe 450, come Greedy).
> - Nodi con $f>418$ (Timisoara, Zerind, Craiova, …) **non vengono mai espansi**: pruning.
> - La tabella è la **tree version** (compaiono Arad e Sibiu ripetuti).

## Esempio: A\* sull'8-puzzle ([[HANDOUTS-03-search.pdf#page=159|slide 91]])
$g(n)=$ profondità; $h(n)=$ somma delle **distanze di Manhattan** delle tessere dalla posizione goal ($h_2$, [[11 Memory-bounded Search e Heuristic Functions#Esempio 8-puzzle|vedi]]). Ordine di generazione: up, left, right, down.

Stato iniziale `4 1 3 / 7 2 6 / _ 5 8`: $h=1+1+0+1+1+0+1+1=6$ ⟹ $f=0+6=6$.

| Profondità | Nodo espanso | $f=g+h$ | Fratelli scartati |
|---|---|---|---|
| 0 | `4 1 3 / 7 2 6 / _ 5 8` | $0+6=6$ | – |
| 1 | `4 1 3 / _ 2 6 / 7 5 8` (up) | $1+5=6$ | right: $1+7=8$ |
| 2 | `_ 1 3 / 4 2 6 / 7 5 8` (up) | $2+4=6$ | $2+6=8$ (×2) |
| 3 | `1 _ 3 / 4 2 6 / 7 5 8` (right) | $3+3=6$ | $3+5=8$ |
| 4 | `1 2 3 / 4 _ 6 / 7 5 8` (down) | $4+2=6$ | $4+4=8$ (×2) |
| 5 | `1 2 3 / 4 5 6 / 7 _ 8` (down) | $5+1=6$ | $5+3=8$ (×3) |
| 6 | `1 2 3 / 4 5 6 / 7 8 _` (right) | $6+0=6$ ← goal ✓ | $6+2=8$ (×2) |

Qui $h_2$ è **perfetta** lungo il path ($h=h^*$): $f$ resta **costante** a $6=C^*$ e A\* va dritto al goal senza espandere nessun nodo con $f=8$. Confronta con BFS ([[06 Breadth-First Search]]), che espande tutti i livelli fino al 5.

## Esercizio A-star sulla Romania modificata
Slide [[HANDOUTS-03-search.pdf#page=167|slide 92]] ✍️. Modifiche alla mappa: **togliere** gli archi Fagaras–Bucharest e Pitesti–Bucharest; **aggiungere** un arco Oradea–Neamt di lunghezza 250. Eseguire A\* da Arad a Bucharest.

Ora Bucharest è raggiungibile **solo** via Urziceni (Giurgiu è un vicolo cieco), cioè da Vaslui–Iasi–Neamt, e Neamt si raggiunge solo dal nuovo arco da Oradea. Esecuzione **graph version** (con sostituzione dei nodi se si trova un path migliore):

| # | Estraggo ($f$) | Aggiungo / aggiorno |
|---|---|---|
| 1 | Arad 366 | Zerind $449$, Sibiu $393$, Timisoara $447$ |
| 2 | Sibiu 393 | Oradea $671=291+380$, Fagaras $415$, Rimnicu Vilcea $413$ |
| 3 | Rimnicu Vilcea 413 | Pitesti $415$, Craiova $526$ |
| 4 | Fagaras 415 | – (vicolo cieco: solo Sibiu, già raggiunto) |
| 5 | Pitesti 415 | – (Craiova via Pitesti $=455$, peggio di 366) |
| 6 | Timisoara 447 | Lugoj $473=229+244$ |
| 7 | Zerind 449 | **Oradea $526=146+380$** → sostituisce $671$ |
| 8 | Lugoj 473 | Mehadia $540=299+241$ |
| 9 | Oradea 526 | Neamt $630=396+234$ |
| 10 | Craiova 526 | Dobreta $728=486+242$ |
| 11 | Mehadia 540 | Dobreta $616=374+242$ → sostituisce $728$ |
| 12 | Dobreta 616 | – |
| 13 | Neamt 630 | Iasi $709=483+226$ |
| 14 | Iasi 709 | Vaslui $774=575+199$ |
| 15 | Vaslui 774 | Urziceni $797=717+80$ |
| 16 | Urziceni 797 | **Bucharest $802=802+0$**, Hirsova $966$ |
| 17 | **Bucharest 802** | goal ✓ |

Soluzione: `Arad, Zerind, Oradea, Neamt, Iasi, Vaslui, Urziceni, Bucharest`, costo **802** (ottimo). ($h_{SLD}$ resta consistente anche sul nuovo arco: $h(\text{Oradea})=380\le250+234$.)

> [!tip] Morale dell'esercizio
> 1. Quando l'euristica è **fuorviante** (le città "vicine" in linea d'aria sono vicoli ciechi), A\* resta ottimo ma deve espandere molti più nodi: tutti quelli con $f<802$.
> 2. Al passo 7 si vede la **sostituzione**: Oradea era in frontier con $g=291$ (via Sibiu), Zerind trova $g=146$.
> 3. Greedy sulla stessa mappa (tree version) entra in loop tra Pitesti e Craiova ([[09 Informed Search e Greedy Best-First|vedi]], [[HANDOUTS-03-search.pdf#page=147|slide 85]]).

## Admissible e Consistent heuristics
Slide [[HANDOUTS-03-search.pdf#page=168|slide 93]].

> [!info] **Admissible** (aka *optimistic*)
> $h(n)$ è **ammissibile** sse **non sovrastima mai** il costo per raggiungere il goal:
> $$h(n)\le h^*(n)\qquad\forall n$$
> dove $h^*(n)$ è il **vero** costo ottimo da $n$ al goal.
> Es. $h_{SLD}$ verso Bucharest (nessuna strada è più corta della linea d'aria).

> [!info] **Consistent** (aka *monotonic*)
> $h(n)$ è **consistente** sse, per ogni successore $n'$ di $n$ generato da un'azione $a$ con step cost $c(n,a,n')$:
> $$h(n)\le c(n,a,n')+h(n')$$
> È la **disuguaglianza triangolare** (→ [[00a Prerequisiti FAI Chapter 03#6. Distanze e disuguaglianza triangolare|prerequisiti]]): la stima da $n$ non supera il costo di un passo più la stima dal successore.
> Es. $h_{SLD}$ verso Bucharest.

> [!important] Proprietà
> **Se $h(n)$ è consistente, allora è ammissibile.** Il viceversa **non** vale.

> [!example]- Dimostrazione (consistente ⟹ ammissibile)
> Per induzione sul numero $k$ di passi del path ottimo da $n$ al goal.
> - $k=0$: $n$ è goal, $h(n)=0=h^*(n)$.
> - Passo: sia $n'$ il successore di $n$ sul path ottimo, $h^*(n)=c(n,a,n')+h^*(n')$. Per consistenza e ipotesi induttiva:
> $$h(n)\le c(n,a,n')+h(n')\le c(n,a,n')+h^*(n')=h^*(n)$$

> [!example] Ammissibile ma non consistente
> $S\xrightarrow1A\xrightarrow1G$ con $h(S)=2$, $h(A)=0$. Ammissibile: $h(S)=2\le h^*(S)=2$, $h(A)=0\le1$. Non consistente: $h(S)=2>c(S,A)+h(A)=1$. Lungo il path $f(S)=2$ ma $f(A)=1+0=1$: **$f$ diminuisce**.

## Proprietà e ottimalità
Slide [[HANDOUTS-03-search.pdf#page=169|slide 94]].

| Versione | Condizione sull'euristica | Risultato |
|---|---|---|
| **A\* tree search** | $h$ **ammissibile** | **ottimo** |
| **A\* graph search** | $h$ **consistente** | **ottimo** |

**Proprietà di A\* graph search** (con $h$ consistente):
- $f(n)$ è **non-decrescente** lungo qualsiasi path;
- A\* graph **seleziona un nodo $n$ dalla frontier solo quando il path ottimo verso $n$ è già stato trovato** → è sicuro metterlo nell'explored set e non riconsiderarlo;
- ⟹ A\* (graph) **espande i nodi in ordine non-decrescente di $f$**.

> [!example]- Perché $f$ è non-decrescente (1 riga)
> Se $n'$ è successore di $n$: $f(n')=g(n)+c(n,a,n')+h(n')\ge g(n)+h(n)=f(n)$, usando la consistenza $c(n,a,n')+h(n')\ge h(n)$.

> [!example]- Perché A\* tree con $h$ ammissibile è ottimo (sketch, AIMA)
> Sia $G_2$ un goal **sub-ottimo** nella frontier: $f(G_2)=g(G_2)>C^*$ (perché $h(G_2)=0$). Finché il goal ottimo non è stato estratto, c'è nella frontier un nodo $n$ sul path ottimo, con
> $$f(n)=g(n)+h(n)\le g(n)+h^*(n)=C^*<f(G_2)$$
> Quindi $n$ viene estratto **prima** di $G_2$; ripetendo, si arriva al goal ottimo prima di $G_2$.

> [!warning] Perché per il graph search non basta l'ammissibilità
> Grafo: $S\xrightarrow1A$, $S\xrightarrow1B$, $A\xrightarrow1C$, $B\xrightarrow2C$, $C\xrightarrow3G$. Ottimo: $S,A,C,G$ = 5.
> $h(S)=0$, $h(A)=4$, $h(B)=1$, $h(C)=0$: **ammissibile** ($h^*(A)=4$, $h^*(B)=5$, $h^*(C)=3$) ma **non consistente** ($h(A)=4>1+h(C)$).
> Graph A\* (versione AIMA 3ª ed., explored set che non riapre i nodi): estrae $B$ ($f=2$), poi $C$ con $g=3$ ($f=3$) e lo chiude; genera $G$ con $f=6$. Estrae $A$ ($f=5$): il nuovo path verso $C$ ha $g=2$ ma $C$ è già in explored ⟹ scartato. Restituisce $G$ con costo **6** ✗.
> (La versione AIMA 4ª ed. con `reached`, che **ri-aggiunge** un nodo se trova un path migliore, qui troverebbe 5 ma può riespandere molti nodi.)

> [!note]
> Man mano che si procede lungo un path ottimo, $h$ (e quindi $f$) diventa progressivamente **meno ottimistica e più realistica** ($g$ cresce di quanto $h$ cala, o di più).

## Intuizione: le f-contours
Slide [[HANDOUTS-03-search.pdf#page=170|slide 95]]. Se $h$ è consistente A\* espande i nodi in ordine di $f$ non-decrescente → aggiunge gradualmente **"f-contours"** di nodi, come BFS aggiunge **livelli**:
- il contorno $i$ contiene tutti i nodi con $f=f_i$, con $f_i<f_{i+1}$
- **non si può espandere il contorno $f_{i+1}$ finché $f_i$ non è completamente espanso**

Se $C^*$ è il costo della soluzione ottima:
1. A\* espande **tutti** i nodi con $f(n)<C^*$
2. A\* **può** espandere **alcuni** nodi sul "goal contour" ($f(n)=C^*$) prima di selezionare un goal
3. A\* **non espande mai** nodi con $f(n)>C^*$ → **pruning**

Nella figura (Romania) i contorni sono ellissi allungate da Arad verso Bucharest ($f=380, 400, 420$).

## UCS vs A-star contours
Slide [[HANDOUTS-03-search.pdf#page=171|slide 96]].

| | Forma dei contorni |
|---|---|
| **UCS** ($h=0$) | cerchi concentrici attorno allo start: si espande **ugualmente in tutte le direzioni** |
| **A\*** | ellissi allungate verso il goal: si espande **principalmente verso il goal** |

Più $h$ è accurata, più i contorni sono "stretti" attorno al path ottimo. Con $h=h^*$ si espande solo il path ottimo (come nell'8-puzzle sopra).

## Completezza ([[HANDOUTS-03-search.pdf#page=172|slide 97]])
Se **tutti gli step cost superano un $\epsilon$ finito** e $b$ è finito, allora esistono solo **finitamente molti** nodi con $f(n)\le C^*$ ⟹ **A\* è completa**.

## Proprietà ([[HANDOUTS-03-search.pdf#page=173|slide 98]])
Sotto ipotesi semplificate si mostra che, detti
$$\epsilon\stackrel{\text{def}}{=}\frac{h^*-h}{h^*}\;\;\text{(errore relativo)}\qquad b^\epsilon:\text{ effective branching factor}$$

| | |
|---|---|
| **Tempo** | $O((b^\epsilon)^d)$; con buone euristiche miglioramenti **drammatici** |
| **Spazio** | tiene **tutti i nodi in memoria** ⟹ $O((b^\epsilon)^d)$, **esponenziale** (come UCS) |
| **Completa?** | **Sì** |
| **Ottima?** | **Sì** |

- Con $h=h^*$ ($\epsilon=0$) si va dritti al goal: $b^\epsilon\to1$.
- Con $h=0$ ($\epsilon=1$) A\* degenera in UCS.

> [!danger] La **memoria** è il problema principale anche di A\* → [[11 Memory-bounded Search e Heuristic Functions]]

## Autoverifica
> [!question]- Definisci $f$, $g$, $h$ in A\*.
> $g$: costo già pagato; $h$: stima del costo restante; $f=g+h$: costo totale stimato della soluzione passante per $n$.

> [!question]- Euristica ammissibile vs consistente: definizioni e relazione.
> Ammissibile: $h(n)\le h^*(n)$. Consistente: $h(n)\le c(n,a,n')+h(n')$. Consistente ⟹ ammissibile, non viceversa.

> [!question]- Quando A\* è ottimo?
> Tree search con $h$ ammissibile; graph search con $h$ consistente.

> [!question]- Perché la consistenza garantisce l'ottimalità della graph version?
> Rende $f$ non-decrescente lungo i path, quindi un nodo viene estratto solo quando il path ottimo verso di lui è già stato trovato: chiuderlo nell'explored set è sicuro.

> [!question]- Cosa sono le f-contours? Quali nodi espande A\*?
> Insiemi di nodi con lo stesso $f$; A\* li espande in ordine crescente. Espande tutti i nodi con $f<C^*$, alcuni con $f=C^*$, nessuno con $f>C^*$.

> [!question]- Esegui A\* da Arad a Bucharest.
> Arad 366 → Sibiu 393 → RV 413 → Fagaras 415 → Pitesti 415 → Bucharest 418. Path Arad, Sibiu, RV, Pitesti, Bucharest.

> [!question]- A\* è completo? Quali sono tempo e spazio?
> Sì (step cost $\ge\epsilon>0$, $b$ finito). Tempo e spazio $O((b^\epsilon)^d)$: esponenziale in memoria.

> [!question]- Differenza tra i contorni di UCS e A\*?
> UCS: cerchi uniformi attorno allo start. A\*: ellissi orientate verso il goal.
