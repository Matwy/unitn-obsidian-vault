---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
  - prerequisiti
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 04
[[00 Indice Chapter 04|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 04 dà per scontati: la **formulazione di un problema di ricerca** e gli algoritmi del [[00 Indice FAI Chapter 03|Chapter 03]] (tree/graph search, DFS, A\*, euristiche ammissibili), le **proprietà degli ambienti** del Chapter 02 ([[HANDOUTS-02-IntelligentAgents.pdf]]), un po' di **insiemistica** (sottoinsiemi, unione, insieme delle parti) e l'idea di **ottimizzazione** (massimo locale vs globale). Ogni sezione indica **dove viene usata** negli appunti.

---

## 0. L'idea di tutto il capitolo, senza formule
Nel Ch. 03 l'agente era un "pianificatore perfetto": sapeva dov'era, sapeva cosa facevano le sue azioni, e calcolava **offline** tutta la sequenza di mosse prima di muoversi. Nel mondo reale spesso non è così:
- a volte **non mi interessa il percorso**, solo trovare una buona configurazione (disporre 8 regine, trovare un giro corto tra città) → **local search**;
- a volte le azioni **non hanno un effetto unico** (l'aspirapolvere a volte sporca) → devo preparare un **piano con dei "se"**;
- a volte **non vedo** (o vedo poco) dove sono → ragiono su **insiemi di stati possibili** (belief state);
- a volte **non conosco il mondo** → devo **esplorare** agendo (online search).

---

## 1. Ripasso dal Chapter 03 ⚠️
*Usato ovunque, in particolare in [[05 Azioni non deterministiche e AND-OR Search]], [[06 Belief State e Sensorless Search]] e [[08 Online Search - Online DFS e LRTA]].*

### 1.1 Formulazione di un problema
| Componente | Significato |
|---|---|
| Initial state | stato di partenza |
| `ACTIONS(s)` | azioni applicabili in $s$ |
| `RESULT(s,a)` | **transition model**: lo stato (unico!) che si ottiene applicando $a$ in $s$ |
| `GOAL-TEST(s)` | $s$ è un goal? |
| Step cost $c(s,a,s')$ | costo di un passo; path cost = somma |

Soluzione = **sequenza di azioni** dallo stato iniziale a un goal.

### 1.2 Tree vs graph search, DFS, A\*
- **Tree search**: può rivisitare stati → loop. **Graph search**: tiene un *explored set*.
- **DFS**: espande il nodo più profondo; memoria $O(bm)$; fa **loop detection** controllando se lo stato è già sul path corrente. L'AND-OR search del capitolo è una DFS ricorsiva, e Online DFS ne è la versione "fisica".
- **A\***: $f(n)=g(n)+h(n)$; ottimo con $h$ **ammissibile** ($h\le h^*$, cioè **ottimista**). LRTA\* ne è una versione online.
- **Euristica** $h(s)$: stima del costo da $s$ al goal. Nel capitolo si usa anche come **funzione obiettivo** da minimizzare (es. numero di coppie di regine in conflitto).

> [!example] Mini-ripasso
> Nel Ch. 03 per l'8-puzzle la soluzione è il **percorso** (quali mosse fare). Nelle N-regine interessa solo la **configurazione finale**: è qui che la local search diventa conveniente.

---

## 2. Proprietà degli ambienti (Chapter 02) ⚠️
*Usato in [[01 Local Search - idee generali]] e in tutti i file successivi.*

| Proprietà | Se vale | Se non vale | Dove nel capitolo |
|---|---|---|---|
| **Fully observable** | i percept danno lo stato completo | **partially observable**: vedo solo una parte (o niente: **sensorless**) | [[06 Belief State e Sensorless Search]], [[07 Ricerca con osservazioni parziali]] |
| **Deterministic** | ogni azione ha **un solo** esito | **nondeterministic**: più esiti possibili (senza probabilità) | [[05 Azioni non deterministiche e AND-OR Search]] |
| **Known** | l'agente conosce le regole (`RESULT`) | **unknown**: le deve scoprire | [[08 Online Search - Online DFS e LRTA]] |

> [!warning] Non deterministico ≠ stocastico
> **Nondeterministic** = so quali esiti sono **possibili**, non con che probabilità. **Stochastic** = esiti con probabilità note (lo vedrai più avanti nel corso). In questo capitolo il piano deve funzionare per **tutti** gli esiti possibili.

---

## 3. Insiemistica che serve
*Usato in [[06 Belief State e Sensorless Search]] e [[07 Ricerca con osservazioni parziali]].*

| Simbolo | Si legge | Significa | Esempio |
|---|---|---|---|
| $s\in b$ | "s appartiene a b" | lo stato $s$ è nell'insieme $b$ | $3\in\{1,3\}$ |
| $b\subseteq b'$ | "b contenuto in b'" | ogni elemento di $b$ è anche in $b'$ | $\{1\}\subseteq\{1,3\}$ |
| $\bigcup_{s\in b}X_s$ | "unione su s in b" | metto insieme tutti gli $X_s$ | $\{5,7\}\cup\{1,5\}=\{1,5,7\}$ |
| $\{s' \mid \dots\}$ | "gli s' tali che" | insieme definito da una condizione | $\{s\mid s \text{ pari}, s\le 8\}=\{2,4,6,8\}$ |
| $\lvert b\rvert$ | "cardinalità" | numero di elementi | $\lvert\{2,4,6,8\}\rvert=4$ |
| $2^N$ | "insieme delle parti" | numero di **sottoinsiemi** di un insieme con $N$ elementi | $N=8\Rightarrow 256$ |
| $\forall s\in b$ | "per ogni" | la proprietà vale per **tutti** gli $s$ | goal test sui belief state |

> [!example] Perché $2^N$?
> Per costruire un sottoinsieme, per ognuno degli $N$ elementi decido "dentro" o "fuori": $2\cdot2\cdots2=2^N$ scelte. Con $N=3$: $\emptyset,\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}$ = 8 ✓. È il motivo per cui lo spazio dei belief state **esplode**.

**Partizione**: dividere un insieme in pezzi **disgiunti** che insieme lo ricoprono. Es. $\{1,2,3,4\}\to\{2\},\{1,3\},\{4\}$. È esattamente ciò che fanno i percept nel file [[07 Ricerca con osservazioni parziali]].

---

## 4. Ottimizzazione: il vocabolario
*Usato in [[01 Local Search - idee generali]], [[02 Hill-Climbing]], [[03 Simulated Annealing]].*

- **Funzione obiettivo** $f(s)$: numero che dice quanto è buono lo stato $s$. Posso volerla **massimizzare** (fitness, "value") o **minimizzare** (costo, "h"). Le due cose sono **duali**: $\min f = -\max(-f)$, basta cambiare segno.
- **Ottimo globale**: lo stato migliore in assoluto.
- **Ottimo locale**: migliore di tutti i suoi **vicini**, ma non necessariamente globale.
- **Vicinato** (*neighbourhood*): insieme degli stati raggiungibili con **una mossa** elementare (es. spostare una regina nella sua colonna).
- **Plateau**: zona piatta dove i vicini hanno lo stesso valore.

> [!example] Montagne nella nebbia
> Sei su una montagna con una nebbia fittissima: vedi solo un metro intorno a te. Se sali sempre verso l'alto arrivi **su una cima**, ma non sai se è la più alta: è un **massimo locale**. Tutta la local search è questo problema.

### 4.1 NP-hard (quanto basta)
Un problema **NP-hard** (es. TSP) non ha, per quanto si sa, algoritmi esatti in tempo polinomiale: al crescere di $n$ il tempo esplode. Per questo si accettano soluzioni **buone ma non ottime** trovate in fretta (local search).

---

## 5. Esponenziale e probabilità minime
*Usato in [[03 Simulated Annealing]].*
- $e^{x}$ con $x\le0$ è un numero in $(0,1]$: $e^0=1$, $e^{-1}\approx0.37$, $e^{-2}\approx0.14$, $e^{-5}\approx0.007$. Più $x$ è negativo, più è vicino a 0. Quindi $e^{\Delta E/T}$ con $\Delta E<0$ **è una probabilità**.
- "Scegli con probabilità $p$": estrai un numero uniforme in $[0,1]$; se è $<p$ fai la cosa.
- **Selezione proporzionale** (roulette wheel): scelgo l'elemento $i$ con probabilità $\dfrac{f_i}{\sum_j f_j}$. Es. fitness $24,23,20,11$ → somma 78 → $31\%,29\%,26\%,14\%$ (proprio l'esempio del [[04 Local Beam Search e Genetic Algorithms|GA]]).

---

## 6. Il vacuum world (tabella degli 8 stati) ⚠️
*Usato in [[05 Azioni non deterministiche e AND-OR Search]], [[06 Belief State e Sensorless Search]], [[07 Ricerca con osservazioni parziali]]. Tienila a portata di mano.*

Due stanze **A** (sinistra) e **B** (destra), un aspirapolvere; azioni `Left`, `Right`, `Suck`. Uno stato = (posizione, stato di A, stato di B).

| Stato | Posizione | A | B | Notazione partial state |
|---|---|---|---|---|
| 1 | A | Dirty | Dirty | ⟨A, Dirty, Dirty⟩ |
| 2 | B | Dirty | Dirty | ⟨B, Dirty, Dirty⟩ |
| 3 | A | Dirty | Clean | ⟨A, Dirty, Clean⟩ |
| 4 | B | Dirty | Clean | ⟨B, Dirty, Clean⟩ |
| 5 | A | Clean | Dirty | ⟨A, Clean, Dirty⟩ |
| 6 | B | Clean | Dirty | ⟨B, Clean, Dirty⟩ |
| 7 | A | Clean | Clean | ⟨A, Clean, Clean⟩ **goal** |
| 8 | B | Clean | Clean | ⟨B, Clean, Clean⟩ **goal** |

> [!tip] Trucco per ricordarla
> Dispari = aspirapolvere in **A**, pari = in **B**. Coppie (1,2) entrambe sporche, (3,4) solo A sporca, (5,6) solo B sporca, (7,8) tutto pulito. `Right` fa $+1$ dagli stati dispari, `Left` fa $-1$ dai pari; `Suck` in A porta 1→5, 3→7; in B porta 2→4, 6→8.

**Partial state**: con `?` = "non so". Es. ⟨?, ?, Clean⟩ = "B pulita, il resto ignoto" = $\{3,4,7,8\}$.

### Le varianti del capitolo
| Variante | Cosa cambia | File |
|---|---|---|
| **Erratic** | `Suck` su sporco: pulisce, a volte anche l'altra stanza ($1\to\{5,7\}$). `Suck` su pulito: a volte sporca ($5\to\{1,5\}$) | [[05 Azioni non deterministiche e AND-OR Search]] |
| **Slippery** | i movimenti possono fallire: `Right` da 1 → $\{1,2\}$ | [[05 Azioni non deterministiche e AND-OR Search]] |
| **Sensorless** | nessun sensore: non sa né dov'è né cosa è sporco | [[06 Belief State e Sensorless Search]] |
| **Local-sensing** | percepisce solo posizione e sporco **della stanza in cui è** | [[07 Ricerca con osservazioni parziali]] |
| **Kindergarten** | local sensing + ogni stanza può sporcarsi in ogni momento (se non la sto pulendo) | [[07 Ricerca con osservazioni parziali]] |
| **Defective** (esercizi) | `Suck` può riuscire o no | esercizi |

---

## 7. Mini-dizionario inglese → italiano
| Inglese (slide) | Italiano |
|---|---|
| local search | ricerca locale (un solo stato corrente) |
| objective function / fitness | funzione obiettivo / idoneità |
| state-space landscape | "paesaggio" dello spazio degli stati |
| local / global maximum | massimo locale / globale |
| shoulder, plateau, ridge | spalla, altopiano, cresta |
| sideways move | mossa laterale (a valore invariato) |
| random restart | ripartenza casuale |
| annealing / schedule | ricottura / programma di raffreddamento |
| beam | fascio (i $k$ stati tenuti) |
| crossover / mutation | incrocio / mutazione |
| contingency (conditional) plan | piano condizionale |
| outcome | esito |
| belief state | stato di credenza (insieme di stati possibili) |
| sensorless / conformant | senza sensori / conforme |
| percept | percezione |
| prediction / update | predizione / aggiornamento |
| state estimation, filtering, monitoring | stima dello stato |
| online / offline | durante l'esecuzione / prima dell'esecuzione |
| deadend | vicolo cieco |
| safely explorable | esplorabile in sicurezza (goal sempre raggiungibile) |
| competitive ratio | rapporto competitivo |
| backtrack | tornare indietro |
| untried / unbacktracked | non ancora provate / non ancora ripercorse all'indietro |

---

## 8. Checklist: sei pronto?
> [!question]- Cos'è il transition model nel Ch. 03 e cosa restituisce?
> `RESULT(s,a)`: **un solo** stato, quello che si ottiene facendo $a$ in $s$.

> [!question]- Differenza tra ambiente non deterministico e parzialmente osservabile?
> Non deterministico: l'**azione** ha più esiti possibili. Parzialmente osservabile: i **percept** non rivelano tutto lo stato.

> [!question]- Quanti sottoinsiemi ha un insieme di 8 stati?
> $2^8=256$ (255 non vuoti).

> [!question]- Cos'è un massimo locale?
> Uno stato migliore di tutti i vicini ma non il migliore in assoluto.

> [!question]- Quanto vale circa $e^{-1}$? E $e^{-10}$?
> $0.37$; $4.5\cdot10^{-5}$ (quasi zero).

> [!question]- Nel vacuum world, cosa sono gli stati $\{4,8\}$?
> Aspirapolvere in B, B pulita, A qualsiasi: ⟨B, ?, Clean⟩.

> [!question]- Cosa significa euristica ammissibile?
> Non sovrastima mai il costo reale: $h(s)\le h^*(s)$ (è ottimista).
