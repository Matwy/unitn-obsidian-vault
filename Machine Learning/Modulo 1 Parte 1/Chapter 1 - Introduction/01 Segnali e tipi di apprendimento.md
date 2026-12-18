---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Segnali e tipi di apprendimento
Slide: [[Machine Learning-Chapter-1.pdf#page=1|slide 1]] → [[Machine Learning-Chapter-1.pdf#page=11|slide 11]] · [[00 Indice Chapter 1|↑ Indice]]

## Segnali mono e multidimensionali ([[Machine Learning-Chapter-1.pdf#page=3|slide 3]])
Un **segnale** è una grandezza variabile che porta informazione su un fenomeno o processo fisico che si sta analizzando.

| Tipo | Forma | Significato |
|---|---|---|
| **Monodimensionale** | $f(\lambda)$ | l'informazione evolve rispetto a **una sola** variabile $\lambda$ (tempo, frequenza, pressione…) |
| **Multidimensionale** | $g(\lambda_1,\lambda_2,\dots)$ | l'informazione dipende **contemporaneamente** da più grandezze fisiche, correlate o no |

## Acquisizione del segnale ([[Machine Learning-Chapter-1.pdf#page=4|slide 4]])
```mermaid
graph LR
  A[Processo fisico] --> B[Segnali fisici]
  B --> C[Sensori]
  C --> D[Campionamento]
  D --> E[Quantizzazione]
  E --> F[Segnale digitale n-D]
```
- **Sensori**: trasformano la grandezza fisica (luce, suono, temperatura) in un segnale elettrico misurabile.
- **Campionamento**: discretizza le **variabili** (prendo il segnale solo in certi istanti o pixel).
- **Quantizzazione**: discretizza i **valori** (un numero finito di livelli, es. 8 bit = 256 livelli).
- L'uscita è un **segnale digitale n-D** (vettore, matrice, cubo) pronto per essere elaborato.

## Esempi di segnali ([[Machine Learning-Chapter-1.pdf#page=5|slide 5–7]])

| Dimensione | Esempi in slide |
|---|---|
| **1-D** | segnale **ECG**, segnale **vocale** (oscillogramma) |
| **2-D** | immagine in **bianco e nero**, immagine **biomedica** (10 bit) |
| **n-D** | immagine **multispettrale** da telerilevamento (8 bit, 3 bande): ogni pixel è un vettore di 3 valori |

> [!tip] Perché conta
> Ogni campione che classificheremo è un **vettore di feature** $\mathbf{x}\in\mathbb{R}^n$. In un'immagine multispettrale il pixel è già un vettore n-D: è il caso tipico di Melgani (telerilevamento) e il motivo per cui nel [[00 Indice Chapter 3|Chapter 3]] ci si preoccupa della dimensionalità.

## Che cos'è il machine learning ([[Machine Learning-Chapter-1.pdf#page=8|slide 8]])
> "Il machine learning è lo studio di algoritmi che **migliorano automaticamente con l'esperienza**. […] Gli algoritmi di ML costruiscono un **modello matematico** a partire da dati di esempio, detti **training data**, per fare predizioni o prendere decisioni **senza essere programmati esplicitamente** per farlo." (Wikipedia)

## I cinque paradigmi di apprendimento ([[Machine Learning-Chapter-1.pdf#page=8|slide 8–9]])

| Paradigma | Cosa riceve chi impara | Esempio |
|---|---|---|
| **Supervisionato** | coppie **input/output** (training set etichettato) | immagini con l'etichetta "salmone"/"branzino" |
| **Non supervisionato** | **solo input**, nessuna uscita; deve modellare i dati | **clustering** di pixel in gruppi simili |
| **Semi-supervisionato** | **poche** coppie input/output + **molti** dati non etichettati, sfruttati anch'essi | poche immagini annotate + migliaia non annotate |
| **Active learning** | chi impara **interroga** un supervisore (oracolo) per farsi etichettare i campioni che sceglie lui | chiede all'esperto di etichettare solo i pixel più dubbi |
| **Reinforcement** | un **agente** agisce in un **ambiente** e riceve **ricompense**; prova azioni diverse per capire come risponde l'ambiente e massimizzare la ricompensa | robot che impara a camminare |

> [!example] Supervisionato vs non supervisionato (domanda 17)
> **Supervisionato**: conosco le classi e ho campioni etichettati di ciascuna, ad esempio "acqua", "vegetazione", "asfalto". Addestro il classificatore ad associare $\mathbf{x}\mapsto y$. È il caso di tutto il [[00 Indice Chapter 4|Chapter 4]].
> **Non supervisionato**: ho solo i vettori $\mathbf{x}$; l'algoritmo trova da solo gruppi (cluster) di campioni simili, che poi interpreto io. Un esempio nel corso è l'**EM** su una mistura di Gaussiane ([[08 EM Algorithm|Chapter 2]]): stima le componenti senza sapere a quale appartiene ogni campione.
> Il semi-supervisionato e l'active learning nascono dal fatto che **etichettare costa** (serve un esperto, un sopralluogo, un medico).

## Task supervisionati ([[Machine Learning-Chapter-1.pdf#page=10|slide 10–11]])

| Task | Uscita | Esempio in slide |
|---|---|---|
| **Classificazione binaria** | una tra **2** classi | immagine aerea → mappa binaria oggetto/sfondo |
| **Classificazione multiclasse** | una tra **C > 2** classi | immagine → mappa di copertura del suolo a più colori |
| **Classificazione multilabel** | **più etichette contemporaneamente** (vettore di 0/1) | una cella dell'immagine → asfalto 0, pannello solare 1, albero 0, auto 1 |
| **Captioning** | una **frase** | "Eight cars on the right in a parking lot." |
| **Regressione** | un **valore continuo** | da uno spettro → saccarosio 23.65 g/l |
| **Ranking** | un **ordinamento / priorità** | documento → "Priority 1" |

> [!note] Multiclasse vs multilabel
> Multiclasse: **una sola** etichetta per campione, scelta tra tante. Multilabel: un campione può avere **più etichette insieme** (nella stessa cella ci sono sia un'auto sia un pannello solare).

> [!tip] Classificazione vs regressione → cambia la loss
> In classificazione l'errore si conta (loss 0-1, confusion matrix, [[08 Metriche - confusion matrix e ROC|Chapter 4]]). In regressione l'uscita è continua e l'errore si misura con **MSE, RMSE, MAE, coefficiente di correlazione**: vedi [[99 Formulario e domande Chapter 1#Loss function per la regressione|formulario]] (domanda 30).

## Autoverifica
> [!question]- Differenza tra segnale mono e multidimensionale?
> Mono: dipende da una sola variabile, $f(\lambda)$ (es. ECG nel tempo). Multi: dipende da più variabili insieme, $g(\lambda_1,\lambda_2,\dots)$ (es. immagine multispettrale: 2 coordinate spaziali + banda).

> [!question]- Quali sono i passi dell'acquisizione?
> Processo fisico → segnali fisici → sensori → campionamento (discretizza le variabili) → quantizzazione (discretizza i valori) → segnale digitale n-D.

> [!question]- Elenca i cinque paradigmi di apprendimento.
> Supervisionato (coppie input/output), non supervisionato (solo input, es. clustering), semi-supervisionato (poche etichette + molti non etichettati), active (chiede all'oracolo le etichette), reinforcement (agente, ambiente, ricompense).

> [!question]- Elenca i task supervisionati e un esempio per ciascuno.
> Binaria, multiclasse, multilabel, captioning, regressione, ranking (vedi tabella).
