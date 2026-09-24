---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Modelli statistici e modello Gaussiano
Slide: [[Machine Learning-Chapter-2.pdf#page=20|slide 20]] → [[Machine Learning-Chapter-2.pdf#page=31|slide 31]] · [[00 Indice Chapter 2|↑ Indice]]

## Scelta del modello statistico ([[Machine Learning-Chapter-2.pdf#page=20|slide 20]])
Nello scegliere un modello per $p(\mathbf{x})$ bisogna considerare:
1. la **natura statistica intrinseca** del fenomeno fisico analizzato;
2. il **rumore** introdotto in trasmissione e acquisizione (passiva/attiva) dal **mezzo di propagazione** e dal **sensore**;
3. i passi di **pre-processing** e **feature extraction** applicati prima del sistema di riconoscimento.

## Modelli comuni ([[Machine Learning-Chapter-2.pdf#page=21|slide 21–24]])

| Modello | pdf | Note |
|---|---|---|
| **Gaussian** | $f(x;\mu,\sigma)=\frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | simmetrica, a campana |
| **Generalized Gaussian** | $f(x;m,b,\beta)=\frac{b\beta}{2\Gamma(1/\beta)}e^{-[b\lvert x-m\rvert]^\beta}$ | $\beta$ regola la forma: $\beta=1$ Laplaciana, $\beta=2$ Gaussiana, $\beta\to\infty$ uniforme; $\beta<1$ molto appuntita |
| **Gamma** | $f(x;k,\theta)=x^{k-1}\frac{e^{-x/\theta}}{\theta^k\Gamma(k)}$, $x>0$ | $k$ forma, $\theta$ scala; asimmetrica, solo $x>0$ |
| **Rayleigh** | $f(x\mid\sigma)=\frac{x}{\sigma^2}\exp\left(\frac{-x^2}{2\sigma^2}\right)$ | $x\ge 0$; tipica per ampiezze (es. radar) |
| **Chi-square** | $f(x;k)=\frac{(1/2)^{k/2}}{\Gamma(k/2)}x^{k/2-1}e^{-x/2}$ | $k$ gradi di libertà |
| **Log-Normal** | $f(x;\mu,\sigma)=\frac{e^{-(\ln x-\mu)^2/(2\sigma^2)}}{x\sigma\sqrt{2\pi}}$ | il log di $x$ è Gaussiano |

## Modello Gaussiano

### Perché è così usato ([[Machine Learning-Chapter-2.pdf#page=25|slide 25]])
**Central limit theorem**: *"se la somma di molte variabili iid ha varianza finita, allora sarà approssimativamente distribuita normalmente"*.
Molti processi reali nascono da tante cause indipendenti con varianza finita → la Gaussiana è ovunque.

### Gaussiana multivariata ([[Machine Learning-Chapter-2.pdf#page=26|slide 26]])
$$
p(\mathbf{x}\mid\theta) = p(\mathbf{x}\mid\mathbf{m},\Sigma) = \frac{1}{(2\pi)^{n/2}\lvert\Sigma\rvert^{1/2}}\exp\left[-\frac{1}{2}(\mathbf{x}-\mathbf{m})^t\Sigma^{-1}(\mathbf{x}-\mathbf{m})\right]
$$
Notazione: $\mathcal{N}(\mathbf{m},\Sigma)$; $\mathbf{m}$ = **mean vector**, $\Sigma$ = **covariance matrix**.

### Parametri ([[Machine Learning-Chapter-2.pdf#page=27|slide 27]])
$$
\mathbf{m} = E\{\mathbf{x}\}
$$
$$
\Sigma = \operatorname{Cov}\{\mathbf{x}\} = E\{(\mathbf{x}-\mathbf{m})(\mathbf{x}-\mathbf{m})^t\} = E\{\mathbf{x}\mathbf{x}^t\} - \mathbf{m}\mathbf{m}^t
$$

**Proprietà di $\Sigma$**
- **simmetrica**: $\Sigma = \Sigma^t$
- **semidefinita positiva**
- per feature **indipendenti** è **diagonale**:
$$
\Sigma = \operatorname{diag}(\sigma_1^2,\dots,\sigma_n^2) \;\Rightarrow\; p(\mathbf{x}) = p(x_1)\,p(x_2)\cdots p(x_n)
$$

### Forma della Gaussiana 2-D ([[Machine Learning-Chapter-2.pdf#page=28|slide 28]])
- $p(\mathbf{x})$ è una **campana di volume unitario**.
- Le sezioni orizzontali (**isolivelli**) sono **ellissi** con assi diretti come gli **autovettori di $\Sigma$**.
- L'autovettore dell'**autovalore più grande** definisce l'**asse principale** dell'ellisse.

### Caso n-D ([[Machine Learning-Chapter-2.pdf#page=29|slide 29–30]])
- $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ autovalori di $\Sigma$, $\mathbf{e}_1,\dots,\mathbf{e}_n$ autovettori.
- $\Sigma$ simmetrica e semidefinita positiva ⇒ autovalori **non negativi** (positivi se $\Sigma$ è invertibile, come serve per la pdf).
- Gli autovettori formano una **base ortogonale**.
- Gli isolivelli sono **iperellissi** in $\mathbb{R}^n$, con assi lungo gli autovettori.
- $\mathbf{e}_1$ → **asse principale**; $\mathbf{e}_n$ → **asse più corto**.
- Slide 30: esempio 3-D con proiezioni sui piani; nell'esempio $x_1$ e $x_3$ sono indipendenti.

> [!tip] Intuizione
> La lunghezza del semiasse lungo $\mathbf{e}_i$ è proporzionale a $\sqrt{\lambda_i}$: autovalore grande = dati molto dispersi in quella direzione. (Collegamento con la PCA.)

## Stima ML dei parametri della Gaussiana (slide 31)
[[Machine Learning-Chapter-2.pdf#page=31|slide 31]] — dati $N$ campioni iid:
$$
\hat{\mathbf{m}} = \frac{1}{N}\sum_{k=1}^N \mathbf{x}_k
\qquad
\hat\Sigma = \frac{1}{N}\sum_{k=1}^N(\mathbf{x}_k-\hat{\mathbf{m}})(\mathbf{x}_k-\hat{\mathbf{m}})^t = \frac{1}{N}\sum_{k=1}^N\mathbf{x}_k\mathbf{x}_k^t - \hat{\mathbf{m}}\hat{\mathbf{m}}^t
$$

- Queste stime sono **asintoticamente unbiased**, **efficienti** e **consistenti**.
- Inoltre:
$$
E\{\hat{\mathbf{m}}\} = \mathbf{m} \;(\text{unbiased}), \qquad E\{\hat\Sigma\} = \frac{N-1}{N}\Sigma \;(\text{biased!})
$$
- **Stimatore unbiased elementare** per $\Sigma$:
$$
\hat\Sigma = \frac{1}{N-1}\sum_{k=1}^N(\mathbf{x}_k-\hat{\mathbf{m}})(\mathbf{x}_k-\hat{\mathbf{m}})^t
$$

> [!note] Perché $\hat\Sigma_{ML}$ è distorta
> Si usa $\hat{\mathbf{m}}$ invece della vera $\mathbf{m}$: la media campionaria è per costruzione "più vicina" ai dati, quindi la dispersione viene sottostimata. Il fattore $\frac{N-1}{N}\to 1$ per $N\to\infty$ → **asintoticamente unbiased**.

## Autoverifica
> [!question]- Scrivi la pdf Gaussiana multivariata e spiega il ruolo di m e Σ.
> Vedi sopra; $\mathbf{m}$ è il centro della campana, $\Sigma$ ne determina forma e orientamento (ellissi lungo gli autovettori).

> [!question]- Cosa succede a Σ se le feature sono indipendenti?
> È diagonale e la pdf congiunta si fattorizza nel prodotto delle marginali.

> [!question]- La stima ML di Σ è unbiased? Come si corregge?
> No: $E\{\hat\Sigma\} = \frac{N-1}{N}\Sigma$. Si divide per $N-1$ invece che per $N$.

> [!question]- Perché la Gaussiana è così diffusa?
> Teorema del limite centrale.
