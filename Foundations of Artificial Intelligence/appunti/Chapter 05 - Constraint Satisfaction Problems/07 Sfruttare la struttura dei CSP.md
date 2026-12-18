---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 07 – Sfruttare la struttura dei CSP
Slide: [[HANDOUTS-05-CSPs.pdf#page=73|slide 50]] → [[HANDOUTS-05-CSPs.pdf#page=80|slide 57]] · [[00 Indice Chapter 05|↑ Indice]]

## Partizionare i CSP: "divide et impera" ([[HANDOUTS-05-CSPs.pdf#page=74|slide 51]])
**Idea** (quando applicabile): **partizionare un CSP in CSP indipendenti**.
- Si identificano le **componenti (fortemente) connesse** del grafo dei vincoli, es. con l'algoritmo di **Tarjan** (lineare!).
- Esempio: **Tasmania** e la **terraferma** sono sottoproblemi indipendenti.

> [!example] Quanto si risparmia
> Partizionare un CSP con $n$ variabili in $n/c$ CSP da $c$ variabili ciascuno: da $d^n$ a $\frac{n}{c}\cdot d^c$ passi nel caso peggiore.
> Con $n=80$, $d=2$, $c=20$: da $2^{80}\approx10^{24}$ a $4\cdot2^{20}\approx4\cdot10^6$.
> A 10 milioni di passi/s: da **miliardi di anni** a **0.4 s**.

## CSP strutturati ad albero ([[HANDOUTS-05-CSPs.pdf#page=75|slide 52]])
> [!important] Teorema
> Se il grafo dei vincoli **non ha cicli**, il CSP si risolve in $O(n\,d^2)$ nel **caso peggiore**.
> (I CSP generali: $O(d^n)$.)

### Algoritmo
1. Scegli una variabile come **radice** e ordina le variabili dalla **radice alle foglie** (ordinamento topologico) $X_1,\dots,X_n$.
2. **Per $j=n$ fino a $2$**: applica `MAKE-ARC-CONSISTENT(PARENT(X_j), X_j)` (rende il **padre** arc-consistent rispetto al **figlio**, partendo dalle foglie).
3. (Se nessun dominio è vuoto) **per $j=2$ fino a $n$**: assegna $X_j$ in modo **consistente con $\text{PARENT}(X_j)$**.

> [!info] Perché funziona, senza backtracking
> - Dopo il passo 2, ogni valore rimasto di un padre ha **almeno un supporto** in ogni figlio. Quindi quando assegno la radice con un valore qualunque residuo, trovo **sempre** un valore compatibile per ogni figlio, e così via a scendere ⟹ **nessun backtracking**.
> - Complessità: $n-1$ archi, ognuno controllato una volta con un costo $O(d^2)$ ⟹ $O(n\,d^2)$.
> - L'ordine **foglie → radice** conta: se rendessi consistenti gli archi dalla radice in giù, un'eliminazione sul figlio potrebbe invalidare il padre già "sistemato".

([[HANDOUTS-05-CSPs.pdf#page=76|slide 53]]: esempio grafico dell'algoritmo)

## CSP quasi-alberi: cutset conditioning ([[HANDOUTS-05-CSPs.pdf#page=77|slide 54]])
1. Identifica un (piccolo) **cycle cutset** $S$: insieme di variabili tale che, **rimuovendole**, il grafo restante è un **albero**.
	- trovare il cutset **minimo** è **NP-hard**; esistono tecniche approssimate veloci.
2. **Per ogni assegnamento consistente** alle variabili in $S$:
	- (a) rimuovi dai domini delle variabili restanti i valori **inconsistenti** con l'assegnamento di $S$;
	- (b) applica l'**algoritmo per CSP ad albero** al resto.
3. Con $c=\lvert S\rvert$ il tempo è
$$
O\big(d^{\,c}\cdot (n-c)\,d^2\big)
$$
⟹ molto minore di $d^n$ se $c$ è piccolo.

> [!tip] Lettura della formula
> $d^c$ = quanti assegnamenti di $S$ devo provare; per ognuno risolvo un albero di $n-c$ nodi in $O((n-c)d^2)$.

([[HANDOUTS-05-CSPs.pdf#page=78|slide 55]]: esempio di cutset conditioning; [[HANDOUTS-05-CSPs.pdf#page=79|slide 56]]: esercizio di 3-colorazione da risolvere con cutset conditioning.)

> [!example] Esempio mappa
> Nel grafo dell'Australia, $SA$ è collegato a tutti gli altri nodi della terraferma. Se assegno $SA$ (cutset $S=\{SA\}$, $c=1$) il resto ($WA,NT,Q,NSW,V$) forma un **albero (catena)** e Tasmania è isolata: provo i 3 colori di $SA$, e per ognuno risolvo un albero in $O(n d^2)$.

## Rompere le simmetrie sui valori ([[HANDOUTS-05-CSPs.pdf#page=80|slide 57]])
- **Value symmetry**: con dominio di dimensione $n$ e **senza vincoli unari**, **ogni soluzione ha $n!$ soluzioni** ottenute **permutando i nomi dei valori**. Es. 3-coloring: $3!=6$ permutazioni per ogni soluzione.
- **Symmetry breaking**: si aggiungono vincoli tali che **una sola** delle $n!$ soluzioni equivalenti sia ammessa ⟹ si riduce lo spazio di ricerca di un fattore $n!$.
- Come: **ordine sui valori** (es. $red<blue<green$) e vincoli d'ordine su $n$ variabili tali che $x_i<x_j$ (es. $WA<NT<SA$) ⟹ **una sola** soluzione su $n!$.

> [!example] 3-colorazione di $WA,NT,SA$ (mutuamente adiacenti)
> Tutte le 6 assegnazioni sono permutazioni dei colori. Imponendo $WA<NT<SA$ con $red<blue<green$ resta solo $(WA,NT,SA)=(red,blue,green)$.

## Autoverifica
> [!question]- Come si sfrutta una componente connessa indipendente?
> Si risolvono separatamente i sottoproblemi: $\tfrac{n}{c}d^c$ invece di $d^n$.

> [!question]- Complessità di un CSP ad albero e perché?
> $O(nd^2)$: si rende arc-consistent ogni arco padre-figlio dalle foglie alla radice, poi si assegna dalla radice alle foglie senza backtracking.

> [!question]- Perché si parte dalle foglie e si risale?
> Così ogni valore rimasto del padre ha supporto in ogni figlio; l'assegnamento successivo dalla radice in giù non fallisce mai.

> [!question]- Cos'è un cycle cutset e qual è il costo del cutset conditioning?
> Insieme di variabili la cui rimozione lascia un albero. Costo $O(d^c(n-c)d^2)$, con $c$ la dimensione del cutset; trovare il minimo è NP-hard.

> [!question]- Cos'è la value symmetry e come si rompe?
> Ogni soluzione ha $n!$ varianti per permutazione dei valori; si aggiungono vincoli d'ordine tra variabili ($WA<NT<SA$) per tenerne una sola.
