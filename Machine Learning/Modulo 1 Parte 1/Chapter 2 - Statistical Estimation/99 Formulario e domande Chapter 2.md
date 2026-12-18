---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
  - ripasso
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame (Chapter 2)
[[00 Indice Chapter 2|↑ Indice]]

## Formulario

### Likelihood e ML
| | Formula |
|---|---|
| Likelihood | $p(X\mid\theta)=\prod_{k=1}^N p(\mathbf{x}_k\mid\theta)$ |
| Stima ML | $\hat\theta=\arg\max_\theta \ln p(X\mid\theta)$ |
| ML Gaussiana | $\hat{\mathbf m}=\frac1N\sum_k\mathbf x_k,\quad \hat\Sigma=\frac1N\sum_k(\mathbf x_k-\hat{\mathbf m})(\mathbf x_k-\hat{\mathbf m})^t$ |
| Bias di $\hat\Sigma$ | $E\{\hat\Sigma\}=\frac{N-1}{N}\Sigma$ → unbiased con $\frac{1}{N-1}$ |

### Bontà dello stimatore
| Proprietà | Condizione |
|---|---|
| Unbiased | $E\{\hat\theta\}=\theta$ |
| Cramér-Rao | $\operatorname{var}\{\varepsilon_i\}\ge[I^{-1}(\theta)]_{ii}$ |
| Fisher info | $[I(\theta)]_{ij}=E\{\partial_i\ln p(X\mid\theta)\,\partial_j\ln p(X\mid\theta)\}$ |
| Efficiente | raggiunge Cramér-Rao |
| Asint. unbiased | $\lim_{N\to\infty}E\{\hat\theta\}=\theta$ |
| Asint. efficiente | $\lim_{N\to\infty}\operatorname{var}\{\varepsilon_i\}/[I^{-1}]_{ii}=1$ |
| Consistente | $\lim_{N\to\infty}P\{\lVert\varepsilon\rVert<\delta\}=1$ |

### Gaussiana
$$p(\mathbf x)=\frac{1}{(2\pi)^{n/2}\lvert\Sigma\rvert^{1/2}}\exp\left[-\tfrac12(\mathbf x-\mathbf m)^t\Sigma^{-1}(\mathbf x-\mathbf m)\right]$$

### Bayes
| | Formula |
|---|---|
| Densità predittiva | $p(\mathbf x\mid X)=\int p(\mathbf x\mid\theta)\,p(\theta\mid X)\,d\theta$ |
| Posterior | $p(\theta\mid X)=\frac{p(X\mid\theta)p(\theta)}{\int p(X\mid\theta)p(\theta)d\theta}$ |
| Media posterior (1-D) | $\mu_N=\frac{N\sigma_0^2}{N\sigma_0^2+\sigma^2}\bar X+\frac{\sigma^2}{N\sigma_0^2+\sigma^2}\mu_0$ |
| Varianza posterior | $\sigma_N^2=\frac{\sigma_0^2\sigma^2}{N\sigma_0^2+\sigma^2}$ |
| Predittiva | $p(x\mid X)\sim\mathcal N(\mu_N,\sigma^2+\sigma_N^2)$ |

### Non parametrico
| | Formula |
|---|---|
| Base | $\hat p(\mathbf x^*)=\frac{K}{NV}$ |
| K-NN | $\hat p(\mathbf x^*)=\frac{K}{NV_K(\mathbf x^*)}$; consistente se $K_N\to\infty,\;K_N/N\to0$ (es. $\sqrt N$) |
| Parzen | $\hat p(\mathbf x)=\frac1N\sum_k\frac1{h^n}\gamma\left(\frac{\mathbf x-\mathbf x_k}{h}\right)$ |
| Bias Parzen | $E\{\hat p\}=p*\frac1{h^n}\gamma(\frac{\mathbf x}{h})$ |
| Varianza Parzen | $\le\frac{\sup\gamma\cdot\bar{\hat p}(\mathbf x)}{Nh_N^n}$ |
| Consistenza Parzen | $h_N\to0,\;Nh_N^n\to\infty$ (es. $h_N=N^{-1/(2n)}$) |
| Kernel Gaussiano | $\frac1N\sum_k\frac1{(2\pi\sigma^2)^{n/2}}e^{-\lVert\mathbf x-\mathbf x_k\rVert^2/2\sigma^2}$ |
| $\sigma$ adattivo | $\sigma_k=\frac1L\sum_{l=1}^L\lVert\mathbf x_k-\mathbf y_l\rVert$ |

### EM
| | Formula |
|---|---|
| E-step | $Q(\theta,\theta^{(k)})=E\{\log p(X,Y\mid\theta)\mid X,\theta^{(k)}\}$ |
| M-step | $\theta^{(k+1)}=\arg\max_\theta Q(\theta,\theta^{(k)})$ |
| Monotonia | $l(\theta^{(i+1)})\ge l(\theta^{(i)})$ |
| GMM | $\gamma_{ij}=\frac{P_i\,p(\mathbf x_j\mid\mathbf m_i,\Sigma_i)}{p(\mathbf x_j\mid\theta)}$; $P_i=\frac1N\sum_j\gamma_{ij}$; $\mathbf m_i=\frac{\sum_j\gamma_{ij}\mathbf x_j}{\sum_j\gamma_{ij}}$; $\Sigma_i=\frac{\sum_j\gamma_{ij}(\mathbf x_j-\mathbf m_i)(\cdot)^t}{\sum_j\gamma_{ij}}$ |

## Possibili domande orali
Prova a rispondere ad alta voce, poi controlla nel file indicato.

1. Qual è l'obiettivo della stima della pdf? Differenza tra approcci parametrici e non parametrici. → [[01 Introduzione e PDF Estimation]]
2. Cos'è la likelihood? Perché si usa la log-likelihood? → [[02 Stima parametrica e bontà dello stimatore]]
3. Come si valuta la bontà di uno stimatore? Bias, varianza, Cramér-Rao, efficienza. → [[02 Stima parametrica e bontà dello stimatore]]
4. Definisci le proprietà asintotiche (unbiased, efficient, consistent). → [[02 Stima parametrica e bontà dello stimatore]]
5. Definizione e proprietà dello stimatore ML. → [[03 Maximum Likelihood Estimation]]
6. Ricava la stima ML della media di una Gaussiana. → [[03 Maximum Likelihood Estimation]]
7. Gaussiana multivariata: parametri, proprietà di Σ, forma degli isolivelli. → [[04 Modelli statistici e modello Gaussiano]]
8. La stima ML di Σ è unbiased? → [[04 Modelli statistici e modello Gaussiano]]
9. Stima Bayesiana: ipotesi, formula chiave, ruolo della posterior. → [[05 Stima Bayesiana]]
10. Caso Gaussiano univariato: $\mu_N$, $\sigma_N^2$ e interpretazione; cos'è il Bayesian learning. → [[05 Stima Bayesiana]]
11. ML vs Bayes: quando coincidono, perché si preferisce ML. → [[05 Stima Bayesiana]]
12. Ricava $\hat p=K/(NV)$ e discuti il compromesso sulla dimensione di R. → [[06 Stima non parametrica e K-NN]]
13. K-NN: metodo e condizioni di consistenza. → [[06 Stima non parametrica e K-NN]]
14. Parzen: dall'ipercubo al kernel generale; condizioni sul kernel. → [[07 Parzen Windows]]
15. Effetto di h; bias, varianza e consistenza della stima di Parzen. → [[07 Parzen Windows]]
16. Kernel Gaussiano / metodo di Specht, σ adattivo, normalizzazione. → [[07 Parzen Windows]]
17. Perché le mixture di Gaussiane sono un problema a dati incompleti? → [[08 EM Algorithm]]
18. EM: E-step, M-step, convergenza, limiti. → [[08 EM Algorithm]]
19. Equazioni EM per le mixture di Gaussiane. → [[08 EM Algorithm]]
