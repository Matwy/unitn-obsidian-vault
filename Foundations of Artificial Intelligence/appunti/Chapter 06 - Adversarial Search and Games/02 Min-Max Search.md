---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 02 – Min-Max Search
Slide: [[HANDOUTS-06-AdversarialSearch.pdf#page=12|slide 12]] → [[HANDOUTS-06-AdversarialSearch.pdf#page=19|slide 19]] · [[00 Indice Chapter 06|↑ Indice]]

## Adversarial search come Min-Max ([[HANDOUTS-06-AdversarialSearch.pdf#page=12|slide 12]])
**Assunzione**: MAX e MIN sono molto intelligenti e giocano **sempre in modo ottimo**.

MAX deve trovare una **strategia contingente** che specifichi:
- la mossa di MAX nello stato iniziale;
- le mosse di MAX negli stati risultanti da **ogni possibile risposta di MIN**;
- le mosse di MAX negli stati risultanti da ogni possibile risposta di MIN a quelle mosse;
- …

> [!info] Analogia con AND-OR search
> È l'analogo dell'algoritmo [[05 Azioni non deterministiche e AND-OR Search|AND-OR search]]:
> - **MAX** ha il ruolo dei nodi **OR** (sceglie **una** mossa);
> - **MIN** ha il ruolo dei nodi **AND** (MAX deve poter rispondere a **tutte** le sue mosse).

**Strategia ottima**: quella per cui $\text{Minimax}(s)$ restituisce il valore più alto.

$$
\text{Minimax}(s)\;\overset{def}{=}\;
\begin{cases}
\text{Utility}(s) & \text{se } \text{TerminalTest}(s)\\
\max_{a\in\text{Actions}(s)}\text{Minimax}(\text{Result}(s,a)) & \text{se } \text{Player}(s)=\text{MAX}\\
\min_{a\in\text{Actions}(s)}\text{Minimax}(\text{Result}(s,a)) & \text{se } \text{Player}(s)=\text{MIN}
\end{cases}
$$

> [!tip] Lettura
> Il valore di un nodo = il **miglior risultato che MAX può garantirsi**, contando che MIN risponda al meglio. **Minimax massimizza il caso peggiore** per MAX.

## Esempio: albero a due ply ([[HANDOUTS-06-AdversarialSearch.pdf#page=13|slide 13]])
Convenzione: △ = nodi MAX, ▽ = nodi MIN; le foglie riportano l'utilità per MAX, gli altri nodi il valore minimax.

```
            A (MAX)  = 3
        /      |      \
   a1 /     a2 |       \ a3
    B (MIN)   C (MIN)   D (MIN)
     = 3       = 2       = 2
   /  |  \   /  |  \   /  |  \
  3  12   8  2   4   6 14   5   2
```

- $B=\min(3,12,8)=3$, $C=\min(2,4,6)=2$, $D=\min(14,5,2)=2$.
- $A=\max(3,2,2)=3$ ⟹ **la miglior mossa di MAX alla radice è $a_1$**.

## L'algoritmo Minimax ([[HANDOUTS-06-AdversarialSearch.pdf#page=14|slide 14]])
**DFS** che calcola il valore minimax ricorsivamente (AIMA):

```
function MINIMAX-SEARCH(state) returns un'azione
    return l'azione in ACTIONS(state) con valore MIN-VALUE(RESULT(state, a)) massimo

function MAX-VALUE(state) returns un valore di utilità
    if TERMINAL-TEST(state) then return UTILITY(state)
    v ← −∞
    for each a in ACTIONS(state) do
        v ← MAX(v, MIN-VALUE(RESULT(state, a)))
    return v

function MIN-VALUE(state) returns un valore di utilità
    if TERMINAL-TEST(state) then return UTILITY(state)
    v ← +∞
    for each a in ACTIONS(state) do
        v ← MIN(v, MAX-VALUE(RESULT(state, a)))
    return v
```

> [!note] Una DFS "completa"
> L'algoritmo scende fino alle foglie e **risale** propagando i valori: nessun nodo viene valutato prima di aver esplorato tutto il sottoalbero.

## Remark: contano solo gli ordini ([[HANDOUTS-06-AdversarialSearch.pdf#page=15|slide 15]])
> [!important] I valori esatti non contano!
> Il comportamento è **preservato sotto qualsiasi trasformazione monotona** di $\text{Eval}()$. **Conta solo l'ordine** dei valori, non la loro grandezza.

(Al contrario, con i **giochi stocastici** i valori esatti contano: [[05 Giochi stocastici - ExpectMinimax]].)

## Giochi multi-giocatore ([[HANDOUTS-06-AdversarialSearch.pdf#page=16|slide 16]]–[[HANDOUTS-06-AdversarialSearch.pdf#page=18|18]])
- Si sostituisce il valore singolo di ogni nodo con un **vettore di valori**, uno per giocatore (punto di vista di ciascuno).
- **Stati terminali**: utilità per ogni agente.
- Ognuno, al proprio turno, sceglie l'azione con il **valore migliore per sé**.
- Sono possibili **alleanze**: se un agente è in posizione dominante, gli altri possono allearsi.

### Esempio: 3 giocatori A, B, C (primi tre ply)
Ogni nodo è etichettato con $(v_A,v_B,v_C)$; ordine dei turni: A (radice), B, C, poi A sulle foglie (slide: in basso).
- Ogni giocatore, quando tocca a lui, sceglie il figlio con **la sua** componente più alta. Propagando dal basso:
	- nodo di B sinistro: tra $(1,2,6)$ e $(6,1,2)$ B preferisce $(1,2,6)$ ($2>1$);
	- nodo di B destro: tra $(1,5,2)$ e $(5,4,5)$ B preferisce $(1,5,2)$ ($5>4$).
- Alla radice A confronta $(1,2,6)$ e $(1,5,2)$: per A **valgono lo stesso** (utilità 1 in entrambi). Il primo è cattivo per A e B e buono per C, il secondo cattivo per A e C e buono per B.
- Se **A e B si alleano**, possono accordarsi perché si arrivi a $(5,4,5)$ invece di $(1,5,2)$: A guadagna molto ($5$ invece di $1$) e la somma A+B cresce da $6$ a $9$. La slide lo presenta come **beneficio** dell'alleanza.

> [!question] Esercizio della slide ([[HANDOUTS-06-AdversarialSearch.pdf#page=18|slide 18]])
> Rifare l'esempio con ordini di scelta A-C-B, C-A-B, C-B-A, B-A-C, B-C-A. Hanno tutti lo stesso esito? Per ogni caso definire le mosse migliori nel caso di **alleanza tra i due giocatori con punteggio più alto**.

## Proprietà di Minimax ([[HANDOUTS-06-AdversarialSearch.pdf#page=19|slide 19]])

| Proprietà | Risposta |
|---|---|
| **Completo?** | Sì, se l'albero è **finito** |
| **Ottimo?** | Sì, **contro un avversario ottimo** |
| **Tempo** | $O(b^m)$ |
| **Spazio** | $O(bm)$ (è una DFS) |

- Contro un avversario **non ottimo** si può fare **meglio**, ma Minimax **non è ottimo** in quel caso (non sfrutta gli errori).
- Scacchi: $b\approx35$, $m\approx100$ ⟹ $35^{100}\approx10^{154}$ (!). **Bisogna potare l'albero** ⟹ [[03 Alpha-Beta Pruning]].

## Autoverifica
> [!question]- Come si definisce il valore minimax?
> Utilità se terminale; massimo tra i figli se tocca a MAX; minimo se tocca a MIN.

> [!question]- Qual è l'analogia con la AND-OR search?
> MAX = nodo OR, MIN = nodo AND: la strategia di MAX deve rispondere a tutte le mosse di MIN.

> [!question]- Calcola il valore minimax di un albero con foglie $(3,12,8),(2,4,6),(14,5,2)$.
> $\min$: $3,2,2$; $\max=3$; mossa $a_1$.

> [!question]- Complessità di Minimax?
> Tempo $O(b^m)$, spazio $O(bm)$; completo (albero finito) e ottimo contro un avversario ottimo.

> [!question]- Perché Minimax è invariante per trasformazioni monotone?
> Usa solo confronti ($\max$/$\min$), quindi dipende solo dall'ordine dei valori.

> [!question]- Come si generalizza a più giocatori?
> Vettori di utilità, ogni giocatore sceglie il valore migliore per sé; sono possibili alleanze.
