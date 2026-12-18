---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 01 – Giochi e game tree
Slide: [[HANDOUTS-06-AdversarialSearch.pdf#page=4|slide 4]] → [[HANDOUTS-06-AdversarialSearch.pdf#page=9|slide 9]] · [[00 Indice Chapter 06|↑ Indice]]

## Giochi e AI ([[HANDOUTS-06-AdversarialSearch.pdf#page=4|slide 4]])
- I giochi sono una forma di **ambiente multi-agente**. Domanda: **cosa fanno gli altri agenti e come influenzano il nostro successo?**
- Ricorda: ambienti multi-agente **cooperativi** vs **competitivi**. I competitivi danno origine ai **problemi adversarial** (giochi).

**Perché studiare i giochi in AI?**
- divertenti, storicamente "di intrattenimento";
- **facili da rappresentare**: agenti con poche azioni e regole precise;
- **computazionalmente molto difficili** (scacchi: $b\approx35$, $\approx10^{40}$ nodi);
- **metafora** di domini applicativi importanti (mercati competitivi, scienze della vita, sport, politica, guerra…).

## Search vs. games ([[HANDOUTS-06-AdversarialSearch.pdf#page=5|slide 5]])

| | **Search** (senza avversario) | **Games** (con avversario) |
|---|---|---|
| Soluzione | un **metodo** (euristico) per trovare un goal | una **strategia**: specifica una mossa **per ogni possibile risposta dell'avversario** |
| Ottimalità | le euristiche possono trovare soluzioni ottime | – |
| Funzione | **evaluation function**: stima del costo da start a goal passando per il nodo | **utility** (evaluation): valuta la "bontà" di una posizione di gioco |
| Esempi | path planning, scheduling | tris, scacchi, dama, Othello, backgammon |
| Difficoltà | – | spesso computazionalmente molto difficili ⟹ **limiti di tempo** impongono una **soluzione approssimata** |

## Tipi di giochi ([[HANDOUTS-06-AdversarialSearch.pdf#page=6|slide 6]])
Caratteristiche rilevanti:
- **deterministici** vs **stocastici** (con caso);
- **uno, due o più giocatori**;
- **zero-sum** vs **general games**;
- **informazione perfetta** (si vede lo stato) vs **imperfetta**.

> [!important] Caso più comune (e studiato qui)
> **Deterministico, a turni, a due giocatori, zero-sum, a informazione perfetta.**

Si vogliono algoritmi per calcolare una **strategia** (o **policy**): raccomanda una mossa da ogni stato, cioè $\text{policy}:S\to A$.

> [!note] Nota della slide
> (\*) "Blind tic-tac-toe" = tris in cui i giocatori **non vedono** le mosse dell'altro ⟹ informazione **imperfetta**.

## Concetti principali ([[HANDOUTS-06-AdversarialSearch.pdf#page=7|slide 7]])
Due giocatori: **MAX** e **MIN**. **MAX muove per primo**; si alternano fino a fine partita; alla fine si assegnano **punti al vincitore** e **penalità allo sconfitto**.

Un gioco è un **problema di ricerca** definito da:

| Componente | Significato |
|---|---|
| **Initial state** $S_0$ | come è impostato il gioco all'inizio |
| $\text{Player}(s)$ | **quale giocatore** deve muovere nello stato $s$ |
| $\text{Actions}(s)$ | insieme delle **mosse legali** in $s$ |
| $\text{Result}(s,a)$ | **transition model**: risultato di una mossa |
| $\text{TerminalTest}(s)$ | **vero** sse il gioco è finito ($s$ è **terminale**) |
| $\text{Utility}(s,p)$ | (funzione obiettivo / **payoff**) valore numerico finale per il giocatore $p$ in uno stato terminale $s$ |

Esempi di utilità:
- **scacchi**: $+1$ (vittoria), $0$ (sconfitta), $\tfrac12$ (patta);
- **tris**: $+1$ (vittoria), $-1$ (sconfitta), $0$ (patta).

> [!info] Game tree
> $S_0$, $\text{Actions}(s)$ e $\text{Result}(s,a)$ definiscono **ricorsivamente** l'**albero di gioco**: **nodi** = stati, **archi** = azioni.
> Dimensioni: tris $\approx10^5$ nodi (le slide), scacchi $\approx10^{40}$ nodi.

> [!tip] Ply
> Una mossa di **un singolo** giocatore si chiama **half-move** o **ply**. Un "livello" dell'albero = 1 ply.

### Esempio: tris ([[HANDOUTS-06-AdversarialSearch.pdf#page=8|slide 8]])
Albero parziale del tris (2 giocatori, deterministico, a turni): dalla griglia vuota MAX mette X in una delle 9 caselle, poi MIN mette O in una delle 8 rimaste, ecc. Le foglie terminali riportano l'utilità per MAX ($-1,0,+1$).

## Zero-sum vs. general games ([[HANDOUTS-06-AdversarialSearch.pdf#page=9|slide 9]])

| | Caratteristiche |
|---|---|
| **General games** | gli agenti hanno **utilità indipendenti**: sono possibili cooperazione, indifferenza, competizione, ecc. |
| **Zero-sum games** | il **payoff totale** per tutti i giocatori è **lo stesso** in ogni partita. **Competizione pura**: gli agenti hanno utilità **opposte** |

> [!important] Idea
> Nei giochi a **due giocatori zero-sum** basta **un'unica utilità**: **un agente la massimizza, l'altro la minimizza** ⟹ **adversarial search ottima = ricerca Min-Max** ([[02 Min-Max Search]]).

## Autoverifica
> [!question]- Perché studiare i giochi in AI?
> Facili da rappresentare, difficili computazionalmente, e metafora di molti domini competitivi.

> [!question]- Qual è la differenza fondamentale tra search e games?
> Nei giochi la soluzione è una **strategia** (una mossa per ogni risposta dell'avversario), non un cammino.

> [!question]- Quali sono le componenti formali di un gioco?
> $S_0$, $\text{Player}(s)$, $\text{Actions}(s)$, $\text{Result}(s,a)$, $\text{TerminalTest}(s)$, $\text{Utility}(s,p)$.

> [!question]- Cos'è un ply?
> Una mossa di un singolo giocatore (half-move).

> [!question]- Perché si può usare una sola utilità nei giochi zero-sum a due giocatori?
> Le utilità sono opposte: ciò che guadagna uno lo perde l'altro; MAX massimizza, MIN minimizza lo stesso valore.

> [!question]- Cos'è una policy?
> Una funzione $S\to A$ che raccomanda una mossa da ogni stato.
