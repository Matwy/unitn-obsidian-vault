---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Introduzione e PDF Estimation
Slide: [[Machine Learning-Chapter-2.pdf#page=1|slide 1]] → [[Machine Learning-Chapter-2.pdf#page=8|slide 8]] · [[00 Indice Chapter 2|↑ Indice]]

## Perché la stima statistica ([[Machine Learning-Chapter-2.pdf#page=2|slide 2–4]])
- La **statistical estimation** può intervenire in diverse parti di un sistema di ML.
- **Obiettivo del capitolo**: studiare metodi e algoritmi per **stimare la distribuzione statistica** di un segnale stocastico a partire da un insieme di osservazioni (campioni).

Catena di un sistema di riconoscimento (slide 3):

`Physical World → Acquisition → Pre-processing → Feature Extraction → Recognition → Post-recognition → Decision`

La stima statistica può servire in **pre-processing**, **feature extraction** e **recognition**.

Schema generale (slide 4): una *information source* genera lo *observation space*; su di esso si fa **statistical modeling & estimation** (parametrico o non parametrico), che produce un output usato per:
- **Classification**
- **Detection**
- **Prediction**

## Tre categorie di segnali stocastici ([[Machine Learning-Chapter-2.pdf#page=5|slide 5]])

| Categoria | Sorgente d'informazione | Esempio |
|---|---|---|
| **Noisy deterministic signals** | **completamente nota**; il rumore entra in trasmissione/acquisizione | segnali PAM nelle telecomunicazioni |
| **Noisy parametric signals** | **parzialmente nota**: le osservazioni servono a stimare i parametri casuali che controllano il segnale | stima della velocità di un target nei sonar |
| **Noisy random signals** | **completamente ignota**: la stima si basa solo sulle osservazioni | rilevamento di oggetti sepolti con ground penetrating radar |

Il corso si concentra sulla **2ª e 3ª categoria** (le più comuni nelle applicazioni reali) e in particolare sulla stima della **probability density function (pdf)** (slide 6).

## Il problema della stima della pdf ([[Machine Learning-Chapter-2.pdf#page=7|slide 7]])
- $\mathbf{x} = (x_1, \dots, x_n)$: vettore di $n$ **feature** con pdf **sconosciuta** $p(\mathbf{x})$.
- $X = \{\mathbf{x}_1, \dots, \mathbf{x}_N\}$: insieme finito di $N$ campioni **iid** (independent and identically distributed) estratti da $p(\mathbf{x})$ → **training samples**.

> [!important] Obiettivo
> Determinare una stima $\hat p(\mathbf{x})$, basata sui campioni $X$, che sia **il più vicina possibile** alla vera pdf $p(\mathbf{x})$.

## Tassonomia degli approcci ([[Machine Learning-Chapter-2.pdf#page=8|slide 8]])
- **Parametrici**: si assume una forma nota (Gaussian, Gamma, Rayleigh, …) e si stimano i parametri.
- **Non parametrici**: nessuna forma assunta a priori.
  - **K-Nearest Neighbors**
  - **Parzen Windows**
  - **Orthogonal Function Approximation** (solo citato)

> [!tip] Da saper dire all'orale
> Differenza tra parametrico e non parametrico: nel parametrico il problema si riduce a stimare un vettore finito $\theta$; nel non parametrico si stima direttamente la pdf dai campioni, senza ipotesi sulla forma, al prezzo di servire molti più campioni.

## Autoverifica
> [!question]- Quali sono le tre categorie di segnali stocastici e in cosa differiscono?
> Deterministici rumorosi (sorgente nota), parametrici rumorosi (sorgente parzialmente nota, si stimano parametri), random rumorosi (sorgente ignota, ci si basa solo sulle osservazioni).

> [!question]- Cosa significa che i campioni sono iid e perché è importante?
> Indipendenti e identicamente distribuiti: ogni campione viene dalla stessa $p(\mathbf{x})$ ed è indipendente dagli altri. Permette di scrivere la likelihood come **prodotto** delle densità dei singoli campioni (vedi [[02 Stima parametrica e bontà dello stimatore]]).
