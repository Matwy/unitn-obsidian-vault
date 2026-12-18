---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
  - ripasso
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 99 – Formulario e domande d'esame (Chapter 05)
[[00 Indice Chapter 05|↑ Indice]]

## Formulario

### Definizioni

| | Definizione |
|---|---|
| CSP | $\langle X,D,C\rangle$: variabili, domini non vuoti, vincoli $\langle\text{scope},\text{rel}\rangle$ |
| Assegnamento | complete / partial; **consistent** = non viola vincoli |
| Soluzione | assegnamento **completo e consistente** |
| COP | CSP + funzione obiettivo da ottimizzare |
| Vincoli | unari, binari, ordine superiore (ipergrafi), globali (`AllDiff`), soft |
| Riduzione | ogni vincolo $k$-ario ⟹ binari con variabili ausiliarie |
| Grafo dei vincoli | nodi = variabili, archi = vincoli binari |
| Assegnamenti completi | $d^n$ |

### Consistenza

| Livello | Definizione | Algoritmo |
|---|---|---|
| **Node** (1) | ogni valore soddisfa i vincoli unari | filtro sui domini |
| **Arc** (2) | $\forall d_i\in D_i\ \exists d_j\in D_j$ che soddisfa i vincoli su $\{X_i,X_j\}$ | **AC-3**: $O(c\,d^3)$; AC-4: $O(c\,d^2)$ ma peggiore in media |
| **Path** (3) | ogni assegnamento consistente di $\{X_i,X_j\}$ si estende a $X_m$ | **PC-2** |
| **$k$-consistency** | ogni assegnamento consistente di $k-1$ variabili si estende a una $k$-esima | esponenziale in $k$ |
| Forward checking | arc consistency solo (assegnata → non assegnata) | economico; non ricontrolla i vicini |
| MAC | AC-3 dagli archi $(X_j,X_i)$, $X_j$ vicino non assegnato di $X_i$ | più forte e più costoso del FC |

> [!tip] Forza crescente
> FC < arc consistency (AC-3/MAC) < path consistency < $k$-consistency, ma anche **costo** crescente. Arc consistency **non** rileva tutte le inconsistenze (triangolo a 2 colori).

### Backtracking search

| | Regola |
|---|---|
| Algoritmo | DFS + una variabile per livello + test incrementale dei vincoli |
| Commutatività | ordine di assegnamento irrilevante ⟹ si considera una variabile per passo |
| **MRV** (fail-first) | variabile con **meno valori legali**; dominio vuoto ⟹ fail subito, singleton ⟹ scelta deterministica |
| **Degree** | variabile con più vincoli su non assegnate; **tie-breaker di MRV** |
| **LCV** | valore che **esclude meno valori** ai vicini |
| Interleaving | `INFERENCE` dopo ogni assegnamento: FC o MAC |
| MRV+degree+LCV | permettono di risolvere 1000-queens |

### Local search

| | Regola |
|---|---|
| Stato | assegnamento **completo**, anche inconsistente |
| Mossa | cambia il valore di **una** variabile |
| **Min-conflicts** | variabile in conflitto **a caso**; valore con **minimo numero di conflitti** |
| Varianti | pesi adattivi, random walk, SA, GA, tabu search |
| 8-queens | ~2 passi; 1000-queens in pochi minuti |

### Struttura

| | Risultato |
|---|---|
| Componenti indipendenti | $d^n\to\frac nc d^c$; es. $n=80,d=2,c=20$: $10^{24}\to4\cdot10^6$ |
| **Albero** | $O(nd^2)$: arc-consistency foglie→radice, assegnamento radice→foglie, **nessun backtracking** |
| Cycle cutset ($c=\lvert S\rvert$) | $O(d^c\,(n-c)\,d^2)$; minimo cutset NP-hard |
| Value symmetry | $n!$ soluzioni equivalenti ⟹ vincoli d'ordine ($WA<NT<SA$) ⟹ fattore $n!$ di riduzione |

### Esempi da ricordare

| | Dati |
|---|---|
| Mappa | 7 variabili, 3 colori; $T$ indipendente; $SA$ ha 5 vicini |
| AC-3 mappa | $WA=red,Q=green$: $NSW\to\{red\}$, $V\to\{g,b\}$, $D_{SA}\to\{\}$ ⟹ fail |
| Triangolo $D_1=\{r,b,g\},D_2=D_3=\{r,b\}$ | path consistency inferisce $X_1=g$, arc no |
| 4-queens (FC) | soluzione $(2,4,1,3)$; $X_1=1$ fallisce |
| Cryptarithmetic | $714+714=1428$ ($F=1,T=7,U=2,W=1,R=8,O=4$) |

## Domande tipiche d'esame

> [!question]- Definisci un CSP, una soluzione e distingui assegnamento completo, parziale, consistente.
> CSP = $\langle X,D,C\rangle$. Soluzione = completo e consistente. Completo: tutte le variabili assegnate; parziale: alcune; consistente: nessun vincolo violato.

> [!question]- Perché la formulazione delle $N$-regine con una variabile per riga è migliore di quella con $N^2$ variabili booleane?
> Meno variabili, riga implicita, vincoli impliciti invece di espliciti; molto più efficiente. Vedi [[01 CSP - definizioni ed esempi]].

> [!question]- Cos'è l'arc consistency e come funziona AC-3?
> Ogni valore di $D_i$ ha un supporto in $D_j$. AC-3 tiene una coda di archi, `REVISE` elimina i valori senza supporto e, se $D_i$ cambia, rimette in coda $(X_k,X_i)$ per ogni vicino $X_k\ne X_j$; si ferma con coda vuota o dominio vuoto. $O(cd^3)$. Vedi [[02 Constraint Propagation - Node e Arc Consistency]].

> [!question]- Differenza tra forward checking e arc-consistency propagation?
> FC propaga solo dalle variabili assegnate ai vicini non assegnati e non ricontrolla i vicini dei domini ridotti; l'arc consistency propaga a catena (anche dai singleton) e scopre fallimenti prima (es. $SA$ vs $NT$).

> [!question]- Mostra un caso in cui arc consistency non basta e path consistency sì.
> Triangolo con vincoli "$\neq$" e domini $D_1=\{r,b,g\}$, $D_2=D_3=\{r,b\}$: path consistency inferisce $X_1=g$. Oppure triangolo con tutti i domini $\{r,b\}$: inconsistente, visto solo dalla path consistency. Vedi [[03 Path Consistency e K-Consistency]].

> [!question]- Cos'è il backtracking search? Quali euristiche per variabile e valore?
> DFS sugli assegnamenti parziali, una variabile per livello, test incrementale. Variabile: MRV (tie-break degree). Valore: least constraining value. Vedi [[04 Backtracking Search e euristiche]].

> [!question]- Cosa significa MAC e perché è meglio del FC?
> Dopo ogni assegnamento si esegue AC-3 partendo dagli archi dei vicini non assegnati: propaga più riduzioni di dominio e rileva prima i fallimenti, al costo di più calcolo. Vedi [[05 Interleaving Search and Inference - FC e MAC]].

> [!question]- Spiega min-conflicts e dove si applica.
> Local search su assegnamenti completi: variabile in conflitto a caso, valore con minimo numero di conflitti. Molto efficace su N-queens. Vedi [[06 Local Search con CSP - Min-Conflicts]].

> [!question]- Come si risolve un CSP ad albero in $O(nd^2)$? E uno quasi-albero?
> Arc consistency dalle foglie alla radice, poi assegnamento dalla radice alle foglie, senza backtracking. Quasi-albero: cutset conditioning, $O(d^c(n-c)d^2)$. Vedi [[07 Sfruttare la struttura dei CSP]].

> [!question]- Cos'è la value symmetry e come si elimina?
> Con $n$ valori ogni soluzione ha $n!$ equivalenti per permutazione dei valori; si aggiungono vincoli d'ordine tra variabili per tenerne una.

> [!question]- Esercizio: 4-queens con forward checking e $X_1=1$.
> $X_2\{3,4\}$, $X_3\{2,4\}$, $X_4\{2,3\}$; provando $X_2=3$ si svuota $X_3$; $X_2=4,X_3=2$ svuota $X_4$; $X_1=1$ fallisce. Con $X_1=2$ si trova $(2,4,1,3)$.
