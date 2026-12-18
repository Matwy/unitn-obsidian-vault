---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Introduzione, MDM e Box classifier
Slide: [[Machine Learning-Chapter-4.pdf#page=1|slide 1]] → [[Machine Learning-Chapter-4.pdf#page=8|slide 8]] · [[00 Indice Chapter 4|↑ Indice]]

## Contenuto del capitolo ([[Machine Learning-Chapter-4.pdf#page=1|slide 1]])
Introduzione · Classificazione Bayesiana · Teoria del rischio minimo · Funzioni discriminanti · Decision Trees · Valutazione dell'accuratezza.

## Supervisionato: da cosa dipende il progetto ([[Machine Learning-Chapter-4.pdf#page=2|slide 2]])
A seconda che siano disponibili o no **campioni di training** (etichettati), si usano tecniche di apprendimento **supervisionato** o **non supervisionato**. Questo capitolo tratta la prima categoria.

Il progetto di un classificatore supervisionato dipende da:
1. l'insieme di **feature** disponibili (→ [[00 Indice Chapter 3|Chapter 3]] per sceglierle/ridurle);
2. l'insieme di **campioni di training** disponibili;
3. la **tipologia di modello** di classificazione adottato;
4. la **funzione di costo** da ottimizzare.

## Il problema formale ([[Machine Learning-Chapter-4.pdf#page=3|slide 3]])
- $\mathbf{x}=(x_1,\dots,x_n)$: vettore nello **spazio delle feature** $n$-dimensionale.
- $\Omega=\{\omega_1,\dots,\omega_C\}$: insieme di $C$ **classi**.
- $X$: insieme di $N$ **campioni di training**.

I campioni di training permettono di **integrare conoscenza a priori** sul problema nel progetto del classificatore, attraverso la definizione di un **modello statistico per ogni classe**.

> [!important] Definizione
> La **classificazione supervisionata** associa a ogni pattern $\mathbf{x}$ la classe che **ottimizza un criterio di decisione** predefinito, calcolato sulla base dei **modelli delle classi**.

## Tassonomia degli approcci supervisionati ([[Machine Learning-Chapter-4.pdf#page=4|slide 4]])
```mermaid
graph TD
  A[Approcci supervisionati] --> P[Parametrici]
  A --> NP[Non parametrici]
  P --> P1[Classificazione Bayesiana]
  P --> P2[MDM, Box]
  NP --> N1[Classificazione Bayesiana]
  NP --> N2[Decision Trees]
  NP --> N3[Neural Nets]
  NP --> N4[SVM]
```
La classificazione **Bayesiana** compare in entrambi i rami: la regola di decisione è la stessa, cambia **come stimi** $p(\mathbf{x}\mid\omega_i)$: con un modello parametrico (es. Gaussiana + ML) o non parametrico (Parzen, K-NN del [[00 Indice Chapter 2|Chapter 2]]).

---

## MDM: Minimum-Distance-to-Means ([[Machine Learning-Chapter-4.pdf#page=5|slide 5]])
### Ipotesi alla base
Funziona bene se vale **almeno una** delle due:
- le classi hanno una **piccola dispersione** dei campioni attorno al baricentro; **oppure**
- le classi hanno lo **stesso comportamento statistico** (cioè la stessa $\Sigma$).

### Come funziona
Il classificatore **MDM** modella ogni classe **solo con il suo baricentro** $\mathbf{m}_i$ (media dei campioni di training della classe), che fa da **prototipo della classe**.

Per classificare un pattern $\mathbf{x}$ non etichettato:
1. calcolo la **distanza** tra $\mathbf{x}$ e ciascuno dei $C$ prototipi;
2. assegno $\mathbf{x}$ alla **classe più vicina**.
$$\mathbf{x}\in\omega_j\iff\lVert\mathbf{x}-\mathbf{m}_j\rVert\le\lVert\mathbf{x}-\mathbf{m}_i\rVert\quad\forall i$$

> [!important] Frontiere lineari
> MDM partiziona lo spazio delle feature con **frontiere lineari**: tra due classi la frontiera è l'**asse** del segmento che unisce i due prototipi (iperpiano perpendicolare al segmento, per il punto medio; → [[00a Prerequisiti Chapter 4#5.2 Asse di un segmento|prerequisiti]]).

**Perché è lineare** (non è nelle slide, ma è una riga): $\lVert\mathbf{x}-\mathbf{m}_i\rVert^2=\mathbf{x}^t\mathbf{x}-2\mathbf{m}_i^t\mathbf{x}+\mathbf{m}_i^t\mathbf{m}_i$. Il termine $\mathbf{x}^t\mathbf{x}$ è uguale per tutte le classi, quindi minimizzare la distanza equivale a massimizzare
$$g_i(\mathbf{x})=\mathbf{m}_i^t\mathbf{x}-\tfrac12\mathbf{m}_i^t\mathbf{m}_i$$
che è **lineare** in $\mathbf{x}$. È esattamente il discriminante Gaussiano del **Caso 1** con priori uguali ([[04 Funzioni discriminanti Gaussiane#Caso 1 — Σᵢ = σ²I|Caso 1]]).

### Esempio grafico ([[Machine Learning-Chapter-4.pdf#page=6|slide 6]])
Tre classi in 2-D, ognuna col suo prototipo (✕). Le tre frontiere sono semirette che si incontrano in un punto: ogni frontiera è perpendicolare al segmento tra due prototipi. Lo spazio è diviso in tre regioni "a torta".

![[01 MDM e Box - regioni decisionali.svg]]

> [!example] Esempio numerico
> $\mathbf{m}_1=(0,0)$, $\mathbf{m}_2=(4,0)$, $\mathbf{m}_3=(0,4)$. Dove va $\mathbf{x}=(3,1)$?
> Distanze al quadrato: $9+1=10$; $1+1=2$; $9+9=18$ → $\omega_2$.
> Frontiera $\omega_1/\omega_2$: asse del segmento $(0,0)$–$(4,0)$ → la retta $x_1=2$.

> [!warning] Limite
> MDM **ignora la forma** delle classi (la covarianza). Se una classe è molto allungata o molto più larga di un'altra, un punto può essere più vicino al baricentro "sbagliato". È qui che serve la distanza di **Mahalanobis** e il classificatore Bayesiano Gaussiano.

---

## Box classifier ([[Machine Learning-Chapter-4.pdf#page=7|slide 7]])
A differenza di MDM, il **Box classifier** usa anche le **statistiche del 2° ordine** (varianze), anche se in modo **primitivo**.

Modella ogni classe con una **pdf uniforme**:
- **centrata** sul baricentro della classe;
- con **dimensione proporzionale alla deviazione standard** lungo ogni dimensione dello spazio delle feature.

In pratica le "scatole" (iper-rettangoli) risultanti sono le **regioni di decisione**: un pattern sconosciuto è classificato secondo la **scatola a cui appartiene**.

### Esempio grafico ([[Machine Learning-Chapter-4.pdf#page=8|slide 8]])
Per la classe $\omega_1$ con baricentro $\mathbf{m}_1=(m_{11},m_{12})$ e deviazioni standard $\sigma_{11}$ (lungo $x_1$), $\sigma_{12}$ (lungo $x_2$), la scatola è
$$\Re_1=\big\{\mathbf{x}:\ \lvert x_1-m_{11}\rvert\le\alpha\,\sigma_{11},\ \ \lvert x_2-m_{12}\rvert\le\alpha\,\sigma_{12}\big\}$$
dove $\alpha$ è una **costante** scelta dal progettista (larghezza della scatola in "numero di deviazioni standard").

> [!example] Esempio numerico
> $\omega_1$: $\mathbf{m}_1=(5,5)$, $\sigma_{11}=1$, $\sigma_{12}=0.5$, $\alpha=2$ → scatola $[3,7]\times[4,6]$.
> $\mathbf{x}=(6.5,5.8)$: $\lvert1.5\rvert\le2$ ✓ e $\lvert0.8\rvert\le1$ ✓ → $\omega_1$.
> $\mathbf{x}=(6.5,6.2)$: $\lvert1.2\rvert>1$ ✗ → fuori dalla scatola di $\omega_1$.

> [!note] Problemi pratici (non nelle slide)
> - Un punto può cadere in **nessuna** scatola (resta non classificato, o lo si manda a MDM come ripiego).
> - Due scatole possono **sovrapporsi**: serve una regola per i punti ambigui.
> - Le scatole sono **allineate agli assi**: non vedono le correlazioni tra feature (una classe "diagonale" viene coperta male).

## MDM vs Box in una tabella
| | MDM | Box |
|---|---|---|
| Statistiche usate | solo media (1° ordine) | media + deviazione standard per asse (2° ordine, senza correlazioni) |
| Modello di classe | un punto (prototipo) | pdf uniforme su un iper-rettangolo |
| Frontiere | lineari (assi dei segmenti) | lati delle scatole (paralleli agli assi) |
| Copre tutto lo spazio? | sì | no: zone non classificate e sovrapposizioni |
| Costo | bassissimo | bassissimo |

## Autoverifica
> [!question]- Da cosa dipende il progetto di un classificatore supervisionato?
> Feature disponibili, campioni di training disponibili, tipo di modello, funzione di costo da ottimizzare.

> [!question]- Cos'è la classificazione supervisionata (definizione delle slide)?
> Associare a ogni pattern $\mathbf{x}$ la classe che ottimizza un criterio di decisione predefinito, calcolato sui modelli statistici delle classi ottenuti dal training.

> [!question]- Ipotesi alla base di MDM?
> Classi con piccola dispersione attorno al baricentro, oppure classi con la stessa $\Sigma$.

> [!question]- Perché le frontiere MDM sono lineari?
> $\lVert\mathbf{x}-\mathbf{m}_i\rVert^2=\mathbf{x}^t\mathbf{x}-2\mathbf{m}_i^t\mathbf{x}+\mathbf{m}_i^t\mathbf{m}_i$: il termine quadratico è comune a tutte le classi e si cancella; la frontiera tra due classi è l'asse del segmento tra i prototipi.

> [!question]- Cosa aggiunge il Box classifier rispetto a MDM? Che limiti ha?
> Usa la deviazione standard lungo ogni asse (statistiche del 2° ordine, pdf uniforme). Limiti: scatole allineate agli assi, punti in nessuna scatola, sovrapposizioni.
