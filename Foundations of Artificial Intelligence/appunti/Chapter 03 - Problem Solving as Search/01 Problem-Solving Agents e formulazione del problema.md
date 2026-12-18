---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter03
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 01 – Problem-Solving Agents e formulazione del problema
Slide: [[HANDOUTS-03-search.pdf#page=4|slide 4]] → [[HANDOUTS-03-search.pdf#page=16|slide 12]] · [[00 Indice FAI Chapter 03|↑ Indice]]

## Problem Solving as Search ([[HANDOUTS-03-search.pdf#page=4|slide 4]])
- Uno degli approcci dominanti al problem solving in AI: **formulare un problema come ricerca in uno spazio di stati** (*state space*).
- L'agente riceve **cosa** deve ottenere (il goal), **non come** ottenerlo → deve **cercare** una soluzione.

### Main Paradigm
| Fase | Cosa si definisce / fa |
|---|---|
| 1. **Goal formulation** | quali sono gli **stati di successo** (un insieme di stati o una funzione di test booleana) |
| 2. **Problem formulation** | **rappresentazione degli stati**, **azioni legali**, **funzione di transizione** |
| 3. **Search** | trovare una **soluzione** tramite un processo di ricerca; soluzione = **sequenza di azioni** |
| 4. **Execution** | data la soluzione, eseguire le azioni |

## Esempio guida: viaggio in Romania ([[HANDOUTS-03-search.pdf#page=5|slide 5]], [[HANDOUTS-03-search.pdf#page=6|slide 6]])
- **Descrizione informale**: in vacanza in Romania, ora ad **Arad**; il volo parte domani da **Bucharest**.
- **Goal**: (essere a) Bucharest.
- **Problema**: stati = città; azioni = guidare tra città adiacenti; stato iniziale = Arad.
- **Soluzione**: sequenza di città da Arad a Bucharest, es. `Arad, Sibiu, Fagaras, Bucharest` → si trova esplorando un **search tree/graph**.

> [!note] Nessuna euristica
> Qui si assume che l'agente **non** abbia conoscenza euristica sul viaggiare in Romania. Le euristiche (es. distanza in linea d'aria) arrivano in [[09 Informed Search e Greedy Best-First]].

La mappa ([[HANDOUTS-03-search.pdf#page=6|slide 6]]) è l'esempio che ritorna in tutto il capitolo: 20 città, archi pesati con i km. Distanze utili da ricordare:

| Arco | km | Arco | km |
|---|---|---|---|
| Arad–Zerind | 75 | Sibiu–Fagaras | 99 |
| Arad–Sibiu | 140 | Sibiu–Rimnicu Vilcea | 80 |
| Arad–Timisoara | 118 | Rimnicu Vilcea–Pitesti | 97 |
| Zerind–Oradea | 71 | Fagaras–Bucharest | 211 |
| Oradea–Sibiu | 151 | Pitesti–Bucharest | 101 |

Path ottimo Arad → Bucharest: `Arad, Sibiu, Rimnicu Vilcea, Pitesti, Bucharest` con costo $140+80+97+101=418$ (contro $140+99+211=450$ via Fagaras).

## Assunzioni sull'ambiente (valgono solo in questo capitolo) ([[HANDOUTS-03-search.pdf#page=7|slide 7]])
| Proprietà | Conseguenza per l'agente | Esempio Romania |
|---|---|---|
| **Atomic** states | uno stato è un'entità indivisibile, senza struttura interna | `Arad`, `Sibiu`, … (abbreviazione di `In(Arad)`) |
| **Fully observable** | l'agente conosce **sempre** lo stato corrente | città e strade hanno i cartelli |
| **Discrete** | da ogni stato ci sono **finite** azioni possibili | da Arad: Sibiu, Zerind o Timisoara |
| **Known** | l'agente sa **quale stato si raggiunge** con ogni azione | l'agente ha la mappa |
| **Deterministic** | ogni azione ha **un solo** risultato | "vai a Sibiu" ⟹ il passo dopo sei a Sibiu |

→ ripasso in [[00a Prerequisiti FAI Chapter 03#5. Proprietà dell'ambiente (dal Chapter 02)|prerequisiti]].

## Osservazioni ([[HANDOUTS-03-search.pdf#page=8|slide 8]])
> [!warning] Il grafo degli stati **non è dato**
> Nei problemi pratici **non abbiamo** lo state graph esplicito: gli stati successori vengono **calcolati on-the-fly** applicando le azioni allo stato corrente.

- La ricerca avviene **dentro l'agente**: è una fase di **planning prima di agire**, diversa dal "cercare nel mondo reale".
- All'agente viene data una **descrizione di cosa ottenere**, non un algoritmo per ottenerlo ⟹ l'unica possibilità è **cercare** una soluzione.
- La ricerca può essere computazionalmente **molto costosa** (**NP-hard**).
- Può essere guidata con vantaggio da conoscenza sul problema (**heuristic knowledge**) ⟹ **informed / heuristic search**.

## Formulazione di un problema: le 5 componenti ([[HANDOUTS-03-search.pdf#page=9|slide 9]])
> [!info] Notazione
> - $s$ → uno **stato**; $a$ → un'**azione**; $s_0$ → lo **stato iniziale**
> - le funzioni in MAIUSCOLO (`ACTIONS`, `RESULT`) sono **funzioni del problema** che l'agente sa calcolare

### 1. Initial state
$s_0$: lo stato da cui l'agente **parte**. Es. `In(Arad)`.

### 2. Actions
$$\text{ACTIONS}(s)=\{a_1,a_2,\dots\}$$
- insieme delle azioni **applicabili** nello stato $s$ (finito, per l'assunzione *discrete*)
- es. se $s$ è `In(Arad)`: $\{\text{Go(Sibiu)},\text{Go(Timisoara)},\text{Go(Zerind)}\}$

### 3. Transition model
$$\text{RESULT}(s,a)=s'$$
- lo stato $s'$ ottenuto applicando $a$ in $s$; $s'$ è un **successore** di $s$
- definita solo se $a\in\text{ACTIONS}(s)$; è una **funzione** (un solo risultato) per l'assunzione *deterministic*
- es. $\text{RESULT}(\text{In(Arad)},\text{Go(Zerind)})=\text{In(Zerind)}$

### 4. Goal test
Funzione booleana che dice **se uno stato è goal**:
- **explicit** → elenco degli stati goal, es. $\{\text{In(Bucharest)}\}$
- **implicit** → una **proprietà** che lo stato deve soddisfare, es. $\text{CHECKMATE}(x)$ negli scacchi (gli stati goal non sono elencati)

### 5. Path cost
Funzione che assegna a ogni **path** un costo numerico $\ge0$. In questo capitolo è la **somma degli step cost**:
$$\text{cost}(s_0\xrightarrow{a_1}s_1\xrightarrow{a_2}\dots\xrightarrow{a_n}s_n)=\sum_{i=1}^{n}c(s_{i-1},a_i,s_i)$$
> [!note] $c(s,a,s')$ è la notazione AIMA per lo **step cost**: costo di andare da $s$ a $s'$ con l'azione $a$.

## State space, path e soluzioni ([[HANDOUTS-03-search.pdf#page=10|slide 10]])
> [!info] Definizioni
> - **State space**: insieme di tutti gli stati raggiungibili da $s_0$; è definito **implicitamente** da **initial state + ACTIONS + RESULT**.
> - Lo state space forma implicitamente un **grafo diretto** (es. la mappa della Romania):
> 	- **nodi** = stati (**ogni stato compare una sola volta**)
> 	- **archi** = azioni: $s\to s'$ se $\exists a\in\text{ACTIONS}(s)$ con $\text{RESULT}(s,a)=s'$
> - **Path**: sequenza di stati connessi da azioni.
> - **Solution**: path dall'**initial state** a un **goal state** (equivalentemente: la sequenza di azioni che lo genera).
> - **Optimal solution**: soluzione con **path cost minimo**.

- Lo state space è tipicamente **troppo grande** per essere costruito esplicitamente e memorizzato per intero (es. $>10^{100}$ stati per gli scacchi) → si esplora **generando i successori on-the-fly**.

## Esempio: path finding per un Delivery Robot ([[HANDOUTS-03-search.pdf#page=11|slide 11]])
Task: muovere un robot dalla stanza `o103` alla stanza `r123` in un edificio (grafo pesato di stanze e corridoi: `o103, ts, mail, b1…b4, c1…c3, o109, o111, o119, o123, o125, r123, storage`).
- **States**: le posizioni (nodi del grafo)
- **Initial state**: `o103`; **Goal state**: `r123`
- **State graph**: archi pesati con le distanze
- **Optimal solution** (in rosso nella slide): `o103 → o109 → o119 → o123 → r123`, costo $12+16+9+4=41$

## Abstraction ([[HANDOUTS-03-search.pdf#page=16|slide 12]])
- Le formulazioni di problema sono **modelli** della realtà (descrizioni astratte): il mondo reale è assurdamente complesso ⟹ lo state space va **astratto**.
- Si tolgono i dettagli **irrilevanti** per il problema (es. posizione esatta, "gira il volante di 20 gradi a sinistra", …).
- **Abstraction** = processo di **rimozione dei dettagli** da una rappresentazione:
	- **abstract state** → rappresenta **molti stati reali**
	- **abstract action** → rappresenta una **combinazione complessa di azioni reali**

| Tipo | Definizione |
|---|---|
| **Valid** abstraction | ogni **soluzione astratta** può essere **espansa** in una soluzione nel mondo dettagliato |
| **Useful** abstraction | eseguire ciascuna azione della soluzione è **più semplice** che nel problema originale |

> [!tip] Obiettivo
> Togliere **più dettagli possibile** mantenendo l'astrazione **valida** e le azioni astratte **facili da eseguire**.

> [!example] Romania
> Lo stato astratto `In(Arad)` riassume infinite configurazioni reali (dove parcheggi, quanta benzina hai, che tempo fa…). L'azione astratta `Go(Sibiu)` riassume migliaia di azioni reali (sterzare, frenare, …). È **valida** perché ogni path astratto si può realmente guidare; è **utile** perché "guidare da Arad a Sibiu" è un compito che l'agente sa eseguire senza ulteriore ricerca.

## Riepilogo: lo schema usato negli esempi
> [!summary]
> Per gli esempi del prossimo file il prof usa sempre questo schema:
> **States** · **Initial State** · **Actions** · **Transition Model** · **Goal Test** · **Path Cost**
>
> Una stessa realtà può avere **formulazioni diverse** → la scelta della formulazione può cambiare **enormemente la dimensione dello state space** (vedi le 8 regine in [[02 Esempi di problemi]]).

## Autoverifica
> [!question]- Quali sono le 4 fasi del paradigma di problem solving as search?
> Goal formulation, problem formulation, search, execution.

> [!question]- Elenca le 5 componenti di un problema ben definito.
> Initial state, ACTIONS(s), transition model RESULT(s,a), goal test (explicit/implicit), path cost (somma degli step cost $\ge0$).

> [!question]- Quali assunzioni sull'ambiente valgono in questo capitolo?
> Stati atomici; ambiente fully observable, discrete, known, deterministic.

> [!question]- Cos'è lo state space e come è definito? Perché non lo si costruisce esplicitamente?
> L'insieme degli stati raggiungibili da $s_0$, definito implicitamente da initial state + ACTIONS + RESULT; forma un grafo diretto. È di solito troppo grande (scacchi: $>10^{100}$) → i successori si generano on-the-fly.

> [!question]- Differenza tra soluzione e soluzione ottima?
> Soluzione: qualunque path da $s_0$ a un goal. Ottima: quella con path cost minimo.

> [!question]- Cosa rende un'astrazione valida? E utile?
> Valida: ogni soluzione astratta si può espandere in una soluzione dettagliata. Utile: le azioni astratte sono più facili da eseguire che nel problema originale.

> [!question]- Explicit vs implicit goal test: esempio?
> Explicit: $\{\text{In(Bucharest)}\}$. Implicit: $\text{CHECKMATE}(x)$.
