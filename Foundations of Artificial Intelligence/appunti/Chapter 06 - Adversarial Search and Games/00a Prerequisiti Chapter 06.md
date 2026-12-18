---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
  - prerequisiti
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 06
[[00 Indice Chapter 06|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 06 dà per scontati: **ambienti multi-agente** (Ch. 02), **DFS** e **euristiche** (Ch. 03), **AND-OR search** (Ch. 04), e un po' di **valore atteso** e **funzioni monotone**. Ogni sezione indica **dove viene usata**.

---

## 0. L'idea di tutto il capitolo, senza formule
Finora l'ambiente era "neutro": l'agente pianificava da solo. Nei **giochi** c'è un **avversario** che sceglie le sue mosse **per batterti**: non basta trovare un cammino verso il goal, perché dopo ogni tua mossa l'avversario risponde. Devi allora costruire una **strategia**: "se faccio $a$ e lui fa $x$, io faccio $b$; se lui fa $y$, io faccio $c$…". Per sceglierla si assume che l'avversario giochi **al meglio**: scelgo la mossa il cui **risultato peggiore** (rispetto alle sue risposte) è il **migliore possibile**.

> [!example] Tris
> Giochi con la **X** e vuoi decidere dove mettere la prima X. Per ogni casella immagini la miglior risposta di O, poi la tua, ecc. Scegli la casella con il miglior esito **garantito**.

---

## 1. Ripasso dai capitoli precedenti ⚠️
- **Ambiente multi-agente** (Ch. 02): ci sono altri agenti che massimizzano una loro misura di performance **che dipende dalle mie azioni**. **Competitivo** (le misure sono in conflitto) vs **cooperativo**. *Usato in* [[01 Giochi e game tree]].
- **DFS** ([[07 Depth-First Search e Backtracking]]): visita in profondità, memoria $O(bm)$. Min-Max è una DFS. *Usato in* [[02 Min-Max Search]].
- **AND-OR search** ([[05 Azioni non deterministiche e AND-OR Search]]): nodi **OR** = io scelgo **una** azione; nodi **AND** = devo gestire **tutti** gli esiti. Min-Max è la stessa idea: **MAX = OR**, **MIN = AND**. *Usato in* [[02 Min-Max Search]].
- **Depth-limited search** ([[08 Depth-Limited, Iterative Deepening e Bidirectional]]): si taglia a profondità $\ell$; **iterative deepening** ripete con $\ell=0,1,2,\dots$. *Usato in* [[04 Ricerca con risorse limitate e funzioni di valutazione]].
- **Euristica**: stima di quanto uno stato sia buono ([[09 Informed Search e Greedy Best-First]]). Qui diventa la **funzione di valutazione** $\text{Eval}(s)$.

---

## 2. Matematica che serve

### 2.1 Max e min annidati
$\max(a,b,c)$ = il più grande, $\min$ il più piccolo. Min-Max alterna: $\max\big(\min(3,12,8),\ \min(2,4,6),\ \min(14,5,2)\big)=\max(3,2,2)=3$. *Usato in* [[02 Min-Max Search]], [[03 Alpha-Beta Pruning]].

### 2.2 Intervalli e $\pm\infty$
$[\alpha,\beta]$ = intervallo in cui può cadere il valore. $\alpha=-\infty$, $\beta=+\infty$ significano "nessuna informazione". $\alpha$ è un **limite inferiore**, $\beta$ un **limite superiore**. *Usato in* [[03 Alpha-Beta Pruning]].

### 2.3 Valore atteso
Se un evento ha esiti $r$ con probabilità $P(r)$ (con $\sum_rP(r)=1$), il **valore atteso** è $\sum_rP(r)\cdot v_r$: la **media pesata**. Es. moneta equa con payoff $2$ e $4$: $0.5\cdot2+0.5\cdot4=3$. *Usato in* [[05 Giochi stocastici - ExpectMinimax]].

### 2.4 Trasformazioni monotone e lineari
- **Monotona crescente** $g$: $x<y\Rightarrow g(x)<g(y)$ (conserva l'**ordine**). Es. $x\mapsto x^3$, $x\mapsto\log x$.
- **Lineare positiva**: $g(x)=ax+b$ con $a>0$ (conserva l'ordine **e le medie**).

> [!example] Perché la differenza è importante
> Due alternative con moneta equa: A dà $\{0,8\}$ (media $4$), B dà $\{5,5\}$ (media $5$) ⟹ **B è meglio**.
> Applico la trasformazione monotona $x\mapsto x^2$ (l'ordine di ogni valore resta lo stesso: $0<5<8\Rightarrow0<25<64$): A dà $\{0,64\}$ (media $32$), B dà $\{25,25\}$ (media $25$) ⟹ ora **A è meglio**.
> Per Min-Max basta l'**ordine** dei valori, quindi la scelta non cambia; con le **medie** sì. *Usato in* [[05 Giochi stocastici - ExpectMinimax]].

### 2.5 Ordini di grandezza
$b^m$ esplode: scacchi $b\approx35$, $m\approx100$ ⟹ $35^{100}\approx10^{154}$ (calcolo: $100\cdot\log_{10}35\approx154$). $b^{m/2}$ è la **radice quadrata**: $\sqrt{10^{154}}=10^{77}$. *Usato in* [[03 Alpha-Beta Pruning]].

---

## 3. Mini-dizionario inglese → italiano

| Inglese (slide) | Italiano |
|---|---|
| adversarial search / game | ricerca con avversario / gioco |
| MAX / MIN | giocatore che massimizza / minimizza |
| ply (half-move) | mossa di un singolo giocatore (mezza mossa) |
| zero-sum | a somma zero |
| perfect information | informazione perfetta (si vede tutto lo stato) |
| utility / payoff | utilità / vincita |
| terminal state | stato terminale |
| game tree | albero di gioco |
| strategy / policy | strategia / politica ($S\to A$) |
| minimax value | valore minimax |
| pruning / cut | potatura / taglio |
| move ordering / killer move | ordinamento delle mosse |
| evaluation function | funzione di valutazione |
| cutoff test | test di taglio |
| quiescent | quiescente (stabile) |
| horizon effect | effetto orizzonte |
| chance node | nodo di caso |
| expected value | valore atteso |
| backgammon | backgammon (gioco con dadi) |

---

## 4. Checklist: sei pronto?
> [!question]- Cosa differenzia una soluzione di un gioco da quella di un problema di ricerca classico?
> Una **strategia** (una mossa per ogni risposta possibile dell'avversario), non un cammino.

> [!question]- Cosa sono i nodi OR e AND nella AND-OR search?
> OR: scelgo una azione; AND: devo coprire tutti gli esiti possibili.

> [!question]- Quanto vale $\max(\min(3,12,8),\min(2,4,6),\min(14,5,2))$?
> $\max(3,2,2)=3$.

> [!question]- Valore atteso di una moneta equa con payoff $0$ e $-2$?
> $0.5\cdot0+0.5\cdot(-2)=-1$.

> [!question]- Cos'è una trasformazione monotona e quale conserva anche la media?
> Monotona: conserva l'ordine. Lineare positiva ($ax+b$, $a>0$): conserva ordine e medie.
