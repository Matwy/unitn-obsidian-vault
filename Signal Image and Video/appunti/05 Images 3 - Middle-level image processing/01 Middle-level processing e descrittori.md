---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Middle-level processing e descrittori
Slide: [[05-images-3.pdf#page=2|slide 2]] → [[05-images-3.pdf#page=10|slide 10]] · [[00 Indice Images 3|↑ Indice]]

## Cosa vedremo ([[05-images-3.pdf#page=2|slide 2]])
- **Contorni**: edge detection (derivata prima e seconda), rappresentazione (esatta e approssimata), descrizione.
- **Regioni**: segmentazione (top-down e bottom-up), rappresentazione, descrizione.
- **Texture**: analisi (statistica vs strutturale), descrizione.

## Middle-level image processing ([[05-images-3.pdf#page=3|slide 3]])
Operazioni di livello **intermedio** che convertono l'immagine in rappresentazioni **semanticamente più ricche**.
- Dalla rappresentazione a **pixel** si passa a una descrizione in termini di **oggetti** contenuti; ogni oggetto ha **forma, colore, texture**...
- A questo livello **non** si sa ancora **cosa sia** un oggetto, ma solo come **appare**.
- Le descrizioni prodotte sono **più facili da usare** per i sistemi di **alto livello**, che sui descrittori possono fare **interpretazione semantica**.

> [!example] Esempio ([[05-images-3.pdf#page=4|slide 4]])
> Una "macchia" blu di una scena si descrive come: forma **compatta** con angoli netti, per lo più **convessa** con una **concavità** in basso, colore dominante **rosso scuro**. Il sistema **non** sa associarla al concetto di "auto".

## Dal middle all'high level ([[05-images-3.pdf#page=5|slide 5]])
Più avanti le macchie possono essere associate a **concetti visivi** (auto, persona...): richiede **tecniche di machine learning** sofisticate, fuori dal middle-level.

## Un'operazione solo apparentemente facile ([[05-images-3.pdf#page=6|slide 6]] → [[05-images-3.pdf#page=7|slide 7]])
- Molti compiti **semplici per il cervello** sono **complessi per un computer**.
- **Triangolo di Kanizsa**: si percepiscono forme (un triangolo) che non sono disegnate esplicitamente (contorni illusori).
- Un oggetto a strisce è **un solo** oggetto o **molti**? L'ambiguità è difficile da risolvere automaticamente.

## I quattro descrittori ([[05-images-3.pdf#page=8|slide 8]])
| Descrittore | Cos'è |
|---|---|
| **Contorni** | i **confini** degli oggetti |
| **Regioni** | le **forme** associate agli oggetti |
| **Texture** | la **disposizione dei colori** sulla superficie dell'oggetto |
| **Strutture** | **gruppi di oggetti** con relazioni spaziali |

- Sono **complementari**: i contorni **racchiudono** le regioni, le regioni **contengono** le texture, gruppi di regioni/contorni creano **strutture**.
- Le **tecniche** per estrarli sono però **molto diverse** tra loro.
- Le **strutture** sono solo nominate: il corso tratta contorni, regioni e texture.

## Il processo di estrazione dei descrittori ([[05-images-3.pdf#page=9|slide 9]])
Tre fasi:

| Fase | Cosa fa | Esempio |
|---|---|---|
| **Detection** | rivela il descrittore desiderato nell'immagine | trovare i punti di edge → **edge map** |
| **Representation** | associa una descrizione a ogni primitiva trovata | una catena di punti di edge → curva 2D (**contorno**) |
| **Feature extraction** | associa **parametri quantitativi** a ogni primitiva | lunghezza, chiusura, forma, curvatura del contorno |

Ogni fase si può realizzare con **algoritmi diversi**, con pro e contro.

```mermaid
graph LR
  A[Immagine] --> B[Detection]
  B --> C[Representation]
  C --> D[Feature extraction]
  D --> E[Descrittori<br/>per alto livello]
```

## Esempio: estrazione di contorni ([[05-images-3.pdf#page=10|slide 10]])
Immagine originale → **edge map** (binaria) → **contour detection** → **description**:
- Contour 1: lunghezza 1252 pixel, **chiuso**, forma **poligonale**, **5 angoli**...

## Autoverifica
> [!question]- Cosa distingue il middle-level dal low-level e dall'high-level?
> Il low-level lavora sui pixel (miglioramento, rumore). Il middle-level estrae **descrittori** (contorni, regioni, texture) descrivendo l'**aspetto** degli oggetti senza sapere cosa siano. L'high-level interpreta i descrittori (es. "è un'auto"), tipicamente con machine learning.

> [!question]- Quali sono i quattro descrittori e come si relazionano?
> Contorni, regioni, texture, strutture. I contorni racchiudono le regioni, le regioni contengono le texture, gruppi di regioni/contorni formano strutture. Sono complementari ma estratti con tecniche diverse.

> [!question]- Quali sono le tre fasi di estrazione di un descrittore?
> Detection (rivelare il descrittore, es. edge map), representation (descrivere la primitiva trovata, es. curva), feature extraction (parametri quantitativi, es. lunghezza e angoli).
