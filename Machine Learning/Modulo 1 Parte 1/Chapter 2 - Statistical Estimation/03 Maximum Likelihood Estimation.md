---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Maximum Likelihood Estimation
Slide: [[Machine Learning-Chapter-2.pdf#page=17|slide 17]] → [[Machine Learning-Chapter-2.pdf#page=19|slide 19]] · [[00 Indice Chapter 2|↑ Indice]]

## Definizione ([[Machine Learning-Chapter-2.pdf#page=17|slide 17]])
$$
\hat\theta = \arg\max_\theta\; p(X\mid\theta)
$$

**Osservazioni**
- Variando $\theta$ si ottengono pdf diverse, ognuna con un proprio valore di likelihood.
- La stima ML è il $\theta$ che **meglio si accorda** con i campioni di training osservati.
- Per comodità analitica si lavora con la **log-likelihood**. Siccome il log è **monotono crescente**, ha lo stesso massimo:

$$
\hat\theta = \arg\max_\theta\; \ln p(X\mid\theta) = \arg\max_\theta \sum_{k=1}^N \ln p(\mathbf{x}_k\mid\theta)
$$

In pratica: si impone $\nabla_\theta \ln p(X\mid\theta) = 0$ e si risolve.

## Esempio: media di una Gaussiana 1-D con una sola osservazione ([[Machine Learning-Chapter-2.pdf#page=18|slide 18]])
Varianza nota, un solo campione $x_0$. Facendo scorrere la Gaussiana ("ML search"), la likelihood in $x_0$ è massima quando la campana è **centrata** su $x_0$:
$$
\hat m = x_0
$$

> [!example] Derivazione (generalizzata a $N$ campioni)
> $\ln p(X\mid m) = \sum_k \left[-\frac{1}{2}\ln(2\pi\sigma^2) - \frac{(x_k-m)^2}{2\sigma^2}\right]$
>
> $\frac{\partial}{\partial m} = \sum_k \frac{x_k - m}{\sigma^2} = 0 \;\Rightarrow\; \hat m = \frac{1}{N}\sum_k x_k$
>
> Con $N=1$ si ritrova $\hat m = x_0$. La stima ML della media è la **media campionaria**.

## Proprietà della stima ML ([[Machine Learning-Chapter-2.pdf#page=19|slide 19]])
- Sotto certe ipotesi su $p(\mathbf{x}\mid\theta)$: **se esiste una stima efficiente** e la stima ML è unbiased, allora la stima efficiente **è proprio quella ML**.
- Anche se una stima efficiente non esiste, la stima ML ha buone proprietà asintotiche:
  - **asymptotically unbiased**
  - **asymptotically efficient**
  - **consistent**
- Queste proprietà spiegano perché ML è così diffusa nei problemi reali.

Applicazione alla Gaussiana multivariata → [[04 Modelli statistici e modello Gaussiano#Stima ML dei parametri della Gaussiana (slide 31)|stima ML di m e Σ]].

## Autoverifica
> [!question]- Scrivi la definizione di stima ML e spiega perché si può usare il log.
> $\hat\theta = \arg\max_\theta p(X\mid\theta)$; il log è monotono crescente quindi l'argmax non cambia.

> [!question]- Quali proprietà ha lo stimatore ML?
> Se esiste uno stimatore efficiente ed ML è unbiased, ML è quello efficiente. In generale: asintoticamente unbiased, asintoticamente efficiente, consistente.

> [!question]- Stima ML della media di una Gaussiana 1-D con un campione?
> $\hat m = x_0$ (con $N$ campioni: media campionaria).
