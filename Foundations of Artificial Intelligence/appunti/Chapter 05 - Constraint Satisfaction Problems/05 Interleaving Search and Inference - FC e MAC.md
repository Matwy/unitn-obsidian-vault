---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 05 – Interleaving search and inference: FC e MAC
Slide: [[HANDOUTS-05-CSPs.pdf#page=55|slide 43]] → [[HANDOUTS-05-CSPs.pdf#page=68|slide 45]] · [[00 Indice Chapter 05|↑ Indice]]

## Idea ([[HANDOUTS-05-CSPs.pdf#page=56|slide 44]])
**Dopo ogni scelta** (assegnamento) si **inferiscono** nuove riduzioni di dominio sulle altre variabili:
- si **scoprono prima** le inconsistenze;
- si **riduce lo spazio di ricerca**;
- si possono produrre **domini unitari** (scelte deterministiche) che vengono restituite come assegnamenti (le "**inferences**" di `BACKTRACK`).

> [!important] Compromesso efficacia vs efficienza

| Strategia | Costo | Cosa garantisce |
|---|---|---|
| **Forward checking** | **economico** | arc consistency solo per le coppie (assegnata, non assegnata) |
| **AC-3** completo | più costoso | arc consistency di **tutte** le coppie |
| **MAC** (*Maintaining Arc Consistency*) | via di mezzo | arc consistency propagata **dopo ogni assegnamento**, partendo dai soli archi rilevanti |

### MAC
Dopo che $X_i$ è stata assegnata, si **lancia AC-3 solo con gli archi** $(X_j,X_i)$ tali che $X_j$ è un **vicino non assegnato** di $X_i$ (poi la coda si estende da sola come in AC-3).

⟹ **molto più efficace** del forward checking, ma **più costoso**.

> [!tip] Relazione tra i due
> Il forward checking è il caso speciale di MAC in cui **si fa solo il primo giro** (gli archi iniziali) **senza ripropagare** le modifiche ai vicini dei vicini. MAC continua finché non c'è più nulla da riconsiderare.

## Esempio: backtracking con forward checking sulle 4-queens ([[HANDOUTS-05-CSPs.pdf#page=68|slide 45]])
$X_i$ = colonna della regina sulla riga $i$, domini $\{1,2,3,4\}$. Ordine: $X_1,X_2,X_3,X_4$; valori in ordine crescente.

| Passo | Domini dopo l'assegnamento (FC) | Esito |
|---|---|---|
| $X_1=1$ | $X_2\{3,4\}$, $X_3\{2,4\}$, $X_4\{2,3\}$ | ok |
| $X_2=3$ | $X_3\{\}$ (2 e 4 attaccati in diagonale; 3 in colonna) | **dominio vuoto** ⟹ backtrack |
| $X_2=4$ | $X_3\{2\}$, $X_4\{3\}$ | ok |
| $X_3=2$ | $X_4\{\}$ (3 attaccato in diagonale) | **dominio vuoto** ⟹ backtrack |
| $X_2,X_3$ esauriti | – | **backtrack su $X_1$**: $X_1=1$ non porta a soluzioni |
| $X_1=2$ | $X_2\{4\}$, $X_3\{1,3\}$, $X_4\{1,3,4\}$ | ok |
| $X_2=4$ | $X_3\{1\}$, $X_4\{1,3\}$ | ok |
| $X_3=1$ | $X_4\{3\}$ | ok |
| $X_4=3$ | – | **soluzione**: $(X_1,X_2,X_3,X_4)=(2,4,1,3)$ |

> [!info] Cosa mostra l'esempio
> - Il FC **evita** di scoprire il fallimento solo quando si prova $X_4$: già dopo $X_2=3$ si vede che $X_3$ non ha più valori.
> - Le slide animano esattamente la parte "dopo aver provato $X_2=4$, $X_3=2$, fallito e fatto backtrack, assegno $X_1=2$".
> - Con **MRV** dopo $X_2=4$ si sceglierebbe subito la variabile con un solo valore ($X_3$ con $\{1\}$, oppure $X_4$ con $\{1,3\}$ ⟹ $X_3$).

## Autoverifica
> [!question]- Perché interleaving search e inference?
> Dopo ogni assegnamento le inferenze riducono i domini: scoprono prima i fallimenti, riducono lo spazio di ricerca e producono scelte deterministiche.

> [!question]- Differenza tra forward checking e MAC?
> FC garantisce arc consistency solo tra assegnate e non assegnate ed è economico; MAC lancia AC-3 dai vicini non assegnati della variabile assegnata e propaga a catena: più efficace e più costoso.

> [!question]- Da quali archi parte MAC dopo aver assegnato $X_i$?
> Dagli archi $(X_j,X_i)$ con $X_j$ vicino non assegnato di $X_i$.

> [!question]- Nelle 4-queens con $X_1=1$, quali domini restano per $X_2,X_3,X_4$?
> $X_2\{3,4\}$, $X_3\{2,4\}$, $X_4\{2,3\}$.
