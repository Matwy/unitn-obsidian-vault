---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
  - ripasso
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame (Parameter Estimation)
[[00 Indice Parameter Estimation|↑ Indice]]

## Formulario

### Tre modi di stimare
| | Formula |
|---|---|
| ML | $\theta^*=\arg\max_\theta p(D\mid\theta)$ |
| MAP | $\theta^*=\arg\max_\theta p(\theta\mid D)=\arg\max_\theta p(D\mid\theta)p(\theta)$ |
| Bayes (predittiva) | $p(y\mid\mathbf x,D)=\int p(y\mid\mathbf x,\theta)\,p(\theta\mid D)\,d\theta$ |

### Concetti
| | Definizione |
|---|---|
| Statistica sufficiente | $P(D\mid s,\theta)=P(D\mid s)$ ⇒ $p(\theta\mid D,s)=p(\theta\mid s)$ |
| Prior coniugato | posterior nella stessa famiglia del prior |
| Equivalent sample size | $\alpha=\sum_k\alpha_k$, numero di esperimenti immaginari; $\alpha\to0$ ⇒ ML |

### Distribuzioni
| Distribuzione | pmf / pdf | Media | Varianza |
|---|---|---|---|
| Bernoulli | $\theta^x(1-\theta)^{1-x}$ | $p$ | $p(1-p)$ |
| Beta | $\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}x^{\alpha-1}(1-x)^{\beta-1}$ | $\frac{\alpha}{\alpha+\beta}$ | $\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ |
| Multinomiale (1 campione) | $\prod_i p_i^{x_i}$ | $p_i$ | $p_i(1-p_i)$, $Cov=-p_ip_j$ |
| Dirichlet | $\frac{\Gamma(\alpha_0)}{\prod_i\Gamma(\alpha_i)}\prod_ix_i^{\alpha_i-1}$ | $\frac{\alpha_i}{\alpha_0}$ | $\frac{\alpha_i(\alpha_0-\alpha_i)}{\alpha_0^2(\alpha_0+1)}$ |
| Gamma | $\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$ | $\frac\alpha\beta$ | $\frac{\alpha}{\beta^2}$ |
| Wishart | (su matrici $d\times d$) | $\nu T$ | $\nu(T_{ij}^2+T_{ii}T_{jj})$ |

Funzione Gamma: $\Gamma(x+1)=x\Gamma(x)$, $\Gamma(1)=1$, $\Gamma(n)=(n-1)!$.

### Coppie coniugate
| Likelihood | Prior | Posterior |
|---|---|---|
| Bernoulli, $(h,t)$ | Beta$(\alpha_h,\alpha_t)$ | Beta$(h+\alpha_h,\ t+\alpha_t)$ |
| Multinomiale, $(N_1..N_r)$ | Dir$(\alpha_1..\alpha_r)$ | Dir$(N_1+\alpha_1..N_r+\alpha_r)$ |
| Normale, $\mu$ e $\lambda$ | Normal-Gamma | Normal-Gamma |
| Normale multiv., $\boldsymbol\mu$ e $\Lambda$ | Normal-Wishart | Normal-Wishart |

### Le formule da sapere a memoria
| | ML | Bayes (predittiva) |
|---|---|---|
| Moneta | $\theta=\frac{h}{h+t}$ | $P(x=1\mid D)=\frac{h+\alpha_h}{N+\alpha}$ |
| Dado | $\theta_k=\frac{N_k}{N}$ | $P(x_k\mid D)=\frac{N_k+\alpha_k}{N+\alpha}$ |
| Gaussiana | $\hat{\boldsymbol\mu}=\frac1n\sum_j\mathbf x_j$, $\hat\Sigma=\frac1n\sum_j(\mathbf x_j-\hat{\boldsymbol\mu})(\mathbf x_j-\hat{\boldsymbol\mu})^t$ | t di Student |

### Normal-Gamma: aggiornamento
$$
\mu_n=\frac{\kappa_0\mu_0+n\hat\mu}{\kappa_0+n}\quad\kappa_n=\kappa_0+n\quad\alpha_n=\alpha_0+\frac n2\quad\beta_n=\beta_0+\frac12\sum_j(x_j-\hat\mu)^2+\frac{\kappa_0n(\hat\mu-\mu_0)^2}{2(\kappa_0+n)}
$$

### Regole matriciali (appendice)
$\frac{\partial}{\partial\mathbf x}\mathbf x^tA\mathbf x=2A\mathbf x$ ($A$ simmetrica) · $\frac{\partial}{\partial B}\operatorname{tr}(ABC)=CA$ · $\frac{\partial}{\partial A}\lvert A\rvert=\lvert A\rvert A^{-1}$

---

## Domande d'esame (con risposta)
> [!question]- 1. Differenza tra ML, MAP e stima Bayesiana completa.
> ML massimizza la likelihood senza prior. MAP massimizza la posterior, cioè likelihood × prior. Bayes completo non sceglie un $\theta$: integra le predizioni su tutti i $\theta$ pesandole con $p(\theta\mid D)$. MAP e Bayes tendono a ML con tanti dati.

> [!question]- 2. Perché la likelihood non è una distribuzione su $\theta$?
> È $p(D\mid\theta)$ vista come funzione di $\theta$ a $D$ fissato: non integra a 1 su $\theta$. Diventa una distribuzione solo moltiplicata per il prior e normalizzata.

> [!question]- 3. Cos'è una statistica sufficiente? Esempi.
> $s=\phi(D)$ tale che $P(D\mid s,\theta)=P(D\mid s)$: contiene tutta l'informazione di $D$ su $\theta$. Esempi: $h,t$ (Bernoulli), $N_k$ (multinomiale), media e covarianza campionaria (Gaussiana).

> [!question]- 4. Cos'è un prior coniugato? Elenca le coppie viste.
> Un prior per cui la posterior sta nella stessa famiglia. Binomiale–Beta, Multinomiale–Dirichlet, Normale (media)–Normale, Normale (media e precisione)–Normal-Gamma / Normal-Wishart.

> [!question]- 5. Ricava la stima ML del parametro di una Bernoulli.
> $p(D\mid\theta)=\theta^h(1-\theta)^t$; $\frac{h}{\theta}-\frac{t}{1-\theta}=0$ ⇒ $\theta=\frac{h}{h+t}$.

> [!question]- 6. Ricava posterior e predittiva Bayesiana per la moneta con prior Beta.
> $P(\theta\mid D)\propto\theta^{h+\alpha_h-1}(1-\theta)^{t+\alpha_t-1}$ = Beta$(h+\alpha_h,t+\alpha_t)$. $P(x=1\mid D)=E[\theta\mid D]=\frac{h+\alpha_h}{N+\alpha}$.

> [!question]- 7. Come si interpretano gli iperparametri del prior? Cosa succede con $\alpha\to0$?
> Sono esperimenti immaginari: $\alpha_h$ teste e $\alpha_t$ croci già "viste". $\alpha$ è l'equivalent sample size. Con $\alpha\to0$ si torna alla stima ML (frequentista).

> [!question]- 8. Stima ML e Bayesiana per la multinomiale.
> ML: $\theta_k=N_k/N$. Posterior Dirichlet$(N_k+\alpha_k)$; predittiva $\frac{N_k+\alpha_k}{N+\alpha}$.

> [!question]- 9. Perché serve un prior quando i dati sono pochi? Fai un esempio.
> Con ML un esito mai osservato ha probabilità 0 (es. 3 lanci tutti testa ⇒ $\theta=1$). Con $\alpha_h=\alpha_t=1$: $\frac{3+1}{3+2}=0.8$. Il prior evita probabilità nulle (Laplace smoothing, usato nel Naive Bayes).

> [!question]- 10. Come si dimostra che la stima ML della media di una Gaussiana multivariata è la media campionaria?
> Gradiente della log-likelihood: $\sum_j\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)=0$; moltiplico per $\Sigma$: $\sum_j\mathbf x_j=n\boldsymbol\mu$.

> [!question]- 11. Qual è la posterior Normal-Gamma e come si interpreta $\mu_n$?
> NG$(\mu_n,\kappa_n,\alpha_n,\beta_n)$ con $\mu_n=\frac{\kappa_0\mu_0+n\hat\mu}{\kappa_0+n}$: media pesata tra prior (peso $\kappa_0$) e dati (peso $n$).

> [!question]- 12. Che distribuzione ha la predittiva per la Gaussiana con media e varianza ignote?
> Una t di Student ($2\alpha_n$ gradi di libertà, centrata in $\mu_n$); multivariata nel caso $d$-dimensionale. Ha code più pesanti per l'incertezza sui parametri.

## Esercizi veloci
> [!example]- A. Moneta: 20 lanci, 15 teste. ML? Bayes con $\alpha_h=\alpha_t=5$?
> ML $=15/20=0.75$. Bayes $=\frac{15+5}{20+10}=\frac{20}{30}\approx0.667$.

> [!example]- B. Dado a 4 facce: conteggi $(5,0,3,2)$. ML e Laplace smoothing per la faccia 2?
> $N=10$. ML $=0/10=0$. Laplace: $\frac{0+1}{10+4}=\frac{1}{14}\approx0.071$.

> [!example]- C. Prior Beta(2,2), osservi 1 testa. Qual è la posterior? E il MAP?
> Posterior Beta(3,2). Predittiva $=3/5=0.6$. MAP (moda) $=\frac{3-1}{3+2-2}=\frac23$. ML sarebbe 1.
