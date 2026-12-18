---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
  - ripasso
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame (Chapter 1)
[[00 Indice Chapter 1|↑ Indice]]

> [!note] Cosa c'è qui che non è nelle slide
> Il Chapter 1 ha pochissime formule. Le **loss function per la regressione** (domanda 30) e la domanda "**cosa fare se l'accuratezza è bassa / come ridurre falsi e mancati allarmi**" (domande 17 e 34) non sono nelle slide del capitolo, ma sono state chieste all'orale. Le ho aggiunte qui collegandole agli altri capitoli.

## Formulario

### Notazione di base

| | Formula |
|---|---|
| Segnale 1-D | $f(\lambda)$ |
| Segnale n-D | $g(\lambda_1,\lambda_2,\dots)$ |
| Vettore di feature (pesci) | $\mathbf{x}=[x_1,x_2]=[\text{luminosità},\text{larghezza}]$ |
| Training set supervisionato | $\{(\mathbf{x}_i,y_i)\}_{i=1}^N$ |
| Training set non supervisionato | $\{\mathbf{x}_i\}_{i=1}^N$ |

### Loss function per la regressione
Con $y_i$ valore vero, $\hat y_i$ valore predetto, $N$ campioni di test:

| Misura | Formula | Commento |
|---|---|---|
| **MSE** (mean squared error) | $\displaystyle \text{MSE}=\frac1N\sum_{i=1}^N(y_i-\hat y_i)^2$ | penalizza molto gli errori grandi (quadrato); unità al quadrato |
| **RMSE** (root MSE) | $\displaystyle \text{RMSE}=\sqrt{\frac1N\sum_{i=1}^N(y_i-\hat y_i)^2}$ | stessa **unità di misura** di $y$ → interpretabile ("sbaglio in media di 0.5 g/l") |
| **MAE** (mean absolute error) | $\displaystyle \text{MAE}=\frac1N\sum_{i=1}^N\lvert y_i-\hat y_i\rvert$ | più **robusto agli outlier** del MSE |
| **Coefficiente di correlazione** | $\displaystyle \rho=\frac{\sum_i(y_i-\bar y)(\hat y_i-\bar{\hat y})}{\sqrt{\sum_i(y_i-\bar y)^2}\sqrt{\sum_i(\hat y_i-\bar{\hat y})^2}}$ | $\rho\in[-1,1]$, ideale $\rho=1$; misura quanto le predizioni **seguono linearmente** i valori veri |

> [!warning] Il coefficiente di correlazione da solo non basta
> $\rho$ ignora **offset** e **scala**: se $\hat y_i=2y_i+3$ vale $\rho=1$ anche se tutte le predizioni sono sbagliate. Per questo si riporta **insieme** a un errore come RMSE o MAE. Con il grafico "predetto vs vero": $\rho$ dice quanto i punti stanno su una retta, RMSE quanto stanno vicini alla bisettrice.

> [!example] Esempio numerico
> $y=[2,4,6]$, $\hat y=[3,4,8]$ → errori $[-1,0,-2]$.
> MSE $=(1+0+4)/3=1.67$; RMSE $=1.29$; MAE $=(1+0+2)/3=1$.

### Loss di classificazione e rischio (richiamo dal [[07 Errore di generalizzazione e cross-validation|Chapter 4]])

| | Formula |
|---|---|
| Loss 0-1 ($y\in\{-1,+1\}$) | $L(y,f(\mathbf{x},\alpha))=\frac12\lvert y-f(\mathbf{x},\alpha)\rvert$ |
| Rischio atteso | $R(\alpha)=\int L(y,f(\mathbf{x},\alpha))\,p(\mathbf{x},y)\,d\mathbf{x}\,dy$ |
| Rischio empirico | $R_{emp}(\alpha)=\frac1N\sum_{i=1}^N L(y_i,f(\mathbf{x}_i,\alpha))$ |

## Schemi da saper disegnare a memoria
1. **Acquisizione**: processo fisico → segnali fisici → sensori → campionamento → quantizzazione → segnale digitale n-D.
2. **Schema a blocchi**: mondo fisico → acquisizione → pre-processing → feature extraction → classificazione → post-processing → decisione, con il **supervisore** collegato a tutti i blocchi.
3. **Fasi di progetto**: start → collect data → select features → choose model → train → evaluate → end, con il **ritorno** dalla valutazione e la **prior knowledge** che entra in ogni fase.
4. **Pesci**: due istogrammi sovrapposti con la soglia; piano luminosità–larghezza con una retta e con una frontiera contorta (overfitting).

## Risposte pronte per le domande d'orale

### Domanda 34 – Schema e fasi di progetto di un sistema ML, fino a "come riduco falsi e mancati allarmi"
È una domanda "a catena": Melgani usa ogni fase per saltare a un altro capitolo. Traccia da seguire:
1. **Schema a blocchi** con l'esempio dei pesci o dell'ECG ([[02 Sistema ML - schema a blocchi e fasi di progetto|file 02]]).
2. **Acquisizione e feature extraction** → "qual è la feature migliore?" La più **discriminante**: classi lontane e compatte, pdf poco sovrapposte. Cita il criterio di Fisher dell'**LDA**: $J(\mathbf w)=\frac{(\tilde m_1-\tilde m_2)^2}{\tilde s_1^2+\tilde s_2^2}$ ([[07 LDA - Linear Discriminant Analysis|LDA]]).
3. **Selezione delle feature** → più feature non è sempre meglio: **Hughes effect** e **overfitting** ([[01 Introduzione e Hughes Effect|Hughes]]).
4. **Training e valutazione** → errore di generalizzazione stimato con **k-fold** ([[07 Errore di generalizzazione e cross-validation|CV]]).
5. **Classificatore binario** → criterio **MAP**, le quattro probabilità $P_D, P_M, P_F, P_C$ ([[02 Classificazione Bayesiana - MAP e ML|MAP]], [[08 Metriche - confusion matrix e ROC|metriche]]).
6. **Accuratezza bassa / ridurre $P_F$ e $P_M$** → vedi sotto.

### Cosa fare se l'accuratezza è bassa (domande 17 e 34)
Si ripercorrono **all'indietro** le fasi di progetto:

| Dove agire | Cosa fare | Perché |
|---|---|---|
| **Valutazione** | controllare che la stima sia affidabile (k-fold invece di un solo hold-out) e confrontare errore di **training** e di **test** | training alto e test basso = **overfitting**; entrambi bassi = modello troppo semplice (underfitting) |
| **Dati** | raccogliere **più campioni**, etichette più affidabili, pre-processing migliore (meno rumore) | più dati riducono l'errore di stima e spostano più avanti il picco di Hughes |
| **Feature** | aggiungere feature **più discriminanti** (pesci: lunghezza → luminosità → luminosità + larghezza) o **ridurre** quelle inutili (selection/extraction) | se le pdf si sovrappongono, nessun classificatore può far bene (errore di Bayes) |
| **Modello** | se c'è overfitting un modello **più semplice** (pruning, $k$ più grande nel K-NN, finestra di Parzen più larga); se c'è underfitting uno **più complesso** (frontiera quadratica invece che lineare) | compromesso errore di approssimazione / errore di stima |
| **Iperparametri** | sceglierli con **cross-validation** (annidata se poi riporto l'accuratezza) | stima onesta |

### Ridurre falsi allarmi **e** mancati allarmi insieme
- Spostando solo la **soglia** (o cambiando i costi nella [[03 Teoria del rischio minimo|matrice del rischio minimo]]) mi muovo **lungo la stessa curva ROC**: se $P_F$ scende, $P_M$ sale, e viceversa. Posso solo scegliere il compromesso migliore per l'utente (es. in medicina meglio pochi mancati allarmi).
- Per ridurli **entrambi** devo ottenere una **ROC migliore**, cioè più vicina all'angolo in alto a sinistra, con **AUC** più alta. Serve un classificatore migliore: feature più discriminanti (pdf meno sovrapposte), più dati, un modello più adatto. Si torna alla tabella sopra.

### Domanda 17 – Design phase, supervisionato vs non supervisionato, loss, CV, confusion matrix
Traccia: fasi di progetto ([[02 Sistema ML - schema a blocchi e fasi di progetto|file 02]]) → supervisionato vs non supervisionato con esempio ([[01 Segnali e tipi di apprendimento|file 01]]) → loss per la regressione (MSE, RMSE, MAE, $\rho$, sopra) → k-fold e leave-one-out ([[07 Errore di generalizzazione e cross-validation|CV]]) → confusion matrix binaria e multiclasse, accuracy, precision, recall ([[08 Metriche - confusion matrix e ROC|metriche]]) → cosa fare con accuratezza bassa (sopra).

## Autoverifica
> [!question]- Differenza tra apprendimento supervisionato e non supervisionato? Esempi.
> Supervisionato: training con coppie $(\mathbf{x}_i,y_i)$, impara la mappa $\mathbf{x}\mapsto y$ (classificare pesci con esempi etichettati). Non supervisionato: solo $\mathbf{x}_i$, trova strutture nei dati (clustering, EM su mistura di Gaussiane).

> [!question]- Cosa sono semi-supervisionato e active learning, e perché esistono?
> Semi-supervisionato: poche etichette + molti dati non etichettati usati anch'essi. Active: il modello chiede all'oracolo di etichettare i campioni che sceglie. Esistono perché etichettare costa.

> [!question]- Differenza tra classificazione multiclasse e multilabel?
> Multiclasse: una sola etichetta tra $C>2$. Multilabel: più etichette contemporaneamente per lo stesso campione.

> [!question]- Scrivi MSE, RMSE, MAE e coefficiente di correlazione. Perché RMSE invece di MSE?
> Vedi tabella. RMSE ha la stessa unità di misura di $y$. MAE è più robusto agli outlier. $\rho$ misura l'accordo lineare ma ignora offset e scala, quindi va affiancato a un errore.

> [!question]- Disegna lo schema a blocchi e descrivi ogni blocco con un esempio.
> Vedi [[02 Sistema ML - schema a blocchi e fasi di progetto|file 02]], tabella dei blocchi (pesci ed ECG).

> [!question]- Cosa insegna l'esempio dei pesci?
> La scelta delle feature è decisiva (lunghezza < luminosità < luminosità + larghezza). Bisogna definire modello e funzione di costo. Una frontiera troppo complessa fa overfitting: conta la generalizzazione su campioni nuovi.

> [!question]- Il modello ha accuratezza bassa: cosa fai?
> Verifico la stima (k-fold), distinguo overfitting da underfitting confrontando errore di training e di test, poi agisco su dati, feature, modello e iperparametri (vedi tabella).

> [!question]- L'utente vuole meno falsi allarmi e meno mancati allarmi. Cosa fai?
> Con la sola soglia (o i costi) mi muovo lungo la ROC e scambio l'uno con l'altro. Per ridurli entrambi serve una ROC migliore (AUC più alta): feature più discriminanti, più dati, un modello migliore.
