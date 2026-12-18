---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 02 – Constraint Propagation: node e arc consistency
Slide: [[HANDOUTS-05-CSPs.pdf#page=22|slide 20]] → [[HANDOUTS-05-CSPs.pdf#page=41|slide 31]] · [[00 Indice Chapter 05|↑ Indice]]

## Search + propagation ([[HANDOUTS-05-CSPs.pdf#page=22|slide 20]])
In un normale state-space search l'algoritmo può solo **muoversi da stato completo a stato completo**. Un CSP invece **alterna** due attività:

| Attività | Cosa fa |
|---|---|
| **Search** | sceglie un nuovo assegnamento di variabile (e fa **backtrack** quando serve). **Costruisce** uno stato completo **estendendo** stati parziali |
| **Constraint propagation** (*inference*) | usa i vincoli per **ridurre i valori legali** delle variabili |

La propagazione:
- se un dominio si **riduce a 1 valore** ⟹ **forza** il prossimo assegnamento;
- se un dominio si **riduce a 0 valori** ⟹ **forza il backtracking**;
- può essere **interleaved** con la search oppure fatta come **preprocessing**.

## Constraint propagation ([[HANDOUTS-05-CSPs.pdf#page=24|slide 22]])
**Idea**: mantenere e **propagare la consistenza locale**: applicare consistenza a ogni parte del grafo dei vincoli ⟹ i valori inconsistenti vengono **eliminati in tutto il grafo**.

| Livello | Nome | Si guarda |
|---|---|---|
| 1 | **node consistency** | una variabile |
| 2 | **arc consistency** | coppie di variabili |
| 3 | **path consistency** | triple |
| $k$ | **$k$-consistency** | $k$-uple → [[03 Path Consistency e K-Consistency]] |

## Node consistency ([[HANDOUTS-05-CSPs.pdf#page=25|slide 23]])
- $X_i$ è **node-consistent** se **tutti** i valori del suo dominio soddisfano i suoi **vincoli unari**. Un CSP è node-consistent se lo sono tutte le variabili.
- **Propagazione**: rimuovi da $D_i$ i valori che violano i vincoli unari su $X_i$.

> [!example] Mappa
> Aggiungo $WA\neq green$ ⟹ $D_{WA}=\{red,green,blue\}\to\{red,blue\}$. Se invece aggiungo $WA=green$ ⟹ $D_{WA}\to\{green\}$.

I vincoli unari si eliminano **a priori** con la node consistency.

## Arc consistency ([[HANDOUTS-05-CSPs.pdf#page=26|slide 24]])
> [!info] Definizione
> $X_i$ è **arc-consistent rispetto a** $X_j$ sse **per ogni** valore $d_i\in D_i$ **esiste** un valore $d_j\in D_j$ che soddisfa tutti i vincoli binari su $\{X_i,X_j\}$.
>
> Un CSP è arc-consistent se ogni variabile è arc-consistent con ogni altra.

$d_j$ si dice il **supporto** di $d_i$. L'arco è **orientato**: $(X_i,X_j)$ controlla i valori di $X_i$.

> [!example] Esempio
> $X<Y$ con $D_X=D_Y=\{1,2,3\}$. Arco $(X,Y)$: $X=3$ non ha supporto (nessun $Y>3$) ⟹ $D_X=\{1,2\}$. Arco $(Y,X)$: $Y=1$ non ha supporto (nessun $X<1$) ⟹ $D_Y=\{2,3\}$. Ora tutto è consistente.

### Forward checking ([[HANDOUTS-05-CSPs.pdf#page=27|slide 25]])
- **La forma più semplice di propagazione**: quando si sceglie un **nuovo assegnamento**, si **propaga dalle variabili assegnate a quelle non assegnate**.
- Si rimuovono dai domini dei **vicini non assegnati** i valori **incompatibili** con il valore appena assegnato ⟹ si garantisce arc consistency per gli archi **assegnata → non assegnata**.

> [!warning] Limite
> **Se $X$ perde un valore, i vicini di $X$ non vengono ricontrollati.** Quindi il grafo risultante **non è arc-consistent** e **non si scoprono tutti i fallimenti presto**.
> Esempio (mappa): $SA$ e $NT$ hanno entrambi come unico valore $blue$, ma sono adiacenti ⟹ non possono essere entrambi blu. Il forward checking **non lo vede**, perché nessuno dei due è stato assegnato.

### Esempio Sudoku con forward checking ([[HANDOUTS-05-CSPs.pdf#page=29|slide 26]])
(si considera `AllDiff` come insieme di vincoli binari). Dopo un assegnamento, per le caselle non assegnate:
- **E6**: dalla colonna 6 si eliminano $2,3,5,6,8,9$ ⟹ $\{1,4,7\}$; dal quadrato si eliminano $1,7$ ⟹ $\{4\}$. Sarà assegnata a 4 al passo di search successivo, **ma non scatena altre propagazioni**.
- **I6**: colonna ⟹ $\{1,4,7\}$; quadrato elimina 1 ⟹ $\{4,7\}$.
- **A6**: colonna ⟹ $\{1,4,7\}$.
- Prossima decisione: assegno $E6=4$.

## Arc-consistency propagation e AC-3 ([[HANDOUTS-05-CSPs.pdf#page=30|slide 27]])
**Idea**: se $X$ perde un valore, i **vicini di $X$ vanno ricontrollati**. ⟹ si garantisce che **tutti** gli archi siano arc-consistent (non solo assegnata→non assegnata).

- Algoritmo noto: **AC-3**. Il risultato è: **ogni arco è arc-consistent, oppure qualche dominio è vuoto**.
- Complessità **worst-case** $O(c\cdot d^3)$ ($c$ = numero di vincoli/archi, $d$ = dimensione dominio). **AC-4**: $O(c\cdot d^2)$ nel caso peggiore, ma **peggiore di AC-3 in media**.
- Si può usare **interleaved con la search** oppure come **preprocessing**.

### Pseudocodice AC-3 ([[HANDOUTS-05-CSPs.pdf#page=31|slide 28]])
```
function AC-3(csp) returns false se trova un'inconsistenza, true altrimenti
    queue ← tutti gli archi del csp
    while queue non vuota do
        (Xi, Xj) ← REMOVE-FIRST(queue)
        if REVISE(csp, Xi, Xj) then
            if |Di| = 0 then return false
            for each Xk in Xi.NEIGHBORS − {Xj} do
                aggiungi (Xk, Xi) a queue
    return true

function REVISE(csp, Xi, Xj) returns true sse ho ridotto il dominio di Xi
    revised ← false
    for each x in Di do
        if nessun y in Dj soddisfa il vincolo tra (x, y) then
            elimina x da Di
            revised ← true
    return revised
```

> [!tip] Come ragionarci
> - `REVISE(Xi, Xj)` = "togli da $D_i$ i valori senza supporto in $D_j$".
> - Se $D_i$ è cambiato, **ogni** $X_k$ vicino di $X_i$ potrebbe aver perso un supporto ⟹ rimetto in coda $(X_k,X_i)$ (**tranne** $X_j$: i suoi valori sono per costruzione supportati).
> - Nota della slide: la "queue" è **LIFO** ⟹ si rivedono **per prime le variabili vicine a quelle appena modificate**.
> - Si ferma quando la coda è vuota (tutto consistente) o appare un **dominio vuoto** (⟹ **nessuna soluzione** in questo ramo).

### Esempio AC-3 sulla mappa ([[HANDOUTS-05-CSPs.pdf#page=35|slide 29]])
Dopo $WA=red$, $Q=green$ (forward checking: $NT=\{blue\}$, $SA=\{blue\}$, $NSW=\{red,blue\}$):

| Passo | Effetto |
|---|---|
| `Revise(SA, NSW)` | $D_{SA}$ invariato |
| `Revise(NSW, SA)` | $SA=blue$ ⟹ $D_{NSW}:=\{red\}$ (modificato) |
| `Revise(V, NSW)` | $NSW=red$ ⟹ $D_V:=\{green,blue\}$ |
| `Revise(SA, NT)` | $NT=blue$ ⟹ $D_{SA}:=\{\}$ **dominio vuoto** ⟹ fallimento |

> [!important] Confronto con forward checking
> **AC-3 scopre il fallimento prima** del forward checking: il FC non vede che $SA$ e $NT$ sono entrambi forzati a blu; AC-3 propaga il vincolo $SA\neq NT$ tra le due.

### Remark: variabile assegnata vs dominio ridotto a un valore ([[HANDOUTS-05-CSPs.pdf#page=36|slide 30]])
Differenza tra:
- (a) $X_i$ **assegnata** a $v_j$;
- (b) $X_i$ **non assegnata** con dominio ridotto al singleton $\{v_j\}$ (verrà quasi certamente assegnata presto).

| Metodo | (a) assegnata | (b) singleton |
|---|---|---|
| **Forward checking** | controlla i domini dei vicini non assegnati | **non** controlla |
| **Arc consistency** | controlla i vicini | **controlla** anche in questo caso |

### Esempio Sudoku con AC-3 ([[HANDOUTS-05-CSPs.pdf#page=41|slide 31]])
- **E6**: $\{1,4,7\}\to\{4\}$ (come FC) ma ora **scatena propagazioni**.
- **I6**: la colonna elimina anche $4$ (perché $E6=\{4\}$ è già forzata) ⟹ $\{1,7\}$; il quadrato elimina 1 ⟹ $\{7\}$.
- **A6**: colonna elimina $2,3,4,5,6,7,8,9$ ⟹ $\{1\}$.
- Decisioni successive: $E6=4,\ I6=7,\ A6=1,\dots$ (esercizio della slide: mostrare che AC-3 risolve **tutto** il puzzle).

> [!tip] La differenza chiave
> Il FC su $I6$ lascia $\{4,7\}$ perché **non sfrutta** che $E6$ è ormai forzata a 4. AC-3 la sfrutta: da $E6\in\{4\}$ toglie 4 da $I6$ ⟹ $I6=7$ ⟹ a catena $A6=1$.

## Autoverifica
> [!question]- Perché si alternano search e propagazione?
> La search costruisce lo stato estendendo assegnamenti parziali; la propagazione usa i vincoli per ridurre i domini, forzando assegnamenti (dominio singleton) o backtracking (dominio vuoto).

> [!question]- Cosa significa che $X_i$ è arc-consistent rispetto a $X_j$?
> Ogni valore di $D_i$ ha almeno un valore compatibile (supporto) in $D_j$.

> [!question]- Qual è il limite del forward checking?
> Se una variabile perde un valore, i suoi vicini non vengono ricontrollati ⟹ perde fallimenti evidenti (es. $SA$ e $NT$ entrambi forzati a blu).

> [!question]- Cosa fa REVISE e quando AC-3 rimette archi in coda?
> REVISE elimina da $D_i$ i valori senza supporto in $D_j$. Se $D_i$ cambia, rimette in coda $(X_k,X_i)$ per ogni vicino $X_k\neq X_j$.

> [!question]- Complessità di AC-3?
> $O(c\,d^3)$ nel caso peggiore.

> [!question]- Perché AC-3 rileva il fallimento prima del forward checking?
> Perché propaga anche dopo le riduzioni di dominio, non solo dalle variabili assegnate: nell'esempio svuota $D_{SA}$ subito.

> [!question]- Differenza tra variabile assegnata e dominio singleton?
> FC propaga solo dalle assegnate; l'arc consistency propaga anche dai singleton.
