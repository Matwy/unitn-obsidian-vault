---
date: 2026/09/25
tags:
  - FAI
  - FAI/chapter04
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Chapter 04 – Beyond Classical Search

Slide: [[HANDOUTS-04-beyond-classicalsearch.pdf]] (Sebastiani, 84 slide, versione del 25/09/2026; HANDOUTS = senza animazioni. Con animazioni: [[04-beyond-classicalsearch.pdf]])

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella slide negli HANDOUTS (senza animazioni).

> [!tip] Parti da qui
> Il capitolo **rilassa una alla volta** le ipotesi della ricerca classica del [[00 Indice FAI Chapter 03|Chapter 03]] (BFS, DFS, UCS, A\*, euristiche). Se non hai chiari stato, transition model, tree vs graph search, DFS e A\*, leggi prima [[00a Prerequisiti Chapter 04]]: lì trovi anche la tabella degli **8 stati del vacuum world**, che serve in metà del capitolo.

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 04]] | – |
| 1 | [[01 Local Search - idee generali]] | 2–12 |
| 2 | [[02 Hill-Climbing]] | 15–20 |
| 3 | [[03 Simulated Annealing]] | 21–23 |
| 4 | [[04 Local Beam Search e Genetic Algorithms]] | 26–33 |
| 5 | [[05 Azioni non deterministiche e AND-OR Search]] | 34–45 |
| 6 | [[06 Belief State e Sensorless Search]] | 46–57 |
| 7 | [[07 Ricerca con osservazioni parziali]] | 58–70 |
| 8 | [[08 Online Search - Online DFS e LRTA]] | 71–84 |
| 9 | [[09 LRTA - metodo su carta (Lab 04 Es. 8)]] | lab 04 |
| ★ | [[99 Formulario e domande Chapter 04]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A["Ricerca classica (Ch. 03):<br/>1 observable, 2 deterministic,<br/>3 known env., 4 soluzione = sequenza"] --> B["rilasso 4: il path non conta"]
  A --> C["rilasso 2: azioni non deterministiche"]
  A --> D["rilasso 1: osservabilità nulla/parziale"]
  A --> E["rilasso 3: ambiente sconosciuto"]
  B --> B1[Local Search]
  B1 --> B2[Hill-Climbing + varianti]
  B1 --> B3[Simulated Annealing]
  B1 --> B4[Local Beam / Genetic Algorithms]
  C --> C1["AND-OR search → contingency plan"]
  D --> D1["Belief state"]
  D1 --> D2["Sensorless: ricerca nello spazio dei belief state → sequenza"]
  D1 --> D3["Partial obs.: predict-observe-update → AND-OR → piano condizionale"]
  E --> E1["Online search"]
  E1 --> E2[Online DFS]
  E1 --> E3[Random walk]
  E1 --> E4["LRTA*"]
```

## Il filo logico in 6 righe
1. Finora (Ch. 03) i problemi erano **osservabili, deterministici, con ambiente noto** e la soluzione era una **sequenza di azioni**. Qui togliamo queste ipotesi **una alla volta**.
2. **Local search** (rilasso 4): se conta solo lo stato finale (N-queens, TSP), tengo **un solo stato corrente** e lo miglioro spostandomi tra vicini. Memoria costante, ma rischio di **ottimi locali**: hill-climbing, simulated annealing, beam search, algoritmi genetici.
3. **Azioni non deterministiche** (rilasso 2): `RESULTS(s,a)` è un **insieme** di stati. La soluzione diventa un **contingency plan** (if-then-else) trovato con la **AND-OR search**.
4. **Nessuna osservazione** (rilasso 1, caso estremo): cerco nello spazio dei **belief state** (insiemi di stati fisici). È di nuovo un problema osservabile, la soluzione è una sequenza, ma gli stati sono fino a $2^N$.
5. **Osservazioni parziali**: ciclo **predict → observe → update**. I possibili percept rendono il problema **non deterministico** sui belief state → AND-OR search → piano condizionale. L'agente deve **mantenere** il belief state (state estimation).
6. **Online search** (rilasso 3): l'agente non conosce `Result(s,a)` finché non prova. Alterna azione e calcolo: **Online DFS** (backtracking fisico), **random walk**, **LRTA\*** (hill-climbing con memoria che impara $H(s)$).
