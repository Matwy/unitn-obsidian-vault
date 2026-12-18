---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 03 – Alpha-Beta Pruning
Slide: [[HANDOUTS-06-AdversarialSearch.pdf#page=21|slide 21]] → [[HANDOUTS-06-AdversarialSearch.pdf#page=29|slide 29]] · [[00 Indice Chapter 06|↑ Indice]]

## Motivazione: esempio con gli scacchi ([[HANDOUTS-06-AdversarialSearch.pdf#page=21|slide 21]]–[[HANDOUTS-06-AdversarialSearch.pdf#page=22|22]])
(slide di Michela Milano, UniBO)

**Esempio 1**: da $A$ (MAX) una mossa porta in $B$, un'altra in $C$ (attacca la regina). In $C$ MIN ha una risposta che dà **scacco matto** ($D$).
- **Qualunque sia la valutazione degli altri figli di $C$**, mi rendo conto che **non devo mai muovere in $C$** ⟹ i fratelli di $D$ sono inutili.

**Esempio 2**: $A$ (MAX) ha due mosse: $B$ vale $0.3$; $C$ (attacca la regina) ha due figli, $D$ ("exchange queens", MAX) con foglie $E=-1$ e $F=-0.5$, e $G$.
- $D=\max(-1,-0.5)=-0.5$. Poiché $C$ è un nodo MIN, $C\le-0.5$: **al massimo MAX ottiene $-0.5$ da $C$**, quindi in $A$ **evita $C$ perché $B$ è meglio** ($0.3>-0.5$).
- Il sottoalbero di $G$ (altro figlio di $C$) **si può tagliare appena si riceve il valore di $D$**: $C=\min(-0.5,G)$ e $A=\max(0.3,\min(-0.5,G))=0.3$ **qualunque sia $G$**.
- Poiché $A$ è **indipendente da $G$**, il sottoalbero di $G$ si può **tagliare**.

> [!tip] Idea in una riga
> Se so già che un nodo non può cambiare la decisione più in alto, **non serve valutarlo**.

## Pruning dell'esempio a due ply ([[HANDOUTS-06-AdversarialSearch.pdf#page=28|slide 23]])
Albero dell'esempio di [[02 Min-Max Search]] (foglie $B:3,12,8$; $C:2,4,6$; $D:14,5,2$). Teniamo traccia degli intervalli $[\alpha,\beta]$ (con $\alpha$ = miglior valore per MAX finora lungo il cammino, $\beta$ = miglior valore per MIN finora):

| Passo | Cosa succede |
|---|---|
| (a) | dopo la prima foglia ($3$), $B$ è etichettato $[-\infty,3]$: MIN non sceglierà valori $\ge3$ per $B$ |
| (b)–(c) | dopo $12$ e $8$, $B$ è $[3,3]$ (MIN non può trovare nulla $<3$) ⟹ $A$ è $[3,+\infty]$ |
| (d) | **serve valutare le altre foglie di $C$? NO!** Dopo la prima foglia di $C$ (valore $2$), $C\le2$: non può dare nulla $>2$, quindi MAX **non può aggiornare** $\alpha=3$ a causa di $C$ |
| (e) | $D$ è l'ultimo sottoalbero: dopo la prima foglia ($14$) MAX aggiorna il **limite superiore** di $A$ a $14$ ⟹ $A=[3,14]$ |
| (f) | $D$ arriva a $[2,2]$ (foglie $5$ e poi $2$) ⟹ MAX aggiorna il limite superiore di $A$ a $3$ ⟹ $A=[3,3]$ |

**Valore finale: $3$.**

## La tecnica alpha-beta ([[HANDOUTS-06-AdversarialSearch.pdf#page=29|slide 24]])
> [!info] Idea
> Considera un nodo $n$ (terminale o intermedio) e il suo valore corrente. Se il giocatore ha una **scelta migliore** allo stesso livello di $n$ ($m$) o in **qualsiasi punto più in alto** nell'albero, allora **$n$ non sarà mai raggiunto** in una partita reale.
> ⟹ appena si sa abbastanza di $n$ per trarre questa conclusione, **si pota $n$**.

I nodi sono etichettati con $[\alpha,\beta]$:

| Simbolo | Significato | Ruolo |
|---|---|---|
| $\alpha$ | **miglior valore per MAX** (il più alto) trovato finora **lungo il cammino** | **limite inferiore** dei valori futuri |
| $\beta$ | **miglior valore per MIN** (il più basso) trovato finora lungo il cammino | **limite superiore** dei valori futuri |

> [!important] Regola di potatura
> **Pota $n$ se il suo valore è peggiore (più basso) del valore $\alpha$ corrente di MAX** (duale per $\beta$ e MIN).
> - In un nodo **MAX**: se $v\ge\beta$ ⟹ **taglio** (MIN non permetterà mai di arrivare qui).
> - In un nodo **MIN**: se $v\le\alpha$ ⟹ **taglio** (MAX ha già qualcosa di meglio altrove).

## L'algoritmo ([[HANDOUTS-06-AdversarialSearch.pdf#page=30|slide 25]])
```
function ALPHA-BETA-SEARCH(state) returns un'azione
    v ← MAX-VALUE(state, −∞, +∞)
    return l'azione in ACTIONS(state) con valore v

function MAX-VALUE(state, α, β) returns un valore di utilità
    if TERMINAL-TEST(state) then return UTILITY(state)
    v ← −∞
    for each a in ACTIONS(state) do
        v ← MAX(v, MIN-VALUE(RESULT(state, a), α, β))
        if v ≥ β then return v          // MIN non sceglierà mai un valore più grande
        α ← MAX(α, v)
    return v

function MIN-VALUE(state, α, β) returns un valore di utilità
    if TERMINAL-TEST(state) then return UTILITY(state)
    v ← +∞
    for each a in ACTIONS(state) do
        v ← MIN(v, MAX-VALUE(RESULT(state, a), α, β))
        if v ≤ α then return v          // MAX non sceglierà mai un valore più piccolo
        β ← MIN(β, v)
    return v
```

### Traccia sull'esempio ([[HANDOUTS-06-AdversarialSearch.pdf#page=35|slide 26]])

| Nodo | Foglia | $v$ | $[\alpha,\beta]$ dopo | Nota |
|---|---|---|---|---|
| $A$ (MAX) | – | $-\infty$ | $[-\infty,+\infty]$ | inizio |
| $B$ (MIN) | $3$ | $3$ | $[-\infty,3]$ | |
| $B$ | $12$ | $3$ | $[-\infty,3]$ | |
| $B$ | $8$ | $3$ | – | $B=3$; in $A$: $v=3$, $\alpha=3$ |
| $C$ (MIN, $\alpha=3$) | $2$ | $2$ | – | $v=2\le\alpha=3$ ⟹ **taglio**: $4$ e $6$ **non valutate** |
| $D$ (MIN, $\alpha=3$) | $14$ | $14$ | $[3,14]$ | |
| $D$ | $5$ | $5$ | $[3,5]$ | |
| $D$ | $2$ | $2$ | – | $2\le3$ ⟹ ritorna $2$ |
| $A$ | – | $3$ | – | **valore $3$, mossa $a_1$** |

Foglie valutate: $7$ su $9$ (potate $4$ e $6$).

> [!warning] Cosa NON fa alpha-beta
> **Non cambia il risultato**: ottiene lo stesso valore (e la stessa mossa) di Minimax, valutando meno nodi.

## Proprietà ([[HANDOUTS-06-AdversarialSearch.pdf#page=36|slide 27]])
- La potatura **non influenza il risultato finale** ⟹ **correttezza preservata**.
- Un **buon ordinamento delle mosse** migliora la potatura.
	- Es.: se MIN espande per primo il **terzo figlio di $D$** (il $2$), gli altri vengono potati.
	- ⟹ conviene **esaminare per primi i successori probabilmente migliori** ("**killer-move heuristic**").

| Ordinamento | Complessità temporale |
|---|---|
| **Perfetto** | $O(b^{m/2})$ ⟹ **raddoppia la profondità** risolvibile |
| **Casuale** | $O(b^{3m/4})$ |
| Nessuna potatura (Minimax) | $O(b^m)$ |

- La versione **graph-based** migliora ulteriormente: si tengono traccia degli **stati già esplorati** in una **hash table** (transposition table).

> [!example] Perché "raddoppia la profondità"
> A parità di tempo $T=b^{m'/2}$ posso arrivare a $m'=2m$ invece di $m$.

## Esercizi ([[HANDOUTS-06-AdversarialSearch.pdf#page=37|slide 28]]–[[HANDOUTS-06-AdversarialSearch.pdf#page=38|29]])
Applicare alpha-beta ad alberi dati (materiale Berkeley). **Metodo**: scendere in DFS da sinistra a destra, aggiornare $\alpha$ nei nodi MAX e $\beta$ nei MIN, passare $[\alpha,\beta]$ ai figli e potare quando $v\ge\beta$ (MAX) o $v\le\alpha$ (MIN).

## Autoverifica
> [!question]- Cosa rappresentano $\alpha$ e $\beta$?
> $\alpha$: miglior valore (massimo) trovato finora da MAX sul cammino, limite inferiore. $\beta$: miglior valore (minimo) per MIN, limite superiore.

> [!question]- Quando si pota in un nodo MAX e in un nodo MIN?
> MAX: se $v\ge\beta$. MIN: se $v\le\alpha$.

> [!question]- Alpha-beta cambia il risultato di Minimax?
> No: stesso valore e stessa mossa, meno nodi.

> [!question]- Quanto vale la complessità con ordinamento perfetto e casuale?
> $O(b^{m/2})$ e $O(b^{3m/4})$.

> [!question]- Perché l'ordinamento delle mosse conta?
> Se i successori migliori sono esaminati per primi, $\alpha$/$\beta$ diventano subito stretti e si pota di più (killer-move heuristic).

> [!question]- Applica alpha-beta a $B:(3,12,8)$, $C:(2,4,6)$, $D:(14,5,2)$.
> Si valutano 7 foglie, $4$ e $6$ potate; valore $3$.
