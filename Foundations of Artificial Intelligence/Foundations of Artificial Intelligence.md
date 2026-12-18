---
date: 2026/09/11
tags:
Materia: "[[Foundations of Artificial Intelligence]]"
---
## Foundations of Artificial Intelligence
### Parziali
- novembre 5
- dicembre 21
- lab cartella drive https://drive.google.com/drive/folders/1NrASNmMTaJI1lG6UHCPYTqxHDNQY5oCt
### Slides
- https://disi.unitn.it/rseba/DIDATTICA/
- [[HANDOUTS-00-course-intro.pdf]]
- [[HANDOUTS-01-AI-intro.pdf]]
- [[HANDOUTS-02-IntelligentAgents.pdf]] → appunti: [[00 Indice Chapter 02]]
- [[HANDOUTS-03-search.pdf]] → appunti: [[00 Indice FAI Chapter 03]]
- [[HANDOUTS-04-beyond-classicalsearch.pdf]] → appunti: [[00 Indice Chapter 04]]
- [[HANDOUTS-05-CSPs.pdf]] → appunti: [[00 Indice Chapter 05]]
- [[HANDOUTS-06-AdversarialSearch.pdf]] → appunti: [[00 Indice Chapter 06]]
- [[HANDOUTS-07-logical-agents.pdf]]
- [[HANDOUTS-08-FOL.pdf]]
- [[HANDOUTS-09-FOL-inference.pdf]]
- [[HANDOUTS-10-KnowledgeRepresentation.pdf]]
- [[HANDOUTS-11-Planning.pdf]]
- Versioni con animazioni in `Slides/Originali/`
- Schema degli "oggetti" degli pseudocodici → [[Framework UML - Problem, Node, CSP, Game]]
- [[HANDOUTS-00-course-intro.pdf#page=10|00-course-intro, slide 10]]

# Lezione 2 
## Agents and Environments
- An **agent** is any entity that can be viewed as
	- **perceiving** its environment through **sensors**
	- **acting** upon that environment through **actuators**

### Percept and Percept sequences
- **percept**: the collection of agent's perceptual inputs at any given instant
- **percept sequence**: the complete history of everything the agent has ever perceived

#### Agent function and agent program
- An agent's behavior is described by the agent function $f: P* \to A$
	- **maps** any given percept sequence into an action
- internally the agent function for an artificial agent is implemented by an **agent program**


### Definition of a rational agent
- A rational agent, **for each possible percept sequence**, should **select an action that is expected to maximize its performance measure**, given the **evidence provided by the percept sequence and** whatever built-in knowledge the agent has.
> [!info]
> - Four ingredients
> - The **actions** that the agent can perform
> - The agent's **prior** **knowledge** of the environment
> - The agent's **percept** **sequence** of date 
> - The **performance** **measure** that defines the criterion of success

## Task Environments
- To design a rational agent we must specify its **task environment**
- Task environment described in terms of four elements (**PEAS**)
	- **P**erformance measure
	- **E**nvironment
	- **A**ctuators
	- **S**ensors

- Task environments can be categorized along **six** **dimensions**
#### Single-agent vs. multi-agent
- A task environment is **multi-agent** when it contains **other agents** who are also maximizing some performance measure that **depends on the current agent's action**
- Cases
	- **competitive**
	- **cooperative****
#### Fully observable vs. partially observable
- A task environment is **fully observable** iff the sensors detect the **complete state of the environment**
- it can be **effectively** **fully** **observable** iff the sensors detect **all aspects of the state of the environments that are relevant to the choice of action**
- can be **partially observable** when we have noisy or inaccurate sensors or some parts of the state is not accessible for sensors
- a task environment can even be **unobservable**
#### Deterministic vs. stochastic
- A task environment is **deterministic** iff its next state is completely determined by its current state and by the action of the agent
- If not so
	- **stochastic** if uncertainty about outcomes is **quantified** in terms of **probabilities**
	- **nondeterminisic** iff action are characterized by their possible outcomes, but no probabilities are attached to them
> partially observable appear to be stochastic
> multi-agent we ignore uncertainty that arises from other agents actions
#### Episodic vs. sequential
- In an **episodic** task environment
	- the agent experience is divided into **atomic episodes**
	- each episode receives a percept and then performs a single action
	- **episodes do not depend on the actions taken in previous episodes and do not influence future episodes**
- In **sequential** environment the current decision could affect future decisions
#### Static vs. Dynamic
- The task environment is **dynamic** iff it can change while the agent is choosing an action, **static** otherwise
- The t.e. **semidynamic** if the environment itself does not change with time, but the agent's performance score does
#### Discrete vs. continuous
- The **state of the environment** , the way **time** is handled, and agents **percept** and **actions** can be discrete or continuous

### Properties of the Agent's State of Knowledge
- if the environment is **known** then the outcomes for all actions are given
- if the environment is **unknown** then the agent will have to learn how it works

## Environment States
- **atomic**
- **factored**
- **structured**

#### Atomic Representations
- each state of the world is **indivisible**
- **very high level of abstraction**

#### Factored Representations
- Each state represented in terms of a **vector of attribute values**
- state: combination of attribute values
- can represent **uncertainty** (e.g. one attribute blank)

#### Structured Representations
- states represented in terms of **objects** and **relations** over them
- state: combination of attribute values
- can represent **uncertainty** (e.g. one attribute blank)
- **Lowest level of abstraction**

# Lezione 3
> Slides: [[HANDOUTS-03-search.pdf#page=4|03-search, slide 4–21]]
> Seguito (slide 22–110: tree/graph search, UCS, DLS/IDS, A*, euristiche) → [[03 Problem Solving as Search]]

## Problem Solving as Search
- **Idea**: formulare un problema come **ricerca in uno spazio di stati** (*state space*)
- L'agente riceve **cosa** deve ottenere (il goal), **non come** ottenerlo → deve **cercare** una soluzione

### Main Paradigm
| Fase | Cosa si definisce / fa |
|---|---|
| 1. **Goal formulation** | quali sono gli **stati di successo** (un insieme di stati o un test booleano) |
| 2. **Problem formulation** | **rappresentazione degli stati**, **azioni legali**, **funzione di transizione** |
| 3. **Search** | trovare una **soluzione** = **sequenza di azioni** |
| 4. **Execution** | eseguire le azioni della soluzione |

### Assunzioni sull'ambiente (valgono solo in questo capitolo)
| Proprietà | Conseguenza per l'agente |
|---|---|
| **Atomic** states | uno stato è un'entità indivisibile, senza struttura interna |
| **Fully observable** | l'agente conosce **sempre** lo stato corrente |
| **Discrete** | da ogni stato ci sono **finite** azioni possibili |
| **Known** | l'agente sa **quale stato si raggiunge** con ogni azione |
| **Deterministic** | ogni azione ha **un solo** risultato |

### Osservazioni
- Il **grafo degli stati non è dato esplicitamente**: gli stati successori vengono **generati on-the-fly** applicando le azioni allo stato corrente
- La ricerca avviene **dentro l'agente**: è una fase di **planning prima di agire**, non un'esplorazione del mondo reale
- La ricerca è in generale **computazionalmente costosa** (**NP-hard**)
- Usare conoscenza sul problema (**heuristic knowledge**) per guidarla → **informed / heuristic search**

## Formulazione di un problema
> [!info] Notazione
> - $s$ → uno **stato**
> - $a$ → un'**azione**
> - $s_0$ → lo **stato iniziale**
> - le funzioni in MAIUSCOLO (`ACTIONS`, `RESULT`) sono **funzioni del problema** che l'agente può calcolare

Un problema è definito da **5 componenti**:

### 1. Initial state
- $s_0$: lo stato da cui l'agente **parte**

### 2. Actions
$$\text{ACTIONS}(s) = \{a_1, a_2, \dots\}$$
- restituisce l'**insieme delle azioni applicabili** nello stato $s$
- per l'assunzione *discrete* questo insieme è **finito**

### 3. Transition model
$$\text{RESULT}(s, a) = s'$$
- restituisce lo **stato $s'$ ottenuto applicando l'azione $a$ nello stato $s$**
- è definita solo se $a \in \text{ACTIONS}(s)$
- $s'$ si chiama **successore** di $s$
- è una **funzione** (un solo risultato) per l'assunzione *deterministic*

### 4. Goal test
- funzione booleana che dice **se uno stato è un goal state**
- può essere:
	- **explicit** → elenco degli stati goal: $s \in \{g_1, g_2, \dots\}$
	- **implicit** → una **proprietà** che lo stato deve soddisfare (gli stati goal non sono elencati)

### 5. Path cost
- funzione che assegna a ogni **path** un **costo numerico $\geq 0$**
- in questo capitolo: **path cost = somma dei costi delle singole azioni** (*step cost*) lungo il path
$$\text{cost}(s_0 \xrightarrow{a_1} s_1 \xrightarrow{a_2} \dots \xrightarrow{a_n} s_n) = \sum_{i=1}^{n} c(s_{i-1}, a_i, s_i)$$
> [!note] $c(s, a, s')$ è la notazione del libro (AIMA) per lo **step cost**: costo di andare da $s$ a $s'$ con l'azione $a$

## State Space e Soluzioni
> [!info] Definizioni
> - **State space**: l'insieme di **tutti gli stati raggiungibili** da $s_0$ tramite sequenze di azioni
> 	- è definito **implicitamente** da: **initial state + ACTIONS + RESULT**
> - **State space graph**: grafo **diretto** in cui
> 	- **nodi** = stati (**ogni stato compare una sola volta**)
> 	- **archi** = azioni: arco $s \to s'$ se $\exists a \in \text{ACTIONS}(s)$ con $\text{RESULT}(s,a) = s'$
> - **Path**: sequenza di stati $s_0, s_1, \dots, s_n$ connessi da azioni
> - **Solution**: path dall'**initial state** a un **goal state**
> 	- equivalentemente: la **sequenza di azioni** $a_1, \dots, a_n$ che lo genera
> - **Optimal solution**: soluzione con il **path cost minimo** tra tutte le soluzioni

- Lo state space è di solito **troppo grande** per essere costruito o memorizzato per intero → per questo viene esplorato **generando i successori on-the-fly**

## Abstraction
- Una formulazione di problema è un **modello astratto** della realtà
- **Abstraction** = processo di **rimozione dei dettagli irrilevanti** da una rappresentazione
	- **abstract state** → corrisponde a **molti stati reali**
	- **abstract action** → corrisponde a una **combinazione complessa di azioni reali**

| Tipo | Definizione |
|---|---|
| **Valid** abstraction | ogni **soluzione astratta** può essere **espansa** in una soluzione nel mondo dettagliato |
| **Useful** abstraction | eseguire ogni azione della soluzione è **più semplice** che nel problema originale |

> [!tip] Obiettivo
> Togliere **più dettagli possibile** mantenendo l'astrazione **valida** e le azioni astratte **facili da eseguire**

## Riepilogo: cosa serve per definire un problema
> [!summary]
> Per le slide successive (esempi di problemi) il prof usa sempre questo schema:
> - **States** → come è rappresentato uno stato
> - **Initial State** → $s_0$
> - **Actions** → $\text{ACTIONS}(s)$
> - **Transition Model** → $\text{RESULT}(s,a)$
> - **Goal Test** → quando uno stato è goal
> - **Path Cost** → quanto costa un path
>
> Una stessa realtà può avere **formulazioni diverse** → la scelta della formulazione può cambiare **enormemente la dimensione dello state space**

