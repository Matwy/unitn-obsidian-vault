---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Maximum-likelihood and Bayesian parameter estimation

Slide: [[07_parameter_estimation.pdf]] (Passerini, 36 slide: 18 di lezione + appendice)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Parti da qui
> Se simboli come $\propto$, $\Gamma(\cdot)$ o "one-hot" non ti dicono niente, leggi prima [[00a Prerequisiti Parameter Estimation]].

> [!info] Collegamento con Melgani
> ML e stima Bayesiana li hai già visti nel [[00 Indice Chapter 2|Chapter 2]] (soprattutto [[03 Maximum Likelihood Estimation]] e [[05 Stima Bayesiana]]). Passerini li riprende con un taglio diverso: **distribuzioni discrete** (moneta, dado), **prior coniugati** e **pseudo-conteggi**. Sono la base per le Bayesian networks e il Naive Bayes delle lezioni successive.

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Parameter Estimation]] | – |
| 1 | [[01 ML, MAP e stima Bayesiana completa]] | 1–5 |
| 2 | [[02 Statistiche sufficienti e prior coniugati]] | 6–7 |
| 3 | [[03 Bernoulli e Beta - la moneta]] | 8–13 |
| 4 | [[04 Multinomiale e Dirichlet - il dado]] | 14–18 |
| 5 | [[05 Appendice - ML della Gaussiana multivariata]] | 19–26 |
| 6 | [[06 Appendice - Bayes per la Gaussiana (Normal-Gamma e Normal-Wishart)]] | 27–36 |
| ★ | [[99 Formulario e domande Parameter Estimation]] | ripasso |

## Mappa della lezione
```mermaid
graph TD
  A[Stimare θ dai dati D] --> B[Stima puntuale]
  A --> C[Bayes completo: media su tutti i θ]
  B --> D[ML: argmax p D given θ]
  B --> E[MAP: argmax p D given θ · p θ]
  C --> F[Predittiva: integrale di p x given θ · p θ given D]
  E --> G[Prior coniugati: posterior in forma chiusa]
  F --> G
  G --> H[Bernoulli + Beta]
  G --> I[Multinomiale + Dirichlet]
  G --> J[Gaussiana + Normal-Gamma / Normal-Wishart]
```

## Il filo logico in 5 righe
1. **ML** sceglie il $\theta$ che rende i dati più probabili; **MAP** aggiunge un **prior** $p(\theta)$; **Bayes completo** non sceglie un solo $\theta$ ma fa la **media delle predizioni** pesata dalla posterior.
2. Per la stima bastano le **statistiche sufficienti** (es. numero di teste e croci): il resto del dataset non serve.
3. Se il prior è **coniugato** alla likelihood, la posterior resta nella stessa famiglia e aggiornarla vuol dire solo **sommare conteggi**.
4. Moneta (Bernoulli + Beta): ML $=\frac{h}{h+t}$, Bayes $=\frac{h+\alpha_h}{N+\alpha}$. Dado (Multinomiale + Dirichlet): ML $=\frac{N_k}{N}$, Bayes $=\frac{N_k+\alpha_k}{N+\alpha}$.
5. Gli $\alpha$ del prior sono **esperimenti immaginari** (equivalent sample size): con $\alpha\to0$ si torna a ML.
