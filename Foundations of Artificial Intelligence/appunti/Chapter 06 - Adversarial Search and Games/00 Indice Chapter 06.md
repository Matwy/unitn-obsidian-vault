---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Chapter 06 – Adversarial Search and Games

Slide: [[HANDOUTS-06-AdversarialSearch.pdf]] (Sebastiani, 47 slide, versione del 07/09/2026; HANDOUTS = senza animazioni. Con animazioni: [[06-AdversarialSearch.pdf]])

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella slide negli HANDOUTS (alcune slide hanno più pagine PDF per le animazioni, il link punta alla versione finale).

> [!tip] Parti da qui
> Il capitolo studia gli **ambienti multi-agente competitivi** (giochi). Il filo conduttore è che la soluzione **non è più un cammino** ma una **strategia** (una mossa per ogni possibile risposta dell'avversario), come il **contingency plan** della [[05 Azioni non deterministiche e AND-OR Search|AND-OR search]]. Se non ti sono chiare AND-OR search, DFS e valore atteso, leggi prima [[00a Prerequisiti Chapter 06]].

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 06]] | – |
| 1 | [[01 Giochi e game tree]] | 3–9 |
| 2 | [[02 Min-Max Search]] | 11–19 |
| 3 | [[03 Alpha-Beta Pruning]] | 20–29 |
| 4 | [[04 Ricerca con risorse limitate e funzioni di valutazione]] | 30–37 |
| 5 | [[05 Giochi stocastici - ExpectMinimax]] | 38–47 |
| ★ | [[99 Formulario e domande Chapter 06]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A["Giochi = ambienti multi-agente competitivi"] --> B["Game tree: S0, Player, Actions,<br/>Result, TerminalTest, Utility"]
  B --> C["Min-Max: strategia ottima<br/>(DFS, O(b^m))"]
  C --> D["Alpha-Beta: stesso risultato,<br/>pota rami (O(b^(m/2)) migliore)"]
  C --> E["Risorse limitate:<br/>cutoff + Eval(s)"]
  D --> E
  E --> E1["Eval lineare pesata,<br/>stati quiescenti, iterative deepening"]
  C --> F["Giochi stocastici:<br/>nodi chance → ExpectMinimax"]
  F --> F1["valori ESATTI contano:<br/>solo trasformazioni lineari positive"]
```

## Il filo logico in 6 righe
1. I **giochi** sono ambienti multi-agente **competitivi**. Il caso standard: **deterministico, a turni, 2 giocatori, zero-sum, informazione perfetta**.
2. Un gioco è un **problema di ricerca** $\langle S_0,\text{Player},\text{Actions},\text{Result},\text{TerminalTest},\text{Utility}\rangle$ che definisce l'**albero di gioco**. La soluzione è una **strategia**, non un cammino.
3. **Min-Max**: MAX massimizza, MIN minimizza la stessa utilità. È una **DFS** ($O(b^m)$ tempo, $O(bm)$ spazio), analoga alla AND-OR search (MAX = OR, MIN = AND).
4. **Alpha-Beta** dà **lo stesso risultato** potando i rami irrilevanti; con ordinamento perfetto $O(b^{m/2})$ ⟹ **raddoppia la profondità** raggiungibile.
5. Nei giochi reali si taglia a profondità limitata e si usa una **funzione di valutazione** $\text{Eval}(s)$ al posto dell'utilità; meglio sugli stati **quiescenti**.
6. Con elementi di **caso** (dadi, carte) compaiono i **nodi chance**: **ExpectMinimax** calcola **valori attesi**; qui contano i **valori esatti**, non solo l'ordine.
