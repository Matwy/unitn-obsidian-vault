---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – ML, MAP e stima Bayesiana completa
Slide: [[07_parameter_estimation.pdf#page=2|slide 2]] → [[07_parameter_estimation.pdf#page=5|slide 5]] · [[00 Indice Parameter Estimation|↑ Indice]]

## Il contesto: classificazione generativa ([[07_parameter_estimation.pdf#page=2|slide 2]])
Per ogni classe $y_i$ si ha un modello $p(\mathbf x\mid y_i,\theta_i)$ con parametri $\theta_i$ da stimare usando gli esempi $D_i$ di quella classe.

> [!note] Semplificazione
> Ogni classe è trattata **indipendentemente**: si stimano i $\theta_i$ di una classe usando solo i suoi esempi. Quindi da qui in poi si scrive semplicemente $D$ e $\theta$ (si sottintende "della classe $y_i$").

## Maximum likelihood (ML) ([[07_parameter_estimation.pdf#page=2|slide 2–3]])
$$
\theta^*=\arg\max_\theta\;p(D\mid\theta)
$$
- È l'approccio **più comune**.
- Sceglie il $\theta$ che rende **più probabili i dati osservati**.
- **Nessuna ipotesi** sulla distribuzione a priori dei parametri.

### La likelihood come funzione di $\theta$ ([[07_parameter_estimation.pdf#page=3|slide 3]])
Il dataset $D$ è **fissato**: $p(D\mid\theta)$ si guarda come **funzione di $\theta$**. ML prende il punto più alto della curva, $\hat\theta_{ML}$.

> [!warning] Distinzione importante
> La likelihood **non è una distribuzione di probabilità su $\theta$**: in generale non integra a 1 rispetto a $\theta$. Lo diventa solo se la combini con un prior e la normalizzi (→ posterior).

> [!example] Verifica numerica
> Moneta con 4 teste e 3 croci: $L(\theta)=\theta^4(1-\theta)^3$.
> $\int_0^1\theta^4(1-\theta)^3\,d\theta=\frac{\Gamma(5)\Gamma(4)}{\Gamma(9)}=\frac{24\cdot6}{40320}=\frac{1}{280}\neq1$.
> Il massimo però c'è ed è in $\theta=4/7$ (vedi [[03 Bernoulli e Beta - la moneta]]).

## Maximum a-posteriori (MAP) ([[07_parameter_estimation.pdf#page=2|slide 2]], [[07_parameter_estimation.pdf#page=4|slide 4]])
$$
\theta^*_{MAP}=\arg\max_\theta\;p(\theta\mid D)=\arg\max_\theta\;p(D\mid\theta)\,p(\theta)
$$
- Serve un **prior** $p(\theta)$ già disponibile.
- Il secondo passaggio viene da Bayes: $p(\theta\mid D)=\frac{p(D\mid\theta)p(\theta)}{p(D)}$ e $p(D)$ non dipende da $\theta$, quindi non cambia l'argmax.

**Chi tira da che parte** (figura di [[07_parameter_estimation.pdf#page=4|slide 4]]):
- la **likelihood** favorisce i parametri **supportati dalle osservazioni**;
- il **prior** favorisce i parametri **ritenuti plausibili prima di vedere i dati**;
- la **posterior** combina le due fonti: il suo picco $\hat\theta_{MAP}$ sta **tra** il picco del prior e quello della likelihood.

> [!tip] Lettura col logaritmo (non nelle slide, ma utile)
> $\hat\theta_{MAP}=\arg\max_\theta\big[\underbrace{\ln p(D\mid\theta)}_{\text{fit dei dati}}+\underbrace{\ln p(\theta)}_{\text{"penalità"}}\big]$
> - Il prior agisce come un **termine di regolarizzazione**.
> - Con prior **uniforme** ($\ln p(\theta)$ costante) → MAP = ML.
> - Con **tanti dati** la somma $\sum_j\ln p(\mathbf x_j\mid\theta)$ cresce con $n$ mentre $\ln p(\theta)$ resta fisso → la likelihood domina e MAP → ML.

## Stima Bayesiana completa ([[07_parameter_estimation.pdf#page=5|slide 5]])
Idea: **non scegliere un solo $\theta$**. Ogni valore di $\theta$ definisce un classificatore probabilistico diverso $p(y=1\mid\mathbf x,\theta)$. La stima Bayesiana fa la **media delle predizioni di tutti i classificatori plausibili**, pesandoli con la loro posterior:
$$
p(y=1\mid\mathbf x,D)=\int p(y=1\mid\mathbf x,\theta)\;p(\theta\mid D)\;d\theta
$$
Questa è la **posterior predictive**.

- **Grafico a sinistra** della slide: la posterior $p(\theta\mid D)$ sui parametri.
- **Grafico a destra**: tante curve $p(y=1\mid x)$, una per ciascun $\theta$. La loro media pesata è la predizione finale, più "morbida" di quella di un singolo classificatore.

> [!info] Perché conviene
> - Tiene conto dell'**incertezza** su $\theta$: se i dati sono pochi la posterior è larga e la predizione è più prudente.
> - Con tanti dati la posterior si stringe attorno a un valore e il risultato coincide con ML/MAP.
> - Il prezzo è l'**integrale**, che in generale è difficile. Con i **prior coniugati** ([[02 Statistiche sufficienti e prior coniugati]]) si calcola in forma chiusa.

Stessa idea in Melgani: $p(\mathbf x\mid X)=\int p(\mathbf x\mid\theta)p(\theta\mid X)d\theta$ in [[05 Stima Bayesiana]].

## Confronto riassuntivo
| | ML | MAP | Bayes completo |
|---|---|---|---|
| Cosa ottimizza / calcola | $\arg\max p(D\mid\theta)$ | $\arg\max p(D\mid\theta)p(\theta)$ | $\int p(\cdot\mid\theta)p(\theta\mid D)d\theta$ |
| Prior | no | sì | sì |
| Risultato | un solo $\theta$ | un solo $\theta$ | una **distribuzione** su $\theta$, usata per mediare |
| Costo | basso | basso | integrale (facile solo con prior coniugati) |
| Pochi dati | rischio overfitting (es. probabilità 0) | il prior corregge | il prior corregge + incertezza |
| Tanti dati | | → ML | → ML |

## Autoverifica
> [!question]- Scrivi ML e MAP. Perché in MAP si può togliere $p(D)$?
> $\theta_{ML}=\arg\max p(D\mid\theta)$; $\theta_{MAP}=\arg\max p(\theta\mid D)=\arg\max p(D\mid\theta)p(\theta)$. $p(D)$ non dipende da $\theta$ quindi non sposta l'argmax.

> [!question]- La likelihood è una distribuzione su $\theta$?
> No: è una funzione di $\theta$ a $D$ fissato, in generale non integra a 1. Diventa una distribuzione solo combinata col prior e normalizzata (posterior).

> [!question]- Che differenza c'è tra MAP e stima Bayesiana completa?
> MAP prende **un solo** $\theta$ (il picco della posterior). Bayes completo **media** le predizioni su tutti i $\theta$ pesate da $p(\theta\mid D)$: $p(y\mid\mathbf x,D)=\int p(y\mid\mathbf x,\theta)p(\theta\mid D)d\theta$.

> [!question]- Quando MAP coincide con ML?
> Con prior uniforme, e asintoticamente quando il numero di dati tende a infinito.
