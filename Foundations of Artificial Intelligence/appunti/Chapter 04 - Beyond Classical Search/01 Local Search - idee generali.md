---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 01 – Oltre la ricerca classica e Local Search: idee generali
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=2|slide 2]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=12|slide 12]] · [[00 Indice Chapter 04|↑ Indice]]

## Le 4 ipotesi della ricerca classica ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=2|slide 2]])
Finora ([[00 Indice FAI Chapter 03|Chapter 03]]) abbiamo trattato un'unica categoria di problemi:
1. **observable** (l'agente sa sempre in che stato è),
2. **deterministic** (ogni azione ha un solo esito),
3. con **known environment** (l'agente conosce `RESULT(s,a)`),
4. la **soluzione è una sequenza di azioni**.

Cosa succede se le rilassiamo? Il capitolo le toglie **in quest'ordine**:

| Ipotesi rilassata | Argomento | File |
|---|---|---|
| **4** (la soluzione non è un path) | **local search** | [[01 Local Search - idee generali\|01]]–[[04 Local Beam Search e Genetic Algorithms\|04]] |
| **2** (determinismo) | search con **azioni non deterministiche** | [[05 Azioni non deterministiche e AND-OR Search]] |
| **1** (osservabilità) | search con osservabilità **nulla** o **parziale** | [[06 Belief State e Sensorless Search]], [[07 Ricerca con osservazioni parziali]] |
| **3** (ambiente noto) | **online search** | [[08 Online Search - Online DFS e LRTA]] |

> [!tip] All'orale
> Questa slide è la "mappa" del capitolo: saperla ripetere (ipotesi → tecnica) dà subito una struttura alla risposta.

## Quando il path non conta ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=7|slide 7]])
- Nelle tecniche di ricerca sistematica la **soluzione è il path** verso il goal (es. **8-puzzle**: voglio sapere *quali mosse* fare).
- In molti problemi **il path è irrilevante**:
	- il goal è espresso come **condizioni**, non come lista esplicita di stati goal;
	- la soluzione è **solo lo stato goal stesso** (es. **N-queens**: mi basta la scacchiera finale).
- Applicazioni importanti: integrated-circuit design, factory-floor layout, job-shop scheduling, automatic programming, ottimizzazione di reti di telecomunicazioni, vehicle routing, portfolio management…

Lo **spazio degli stati** è un insieme di configurazioni **"complete"** (ogni stato è già un candidato soluzione, magari cattivo):

| Tipo di problema | Obiettivo | Esempio |
|---|---|---|
| **Decision problem** | trovare una configurazione goal che soddisfa vincoli/regole | N-queens |
| **Optimization problem** | trovare la configurazione **ottima** | Travelling Salesperson Problem (TSP) |

In questi casi si usano **iterative-improvement algorithms**, in particolare **local search**: tengo un solo stato **"current"** e cerco di migliorarlo.

## Local Search ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=8|slide 8]])
> [!info] Idea
> Uso un **solo stato corrente** e mi sposto verso stati **"vicini"** (*neighbouring states*).
> - opero su un **singolo nodo corrente**;
> - i **path** seguiti **non vengono memorizzati**.

**Due vantaggi chiave**:
1. usa **pochissima memoria** (di solito **costante**);
2. trova spesso **soluzioni ragionevoli** in spazi degli stati **grandi o infiniti (continui)**, dove gli algoritmi sistematici sono inadatti.

Utile anche per problemi di **ottimizzazione pura**:
- trovare lo stato migliore secondo una **objective function**;
- spesso non rientrano nel modello di ricerca "standard" del Ch. 03. Esempio: la **sopravvivenza del più adatto** darwiniana è una metafora dell'ottimizzazione, ma **non c'è "goal test" né "path cost"**.

> [!important] Completezza e ottimalità in local search
> - **Completo**: garantito trovare **sempre** una soluzione (se esiste).
> - **Ottimo**: garantito trovare **sempre** una soluzione di massimo/minimo **globale**.
> - Massimizzazione e minimizzazione sono **duali** (basta cambiare segno).

> [!warning] Confronto con il Ch. 03
> Nel Ch. 03 "ottimo" = path di **costo minimo**. Qui "ottimo" = stato con valore della funzione obiettivo **globalmente** migliore. Il path non conta proprio.

## Esempio: N-Queens ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=9|slide 9]])
- **Rappresentazione**: una regina per colonna (rappresentazione incrementale → basta sapere la **riga** di ogni regina).
- **Costo $h$**: numero di **coppie di regine** che si attaccano (stessa riga, colonna o diagonale).
- **Goal**: $h=0$.
- **Step**: sposto **una** regina **verticalmente** (nella sua colonna) per ridurre i conflitti.

> [!example] Risultato
> Risolve quasi sempre N-queens **quasi istantaneamente** anche per $N$ enormi (es. $N=10^6$), dove la ricerca sistematica sarebbe impensabile.

## Esempio di ottimizzazione: TSP ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=10|slide 10]] – [[HANDOUTS-04-beyond-classicalsearch.pdf#page=11|slide 11]])
> [!info] Travelling Salesperson Problem
> Dato un grafo non orientato con $n$ nodi e un **valore positivo** su ogni arco, trovare il **ciclo hamiltoniano** (passa per ogni nodo esattamente una volta e torna all'inizio) di **costo totale minimo**. Molto difficile per la ricerca classica.

Formulazione local search:
- **Stato**: una **permutazione** di $(1,2,\dots,n)$ (l'ordine di visita).
- **Costo $h$**: lunghezza totale del ciclo.
- **Start**: un tour completo **qualsiasi**.
- **Step (2-swap)**: scambio a coppie (*pairwise exchange*) → ottengo un tour vicino.

> [!example] 2-swap
> Tour $(1,2,3,4,5)$: scambiando le posizioni di 2 e 4 ottengo $(1,4,3,2,5)$. Se la lunghezza scende, tengo il nuovo tour.
> Varianti di questo approccio arrivano **entro l'1% dall'ottimo** molto velocemente anche con **migliaia di città**.

## State-space landscape ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=12|slide 12]])
Gli algoritmi di local search **esplorano il "paesaggio"** dello spazio degli stati: asse orizzontale = stati, asse verticale = funzione obiettivo (qui **massimizzazione**).
- spazio degli stati $n$-dimensionale (tipicamente **discreto**);
- ci si muove verso stati "vicini" (**neighbours**).

| Elemento del paesaggio | Cos'è |
|---|---|
| **Global maximum** | il picco più alto: la soluzione ottima |
| **Local maximum** | picco più alto dei vicini ma più basso del globale |
| **"Flat" local maximum** | massimo locale piatto: un tratto orizzontale da cui non si sale |
| **Shoulder** | tratto piatto **da cui si può ancora salire** proseguendo |
| **Current state** | dove si trova l'algoritmo |

> [!danger] I problemi NP-hard possono avere un numero **esponenziale** di ottimi locali
> È questo che rende la local search difficile: gli algoritmi dei prossimi file sono tutti modi diversi di **non restare intrappolati**.

## Autoverifica
> [!question]- Quali sono le 4 ipotesi della ricerca classica e con quale tecnica si rilassa ciascuna?
> Observable (→ sensorless/partial observability), deterministic (→ AND-OR search), known environment (→ online search), soluzione = sequenza (→ local search).

> [!question]- Quando conviene la local search?
> Quando conta solo lo stato finale (non il path), lo spazio è enorme o continuo, o il problema è di ottimizzazione pura.

> [!question]- Due vantaggi della local search?
> Memoria costante; soluzioni ragionevoli in spazi grandi o infiniti.

> [!question]- Cosa significa completo e ottimo per un algoritmo di local search?
> Completo: trova sempre una soluzione se esiste. Ottimo: trova sempre un massimo/minimo globale.

> [!question]- Formula N-queens e TSP come problemi di local search.
> N-queens: una regina per colonna, $h$ = coppie in attacco, mossa = spostare una regina in verticale, goal $h=0$. TSP: stato = permutazione, $h$ = lunghezza del tour, mossa = 2-swap.

> [!question]- Differenza tra shoulder e flat local maximum?
> Da una shoulder si può ancora salire proseguendo sul piatto; da un flat local maximum no.
