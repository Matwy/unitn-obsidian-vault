---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Feature Extraction
Slide: [[Machine Learning-Chapter-3.pdf#page=37|slide 37]] → [[Machine Learning-Chapter-3.pdf#page=40|slide 40]] · [[00 Indice Chapter 3|↑ Indice]]

## L'idea ([[Machine Learning-Chapter-3.pdf#page=37|slide 37]])
Un approccio alternativo alla feature reduction è **combinare** le feature: si chiama **feature extraction**.

**Vantaggio potenziale**: a parità di numero $m$ di feature finali, perde **meno informazione** della feature selection (che può solo scartare, non ricombinare).

### Esempio: da cartesiane a polari
- **Spazio originale** $(x_1,x_2)$: la classe $\omega_2$ occupa un **cerchio** centrato nell'origine, la classe $\omega_1$ tutto il resto. **Nessuna** delle due feature originali, da sola, separa le classi (proiettando su $x_1$ le classi si sovrappongono).
- **Trasformazione** in coordinate polari:
$$
R=\sqrt{x_1^2+x_2^2},\qquad
\Phi=\begin{cases}\arctan(x_2/x_1) & x_1\ge0\\ \operatorname{sign}(x_2)\,\pi+\arctan(x_2/x_1) & x_1<0\end{cases}
$$
- **Spazio trasformato** $(R,\Phi)$: $\omega_2$ è la striscia $R<r_0$, $\omega_1$ la striscia $R>r_0$. La **sola** nuova feature $R$ discrimina **perfettamente** tra $\omega_1$ e $\omega_2$: siamo passati da 2 feature a 1 **senza perdere nulla**, cosa impossibile per selezione.

(Questa trasformazione è **non lineare**; il resto del capitolo si concentra su quelle lineari.)

## Questioni di progetto ([[Machine Learning-Chapter-3.pdf#page=38|slide 38]])
- Trasformazioni **lineari** vs **non lineari**.
- Uso delle **etichette di classe** o no (supervisionato vs non supervisionato).
- **Obiettivo di training** (cosa ottimizza la trasformazione):

| Obiettivo | Metodo |
|---|---|
| minimizzare l'errore di classificazione | discriminative training |
| massimizzare la separabilità tra classi | **Linear Discriminant Analysis (LDA)** |
| conservare le direzioni "interessanti" | projection pursuit |
| minimizzare l'errore di ricostruzione | **Principal Component Analysis (PCA)** |
| rendere le feature il più possibile indipendenti | Independent Component Analysis (ICA) |

## Trasformazioni lineari ([[Machine Learning-Chapter-3.pdf#page=39|slide 39]])
Le **combinazioni lineari** sono particolarmente attraenti perché **semplici da calcolare** e **trattabili analiticamente**.

I metodi lineari **proiettano** i dati ad alta dimensione su uno spazio a dimensione più bassa. Vantaggi:
- **complessità ridotta** in stima e classificazione;
- possibilità di **esaminare visivamente** i dati multivariati in 2 o 3 dimensioni.

> [!important] Formulazione
> Dato $\mathbf{x}\in\mathbb{R}^n$, trovare una trasformazione lineare $\Phi$ tale che
> $$\mathbf{y}=\Phi^t\mathbf{x}\in\mathbb{R}^m,\qquad m<n$$
> $\Phi$ è una matrice $n\times m$; le sue **colonne** $\phi_1,\dots,\phi_m$ sono le nuove **direzioni**, e ogni nuova feature è $y_k=\phi_k^t\mathbf{x}$ (→ [[00a Prerequisiti Chapter 3#3.2 Proiezione su una direzione ⚠️|proiezioni]]).

## PCA vs LDA in una riga ([[Machine Learning-Chapter-3.pdf#page=40|slide 40]])
Due approcci classici per trovare la trasformazione lineare ottima:

| | **PCA** – Principal Components Analysis | **LDA** – Linear Discriminant Analysis |
|---|---|---|
| Cerca la proiezione che… | **rappresenta** meglio i dati (nel senso dei minimi quadrati) | **separa** meglio le classi (⚠️ la slide dice "in a least squares sense", ma per LDA è impreciso: il criterio è quello di Fisher, non i minimi quadrati) |
| Usa le etichette? | no (non supervisionata) | sì (supervisionata) |
| Criterio | minimo errore di ricostruzione = massima varianza | massimo rapporto tra dispersione inter-classe e intra-classe |
| Appunti | [[06 PCA - Principal Component Analysis]] | [[07 LDA - Linear Discriminant Analysis]] |

## Autoverifica
> [!question]- Perché la feature extraction può perdere meno informazione della selection?
> Perché può ricombinare tutte le feature originali in poche nuove; la selection può solo scartarne. Esempio: coordinate polari, $R$ da sola separa classi che nessuna feature cartesiana separa.

> [!question]- Scrivi la forma generale di una feature extraction lineare.
> $\mathbf{y}=\Phi^t\mathbf{x}$, $\Phi$ matrice $n\times m$ con $m<n$, colonne = nuove direzioni.

> [!question]- Quali sono i vantaggi delle trasformazioni lineari?
> Semplici da calcolare, trattabili analiticamente, riducono la complessità, permettono la visualizzazione in 2-3 D.

> [!question]- PCA vs LDA: qual è la differenza di obiettivo?
> PCA: miglior rappresentazione (ricostruzione) dei dati, non usa le classi. LDA: miglior separazione tra classi, usa le etichette.
