---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 05 – Giochi stocastici: ExpectMinimax
Slide: [[HANDOUTS-06-AdversarialSearch.pdf#page=49|slide 39]] → [[HANDOUTS-06-AdversarialSearch.pdf#page=57|slide 47]] · [[00 Indice Chapter 06|↑ Indice]]

## Generalità ([[HANDOUTS-06-AdversarialSearch.pdf#page=49|slide 39]])
Nella vita reale possono capitare **eventi esterni imprevedibili**. I **giochi stocastici** riproducono l'imprevedibilità con **passi casuali**: lancio di dadi, mescolamento di carte, lancio di monete, estrazione di tessere… Es. **Backgammon**.

- **Non si può calcolare un valore minimax definito**, solo **valori attesi**.
- Gli esiti incerti sono controllati dal **caso**, non da un avversario!

| | Interpretazione |
|---|---|
| **Adversarial** | **caso peggiore** |
| **Chance** | **caso medio** |

> [!example] Esempio della slide (moneta equa, probabilità $0.5$ ciascuno)
> Due nodi chance sotto MAX, con foglie $(10,10)$ e $(9,100)$:
> - **minimax** (trattando il caso come avversario): $\max(\min(10,10),\min(9,100))=\max(10,9)=10$;
> - **medio**: $\max\big(\tfrac{10+10}{2},\tfrac{9+100}{2}\big)=\max(10,54.5)=54.5$.
>
> Con un avversario sceglierei il primo ramo; contro il caso conviene il secondo.

## Esempio: Backgammon ([[HANDOUTS-06-AdversarialSearch.pdf#page=50|slide 40]])
**Regole**: 15 pedine ciascuno; il bianco muove in senso orario fino a 25, il nero in senso antiorario fino a 0; una pedina può muoversi su una posizione a meno che **non ci siano $\ge2$ pedine avversarie**; se c'è **una sola** pedina avversaria viene **catturata** e deve ricominciare. **Fine**: tutte le bianche in 25 o tutte le nere in 0.

- Esempio: mosse possibili del Bianco con dadi $(6,5)$: $(5\text{-}10,\,5\text{-}11)$, $(5\text{-}11,\,19\text{-}24)$, $(5\text{-}10,\,10\text{-}16)$, $(5\text{-}11,\,11\text{-}16)$.
- Combina **strategia e fortuna** (componente stocastica: i dadi).

> [!info] Probabilità dei lanci di due dadi
> - **Doppi** $(1\text{-}1),\dots,(6\text{-}6)$: $\tfrac1{36}$ ciascuno (6 lanci);
> - **altri 15 lanci distinti**: $\tfrac1{18}$ ciascuno ($=2/36$, perché $(a,b)$ e $(b,a)$ sono lo stesso lancio).
> - Verifica: $6\cdot\tfrac1{36}+15\cdot\tfrac1{18}=\tfrac16+\tfrac56=1$ ✓. In tutto **21 lanci distinti**.

## Alberi di giochi stocastici ([[HANDOUTS-06-AdversarialSearch.pdf#page=51|slide 41]])
L'albero include **nodi chance** oltre ai nodi MAX e MIN.
- I nodi chance sopra un agente rappresentano **eventi stocastici** (es. lancio di dadi);
- gli **archi uscenti** rappresentano gli **esiti** dell'evento, etichettati con l'evento e la **probabilità**.

## Algoritmo ExpectMinimax ([[HANDOUTS-06-AdversarialSearch.pdf#page=52|slide 42]])
Estensione di Minimax che gestisce anche i nodi chance:

$$
\text{ExpectMinimax}(s)\;\overset{def}{=}\;
\begin{cases}
\text{Utility}(s) & \text{se } \text{TerminalTest}(s)\\
\max_{a\in\text{Actions}(s)}\text{ExpectMinimax}(\text{Result}(s,a)) & \text{se } \text{Player}(s)=\text{MAX}\\
\min_{a\in\text{Actions}(s)}\text{ExpectMinimax}(\text{Result}(s,a)) & \text{se } \text{Player}(s)=\text{MIN}\\
\sum_{r}P(r)\cdot\text{ExpectMinimax}(\text{Result}(s,r)) & \text{se } \text{Player}(s)=\text{Chance}
\end{cases}
$$

- $P(r)$ = probabilità dell'esito stocastico $r$;
- il **caso** è visto come un **attore** ("Chance"); gli esiti $r$ (es. valori dei dadi) sono visti come **azioni**;
- ⟹ restituisce la **media pesata** dei risultati minimax (ricorda $\sum_rP(r)=1$).

### Esempio con moneta ([[HANDOUTS-06-AdversarialSearch.pdf#page=53|slide 43]])
MAX sceglie tra due nodi chance (monete equa $0.5/0.5$); sotto ciascuno due nodi MIN:

| Ramo | MIN (sx, dx) | Chance |
|---|---|---|
| sinistro | $\min(2,4)=2$, $\min(7,4)=4$ | $0.5\cdot2+0.5\cdot4=3$ |
| destro | $\min(6,0)=0$, $\min(5,-2)=-2$ | $0.5\cdot0+0.5\cdot(-2)=-1$ |

⟹ $\text{ExpectMinimax}(\text{radice})=\max(3,-1)=3$: **MAX sceglie il ramo sinistro**.

### Esempio con probabilità non uniformi ([[HANDOUTS-06-AdversarialSearch.pdf#page=54|slide 44]])
Azioni $a_1$ e $a_2$; per ciascuna un nodo chance con probabilità $0.9$ e $0.1$, e sotto nodi MIN:
- $a_1$: MIN $=2$ (foglie $2,2$) con prob. $0.9$, MIN $=3$ (foglie $3,3$) con prob. $0.1$ ⟹ $0.9\cdot2+0.1\cdot3=2.1$;
- $a_2$: MIN $=1$ (foglie $1,1$) con prob. $0.9$, MIN $=4$ (foglie $4,4$) con prob. $0.1$ ⟹ $0.9\cdot1+0.1\cdot4=1.3$.

⟹ $\max(2.1,1.3)=2.1$: **MAX sceglie $a_1$**.

## Remark: qui i valori esatti contano ([[HANDOUTS-06-AdversarialSearch.pdf#page=55|slide 45]])
> [!important] Confronto con il caso deterministico
> **I valori esatti contano!** Il comportamento **non è preservato** da trasformazioni monotone di $\text{Utility}()$.
> È preservato **solo da trasformazioni lineari positive** $v\mapsto av+b$ con $a>0$.
> (Suggerimento: $p_1v_1+p_2v_2\ge p_1(av_1+b)+p_2(av_2+b)$ se $a\ge0$, perché $p_1+p_2=1$.)
> ⟹ $\text{Utility}()$ dovrebbe essere **proporzionale al payoff atteso**.

Esempio della slide: stesso albero con foglie $\{2,2,3,3,1,1,4,4\}$ e con foglie $\{20,20,30,30,1,1,400,400\}$ (stessi ordini):
- primo: $a_1=2.1$, $a_2=1.3$ ⟹ sceglie $a_1$;
- secondo: $a_1=0.9\cdot20+0.1\cdot30=21$, $a_2=0.9\cdot1+0.1\cdot400=40.9$ ⟹ **sceglie $a_2$**.

La scelta **cambia** pur essendo l'ordine delle foglie identico (la trasformazione non è lineare).

### Il denaro è una buona utilità? ([[HANDOUTS-06-AdversarialSearch.pdf#page=56|slide 46]])
Scelta tra due alternative nel lancio di una moneta:
- **(a)** guadagno $0.8\,M€$ (testa) vs $1.2\,M€$ (croce) ⟹ atteso $1.0\,M€$;
- **(b)** guadagno $0\,M€$ (testa) vs $3.0\,M€$ (croce) ⟹ atteso $1.5\,M€$.

ExpectMinimax sceglie **(b)** ($1.5>1.0$). Se scegli **(a)**, cosa non va nell'applicare ExpectMinimax? → l'**utilità non è lineare nel denaro**: molte persone sono **avverse al rischio** (valorizzano di più la certezza di avere $\ge0.8\,M€$ che la possibilità di $0$). Il modello è corretto se $\text{Utility}()$ è davvero proporzionale al **payoff atteso** (utilità, non denaro).

## Stochastic games nella pratica ([[HANDOUTS-06-AdversarialSearch.pdf#page=57|slide 47]])
- I lanci di dadi **aumentano $b$**: 21 lanci possibili con 2 dadi ⟹ complessità $O(b^m\cdot n^m)$, con $n$ numero di lanci distinti.
- Backgammon: $\approx20$ mosse ⟹ profondità 4: $20\cdot(21\cdot20)^3\approx10^9$ (!).
- **Alpha-beta è molto meno efficace** che nei giochi deterministici ⟹ **irrealistico** considerare grandi profondità.
- Varianti **euristiche** di ExpectMinimax con **bassa profondità di taglio**.
- Es.: **TD-Gammon** usa ricerca a **profondità 2** + una **$\text{Eval}()$ molto buona**, **appresa** giocando **milioni di partite di addestramento**; competitivo con i campioni del mondo.

## Autoverifica
> [!question]- Come cambia l'albero in un gioco stocastico?
> Si aggiungono nodi chance, con archi per gli esiti etichettati con le probabilità.

> [!question]- Scrivi $\text{ExpectMinimax}$ per un nodo chance.
> Somma sugli esiti $r$ di $P(r)\cdot\text{ExpectMinimax}(\text{Result}(s,r))$: media pesata.

> [!question]- Calcola il valore atteso con probabilità $0.9/0.1$ e MIN $=2$, $3$.
> $0.9\cdot2+0.1\cdot3=2.1$.

> [!question]- Perché in ExpectMinimax non basta preservare l'ordine dei valori?
> Si fanno medie: solo trasformazioni lineari positive ($av+b$, $a>0$) preservano la scelta; con foglie $20,30,1,400$ la scelta cambia da $a_1$ ad $a_2$.

> [!question]- Perché alpha-beta funziona peggio con i dadi?
> I nodi chance moltiplicano il branching ($n$ esiti per ogni lancio) e la potatura è meno efficace.

> [!question]- Come usa il caso TD-Gammon?
> Ricerca a profondità 2 con una $\text{Eval}$ appresa da milioni di partite di addestramento.
