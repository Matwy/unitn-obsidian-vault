---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
  - prerequisiti
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 05
[[00 Indice Chapter 05|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 05 dà per scontati: i **tipi di rappresentazione dello stato** (Ch. 02), **DFS** e il concetto di **euristica** ([[00 Indice FAI Chapter 03|Chapter 03]]), la **local search** ([[00 Indice Chapter 04|Chapter 04]]), un po' di **teoria dei grafi** e le **relazioni binarie**. Ogni sezione indica **dove viene usata**.

---

## 0. L'idea di tutto il capitolo, senza formule
Finora lo stato era una **scatola nera** ("atomic"): l'algoritmo sapeva solo se è goal e quali sono i successori. Qui lo stato ha una **struttura**: è un insieme di **variabili** a cui assegno **valori**, e il goal è "tutti i vincoli sono rispettati". Sapere *quali* variabili e *quali* vincoli ci sono permette di **ragionare**: se la regione A è rossa, la vicina B **non può** esserlo, e lo scarto subito, **senza provarlo**. Questo ragionamento si chiama **inferenza** (o propagazione dei vincoli).

> [!example] Sudoku
> Se in una riga c'è già un 5, nessun'altra casella di quella riga può essere 5. Quando una casella resta con **un solo** valore possibile, la riempi: è esattamente quello che fai tu risolvendo il sudoku, ed è quello che fa questo capitolo.

---

## 1. Rappresentazioni dello stato (Chapter 02) ⚠️
*Usato in [[01 CSP - definizioni ed esempi]].*

| Rappresentazione | Stato = | Esempio |
|---|---|---|
| **Atomic** | scatola nera senza struttura | nodo del grafo in Romania |
| **Factored** | **vettore di valori di attributi** | un assegnamento $\{WA=red, NT=green,\dots\}$ |
| **Structured** | oggetti con attributi e **relazioni** | logica del primo ordine (più avanti) |

Più si va verso "structured", più aumenta **potere espressivo** e **complessità computazionale**. I CSP usano la **factored**.

---

## 2. Ripasso da Chapter 03 e 04 ⚠️
- **DFS** ([[07 Depth-First Search e Backtracking]]): espande il nodo più profondo, memoria $O(bm)$, "backtracking" = tornare indietro quando si è bloccati. Il **backtracking search** di questo capitolo è una DFS sugli assegnamenti parziali (*usato in* [[04 Backtracking Search e euristiche]]).
- **Euristica**: regola pratica che **guida** la ricerca senza garanzie. Qui ne servono di **generali**, che valgono per qualunque CSP (MRV, degree, least constraining value).
- **Local search** ([[01 Local Search - idee generali]], [[02 Hill-Climbing]]): stato **completo** corrente, mosse tra vicini, funzione da minimizzare. *Usato in* [[06 Local Search con CSP - Min-Conflicts]]: il CSP è un caso speciale con "funzione obiettivo" = numero di vincoli violati.
- **N-queens**: già visto come esempio di local search; qui lo si formula come CSP.

---

## 3. Relazioni e grafi (minimo indispensabile)
*Usato in [[02 Constraint Propagation - Node e Arc Consistency]], [[07 Sfruttare la struttura dei CSP]].*

| Concetto | Significato | Esempio |
|---|---|---|
| **Relazione binaria** su $D_i\times D_j$ | insieme di **coppie ammesse** | "$\neq$" su $\{r,g\}$: $\{(r,g),(g,r)\}$ |
| **Arco** (orientato) $(X_i,X_j)$ | "la coppia di variabili vista da $X_i$" | gli archi $(A,B)$ e $(B,A)$ sono **diversi** |
| **Grafo non orientato** | nodi + archi senza direzione | grafo dei vincoli |
| **Albero** | grafo **connesso senza cicli** | $n$ nodi ⟹ $n-1$ archi |
| **Radice / padre / figlio** | in un albero orientato dalla radice | usati dall'algoritmo per alberi |
| **Componente connessa** | gruppo di nodi raggiungibili tra loro | Tasmania è separata dalla terraferma |
| **Ordinamento topologico** | nodi ordinati in modo che il padre preceda i figli | dalla radice alle foglie |
| **Vicini** (*neighbours*) | variabili legate da un vincolo | $SA$ ha 5 vicini nella mappa |

> [!tip] Perché archi *orientati*?
> L'arc consistency è **asimmetrica**: "ogni valore di $X_i$ ha un supporto in $X_j$" non implica il viceversa. Per questo si lavora con **entrambe** le direzioni $(X_i,X_j)$ e $(X_j,X_i)$.

---

## 4. Notazione e calcolo veloce
- $d$ = dimensione del dominio, $n$ = numero di variabili. Assegnamenti completi: $d^n$ (**esponenziale**).
- $n!$ (fattoriale) = numero di modi di ordinare $n$ oggetti: $3!=6$. *Usato in* [[07 Sfruttare la struttura dei CSP]] (permutazioni dei colori).
- $\neq$ si legge "diverso"; $\text{AllDiff}(X_1,\dots,X_k)$ = "tutti diversi tra loro" = $\binom{k}{2}$ vincoli $X_i\neq X_j$.
- $\forall$ "per ogni", $\exists$ "esiste": "$\forall d_i\ \exists d_j$" = "ogni valore di $X_i$ ha **almeno un** valore compatibile in $X_j$".

---

## 5. Mini-dizionario inglese → italiano

| Inglese (slide) | Italiano |
|---|---|
| CSP | problema di soddisfacimento di vincoli |
| variable / domain / constraint | variabile / dominio / vincolo |
| scope / relation | ambito (variabili coinvolte) / relazione ammessa |
| assignment (complete / partial) | assegnamento (completo / parziale) |
| consistent (legal) | consistente (che non viola vincoli) |
| solution | soluzione = completo **e** consistente |
| constraint graph | grafo dei vincoli |
| unary / binary / global constraint | vincolo unario / binario / globale |
| soft (preference) constraint | vincolo debole (preferenza) |
| COP | problema di ottimizzazione con vincoli |
| constraint propagation / inference | propagazione dei vincoli / inferenza |
| node / arc / path consistency | consistenza di nodo / arco / cammino |
| forward checking | controllo in avanti |
| MRV, fail-first | variabile con meno valori rimasti |
| degree heuristic | variabile con più vincoli su non assegnate |
| least constraining value | valore che esclude meno scelte ai vicini |
| min-conflicts | minimo numero di conflitti |
| cycle cutset | insieme di variabili che spezza i cicli |
| symmetry breaking | rottura delle simmetrie |
| backtrack | tornare indietro |

---

## 6. Checklist: sei pronto?
> [!question]- Cos'è una rappresentazione factored?
> Lo stato è un **vettore di valori di attributi** (variabili con valori), non una scatola nera.

> [!question]- Perché l'arco $(A,B)$ è diverso da $(B,A)$?
> Perché "ogni valore di $A$ ha un supporto in $B$" e "ogni valore di $B$ ha un supporto in $A$" sono condizioni distinte.

> [!question]- Quanti assegnamenti completi ha un CSP con $n=10$ variabili booleane?
> $2^{10}=1024$.

> [!question]- Quanti vincoli binari equivale a $\text{AllDiff}(X_1,\dots,X_9)$?
> $\binom{9}{2}=36$ vincoli $X_i\neq X_j$.

> [!question]- Cos'è un albero e quanti archi ha con $n$ nodi?
> Grafo connesso senza cicli; $n-1$ archi.
