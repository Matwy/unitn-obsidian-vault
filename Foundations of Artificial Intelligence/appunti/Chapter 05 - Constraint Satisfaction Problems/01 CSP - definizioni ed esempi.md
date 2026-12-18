---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 01 – CSP: definizioni ed esempi
Slide: [[HANDOUTS-05-CSPs.pdf#page=5|slide 5]] → [[HANDOUTS-05-CSPs.pdf#page=20|slide 18]] · [[00 Indice Chapter 05|↑ Indice]]

## Idea ([[HANDOUTS-05-CSPs.pdf#page=5|slide 5]])
Rappresentazione **factored** (vedi [[00a Prerequisiti Chapter 05]]):
- lo **stato** è definito da un insieme di **variabili** con valori presi da **domini**;
- il **goal test** è un insieme di **vincoli** che specificano le combinazioni di valori ammesse per sottoinsiemi di variabili;
- un assegnamento è **goal** sse **verifica tutti i vincoli**.

> [!info] Perché è utile
> Gli algoritmi per CSP:
> - **sfruttano la struttura** degli stati;
> - usano **euristiche generali** (non specifiche del problema);
> - idea principale: **eliminare grandi porzioni dello spazio di ricerca in una volta sola**, individuando le combinazioni variabile/valore che violano i vincoli.

## Definizione formale ([[HANDOUTS-05-CSPs.pdf#page=6|slide 6]])
Un CSP è una tripla $\langle X, D, C\rangle$:

| Componente | Definizione |
|---|---|
| $X=\{X_1,\dots,X_n\}$ | insieme di **variabili** |
| $D=\{D_1,\dots,D_n\}$ | **domini** non vuoti, uno per variabile; $D_i=\{v_1,\dots,v_k\}$ |
| $C=\{C_1,\dots,C_m\}$ | **vincoli**: combinazioni ammesse di valori |

- Ogni vincolo $C_i=\langle \text{scope},\text{rel}\rangle$:
	- **scope** = tupla delle variabili coinvolte;
	- **rel** = relazione che definisce i valori ammessi. Può essere:
		- una **lista esplicita** di tutte le tuple ammesse (di solito scomodo);
		- una **relazione astratta** che supporta due operazioni: **test di appartenenza** di una tupla e **enumerazione** dei membri.
- Serve un **linguaggio** per esprimere le relazioni (es. $X_1\neq X_2$ invece di elencare coppie).

> [!example] Esempio: $\langle (X_1,X_2),\ X_1>X_2\rangle$ con $D=\{1,2,3\}$
> Forma esplicita: $\{(2,1),(3,1),(3,2)\}$. Forma astratta: "$X_1>X_2$" (test: $(3,1)\in$? sì).

## Stati, assegnamenti, soluzioni ([[HANDOUTS-05-CSPs.pdf#page=7|slide 7]])
- **Stato** = assegnamento di valori $\{X_i=v_i\}$ a **alcune o tutte** le variabili, con $v_i\in D_i$.

| Tipo di assegnamento | Significato |
|---|---|
| **Complete** (total) | **ogni** variabile ha un valore |
| **Partial** (incomplete) | **alcune** variabili hanno un valore |
| **Consistent** (legal) | **non viola** nessun vincolo |

> [!important] Soluzione
> **Soluzione** = assegnamento **consistente e completo**. Un CSP chiede di trovare **una** soluzione (o dire che non esiste).

- **COP** (*Constraint Optimization Problems*): CSP in cui si vuole una soluzione che **massimizza/minimizza una funzione obiettivo**.

## Esempi

### Sudoku ([[HANDOUTS-05-CSPs.pdf#page=9|slide 8]])
- **81 variabili** $X_{ij}$, $i=A..I$, $j=1..9$. **Dominio** $\{1,\dots,9\}$.
- Vincoli: `AllDiff` per ogni **riga**, per ogni **colonna**, per ogni **regione 3×3**.
	- In alternativa: una lunga lista di vincoli binari $X_{A1}\neq X_{A2}$, $X_{A1}\neq X_{A3}$, …
- **Soluzione**: assegnamento totale che soddisfa tutto (es. $X_{A1}=4, X_{A2}=8, X_{A3}=3,\dots$).

### Map-coloring ([[HANDOUTS-05-CSPs.pdf#page=11|slide 9]])
- **Variabili**: $WA, NT, Q, NSW, V, SA, T$ (regioni dell'Australia).
- **Domini** $D_i=\{red,green,blue\}$.
- **Vincoli**: regioni **adiacenti** con colori **diversi**.
	- esplicito: $\langle(WA,NT),\{(red,green),(red,blue),(green,red),\dots\}\rangle$;
	- implicito: $WA\neq NT$.
- **Soluzione**: $\{WA=red, NT=green, Q=red, NSW=green, V=red, SA=blue, T=green\}$.

### Constraint graph ([[HANDOUTS-05-CSPs.pdf#page=12|slide 10]])
Per un CSP **binario** si disegna il **grafo dei vincoli** (*constraint network*):
- **nodi** = variabili; **arco** tra due variabili che partecipano a un vincolo.

> [!tip] Perché serve
> Gli algoritmi usano la **struttura del grafo** per accelerare la ricerca. Esempio: nella mappa, **Tasmania non è collegata a nessuno** ⟹ è un **sottoproblema indipendente** (vedi [[07 Sfruttare la struttura dei CSP]]).

### Cryptarithmetic ([[HANDOUTS-05-CSPs.pdf#page=17|slide 15]])
$\;\;TWO+TWO=FOUR$

- **Variabili**: $F,T,U,W,R,O\in\{0,\dots,9\}$ più i **riporti** $C_1,C_2,C_3\in\{0,1\}$.
- **Vincoli**:

$$
\begin{cases}
O+O=R+10\cdot C_1\\
W+W+C_1=U+10\cdot C_2\\
T+T+C_2=O+10\cdot C_3\\
F=C_3,\quad F\neq0,\ T\neq0
\end{cases}
$$

- Una soluzione: $F=1,T=7,U=2,W=1,R=8,O=4$ ⟹ $714+714=1428$. Verifica: $4+4=8=R$ ($C_1=0$); $1+1+0=2=U$ ($C_2=0$); $7+7+0=14=4+10\cdot1$ ($C_3=1=F$) ✓.
- Le **colonne** sono vincoli **ternari/quaternari** (si disegnano come ipernodi, vedi sotto).

> [!warning] AllDiff
> Nel puzzle classico (AIMA) le lettere sono anche **tutte diverse**. Le slide elencano solo le equazioni e $F\neq0,T\neq0$, e la soluzione mostrata ha $F=W=1$: quindi **non** impone l'`AllDiff` tra le lettere. Se lo aggiungi, quella soluzione non vale più.

### Job-shop scheduling ([[HANDOUTS-05-CSPs.pdf#page=18|slide 16]])
Montaggio di un'auto: installare assi, ruote, serrare i bulloni, mettere i copricerchi, ispezione.
- **Variabili** $X_t$: **istante di inizio** del task $t$. **Dominio**: interi (unità di tempo).
- **Precedenza**: $X_T+\text{duration}_T\le X_{T'}$ ("$T$ precede $T'$"); es. $X_{axleA}+10\le X_{axleB}$.
- **Precedenza alternativa** (aritmetica + logica): $(X_T+d_T\le X_{T'})\ \lor\ (X_{T'}+d_{T'}\le X_T)$ = "non si sovrappongono, ma non importa l'ordine".

## Varietà di CSP ([[HANDOUTS-05-CSPs.pdf#page=13|slide 11]])

| Tipo di variabili | Caratteristiche |
|---|---|
| **Discrete, dominio finito** | $d$ valori ⟹ $d^n$ assegnamenti completi. Es. CSP booleani, **SAT** (NP-completo). Vincoli definibili enumerando le combinazioni (impraticabile) |
| **Discrete, dominio infinito** | infiniti assegnamenti completi (es. start day dei job). Serve un **linguaggio di vincoli** (es. $Start_1+5\le Start_3$). Vincoli **lineari**: risolvibili (NP-hard). **Non lineari**: **indecidibili** (es. $x^n+y^n=z^n$, $n>2$) |
| **Continue** (reali, razionali) | vincoli **lineari**: **tempo polinomiale** (programmazione lineare). **Non lineari**: risolvibili (es. Cylindrical Algebraic Decomposition) ma **molto difficili** |

> [!note] Lo stesso problema può avere **formulazioni diverse** come CSP.

### Esempio: N-Queens, due formulazioni ([[HANDOUTS-05-CSPs.pdf#page=14|slide 12]]–[[HANDOUTS-05-CSPs.pdf#page=15|13]])

| | Formulazione #1 | Formulazione #2 |
|---|---|---|
| Variabili | $X_{ij}$, $i,j=1..N$ ("c'è una regina in $(i,j)$") | $Q_k$, $k=1..N$ (**riga** $k$) |
| Dominio | $\{0,1\}$ | $\{1..N\}$ (**colonna** della regina) |
| Vincoli | **espliciti**: per ogni coppia sulla stessa riga/colonna/diagonale non entrambe 1 (tupla ammessa solo $(0,0),(0,1),(1,0)$) | **impliciti**: $\text{Nonthreatening}(Q_j,Q_{j+k})$ per ogni coppia di righe a distanza $k$ |
| Efficienza | molto inefficiente | **molto più efficiente** |

> [!info] Nella formulazione #2
> La **riga** è codificata dall'indice della variabile ⟹ il vincolo "stessa riga" è **automaticamente** soddisfatto (una regina per riga). Restano colonna e due diagonali: per le righe $j$ e $j+k$ (distanti $k$) deve valere
> - $Q_j\neq Q_{j+k}$ (stessa **colonna**);
> - $Q_j\neq Q_{j+k}+k$ (diagonale **discendente**);
> - $Q_j\neq Q_{j+k}-k$ (diagonale **ascendente**).
>
> Idea: due regine a distanza $k$ in verticale si attaccano in diagonale sse le colonne distano esattamente $k$.

## Varietà di vincoli ([[HANDOUTS-05-CSPs.pdf#page=16|slide 14]])

| Tipo | Definizione | Esempio |
|---|---|---|
| **Unari** | una sola variabile | $SA\neq green$ |
| **Binari** | coppie di variabili | $SA\neq WA$ |
| **Di ordine superiore** | $\ge3$ variabili; rappresentabili con **ipergrafi dei vincoli** (ipernodi = vincoli $n$-ari) | colonne del cryptarithmetic |
| **Globali** | numero **arbitrario** di variabili | $\text{AllDiff}(X_1,\dots,X_k)$ |
| **Di preferenza** (*soft*) | preferenze tra le soluzioni | "preferisco $WA$ rosso che blu o verde" |

- `AllDiff` è **compatto** e ha **routine specializzate**. Nota: dominio di dimensione massima $\ge k$, altrimenti `AllDiff` è **insoddisfacibile** (pigeonhole).
- Le **soft constraints** si codificano come **costi/ricompense** ⟹ **COP**, risolti con tecniche di ottimizzazione.

> [!tip] Remark: ridurre tutto a vincoli binari ([[HANDOUTS-05-CSPs.pdf#page=19|slide 17]])
> Ogni vincolo $k$-ario si può trasformare in un insieme di **vincoli binari** aggiungendo **variabili ausiliarie** (AIMA, esercizio 6.6).
> ⟹ molti solver lavorano **solo con vincoli binari**. D'ora in avanti (salvo diversa indicazione) **assumiamo CSP binari**. Due variabili che condividono un vincolo binario sono **vicine** (*neighbours*).

## CSP nel mondo reale ([[HANDOUTS-05-CSPs.pdf#page=20|slide 18]])
- **Task assignment** (chi insegna quale corso?), **timetabling** (quale lezione quando e dove?), **hardware configuration**, **transportation scheduling**, **factory scheduling**…
- Osservazioni: molti problemi reali hanno variabili **reali/razionali**, mescolano **combinatoria e logica** e richiedono **ottimizzazione**.

## Autoverifica
> [!question]- Cos'è un CSP?
> Una tripla $\langle X,D,C\rangle$: variabili, domini non vuoti (uno per variabile), vincoli (coppie scope–relazione).

> [!question]- Differenza tra assegnamento completo, parziale e consistente?
> Completo: tutte le variabili assegnate. Parziale: solo alcune. Consistente: non viola nessun vincolo (può essere parziale).

> [!question]- Cos'è una soluzione di un CSP?
> Un assegnamento **completo e consistente**.

> [!question]- Perché la formulazione #2 delle N-regine è migliore della #1?
> Una variabile per riga con dominio le colonne: la riga è implicita e i vincoli sono impliciti e pochi, invece di $N^2$ variabili booleane e vincoli espliciti.

> [!question]- Cos'è un vincolo globale? Un esempio.
> Vincolo su un numero arbitrario di variabili con routine dedicate, es. $\text{AllDiff}(X_1,\dots,X_k)$.

> [!question]- Come si riduce un vincolo $k$-ario a binari?
> Introducendo variabili ausiliarie; per questo molti solver considerano solo vincoli binari.

> [!question]- Perché un CSP con vincoli non lineari su interi è difficile?
> Può essere **indecidibile** (es. equazioni diofantee tipo $x^n+y^n=z^n$).
