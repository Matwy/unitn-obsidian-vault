---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# Chapter 4 – Supervised Classification

Slide: [[Machine Learning-Chapter-4.pdf]] (Melgani, 79 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Parti da qui
> Il capitolo usa il teorema di Bayes, la Gaussiana multivariata, la geometria degli iperpiani, un po' di entropia e le basi dei test d'ipotesi. Se ti mancano, leggi prima [[00a Prerequisiti Chapter 4]]: tutto spiegato da zero con esempi numerici. Molte cose si appoggiano al [[00 Indice Chapter 2|Chapter 2]] (stima delle pdf) e al [[00 Indice Chapter 3|Chapter 3]] (errore di Bayes, overfitting).

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 4]] | – |
| 1 | [[01 Introduzione, MDM e Box classifier]] | 1–8 |
| 2 | [[02 Classificazione Bayesiana - MAP e ML]] | 9–15 |
| 3 | [[03 Teoria del rischio minimo]] | 16–22 |
| 4 | [[04 Funzioni discriminanti Gaussiane]] | 23–42 |
| 5 | [[05 Decision Trees e impurità]] | 43–53 |
| 6 | [[06 CART - stop, pruning ed esempi]] | 54–62 |
| 7 | [[07 Errore di generalizzazione e cross-validation]] | 63–67 |
| 8 | [[08 Metriche - confusion matrix e ROC]] | 68–73 |
| 9 | [[09 Confronto tra classificatori - T-test e McNemar]] | 74–79 |
| ★ | [[99 Formulario e domande Chapter 4]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A[Classificazione supervisionata] --> B[Parametrica]
  A --> C[Non parametrica]
  B --> B1[MDM / Box]
  B --> B2[Bayesiana]
  C --> C1[Decision Trees / CART]
  C --> C2[Neural Nets, SVM: altri capitoli]
  B2 --> D[Criteri di decisione]
  D --> D1[MAP: minimo errore]
  D --> D2[ML: priori uguali]
  D --> D3[Rischio minimo: costi diversi]
  D --> E[Funzioni discriminanti]
  E --> E1[Gaussiane: lineari o quadratiche]
  A --> F[Valutazione]
  F --> F1[Cross-validation]
  F --> F2[Confusion matrix, ROC]
  F --> F3[T-test, McNemar]
```

## Il filo logico in 5 righe
1. Con i campioni di training **etichettati** costruisco un **modello per ogni classe** e assegno un nuovo $\mathbf{x}$ alla classe che ottimizza un **criterio di decisione**. I modelli più semplici sono **MDM** (solo il baricentro) e **Box** (baricentro + deviazione standard).
2. Il criterio ottimo è **Bayesiano**: **MAP** (massima posterior) minimizza la probabilità d'errore; **ML** è lo stesso con priori uguali; il **rischio minimo** generalizza entrambi pesando gli errori con dei **costi**.
3. Ogni criterio si scrive come **funzioni discriminanti** $g_i(\mathbf{x})$: con classi **Gaussiane** la frontiera è un **iperpiano** se le covarianze sono uguali, una **iperquadrica** se sono diverse.
4. Per dati **nominali** (non numerici) si usano i **Decision Trees**: una sequenza di domande costruita scegliendo a ogni nodo lo split che **riduce di più l'impurità** (CART), poi fermandosi o potando per non fare overfitting.
5. Per **valutare** un classificatore stimo l'errore di generalizzazione con la **cross-validation**, lo riassumo con **confusion matrix**, **ROC/AUC**, e decido se due classificatori differiscono davvero con **T-test** o **McNemar**.
