---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 08 – Online Search (aka Exploration): Online DFS, Random Walk, LRTA\*
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=72|slide 72]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=89|slide 84]] · [[00 Indice Chapter 04|↑ Indice]]

Ultima ipotesi da rilassare: la **3** (ambiente **noto**).

## Online vs offline search ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=73|slide 73]])
| | **Offline search** (finora) | **Online search** |
|---|---|---|
| Quando calcola | calcola una **soluzione completa** **prima** di eseguirla | **alterna** calcolo e azione |
| Ciclo | pianifica → esegue | esegue un'azione → **osserva** l'ambiente → calcola la prossima → (ripeti) |

**Necessaria** in domini **dinamici** o **sconosciuti**:
- non si possono conoscere gli stati e le conseguenze delle azioni;
- l'agente affronta un **problema di esplorazione**: deve usare le azioni come **esperimenti** per imparare abbastanza.
	- es. un **robot** in un edificio nuovo → deve esplorarlo per costruire una mappa per andare da A a B;
	- es. un **neonato** → agisce per imparare gli esiti delle sue azioni.

**Utile** anche in domini **non deterministici**: evita l'esplosione della ricerca (non devo pianificare per tutti gli esiti: aspetto di vedere quale succede).

⟹ Va risolta **eseguendo azioni**, non con puro calcolo.

## Ipotesi di lavoro ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=74|slide 74]])
> [!info] Cosa sa l'agente
> **Ipotesi**: ambiente **deterministico** e **fully observable**. L'agente conosce **solo**:
> - $\text{Actions}(s)$: la lista delle azioni permesse in $s$;
> - la step-cost function $c(s,a,s')$, utilizzabile solo **dopo** aver scoperto $s'$;
> - $\text{GoalTest}(s)$;
> - un'**euristica ammissibile** $h(s)$ che stima la distanza dallo stato corrente a un goal.
>
> **Remark**: l'agente **non** può determinare $\text{Result}(s,a)$ se non **trovandosi davvero in $s$ ed eseguendo $a$**.

- **Obiettivo**: raggiungere il goal con **costo minimo**.
- **Costo**: costo totale del path **effettivamente percorso** (inclusi i giri a vuoto).
- **Competitive ratio**: rapporto tra questo costo e il costo del path soluzione che si avrebbe **conoscendo** lo spazio di ricerca (vale $+\infty$ se l'agente finisce in un deadend).

$$
\text{competitive ratio}=\frac{\text{costo del path percorso online}}{\text{costo del path ottimo (spazio noto)}}\;\ge1
$$

### Esempio: un semplice labirinto ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=75|slide 75]])
- L'agente **non sa** che andare `Up` da $(1,1)$ porta in $(1,2)$;
- e dopo averlo fatto, **non sa** che `Down` lo riporta in $(1,1)$.

## Deadend inevitabili ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=76|slide 76]])
- L'online search può finire in **deadend** (es. con **azioni irreversibili**).
- > [!danger] **Nessun algoritmo può evitare i deadend in tutti gli spazi degli stati.**
- **Adversary argument**: per ogni algoritmo, un **avversario** può costruire lo spazio degli stati **mentre** l'agente lo esplora.
	- Stati S e A visitati. E poi? Se l'algoritmo va a destra (ramo alto), l'avversario costruisce lo spazio **(top)**; altrimenti **(bot)** ⟹ l'avversario costruisce **sempre** un deadend dove va l'agente.

> [!important] Ipotesi: spazio **safely explorable**
> Da **ogni** stato raggiungibile è raggiungibile **qualche goal** (es. azioni **reversibili**). Da qui in poi la assumiamo.

## Online search agents: idee di base ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=77|slide 77]])
> [!info] Idea
> L'agente **crea e mantiene una mappa** dell'ambiente: la tabella `result[s, a]`.
> - la mappa è **aggiornata** con i percept dopo ogni azione;
> - la mappa è **usata** per decidere l'azione successiva.

**Differenza rispetto agli algoritmi offline** (es. A\*, BFS):
- può espandere **solo il nodo in cui si trova fisicamente** ⟹ espande i nodi in **ordine locale**;
	- A\* salta da un nodo della frontier a uno lontanissimo: online significherebbe **camminare** fin là;
	- ⟹ **DFS** è il candidato naturale per una versione online (il prossimo nodo è sempre un figlio di quello corrente);
- deve fare **backtracking fisico**:
	- DFS: tornare allo stato da cui l'agente è entrato **più di recente** nello stato corrente;
	- serve una tabella con, per ogni stato, i **predecessori** verso cui non si è ancora tornati indietro: `unbacktracked[s]`;
	- ⟹ backtrack fisico = trovare un'**azione che inverte** la generazione di $s$.

## Online DFS Agent ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=78|slide 78]])
```
function ONLINE-DFS-AGENT(problem, s') returns un'azione
    persistent: s, a       // stato e azione precedenti, inizialmente null
                result     // tabella (s, a) → s', inizialmente vuota
                untried    // tabella s → lista di azioni non ancora provate
                unbacktracked  // tabella s → lista di stati verso cui non si è ancora fatto backtrack

    if problem.IS-GOAL(s') then return stop
    if s' è un nuovo stato (non in untried) then untried[s'] ← problem.ACTIONS(s')
    if s non è null then                     // né stato iniziale né backtracking
        result[s, a] ← s'
        aggiungi s in testa a unbacktracked[s']
    if untried[s'] è vuota then              // backtrack
        if unbacktracked[s'] è vuota then return stop
        a ← un'azione b tale che result[s', b] = POP(unbacktracked[s'])
        s' ← null                            // aggiunto nella 4ª ed. AIMA
    else a ← POP(untried[s'])                // tutte le azioni in Actions(s') sono state provate
    s ← s'
    return a
```
- `result[s', b]` esiste perché, se `untried[s']` è vuota, tutte le azioni da $s'$ sono già state provate.
- `s' ← null` (4ª ed.): così al passo dopo la mossa di backtracking **non** viene registrata come nuova esplorazione.

### Esempio ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=79|slide 79]])
Labirinto 3×3 con muri, S in $(1,1)$, G in $(3,3)$; coordinate (riga, colonna). All'inizio tutte le tabelle e $s,a$ sono vuote.

| Passo | $s'$ | Cosa succede | Azione |
|---|---|---|---|
| 1 | (1,1) | non è goal; nuovo → `untried[(1,1)]={RIGHT, UP}`; $s$ null | POP → **UP** |
| 2 | (2,1) | nuovo → `untried[(2,1)]={DOWN}`; `result[UP,(1,1)]=(2,1)`; `unbacktracked[(2,1)]={(1,1)}` | **DOWN** |
| 3 | (1,1) | già noto; `result[DOWN,(2,1)]=(1,1)`; `unbacktracked[(1,1)]={(2,1)}`; untried non vuota | **RIGHT** |
| 4 | (1,2) | nuovo → `untried={RIGHT, UP, LEFT}`; `result[RIGHT,(1,1)]=(1,2)`; `unbacktracked[(1,2)]={(1,1)}` | **LEFT** |
| 5 | (1,1) | `result[LEFT,(1,2)]=(1,1)`; `unbacktracked[(1,1)]={(1,2),(2,1)}`; `untried[(1,1)]` **vuota** → backtrack: cerco $b$ con `result[(1,1), b]=(1,2)` | **RIGHT** |

> [!note] Nota della slide
> Al passo 3 il movimento $(2,1)\to(1,1)$ è una **mossa** (un'azione di `untried[(2,1)]`), **non** un backtracking.

### Proprietà ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=85|slide 80]])
- Funziona **solo se le azioni sono sempre reversibili**.
- Caso peggiore: ogni link $(s,a,s')$ è attraversato **al massimo due volte**:
	- una in **esplorazione** ($a\in\text{untried}[s]$),
	- una in **backtracking** ($a\in\text{unbacktracked}[s]$).
- L'agente può fare una **lunga passeggiata** anche se è **vicino** alla soluzione (DFS scende in profondità nel ramo sbagliato) ⟹ risolto da un approccio **online iterative deepening**.

## Online local search ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=86|slide 81]])
**Hill-climbing** è un candidato naturale per l'online search:
- **località** della ricerca (si muove sempre verso un vicino);
- memorizza **un solo stato**;
- **ma** resta bloccato nei **minimi locali**;
- e i **random restart non sono possibili** (non posso teletrasportarmi in uno stato casuale!).

**Possibile soluzione: Random Walk**
- sceglie **a caso** una delle azioni disponibili nello stato corrente;
- si può dare **preferenza** alle azioni non ancora provate;
- **prima o poi trova un goal** o completa l'esplorazione se lo spazio è **finito**;
- purtroppo è **molto lento**.

> [!example] Random walk esponenziale
> Nel grafo della slide (catena S → G dove ogni stato ha **due** archi che tornano indietro e **uno** che va avanti) il random walk impiega un numero **esponenziale** di passi: il progresso all'indietro è **due volte più probabile** di quello in avanti.

## LRTA\*: Learning Real-Time A\* ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=87|slide 82]])
**Soluzione migliore**: aggiungere **memoria** all'hill-climbing.

> [!info] Idea
> Memorizzare una **"stima corrente migliore"** $H(s)$ del costo per raggiungere il goal da ogni stato **visitato**:
> - inizialmente $H(s)=h(s)$;
> - **aggiornata** man mano che l'agente fa esperienza (ricorda che $h(s)$ è in generale **"troppo ottimista"**).

**LRTA\***:
- costruisce la **mappa** dell'ambiente nella tabella `result[s,a]`;
- sceglie la mossa $a$ **"apparentemente migliore"** secondo l'$H$ corrente;
- **aggiorna** la stima $H(s)$ dello stato $s$ **appena lasciato** usando la stima dello stato raggiunto $s'$:
$$
H(s):=c(s,a,s')+H(s')
$$
- **"Optimism under uncertainty"**: le azioni **non ancora provate** in $s$ si assume che portino **immediatamente al goal** con il costo minimo possibile $h(s)$ ⟹ incoraggia l'agente a **esplorare** path nuovi e potenzialmente promettenti.

> [!important] Garanzia
> Un agente LRTA\* **trova sempre un goal** in qualunque ambiente **finito** e **safely explorable**.
> *(Oltre le slide, AIMA: a differenza di A\* non è completo per spazi infiniti; nel caso peggiore esplora un ambiente di $n$ stati in $O(n^2)$ passi.)*

### Pseudocodice ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=88|slide 83]])
```
function LRTA*-AGENT(s') returns un'azione
    inputs: s', un percept che identifica lo stato corrente
    persistent: result  // tabella indicizzata da stato e azione, inizialmente vuota
                H       // tabella di stime di costo indicizzata per stato, inizialmente vuota
                s, a    // stato e azione precedenti, inizialmente null

    if GOAL-TEST(s') then return stop
    if s' è un nuovo stato (non in H) then H[s'] ← h(s')
    if s non è null then
        result[s, a] ← s'
        H[s] ← min_{b ∈ ACTIONS(s)} LRTA*-COST(s, b, result[s, b], H)
    a ← un'azione b in ACTIONS(s') che minimizza LRTA*-COST(s', b, result[s', b], H)
    s ← s'
    return a

function LRTA*-COST(s, a, s', H) returns una stima di costo
    if s' non è definito then return h(s)      // optimism under uncertainty
    else return c(s, a, s') + H[s']
```

## Esempio: LRTA\* ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=89|slide 84]])
Cinque iterazioni su uno spazio **monodimensionale**: stati etichettati con l'$H(s)$ corrente, archi con step cost (tutti 1); lo stato ombreggiato è la posizione dell'agente; le stime aggiornate a ogni iterazione sono cerchiate.

| Iter. | $H$ degli stati (agente in **grassetto**) | Cosa succede |
|---|---|---|
| (a) | 8, 9, **2**, 2, 4, 3 | agente in un minimo locale ($H=2$). Vicini: sinistra $1+9=10$, destra $1+2=3$ → $H:=3$, va a **destra** |
| (b) | 8, 9, 3, **2**, 4, 3 | vicini: sinistra $1+3=4$, destra $1+4=5$ → $H:=4$, va a **sinistra** |
| (c) | 8, 9, **3**, 4, 4, 3 | vicini: $1+9=10$, $1+4=5$ → $H:=5$, va a **destra** |
| (d) | 8, 9, 5, **4**, 4, 3 | vicini: $1+5=6$, $1+4=5$ → $H:=5$, va a **destra** |
| (e) | 8, 9, 5, 5, **4**, 3 | ha "riempito" la buca e prosegue verso destra |

> [!tip] L'intuizione
> Il minimo locale è una **buca** nel paesaggio di $H$. Hill-climbing ci resterebbe per sempre. LRTA\* a ogni passaggio **alza** l'$H$ della buca (impara che era troppo ottimista) finché la buca è "riempita" e l'agente ne esce. È hill-climbing che **impara**.

## Riepilogo algoritmi online
| Algoritmo | Idea | Requisiti / limiti |
|---|---|---|
| **Online DFS** | DFS con mappa `result`, `untried`, backtracking fisico con `unbacktracked` | azioni reversibili; ogni link al più 2 volte; può fare lunghe passeggiate |
| **Online hill-climbing** | muove verso il vicino migliore | minimi locali, niente random restart |
| **Random walk** | azione casuale (preferendo le non provate) | completo su spazi finiti ma può essere esponenziale |
| **LRTA\*** | hill-climbing + $H(s)$ appresa, $H(s):=c(s,a,s')+H(s')$, ottimismo | completo su spazi finiti safely explorable |

## Autoverifica
> [!question]- Differenza tra online e offline search? Quando serve l'online?
> Offline calcola tutta la soluzione prima di agire; online alterna azione, osservazione e calcolo. Serve in ambienti dinamici/sconosciuti (esplorazione) ed è utile nei non deterministici.

> [!question]- Cosa conosce l'agente online? Cos'è il competitive ratio?
> Actions(s), c(s,a,s') solo dopo aver visto s', GoalTest, un'euristica ammissibile; non conosce Result. Competitive ratio = costo del path percorso / costo del path ottimo con spazio noto.

> [!question]- Perché i deadend sono inevitabili? Che ipotesi si fa?
> Adversary argument: un avversario costruisce lo spazio mentre l'agente esplora, mettendo un deadend dove va. Si assume lo spazio safely explorable.

> [!question]- Perché DFS e non A\* come base per l'online search?
> Online si può espandere solo il nodo in cui ci si trova; DFS espande in ordine locale, A\* salterebbe tra nodi lontani.

> [!question]- Descrivi l'Online DFS agent e le sue tabelle.
> result[s,a] (mappa), untried[s] (azioni da provare), unbacktracked[s] (predecessori per il backtracking fisico). Richiede azioni reversibili; ogni link visitato al più 2 volte.

> [!question]- Perché hill-climbing online non basta e cosa fa il random walk?
> Si blocca nei minimi locali e non può fare random restart. Random walk sceglie azioni a caso: completo su spazi finiti ma lentissimo (anche esponenziale).

> [!question]- Descrivi LRTA\*: regola di aggiornamento e "optimism under uncertainty".
> Mantiene H(s), inizialmente h(s); lasciando s aggiorna H(s) := c(s,a,s') + H(s') (il minimo sulle azioni); le azioni non provate valgono h(s). Trova il goal in ogni ambiente finito e safely explorable.
