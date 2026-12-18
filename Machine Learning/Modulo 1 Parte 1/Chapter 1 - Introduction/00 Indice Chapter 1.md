---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
Materia: "[[Machine Learning/Machine Learning]]"
---
# Chapter 1 – Introduction

Slide: [[Machine Learning-Chapter-1.pdf]] (Melgani, 43 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!warning] Non sono "solo esempi"
> Metà del capitolo sono esempi applicativi, ma le slide 8–20 contengono la **cornice** di tutto il corso: tipi di apprendimento, **schema a blocchi** e **fasi di progetto** di un sistema ML, e l'esempio dei pesci che introduce **scelta delle feature** e **overfitting**. All'orale escono come domande a sé (dom. 17 e 34 del [[Machine Learning (2024-2025).pdf|PDF delle domande]]) e soprattutto come **domanda d'apertura** da cui Melgani poi salta agli altri capitoli.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Segnali e tipi di apprendimento]] | 1–11 |
| 2 | [[02 Sistema ML - schema a blocchi e fasi di progetto]] | 12–13 |
| 3 | [[03 Esempio fish-packing - feature e overfitting]] | 14–20 |
| 4 | [[04 Applicazioni]] | 21–43 |
| ★ | [[99 Formulario e domande Chapter 1]] | ripasso + domande d'esame |

## Mappa del capitolo
```mermaid
graph TD
  A[Mondo fisico] --> B[Segnali 1-D / n-D]
  B --> C[Acquisizione: sensori, campionamento, quantizzazione]
  C --> D[Sistema ML]
  D --> D1[Schema a blocchi: acquisizione → pre-processing → feature → classificazione → post-processing → decisione]
  D --> D2[Fasi di progetto: dati → feature → modello → training → valutazione]
  D --> E[Tipi di apprendimento]
  E --> E1[Supervisionato: classificazione, regressione, ranking, captioning]
  E --> E2[Non supervisionato: clustering]
  E --> E3[Semi-supervisionato, active, reinforcement]
  D2 --> F[Esempio pesci]
  F --> F1[Scelta delle feature → Chapter 3]
  F --> F2[Modello e funzione di costo → Chapter 4]
  F --> F3[Overfitting / generalizzazione → Chapter 3-4]
```

## Il filo logico in 5 righe
1. Un fenomeno fisico produce **segnali** (1-D come l'ECG, 2-D come un'immagine, n-D come un'immagine multispettrale) che vengono **acquisiti** e digitalizzati.
2. Il **machine learning** costruisce dai dati di **training** un modello che fa predizioni senza essere programmato esplicitamente; a seconda di quanta "supervisione" c'è si parla di apprendimento **supervisionato, non supervisionato, semi-supervisionato, active, reinforcement**.
3. Un sistema ML è una **catena di blocchi** (acquisizione → pre-processing → feature extraction → classificazione → post-processing → decisione) e si progetta con un ciclo iterativo **raccogli dati → scegli feature → scegli modello → addestra → valuta**, guidato dalla conoscenza a priori.
4. L'esempio dei **pesci** mostra che la scelta delle **feature** è decisiva (lunghezza pessima, luminosità meglio, luminosità + larghezza ancora meglio) e che bisogna fissare un **modello** e una **funzione di costo**.
5. Un classificatore troppo complesso separa perfettamente il training ma **non generalizza** (overfitting): è il problema centrale di tutto il resto del corso.
