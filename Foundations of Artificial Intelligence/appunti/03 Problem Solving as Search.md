---
date: 2026/09/21
tags:
  - FAI
  - search
Materia: Foundations of Artificial Intelligence
---
> Slides: [[03-search.pdf]] — Chapter 03: Problem Solving as Search
> La prima parte (problem formulation, state space, abstraction, esempi) è già in [[Foundations of Artificial Intelligence#Lezione 3]].
> Questa nota copre **pag. 22–109**: generalità sulla ricerca, strategie **uninformed** e **informed**.
> BFS e DFS sono trattate in forma compatta (solo proprietà e dettagli non ovvi).

# 1. Search Generalities

## Cos'è la ricerca
- **Search** = generare sequenze di azioni.
- **Expansion**: partire da uno stato e applicare le azioni applicabili (*successor function*) → genera nuovi stati.
- **Search strategy**: ad ogni passo decide **quale nodo espandere**.
- **Search tree / DAG**: rappresenta l'espansione di tutti gli stati a partire dallo stato iniziale (= la **radice**).
	- Le foglie sono: stati **da espandere**, **soluzioni**, oppure **dead-end**.

> [!warning] State space graph ≠ search tree
> - Nello **state space graph** ogni stato compare **una sola volta**.
> - Nel **search tree** lo stesso stato può comparire **molte volte** (una per ogni path che ci arriva).

## Tree Search
> [!info] Idea base
> Esplorazione **off-line e simulata** dello spazio degli stati:
> 1. parti dallo stato iniziale
> 2. scegli un nodo foglia e generane i successori (= **espandere** un nodo)
> 3. ripeti finché raggiungi un goal, oppure non ci sono più candidati (o time-out / memory-out)

- L'insieme delle foglie correnti si chiama **frontier** (o *fringe*, o *open list*).
- La **strategia di scelta** della foglia dalla frontier è **ciò che distingue** tutti gli algoritmi di questo capitolo.

### Early test vs. late test
Il **goal test** su un nodo può essere fatto in due momenti diversi:

| | Quando si fa il test | Usato da |
|---|---|---|
| **Early test** | quando il nodo viene **generato**, *prima* di inserirlo nella frontier | BFS, DFS, DLS |
| **Late test** | quando il nodo viene **estratto** dalla frontier per l'espansione | UCS, GBFS, A* |

- L'early test trova la soluzione **un livello prima** → più veloce.
- **Ma**: con costi non uniformi l'early test può restituire una soluzione **sub-ottima** → per questo UCS/A* usano il **late test**.

### Repeated states e Redundant paths
- **Repeated state**: lo stesso stato compare più volte nell'albero.
	- caso particolare: **loopy path** (es. Arad → Sibiu → Arad).
- **Redundant path**: esistono **più modi** per arrivare dallo stato $s$ allo stato $s'$
	- es. `Arad → Sibiu` vs. `Arad → Zerind → Oradea → Sibiu`: lo **stesso sottoalbero** viene esplorato due volte.

> [!danger] Conseguenze del non rilevare gli stati ripetuti
> - **loop infiniti**
> - un problema **lineare** può diventare **esponenziale**
>
> *"Algorithms that forget their history are doomed to repeat it!"*

## Graph Search
> [!info] Idea base
> Tree search **+ una struttura dati che ricorda ogni nodo già espanso**:
> - si chiama **explored set** (o *closed list*, o *reached*)
> - tipicamente una **hash table** → accesso $O(1)$
> - **non si espande** un nodo se il suo stato è già nell'explored set

### Separation property
> [!note] Proprietà di separazione
> La **frontier separa** il grafo dello spazio degli stati in due regioni:
> **regione esplorata** e **regione non esplorata**.
>
> Ogni path dalla regione esplorata a quella inesplorata deve **passare per la frontier**.

### Tree vs. Graph search: il trade-off

| | Problema |
|---|---|
| **Tree search** | ricerca **meno efficiente**: path ripetuti e loop |
| **Graph search** | **consumo di memoria** elevato (fino a esponenziale: tiene tutti i nodi espansi) |

> [!tip] Osservazione personale del prof (non su AIMA)
> L'explored set può essere implementato come una **cache di dimensione limitata**:
> - si rimuovono periodicamente i nodi con meno *cache hits*
> - → soluzione **intermedia** tra tree e graph search
> - **più grande è la cache, più la ricerca è "graph-like"**

## Implementazione

### States vs. Nodes
> [!warning] Uno **stato** non è un **nodo**
> - **State** = rappresentazione di una **configurazione fisica** del mondo
> - **Node** = **struttura dati** che fa parte del search tree, con i campi:
> 	- `state` — lo stato a cui corrisponde
> 	- `parent` — il nodo padre nell'albero
> 	- `action` — l'azione che dal padre porta qui
> 	- `path-cost` $g(x)$ — costo del path dalla radice al nodo
>
> Due nodi **diversi** possono avere lo **stesso stato** (raggiunto per path diversi).

Deve essere **facile** calcolare un nodo figlio dal padre + l'azione eseguita.

### Frontier e Explored

**Frontier / Fringe** → implementata come una **coda** (`Queue`), e *il tipo di coda determina la strategia*:

| Tipo di coda | Accesso | Strategia risultante |
|---|---|---|
| **FIFO** (*queue*) | $O(1)$ | **BFS** |
| **LIFO** (*stack*) | $O(1)$ | **DFS** |
| **Priority queue** (best-first-out) | $O(\log n)$ | **UCS**, **GBFS**, **A\*** |

Primitive: `IS-EMPTY(queue)`, `POP(queue)`, `INSERT(element, queue)`.

**Explored** → **hash table**, accesso $O(1)$.
- Primitive: `IS-THERE(element, hash)`, `INSERT(element, hash)`.
- La **scelta della funzione hash è critica** per l'efficienza.

## Uninformed vs. Informed

| | Conoscenza usata | Comportamento |
|---|---|---|
| **Uninformed** (*blind*) | solo quella nella **definizione del problema** | applica le regole in modo **arbitrario**, ricerca **esaustiva** → impraticabile su problemi complessi |
| **Informed** (*heuristic*) | usa **domain knowledge** | applica le regole seguendo **euristiche** → praticabile su molti problemi complessi |

---

# 2. Valutazione delle strategie

Ogni strategia si valuta su **4 dimensioni**:

| Dimensione | Domanda |
|---|---|
| **Completeness** | trova **sempre** una soluzione, se esiste? |
| **Time complexity** | quanti **passi** servono per trovarla? |
| **Space complexity** | quanta **memoria** serve? |
| **Optimality** | trova sempre la soluzione **a costo minimo**? |

Tempo e spazio si misurano rispetto a:

> [!info] Parametri
> - $b$ = **branching factor** massimo del search tree (max n° di successori di un nodo)
> - $d$ = **profondità della soluzione meno costosa** (*shallowest goal*)
> - $m$ = **profondità massima** dello spazio degli stati (può essere $\infty$)
>
> Numero totale di nodi di un albero di profondità $m$:
> $$1 + b + b^2 + \dots + b^m = O(b^m)$$

---

# 3. Uninformed Search Strategies

Tutte usano **solo** l'informazione nella definizione del problema. Si distinguono per la **strategia di accesso alla frontier** (cioè l'ordine di espansione) — e in parte per la **strategia di goal test**.

## 3.1 Uniform-Cost Search (UCS)
*aka best-first search*

> [!info] Idea
> Espandi per primo il nodo con **path cost $g(n)$ minimo**.
> - **Implementazione**: frontier = **priority queue** ordinata per $g(n)$
> - i successori "più vicini" (più economici) finiscono in cima alla coda

> [!warning] UCS ≈ BFS **solo** se tutti gli step cost sono uguali — ma **non è identico** (diverso goal test!)

### I due accorgimenti critici di UCS
1. **Late goal test**: il goal test si fa quando il nodo è **estratto** dalla frontier per l'espansione, **non** quando viene generato.
	- se lo facessi in early test, potrei restituire un path **sub-ottimo** verso il goal (ne può esistere uno più economico ancora in coda).
2. **Sostituzione nella frontier**: se un nodo con lo **stesso stato** ma **path cost peggiore** è già nella frontier, lo **rimpiazzo**.
	- → evita di generare path sub-ottimi.

### Proprietà
Siano:
- $C^*$ = costo della **soluzione ottima**
- $\epsilon$ = **costo minimo di un arco** (step cost minimo, $> 0$)

$$\text{"effective depth"} = 1 + \left\lfloor \frac{C^*}{\epsilon} \right\rfloor$$

| | |
|---|---|
| **Tempo** | processa tutti i nodi che costano meno della soluzione ottima → $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ |
| **Spazio** | max frontier size $b^{1 + \lfloor C^*/\epsilon \rfloor}$ → $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ |
| **Completa?** | **Sì** (se la soluzione esiste ed ha costo finito, e $\epsilon > 0$) |
| **Ottima?** | **Sì** |

> [!danger] La **memoria** è il problema principale di UCS

> [!tip] Intuizione geometrica
> UCS espande **uniformemente in tutte le direzioni** (a "cerchi" di raggio $g$ crescente attorno allo start) → esplora tanti nodi che vanno **nella direzione sbagliata**.

## 3.2 Breadth-First Search (BFS) — compatto
- **Idea**: espandi per primi i nodi **meno profondi**. Frontier = **coda FIFO**.
- **Early goal test** → la soluzione è rilevata **un livello prima**.
- Esplora lo spazio **per "tiers"** (livelli).

| | |
|---|---|
| **Tempo** | $O(b^d)$ |
| **Spazio** | $O(b^d)$ (max frontier size $b^d$) |
| **Completa?** | **Sì** (se $b$ finito) |
| **Ottima?** | **Solo se tutti i costi sono uguali** (= la soluzione più superficiale è la più economica) |

> [!danger] Per BFS la **memoria** è un problema **più grave del tempo**
> Con $10^6$ nodi/s generati e 1000 byte/nodo, $b = 10$: la memoria esplode molto prima del tempo di calcolo.

## 3.3 Depth-First Search (DFS) — compatto
- **Idea**: espandi per primi i nodi **più profondi**. Frontier = **coda LIFO (stack)**. **Early goal test**.

| | |
|---|---|
| **Tempo** | può esplorare **tutto** l'albero → $O(b^m)$ (se $m$ finito) |
| **Spazio** | tiene solo i **fratelli lungo il path** verso la radice → $O(bm)$ |
| **Completa?** | spazio **infinito**: **no**. Spazio finito: **graph version sì**; **tree version** solo con loop test (test poco costoso) |
| **Ottima?** | **No**, mai (restituisce la soluzione "più a sinistra", indipendentemente da profondità e costo) |

> [!tip] Perché si preferisce DFS a BFS
> Memoria **$O(bm)$ vs. $O(b^d)$** — lineare invece che esponenziale.

### Remark: BFS/DFS come UCS
- In linea di principio, BFS e DFS **potrebbero** essere implementate come UCS usando la **profondità (negata)** come costo.
- **Ma non conviene**:
	1. accesso a FIFO/LIFO è $O(1)$, a priority queue è $O(\log n)$
	2. **il goal test cambia**: UCS fa **late test**, BFS/DFS fanno **early test**
- → implementare BFS/DFS come UCS sarebbe **molto meno efficiente**.

### Variante di DFS: Backtracking Search
> [!info] Idea
> Si genera **un solo successore alla volta**:
> - ogni nodo parzialmente espanso **ricorda quale successore generare dopo**
> - il successore si genera **modificando** la descrizione dello stato corrente, invece di **copiarla** prima
>
> → serve solo **$O(m)$ memoria** invece di $O(bm)$.

Applicata in **CSP**, **SAT/SMT** e **Logic Programming**.

## 3.4 Depth-Limited Search (DLS)
> [!info] Idea
> DFS con un **limite di profondità $l$**: i nodi a profondità $l$ sono trattati come **senza successori**.
> - DFS = DLS con $l = \infty$

- **Risolve il problema dei path infiniti** di DFS → permette a DFS di gestire spazi di stati infiniti.
- Utile anche quando il **max depth è noto** per domain knowledge
	- es. se conosco il **diametro** del grafo (massima distanza fra due nodi) — nella mappa della Romania: **9 passi**.

> [!warning] Svantaggi (con $d$ = profondità del goal più superficiale)
> - se $d > l$ → **incompleto** (il goal è oltre il limite, non lo trova mai)
> - se $d < l$ → costa $O(b^l)$ invece di $O(b^d)$ (lavoro sprecato)

Nota: qui la distinzione early/late goal test è poco rilevante.

## 3.5 Iterative-Deepening Search (IDS)
> [!info] Idea
> Chiama **iterativamente DLS** con limite crescente $l = 0, 1, 2, 3, \dots$ finché non trova una soluzione.

Combina i vantaggi di BFS e DFS:

| Proprietà | Come |
|---|---|
| **Completa** | come BFS |
| **Tempo $O(b^d)$** | come BFS |
| **Memoria $O(bd)$** | come DFS |
| Esplora **un ramo alla volta** | come DFS |
| **Ottima** | solo se step cost $= 1$ (esistono varianti ottime: *iterative-lengthening search*) |

> [!tip] È la strategia preferita quando lo spazio di ricerca è **molto grande** e la **profondità non è nota**

### Perché "solo" $O(b^d)$ passi?
Sembra uno spreco rigenerare gli stessi stati più volte, **ma** solo una **piccola frazione** di nodi viene rigenerata molte volte: il numero di nodi rigenerati **decresce esponenzialmente** col numero di ripetizioni.

- nodi a profondità $1$ ($b$ nodi): ripetuti $d$ volte
- nodi a profondità $2$ ($b^2$ nodi): ripetuti $d-1$ volte
- …
- nodi a profondità $d$ ($b^d$ nodi): ripetuti **1 volta**

$$N(\text{IDS}) = d\,b^1 + (d-1)\,b^2 + \dots + 1\cdot b^d = O(b^d)$$
$$N(\text{BFS}) = b^1 + b^2 + \dots + b^d = O(b^d)$$

> [!example] Con $b = 10$, $d = 5$
> $N(\text{IDS}) = 50 + 400 + 3\,000 + 20\,000 + 100\,000 = 123\,000$
> $N(\text{BFS}) = 10 + 100 + 1\,000 + 10\,000 + 100\,000 = 111\,110$
> → **non significativamente peggiore di BFS** (i livelli profondi dominano il conto)

## 3.6 Bidirectional Search [cenni]
> [!info] Idea
> **Due ricerche simultanee**:
> - **forward** dallo stato iniziale
> - **backward** dal goal
>
> Prima di espandere un nodo, si controlla se appartiene **all'altra frontier**.

$$b^{d/2} + b^{d/2} \ll b^d \quad \Rightarrow \quad \text{passi e memoria} \approx 2b^{d/2}$$

> [!warning] La ricerca **all'indietro** può essere difficile o impossibile in certi problemi (es. 8-queens: qual è il "predecessore" di uno stato goal?)

## 3.7 Confronto (tree search)

| Strategia | Completa | Tempo | Spazio | Ottima |
|---|---|---|---|---|
| **UCS** | Sì $^b$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | **Sì** |
| **BFS** | Sì $^a$ | $O(b^d)$ | $O(b^d)$ | Sì $^c$ |
| **DFS** | No | $O(b^m)$ | $O(bm)$ | No |
| **DLS** | No | $O(b^l)$ | $O(bl)$ | No |
| **IDS** | Sì $^a$ | $O(b^d)$ | $O(bd)$ | Sì $^c$ |
| **Bidirectional** | Sì $^{a,d}$ | $O(b^{d/2})$ | $O(b^{d/2})$ | Sì $^{c,d}$ |

> $^a$ completa se $b$ è finito
> $^b$ completa se gli step cost sono $\geq \epsilon$ per qualche $\epsilon > 0$
> $^c$ ottima se gli step cost sono tutti identici
> $^d$ se entrambe le direzioni usano BFS

> [!note] Per le versioni **graph search** le differenze principali sono:
> - **DFS diventa completa** per spazi di stati **finiti**
> - tempo e spazio sono **limitati dalla dimensione dello spazio degli stati** (non più solo da $b^d$)

---

# 4. Informed (Heuristic) Search Strategies

## Principi generali
> [!quote]
> - L'intelligenza di un sistema non si misura solo in **capacità di ricerca**, ma nella capacità di **usare conoscenza sul problema** per ridurre/mitigare l'**esplosione combinatoria**.
> - Se il sistema può controllare **l'ordine** in cui i candidati vengono generati, conviene usare un ordine in cui le **soluzioni vere compaiano presto**.
> - Per un sistema con capacità di calcolo limitata: **l'intelligenza è la scelta saggia di cosa fare dopo**.

## Heuristic function
> [!info] Definizione
> Una **euristica** $h(n) \in \mathbb{R}^+$ è una funzione che **stima il costo del path più economico** dallo stato del nodo $n$ a **uno stato goal**.
>
> - $h(n) \geq 0 \quad \forall n$
> - se $G$ è un goal, allora $h(G) = 0$
> - implementa **conoscenza di dominio extra**
> - dipende **solo dallo stato**, non dal nodo (quindi **non dipende dal path** percorso)
> - è progettata **per il problema specifico**

Esempi: **distanza di Manhattan**, **distanza euclidea** per problemi di pathing.

> [!example] Straight-Line Distance $h_{SLD}(n)$
> Distanza in **linea d'aria** da $n$ a Bucharest.
> - **diversa** dalla distanza minima reale sulle strade
> - **non può essere calcolata dalla definizione del problema**: è conoscenza esterna (le coordinate delle città)

**Motivazione**: UCS **ignora il goal** quando sceglie i nodi → idea: **non ignorarlo**.

## Best-first search (schema generale)
> [!info]
> Il nodo da espandere è scelto in base a una **evaluation function $f(n)$** (una stima di costo): si sceglie il nodo che **sembra migliore**.
> - implementata **come UCS**, ma con $f$ al posto di $g$
> - frontier = **priority queue** ordinata per $f(n)$ crescente
> - esistono versioni **tree-based** e **graph-based**
> - quasi sempre $f$ **include** una euristica $h(n)$

| Strategia | $f(n)$ |
|---|---|
| **UCS** | $f(n) = g(n)$ |
| **Greedy Best-First** | $f(n) = h(n)$ |
| **A\*** | $f(n) = g(n) + h(n)$ |

## 4.1 Greedy Best-First Search (GBFS)
> [!info] Idea
> Espandi per primo il nodo con la **stima $h(n)$ minima** verso il goal.
> Implementazione = UCS con $g(n) \coloneqq h(n)$. Esistono versione tree e graph.

> [!danger] GBFS **non è ottima**
> Sceglie il nodo con **minima distanza stimata dal goal**, **ignorando completamente il costo per arrivarci**.
>
> Esempio Romania (Arad → Bucharest): arrivato a **Sibiu**, sceglie **Fagaras** (più vicino in linea d'aria) invece di **Rimnicu Vilcea** — ma il path ottimo è
> `Arad, Sibiu, Rimnicu Vilcea, Pitesti, Bucharest`.
>
> Non garantisce né la soluzione migliore né il path migliore verso una soluzione.

> [!warning] GBFS **tree-based non è completa**: può entrare in **loop infiniti**
> La versione **graph-based è completa** se lo spazio di stati è finito (stessi problemi di completezza di DFS).

| | |
|---|---|
| **Tempo** | nel caso peggiore esplora tutti gli stati → $O(b^m)$ (con buone euristiche, **grossi miglioramenti**) |
| **Spazio** | $O(b^m)$ — tiene tutta la frontier (come UCS) |
| **Completa?** | tree: **no** · graph: **sì** se lo spazio è finito |
| **Ottima?** | **No** |

## 4.2 A* Search
> [!info] Idea
> La forma **più nota** di best-first search: **evita di espandere path che sono già costosi**.
> Combina **UCS + Greedy**:
> $$f(n) = g(n) + h(n)$$
> - $g(n)$ = costo **già pagato** per raggiungere $n$
> - $h(n)$ = costo **stimato** da $n$ al goal
> - $f(n)$ = **costo totale stimato** del path che passa per $n$ fino al goal
>
> → espandi per primo il nodo con il **minimo costo stimato della soluzione più economica passante per $n$**.
> Implementazione = UCS, con $g(n)+h(n)$ al posto di $g(n)$.

### Admissible e Consistent heuristics
> [!info] **Admissible** (aka *optimistic*)
> $h(n)$ è **ammissibile** sse **non sovrastima mai** il costo reale per raggiungere il goal:
> $$h(n) \leq h^*(n) \qquad \forall n$$
> dove $h^*(n)$ è il **vero** costo ottimo da $n$ al goal.
>
> Es: $h_{SLD}$ verso Bucharest (in linea d'aria non si può fare meglio che in linea d'aria).

> [!info] **Consistent** (aka *monotonic*)
> $h(n)$ è **consistente** sse, per ogni successore $n'$ di $n$ generato da un'azione $a$ con step cost $c(n,a,n')$:
> $$h(n) \leq c(n, a, n') + h(n')$$
> È la **disuguaglianza triangolare**: la stima da $n$ non può essere maggiore del costo di un passo più la stima dal successore.
>
> Es: $h_{SLD}$ verso Bucharest.

> [!important] Proprietà
> **Se $h(n)$ è consistente, allora $h(n)$ è ammissibile.**
> (Il viceversa **non** vale: esistono euristiche ammissibili ma non consistenti.)

### Ottimalità e proprietà

| Versione | Condizione sull'euristica | Risultato |
|---|---|---|
| **A\* tree search** | $h$ **ammissibile** | **ottimo** |
| **A\* graph search** | $h$ **consistente** | **ottimo** |

Perché per la **graph search** serve la consistenza (condizione più forte)?
- se $h$ è consistente, allora **$f(n)$ è non-decrescente lungo qualsiasi path**;
- quindi A\* graph **seleziona un nodo $n$ dalla frontier solo quando il path ottimo verso $n$ è già stato trovato**
	- → è sicuro metterlo nell'explored set e non riconsiderarlo mai più;
- quindi A\* graph **espande i nodi in ordine non-decrescente di $f$**.

> [!note]
> Man mano che si procede lungo un path ottimo, $h$ (e quindi $f$) diventa progressivamente **meno ottimistica e più realistica**.

### Intuizione: le f-contours
A\* espande i nodi in ordine di $f$ non decrescente → aggiunge gradualmente **"contorni" (f-contours)** di nodi, come BFS aggiunge **livelli**:
- il contorno $i$ contiene tutti i nodi con $f = f_i$, con $f_i < f_{i+1}$
- **non si può espandere il contorno $f_{i+1}$ finché $f_i$ non è completamente espanso**

Se $C^*$ è il costo della soluzione ottima:
1. A\* espande **tutti** i nodi con $f(n) < C^*$
2. A\* **può** espandere **alcuni** nodi sul "goal contour" con $f(n) = C^*$ prima di selezionare un goal
3. A\* **non espande mai** nodi con $f(n) > C^*$ → **pruning**

> [!tip] UCS vs A\*: i contorni
> - **UCS** si espande **ugualmente in tutte le direzioni** (contorni circolari attorno allo start)
> - **A\*** si espande **principalmente verso il goal** (contorni allungati verso il goal)

### Completezza
Se **tutti gli step cost superano un $\epsilon$ finito** e $b$ è finito, allora esistono solo **finitamente molti** nodi con $f(n) \leq C^*$ → **A\* è completa**.

### Proprietà (sotto ipotesi semplificate)
Sia l'**errore relativo** dell'euristica:
$$\varepsilon = \frac{h^* - h}{h^*}$$
e $b^*$ il **branching factor effettivo**.

| | |
|---|---|
| **Tempo** | $O((b^*)^d)$ — con buone euristiche, miglioramenti **drammatici** |
| **Spazio** | tiene **tutti i nodi in memoria** → $O((b^*)^d)$, **esponenziale** (come UCS) |
| **Completa?** | **Sì** |
| **Ottima?** | **Sì** |

> [!danger] La **memoria** è il problema principale anche di A\*

## 4.3 Memory-bounded Heuristic Search [cenni]
Soluzioni al problema di spazio di A\*, che **mantengono completezza e ottimalità**:

| Algoritmo | Idea |
|---|---|
| **IDA\*** (Iterative-Deepening A\*) | come IDS, ma il **cutoff è l'$f$-cost ($g+h$)** invece della profondità |
| **RBFS** (Recursive Best-First Search) | imita il best-first search standard usando solo **spazio lineare** |
| **(S)MA\*** ((Simplified) Memory-bounded A\*) | quando la memoria è piena, **scarta la foglia peggiore** |

---

# 5. Heuristic Functions: come sceglierle

> [!question] Problema principale
> Qual è la **migliore** euristica ammissibile/consistente?

## Dominance
> [!info] Definizione
> Siano $h_1(n)$, $h_2(n)$ **ammissibili**.
> $h_2$ **domina** $h_1$ sse
> $$h_2(n) \geq h_1(n) \qquad \forall n$$
> → **$h_2$ è migliore per la ricerca**, perché è **più vicina a $h^*(n)$** (stima più alta ma sempre ottimistica → pruning più aggressivo).

> [!tip] Combinare euristiche
> Date $h_1, h_2$ ammissibili, definisci
> $$h_{12}(n) = \max(h_1(n), h_2(n))$$
> - $h_{12}$ è **ancora ammissibile**
> - $h_{12}$ **domina entrambe** $h_1$ e $h_2$

## Esempio: euristiche per l'8-puzzle
- $h_1(n)$ = **numero di tile fuori posto** (*misplaced tiles*)
- $h_2(n)$ = **somma delle distanze di Manhattan** di tutti i tile (n° di caselle dalla posizione desiderata)

> [!example] Per lo stato iniziale $S$ delle slide
> - $h_1(S) = 6$
> - $h_2(S) = 4+0+3+3+1+0+2+1 = 14$
> - $h^*(S) = 26$ (costo reale)
>
> Entrambe **ammissibili** ($\leq$ n° di passi reali), e **$h_2$ domina $h_1$**.

## Quality of heuristics: effective branching factor
> [!info] $b^*$ — effective branching factor
> Il branching factor che avrebbe un **albero uniforme di profondità $d$** per contenere $N+1$ nodi:
> $$N + 1 = 1 + b^* + (b^*)^2 + \dots + (b^*)^d$$
> dove $N$ è il **numero di nodi generati** dalla ricerca A\*.

- es: se $d = 5$ e $N = 52$, allora $b^* \approx 1.92$
- la misura sperimentale di $b^*$ è **abbastanza costante** sui problemi difficili → è una **buona guida** all'utilità complessiva dell'euristica
- il **valore ideale** di $b^*$ è **1**

> [!example] Performance medie su 100 istanze random dell'8-puzzle (IDS vs A\*)
> Miglioramento **drammatico** di A\* con $h_1$, e ancora maggiore con $h_2$.

## Euristiche ammissibili da problemi rilassati
> [!info] Idea chiave
> Un'euristica ammissibile può essere derivata dal **costo della soluzione esatta di una versione rilassata (*relaxed*)** del problema.

| Rilassamento dell'8-puzzle | Euristica ottenuta |
|---|---|
| un tile può muoversi da **qualsiasi** casella a **qualsiasi** altra | $h_1$ (misplaced tiles) |
| un tile può muoversi in **qualsiasi casella adiacente** (anche se occupata) | $h_2$ (Manhattan distance) |

**Perché funziona**:
- il problema rilassato **aggiunge archi** allo spazio degli stati
- → ogni soluzione ottima del problema originale è **anche** una soluzione del problema rilassato
- → il costo della soluzione ottima del problema rilassato è **$\leq$** quello dell'originale = **euristica ammissibile**
- inoltre, l'euristica derivata è il **costo esatto** del problema rilassato → **obbedisce alla disuguaglianza triangolare** → è anche **consistente**

## Inferire euristiche automaticamente
Se il problema è descritto in un **linguaggio formale**, si possono costruire **automaticamente** i problemi rilassati.

> [!example] 8-puzzle — l'azione originale
> Un tile può muoversi da A a B se:
> 1. A è **adiacente** (orizzontalmente/verticalmente) a B, **e**
> 2. B è **vuota**
>
> Rimuovendo una o entrambe le condizioni si generano **3 problemi rilassati**:
> - **(a)** A adiacente a B → corrisponde a $h_2$ (Manhattan)
> - **(b)** B è vuota
> - **(c)** nessuna condizione → corrisponde a $h_1$ (misplaced tiles)

Il tool **ABSolver** genera queste euristiche automaticamente.

## Imparare euristiche ammissibili
Un altro modo: **learning from experience**.
- *Experience* = risolvere **moltissimi** 8-puzzle
- un algoritmo di **inductive learning** può poi **predire i costi** per altri stati incontrati durante la ricerca

---

# Esercizi proposti nelle slide
- Applicare **UCS** alla mappa della Romania.
- Grafo dato (stato iniziale 0, goal 17): esplorarlo con **UCS / BFS / DFS / IDS**, versione **tree** e **graph**, espandendo i figli in **ordine numerico**.
- Risolvere il problema delle **4 regine** (versione incrementale) con BFS / DFS / IDS, espandendo i figli in ordine di indice di riga → *tree e graph search differiscono?*
- Risolvere l'**8-puzzle** con IDS (max 3–4 livelli).
- **A\***: modificare la mappa della Romania (togliere gli archi Fagaras→Bucharest e Pitesti→Bucharest, aggiungere Oradea→Neamt di lunghezza 250) ed eseguire A\* da Arad a Bucharest.

# Cose da ricordare
> [!summary]
> - La **struttura dati della frontier determina la strategia**: FIFO→BFS, LIFO→DFS, priority queue→UCS/GBFS/A\*.
> - **Early vs late goal test**: BFS/DFS early, UCS/A\* late — e il **perché** (ottimalità).
> - **Tree vs graph search**: tempo vs memoria; graph rende DFS/GBFS complete su spazi finiti.
> - DFS: $O(bm)$ memoria vs BFS: $O(b^d)$ — è la ragione per cui DFS è preferita.
> - **IDS** = memoria di DFS + completezza/tempo di BFS; sapere il conto dei nodi rigenerati.
> - **Ammissibile vs consistente**: consistente ⟹ ammissibile; A\* tree richiede ammissibile, A\* graph richiede consistente.
> - **Dominanza**: $h_2 \geq h_1$ ⟹ $h_2$ migliore; il $\max$ di euristiche ammissibili è ammissibile.
> - **Problemi rilassati** = il modo standard per **costruire** euristiche ammissibili (e consistenti).
