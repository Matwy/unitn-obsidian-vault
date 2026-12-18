---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
  - appendice
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – Appendice: stima Bayesiana della Gaussiana
Slide: [[07_parameter_estimation.pdf#page=27|slide 27]] → [[07_parameter_estimation.pdf#page=36|slide 36]] · [[00 Indice Parameter Estimation|↑ Indice]]

> [!info] Cosa serve davvero
> È materiale di riferimento. L'importante è capire la **logica**, che è la stessa di moneta e dado:
> 1. si sceglie un **prior coniugato** per media e precisione;
> 2. la posterior resta nella **stessa famiglia**, con parametri aggiornati sommando "pseudo-osservazioni" del prior e dati veri;
> 3. la predittiva è una **t di Student** (code più pesanti della Gaussiana, perché tiene conto dell'incertezza sui parametri).
>
> In Melgani hai visto il caso più semplice (solo $\mu$ ignota, $\sigma^2$ nota): [[05 Stima Bayesiana]]. Qui sono ignote **sia media che varianza**.

## Idea chiave: lavorare con la precisione
Invece della varianza $\sigma^2$ si usa la **precisione** $\lambda=1/\sigma^2$ (nel caso multivariato $\Lambda=\Sigma^{-1}$). Il motivo è pratico: con la precisione i prior coniugati hanno forme semplici (Gamma e Wishart).

## Caso univariato: $\mu$ e $\lambda$ ignote
### Distribuzione Gamma ([[07_parameter_estimation.pdf#page=27|slide 27]])
- Definita su $[0,\infty)$; parametri $\alpha>0$ (**shape**) e $\beta>0$ (**rate**).
$$
p(x;\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}\qquad E[x]=\frac\alpha\beta\qquad Var[x]=\frac{\alpha}{\beta^2}
$$
- Si usa come prior della **precisione** $\lambda$ (deve essere positiva → serve una distribuzione su $[0,\infty)$).

### Prior Normal-Gamma ([[07_parameter_estimation.pdf#page=28|slide 28]])
Esempi generati da $p(x\mid\mu,\lambda)\sim\mathcal N(\mu,1/\lambda)$. Prior congiunto su media e precisione:
$$
p(\mu,\lambda)=p(\mu\mid\lambda)\,p(\lambda)=\mathcal N\Big(\mu\,\Big|\,\mu_0,\frac{1}{\kappa_0\lambda}\Big)\,Ga(\lambda\mid\alpha_0,\beta_0)=NG(\mu,\lambda\mid\mu_0,\kappa_0,\alpha_0,\beta_0)
$$
- $\lambda$ ha un prior Gamma.
- $\mu$, **dato $\lambda$**, è Gaussiana centrata in $\mu_0$ con varianza $\frac{1}{\kappa_0\lambda}$: è come se avessimo già visto $\kappa_0$ campioni con media $\mu_0$.

### Posterior ([[07_parameter_estimation.pdf#page=29|slide 29–30]])
Si moltiplicano likelihood, $p(\mu\mid\lambda)$ e $p(\lambda)$:
$$
p(\mu,\lambda\mid D)\propto\lambda^{\alpha_0+n/2-1}e^{-\beta_0\lambda}\,\lambda^{1/2}\exp\Big\{-\frac\lambda2\Big[\sum_{j=1}^n(x_j-\mu)^2+\kappa_0(\mu-\mu_0)^2\Big]\Big\}
$$
(sulle slide il segno davanti a $\kappa_0$ è un refuso: dentro la parentesi i due termini si **sommano**, perché vengono da due esponenziali $e^{-a}e^{-b}=e^{-(a+b)}$).

La posterior è ancora **Normal-Gamma**: $p(\mu,\lambda\mid D)=NG(\mu,\lambda\mid\mu_n,\kappa_n,\alpha_n,\beta_n)$ con ($\hat\mu_n$ = media campionaria)
$$
\boxed{
\begin{aligned}
\mu_n&=\frac{\kappa_0\mu_0+n\hat\mu_n}{\kappa_0+n} & \kappa_n&=\kappa_0+n\\
\alpha_n&=\alpha_0+\frac n2 & \beta_n&=\beta_0+\frac12\sum_{j=1}^n(x_j-\hat\mu_n)^2+\frac{\kappa_0n(\hat\mu_n-\mu_0)^2}{2(\kappa_0+n)}
\end{aligned}}
$$

### Interpretare la posterior ([[07_parameter_estimation.pdf#page=31|slide 31–32]])
| Parametro | Interpretazione |
|---|---|
| $\mu_n$ | **media pesata** tra media del prior $\mu_0$ (peso $\kappa_0$) e media campionaria $\hat\mu_n$ (peso $n$) |
| $\kappa_n=\kappa_0+n$ | cresce del numero di campioni: $\kappa_0$ = "campioni immaginari" per la media |
| $\alpha_n=\alpha_0+n/2$ | cresce di **metà** dei campioni ($2\alpha_0$ = campioni immaginari per la varianza) |
| $\beta_n$ | somma dei quadrati del prior ($\beta_0$) + somma dei quadrati dei dati + un termine dovuto alla **discrepanza** tra media campionaria e media del prior |

> [!example] Intuizione su $\mu_n$
> $\mu_0=0$, $\kappa_0=2$; osservi $n=8$ campioni con media $\hat\mu=5$.
> $\mu_n=\frac{2\cdot0+8\cdot5}{10}=4$. Il prior "vale" 2 campioni, i dati 8 → la stima sta all'80% verso i dati.

L'ultimo termine di $\beta_n$ ha senso: se i dati sono lontani da quello che si aspettava il prior, aumenta l'incertezza (la varianza stimata).

### Predittiva ([[07_parameter_estimation.pdf#page=33|slide 33]])
$$
p(x\mid D)=\int_\mu\int_\lambda p(x\mid\mu,\lambda)\,p(\mu,\lambda\mid D)\,d\mu\,d\lambda=t_{2\alpha_n}\Big(x\,\Big|\,\mu_n,\frac{\beta_n(\kappa_n+1)}{\alpha_n\kappa_n}\Big)
$$
Una **t di Student** con $2\alpha_n$ gradi di libertà, centrata in $\mu_n$ (dimostrazione omessa).

> [!note] Due osservazioni
> - Le slide chiamano il secondo parametro "precision", ma ha il ruolo di una **scala al quadrato** (tipo varianza): più grande = più larga.
> - La t ha **code più pesanti** della Gaussiana: è il prezzo dell'incertezza su $\mu$ e $\lambda$. Con $n\to\infty$ i gradi di libertà crescono e la t tende a una Gaussiana.

## Caso multivariato: $\boldsymbol\mu$ e $\Sigma$ ignote
### Distribuzione di Wishart ([[07_parameter_estimation.pdf#page=34|slide 34]])
- È una distribuzione su **matrici** $d\times d$ semidefinite positive (la "Gamma delle matrici").
- Parametri: $\nu>d-1$ (gradi di libertà), $T>0$ (matrice di scala $d\times d$).
$$
p(X;\nu,T)=\frac{1}{2^{\nu d/2}\lvert T\rvert^{\nu/2}\Gamma_d(\nu/2)}\lvert X\rvert^{\frac{\nu-d-1}{2}}\exp\Big(-\frac12\operatorname{tr}(T^{-1}X)\Big)
$$
$$
E[X]=\nu T\qquad Var[X_{ij}]=\nu\,(T_{ij}^2+T_{ii}T_{jj})
$$
- Si usa come prior della **matrice di precisione** $\Lambda=\Sigma^{-1}$; $T$ è la covarianza a priori.

### Prior Normal-Wishart ([[07_parameter_estimation.pdf#page=35|slide 35]])
Esempi da $p(\mathbf x\mid\boldsymbol\mu,\Lambda)\sim\mathcal N(\boldsymbol\mu,\Lambda^{-1})$.
$$
p(\boldsymbol\mu,\Lambda)=p(\boldsymbol\mu\mid\Lambda)\,p(\Lambda)=\mathcal N\big(\boldsymbol\mu\mid\boldsymbol\mu_0,(\kappa_0\Lambda)^{-1}\big)\,Wi(\Lambda\mid\nu,T)
$$
Stessa struttura del caso univariato: Normale per la media dato $\Lambda$, Wishart al posto della Gamma.

### Posterior e predittiva ([[07_parameter_estimation.pdf#page=36|slide 36]])
$$
p(\boldsymbol\mu,\Lambda\mid D)=\mathcal N\big(\boldsymbol\mu\mid\boldsymbol\mu_n,(\kappa_n\Lambda)^{-1}\big)\,Wi(\Lambda\mid\nu_n,T_n)
$$
$$
\begin{aligned}
\boldsymbol\mu_n&=\frac{\kappa_0\boldsymbol\mu_0+n\hat{\boldsymbol\mu}_n}{\kappa_0+n} & \kappa_n&=\kappa_0+n\qquad\nu_n=\nu+n\\
T_n&=T+\sum_{i=1}^n(\mathbf x_i-\hat{\boldsymbol\mu}_n)(\mathbf x_i-\hat{\boldsymbol\mu}_n)^T+\frac{\kappa_0n}{\kappa_0+n}(\boldsymbol\mu_0-\hat{\boldsymbol\mu}_n)(\boldsymbol\mu_0-\hat{\boldsymbol\mu}_n)^T
\end{aligned}
$$
(sulle slide il coefficiente dell'ultimo termine è scritto $\frac{\kappa_n}{\kappa+n}$: la forma standard, coerente col caso univariato, è $\frac{\kappa_0n}{\kappa_0+n}$.)

Predittiva: **t di Student multivariata**
$$
p(\mathbf x\mid D)=t_{\nu_n-d+1}\Big(\mathbf x\,\Big|\,\boldsymbol\mu_n,\frac{T_n(\kappa_n+1)}{\kappa_n(\nu_n-d+1)}\Big)
$$

## Tabella di corrispondenza univariato ↔ multivariato
| | Univariato | Multivariato |
|---|---|---|
| Precisione | $\lambda=1/\sigma^2$ | $\Lambda=\Sigma^{-1}$ |
| Prior precisione | Gamma$(\alpha_0,\beta_0)$ | Wishart$(\nu,T)$ |
| Prior congiunto | Normal-Gamma | Normal-Wishart |
| Aggiornamento media | $\mu_n=\frac{\kappa_0\mu_0+n\hat\mu}{\kappa_0+n}$ | uguale, con vettori |
| Aggiornamento "dispersione" | $\beta_n$ | $T_n$ |
| Predittiva | t di Student | t di Student multivariata |

## Autoverifica
> [!question]- Perché si usa la precisione invece della varianza?
> Con la precisione il prior coniugato ha una forma semplice: Gamma (univariato) o Wishart (multivariato).

> [!question]- Qual è il prior coniugato di una Gaussiana univariata con media e varianza ignote?
> Normal-Gamma: $\mathcal N(\mu\mid\mu_0,1/(\kappa_0\lambda))\,Ga(\lambda\mid\alpha_0,\beta_0)$.

> [!question]- Come si interpreta $\mu_n$ della posterior?
> Media pesata tra la media a priori $\mu_0$ (peso $\kappa_0$) e la media campionaria (peso $n$).

> [!question]- Che forma ha la predittiva? Perché non è Gaussiana?
> Una t di Student: integrando sull'incertezza di media e varianza le code diventano più pesanti. Con tanti dati tende alla Gaussiana.
