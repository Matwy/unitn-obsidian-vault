---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 05 – Azioni non deterministiche e AND-OR Search
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=35|slide 35]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=45|slide 45]] · [[00 Indice Chapter 04|↑ Indice]]

Ora rilassiamo l'ipotesi **2** (determinismo). Tieni sotto mano la [[00a Prerequisiti Chapter 04#6. Il vacuum world (tabella degli 8 stati) ⚠️|tabella degli 8 stati del vacuum world]].

## Perché servono i percept ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=36|slide 36]])
Ipotesi finora (Ch. 2 e 3):
- ambiente **deterministico**;
- ambiente **fully observable**;
- l'agente **conosce gli effetti** di ogni azione.

⟹ L'agente **non ha bisogno di percezione**: può calcolare quale stato risulta da qualunque sequenza di azioni e sa sempre in che stato si trova.

Se **una** di queste ipotesi cade, i **percept diventano utili**:
- i percept futuri **non si possono determinare in anticipo**;
- le azioni future dell'agente **dipenderanno** dai percept futuri.

> [!important] La soluzione cambia natura
> Non più una **sequenza**, ma un **contingency plan** (aka *conditional plan*, *strategy*): specifica le azioni **in funzione dei percept ricevuti**.

Si analizza prima il caso degli ambienti **non deterministici**.

## Esempio: l'Erratic Vacuum Cleaner ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=37|slide 37]])
- Azioni: `Left`, `Right`, `Suck`. Goal: A e B puliti (stati **7, 8**).
- Se l'ambiente è osservabile, deterministico e noto ⟹ risolvibile con gli algoritmi del Ch. 03. Es. da 1: `[Suck, Right, Suck]` porta a 8 passando per $[1,5,6,8]$.

**Versione non deterministica (erratic)**, cambia solo `Suck`:
- su una stanza **sporca**: la pulisce, e **a volte** pulisce anche l'altra. Es. $1\xrightarrow{Suck}\{5,7\}$;
- su una stanza **pulita**: **a volte** deposita sporco sul tappeto. Es. $5\xrightarrow{Suck}\{1,5\}$.

## Transition model generalizzato ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=38|slide 38]])
> [!info] `RESULTS(s, a)`
> Restituisce l'**insieme** dei possibili stati esito (nota la **S** finale: plurale).
> Es. $\text{RESULTS}(1,Suck)=\{5,7\}$, $\text{RESULTS}(5,Suck)=\{1,5\}$.

Una **soluzione** è un contingency plan: contiene **condizioni annidate** sui percept futuri (if-then-else, case-switch, …).

> [!example] Piano da 1
> ```
> [Suck, if State = 5 then [Right, Suck] else [ ]]
> ```
> Dopo `Suck` sono in 5 o 7. Se in 7 ho finito; se in 5 vado a destra (6) e aspiro (8). Verifica: 6 è sporca, quindi `Suck` in 6 → 8 (o 8 e A resta pulita). ✓

- I piani possono causare **loop** (vedi sotto).

> [!note] Remark: variabili di stato
> In pratica non si ragiona su stati numerati ma sui **valori delle variabili di stato**:
> ```
> [Suck; if B.Dirty then [Right, Suck] else [ ]]
> ```

## AND-OR search trees ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=39|slide 39]])
| | Deterministico | Non deterministico |
|---|---|---|
| Su cosa ramifico | sulle **scelte dell'agente** | sulle scelte dell'agente **e** sugli **esiti** di ogni azione |
| Nodi | **OR nodes** (= stati) | OR nodes (stati) **+ AND nodes** (= azioni) |
| Albero | OR search tree | **AND-OR search tree** |

- **OR node** (stato): basta **una** azione che funzioni → "scelgo io".
- **AND node** (azione): l'agente deve gestire **tutti** gli esiti → "sceglie l'ambiente".
- Le **foglie** sono OR node di tipo **goal**, **dead-end** o **loop**.

> [!important] Soluzione di un problema AND-OR
> È un **sottoalbero** tale che:
> 1. ha un **goal** in **ogni foglia**;
> 2. specifica **una** azione in ciascuno dei suoi **OR node**;
> 3. include **tutti** i rami-esito in ciascuno dei suoi **AND node**.

Un OR tree è un AND-OR tree con **un solo esito** per ogni AND node (= determinismo). Quindi AND-OR **generalizza** la ricerca classica.

> [!tip] Analogia con la logica
> OR node = "esiste un'azione tale che…" ($\exists$). AND node = "per ogni esito…" ($\forall$). Come in un gioco contro l'ambiente: io scelgo le mosse, l'ambiente sceglie gli esiti nel modo peggiore per me.

## Esempio: albero dell'erratic vacuum cleaner ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=40|slide 40]])
Problema: Init = 1, Goal = {7, 8}. Soluzione (archi in grassetto nella figura): `[Suck, if State = 5 then [Right, Suck] else [ ]]`.

```mermaid
graph TD
  S1((1)) -->|Suck| A1{AND}
  S1 -->|Right| A2{AND}
  A1 --> S7["7 GOAL"]
  A1 --> S5((5))
  S5 -->|Suck| A3{AND}
  A3 --> L5["5 LOOP"]
  A3 --> L1["1 LOOP"]
  S5 -->|Right| A4{AND}
  A4 --> S6((6))
  S6 -->|Suck| A5{AND}
  A5 --> S8["8 GOAL"]
  S6 -->|Left| A6{AND}
  A6 --> L5b["5 LOOP"]
  A2 --> S2((2))
```
*Parziale: dal ramo `Right` in 1 si arriva a 2, dove si prosegue (Left → 1 LOOP, Suck → {4, 8}…). Cerchi = OR node (stati), rombi = AND node (azioni).*

## L'algoritmo: AND-OR search ricorsiva depth-first ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=41|slide 41]])
```
function AND-OR-SEARCH(problem) returns un piano condizionale, o failure
    return OR-SEARCH(problem, problem.INITIAL, [])

function OR-SEARCH(problem, state, path) returns un piano condizionale, o failure
    if problem.IS-GOAL(state) then return il piano vuoto
    if IS-CYCLE(state, path) then return failure
    for each action in problem.ACTIONS(state) do
        plan ← AND-SEARCH(problem, RESULTS(state, action), [state] + path)
        if plan ≠ failure then return [action] + plan
    return failure

function AND-SEARCH(problem, states, path) returns un piano condizionale, o failure
    for each s_i in states do
        plan_i ← OR-SEARCH(problem, s_i, path)
        if plan_i = failure then return failure
    return [if s_1 then plan_1 else if s_2 then plan_2 else ... if s_{n-1} then plan_{n-1} else plan_n]
```
- **OR-SEARCH** = "trova **un'**azione che funzioni" (ritorna al primo successo).
- **AND-SEARCH** = "trova un piano per **ogni** esito" (fallisce al primo fallimento).
- Nota: gli if-then-else annidati si possono riscrivere come **case-switch**.

> [!example] Traccia da 1 (erratic vacuum, azioni nell'ordine Suck, Right, Left)
> 1. `OR(1, [])`: 1 non è goal. Provo `Suck` → `AND({5,7}, [1])`.
> 2. `OR(5, [1])`: provo `Suck` → `AND({1,5}, [5,1])` → `OR(1, …)`: 1 è nel path → **failure** → l'AND fallisce.
>    Provo `Right` → `AND({6}, [5,1])` → `OR(6, [5,1])`: provo `Suck` → `AND({8}, …)` → `OR(8)`: **goal** → piano vuoto. Quindi `OR(6)` = `[Suck]`; `OR(5)` = `[Right, Suck]`.
> 3. `OR(7, [1])`: **goal** → piano vuoto.
> 4. `AND({5,7})` = `[if 5 then [Right, Suck] else []]` → `OR(1)` = `[Suck, if State=5 then [Right, Suck] else []]` ✓

## Cicli e proprietà ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=42|slide 42]])
- **Cicli**: se lo stato corrente **compare già nel path** → **failure** (loop detection come nella DFS ordinaria).
	- **Non** significa "nessuna soluzione"!
	- Significa: "se esiste una soluzione **non ciclica**, deve essere raggiungibile dall'**incarnazione precedente** dello stato corrente" ⟹ la nuova incarnazione si può **scartare**.
- ⟹ **Completo** (se lo spazio degli stati è **finito**): ogni path deve raggiungere un goal, un dead-end o uno stato di loop.
- Si può aggiungere una struttura **"explored"** per evitare rami ridondanti (**graph-based** search).
- È implicitamente **depth-first**, ma si può esplorare anche in **breadth-first** o **best-first**: esiste ad es. una variante di **A\*** per AND-OR search (vedi AIMA).

## Soluzioni cicliche ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=43|slide 43]])
Alcuni problemi **non hanno soluzioni acicliche**. Un **cyclic plan** è considerato una **cyclic solution** se:
1. **ogni foglia è un goal** (gli stati di loop non contano come foglie), e
2. **una foglia è raggiungibile da ogni punto** del piano.

Si esprime con:
- **label** e **goto all'indietro** alle label;
- sintassi di **loop** (es. `while-do`).

⟹ Eseguire una soluzione ciclica **alla fine raggiunge un goal**, **purché ogni esito di un'azione non deterministica prima o poi si verifichi**.

> [!question] L'assunzione è ragionevole?
> **Sì**, purché si distingua:
> $$\langle\text{nondeterministic, observable}\rangle\neq\langle\text{deterministic, partially-observable}\rangle$$
> Es.: "il dispositivo **a volte non funziona**" (non deterministico: riprovando prima o poi funziona) ≠ "il dispositivo è **rotto** ma non lo so" (deterministico ma parzialmente osservabile: riprovare all'infinito non serve).

## Esempio: Slippery Vacuum Cleaner ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=44|slide 44]])
Le azioni di **movimento** possono fallire: es. $\text{RESULTS}(1,Right)=\{1,2\}$.
⟹ serve una **soluzione ciclica** (da 1):
- con **label**: `[Suck, L1: Right, if State = 5 then L1 else Suck]`
- con **cicli**: `[Suck, while State = 5 do Right, Suck]`

> [!example] Lettura
> `Suck` in 1 → 5 (qui `Suck` è deterministico). Provo `Right`: se scivolo resto in 5 e **riprovo**; appena arrivo in 6 faccio `Suck` → 8. Nessun piano **aciclico** garantisce il successo, perché `Right` potrebbe fallire un numero arbitrario di volte.

## Esercizi proposti ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=45|slide 45]])
1. Slippery vacuum cleaner, iniziale ⟨B, Dirty, Clean⟩ (stato 4), goal ⟨A, Clean, Clean⟩ (stato 7): con AND-OR search trovare un piano; disegnare il (sotto)albero AND-OR; tracciare **esplicitamente** tutte le chiamate ricorsive di AND-OR-SEARCH, OR-SEARCH, AND-SEARCH e i (sotto)piani restituiti.
2. Lo stesso con una variante **difettosa** del vacuum cleaner base, dove `Suck` può riuscire o no a pulire la stanza corrente.
3. Lo stesso con altre coppie iniziale/goal.

> [!tip] Traccia dell'esercizio 1 (da verificare a mano)
> Da 4 (in B, A sporca): `Left` → {4, 3} (può scivolare). Se 4: loop → serve ciclo. Se 3: `Suck` → 7 goal.
> Piano ciclico: `[L1: Left, if State = 4 then L1 else Suck]` ovvero `[while State = 4 do Left, Suck]`.

## Autoverifica
> [!question]- Cosa cambia nel transition model con azioni non deterministiche?
> `RESULTS(s,a)` restituisce un insieme di stati possibili; la soluzione diventa un contingency plan.

> [!question]- Cosa sono OR node e AND node? Cos'è una soluzione di un AND-OR tree?
> OR = stati (l'agente sceglie un'azione), AND = azioni (vanno gestiti tutti gli esiti). Soluzione: sottoalbero con goal in ogni foglia, un'azione per OR node, tutti gli esiti per AND node.

> [!question]- Come gestisce i cicli l'AND-OR search? Perché è corretto restituire failure?
> Se lo stato è già nel path ritorna failure; se esiste una soluzione aciclica è raggiungibile dall'occorrenza precedente dello stato. Completo per spazi finiti.

> [!question]- Quando un piano ciclico è una soluzione? Che assunzione serve?
> Ogni foglia è un goal e da ogni punto è raggiungibile una foglia; serve che ogni esito non deterministico prima o poi si verifichi.

> [!question]- Differenza tra "non deterministico e osservabile" e "deterministico e parzialmente osservabile"?
> Nel primo riprovare prima o poi funziona (il dispositivo a volte non va); nel secondo lo stato nascosto è fisso (il dispositivo è rotto) e riprovare non serve.

> [!question]- Scrivi il piano per l'erratic vacuum da 1 e il piano ciclico per lo slippery da 1.
> Erratic: `[Suck, if State=5 then [Right, Suck] else []]`. Slippery: `[Suck, while State=5 do Right, Suck]`.
