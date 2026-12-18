---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
  - prerequisiti
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 03
[[00 Indice FAI Chapter 03|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 03 dà per scontati: un po' di **teoria dei grafi** (nodi, archi, alberi, profondità), la **notazione asintotica** $O(\cdot)$ con la **serie geometrica** $1+b+\dots+b^d$, le **strutture dati** classiche (queue, stack, priority queue, hash table) e le **proprietà dell'ambiente** viste nel Chapter 02. Ogni sezione indica **dove viene usata** negli appunti. Fai gli esempi a mano.

---

## 0. L'idea di tutto il capitolo, senza formule
Sei ad Arad (Romania) e domani hai un volo da Bucharest. Hai una mappa con le città e le strade. Non hai un "algoritmo per andare a Bucharest": hai solo **dove sei**, **dove vuoi arrivare** e **quali mosse puoi fare** (da una città puoi andare nelle città collegate). L'unica cosa da fare è **provare sequenze di mosse** nella testa finché ne trovi una che arriva a destinazione, e possibilmente la **più corta**.

Questo "provare nella testa" è la **search**. Tutte le strategie del capitolo rispondono alla stessa domanda: **tra tutte le strade parziali che ho in sospeso, quale prolungo adesso?**
- la **più corta in numero di passi** → BFS
- la **più lunga** (vado a fondo) → DFS
- la **più economica finora** → UCS
- quella che **sembra più vicina alla meta** → Greedy
- quella con **costo finora + stima del resto** minimo → A\*

---

## 1. Notazione del capitolo
| Simbolo | Si legge | Significa |
|---|---|---|
| $s$, $s'$ | | uno **stato** e un suo **successore** |
| $s_0$ | | lo **stato iniziale** |
| $a$ | | un'**azione** |
| $\text{ACTIONS}(s)$ | | insieme delle azioni **applicabili** in $s$ |
| $\text{RESULT}(s,a)$ | | stato ottenuto applicando $a$ in $s$ (**transition model**) |
| $c(s,a,s')$ | | **step cost**: costo della singola azione |
| $n$ | | un **nodo** del search tree (≠ stato! → [[04 Implementazione e valutazione delle strategie]]) |
| $g(n)$ | | **path cost** dalla radice al nodo $n$ (costo **già pagato**) |
| $h(n)$ | | **euristica**: stima del costo **ancora da pagare** da $n$ al goal |
| $h^*(n)$ | "h star" | costo **vero** ottimo da $n$ al goal |
| $f(n)$ | | **evaluation function**: il numero con cui ordino la frontier |
| $b$ | | **branching factor**: max numero di figli di un nodo |
| $d$ | | profondità della soluzione **più superficiale** (o meno costosa) |
| $m$ | | profondità **massima** dello state space (può essere $\infty$) |
| $l$ | "elle" | **depth limit** di DLS |
| $C^*$ | "C star" | costo della soluzione **ottima** |
| $\epsilon$ | | **step cost minimo** ($>0$) |
| $b^*$ o $b^\epsilon$ | | **effective branching factor** ([[11 Memory-bounded Search e Heuristic Functions]]) |
| $\lfloor x\rfloor$ | "floor" | parte intera inferiore: $\lfloor 3.7\rfloor=3$ |
| $\stackrel{\text{def}}{=}$ | | "è definito come" |

---

## 2. Grafi e alberi
*Usato ovunque, soprattutto in [[01 Problem-Solving Agents e formulazione del problema]] e [[03 Tree Search e Graph Search]].*

### 2.1 Grafo
Un **grafo** è un insieme di **nodi** (vertici) collegati da **archi**.
- **Diretto** (orientato): gli archi hanno un verso, $s\to s'$. Lo state space è un grafo diretto (un'azione porta da $s$ a $s'$, non necessariamente viceversa).
- **Pesato**: ogni arco ha un numero, il **costo** (es. km tra due città).
- **Path**: sequenza di nodi collegati da archi. **Costo del path** = somma dei pesi.
- **Ciclo** (loop): path che torna su un nodo già visitato (es. Arad → Sibiu → Arad).

### 2.2 Albero
Un **albero** è un grafo **senza cicli** con una **radice**: ogni nodo (tranne la radice) ha **un solo padre**.
- **Figli** (children, successors) di un nodo: i nodi raggiunti da lui con un arco.
- **Foglia** (leaf): nodo senza figli (o non ancora espanso).
- **Profondità** (depth) di un nodo: numero di archi dalla radice. La radice ha profondità 0.
- **Fratelli** (siblings): nodi con lo stesso padre.
- **DAG** (Directed Acyclic Graph): grafo diretto senza cicli, ma un nodo può avere più padri.

> [!example] Da grafo ad albero
> Grafo: $A\to B$, $A\to C$, $B\to C$. Srotolandolo da $A$ si ottiene l'albero
> ```
> A
> ├── B
> │   └── C
> └── C
> ```
> $C$ compare **due volte**: una per ogni path che ci arriva. È esattamente la differenza tra **state space graph** e **search tree** ([[03 Tree Search e Graph Search]]).

### 2.3 Branching factor e numero di nodi ⚠️
Se ogni nodo ha $b$ figli, a profondità $k$ ci sono $b^k$ nodi. Un albero completo di profondità $d$ contiene
$$1+b+b^2+\dots+b^d=\frac{b^{d+1}-1}{b-1}=O(b^d)$$
(**serie geometrica**).

> [!example] Esempio da fare a mano
> $b=2$, $d=3$: $1+2+4+8=15=\frac{2^4-1}{2-1}$ ✓.
> $b=10$, $d=5$: $1+10+100+1000+10^4+10^5=111\,111$. L'**ultimo livello da solo** vale $100\,000$, cioè il **90%** del totale.

> [!important] Il livello più profondo domina
> In un albero esponenziale quasi tutti i nodi stanno **nell'ultimo livello**. Per questo IDS, che rigenera molte volte i livelli alti, costa poco più di BFS ([[08 Depth-Limited, Iterative Deepening e Bidirectional]]).

---

## 3. Complessità: notazione $O(\cdot)$
*Usato in tutte le tabelle delle proprietà.*

$f(n)=O(g(n))$ vuol dire: per $n$ grande, $f$ **cresce al più come** $g$ (a meno di costanti moltiplicative).
- $3b^d+5b^{d-1}=O(b^d)$: si tiene il **termine dominante** e si buttano le costanti.
- $O(bm)$ (lineare in $m$) è **enormemente** meglio di $O(b^m)$ (esponenziale in $m$).

> [!example] Lineare vs esponenziale
> $b=10$, $m=20$: $bm=200$ nodi in memoria contro $b^m=10^{20}$. È la differenza tra la memoria di DFS e quella di BFS.

**Time complexity** = quanti nodi genero/espando. **Space complexity** = quanti nodi devo tenere in memoria **contemporaneamente**.

---

## 4. Strutture dati
*Usato in [[04 Implementazione e valutazione delle strategie]]: la struttura della frontier **è** la strategia.*

| Struttura | Estrae | Costo di accesso | Immagine mentale |
|---|---|---|---|
| **Queue FIFO** | il **primo inserito** | $O(1)$ | fila alla posta |
| **Stack LIFO** | l'**ultimo inserito** | $O(1)$ | pila di piatti |
| **Priority queue** | l'elemento con **priorità migliore** (costo minimo) | $O(\log n)$ | pronto soccorso: passa prima il più grave |
| **Hash table** | ricerca "c'è?" per chiave | $O(1)$ in media | rubrica indicizzata |

> [!example] Stesso input, tre strutture
> Inserisco in ordine $X$ (costo 5), $Y$ (costo 2), $Z$ (costo 7). Primo elemento estratto:
> - FIFO → $X$
> - LIFO → $Z$
> - priority queue (costo minimo) → $Y$

La **priority queue** è di solito uno **heap binario**: inserire ed estrarre il minimo costano $O(\log n)$ perché bisogna "far risalire/scendere" l'elemento nell'albero dello heap.

---

## 5. Proprietà dell'ambiente (dal Chapter 02)
*Usato in [[01 Problem-Solving Agents e formulazione del problema]].*

| Proprietà | Significa | Contrario |
|---|---|---|
| **Fully observable** | i sensori danno **tutto** lo stato | partially observable |
| **Deterministic** | stato + azione → **un solo** stato successivo | stochastic / nondeterministic |
| **Discrete** | numero **finito** di stati/azioni distinti | continuous |
| **Known** | l'agente conosce le "regole" (cosa fa ogni azione) | unknown |
| **Atomic** representation | lo stato è una "scatola nera" senza struttura interna | factored / structured |

In questo capitolo valgono **tutte** le ipotesi "facili"; i capitoli successivi le rilassano ([[HANDOUTS-04-beyond-classicalsearch.pdf|Chapter 04]]).

---

## 6. Distanze e disuguaglianza triangolare
*Usato in [[09 Informed Search e Greedy Best-First]], [[10 A-star Search]], [[11 Memory-bounded Search e Heuristic Functions]].*

Tra due punti $(x_1,y_1)$ e $(x_2,y_2)$:
- **Euclidean** (linea d'aria): $\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$
- **Manhattan** (a isolati, solo mosse orizzontali/verticali): $|x_1-x_2|+|y_1-y_2|$

> [!example] Esempio
> Da $(0,0)$ a $(3,4)$: Euclidean $=5$, Manhattan $=7$. Manhattan $\ge$ Euclidean sempre.

**Disuguaglianza triangolare**: il lato di un triangolo non supera la somma degli altri due, $d(A,C)\le d(A,B)+d(B,C)$. "Passare da $B$ non può essere una scorciatoia rispetto alla linea diretta." La **consistenza** di un'euristica è proprio questa proprietà ([[10 A-star Search#Admissible e Consistent heuristics]]).

---

## 7. Combinatoria e complessità computazionale
*Usato in [[02 Esempi di problemi]].*

- **Fattoriale**: $n!=n\cdot(n-1)\cdots1$ = modi di ordinare $n$ oggetti. $8!=40\,320$, $9!=362\,880$.
- **Disposizioni**: scegliere in ordine $k$ posizioni su $n$: $n\cdot(n-1)\cdots(n-k+1)$. Es. mettere 8 regine una alla volta su 64 caselle: $64\cdot63\cdots57\approx1.8\cdot10^{14}$.
- **NP-hard / NP-complete**: problemi per cui non si conosce un algoritmo polinomiale; nel caso peggiore servono tempi esponenziali. La search in generale lo è → servono euristiche.

---

## 8. Leggere lo pseudocodice AIMA
Le slide riportano funzioni dal libro (Russell & Norvig). Convenzioni:
- `function NOME(args) returns ...` definisce una funzione; `←` è l'assegnamento.
- `problem.INITIAL`, `problem.IS-GOAL(s)`, `problem.ACTIONS(s)`, `problem.RESULT(s,a)`, `problem.ACTION-COST(s,a,s')` sono le **componenti del problema**.
- `node.STATE`, `node.PARENT`, `node.PATH-COST` sono i **campi del nodo**.
- `yield` (in `EXPAND`) restituisce i figli **uno alla volta** (generatore).
- `reached` è una **lookup table** stato → nodo migliore trovato: nella 4ª edizione sostituisce l'**explored set**.
- `failure` e `cutoff` sono valori speciali: "nessuna soluzione" e "ho interrotto per il depth limit".

---

## 9. Mini-dizionario inglese → italiano
| Inglese (slide) | Italiano |
|---|---|
| state space | spazio degli stati |
| initial state / goal state | stato iniziale / stato obiettivo |
| transition model | modello di transizione (cosa fa ogni azione) |
| step cost / path cost | costo del passo / costo del cammino |
| successor | successore (figlio) |
| to expand a node | espandere un nodo (generarne i figli) |
| frontier / fringe / open list | frontiera (nodi generati ma non ancora espansi) |
| explored set / closed list / reached | insieme dei nodi già espansi/raggiunti |
| redundant path | cammino ridondante (un altro modo di arrivare nello stesso stato) |
| loopy path | cammino con ciclo |
| dead-end | vicolo cieco (nodo senza successori utili) |
| branching factor | fattore di ramificazione |
| shallowest / deepest | il meno profondo / il più profondo |
| completeness / optimality | completezza / ottimalità |
| early / late goal test | test del goal alla generazione / all'estrazione |
| heuristic | euristica (stima basata su conoscenza del dominio) |
| admissible / consistent | ammissibile (ottimista) / consistente (monotona) |
| straight-line distance | distanza in linea d'aria |
| misplaced tiles | tessere fuori posto |
| relaxed problem | problema rilassato (con meno vincoli) |
| pruning | potatura (scartare rami senza esplorarli) |
| tiers / contours | livelli / curve di livello |
| blind search | ricerca cieca (= uninformed) |

---

## 10. Checklist: sei pronto?
> [!question]- Quanti nodi ha un albero completo con $b=3$ e profondità $2$?
> $1+3+9=13$.

> [!question]- Che differenza c'è tra un grafo e un albero? Perché lo stesso nodo del grafo può comparire più volte nell'albero?
> L'albero non ha cicli e ogni nodo ha un solo padre. Srotolando un grafo, ogni **path** diverso verso lo stesso nodo genera una **copia** distinta.

> [!question]- Inserisco $A,B,C$ in quest'ordine: cosa estrae una FIFO? E una LIFO?
> FIFO → $A$; LIFO → $C$.

> [!question]- Quanto costa estrarre il minimo da una priority queue di $n$ elementi?
> $O(\log n)$ (heap).

> [!question]- $O(bm)$ vs $O(b^m)$ con $b=10$, $m=10$?
> $100$ contro $10^{10}$.

> [!question]- Distanza di Manhattan tra $(1,1)$ e $(4,3)$?
> $3+2=5$.

> [!question]- Cosa dice la disuguaglianza triangolare?
> $d(A,C)\le d(A,B)+d(B,C)$: nessuna deviazione è più corta del percorso diretto.
