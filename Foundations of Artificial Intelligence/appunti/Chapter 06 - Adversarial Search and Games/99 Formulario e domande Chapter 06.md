---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
  - ripasso
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 99 – Formulario e domande d'esame (Chapter 06)
[[00 Indice Chapter 06|↑ Indice]]

## Formulario

### Giochi

| | Definizione |
|---|---|
| Gioco | $S_0$, $\text{Player}(s)$, $\text{Actions}(s)$, $\text{Result}(s,a)$, $\text{TerminalTest}(s)$, $\text{Utility}(s,p)$ |
| Caso standard | deterministico, a turni, 2 giocatori, zero-sum, informazione perfetta |
| Utilità | scacchi $+1/0/\tfrac12$; tris $+1/-1/0$ |
| Soluzione | **strategia** (policy $S\to A$), non un cammino |
| Zero-sum | utilità opposte ⟹ un solo valore, MAX lo massimizza e MIN lo minimizza |
| Ply | mossa di un singolo giocatore |

### Min-Max

| | Formula / regola |
|---|---|
| Valore | $\text{Minimax}(s)=\text{Utility}(s)$ se terminale; $\max_a\text{Minimax}(\text{Result}(s,a))$ se MAX; $\min_a$ se MIN |
| Analogia | MAX = OR, MIN = AND (AND-OR search) |
| Algoritmo | DFS completa |
| Proprietà | completo (albero finito), ottimo contro avversario ottimo |
| Complessità | tempo $O(b^m)$, spazio $O(bm)$ |
| Scacchi | $b\approx35$, $m\approx100$ ⟹ $35^{100}\approx10^{154}$ |
| Invarianza | solo l'**ordine** conta: invariante per trasformazioni **monotone** |
| Multi-giocatore | vettori di utilità; alleanze possibili |

### Alpha-Beta

| | Regola |
|---|---|
| $\alpha$ | miglior valore (max) per MAX finora lungo il cammino: **limite inferiore** |
| $\beta$ | miglior valore (min) per MIN finora lungo il cammino: **limite superiore** |
| Chiamata iniziale | $\text{MAX-VALUE}(s,-\infty,+\infty)$ |
| Taglio in MAX | $v\ge\beta$ ⟹ return $v$; poi $\alpha\leftarrow\max(\alpha,v)$ |
| Taglio in MIN | $v\le\alpha$ ⟹ return $v$; poi $\beta\leftarrow\min(\beta,v)$ |
| Correttezza | stesso risultato di Minimax |
| Ordinamento perfetto | $O(b^{m/2})$ (**raddoppia la profondità**) |
| Ordinamento casuale | $O(b^{3m/4})$ |
| Graph-based | hash table degli stati esplorati |

### Risorse limitate

| | Regola |
|---|---|
| Idea (Shannon 1949) | cutoff a profondità limitata + valutazione dei non terminali |
| H-Minimax | $\text{Eval}(s)$ se $\text{CutOffTest}(s,d)$; altrimenti max/min su $\text{H-Minimax}(\cdot,d+1)$ |
| Eval | economica, ordina i terminali come $\text{Utility}$, correlata con la probabilità di vittoria |
| Eval tipica | $\sum_iw_if_i(s)$; scacchi: pedone 1, cavallo/alfiere 3, torre 5, regina 9 |
| Cutoff | profondità fissa; **iterative deepening**; **stati quiescenti** |
| Esempi | Chinook (dama, 1994), Deep Blue (1997), AlphaGo (2016) |

### Giochi stocastici

| | Regola |
|---|---|
| Nodi | MAX, MIN, **chance** |
| ExpectMinimax (chance) | $\sum_rP(r)\cdot\text{ExpectMinimax}(\text{Result}(s,r))$ |
| Adversarial vs chance | caso peggiore vs caso medio |
| Valori | **esatti**: invarianti solo per trasformazioni lineari positive $av+b$, $a>0$ |
| Dadi (2) | 6 doppi $\tfrac1{36}$ + 15 altri $\tfrac1{18}$ = 21 lanci distinti |
| Backgammon | $20\cdot(21\cdot20)^3\approx10^9$ a profondità 4 |
| Complessità | $O(b^m\cdot n^m)$ |
| Alpha-beta | molto meno efficace |
| TD-Gammon | profondità 2 + Eval appresa |

### Esempi da ricordare

| | Dati |
|---|---|
| Albero a 2 ply | foglie $(3,12,8),(2,4,6),(14,5,2)$ ⟹ $B=3,C=2,D=2$, $A=3$, mossa $a_1$ |
| Alpha-beta sullo stesso albero | 7 foglie su 9 (potate $4,6$) |
| Moneta (slide 43) | chance sx $=3$, dx $=-1$ ⟹ $3$ |
| Non uniforme (slide 44) | $a_1=0.9\cdot2+0.1\cdot3=2.1$; $a_2=0.9\cdot1+0.1\cdot4=1.3$ |
| Trasf. non lineare | foglie ×10 / 400: $a_1=21$, $a_2=40.9$ ⟹ cambia la scelta |
| Denaro | (a) $1.0\,M€$, (b) $1.5\,M€$ ⟹ ExpectMinimax sceglie (b) |
| Generalità stocastici | foglie $10,10,9,100$: minimax $10$, media $54.5$ |

## Domande tipiche d'esame

> [!question]- Cos'è un gioco come problema di ricerca? Quali componenti?
> $S_0$, $\text{Player}$, $\text{Actions}$, $\text{Result}$, $\text{TerminalTest}$, $\text{Utility}$. Definiscono ricorsivamente l'albero di gioco. Vedi [[01 Giochi e game tree]].

> [!question]- Definisci il valore minimax e spiega perché è la strategia ottima.
> Utilità se terminale; max tra i figli per MAX; min per MIN. Massimizza il caso peggiore contro un avversario ottimo. Vedi [[02 Min-Max Search]].

> [!question]- Applica Minimax e Alpha-Beta a un albero dato e indica i tagli.
> Dopo ogni foglia aggiorna $v$, $\alpha$/$\beta$; taglia in MAX se $v\ge\beta$, in MIN se $v\le\alpha$. Esempio: foglie $(3,12,8),(2,4,6),(14,5,2)$ ⟹ valore $3$, potate $4$ e $6$. Vedi [[03 Alpha-Beta Pruning]].

> [!question]- Quanto migliora alpha-beta? Da cosa dipende?
> Dall'ordinamento delle mosse: $O(b^{m/2})$ con ordinamento perfetto (profondità raddoppiata), $O(b^{3m/4})$ casuale. Non cambia il risultato.

> [!question]- Come si gioca con risorse limitate? Cos'è una funzione di valutazione e cosa sono gli stati quiescenti?
> Cutoff a profondità $d$ e $\text{Eval}(s)$ al posto dell'utilità (di solito somma lineare pesata di feature); $\text{Eval}$ si applica solo a stati quiescenti, espandendo gli altri. Vedi [[04 Ricerca con risorse limitate e funzioni di valutazione]].

> [!question]- Cos'è ExpectMinimax? Perché i valori esatti contano?
> Aggiunge nodi chance che calcolano la media pesata. Le medie non sono invarianti per trasformazioni monotone ma solo per quelle lineari positive. Vedi [[05 Giochi stocastici - ExpectMinimax]].

> [!question]- Perché il denaro non è sempre una buona utilità?
> La preferenza non è lineare nel denaro (avversione al rischio): ExpectMinimax sceglie (b) $1.5\,M€$ ma una persona può preferire (a) sicuro; l'utilità deve riflettere le preferenze.

> [!question]- Perché alpha-beta è meno efficace nei giochi stocastici?
> I nodi chance moltiplicano il branching e i valori attesi non permettono tagli così netti; complessità $O(b^mn^m)$.

> [!question]- Confronta Minimax e AND-OR search.
> Stessa struttura: MAX = OR, MIN = AND; la soluzione è una strategia/contingency plan.
