---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# Chapter 3 – Feature Reduction

Slide: [[Machine Learning-Chapter-3.pdf]] (Melgani, 60 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Parti da qui
> Il capitolo usa matrici, autovalori, proiezioni e un po' di calcolo combinatorio. Se ti mancano, leggi prima [[00a Prerequisiti Chapter 3]]: tutto spiegato da zero con esempi numerici. Molte cose si appoggiano al [[00 Indice Chapter 2|Chapter 2]] (Gaussiana, matrice di covarianza).

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 3]] | – |
| 1 | [[01 Introduzione e Hughes Effect]] | 1–12 |
| 2 | [[02 Feature Selection e Divergenza]] | 13–21 |
| 3 | [[03 Bhattacharyya e Jeffries-Matusita]] | 22–27 |
| 4 | [[04 Strategie di ricerca - SFS e SBS]] | 28–36 |
| 5 | [[05 Feature Extraction]] | 37–40 |
| 6 | [[06 PCA - Principal Component Analysis]] | 41–49 |
| 7 | [[07 LDA - Linear Discriminant Analysis]] | 50–56 |
| 8 | [[08 PCA vs LDA]] | 57–60 |
| ★ | [[99 Formulario e domande Chapter 3]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A[Troppe feature: Hughes effect] --> B[Feature Reduction]
  B --> C[Selection: scelgo un sottoinsieme]
  B --> D[Extraction: combino le feature]
  C --> E[Misura di separabilità J]
  C --> F[Strategia di ricerca]
  E --> E1[Divergenza]
  E --> E2[Bhattacharyya]
  E --> E3[Jeffries-Matusita]
  F --> F1[Esaustiva: ottima ma costosa]
  F --> F2[SFS / SBS: subottime ma veloci]
  D --> G[PCA: rappresentare, non supervisionata]
  D --> H[LDA: discriminare, supervisionata]
```

## Il filo logico in 5 righe
1. Aggiungere feature **sembra** aiutare, ma con pochi campioni oltre un certo punto l'accuratezza **peggiora** (**Hughes effect** / curse of dimensionality): lo spazio si svuota e le stime diventano inaffidabili.
2. Quindi vogliamo **ridurre** le feature da $n$ a $m<n$ **mantenendo** la capacità di discriminare tra le classi.
3. **Feature selection**: scelgo $m$ delle $n$ feature originali. Servono una **misura di separabilità** $J$ (divergenza, Bhattacharyya, JM) e una **strategia di ricerca** (esaustiva o SFS/SBS).
4. **Feature extraction**: creo $m$ nuove feature come **combinazioni lineari** delle originali, $\mathbf{y}=\Phi^t\mathbf{x}$.
5. Due modi di scegliere $\Phi$: **PCA** (minimizza l'errore di ricostruzione, non usa le etichette) e **LDA** (massimizza la separazione tra classi, usa le etichette).
