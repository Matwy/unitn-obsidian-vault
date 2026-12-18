---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
  - appendice
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Appendice: stima ML della Gaussiana multivariata
Slide: [[07_parameter_estimation.pdf#page=19|slide 19]] → [[07_parameter_estimation.pdf#page=26|slide 26]] · [[00 Indice Parameter Estimation|↑ Indice]]

> [!info] Cosa sono queste slide
> L'appendice ("additional reference material") contiene le **dimostrazioni** delle stime ML per la Gaussiana. Il risultato lo conosci già da Melgani ([[04 Modelli statistici e modello Gaussiano]]); qui vedi i passaggi con le derivate matriciali. Notazione: $n$ campioni, $d$ dimensioni.

## Risultato da ricordare
$$
\hat{\boldsymbol\mu}=\frac1n\sum_{j=1}^n\mathbf x_j\qquad\hat\Sigma=\frac1n\sum_{j=1}^n(\mathbf x_j-\hat{\boldsymbol\mu})(\mathbf x_j-\hat{\boldsymbol\mu})^t
$$
Media campionaria e covarianza campionaria (con $1/n$, quindi **biased**: la versione unbiased usa $1/(n-1)$).

## Punto di partenza: la log-likelihood
$$
\ln p(D\mid\boldsymbol\mu,\Sigma)=\sum_{j=1}^n\Big[-\tfrac12(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)-\tfrac12\ln\big((2\pi)^d\lvert\Sigma\rvert\big)\Big]
$$
È il log della pdf Gaussiana: il primo pezzo viene dall'esponenziale, il secondo dalla costante di normalizzazione.

## Media ([[07_parameter_estimation.pdf#page=20|slide 20–21]])
### Gradiente
Il secondo termine non dipende da $\boldsymbol\mu$. Per il primo si usa la regola
$$
\frac{\partial}{\partial\mathbf x}\mathbf x^tA\mathbf x=A^t\mathbf x+A\mathbf x=2A\mathbf x\quad(A\text{ simmetrica})
$$
con $\mathbf x=\mathbf x_j-\boldsymbol\mu$ e $A=\Sigma^{-1}$. Il $-\frac12$ si semplifica col 2 e il segno meno si compensa con la derivata di $-\boldsymbol\mu$:
$$
\nabla_{\boldsymbol\mu}\ln p(D\mid\boldsymbol\mu,\Sigma)=\sum_{j=1}^n\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)
$$
### Uguagliare a zero
$$
\begin{aligned}
\sum_{j=1}^n\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)=0
&\;\Rightarrow\;\sum_{j=1}^n(\mathbf x_j-\boldsymbol\mu)=\Sigma\,\mathbf 0=\mathbf 0\quad(\text{moltiplico a sinistra per }\Sigma)\\
&\;\Rightarrow\;\sum_{j=1}^n\mathbf x_j=n\boldsymbol\mu\\
&\;\Rightarrow\;\boxed{\boldsymbol\mu=\frac1n\sum_{j=1}^n\mathbf x_j}
\end{aligned}
$$

## Covarianza ([[07_parameter_estimation.pdf#page=22|slide 22–26]])
### Struttura ([[07_parameter_estimation.pdf#page=22|slide 22]])
$$
\frac{\partial}{\partial\Sigma}\ln p=-\frac12\Bigg[\sum_{j=1}^n\frac{\partial}{\partial\Sigma}(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)+\sum_{j=1}^n\frac{\partial}{\partial\Sigma}\ln\big((2\pi)^d\lvert\Sigma\rvert\big)\Bigg]
$$
Si calcolano i due pezzi separatamente.

### Pezzo 1: la forma quadratica ([[07_parameter_estimation.pdf#page=23|slide 23]])
La forma quadratica è uno scalare, quindi è uguale alla sua traccia. Con la regola $\frac{\partial}{\partial B}\operatorname{tr}(ABC)=CA$, ponendo $A=(\mathbf x_j-\boldsymbol\mu)^t$, $B=\Sigma^{-1}$, $C=(\mathbf x_j-\boldsymbol\mu)$:
$$
\frac{\partial}{\partial\Sigma}(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)=(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\frac{\partial\Sigma^{-1}}{\partial\Sigma}=-(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-2}
$$

### Pezzo 2: il log-determinante ([[07_parameter_estimation.pdf#page=24|slide 24]])
Con la regola $\frac{\partial}{\partial A}\lvert A\rvert=\lvert A\rvert A^{-1}$:
$$
\frac{\partial}{\partial\Sigma}\ln\big((2\pi)^d\lvert\Sigma\rvert\big)=\frac{1}{(2\pi)^d\lvert\Sigma\rvert}\,(2\pi)^d\frac{\partial\lvert\Sigma\rvert}{\partial\Sigma}=\frac{1}{\lvert\Sigma\rvert}\lvert\Sigma\rvert\Sigma^{-1}=\Sigma^{-1}
$$

### Combinare e risolvere ([[07_parameter_estimation.pdf#page=25|slide 25–26]])
$$
-\frac12\Bigg[\sum_{j=1}^n-(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-2}+\sum_{j=1}^n\Sigma^{-1}\Bigg]=0
$$
$$
\begin{aligned}
\sum_{j=1}^n\Sigma^{-1}&=\sum_{j=1}^n(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-2}\\
\Sigma^2\sum_{j=1}^n\Sigma^{-1}&=\Sigma^2\sum_{j=1}^n(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\Sigma^{-2}\quad(\text{moltiplico per }\Sigma^2)\\
n\Sigma&=\sum_{j=1}^n(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t\\
\Sigma&=\boxed{\frac1n\sum_{j=1}^n(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t}
\end{aligned}
$$

> [!warning] Nota di rigore
> Le slide scrivono $\frac{\partial\Sigma^{-1}}{\partial\Sigma}$ "come se" fosse uno scalare ($-\Sigma^{-2}$), e trattano i prodotti di matrici come commutativi. È una scorciatoia: la derivata corretta è
> $$\frac{\partial}{\partial\Sigma}(\mathbf x-\boldsymbol\mu)^t\Sigma^{-1}(\mathbf x-\boldsymbol\mu)=-\Sigma^{-1}(\mathbf x-\boldsymbol\mu)(\mathbf x-\boldsymbol\mu)^t\Sigma^{-1}$$
> Uguagliando a zero si ottiene $n\Sigma^{-1}=\Sigma^{-1}S\,\Sigma^{-1}$ con $S=\sum_j(\mathbf x_j-\boldsymbol\mu)(\mathbf x_j-\boldsymbol\mu)^t$; moltiplicando **a sinistra e a destra** per $\Sigma$: $n\Sigma=S$. **Il risultato è lo stesso.**

> [!tip] Scorciatoia più pulita (facoltativa)
> Derivare rispetto alla precisione $\Lambda=\Sigma^{-1}$: $\ln p=\frac n2\ln\lvert\Lambda\rvert-\frac12\operatorname{tr}(\Lambda S)+\text{cost}$.
> $\frac{\partial}{\partial\Lambda}=\frac n2\Lambda^{-1}-\frac12S=0\Rightarrow\Lambda^{-1}=\Sigma=\frac Sn$.

## Autoverifica
> [!question]- Qual è il gradiente della log-likelihood Gaussiana rispetto a $\boldsymbol\mu$? Quale regola si usa?
> $\sum_j\Sigma^{-1}(\mathbf x_j-\boldsymbol\mu)$; regola $\frac{\partial}{\partial\mathbf x}\mathbf x^tA\mathbf x=2A\mathbf x$ per $A$ simmetrica.

> [!question]- Quali due regole di derivazione matriciale servono per la covarianza?
> $\frac{\partial}{\partial B}\operatorname{tr}(ABC)=CA$ (forma quadratica scritta come traccia) e $\frac{\partial}{\partial A}\lvert A\rvert=\lvert A\rvert A^{-1}$ (log-determinante).

> [!question]- La stima ML della covarianza è unbiased?
> No: $E[\hat\Sigma]=\frac{n-1}{n}\Sigma$. La versione unbiased divide per $n-1$.
