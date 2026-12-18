---
date: 2026/10/05
tags:
  - ML/modulo1
  - ML/parte2
  - ML/parameter-estimation
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Bernoulli e Beta: la moneta
Slide: [[07_parameter_estimation.pdf#page=8|slide 8]] → [[07_parameter_estimation.pdf#page=13|slide 13]] · [[00 Indice Parameter Estimation|↑ Indice]]

## Distribuzione di Bernoulli ([[07_parameter_estimation.pdf#page=8|slide 8]])
- Due esiti: **1 = successo**, **0 = fallimento**.
- Parametro: $p$ = probabilità di successo.
$$
P(x;p)=\begin{cases}p & x=1\\ 1-p & x=0\end{cases}\qquad E[x]=p\qquad Var[x]=p(1-p)
$$
Esempio: lancio di una moneta, testa = successo, $p$ = probabilità di testa.

## Distribuzione Beta ([[07_parameter_estimation.pdf#page=9|slide 9]])
- Definita su $[0,1]$ → adatta a descrivere **una probabilità incerta**.
- Parametri: $\alpha,\beta>0$.
$$
p(x;\alpha,\beta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,x^{\alpha-1}(1-x)^{\beta-1}
$$
$$
E[x]=\frac{\alpha}{\alpha+\beta}\qquad Var[x]=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}
$$
con $\Gamma(x+1)=x\Gamma(x)$, $\Gamma(1)=1$ (vedi sezione 3 dei [[00a Prerequisiti Parameter Estimation|prerequisiti]]).

> [!note] Interpretazione (dalla slide)
> La Beta$(\alpha,\beta)$ è la posterior del parametro $p$ di una binomiale dopo aver osservato **$\alpha-1$ successi** e **$\beta-1$ fallimenti** (partendo da un prior uniforme = Beta(1,1)).

**Forme tipiche** (utile per immaginarla):

| $\alpha,\beta$ | Forma |
|---|---|
| $1,1$ | piatta (uniforme): nessuna preferenza |
| $2,2$ | campana larga centrata in 0.5 |
| $20,20$ | campana stretta in 0.5: molto sicuri che la moneta sia equa |
| $5,2$ | spostata verso 1 (la moneta tende a dare testa) |
| $<1$ | a "U": massa vicino a 0 e 1 |

Più $\alpha+\beta$ è grande, più la Beta è **stretta** (la varianza scende come $1/(\alpha+\beta)$).

## Il setting della moneta ([[07_parameter_estimation.pdf#page=10|slide 10]])
- Evento booleano: $x=1$ testa, $x=0$ croce.
- Parametro $\theta$ = probabilità di testa.
$$
P(x\mid\theta)=\theta^x(1-\theta)^{1-x}
$$
- Prior coniugato Beta, con iperparametri $\alpha_h$ (teste) e $\alpha_t$ (croci), $\alpha=\alpha_h+\alpha_t$:
$$
P(\theta)=\frac{\Gamma(\alpha)}{\Gamma(\alpha_h)\Gamma(\alpha_t)}\,\theta^{\alpha_h-1}(1-\theta)^{\alpha_t-1}
$$

## Stima ML ([[07_parameter_estimation.pdf#page=11|slide 11]])
Dataset $D=\{H,H,T,T,T,H,H\}$, $N=7$ lanci indipendenti.

**Likelihood**: i lanci sono iid, quindi si moltiplicano:
$$
p(D\mid\theta)=\theta\cdot\theta\cdot(1-\theta)\cdot(1-\theta)\cdot(1-\theta)\cdot\theta\cdot\theta=\theta^h(1-\theta)^t
$$
**Massimizzazione**, passo per passo:
$$
\begin{aligned}
\frac{\partial}{\partial\theta}\ln p(D\mid\theta)=0
&\;\Rightarrow\;\frac{\partial}{\partial\theta}\big[h\ln\theta+t\ln(1-\theta)\big]=0\\
&\;\Rightarrow\;\frac{h}{\theta}-\frac{t}{1-\theta}=0\\
&\;\Rightarrow\;h(1-\theta)=t\theta\\
&\;\Rightarrow\;\boxed{\theta_{ML}=\frac{h}{h+t}=\frac{h}{N}}
\end{aligned}
$$
$h$ e $t$ sono le **statistiche sufficienti** ([[02 Statistiche sufficienti e prior coniugati]]).

> [!example] Numeri
> $h=4,\ t=3$ → $\theta_{ML}=4/7\approx0.571$: la frequenza relativa delle teste.

## Stima Bayesiana ([[07_parameter_estimation.pdf#page=12|slide 12]])
### Posterior
$$
P(\theta\mid D)\propto P(D\mid\theta)P(\theta)\propto\theta^h(1-\theta)^t\cdot\theta^{\alpha_h-1}(1-\theta)^{\alpha_t-1}=\theta^{h+\alpha_h-1}(1-\theta)^{t+\alpha_t-1}
$$
È ancora una **Beta**, con parametri $(h+\alpha_h,\ t+\alpha_t)$: il prior è coniugato. Aggiornare = **sommare i conteggi osservati agli iperparametri**.

### Predizione di un nuovo lancio
$$
P(x=1\mid D)=\int P(x=1\mid\theta)P(\theta\mid D)\,d\theta=\int\theta\,P(\theta\mid D)\,d\theta=E_{P(\theta\mid D)}[\theta]
$$
e usando la media della Beta:
$$
\boxed{P(x=1\mid D)=\frac{h+\alpha_h}{h+t+\alpha_h+\alpha_t}=\frac{h+\alpha_h}{N+\alpha}}
$$

> [!example]- Perché la media della Beta è $\frac{\alpha}{\alpha+\beta}$ (facoltativo)
> $E[\theta]=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\int_0^1\theta^{\alpha}(1-\theta)^{\beta-1}d\theta=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\cdot\frac{\Gamma(\alpha+1)\Gamma(\beta)}{\Gamma(\alpha+\beta+1)}=\frac{\alpha\,\Gamma(\alpha)\,\Gamma(\alpha+\beta)}{\Gamma(\alpha)\,(\alpha+\beta)\Gamma(\alpha+\beta)}=\frac{\alpha}{\alpha+\beta}$
>
> L'integrale è l'inverso della costante di una Beta$(\alpha+1,\beta)$.

> [!example] Numeri con lo stesso dataset ($h=4,\ t=3$)
> | Prior | $P(x=1\mid D)$ |
> |---|---|
> | nessuno (ML) | $4/7\approx0.571$ |
> | $\alpha_h=\alpha_t=1$ (uniforme) | $5/9\approx0.556$ |
> | $\alpha_h=\alpha_t=10$ (convinto che la moneta sia equa) | $14/27\approx0.519$ |
>
> Più il prior è "forte", più la stima viene tirata verso 0.5.

## Interpretare il prior ([[07_parameter_estimation.pdf#page=13|slide 13]])
- La conoscenza a priori è codificata come un numero $\alpha=\alpha_h+\alpha_t$ di **esperimenti immaginari**: assumiamo di aver già visto $\alpha_h$ teste e $\alpha_t$ croci.
- $\alpha$ si chiama **equivalent sample size**: quanti dati "vale" il prior.
- $\alpha\to0$ → la stima torna quella **ML classica (frequentista)** $h/N$.
- Quando $N\gg\alpha$ i dati veri dominano e prior e ML danno lo stesso risultato.

> [!tip] Il problema dello zero (perché serve il prior)
> Lanci la moneta 3 volte ed escono 3 teste. ML: $\theta=3/3=1$ → secondo il modello **croce è impossibile**.
> Con $\alpha_h=\alpha_t=1$: $P(\text{testa})=\frac{3+1}{3+2}=0.8$. Il prior evita probabilità esattamente 0 o 1, cosa che sarà cruciale nel Naive Bayes.

> [!info] MAP vs media della posterior (non nelle slide)
> La predittiva Bayesiana usa la **media** della posterior. Il **MAP** usa invece la **moda** della Beta, $\frac{a-1}{a+b-2}$:
> $$\theta_{MAP}=\frac{h+\alpha_h-1}{N+\alpha-2}$$
> Con prior uniforme ($\alpha_h=\alpha_t=1$) il MAP coincide con ML, mentre la media Bayesiana no ($5/9$ contro $4/7$).

## Autoverifica
> [!question]- Ricava la stima ML del parametro di una Bernoulli.
> $\ln p(D\mid\theta)=h\ln\theta+t\ln(1-\theta)$; derivata $\frac h\theta-\frac t{1-\theta}=0$ → $\theta=\frac{h}{h+t}$.

> [!question]- Con prior Beta$(\alpha_h,\alpha_t)$, qual è la posterior? E la probabilità che il prossimo lancio sia testa?
> Posterior Beta$(h+\alpha_h,\ t+\alpha_t)$. Predizione $=E[\theta\mid D]=\frac{h+\alpha_h}{N+\alpha}$.

> [!question]- Cos'è l'equivalent sample size? Cosa succede se tende a 0?
> $\alpha=\alpha_h+\alpha_t$, il numero di esperimenti immaginari che rappresenta il prior. Con $\alpha\to0$ si ritorna alla stima ML.

> [!question]- Esercizio: 10 lanci, 7 teste. Calcola ML e Bayes con $\alpha_h=\alpha_t=2$.
> ML $=0.7$. Bayes $=\frac{7+2}{10+4}=\frac{9}{14}\approx0.643$.
