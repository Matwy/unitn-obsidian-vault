---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Sistema ML: schema a blocchi e fasi di progetto
Slide: [[Machine Learning-Chapter-1.pdf#page=12|slide 12]] → [[Machine Learning-Chapter-1.pdf#page=13|slide 13]] · [[00 Indice Chapter 1|↑ Indice]]

> [!important] Le due slide più importanti del capitolo
> Le domande 17 e 34 partono esattamente da qui: "descrivi lo schema a blocchi e le fasi di progetto di un sistema ML, con esempi". Non distinguerle: lo **schema a blocchi** descrive come funziona il sistema **una volta costruito**; le **fasi di progetto** descrivono come **lo costruisci**.

## Schema a blocchi ([[Machine Learning-Chapter-1.pdf#page=12|slide 12]])
```mermaid
graph TD
  PW([Mondo fisico]) --> A[Acquisizione]
  A --> B[Pre-processing]
  B --> C[Feature extraction]
  C --> D[Classificazione]
  D --> E[Post-processing]
  E --> F([Decisione])
  S{{Supervisore}} -.-> A
  S -.-> B
  S -.-> C
  S -.-> D
  S -.-> E
  F -.-> S
```

| Blocco | Cosa fa | Esempio pesci | Esempio ECG |
|---|---|---|---|
| **Acquisizione** | prende il segnale dal mondo fisico con sensori e lo digitalizza | telecamera sul nastro trasportatore | elettrodi + campionamento |
| **Pre-processing** | pulisce e prepara il dato: riduzione del rumore, normalizzazione, **segmentazione** | separo ogni pesce dagli altri e dallo sfondo | filtro il rumore di rete e la deriva della linea di base |
| **Feature extraction** | calcola poche **misure discriminanti** che riassumono il campione → vettore $\mathbf{x}$ | lunghezza, luminosità, larghezza | durata e ampiezza dei complessi QRS, frequenza cardiaca |
| **Classificazione** | assegna $\mathbf{x}$ a una classe secondo un criterio di decisione | salmone / branzino | normale / patologia |
| **Post-processing** | raffina l'uscita del classificatore: regolarizzazione spaziale, fusione di più classificatori, uso del contesto, dei costi | se il pesce è dubbio, scegli la classe il cui errore costa meno | conferma la patologia solo se appare su più battiti |
| **Decisione** | l'azione finale | instrado il pesce nella cassa giusta | allarme al medico |

**Il supervisore** (linee tratteggiate) è l'esperto o il progettista: osserva la decisione finale e **retroagisce** su tutti i blocchi (cambio sensore, filtro diverso, feature diverse, altro classificatore). Nel caso supervisionato fornisce anche le **etichette** del training set.

> [!tip] Collegamenti con gli altri capitoli
> - Feature extraction e selection → [[00 Indice Chapter 3|Chapter 3]] (divergenza, JM, SFS/SBS, PCA, **LDA**).
> - Classificazione → [[00 Indice Chapter 4|Chapter 4]] (MAP, ML, rischio minimo, alberi), che usa le pdf stimate nel [[00 Indice Chapter 2|Chapter 2]].
> - Post-processing e decisione → il rischio minimo ([[03 Teoria del rischio minimo]]) sposta la soglia in base ai **costi** delle azioni.

## Fasi di progetto ([[Machine Learning-Chapter-1.pdf#page=13|slide 13]])
```mermaid
graph TD
  S([Start]) --> A[Collect data<br/>raccolta dati]
  A --> B[Select features<br/>scelta delle feature]
  B --> C[Choose model<br/>scelta del modello]
  C --> D[Train classifier<br/>addestramento]
  D --> E[Evaluate classifier<br/>valutazione]
  E --> X([End])
  E -. non soddisfacente .-> A
  P((Prior knowledge<br/>conoscenza a priori)) -.-> A
  P -.-> B
  P -.-> C
  P -.-> D
```

| Fase | Cosa si fa | Problemi / concetti collegati |
|---|---|---|
| **Collect data** | raccolgo campioni **rappresentativi** e, se supervisionato, le loro **etichette** | spesso la parte più costosa; pochi campioni → stime cattive ([[01 Introduzione e Hughes Effect|Hughes]]) |
| **Select features** | scelgo le grandezze più **discriminanti**, cioè quelle per cui le classi sono separate | feature selection/extraction, separabilità, **LDA** (la direzione migliore massimizza distanza tra classi e compattezza dentro le classi) |
| **Choose model** | scelgo la famiglia di classificatori (lineare, Gaussiano, albero, K-NN…) | **complessità**: troppo semplice → errore di approssimazione; troppo complesso → **overfitting** |
| **Train classifier** | stimo i parametri del modello sui dati di training ottimizzando una **funzione di costo** | stima ML/Bayesiana delle pdf, rischio empirico |
| **Evaluate classifier** | stimo l'errore su dati **non usati** in training | hold-out, **k-fold**, leave-one-out; confusion matrix, ROC ([[07 Errore di generalizzazione e cross-validation]], [[08 Metriche - confusion matrix e ROC]]) |

- Il processo è **iterativo**: la freccia tratteggiata da *Evaluate* torna a tutte le fasi precedenti. Se il risultato non va bene, posso raccogliere altri dati, cambiare feature, cambiare modello o riaddestrare.
- La **conoscenza a priori** sul problema (prior knowledge) guida **ogni** fase: un biologo sa che la luminosità distingue i pesci; un esperto di telerilevamento sa quali bande servono per la vegetazione. In senso Bayesiano entra anche come **probabilità a priori** delle classi.

> [!example] Fasi di progetto sull'esempio dei pesci
> 1. **Dati**: fotografo centinaia di pesci e un esperto dice quali sono salmoni e quali branzini.
> 2. **Feature**: provo la lunghezza (pessima), la luminosità (meglio), luminosità + larghezza (meglio ancora) → [[03 Esempio fish-packing - feature e overfitting|file 03]].
> 3. **Modello**: un classificatore lineare nello spazio 2-D.
> 4. **Training**: cerco la retta che minimizza il numero di errori sul training.
> 5. **Valutazione**: misuro l'errore con k-fold. Se è troppo alto torno al punto 2 o 3.

## Autoverifica
> [!question]- Disegna lo schema a blocchi di un sistema ML e spiega ogni blocco.
> Mondo fisico → acquisizione → pre-processing → feature extraction → classificazione → post-processing → decisione, con il supervisore che retroagisce su tutti i blocchi (vedi tabella).

> [!question]- Disegna le fasi di progetto.
> Start → collect data → select features → choose model → train classifier → evaluate classifier → end; ciclo di ritorno dalla valutazione; prior knowledge che entra in tutte le fasi.

> [!question]- Differenza tra schema a blocchi e fasi di progetto?
> Lo schema a blocchi è la catena di elaborazione **in funzionamento**; le fasi di progetto sono i passi **per costruirla**. Le feature compaiono in entrambi: nello schema come blocco di calcolo, nelle fasi come scelta di progetto.

> [!question]- Qual è la feature migliore in termini di discriminazione?
> Quella che rende le classi **lontane tra loro** e **compatte** al loro interno (poca sovrapposizione delle pdf). È il criterio di Fisher dell'[[07 LDA - Linear Discriminant Analysis|LDA]], e si misura con le distanze di separabilità del [[02 Feature Selection e Divergenza|Chapter 3]].
