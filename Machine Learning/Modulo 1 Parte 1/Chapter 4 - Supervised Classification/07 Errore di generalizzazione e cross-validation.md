---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Errore di generalizzazione e procedure di valutazione
Slide: [[Machine Learning-Chapter-4.pdf#page=63|slide 63]] → [[Machine Learning-Chapter-4.pdf#page=67|slide 67]] · [[00 Indice Chapter 4|↑ Indice]]

## Errore di generalizzazione ([[Machine Learning-Chapter-4.pdf#page=63|slide 63]])
Nel modellare, l'obiettivo è scegliere dallo **spazio delle ipotesi** (i modelli che la mia macchina può rappresentare) il modello **più vicino**, secondo una misura d'errore, alla **funzione vera** che sta nello **spazio obiettivo** (target space).

```mermaid
graph LR
  A["f(x, α̂)<br/>modello addestrato"] -- errore di stima --> B["f(x, α)<br/>miglior modello nello spazio delle ipotesi"]
  B -- errore di approssimazione --> C["f_true(x)<br/>funzione vera"]
  A -. errore di generalizzazione .-> C
```

Gli errori nascono da due cause:
| Errore | Tra | Causa | Si riduce con |
|---|---|---|---|
| **Approssimazione** | $f_{true}(\mathbf{x})$ e $f(\mathbf{x},\alpha)$ | lo spazio delle ipotesi **non contiene** la funzione vera (modello troppo semplice) | modello più ricco |
| **Stima** | $f(\mathbf{x},\alpha)$ e $f(\mathbf{x},\hat\alpha)$ | con **dati finiti** non trovo il miglior modello dello spazio | più dati, modello più semplice |
| **Generalizzazione** | $f_{true}(\mathbf{x})$ e $f(\mathbf{x},\hat\alpha)$ | la somma dei due effetti | – |

> [!tip] È il compromesso bias–varianza
> Allargare lo spazio delle ipotesi riduce l'errore di **approssimazione** (bias) ma aumenta quello di **stima** (varianza), a parità di dati. È lo stesso meccanismo dell'[[01 Introduzione e Hughes Effect|Hughes effect]] e dell'overfitting degli alberi ([[06 CART - stop, pruning ed esempi|file 06]]).

## La macchina che impara ([[Machine Learning-Chapter-4.pdf#page=64|slide 64]])
- Una macchina deve imparare la mappa $\mathbf{x}_i\mapsto y_i$. Si assume che esista una distribuzione di probabilità **sconosciuta** $P(\mathbf{x},y)$ da cui sono estratti i dati di training, **i.i.d.**
- La macchina è definita da un **insieme di mappe possibili** $\mathbf{x}\mapsto f(\mathbf{x},\alpha)$, etichettate dai **parametri regolabili** $\alpha$.
- La macchina è **deterministica**: dato $\mathbf{x}$ e fissato $\alpha$, dà sempre la stessa uscita $f(\mathbf{x},\alpha)$.
- Una scelta particolare di $\alpha$ produce una **macchina addestrata** (trained machine).

> [!example] Esempio
> Macchina = classificatore lineare $f(\mathbf{x},\alpha)=\operatorname{sign}(\mathbf{w}^t\mathbf{x}+w_0)$ con $\alpha=(\mathbf{w},w_0)$. Lo spazio delle ipotesi = tutti gli iperpiani. Addestrare = scegliere un iperpiano.

## Rischio atteso ([[Machine Learning-Chapter-4.pdf#page=65|slide 65]])
Il **valore atteso dell'errore di generalizzazione** per una macchina addestrata è:
$$R(\alpha)=\int_{X\times Y}L\big(y,f(\mathbf{x},\alpha)\big)\,p(\mathbf{x},y)\,d\mathbf{x}\,dy$$
dove $L$ è la **funzione di perdita** (loss), ad esempio
$$L\big(y,f(\mathbf{x},\alpha)\big)=\frac12\lvert y-f(\mathbf{x},\alpha)\rvert$$
(con etichette $y\in\{-1,+1\}$ vale 0 se giusto, 1 se sbagliato: è la loss **0-1**).

- È un bel modo di scrivere l'**errore medio vero**, ma senza una stima di $p(\mathbf{x},y)$ **non è molto utile**.
- $R(\alpha)$ si chiama **rischio atteso** (expected risk) o semplicemente **rischio**.

> [!note] Stessa idea del rischio di Bayes
> Il rischio condizionato del [[03 Teoria del rischio minimo|file 03]] era un costo atteso dato $\mathbf{x}$; qui mediamo anche su $\mathbf{x}$ e $y$. Con loss 0-1 il rischio atteso è la **probabilità d'errore** del classificatore.

## Rischio empirico ([[Machine Learning-Chapter-4.pdf#page=66|slide 66]])
Il **rischio empirico** è la **perdita media misurata** (es. tasso d'errore medio) sul training set, per un numero fisso e finito di osservazioni:
$$R_{emp}(\alpha)=\frac1N\sum_{i=1}^NL\big(y_i,f(\mathbf{x}_i,\alpha)\big)$$
- È una buona approssimazione dell'errore di generalizzazione **solo se $N$ è molto grande** (al limite $N\to\infty$, per la legge dei grandi numeri).
- In generale $N$ è **limitato**: non resta che ricorrere a qualche **approssimazione** per stimare l'accuratezza di una macchina.

> [!warning] Perché $R_{emp}$ sul training è ottimista
> La macchina è stata scelta proprio per avere $R_{emp}$ basso **su quei dati**: un albero cresciuto fino in fondo ha $R_{emp}=0$ ma può avere $R(\alpha)$ alto. Per stimare $R(\alpha)$ servono dati **non usati** in addestramento → procedure di valutazione.

La valutazione dell'accuratezza serve a:
1. **regolare gli iperparametri** (es. profondità dell'albero, $\sigma$ di Parzen…);
2. **valutare l'efficacia** di una macchina addestrata;
3. fare **confronti statistici** tra macchine diverse (→ [[09 Confronto tra classificatori - T-test e McNemar]]).

## Procedure di valutazione ([[Machine Learning-Chapter-4.pdf#page=67|slide 67]])
```mermaid
graph TD
  A[Procedure di valutazione] --> B[Cross-validation esaustiva]
  A --> C[Cross-validation non esaustiva]
  A --> D[Cross-validation annidata]
  B --> B1[Leave-One-Out]
  C --> C1[Hold-Out]
  C --> C2[k-Fold]
  C --> C3[Monte-Carlo]
  D --> D1[k×l-Fold]
```
La slide mostra solo la tassonomia; ecco cosa fa ciascuna.

| Procedura | Come funziona | Pro / contro |
|---|---|---|
| **Hold-Out** | divido una volta i dati in training (es. 70%) e test (30%) | semplicissimo; stima rumorosa, dipende dalla divisione, "spreca" dati |
| **k-Fold** | divido in $k$ parti; per $i=1..k$ addestro su $k-1$ parti e testo sulla $i$-esima; faccio la media delle $k$ accuratezze | ogni campione è testato **una volta**; standard $k=5$ o $10$; costa $k$ addestramenti |
| **Monte-Carlo** (random subsampling) | ripeto molte volte un hold-out con divisione **casuale** e faccio la media | numero di ripetizioni libero; alcuni campioni possono non essere mai testati |
| **Leave-One-Out** | k-fold con $k=N$: addestro su $N-1$, testo sull'unico escluso | quasi nessun bias (training quasi completo); costa $N$ addestramenti; è **esaustivo** (prova tutte le divisioni di quel tipo) |
| **Nested (k×l-Fold)** | ciclo **esterno** k-fold per **stimare l'accuratezza**; dentro ogni training esterno, ciclo **interno** l-fold per **scegliere gli iperparametri** | stima **onesta** anche quando si ottimizzano iperparametri; costa $k\times l$ addestramenti |

> [!example] k-fold con $N=100$, $k=5$
> Fold di 20 campioni. Round 1: addestro su fold 2–5 (80 campioni), testo su fold 1 → 92%. … Round 5 → 89%. Accuratezza stimata = media dei 5 valori. Le 5 accuratezze servono anche al **t-test** del [[09 Confronto tra classificatori - T-test e McNemar|file 09]].

> [!warning] Perché serve la nested CV
> Se scelgo gli iperparametri guardando l'accuratezza di k-fold e poi riporto **quella stessa** accuratezza, la stima è **ottimista**: ho usato i fold di test per scegliere. Nella nested CV i fold di test esterni non vengono mai visti durante la scelta.

## Autoverifica
> [!question]- Distingui errore di approssimazione, di stima e di generalizzazione.
> Approssimazione: distanza tra la funzione vera e il miglior modello dello spazio delle ipotesi. Stima: distanza tra il miglior modello e quello addestrato (dati finiti). Generalizzazione: distanza totale tra funzione vera e modello addestrato.

> [!question]- Scrivi il rischio atteso e il rischio empirico.
> $R(\alpha)=\int L(y,f(\mathbf{x},\alpha))p(\mathbf{x},y)d\mathbf{x}dy$; $R_{emp}(\alpha)=\frac1N\sum_iL(y_i,f(\mathbf{x}_i,\alpha))$.

> [!question]- Perché non basta il rischio empirico sul training?
> È una buona stima solo per $N$ molto grande; con $N$ finito ed essendo la macchina ottimizzata su quei dati, è ottimista.

> [!question]- A cosa serve valutare l'accuratezza?
> Regolare iperparametri, valutare l'efficacia di una macchina, confrontare statisticamente macchine diverse.

> [!question]- Descrivi k-fold, hold-out, leave-one-out e nested CV.
> Vedi tabella: hold-out = una divisione; k-fold = k round, ogni fold è test una volta; LOO = k-fold con $k=N$; nested = k-fold esterno per stimare, l-fold interno per scegliere iperparametri.
