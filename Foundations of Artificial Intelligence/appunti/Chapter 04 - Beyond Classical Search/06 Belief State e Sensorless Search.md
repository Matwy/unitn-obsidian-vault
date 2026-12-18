---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 06 – Belief State e Sensorless (Conformant) Search
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=47|slide 47]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=57|slide 57]] · [[00 Indice Chapter 04|↑ Indice]]

Ora rilassiamo l'ipotesi **1** (osservabilità). Le azioni possono essere deterministiche **o** non deterministiche. Serve la [[00a Prerequisiti Chapter 04#6. Il vacuum world (tabella degli 8 stati) ⚠️|tabella del vacuum world]] e un po' di [[00a Prerequisiti Chapter 04#3. Insiemistica che serve|insiemistica]].

## Partial observability e belief state ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=48|slide 48]])
> [!info] Partial observability
> I **percept non catturano l'intero stato**: non conosco il valore di tutte le variabili di stato ⟹ il percept corrisponde a un **insieme** di possibili stati fisici.

Se l'agente può trovarsi in uno fra più stati fisici, un'azione può portare a uno fra più esiti **anche se l'ambiente è deterministico** (es. `Right` da $\{1,3\}$ porta a $\{2,4\}$).

> [!info] Belief state
> **Belief state** = ciò che l'agente **crede** sui possibili stati fisici in cui può trovarsi, data la sequenza di azioni e percept finora.
> - è un **insieme di stati fisici**: l'agente è in **uno** di questi (ma non sa quale);
> - **contiene** lo stato fisico reale;
> - es. $\{1,2\}$: l'agente è in 1 **o** in 2;
> - se contiene **un solo** stato, l'agente **sa** in che stato è.

> [!danger] Esplosione
> Con $n$ stati fisici ci sono $2^n$ belief state possibili (→ [[00a Prerequisiti Chapter 04#3. Insiemistica che serve|perché]]).

In pratica si ragiona con (disgiunzioni di) **partial states** invece che con insiemi espliciti: un partial state assegna valori a un **sottoinsieme** delle variabili di stato. Es. ⟨?, ?, Clean⟩ = $\{3,4,7,8\}$.

## Search with No Observation ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=50|slide 50]])
*aka **sensorless search** o **conformant search***

> [!info] Idea
> L'agente cerca nello **spazio dei belief state** invece che in quello degli stati fisici.
> - Questo spazio è **fully observable**: l'agente conosce sempre il **proprio** belief state!
> - Le soluzioni sono sempre **sequenze di azioni** (nessun contingency plan), perché i percept sono **sempre vuoti** e quindi prevedibili.

> [!danger] Svantaggio principale
> $2^N$ stati candidati invece di $N$.

> [!tip] Perché ha senso
> Senza sensori "sembra" impossibile agire. Ma alcune azioni **riducono l'incertezza da sole**: se faccio `Right` sono **sicuramente** in B, qualunque fosse lo stato di partenza. Una sequenza ben scelta può **forzare** il mondo in uno stato goal senza mai guardarlo (per questo "conformant").

## Esempio: Sensorless Vacuum Cleaner ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=51|slide 51]])
L'aspirapolvere conosce la **geografia** del mondo ma **non** la propria posizione né la distribuzione dello sporco.

| Dopo | Belief state | Partial state |
|---|---|---|
| (inizio) | $\{1,2,3,4,5,6,7,8\}$ | ⟨?, ?, ?⟩ |
| `Right` | $\{2,4,6,8\}$ | ⟨B, ?, ?⟩ |
| `Right, Suck` | $\{4,8\}$ | ⟨B, ?, Clean⟩ |
| `Right, Suck, Left` | $\{3,7\}$ | ⟨A, ?, Clean⟩ |
| `Right, Suck, Left, Suck` | $\{7\}$ | ⟨A, Clean, Clean⟩ ✓ goal |

$$
\{1..8\}\xrightarrow{Right}\{2,4,6,8\}\xrightarrow{Suck}\{4,8\}\xrightarrow{Left}\{3,7\}\xrightarrow{Suck}\{7\}
$$

In pratica l'informazione sullo stato è resa **progressivamente meno parziale** dalle azioni.

## Remark: un partial state o una disgiunzione? ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=52|slide 52]])
- **Spesso** un belief state si rappresenta con **un solo** partial state: $\{1..8\}\xrightarrow{Right}\{2,4,6,8\}$ = ⟨?, ?, ?⟩ → ⟨B, ?, ?⟩.
- **A volte** serve una **disgiunzione** di partial state:
$$\{1..8\}\xrightarrow{Suck}\{4,5,7,8\}=\{5,7\}\cup\{4,8\}=\langle A,Clean,?\rangle\lor\langle B,?,Clean\rangle$$
("una stanza è stata pulita, ma non so quale").

## Formulazione del problema sui belief state ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=53|slide 53]])
Siano $\text{Actions}_P$, $\text{Result}_P$, $\text{GoalTest}_P$, $\text{StepCost}_P$ quelli del **sistema fisico $P$**.

| Componente | Definizione sensorless |
|---|---|
| **Belief states** | sottoinsiemi di stati fisici (tipicamente partial states). Se $P$ ha $N$ stati → fino a $2^N$ |
| **Initial state** | tipicamente l'**insieme di tutti** gli stati fisici di $P$ |
| **Actions** | $\text{Actions}(b)\overset{def}{=}\bigcup_{s\in b}\text{Actions}_P(s)$: considero **tutte** le azioni possibili in tutti gli stati possibili (ipotesi: le azioni **illegali non hanno effetto**) |
| **Transition model** (deterministico) | $b'=\text{Result}(b,a)\overset{def}{=}\{s'\mid s'=\text{Result}_P(s,a)\text{ e }s\in b\}$ |
| **Transition model** (non deterministico) | $b'=\text{Result}(b,a)\overset{def}{=}\{s'\mid s'\in\text{Result}_P(s,a)\text{ e }s\in b\}=\bigcup_{s\in b}\text{Result}_P(s,a)$ (attento al "$\in$" al posto di "$=$") |
| **Goal test** | $\text{GoalTest}(b)$ vale **sse** $\text{GoalTest}_P(s)$ vale $\forall s\in b$: **tutti** gli stati possibili devono essere goal |
| **Path cost** | $\text{StepCost}(a,b)\overset{def}{=}\text{StepCost}_P(a,s),\;\forall s\in b$ (ipotesi: il costo di un'azione è lo stesso in tutti gli stati) |

Il calcolo di $b'$ si chiama **Prediction**: $b'\overset{def}{=}\text{Predict}(b,a)$.

> [!warning] Perché $\bigcup$ nelle Actions?
> Se un'azione è legale in qualche stato di $b$ ma non in altri, la considero comunque: negli stati dove è illegale "non fa niente" (ipotesi). Un'alternativa più prudente sarebbe l'**intersezione** (solo azioni legali ovunque), ma le slide usano l'unione.

## Esempio di prediction ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=54|slide 54]])
$\text{Result}(\{1,3\},Right)$:

| | Calcolo | Partial state |
|---|---|---|
| **(a)** deterministico | $\{1,3\}\to\{2,4\}$ | ⟨A, Dirty, ?⟩ → ⟨B, Dirty, ?⟩ |
| **(b)** slippery (non det.) | $\{1,3\}\to\{1,2,3,4\}$ | ⟨A, Dirty, ?⟩ → ⟨?, Dirty, ?⟩ |

Nel caso (b): da 1 → $\{1,2\}$, da 3 → $\{3,4\}$, unione $\{1,2,3,4\}$.

## Lo spazio dei belief state ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=55|slide 55]])
La figura mostra lo spazio **raggiungibile** dei belief state per il sensorless vacuum (self-loop omessi): dal belief iniziale $\{1..8\}$ con L, R, S si generano pochi belief state.
*(AIMA: solo **12** belief state raggiungibili sui $2^8=256$ possibili.)*

```mermaid
graph LR
  I["{1..8}"] -->|R| R["{2,4,6,8}"]
  I -->|L| L["{1,3,5,7}"]
  I -->|S| S["{4,5,7,8}"]
  R -->|S| RS["{4,8}"]
  L -->|S| LS["{5,7}"]
  RS -->|L| RSL["{3,7}"]
  LS -->|R| LSR["{6,8}"]
  RSL -->|S| G1["{7} GOAL"]
  LSR -->|S| G2["{8} GOAL"]
  S -->|L| SL["{5,3,7}"]
  S -->|R| SR["{6,4,8}"]
```
*Parziale, ricostruita: bastano per vedere le due soluzioni simmetriche `[Right, Suck, Left, Suck]` e `[Left, Suck, Right, Suck]`.*

## Remarks e proprietà ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=56|slide 56]])
> [!note] Remarks
> 1. Se $b\subseteq b'$ allora $\text{Result}(b,a)\subseteq\text{Result}(b',a)$ ($b$ è **più informativo** di $b'$).
> 2. Se $a$ è **deterministica**, allora $\lvert\text{Result}(b,a)\rvert\le\lvert b\rvert$ (le azioni deterministiche **non aumentano** l'incertezza; possono ridurla quando stati diversi finiscono nello stesso).
> 3. L'agente può **raggiungere il goal prima** che $\text{GoalTest}(b)$ valga, ma **non lo sa** (lo sa solo quando **tutti** gli stati del belief state sono goal).

> [!important] Proprietà
> - Una sequenza di azioni è una **soluzione** per $b$ sse porta $b$ a un goal.
> - Se una sequenza è soluzione per $b$, allora è soluzione per **ogni** $b'\subseteq b$:
> $$\text{se } b\xrightarrow{a_1}\cdots\xrightarrow{a_k}g,\quad\text{allora } b'\xrightarrow{a_1}\cdots\xrightarrow{a_k}g'\subseteq g$$

**Allo spazio dei belief state si può applicare qualunque algoritmo di ricerca** (BFS, DFS, A\*, … del [[00 Indice FAI Chapter 03|Ch. 03]]). E le proprietà permettono potature forti:
- se è stata trovata una soluzione per $b$, **ogni $b'\subseteq b$ è risolvibile**;
- se un $b'\subseteq b$ è **già stato generato e scartato** (irrisolvibile), allora si può scartare qualunque path che raggiunge $b$ (se non riesco col caso "più facile" $b'$, non riesco con quello più incerto $b$).

⟹ **Migliora drasticamente l'efficienza.**

> [!example] Intuizione su "più piccolo = più facile"
> Sapere di essere in $\{1,3\}$ è più informativo che sapere di essere in $\{1,2,3,4\}$. Un piano che funziona **qualunque** sia lo stato in $\{1,2,3,4\}$ funziona in particolare quando lo stato è in $\{1,3\}$.

## Esercizi proposti ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=57|slide 57]])
1. **Sensorless vacuum** (goal: A e B puliti): con **graph BFS o DFS**, ordine di espansione {L, R, S}, trovare un piano valido o mostrare che non esiste; lo stesso con **tree BFS/DFS con loop detection**.
2. **Slippery** (versione sensorless): disegnare lo spazio dei belief state; poi come al punto 1.
3. **Erratic** (versione sensorless): come il 2.
4. Variante **difettosa** (`Suck` può riuscire o no): come il 2.

> [!tip] Suggerimento per il 1 (BFS, ordine L, R, S)
> Livello 1: $L\to\{1,3,5,7\}$, $R\to\{2,4,6,8\}$, $S\to\{4,5,7,8\}$. Livello 2 da $\{1,3,5,7\}$: $L$ = stesso (già visto), $R\to\{2,4,6,8\}$ (già visto), $S\to\{5,7\}$ … Si arriva a `[Left, Suck, Right, Suck]` → $\{8\}$ goal (4 azioni).
> Per la variante **difettosa** pensa se esiste **una sequenza** che garantisca la pulizia: `Suck` può fallire all'infinito, e senza sensori non puoi sapere quando riprovare.

## Autoverifica
> [!question]- Cos'è un belief state? Quanti ce ne sono?
> L'insieme degli stati fisici in cui l'agente può trovarsi dati azioni e percept passati; contiene lo stato reale. Fino a $2^N$.

> [!question]- Perché lo spazio dei belief state di un problema sensorless è fully observable? Che forma ha la soluzione?
> L'agente conosce sempre il proprio belief state; i percept sono sempre vuoti e prevedibili, quindi la soluzione è una sequenza di azioni.

> [!question]- Dai la formulazione del problema sui belief state (Actions, Result, GoalTest, StepCost).
> Actions = unione delle azioni degli stati; Result = insieme degli esiti di tutti gli stati (unione dei Result_P nel caso non deterministico); GoalTest vale se tutti gli stati sono goal; StepCost uguale per tutti gli stati.

> [!question]- Mostra una soluzione per il sensorless vacuum.
> `[Right, Suck, Left, Suck]`: $\{1..8\}\to\{2,4,6,8\}\to\{4,8\}\to\{3,7\}\to\{7\}$.

> [!question]- Quali proprietà dei belief state migliorano l'efficienza della ricerca?
> Se una sequenza risolve $b$ risolve ogni $b'\subseteq b$; se un sottoinsieme è già stato scartato posso scartare il soprainsieme.

> [!question]- Perché l'agente può raggiungere il goal senza saperlo?
> Il goal test sul belief state richiede che tutti gli stati siano goal; lo stato reale può già esserlo prima.
