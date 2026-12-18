---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 04 – Backtracking search e euristiche
Slide: [[HANDOUTS-05-CSPs.pdf#page=48|slide 36]] → [[HANDOUTS-05-CSPs.pdf#page=54|slide 42]] · [[00 Indice Chapter 05|↑ Indice]]

## Backtracking search ([[HANDOUTS-05-CSPs.pdf#page=48|slide 36]])
Algoritmo **uninformed di base** per i CSP. Due idee:

> [!info] Idea 1 – una variabile alla volta
> Gli assegnamenti sono **commutativi**: $\{WA=red,NT=green\}$ = $\{NT=green,WA=red\}$ ⟹ si **fissa un ordinamento** delle variabili e a ogni passo si considera **una sola variabile**. Si ragiona su **assegnamenti parziali**.

> [!info] Idea 2 – controllo incrementale dei vincoli
> Si controllano i vincoli **man mano**: si scelgono solo valori **non in conflitto** con gli assegnamenti precedenti ⟹ **incremental goal test**. Permette di accorgersi subito che un assegnamento parziale viola un vincolo ⟹ **pruning**.

**Backtracking search = DFS + queste due migliorie.**

> [!tip] Perché la commutatività conta
> Senza ordinamento fisso, a profondità $\ell$ il fattore di diramazione sarebbe $(n-\ell)d$ e le foglie $n!\,d^n$. Fissando la variabile per livello il branching è solo $d$ e le foglie sono $d^n$ (AIMA). Ogni ordine dello stesso assegnamento porta allo stesso stato, quindi non ha senso esplorarli tutti.

### Esempio: albero di ricerca per la mappa ([[HANDOUTS-05-CSPs.pdf#page=49|slide 37]])
Si parte da assegnamento vuoto; si sceglie $WA$ (3 rami: red/green/blue); poi $NT$ (non può essere uguale a $WA$); poi $Q$ … Se un ramo porta a un dominio **senza valori legali** si torna indietro.

### Algoritmo ([[HANDOUTS-05-CSPs.pdf#page=50|slide 38]])
```
function BACKTRACKING-SEARCH(csp) returns soluzione o failure
    return BACKTRACK(csp, { })

function BACKTRACK(csp, assignment) returns soluzione o failure
    if assignment è completo then return assignment
    var ← SELECT-UNASSIGNED-VARIABLE(csp, assignment)
    for each value in ORDER-DOMAIN-VALUES(csp, var, assignment) do
        if value è consistente con assignment then
            aggiungi {var = value} a assignment
            inferences ← INFERENCE(csp, var, assignment)
            if inferences ≠ failure then
                aggiungi inferences a csp (e ad assignment)
                result ← BACKTRACK(csp, assignment)
                if result ≠ failure then return result
                rimuovi inferences da csp e assignment
            rimuovi {var = value} da assignment
    return failure
```

### Commenti ([[HANDOUTS-05-CSPs.pdf#page=51|slide 39]])
- È un algoritmo **general-purpose** per CSP generici: la rappresentazione è **standardizzata** ⟹ **non serve** definire stato iniziale, azioni, transition model e goal test specifici.
- Mantiene **una sola rappresentazione dello stato** e la **modifica** (non ne crea di nuove).
- Le tre funzioni "non specificate" sono i punti dove aggiungere **sofisticazione**:

| Funzione | Domanda |
|---|---|
| `SELECT-UNASSIGNED-VARIABLE` | **quale variabile** assegnare dopo? |
| `ORDER-DOMAIN-VALUES` | in **quale ordine** provare i suoi valori? |
| `INFERENCE` | **quali inferenze** fare a ogni passo? → [[05 Interleaving Search and Inference - FC e MAC]] |

- Altre domande (**conflict-driven backtracking**, non approfondito): quando un assegnamento viola un vincolo, **dove** tornare indietro per evitare ricerca inutile? Come **evitare di ripetere** lo stesso fallimento in futuro?

## Euristiche per la scelta della variabile

### Minimum Remaining Values – MRV ([[HANDOUTS-05-CSPs.pdf#page=52|slide 40]])
Detta anche **most constrained variable** o **fail-first**.
- **MRV**: scegli la variabile con **meno valori legali** rimasti ⟹ quella che ha più probabilità di **causare presto un fallimento**.
- Se $X$ non ha **nessun** valore legale, MRV sceglie $X$ ⟹ **fallimento rilevato subito**, evitando ricerca inutile sulle altre.
- Se $X$ ha **un solo** valore legale, MRV sceglie $X$ ⟹ si fanno **prima le scelte deterministiche**, si **rimandano il più possibile quelle non deterministiche**.

> [!example] Mappa
> Dopo $WA=red$, $NT=green$ ⟹ $SA$ ha solo $\{blue\}$ ⟹ MRV sceglie $SA=blue$ (deterministico). Poi $Q=red$ ($Q$ ha un solo valore), ecc.

### Degree heuristic ([[HANDOUTS-05-CSPs.pdf#page=53|slide 41]])
- Scegli la variabile coinvolta nel **maggior numero di vincoli con altre variabili non assegnate**.
- Obiettivo: **ridurre il fattore di diramazione** delle scelte future, favorendo scelte future deterministiche.
- Si usa come **tie-breaker** insieme a MRV: applica MRV; **a parità**, applica la degree heuristic tra le variabili in parità.

> [!example] MRV + degree sulla mappa
> All'inizio tutte le variabili hanno 3 valori (MRV non distingue): la degree heuristic sceglie $SA$ (5 vicini, il massimo). Poi $NT$, $Q$, $NSW$… quasi tutte deterministiche.

## Euristica per la scelta del valore

### Least Constraining Value – LCV (nelle slide "LCS", [[HANDOUTS-05-CSPs.pdf#page=54|slide 42]])
- Scegli il valore che **esclude meno scelte** per le variabili vicine ⟹ massima **flessibilità** per i successivi assegnamenti.
- Si cercano per primi i valori **più probabili** ⟹ si aumenta la probabilità di trovare presto una soluzione.
- Es.: **MRV + degree + LCV** permettono di risolvere **1000-queens**.

> [!example] Mappa
> Dopo $WA=red$, $NT=green$, per $Q$ la scelta $Q=red$ è **preferita** a $Q=blue$: con $Q=blue$ si toglierebbe l'ultimo valore a $SA$ (il blu), cioè $SA=\{\}$; con $Q=red$ ne resta uno.

> [!warning] Perché MRV è "fail-first" e LCV è "succeed-first"
> - Per le **variabili** devo **fallire presto**: se un sottoalbero non ha soluzione, voglio scoprirlo subito (si scelgono le più vincolate).
> - Per i **valori** devo **riuscire presto**: tutte le variabili devono comunque essere assegnate, quindi cerco il valore con più probabilità di far parte di una soluzione.

## Autoverifica
> [!question]- Cosa sono la commutatività degli assegnamenti e il test incrementale?
> L'ordine di assegnamento non conta ⟹ una variabile per livello. Il test incrementale controlla i vincoli a ogni passo, scoprendo presto i parziali inconsistenti.

> [!question]- Come si definisce il backtracking search?
> DFS sugli assegnamenti parziali con una variabile per livello e controllo incrementale dei vincoli.

> [!question]- Cosa fa MRV e perché si chiama fail-first?
> Sceglie la variabile con meno valori legali: è la più probabile a causare un fallimento, che così si rileva subito; con 1 valore rimasto fa la scelta deterministica.

> [!question]- Quando si usa la degree heuristic?
> Come tie-breaker di MRV: sceglie la variabile con più vincoli su variabili non assegnate.

> [!question]- Cosa fa la least constraining value?
> Sceglie il valore che esclude meno valori ai vicini, lasciando più flessibilità.

> [!question]- Quali sono i tre punti di sofisticazione di BACKTRACK?
> `SELECT-UNASSIGNED-VARIABLE`, `ORDER-DOMAIN-VALUES`, `INFERENCE`.
