---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 02 – Hill-Climbing (Greedy Local Search)
Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf#page=16|slide 16]] → [[HANDOUTS-04-beyond-classicalsearch.pdf#page=20|slide 20]] · [[00 Indice Chapter 04|↑ Indice]]

## L'algoritmo ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=16|slide 16]])
> [!info] Hill-Climbing (aka *greedy local search*)
> L'algoritmo di local search **più semplice**.
> **Idea**: una mossa viene eseguita **solo se** la soluzione che produce è **migliore** di quella corrente.
> - **Steepest-ascent version**: sceglie il vicino con il **miglior miglioramento** (se i migliori sono $\ge 1$ a pari merito, ne sceglie uno **a caso**);
> - **non guarda oltre** i vicini immediati dello stato corrente (nessun lookahead);
> - **si ferma appena** trova un ottimo (possibilmente **locale**).

Esistono molte varianti (Stochastic H.C., Random-Restart H.C., …) e spesso è usato come **componente** di algoritmi di local search più complessi.

### Pseudocodice (AIMA)
```
function HILL-CLIMBING(problem) returns uno stato che è un massimo locale
    current ← MAKE-NODE(problem.INITIAL-STATE)
    loop do
        neighbor ← un successore di current con valore più alto
        if neighbor.VALUE ≤ current.VALUE then return current.STATE
        current ← neighbor
```
- Nota il `≤`: se il vicino migliore è **uguale**, si ferma → niente mosse laterali (vedi sotto).
- Memoria: solo `current` → $O(1)$.

> [!tip] Il nome
> "Scalare una collina nella nebbia": fai sempre il passo che sale di più, ti fermi quando tutti i passi scendono. È **greedy** perché non pianifica: guarda solo un passo avanti.

## Esempio: 8-queens ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=17|slide 17]])
Qui è un problema di **minimizzazione**:
- **vicini**: si muove **una** regina **verticalmente** → $8\times7=56$ vicini;
- **costo $h$**: numero di coppie di regine in attacco (stessa riga, colonna o diagonale);
- **goal**: $h=0$.

Due scenari (dalla (b) si arriva alla (a) in **5 passi**):

| | Situazione |
|---|---|
| **(b)** | stato con $h=17$ (12 conflitti in **d**iagonale, 5 in **h**orizontal = stessa riga). Ogni casella mostra l'$h$ che si otterrebbe spostando lì la regina di quella colonna: ci sono **8 mosse** con il minimo $h=12$ → hill-climbing ne sceglie **una** (a caso tra le migliori) |
| **(a)** | $h=1$, ma **tutti** i vicini hanno costo più alto → **minimo locale**: l'algoritmo si ferma senza aver risolto il problema |

## Svantaggi ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=19|slide 19]])
> [!danger] Hill-climbing è **incompleto**
> Si blocca in:
> - **local optima** (massimi/minimi locali);
> - **flat local optima** e **shoulders** (aka **plateaux**): zone piatte, nessun vicino è strettamente migliore;
> - **ridges** (creste): sequenze di ottimi locali, difficili da percorrere perché ogni mossa singola scende.

> [!example] Numeri sull'8-queens
> Partendo da uno stato casuale, si blocca l'**86%** delle volte (risolve solo il **14%**), ma è **veloce** quando ci riesce.
> *(Oltre le slide, AIMA: in media 4 passi quando riesce, 3 quando si blocca, su $8^8\approx17$ milioni di stati.)*

Nota: converge **molto velocemente** fino a un ottimo (locale) o a un plateau.

### Sideways moves
**Idea**: permettere mosse a **progresso zero** (*sideways moves*, verso un vicino di **pari** valore).

| Pro | Contro |
|---|---|
| può permettere di **uscire dalle shoulders** | può causare **loop infiniti** su un flat local optimum |

⟹ si mette un **limite** al numero di sideways moves **consecutive** (es. 100).

> [!example] Effetto sull'8-queens
> Il successo passa dal **14% al 94%**, ma è più lento.
> *(AIMA: in media ~21 passi per ogni successo e ~64 per ogni fallimento.)*

## Varianti ([[HANDOUTS-04-beyond-classicalsearch.pdf#page=20|slide 20]])
| Variante | Come sceglie la mossa | Quando conviene |
|---|---|---|
| **Stochastic hill-climbing** | **a caso** tra le mosse in salita; la probabilità può crescere con la **ripidità** della salita | a volte più lento, ma spesso trova **soluzioni migliori** |
| **First-choice hill-climbing** | genera successori **a caso** finché ne trova uno **migliore** del corrente, e lo prende | quando i successori sono **moltissimi** (generarli tutti costerebbe troppo) |
| **Random-restart hill-climbing** | esegue una **serie** di hill-climbing da stati iniziali **generati a caso** | per evitare di restare bloccati in massimi locali |

> [!tip] Oltre le slide: perché random-restart funziona
> Se ogni run ha probabilità $p$ di successo, il numero atteso di run è $1/p$. Per l'8-queens senza sideways $p\approx0.14$ → circa **7 restart**; con sideways $p\approx0.94$ → circa **1.06**. Random-restart è **completo con probabilità che tende a 1** (prima o poi genera uno stato iniziale da cui si arriva al goal).

## Riepilogo
| | Hill-climbing base |
|---|---|
| Memoria | $O(1)$ (solo lo stato corrente) |
| Completo? | **No** (ottimi locali, plateaux, ridges) |
| Ottimo? | **No** |
| Velocità | converge molto in fretta |

## Autoverifica
> [!question]- Descrivi l'hill-climbing steepest-ascent. Quando si ferma?
> Da uno stato corrente passa al vicino con il miglioramento maggiore (a caso tra pari merito); si ferma quando nessun vicino è strettamente migliore.

> [!question]- Perché hill-climbing è incompleto? Nomina tre trappole.
> Si blocca in massimi locali, plateaux/shoulders, ridges.

> [!question]- Cosa sono le sideways moves? Pro e contro?
> Mosse verso vicini di pari valore. Pro: uscire dalle shoulders. Contro: loop infiniti sui flat optima → limite di mosse consecutive (es. 100). 8-queens: 14% → 94%.

> [!question]- Differenza tra stochastic e first-choice hill-climbing?
> Stochastic: sceglie a caso tra tutte le mosse in salita (anche pesando la ripidità). First-choice: genera vicini a caso e prende il primo migliore; utile con tanti successori.

> [!question]- Cos'è il random-restart hill-climbing?
> Una serie di hill-climbing da stati iniziali casuali; evita di restare bloccati nei massimi locali.
