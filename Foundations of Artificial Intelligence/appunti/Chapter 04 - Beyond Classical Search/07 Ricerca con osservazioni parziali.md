---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 07 – Ricerca con osservazioni parziali
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=59|slide 59]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=70|slide 70]] · [[00 Indice Chapter 04|↑ Indice]]

Mettiamo insieme [[06 Belief State e Sensorless Search|belief state]] e [[05 Azioni non deterministiche e AND-OR Search|AND-OR search]]: l'agente ora **percepisce qualcosa**, ma non tutto.

## Percept e formulazione ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=59|slide 59]])
> [!info] `Percept(s)`
> Restituisce il percept ricevuto nello stato $s$.
> - Es. **local-sensing vacuum cleaner**: percepisce sporco/pulito **solo nella posizione corrente**: $\text{Percept}(1)=[A,Dirty]$.
> - Problemi **fully observable**: $\text{Percept}(s)=s,\;\forall s$.
> - Problemi **sensorless**: $\text{Percept}(s)=null,\;\forall s$.

**Osservazioni parziali**: molti stati possono produrre **lo stesso** percept. Es. $\text{Percept}(1)=\text{Percept}(3)=[A,Dirty]$ ⟹ un percept può corrispondere a **molti** stati candidati.

`Actions()`, `StepCost()`, `GoalTest()`: come nel caso sensorless.

> [!note] Sensing deterministico
> Se il sensing fosse non deterministico, una funzione $\text{Percepts}(s)$ restituirebbe un **insieme** di percept possibili. **D'ora in poi il sensing è deterministico.**

## Il processo Prediction – Observation – Update ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=60|slide 60]])
Il transition model sui belief state si calcola in **tre passi**:

| Passo | Cosa fa | Definizione |
|---|---|---|
| **1. Prediction** | come nel caso sensorless: belief state dopo l'azione $a$ | $\hat b=\text{Predict}(b,a)\overset{def}{=}\text{Result}^{(sensorless)}(b,a)$ |
| **2. Observation prediction** | quali percept **potrei** osservare in $\hat b$ | $\text{PossiblePercepts}(\hat b)\overset{def}{=}\{o\mid o=\text{Percept}(s)\text{ e }s\in\hat b\}$ |
| **3. Update** | per ogni percept $o$, il sottoinsieme di $\hat b$ compatibile con $o$ | $b_o=\text{Update}(\hat b,o)\overset{def}{=}\{s\mid s\in\hat b\text{ e }o=\text{Percept}(s)\}$ |

Quindi:
$$
\text{Result}(b,a)=\{\,b_o\mid b_o=\text{Update}(\text{Predict}(b,a),o)\;\text{e}\;o\in\text{PossiblePercepts}(\text{Predict}(b,a))\,\}
$$

> [!important] Punti chiave
> - $\text{Result}(b,a)$ è un **insieme di belief state** (uno per ogni percept possibile), **non la loro unione**!
> - Per ogni $o$: $b_o\subseteq\hat b$ ⟹ **il sensing riduce l'incertezza**.
> - (Con sensing deterministico) i $b_o$ sono tutti **disgiunti**: ogni $s$ appartiene al solo $b_o$ con $o=\text{Percept}(s)$.
> - ⟹ ogni percept possibile **partiziona** $\hat b$ in belief state più piccoli.
> - ⟹ è un **problema non deterministico sui belief state**: non posso prevedere **quale** percept arriverà.

```mermaid
graph LR
  B["b"] -->|"Predict(b,a)"| H["b̂"]
  H -->|"o₁"| B1["b_o₁"]
  H -->|"o₂"| B2["b_o₂"]
  H -->|"o₃"| B3["b_o₃"]
```

## Esempi ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=61|slide 61]] – [[HANDOUTS-04-beyond-classicalsearch.pdf#page=62|slide 62]])
### Deterministico: local-sensing vacuum cleaner
- $\hat b=\text{Predict}(\{1,3\},Right)=\{2,4\}$
- $\text{PossiblePercepts}(\hat b)=\{[B,Dirty],[B,Clean]\}$ (2 → B sporca, 4 → B pulita)
- $\text{Result}(\{1,3\},Right)=\{\{2\},\{4\}\}$

### Non deterministico: slippery local-sensing vacuum cleaner
- $\hat b=\text{Predict}(\{1,3\},Right)=\{1,2,3,4\}$
- $\text{PossiblePercepts}(\hat b)=\{[B,Dirty],[A,Dirty],[B,Clean]\}$
- $\text{Result}(\{1,3\},Right)=\{\{2\},\{1,3\},\{4\}\}$

> [!example] Come si calcola (slippery)
> | $s\in\hat b$ | $\text{Percept}(s)$ |
> |---|---|
> | 1 | [A, Dirty] |
> | 2 | [B, Dirty] |
> | 3 | [A, Dirty] |
> | 4 | [B, Clean] |
>
> Raggruppo per percept: [A, Dirty] → $\{1,3\}$ (sono scivolato, non so ancora se B è sporca), [B, Dirty] → $\{2\}$, [B, Clean] → $\{4\}$.

## Risolvere problemi parzialmente osservabili ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=63|slide 63]])
- Formulazione come **problema di ricerca non deterministico sui belief state** (il non determinismo nasce dai **diversi percept possibili**).
- ⟹ si applicano gli algoritmi di **AND-OR search** ([[05 Azioni non deterministiche e AND-OR Search|file 05]]): OR node = belief state, AND node = azione con un ramo **per percept**.
- ⟹ la soluzione è un **piano condizionale**.

> [!example] Soluzione per il percept iniziale [A, Dirty] (deterministico)
> $$[Suck,\;Right,\;\text{if } Bstate=\{6\}\text{ then } Suck\text{ else }[\;]]$$
> - Inizio: percept [A, Dirty] → $b=\{1,3\}$.
> - `Suck` → $\hat b=\{5,7\}$; percept sempre [A, Clean] → $\{5,7\}$.
> - `Right` → $\hat b=\{6,8\}$; percept [B, Dirty] → $\{6\}$, [B, Clean] → $\{8\}$ (goal).
> - Se $\{6\}$: `Suck` → $\{8\}$ goal.
>
> Primo livello dell'albero (figura): da $\{1,3\}$, `Suck` → [A, Clean] → $\{5,7\}$; `Right` → [B, Dirty] → $\{2\}$, [B, Clean] → $\{4\}$. *(Il secondo livello è lasciato per esercizio.)*

(Le [[HANDOUTS-04-beyond-classicalsearch.pdf#page=64|slide 64]]–[[HANDOUTS-04-beyond-classicalsearch.pdf#page=66|59]] ripetono le 54–56.)

## Esercizi proposti ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=67|slide 67]])
1. **Local-sensing vacuum** deterministico (goal: A e B puliti): con **graph AND-OR search**, ordine {L, R, S}, trovare un piano o mostrare che non esiste; per diversi belief state iniziali (es. ⟨?, ?, ?⟩, ⟨A, ?, ?⟩, ⟨A, Dirty, ?⟩, ⟨A, Clean, ?⟩, …).
2. Lo stesso con lo **slippery** local-sensing vacuum.
3. Lo stesso con la variante **difettosa** (`Suck` può non funzionare).

> [!tip] Differenza con la versione sensorless dell'esercizio difettoso
> Qui **vedo** se la stanza corrente è pulita: posso fare `while CurrentDirty do Suck` → soluzione **ciclica** (sotto l'assunzione che prima o poi `Suck` riesca). Senza sensori questo non era possibile.

## Un agente per ambienti parzialmente osservabili ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=68|slide 68]])
Molto simile al *simple problem-solving agent* del Ch. 03:
1. **formula** un problema (come belief-state search);
2. chiama un **algoritmo di ricerca** (un AND-OR-GRAPH search);
3. **esegue** la soluzione.

**Due differenze principali**:
- la soluzione è un **piano condizionale**, non una sequenza;
- nel passo (3) l'agente deve **mantenere il proprio belief state** mentre esegue azioni e riceve percept (aka **monitoring**, **filtering**, **state estimation**).

> [!info] State estimation
> Somiglia al processo prediction-observation-update ma è **più semplice**: il percept $o$ è **dato dall'ambiente** ⟹ non serve calcolare `PossiblePercepts`.
> $$b'=\text{Update}(\text{Predict}(b,a),o)$$

> [!warning] Remark: vincolo di tempo reale
> Il calcolo deve avvenire **alla velocità con cui arrivano i percept** ⟹ in applicazioni complesse si calcolano belief state **approssimati**.

## Esempio: Kindergarten Vacuum Cleaner ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=69|slide 69]])
- **Local sensing** ⟹ parzialmente osservabile.
- Qualunque stanza può **sporcarsi in qualsiasi momento**, a meno che l'agente non la stia pulendo in quel momento ⟹ **non deterministico**.

> [!example] Due passi di state estimation
> 1. $\text{Update}(\overbrace{\text{Predict}(\{1,3\},Suck)}^{\{5,7\}},[A,Clean])=\{5,7\}$
>    `Suck` in A pulisce A; B potrebbe essere o diventare sporca → $\{5,7\}$; percept [A, Clean] compatibile con entrambi.
> 2. $\text{Update}(\overbrace{\text{Predict}(\{5,7\},Right)}^{\{2,4,6,8\}},[B,Dirty])=\{2,6\}$
>    `Right` porta in B; nel frattempo A può sporcarsi → $\{2,4,6,8\}$; il percept [B, Dirty] tiene solo $\{2,6\}$.

## Esempio: localizzazione di un robot ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=70|slide 70]])
- Il robot **conosce la mappa** e **sente i muri** nelle quattro direzioni (N, E, S, W).
- **Localizzazione rotta**: non sa dove si trova.
- **Navigazione rotta**: non sa in che direzione si sta muovendo ⟹ `Move` è **non deterministico**.
- **Goal**: localizzarsi (sapere dove si trova).

Partenza: $b$ = {tutte le posizioni}, primo percept $o$ = NSW (muri a Nord, Sud, Ovest).
1. $b_o=\text{Update}(b,NSW)$ = figura **(a)**: solo le poche celle con muri esattamente a N, S, W.
2. $b_o=\text{Update}(\text{Predict}(\text{Update}(b,NSW),Move),NS)$ = figura **(b)**: dopo un `Move` e il percept NS resta **una sola** cella possibile → il robot **sa dove si trova**.

> [!tip] Il messaggio
> Anche con sensori poveri e movimento incerto, **alternare predict e update** riduce rapidamente il belief state: è l'idea alla base della localizzazione dei robot reali (filtri probabilistici, più avanti nel corso).

## Autoverifica
> [!question]- Descrivi i tre passi prediction – observation prediction – update.
> Predict: $\hat b$ = esiti dell'azione da tutti gli stati di $b$. PossiblePercepts: percept osservabili negli stati di $\hat b$. Update: per ogni percept $o$, $b_o$ = stati di $\hat b$ che producono $o$.

> [!question]- Perché Result(b,a) è un insieme di belief state e non un belief state?
> Perché non so quale percept riceverò: ogni percept dà un belief state diverso; non li unisco perché dopo aver percepito saprò in quale sono.

> [!question]- Perché i $b_o$ sono disgiunti? Cosa implica?
> Con sensing deterministico ogni stato produce un solo percept; i percept partizionano $\hat b$ e il sensing riduce l'incertezza.

> [!question]- Calcola Result({1,3}, Right) nel caso deterministico e slippery.
> Deterministico: $\{\{2\},\{4\}\}$. Slippery: $\{\{2\},\{1,3\},\{4\}\}$.

> [!question]- Come si risolve un problema parzialmente osservabile? Che forma ha la soluzione?
> Come problema non deterministico sui belief state con AND-OR search; la soluzione è un piano condizionale.

> [!question]- Cosa fa in più un agente in ambiente parzialmente osservabile durante l'esecuzione?
> Mantiene il belief state (state estimation): $b'=\text{Update}(\text{Predict}(b,a),o)$, con $o$ dato dall'ambiente; se serve, approssimato.
