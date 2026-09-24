---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Introduzione e Hughes Effect
Slide: [[Machine Learning-Chapter-3.pdf#page=1|slide 1]] → [[Machine Learning-Chapter-3.pdf#page=12|slide 12]] · [[00 Indice Chapter 3|↑ Indice]]

## Perché aggiungere feature sembra una buona idea ([[Machine Learning-Chapter-3.pdf#page=2|slide 2–3]])
- Nelle applicazioni pratiche è normale avere **decine o centinaia di feature**.
- Intuitivamente ogni feature è utile almeno per qualche discriminazione.
- Se le prestazioni con un certo insieme di feature sono inadeguate, viene naturale **aggiungerne** altre.
- Aumentare le feature aumenta la complessità del classificatore, ma può essere accettabile in cambio di prestazioni migliori.

**Esempio (slide 3)**: due classi con densità che si sovrappongono. C'è un **errore di Bayes non nullo** nello spazio 1-D ($x_1$) e nello spazio 2-D ($x_1,x_2$); nello spazio 3-D ($x_1,x_2,x_3$) le densità **non si sovrappongono** più e l'errore di Bayes **sparisce**. (Errore di Bayes → [[00a Prerequisiti Chapter 3#2.2 L'errore di Bayes ⚠️|prerequisiti]].)

## …e perché in pratica non lo è ([[Machine Learning-Chapter-3.pdf#page=4|slide 4–5]])
- Si osserva spesso che, **oltre un certo punto, aggiungere feature peggiora** le prestazioni invece di migliorarle.
- Questo fenomeno si chiama **curse of dimensionality** o **Hughes effect**.

Due questioni da tenere d'occhio:
1. Come varia l'**accuratezza di classificazione** con la dimensionalità (**relativamente alla quantità di dati di training**)?
2. Come varia la **complessità computazionale** del classificatore con la dimensionalità?

**Possibili cause dell'aumento dell'errore** (slide 5):
- ipotesi sbagliate nella scelta del modello;
- **errori di stima** dovuti al numero finito di campioni di training per osservazioni ad alta dimensione (**overfitting**).

**Possibili soluzioni**:
- **ridurre la dimensionalità**;
- semplificare la stima.

## Obiettivi della feature reduction ([[Machine Learning-Chapter-3.pdf#page=6|slide 6]])
1. Minimizzare il **costo di implementazione** del sistema di riconoscimento.
2. Ridurre il **carico computazionale** del classificatore.
3. **Superare l'Hughes effect**.

## Hughes effect: perché succede ([[Machine Learning-Chapter-3.pdf#page=7|slide 7]])
- Il problema della stima della pdf ([[00 Indice Chapter 2|Chapter 2]]) diventa critico quando **numero di campioni** e **numero di feature** sono **sbilanciati**.
- L'equilibrio dipende anche dalla **complessità del classificatore**.
- Senza equilibrio, la stima della pdf risulta **inaffidabile**.

> [!important] Causa geometrica
> L'Hughes effect è causato dall'**aumento esponenziale del volume** associato all'aggiunta di dimensioni a uno spazio.

### Esempio 1: campionare un ipercubo ([[Machine Learning-Chapter-3.pdf#page=8|slide 8]])
- 100 punti equispaziati bastano a campionare l'**intervallo unitario** con distanza ≤ 0.01 tra i punti.
- Un campionamento equivalente di un **ipercubo unitario a 10 dimensioni** con passo 0.01 richiede $100^{10}=10^{20}$ punti.
- In un certo senso l'ipercubo 10-D è $10^{18}$ volte "più grande" dell'intervallo unitario.

### Esempio 2: stimare una Gaussiana ([[Machine Learning-Chapter-3.pdf#page=8|slide 8]])
$N=1000$ campioni, $n=200$ feature, $p(\mathbf{x})\sim\mathcal{N}(\mu,\Sigma)$.
$\Sigma$ è $200\times200$ simmetrica → $\frac{200\cdot201}{2}=20\,100$ elementi distinti da stimare.
$$\frac{1000}{20\,100}\approx0.05\;\text{campioni per elemento di }\Sigma$$
La stima è inevitabilmente inaffidabile.

### Analisi geometrica: l'ipersfera nell'ipercubo ([[Machine Learning-Chapter-3.pdf#page=9|slide 9]])
Volume dell'**ipersfera** di raggio $r$ in $n$ dimensioni (Γ = funzione Gamma, → [[00a Prerequisiti Chapter 3#4.2 Funzione Gamma|prerequisiti]]):
$$V_s(r)=\frac{2r^n}{n}\frac{\pi^{n/2}}{\Gamma(n/2)}$$
Volume dell'**ipercubo** $[-r,r]^n$:
$$V_c(r)=(2r)^n$$
Frazione del volume dell'ipercubo occupata dall'ipersfera inscritta:
$$f_n=\frac{V_s(r)}{V_c(r)}=\frac{1}{n\,2^{n-1}}\frac{\pi^{n/2}}{\Gamma(n/2)}\;\;\Longrightarrow\;\;\lim_{n\to\infty}f_n=0$$

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $f_n$ | 1 | 0.79 | 0.52 | 0.31 | 0.16 | 0.08 | 0.04 |

> [!example] Verifica a mano
> $n=2$: cerchio in un quadrato, $f_2=\frac{\pi r^2}{4r^2}=\frac\pi4\approx0.785$ ✓.
> $n=3$: sfera in un cubo, $f_3=\frac{\frac43\pi r^3}{8r^3}=\frac\pi6\approx0.524$ ✓.

> [!important] Conclusione
> **Il volume dell'ipercubo si concentra sempre più negli angoli** al crescere di $n$. Il "centro" dello spazio (dove sta l'ipersfera) diventa trascurabile.

### Conseguenze ([[Machine Learning-Chapter-3.pdf#page=10|slide 10]])
- Gli spazi ad alta dimensione sono **per lo più vuoti** → i dati multivariati in $\mathbb{R}^n$ stanno di solito in una **struttura a dimensione più bassa**. (Questo è anche il motivo per cui la feature reduction *funziona*: c'è davvero una struttura più piccola da trovare.)
- Dati **Gaussiani** tendono a concentrarsi **nelle code**; dati **uniformi** tendono a stare **negli angoli** → la stima della densità diventa più difficile.

## Il grafico dell'Hughes effect ([[Machine Learning-Chapter-3.pdf#page=11|slide 11]])
Accuratezza media di classificazione **su campioni di test** in funzione del **numero di feature**, per diversi valori del numero di campioni di training $N$:
- Ogni curva **sale**, raggiunge un **massimo**, poi **scende**.
- Con più campioni ($N$ cresce) il massimo si sposta **a destra** (più feature utilizzabili) e **più in alto**.
- Con $N=\infty$ la curva è **monotona crescente**: aggiungere feature non fa mai male. Il problema è **solo** la finitezza dei dati.

> [!tip] Da saper dire all'orale
> "L'Hughes effect è il peggioramento dell'accuratezza su test oltre un certo numero di feature, a parità di campioni di training. È dovuto al fatto che il volume dello spazio cresce esponenzialmente con la dimensione, quindi i campioni diventano radi e le stime dei parametri (es. la covarianza) inaffidabili. Il numero ottimo di feature cresce con $N$."

## Approcci alla feature reduction ([[Machine Learning-Chapter-3.pdf#page=12|slide 12]])
La feature reduction vuole **minimizzare il numero di feature** mantenendo **la capacità di discriminazione più alta possibile**.

Due approcci principali:
| Approccio | Cosa fa | Note |
|---|---|---|
| **Feature selection** (riduzione per selezione) | Sceglie un **sottoinsieme** delle feature originali | Le feature restano interpretabili; → [[02 Feature Selection e Divergenza]], [[04 Strategie di ricerca - SFS e SBS]] |
| **Feature extraction** (riduzione per trasformazione) | Crea nuove feature **combinando** quelle originali | Perde meno informazione a parità di $m$; → [[05 Feature Extraction]], [[06 PCA - Principal Component Analysis]], [[07 LDA - Linear Discriminant Analysis]] |

## Autoverifica
> [!question]- Cos'è l'Hughes effect e da cosa è causato?
> Oltre un certo numero di feature l'accuratezza su test peggiora. Causa: aumento esponenziale del volume dello spazio con la dimensione → campioni radi → stime inaffidabili (overfitting), a parità di $N$ finito.

> [!question]- Cosa succede alla frazione ipersfera/ipercubo al crescere di $n$?
> Tende a 0: il volume si concentra negli angoli; lo spazio è per lo più vuoto.

> [!question]- Perché con $N=\infty$ non c'è Hughes effect?
> Perché le stime dei parametri sono esatte: l'accuratezza cresce in modo monotono con le feature (come nell'esempio della slide 3, dove la 3ª feature annulla l'errore di Bayes).

> [!question]- Tre obiettivi della feature reduction?
> Ridurre costo di implementazione, ridurre carico computazionale, superare l'Hughes effect.

> [!question]- Selection vs extraction?
> Selection: sottoinsieme delle feature originali. Extraction: nuove feature come combinazione (tipicamente lineare) delle originali; perde meno informazione a parità di $m$.
