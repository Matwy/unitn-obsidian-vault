---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Statistiche sufficienti e prior coniugati
Slide: [[07_parameter_estimation.pdf#page=6|slide 6]] → [[07_parameter_estimation.pdf#page=7|slide 7]] · [[00 Indice Parameter Estimation|↑ Indice]]

## Statistiche sufficienti ([[07_parameter_estimation.pdf#page=6|slide 6]])
### Definizione
- Una **statistica** è una qualunque funzione dei campioni: $s=\phi(D)$ (es. la media campionaria, il numero di teste).
- $s$ è **sufficiente** per i parametri $\theta$ se
$$
P(D\mid s,\theta)=P(D\mid s)
$$
In parole: **una volta noto $s$, sapere anche $\theta$ non dice niente di più sui dati**. Tutta l'informazione che collega i dati a $\theta$ passa per $s$.

### Conseguenza Bayesiana
Se $\theta$ è una variabile casuale, $s$ contiene tutta l'informazione rilevante che $D$ ha per stimarlo:
$$
p(\theta\mid D,s)=\frac{p(D\mid\theta,s)\,p(\theta\mid s)}{p(D\mid s)}=\frac{p(D\mid s)\,p(\theta\mid s)}{p(D\mid s)}=p(\theta\mid s)
$$
Il secondo passaggio usa proprio la definizione: $p(D\mid\theta,s)=p(D\mid s)$.

### A cosa serve
Permette di **comprimere** il dataset $D$ in pochi numeri senza perdere nulla ai fini della stima.

| Modello | Statistiche sufficienti |
|---|---|
| Bernoulli (moneta) | $h$, $t$ = numero di teste e croci ([[03 Bernoulli e Beta - la moneta]]) |
| Multinomiale (dado) | $N_1,\dots,N_r$ = conteggi di ciascuna faccia ([[04 Multinomiale e Dirichlet - il dado]]) |
| Gaussiana | media e covarianza campionaria (equivalentemente $\sum_j\mathbf x_j$ e $\sum_j\mathbf x_j\mathbf x_j^t$) |

> [!example] Moneta
> $D=\{H,H,T,T,T,H,H\}$ e $D'=\{T,H,H,H,T,H,T\}$ hanno entrambi $h=4,\ t=3$: danno **esattamente** la stessa likelihood $\theta^4(1-\theta)^3$ e quindi la stessa stima. L'ordine dei lanci non conta.

## Prior coniugati ([[07_parameter_estimation.pdf#page=7|slide 7]])
### Definizione
Data una likelihood $p(\mathbf x\mid\theta)$ e un prior $p(\theta)$: il prior è **coniugato** alla likelihood se la posterior $p(\theta\mid\mathbf x)$ è nella **stessa famiglia** del prior.

### Tabella delle coppie da sapere
| Likelihood | Parametro | Prior coniugato |
|---|---|---|
| Binomiale / Bernoulli | $p$ (probabilità) | **Beta** |
| Multinomiale | $\mathbf p$ (vettore di probabilità) | **Dirichlet** |
| Normale | $\mu$ (media) | **Normale** |
| Normale multivariata | $\boldsymbol\mu$ (vettore media) | **Normale** |

Dall'appendice ([[06 Appendice - Bayes per la Gaussiana (Normal-Gamma e Normal-Wishart)]]):

| Likelihood | Parametri | Prior coniugato |
|---|---|---|
| Normale | $\mu$ e precisione $\lambda=1/\sigma^2$ | **Normal-Gamma** |
| Normale multivariata | $\boldsymbol\mu$ e $\Lambda=\Sigma^{-1}$ | **Normal-Wishart** |

### Perché sono comodi
1. La posterior si ottiene **in forma chiusa**: basta aggiornare i parametri del prior (di solito sommandoci le statistiche sufficienti).
2. La predittiva Bayesiana (l'integrale di [[01 ML, MAP e stima Bayesiana completa]]) diventa calcolabile.
3. **Aggiornamento sequenziale**: la posterior dopo un blocco di dati fa da prior per il blocco successivo, e resta sempre nella stessa famiglia.

```mermaid
graph LR
  A[Prior Beta αh, αt] -->|osservo h teste, t croci| B[Posterior Beta h+αh, t+αt]
  B -->|nuovi dati| C[Posterior Beta ancora]
```

## Autoverifica
> [!question]- Definisci una statistica sufficiente e fai due esempi.
> $s=\phi(D)$ è sufficiente per $\theta$ se $P(D\mid s,\theta)=P(D\mid s)$. Esempi: $h,t$ per la Bernoulli; media e covarianza campionaria per la Gaussiana.

> [!question]- Cos'è un prior coniugato? Qual è il coniugato della Bernoulli e della multinomiale?
> Un prior tale che la posterior sia nella stessa famiglia. Bernoulli/binomiale → Beta; multinomiale → Dirichlet.

> [!question]- Perché i prior coniugati sono utili in pratica?
> Posterior e predittiva in forma chiusa, aggiornamento = somma di conteggi, aggiornamento sequenziale possibile.
