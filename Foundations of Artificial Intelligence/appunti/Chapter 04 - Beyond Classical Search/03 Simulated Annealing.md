---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 03 – Simulated Annealing
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=22|slide 22]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=23|slide 23]] · [[00 Indice Chapter 04|↑ Indice]]

## Idea ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=22|slide 22]])
Ispirato all'analisi statistico-meccanica della **ricottura metallurgica** (*annealing*; distribuzioni di stato di **Boltzmann**): un metallo scaldato e raffreddato **lentamente** si assesta in una struttura cristallina a energia minima.

> [!info] Idea
> **Sfuggire ai massimi locali permettendo mosse "cattive"…**
> - "bad move" = mossa verso stati di valore **peggiore**;
> - tipicamente si sceglie una mossa **a caso** ("random walk");
>
> **…ma diminuendone gradualmente l'ampiezza e la frequenza.**
> - anche le sideways moves diventano progressivamente meno probabili.

> [!example] Analogia della pallina
> Voglio far finire una pallina nella **fessura più profonda** di una superficie accidentata:
> - all'inizio **scuoto forte** ("alta temperatura") → la pallina salta fuori dalle buche piccole;
> - poi **scuoto sempre meno** ("abbasso la temperatura") → resta nella buca profonda.

Usato molto in ottimizzazione su larga scala (es. **VLSI layout**, factory scheduling, …).

> [!tip] Il punto chiave
> Hill-climbing non scende **mai** → incompleto. Random walk scende **sempre a caso** → completo ma lentissimo. Simulated annealing **combina** i due: all'inizio quasi random walk, alla fine quasi hill-climbing.

## Algoritmo ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=23|slide 23]])
- Un parametro **temperatura** $T$ **diminuisce lentamente** con i passi, secondo un **schedule**.
- La probabilità di scegliere una "bad move":
	- **decresce esponenzialmente** con la "gravità" della mossa $\lvert\Delta E\rvert$ (bad move se $\Delta E<0$);
	- **decresce** quando la temperatura $T$ **scende**.

$$
P(\text{accetto una bad move})=e^{\Delta E/T}\qquad(\Delta E<0,\;T>0)
$$

### Pseudocodice (AIMA)
```
function SIMULATED-ANNEALING(problem, schedule) returns uno stato soluzione
    current ← problem.INITIAL
    for t = 1 to ∞ do
        T ← schedule(t)
        if T = 0 then return current
        next ← un successore di current scelto A CASO
        ΔE ← VALUE(current) − VALUE(next)      // slide: minimizzazione (VALUE = costo)
        if ΔE > 0 then current ← next          // migliora: accettata sempre
        else current ← next solo con probabilità e^(ΔE/T)   // peggiora: accettata con prob. che cala nel tempo
```

> [!warning] Segno di $\Delta E$
> In AIMA (massimizzazione) $\Delta E=\text{VALUE}(next)-\text{VALUE}(current)$. Per la **minimizzazione** di un costo si inverte: $\Delta E=\text{cost}(current)-\text{cost}(next)$. In entrambi i casi la regola è la stessa: **$\Delta E>0$ = miglioramento** (sempre accettato), **$\Delta E<0$ = peggioramento** (accettato con probabilità $e^{\Delta E/T}<1$).

Differenza con hill-climbing: il successore è scelto **a caso**, non il migliore.

### Esempio numerico
| $\Delta E$ | $T=10$ | $T=1$ | $T=0.1$ |
|---|---|---|---|
| $-1$ (poco peggio) | $e^{-0.1}\approx0.90$ | $e^{-1}\approx0.37$ | $e^{-10}\approx4.5\cdot10^{-5}$ |
| $-5$ (molto peggio) | $e^{-0.5}\approx0.61$ | $e^{-5}\approx0.007$ | $\approx0$ |

Leggendo la tabella: **per righe** (a parità di $T$) le mosse molto peggiori sono meno probabili; **per colonne** (a parità di $\Delta E$) raffreddando le bad move diventano rare. A $T\to0$ il comportamento è **hill-climbing** (first-choice); a $T$ alto è quasi **random walk**.

> [!important] Garanzia teorica
> **Se lo schedule abbassa $T$ abbastanza lentamente**, l'algoritmo trova un **ottimo globale con probabilità che tende a 1**.
> (In pratica "abbastanza lentamente" può voler dire tempi enormi: la garanzia è asintotica.)

## Autoverifica
> [!question]- Qual è l'idea del simulated annealing?
> Permettere mosse peggiorative per uscire dagli ottimi locali, ma renderle sempre più rare e piccole abbassando una temperatura $T$.

> [!question]- Con che probabilità si accetta una mossa peggiorativa? Da cosa dipende?
> $e^{\Delta E/T}$ con $\Delta E<0$: decresce esponenzialmente con $\lvert\Delta E\rvert$ e decresce al calare di $T$.

> [!question]- Che garanzia dà il simulated annealing?
> Se lo schedule fa scendere $T$ abbastanza lentamente, trova l'ottimo globale con probabilità tendente a 1.

> [!question]- Come si comporta per $T$ molto alto e per $T\to0$?
> $T$ alto: accetta quasi tutto, come un random walk. $T\to0$: accetta solo miglioramenti, come hill-climbing.

> [!question]- Spiega l'analogia della pallina.
> Scuotere forte all'inizio (alta $T$) fa uscire la pallina dalle buche poco profonde; scuotere sempre meno la lascia nella buca più profonda (minimo globale).
