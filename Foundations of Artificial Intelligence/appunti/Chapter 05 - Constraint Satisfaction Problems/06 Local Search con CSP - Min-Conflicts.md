---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 06 – Local search con CSP: min-conflicts
Slide: [[HANDOUTS-05-CSPs.pdf#page=69|slide 46]] → [[HANDOUTS-05-CSPs.pdf#page=72|slide 49]] · [[00 Indice Chapter 05|↑ Indice]]

## Idea ([[HANDOUTS-05-CSPs.pdf#page=70|slide 47]])
L'estensione della **local search** ([[01 Local Search - idee generali]]) ai CSP è **immediata**:
- si usa una rappresentazione a **stato completo** (**assegnamenti completi**);
- si **ammettono stati con vincoli violati**;
- i **vicini** di uno stato **differiscono per il valore di una sola variabile**;
- ogni passo = **riassegnare il valore** di una variabile.

> [!tip] Collegamento con il Chapter 04
> "Funzione obiettivo" = **numero di vincoli violati** (da minimizzare, goal = 0), come "coppie di regine in attacco" nelle N-queens.

## Min-conflicts heuristic
Hill-climbing con questa euristica:

| Scelta | Regola |
|---|---|
| **Variabile** | scegli **a caso** una variabile **in conflitto** (che partecipa a un vincolo violato) |
| **Valore** | scegli il nuovo valore che produce il **minimo numero di conflitti** con le altre variabili |

- **Miglioramento**: strategie **adattive** che danno **pesi diversi ai vincoli** secondo la loro criticità.
- Le varianti di **local search** del Ch. 04 si applicano anche ai CSP: **random walk, simulated annealing, algoritmi genetici, tabu search**…
- Esempio: **1000-queens risolto in pochi minuti**.

### Algoritmo ([[HANDOUTS-05-CSPs.pdf#page=71|slide 48]])
```
function MIN-CONFLICTS(csp, max_steps) returns soluzione o failure
    current ← un assegnamento COMPLETO iniziale (anche casuale)
    for i = 1 to max_steps do
        if current è una soluzione di csp then return current
        var ← variabile scelta A CASO tra quelle in conflitto in current
        value ← il valore v in Dvar che MINIMIZZA CONFLICTS(var, v, current, csp)
        assegna var = value in current
    return failure
```

### Esempio: 8-queens in due passi ([[HANDOUTS-05-CSPs.pdf#page=72|slide 49]])
Stato completo con una regina per colonna (la riga è il valore). Ad ogni passo si sceglie una regina **in conflitto** e la si sposta **nella sua colonna** nella riga con **meno attacchi** (la slide mostra il numero di conflitti in ogni casella). In **due mosse** si arriva a una soluzione.

> [!warning] Limiti
> Come ogni local search è **incompleta** (può restare bloccata in minimi locali/plateau) e non dimostra che **non esiste** soluzione: si ferma dopo `max_steps` con failure.

## Autoverifica
> [!question]- Come si adatta la local search ai CSP?
> Stati = assegnamenti completi (anche inconsistenti), vicini = cambiare il valore di una variabile, obiettivo = ridurre i vincoli violati.

> [!question]- Cosa fa l'euristica min-conflicts?
> Sceglie a caso una variabile in conflitto e le assegna il valore che minimizza i conflitti con le altre.

> [!question]- Come si possono migliorare le prestazioni?
> Pesi adattivi sui vincoli; varianti di local search (random walk, simulated annealing, GA, tabu search).

> [!question]- Perché la local search non basta per provare l'insoddisfacibilità?
> È incompleta: se non trova soluzione non può concludere che non ne esista.
