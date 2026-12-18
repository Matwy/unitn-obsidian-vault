---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 03 – Path consistency e $k$-consistency
Slide: [[HANDOUTS-05-CSPs.pdf#page=42|slide 32]] → [[HANDOUTS-05-CSPs.pdf#page=46|slide 34]] · [[00 Indice Chapter 05|↑ Indice]]

## Path consistency ([[HANDOUTS-05-CSPs.pdf#page=42|slide 32]])
> [!info] Definizione
> Una coppia $\{X_i,X_j\}$ è **path-consistent rispetto a** una terza variabile $X_m$ sse, **per ogni** assegnamento $\{X_i=a,X_j=b\}$ **consistente** con i vincoli su $\{X_i,X_j\}$, **esiste** un valore per $X_m$ che soddisfa i vincoli su $\{X_i,X_m\}$ **e** $\{X_m,X_j\}$.

- **Propagazione**: rimuovi i valori che non sono path-consistent con qualche coppia di altre variabili.
- Algoritmo: **PC-2**, generalizzazione di AC-3.

> [!tip] Intuizione
> Arc consistency guarda **una variabile alla volta**. Path consistency guarda **coppie** e chiede se si possono **estendere** a una terza.

## $k$-consistency
> [!info] Definizione
> Un CSP è **$k$-consistent** sse, per ogni insieme di **$k-1$ variabili** e per ogni **assegnamento consistente** a quelle variabili, si può **sempre** assegnare un valore consistente a **qualunque altra** $k$-esima variabile.

| $k$ | Nome |
|---|---|
| 1 | **node consistency** |
| 2 | **arc consistency** |
| 3 | **path consistency** |

- **$k$-consistency propagation**: rimuovi i valori non $k$-consistenti con qualche $(k-1)$-upla di altre variabili.
- **Tempo e spazio** crescono **esponenzialmente** con $k$ ⟹ si usa raramente oltre $k=2$ (o 3).

## Arc vs. path consistency: esempi ([[HANDOUTS-05-CSPs.pdf#page=45|slide 33]]–[[HANDOUTS-05-CSPs.pdf#page=46|34]])

### Esempio 1: si inferisce un assegnamento
Triangolo $X_1,X_2,X_3$ con vincoli "diversi" a coppie e domini:
- $D_1=\{red,blue,green\}$, $D_2=\{red,blue\}$, $D_3=\{red,blue\}$.

**Cosa possiamo dire su $X_1$?** $X_2$ e $X_3$ sono diversi e hanno solo $\{red,blue\}$ ⟹ usano **entrambi** i colori red e blue (in qualche ordine) ⟹ $X_1$ **non può** essere né red né blue ⟹ si **eliminano red e blue da $D_1$** ⟹ si **inferisce $X_1=green$**.

| Tecnica | Lo scopre? | Perché |
|---|---|---|
| **Arc consistency** | **NO** | ogni valore di $X_1$ ha un supporto in $X_2$ **da solo** (e in $X_3$ da solo): il vincolo **congiunto** non si vede guardando una coppia |
| **Path consistency** | **SÌ** | ragiona sulla coppia $\{X_2,X_3\}$ e sull'impatto su $X_1$ |

### Esempio 2: si scopre l'inconsistenza
Triangolo con vincoli "diversi" e **tutti i domini** $=\{red,blue\}$ (due colori per tre nodi mutuamente adiacenti).

- La tripla è **inconsistente** (servono 3 colori).
- **Arc consistency**: **NO**, non lo rileva (ogni valore ha supporto nei singoli vicini).
- **Path consistency**: **SÌ**, lo rileva.

> [!important] Morale
> Arc consistency è **incompleta** come test di soddisfacibilità: un CSP arc-consistent può comunque non avere soluzione. Livelli di consistenza più alti rilevano più fallimenti ma costano **esponenzialmente** di più: c'è un compromesso **efficacia vs efficienza** (vedi [[05 Interleaving Search and Inference - FC e MAC]]).

## Autoverifica
> [!question]- Definisci la path consistency.
> $\{X_i,X_j\}$ è path-consistent rispetto a $X_m$ se ogni assegnamento consistente $(a,b)$ si estende a un valore di $X_m$ compatibile con entrambi.

> [!question]- Che cos'è la $k$-consistency e a cosa corrispondono $k=1,2,3$?
> Ogni assegnamento consistente di $k-1$ variabili si estende a una qualunque $k$-esima. $k=1$ node, $k=2$ arc, $k=3$ path consistency.

> [!question]- Costo della $k$-consistency?
> Tempo e spazio esponenziali in $k$.

> [!question]- Triangolo con $D_1=\{r,b,g\}$, $D_2=D_3=\{r,b\}$, tutti diversi: cosa si inferisce e chi lo scopre?
> $X_1=g$. L'arc consistency non lo scopre, la path consistency sì.

> [!question]- Triangolo con tutti i domini $\{r,b\}$: arc e path consistency?
> È inconsistente (servono 3 colori). Solo la path consistency lo rileva.
