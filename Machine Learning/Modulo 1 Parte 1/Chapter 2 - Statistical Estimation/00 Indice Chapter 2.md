---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# Chapter 2 – Statistical Estimation Theory

Slide: [[Machine Learning-Chapter-2.pdf]] (Melgani, 77 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Parti da qui
> Se le formule ti sembrano incomprensibili, leggi prima [[00a Prerequisiti Chapter 2]]: notazione, probabilità, vettori/matrici, log e derivate spiegati da zero, con esempi da fare a mano.

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 2]] | – |
| 1 | [[01 Introduzione e PDF Estimation]] | 1–8 |
| 2 | [[02 Stima parametrica e bontà dello stimatore]] | 9–16 |
| 3 | [[03 Maximum Likelihood Estimation]] | 17–19 |
| 4 | [[04 Modelli statistici e modello Gaussiano]] | 20–31 |
| 5 | [[05 Stima Bayesiana]] | 32–40 |
| 6 | [[06 Stima non parametrica e K-NN]] | 41–50 |
| 7 | [[07 Parzen Windows]] | 51–66 |
| 8 | [[08 EM Algorithm]] | 67–77 |
| ★ | [[99 Formulario e domande Chapter 2]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A[Stima della PDF p x] --> B[Parametrica]
  A --> C[Non parametrica]
  B --> D[Maximum Likelihood]
  B --> E[Bayesiana]
  B --> F[Dati incompleti: EM]
  C --> G[K-NN: K fisso, V varia]
  C --> H[Parzen: V fisso, K varia]
  C --> I[Orthogonal function approx.]
```

## Il filo logico in 5 righe
1. Vogliamo stimare $\hat p(\mathbf{x})$ il più vicino possibile alla vera $p(\mathbf{x})$ partendo da $N$ campioni iid.
2. Se conosciamo la **forma** della pdf → stimiamo solo i **parametri** $\theta$ (ML o Bayes).
3. Per giudicare uno stimatore guardiamo **bias**, **varianza** (vs. Cramér-Rao) e **proprietà asintotiche**.
4. Se non conosciamo la forma → metodi **non parametrici** basati su $\hat p = \frac{K}{NV}$ (K-NN o Parzen).
5. Se il modello dipende da variabili **nascoste** (es. mixture di Gaussiane) → **EM**.
