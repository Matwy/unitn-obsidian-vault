---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Stima parametrica e bontà dello stimatore
Slide: [[Machine Learning-Chapter-2.pdf#page=9|slide 9]] → [[Machine Learning-Chapter-2.pdf#page=16|slide 16]] · [[00 Indice Chapter 2|↑ Indice]]

## Stima parametrica e likelihood ([[Machine Learning-Chapter-2.pdf#page=9|slide 9]])
- Il modello di $p(\mathbf{x})$ è caratterizzato da $r$ **parametri**: $\theta = (\theta_1, \dots, \theta_r)$.
- Notazione che sottolinea la dipendenza: $p(\mathbf{x}\mid\theta)$.
- Poiché $X$ è un insieme di variabili aleatorie **iid**, definiamo la **likelihood function**:

$$
p(X\mid\theta) = \prod_{k=1}^{N} p(\mathbf{x}_k\mid\theta)
$$

- È la **verosimiglianza di $\theta$** rispetto ai campioni osservati: una misura di **compatibilità/accordo** tra $\theta$ e $X$.

> [!note] Attenzione
> La likelihood è vista come **funzione di $\theta$** (i campioni sono fissati). Non è una pdf in $\theta$: non integra necessariamente a 1.

### Esempio grafico ([[Machine Learning-Chapter-2.pdf#page=10|slide 10]])
- In alto: campioni 1-D (punti rossi) e alcune Gaussiane candidate con media diversa.
- Al centro: $p(X\mid\theta)$ in funzione di $\theta$ → ha un picco in $\hat\theta \approx 3$. Valori piccolissimi ($10^{-7}$) perché è un prodotto di tante densità.
- In basso: la **log-likelihood** $l(\theta) = \ln p(X\mid\theta)$ ha il massimo **nello stesso punto** $\hat\theta$, ma è più "comoda" (somma invece di prodotto, valori non minuscoli).

## Due procedure di stima ([[Machine Learning-Chapter-2.pdf#page=11|slide 11]])

| | **Maximum Likelihood** | **Bayesian Estimation** |
|---|---|---|
| Natura di $\theta$ | **fisso ma sconosciuto** | **variabile aleatoria** con distribuzione a priori nota |
| Idea | la stima migliore è quella che **massimizza la probabilità di ottenere i campioni osservati** | l'osservazione dei campioni trasforma la prior in una **posterior** |
| Dettagli | [[03 Maximum Likelihood Estimation]] | [[05 Stima Bayesiana]] |

## Bontà della stima ([[Machine Learning-Chapter-2.pdf#page=12|slide 12–13]])
La stima dipende dalle osservazioni: $\hat\theta = \hat\theta(X)$ → **la stima è un vettore aleatorio**.

**Errore di stima**:
$$
\boldsymbol\varepsilon = \hat\theta - \theta = \boldsymbol\varepsilon(X,\theta) = [\hat\theta_i - \theta_i : i = 1,\dots,r]
$$

Per una **stima ideale**, ogni errore $\varepsilon_i$ dovrebbe:
- essere **unbiased** (non distorto)
- avere **varianza nulla**

### Bias
Il **bias** è il valore medio dell'errore. Stima **unbiased** se:
$$
E\{\boldsymbol\varepsilon\} = 0 \quad\Longleftrightarrow\quad E\{\hat\theta\} = \theta
$$

### Varianza
$$
\operatorname{var}\{\varepsilon_i\} = E\{(\hat\theta_i - \bar{\hat\theta}_i)^2\}, \qquad i=1,\dots,r
$$
dove $\bar{\hat\theta}_i = E\{\hat\theta_i\}$.

La varianza zero non è raggiungibile: per giudicare se è "buona" la si confronta con il **limite di Cramér-Rao**.

## Cramér-Rao Bound ([[Machine Learning-Chapter-2.pdf#page=14|slide 14]])
**Limite inferiore** alla varianza di uno stimatore **unbiased**, basato sulla **Fisher information**:
$$
\operatorname{var}\{\varepsilon_i\} \ge [I^{-1}(\theta)]_{ii}, \qquad i = 1,\dots,r
$$

**Fisher information matrix**:
$$
I(\theta) = E\left\{\nabla_\theta \ln p(X\mid\theta)\,\nabla_\theta \ln p(X\mid\theta)^t\right\}
$$
$$
[I(\theta)]_{ij} = E\left\{\frac{\partial \ln p(X\mid\theta)}{\partial\theta_i}\cdot\frac{\partial \ln p(X\mid\theta)}{\partial\theta_j}\right\}
$$

> [!important] Stimatore efficiente
> Quando il limite è **raggiunto** (varianza = $[I^{-1}(\theta)]_{ii}$), lo stimatore si dice **efficient**.

> [!tip] Intuizione
> La Fisher information misura quanto la log-likelihood è "appuntita" attorno al vero $\theta$: più informazione portano i dati, più piccola può essere la varianza minima.

## Proprietà asintotiche ([[Machine Learning-Chapter-2.pdf#page=15|slide 15–16]])
Nei problemi reali gli stimatori sono spesso **biased e inefficienti**; si valuta allora il loro comportamento **per $N \to +\infty$** (tante osservazioni). Uno stimatore è buono se ha buone **asymptotic properties**:

**Asymptotically unbiased**
$$
\lim_{N\to+\infty} E\{\boldsymbol\varepsilon\} = 0 \quad\Longleftrightarrow\quad \lim_{N\to+\infty} E\{\hat\theta\} = \theta
$$

**Asymptotically efficient**
$$
\lim_{N\to+\infty} \frac{\operatorname{var}\{\varepsilon_i\}}{[I^{-1}(\theta)]_{ii}} = 1, \qquad i=1,\dots,r
$$

**Consistent**: la stima converge (in probabilità) al valore vero
$$
\lim_{N\to+\infty} P\{\lVert\boldsymbol\varepsilon\rVert < \delta\} = 1 \qquad \forall\,\delta > 0
$$

> [!important] Condizione per la consistenza
> Asintoticamente unbiased **e** varianza che tende a zero per $N\to+\infty$.
> (Le slide la chiamano "condizione necessaria"; in pratica è la condizione che si usa per dimostrare la consistenza.)

## Autoverifica
> [!question]- Perché la stima $\hat\theta$ è una variabile aleatoria?
> Perché è funzione dei campioni $X$, che sono aleatori: un altro training set darebbe un'altra stima.

> [!question]- Cosa dice il limite di Cramér-Rao e quando uno stimatore è efficiente?
> Nessuno stimatore unbiased può avere varianza minore di $[I^{-1}(\theta)]_{ii}$. È efficiente se raggiunge il limite.

> [!question]- Differenza tra asymptotically unbiased e consistent?
> Il primo riguarda solo la **media** della stima; la consistenza richiede che la stima si concentri sul valore vero, quindi serve anche varianza → 0.

> [!question]- Perché si usa la log-likelihood?
> Il log è monotono crescente, quindi ha lo stesso argmax; trasforma il prodotto in somma (derivate più facili) ed evita problemi numerici con valori piccolissimi.
