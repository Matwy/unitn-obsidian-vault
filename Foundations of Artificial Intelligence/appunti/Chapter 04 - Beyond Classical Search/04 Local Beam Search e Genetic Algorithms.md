---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 04 – Local Beam Search e Genetic Algorithms
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=27|slide 27]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=33|slide 33]] · [[00 Indice Chapter 04|↑ Indice]]

## Local Beam Search ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=27|slide 27]])
> [!info] Idea
> Tenere traccia di **$k$ stati** invece di uno solo.
> - **Inizio**: $k$ stati **casuali**.
> - **Passo**:
> 	1. genera **tutti** i successori dei $k$ stati;
> 	2. se uno dei successori è un **goal** → fine;
> 	3. altrimenti seleziona i **$k$ migliori** tra **tutti** i successori (non i migliori di ciascuno!).

```
beam ← k stati casuali
loop:
    succ ← ⋃ successori(s) per s ∈ beam
    if ∃ g ∈ succ goal: return g
    beam ← i k migliori di succ
```

> [!important] Diverso da $k$ ricerche in parallelo
> Con $k$ hill-climbing indipendenti ogni ricerca va per conto suo. Nel beam search i $k$ migliori vengono scelti **dall'insieme comune** dei successori:
> - le ricerche che trovano stati buoni **"reclutano"** le altre, che le raggiungono;
> - ⟹ l'**informazione è condivisa** tra i $k$ "thread" di ricerca.

> [!example] Esempio
> $k=2$, stati A e B. A genera successori con valori $\{9,8,7\}$, B genera $\{3,2\}$. I 2 migliori sono entrambi figli di A $(9,8)$: il thread di B viene "abbandonato" e le risorse si concentrano dove sembra promettente.

### Problema: mancanza di diversità
Molto spesso tutti i $k$ stati finiscono sulla **stessa collina locale** (l'esempio sopra mostra perché: si concentrano tutti vicino al migliore).

⟹ **Stochastic Local Beam Search**: sceglie i $k$ successori **a caso**, con probabilità **proporzionale al valore** dello stato (analogo allo stochastic hill-climbing).

> [!tip] Metafora
> Somiglia alla **selezione naturale con riproduzione asessuata**: i successori (*offspring*) di uno stato (*organismo*) popolano la generazione successiva in base al suo valore (*fitness*), con una componente casuale.

## Genetic Algorithms ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=28|slide 28]])
> [!info] Idea
> **Variante del local beam search** in cui gli stati successori sono generati **combinando due stati genitori** (invece di modificarne uno solo).
> Somiglia alla **selezione naturale con riproduzione sessuata**.

- **Stati** = **stringhe** su un alfabeto finito (es. $\{0,1\}$, oppure cifre).
- **Inizio**: $k$ stati casuali (la **popolazione**).
- **Passo**:
	1. ogni stato genitore è valutato con una **fitness function**;
	2. si selezionano **a caso** $k$ **coppie** di genitori per la riproduzione, con probabilità **crescente con la fitness** (genere e monogamia non considerati: uno stato può essere scelto più volte);
	3. per ogni coppia:
		1. si sceglie **a caso** un **crossover point**;
		2. si crea un nuovo stato **incrociando** le stringhe dei genitori (prefisso di uno + suffisso dell'altro);
		3. il figlio subisce una **mutazione casuale** con **bassa probabilità**.
- **Termina** quando uno stato è abbastanza "fit" (o timeout).
- Esistono **moltissime varianti**.

### Pseudocodice (AIMA, [[HANDOUTS-04-beyond-classicalsearch.pdf#page=29|slide 29]])
```
function GENETIC-ALGORITHM(population, fitness) returns un individuo
    repeat
        weights ← WEIGHTED-BY(population, fitness)   // fitness di ogni individuo
        population2 ← lista vuota
        for i = 1 to SIZE(population) do
            parent1, parent2 ← WEIGHTED-RANDOM-CHOICES(population, weights, 2)
            child ← REPRODUCE(parent1, parent2)
            if (piccola probabilità) then child ← MUTATE(child)
            aggiungi child a population2
        population ← population2
    until qualche individuo è abbastanza fit, o è passato abbastanza tempo
    return il miglior individuo di population, secondo fitness

function REPRODUCE(parent1, parent2) returns un individuo
    n ← LENGTH(parent1)
    c ← numero casuale da 1 a n
    return APPEND(SUBSTRING(parent1, 1, c), SUBSTRING(parent2, c+1, n))
```

## Esempio: 8-queens ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=30|slide 30]])
`state[i]` = posizione (dal basso) della regina nella colonna $i$ → uno stato è una stringa di 8 cifre.
Fitness = numero di coppie di regine **che non si attaccano** (massimo $\binom82=28$ = soluzione).

| Popolazione iniziale | Fitness | Prob. selezione | Selezione | Crossover | Mutazione |
|---|---|---|---|---|---|
| 24748552 | 24 | 31% | 32752411 | 327**48552** | 32748**1**52 |
| 32752411 | 23 | 29% | 24748552 | 247**52411** | 24752411 |
| 24415124 | 20 | 26% | 32752411 | 32752**124** | 32**2**52124 |
| 32543213 | 11 | 14% | 24415124 | 24415**411** | 2441541**7** |

- Probabilità = fitness / somma: $24/78\approx31\%$, ecc. (roulette wheel → [[00a Prerequisiti Chapter 04#5. Esponenziale e probabilità minime|prerequisiti]]).
- Coppie: (1ª, 2ª) con crossover dopo la 3ª cifra, (3ª, 4ª) dopo la 5ª.

> [!example] Il crossover della slide
> $$327|52411 + 247|48552 = 327|48552$$
> Le prime 3 colonne vengono dal primo genitore, le ultime 5 dal secondo: se entrambi i genitori avevano una **parte buona** della scacchiera, il figlio può ereditarle **tutte e due**.

## Intuizioni, pro e contro ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=33|slide 33]])
| Operatore | Ruolo |
|---|---|
| **Selection** | spinge la popolazione verso **alta fitness** |
| **Crossover** | combina **parti buone** di soluzioni buone (ma può ottenere l'effetto **opposto**!) |
| **Mutation** | introduce **diversità** |

| Pro | Contro |
|---|---|
| estremamente **semplici** | **non del tutto compresi** (teoricamente) |
| **general purpose** | una **buona codifica** è cruciale (es. **Gray code** per i numeri) |
| modelli teorici **trattabili** | operatori genetici **troppo semplici** |

Impatto ampio su problemi di ottimizzazione, es. **circuit layout** e **job-shop scheduling**.

> [!tip] Perché la codifica è cruciale (Gray code)
> Il crossover funziona solo se "pezzi vicini della stringa" = "caratteristiche correlate della soluzione". In binario standard 7 = `0111` e 8 = `1000`: numeri vicini, stringhe completamente diverse, quindi una piccola mutazione cambia molto il valore. Nel **Gray code** numeri consecutivi differiscono per **un solo bit**.

## Confronto dei metodi di local search
| Metodo | Stati tenuti | Come genera | Come sceglie | Sfugge agli ottimi locali? |
|---|---|---|---|---|
| Hill-climbing | 1 | vicini | il migliore | no (salvo varianti) |
| Simulated annealing | 1 | vicino a caso | accetta peggioramenti con $e^{\Delta E/T}$ | sì, con $T$ |
| Local beam | $k$ | vicini di tutti | i $k$ migliori | poco (manca diversità) |
| Stochastic beam | $k$ | vicini di tutti | $k$ a caso ∝ valore | meglio |
| Genetic algorithm | $k$ | **crossover** di 2 genitori + mutazione | selezione ∝ fitness | sì (diversità da mutazione) |

## Autoverifica
> [!question]- Descrivi il local beam search. In cosa differisce da $k$ hill-climbing paralleli?
> Tiene $k$ stati; genera tutti i successori e tiene i $k$ migliori complessivi. A differenza di $k$ ricerche indipendenti, l'informazione è condivisa: i thread promettenti "reclutano" gli altri.

> [!question]- Qual è il difetto del local beam search e come si corregge?
> Mancanza di diversità (tutti sulla stessa collina). Stochastic beam search: scelta casuale proporzionale al valore.

> [!question]- Descrivi un passo di un algoritmo genetico.
> Valuta la fitness, seleziona coppie con probabilità crescente con la fitness, crossover in un punto casuale, mutazione con bassa probabilità.

> [!question]- Ruolo di selection, crossover e mutation?
> Selection: spinge verso alta fitness. Crossover: combina parti buone (ma può peggiorare). Mutation: diversità.

> [!question]- Pro e contro degli algoritmi genetici?
> Pro: semplici, general purpose, modelli teorici trattabili. Contro: non del tutto compresi, codifica cruciale (Gray code), operatori troppo semplici.
