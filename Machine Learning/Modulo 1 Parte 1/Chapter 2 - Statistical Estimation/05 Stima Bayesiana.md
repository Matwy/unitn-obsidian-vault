---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Stima Bayesiana (Bayesian Learning)
Slide: [[Machine Learning-Chapter-2.pdf#page=32|slide 32]] → [[Machine Learning-Chapter-2.pdf#page=40|slide 40]] · [[00 Indice Chapter 2|↑ Indice]]

## Idea ([[Machine Learning-Chapter-2.pdf#page=32|slide 32]])
- In **ML**: il vero $\theta$ è **fisso** (ma sconosciuto).
- In **Bayesian learning**: $\theta$ è una **variabile aleatoria**; i dati di training trasformano una distribuzione su $\theta$ in una **posterior probability density**.

## Ipotesi di base ([[Machine Learning-Chapter-2.pdf#page=33|slide 33]])
Applicabile quando la densità sconosciuta si può parametrizzare:
1. La **forma** della densità $p(\mathbf{x}\mid\theta)$ è **nota**, ma il **valore** di $\theta$ non lo è.
2. La **conoscenza iniziale** su $\theta$ è contenuta in una densità **a priori** nota $p(\theta)$.
3. Il resto della conoscenza è nei **campioni** $X = \{\mathbf{x}_1,\dots,\mathbf{x}_N\}$, estratti indipendentemente da $p(\mathbf{x})$.

## Dalla posterior alla densità cercata ([[Machine Learning-Chapter-2.pdf#page=34|slide 34]])
- La terza ipotesi si traduce in una **posterior** $p(\theta\mid X)$, che si spera sia **molto piccata** attorno al vero $\theta$.
- **Obiettivo**: calcolare $p(\mathbf{x}\mid X)$, il più vicina possibile a $p(\mathbf{x})$.

$$
p(\mathbf{x}\mid X) = \int p(\mathbf{x},\theta\mid X)\,d\theta = \int p(\mathbf{x}\mid\theta, X)\,p(\theta\mid X)\,d\theta
$$
(l'integrale è su **tutto lo spazio dei parametri**)

Siccome la distribuzione di $\mathbf{x}$ è completamente nota una volta noto $\theta$, $p(\mathbf{x}\mid\theta,X) = p(\mathbf{x}\mid\theta)$:

> [!important] Formula chiave 💎
> $$
> p(\mathbf{x}\mid X) = \int p(\mathbf{x}\mid\theta)\,p(\theta\mid X)\,d\theta
> $$

## Interpretazione ([[Machine Learning-Chapter-2.pdf#page=35|slide 35]])
- Non conoscendo $\theta$, la stima Bayesiana fa la **media di $p(\mathbf{x}\mid\theta)$ su tutti i possibili $\theta$**, pesata dalla posterior.
- Le osservazioni $X$ influenzano $p(\mathbf{x}\mid X)$ **tramite la posterior** $p(\theta\mid X)$.
- Il problema centrale è quindi **calcolare la posterior**, usando:

**Formula di Bayes**
$$
p(\theta\mid X) = \frac{p(X\mid\theta)\,p(\theta)}{\int p(X\mid\theta)\,p(\theta)\,d\theta}
$$
**Indipendenza dei campioni**
$$
p(X\mid\theta) = \prod_{k=1}^N p(\mathbf{x}_k\mid\theta)
$$

## Caso Gaussiano univariato ([[Machine Learning-Chapter-2.pdf#page=36|slide 36–39]])
**Ipotesi**
- $p(x\mid\theta)$ Gaussiana univariata, $\theta = [\mu,\sigma^2]$, **unico parametro ignoto $\mu$** ($\sigma^2$ nota).
- $p(x\mid\mu) \sim \mathcal{N}(\mu,\sigma^2)$
- Prior: $p(\mu) \sim \mathcal{N}(\mu_0,\sigma_0^2)$ con $\mu_0,\sigma_0^2$ noti.

**Posterior**
$$
p(\mu\mid X) = \alpha\prod_{k=1}^N p(x_k\mid\mu)\,p(\mu)
$$
($\alpha$ = fattore di normalizzazione, non dipende da $\mu$)

Sostituendo le Gaussiane (slide 37):
$$
p(\mu\mid X) = \alpha'\exp\left\{-\frac{1}{2}\left[\left(\frac{N}{\sigma^2}+\frac{1}{\sigma_0^2}\right)\mu^2 - 2\left(\frac{1}{\sigma^2}\sum_{k=1}^N x_k + \frac{\mu_0}{\sigma_0^2}\right)\mu\right]\right\}
$$
È l'esponenziale di una **quadratica in $\mu$** ⇒ **la posterior è ancora Gaussiana**: $p(\mu\mid X)\sim\mathcal{N}(\mu_N,\sigma_N^2)$ con

$$
\mu_N = \left(\frac{N\sigma_0^2}{N\sigma_0^2+\sigma^2}\right)\bar X + \left(\frac{\sigma^2}{N\sigma_0^2+\sigma^2}\right)\mu_0
\qquad
\sigma_N^2 = \frac{\sigma_0^2\sigma^2}{N\sigma_0^2+\sigma^2}
$$
dove $\bar X = \frac{1}{N}\sum_k x_k$ è la **media campionaria**.

> [!tip] Come leggere queste formule
> - $\mu_N$ è una **media pesata** tra informazione empirica ($\bar X$) e prior ($\mu_0$). I pesi sommano a 1.
> - $N$ piccolo → pesa di più $\mu_0$; $N\to\infty$ → $\mu_N\to\bar X$ (= stima ML).
> - $\sigma_0^2 \to 0$ (prior molto sicura) → $\mu_N = \mu_0$; $\sigma_0^2 \to\infty$ (prior vaga) → $\mu_N = \bar X$.
> - $\sigma_N^2$ **decresce** con $N$ (circa $\sigma^2/N$): la posterior si stringe.

> [!example]- Come si ricavano (completamento del quadrato)
> Una Gaussiana $\mathcal{N}(\mu_N,\sigma_N^2)$ ha esponente $-\frac{1}{2}\left[\frac{\mu^2}{\sigma_N^2} - \frac{2\mu_N\mu}{\sigma_N^2}\right] + \text{cost}$.
> Confrontando i coefficienti:
> $\frac{1}{\sigma_N^2} = \frac{N}{\sigma^2}+\frac{1}{\sigma_0^2}$ e $\frac{\mu_N}{\sigma_N^2} = \frac{N\bar X}{\sigma^2}+\frac{\mu_0}{\sigma_0^2}$.
> Risolvendo si ottengono le due formule sopra.

### Bayesian learning ([[Machine Learning-Chapter-2.pdf#page=38|slide 38]])
All'aumentare di $N$ (grafico con $N = 1, 5, 10, 20, 30$) la posterior $p(\mu\mid x_1,\dots,x_N)$ diventa **sempre più piccata**, tendendo a una **delta di Dirac** per $N\to\infty$. Questo comportamento è noto come **Bayesian learning**.

### Densità finale ([[Machine Learning-Chapter-2.pdf#page=39|slide 39]])
$$
p(x\mid X) = \int p(x\mid\mu)\,p(\mu\mid X)\,d\mu = \int \frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}\frac{1}{\sqrt{2\pi}\sigma_N}e^{-\frac{1}{2}\left(\frac{\mu-\mu_N}{\sigma_N}\right)^2}d\mu
$$
$$
= \frac{1}{2\pi\sigma\sigma_N}\exp\left[-\frac{1}{2}\frac{(x-\mu_N)^2}{\sigma^2+\sigma_N^2}\right] f(\sigma,\sigma_N)
$$

> [!important] Risultato
> $$p(x\mid X)\sim\mathcal{N}(\mu_N,\;\sigma^2+\sigma_N^2)$$
> Quindi $\mu = \mu_N$ (poiché $p(x\mid\mu)\sim\mathcal{N}(\mu,\sigma^2)$). La varianza è aumentata di $\sigma_N^2$: è l'**incertezza residua su $\mu$**, che sparisce per $N\to\infty$.

## ML vs Bayes ([[Machine Learning-Chapter-2.pdf#page=40|slide 40]])

| | ML | Bayes |
|---|---|---|
| Cosa stima | un **punto** nello spazio di $\theta$ | una **distribuzione** $p(\mathbf{x}\mid X)$ da cui si inferisce $\theta$ |
| Complessità | bassa | alta (integrali) |
| Interpretabilità | facile | meno immediata |

Le due soluzioni sono **equivalenti**:
- nel limite di **infiniti campioni di training**;
- oppure se la **prior $p(\theta)$ è uniforme**.

In pratica si preferisce spesso ML per **minore complessità computazionale** e **maggiore interpretabilità**.

## Autoverifica
> [!question]- Differenza concettuale tra ML e stima Bayesiana?
> ML: $\theta$ fisso ignoto, stima puntuale che massimizza la likelihood. Bayes: $\theta$ aleatorio con prior, si calcola la posterior e si integra su $\theta$.

> [!question]- Quali sono le tre ipotesi della stima Bayesiana?
> Forma di $p(\mathbf{x}\mid\theta)$ nota; prior $p(\theta)$ nota; campioni iid da $p(\mathbf{x})$.

> [!question]- Scrivi $\mu_N$ e $\sigma_N^2$ e commentali.
> Vedi sopra: media pesata tra $\bar X$ e $\mu_0$; $\sigma_N^2$ decresce con $N$.

> [!question]- Quando ML e Bayes coincidono?
> Per $N\to\infty$ o con prior uniforme.

> [!question]- Che distribuzione ha $p(x\mid X)$ nel caso Gaussiano univariato?
> $\mathcal{N}(\mu_N, \sigma^2+\sigma_N^2)$.
