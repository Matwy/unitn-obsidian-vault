---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Multinomiale e Dirichlet: il dado
Slide: [[07_parameter_estimation.pdf#page=14|slide 14]] → [[07_parameter_estimation.pdf#page=18|slide 18]] · [[00 Indice Parameter Estimation|↑ Indice]]

> [!tip] È la moneta generalizzata
> Tutto questo file è [[03 Bernoulli e Beta - la moneta]] con $m$ (o $r$) esiti invece di 2. Bernoulli → multinomiale, Beta → Dirichlet, $(h,t)$ → $(N_1,\dots,N_r)$. Le formule finali hanno la stessa forma.

## Distribuzione multinomiale, un campione ([[07_parameter_estimation.pdf#page=14|slide 14]])
- Un evento con $m$ esiti possibili, mutuamente esclusivi.
- Parametri: $p_1,\dots,p_m$, probabilità di ciascun esito ($\sum_i p_i=1$).
- L'esito è un vettore one-hot $x_1,\dots,x_m$ con $x_i=1$ per l'esito $i$ e $x_j=0$ per $j\neq i$.
$$
P(x_1,\dots,x_m;p_1,\dots,p_m)=\prod_{i=1}^m p_i^{x_i}
$$
$$
E[x_i]=p_i\qquad Var[x_i]=p_i(1-p_i)\qquad Cov[x_i,x_j]=-p_ip_j
$$

> [!note] Perché la covarianza è negativa?
> Le $x_i$ sommano sempre a 1: se esce la faccia $i$ ($x_i=1$) tutte le altre sono 0. Quando una sale le altre scendono → covarianza negativa.

Ogni singola $x_i$ è una Bernoulli di parametro $p_i$: per questo media e varianza sono quelle della Bernoulli.

## Distribuzione di Dirichlet ([[07_parameter_estimation.pdf#page=15|slide 15]])
- Definita sul **simplesso**: $\mathbf x\in[0,1]^m$ con $\sum_{i=1}^m x_i=1$ (vedi [[00a Prerequisiti Parameter Estimation|prerequisiti]], sez. 5).
- Parametri: $\boldsymbol\alpha=(\alpha_1,\dots,\alpha_m)$, con $\alpha_0=\sum_{j=1}^m\alpha_j$.
$$
p(x_1,\dots,x_m;\boldsymbol\alpha)=\frac{\Gamma(\alpha_0)}{\prod_{i=1}^m\Gamma(\alpha_i)}\prod_{i=1}^m x_i^{\alpha_i-1}
$$
$$
E[x_i]=\frac{\alpha_i}{\alpha_0}\qquad Var[x_i]=\frac{\alpha_i(\alpha_0-\alpha_i)}{\alpha_0^2(\alpha_0+1)}\qquad Cov[x_i,x_j]=\frac{-\alpha_i\alpha_j}{\alpha_0^2(\alpha_0+1)}
$$

> [!note] Interpretazione (dalla slide)
> Modella la posterior dei parametri $\mathbf p$ di una multinomiale dopo aver osservato **$\alpha_i-1$ volte** ciascun evento $i$.

Con $m=2$ la Dirichlet **è** la Beta.

### Leggere i 4 triangoli della slide
Ogni triangolo è il simplesso con 3 esiti; il colore è la densità.

| $\boldsymbol\alpha$ | Media $\alpha_i/\alpha_0$ | Forma |
|---|---|---|
| $(1.5,1.5,1.5)$ | $(1/3,1/3,1/3)$ | gobba bassa e larga al centro |
| $(5,5,5)$ | $(1/3,1/3,1/3)$ | picco **stretto** al centro: $\alpha_0$ grande = più sicurezza |
| $(1,2,2)$ | $(0.2,0.4,0.4)$ | massa spostata lontano dal vertice $x_1$ |
| $(2,4,8)$ | $(1/7,2/7,4/7)$ | concentrata verso il vertice $x_3$ |

Come per la Beta: i **rapporti** tra gli $\alpha_i$ decidono **dove** sta la massa, la **somma** $\alpha_0$ decide **quanto è concentrata**.

## Il setting del dado ([[07_parameter_estimation.pdf#page=16|slide 16]])
- Evento categorico con $r$ stati $x\in\{x_1,\dots,x_r\}$ (es. dado a 6 facce).
- One-hot: $z(x)=[z_1(x),\dots,z_r(x)]$ con $z_k(x)=1$ se $x=x_k$, 0 altrimenti.
- Parametri: $\boldsymbol\theta=[\theta_1,\dots,\theta_r]$, probabilità di ciascuno stato.
$$
P(x\mid\boldsymbol\theta)=\prod_{k=1}^r\theta_k^{z_k(x)}
$$
- Prior coniugato Dirichlet, con $\alpha=\sum_k\alpha_k$:
$$
P(\boldsymbol\theta\mid\psi)=P(\boldsymbol\theta\mid\alpha_1,\dots,\alpha_r)=\frac{\Gamma(\alpha)}{\prod_{k=1}^r\Gamma(\alpha_k)}\prod_{k=1}^r\theta_k^{\alpha_k-1}
$$

## Stima ML ([[07_parameter_estimation.pdf#page=17|slide 17]])
Dataset $D$ di $N$ lanci. Likelihood:
$$
p(D\mid\boldsymbol\theta)=\prod_{j=1}^N\prod_{k=1}^r\theta_k^{z_k(x_j)}=\prod_{k=1}^r\theta_k^{N_k}
$$
dove $N_k$ = numero di volte in cui è uscito lo stato $k$ (si raccolgono gli esponenti). Risultato:
$$
\boxed{\theta_k^{ML}=\frac{N_k}{N}}
$$
$N_1,\dots,N_r$ sono le **statistiche sufficienti**.

> [!example]- Derivazione (le slide la saltano)
> C'è un vincolo: $\sum_k\theta_k=1$. Si usa un **moltiplicatore di Lagrange** $\lambda$:
> $$\mathcal L=\sum_k N_k\ln\theta_k-\lambda\Big(\sum_k\theta_k-1\Big)$$
> $\frac{\partial\mathcal L}{\partial\theta_k}=\frac{N_k}{\theta_k}-\lambda=0\Rightarrow\theta_k=\frac{N_k}{\lambda}$.
> Sommando su $k$: $1=\sum_k\frac{N_k}{\lambda}=\frac{N}{\lambda}\Rightarrow\lambda=N$, quindi $\theta_k=\frac{N_k}{N}$.

## Stima Bayesiana ([[07_parameter_estimation.pdf#page=18|slide 18]])
### Posterior
$$
P(\boldsymbol\theta\mid D)\propto P(D\mid\boldsymbol\theta)P(\boldsymbol\theta)\propto\prod_{k=1}^r\theta_k^{N_k}\,\theta_k^{\alpha_k-1}=\prod_{k=1}^r\theta_k^{N_k+\alpha_k-1}
$$
È una **Dirichlet** con parametri $N_k+\alpha_k$, $k=1,\dots,r$.

### Predizione di un nuovo evento
È il valore atteso della posterior Dirichlet:
$$
\boxed{P(x_k\mid D)=\int\theta_kP(\boldsymbol\theta\mid D)\,d\boldsymbol\theta=E_{P(\boldsymbol\theta\mid D)}[\theta_k]=\frac{N_k+\alpha_k}{N+\alpha}}
$$

> [!example] Dado lanciato 12 volte
> Conteggi per le facce 1–6: $(3,2,0,4,1,2)$, $N=12$. Prior $\alpha_k=1$ per ogni $k$ ($\alpha=6$).
>
> | Faccia | $N_k$ | ML $N_k/N$ | Bayes $\frac{N_k+1}{N+6}$ |
> |---|---|---|---|
> | 3 | 0 | $0$ | $1/18\approx0.056$ |
> | 4 | 4 | $1/3\approx0.333$ | $5/18\approx0.278$ |
>
> ML dice che il 3 **non può uscire**. Bayes gli lascia una probabilità piccola ma non nulla e "ammorbidisce" le stime estreme.

> [!info] Laplace smoothing
> Con $\alpha_k=1$ per tutti gli stati la formula $\frac{N_k+1}{N+r}$ si chiama **Laplace smoothing** (o add-one smoothing). È esattamente quello che si usa nel **Naive Bayes** per evitare probabilità zero (lezione 11).

## Autoverifica
> [!question]- Stima ML dei parametri di una multinomiale? Quali sono le statistiche sufficienti?
> $\theta_k=N_k/N$; statistiche sufficienti: i conteggi $N_1,\dots,N_r$.

> [!question]- Con prior Dirichlet$(\alpha_1,\dots,\alpha_r)$, qual è la posterior e la predittiva?
> Posterior Dirichlet$(N_1+\alpha_1,\dots,N_r+\alpha_r)$; predittiva $P(x_k\mid D)=\frac{N_k+\alpha_k}{N+\alpha}$.

> [!question]- Che relazione c'è tra Dirichlet e Beta?
> La Beta è la Dirichlet con 2 esiti; entrambe sono i prior coniugati della propria likelihood (Bernoulli/binomiale e multinomiale).

> [!question]- Perché la covarianza tra due componenti della multinomiale è negativa?
> Le componenti sommano a 1: se una vale 1 le altre valgono 0. $Cov[x_i,x_j]=-p_ip_j$.
