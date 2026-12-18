---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Parzen Windows Estimation
Slide: [[Machine Learning-Chapter-2.pdf#page=51|slide 51]] → [[Machine Learning-Chapter-2.pdf#page=66|slide 66]] · [[00 Indice Chapter 2|↑ Indice]]

## Ipotesi ([[Machine Learning-Chapter-2.pdf#page=51|slide 51]])
- Assumiamo (temporaneamente) che $R$ sia un **ipercubo n-dimensionale**.
- $h$ = lunghezza del lato, centrato in $\mathbf{x}^*$ ⇒ volume $V = h^n$.

## Window function
Per avere un'espressione analitica di $K$ definiamo la **window function**:
$$
\gamma(\mathbf{x}) = \begin{cases}1 & \text{se } \mathbf{x} \text{ appartiene all'ipercubo (unitario, centrato nell'origine)}\\ 0 & \text{altrimenti}\end{cases}
$$
Il campione $\mathbf{x}_k$ sta in $R$ (centro $\mathbf{x}^*$, lato $h$) se $\gamma\left(\frac{\mathbf{x}_k-\mathbf{x}^*}{h}\right)=1$, altrimenti vale 0.

## Dalla conta alla stima ([[Machine Learning-Chapter-2.pdf#page=52|slide 52]])
Numero di campioni nell'ipercubo:
$$
K = \sum_{k=1}^N\gamma\left(\frac{\mathbf{x}_k-\mathbf{x}^*}{h}\right)
$$
Sostituendo in $\hat p = K/(NV)$:
$$
\hat p(\mathbf{x}^*) = \frac{K}{NV} = \frac{1}{N}\sum_{k=1}^N\frac{1}{h^n}\gamma\left(\frac{\mathbf{x}^*-\mathbf{x}_k}{h}\right)
$$
- È una **somma di contributi** da funzioni rettangolari, uno per ogni campione di training.
- Equivale a una **semplice conta** dei campioni nell'ipercubo.
- Suggerisce un approccio **più generale**: invece dell'ipercubo, permettiamo una **classe più ampia di window function**.
- praticamente sono tante window function centrate per ogni punto e sommandole otteniamo la densità

![[07 Parzen Windows - finestre 1D.svg]]

> Ogni campione $x_k$ "accende" una finestra di larghezza $h$ centrata su di sé, alta $\frac{1}{Nh}$ (area $\frac1N$). La stima $\hat p(x)$ è la somma delle finestre: nel punto $x^*$ vale $\frac{K}{Nh}$, dove $K$ è il numero di finestre che coprono $x^*$, cioè i campioni con $|x^*-x_k|\le h/2$.

- poi interpolando otteniamo una densità accettabile: con il rettangolo la stima è **a gradini**, con salti sui bordi delle finestre. Se usiamo una window "morbida", i contributi dei campioni si raccordano in modo continuo e la densità diventa liscia (vedi sotto).
## Forma generale ([[Machine Learning-Chapter-2.pdf#page=53|slide 53]])
$$
\hat p(\mathbf{x}) = \frac{1}{N}\sum_{k=1}^N\frac{1}{V(h)}\gamma\left(\frac{\mathbf{x}-\mathbf{x}_k}{h}\right)
$$
- La stima è una **media di funzioni** di $\mathbf{x}$ e dei campioni: la window fa **interpolazione**, ogni campione contribuisce in base alla sua distanza da $\mathbf{x}$.
- $\gamma(\cdot)$ si chiama **Parzen window** o **kernel**; $h$ è la **larghezza della finestra** (kernel width).

![[07 Parzen Windows - interpolazione gaussiana.svg]]

> Con un kernel gaussiano $\gamma(\cdot)$ non vale più solo 0 o 1: ogni campione contribuisce con un **peso che decresce con la distanza** da $x$. I campioni vicini pesano molto, quelli lontani (qui $x_4$) quasi niente. La somma riempie in modo continuo lo spazio tra i campioni: è questo che si intende per **interpolazione**. Il tratteggio grigio è la stima a finestre rettangolari di prima, per confronto.

## Condizioni sul kernel ([[Machine Learning-Chapter-2.pdf#page=53|slide 53–54]])
Vogliamo che $\hat p$ sia una **densità legittima**: **non negativa** e con **integrale 1**. Basta che lo sia il kernel:
$$
\gamma(\mathbf{x})\ge 0\quad\forall\mathbf{x}\in\mathbb{R}^n, \qquad \int_{\mathbb{R}^n}\gamma(\mathbf{x})\,d\mathbf{x} = 1
$$
mantenendo $V = h^n$.

Condizioni aggiuntive per una "buona" stima:
- $\gamma(\cdot)$ ha **massimo nell'origine**;
- $\gamma(\cdot)$ è **continua**;
- $\gamma(\mathbf{x})\to 0$ per $\mathbf{x}\to\infty$.

## Effetto della larghezza h ([[Machine Learning-Chapter-2.pdf#page=55|slide 55–57]])
Definendo
$$
\delta(\mathbf{x}) = \frac{1}{V(h)}\gamma\left(\frac{\mathbf{x}}{h}\right) \qquad\Rightarrow\qquad \hat p(\mathbf{x}) = \frac{1}{N}\sum_{k=1}^N\delta(\mathbf{x}-\mathbf{x}_k)
$$
- $h$ **grande**: $\delta$ larga e bassa → stima **molto liscia**, sfocata (perde dettagli) → *over-smoothing*.
- $h$ **piccolo**: $\delta$ stretta e alta → stima = somma di **picchi** sui campioni, molto rumorosa.
- Slide 56–57: kernel Gaussiani 2-D e stime da 5 campioni con $h = 1, 0.5, 0.2$.

> [!tip] Da ricordare
> $\delta$ ha sempre area 1: al diminuire di $h$ diventa più stretta **e più alta**. Per $h\to 0$ tende a una delta di Dirac.

## Esempi di kernel ([[Machine Learning-Chapter-2.pdf#page=58|slide 58–59]])

| Kernel | $\gamma(x)$ |
|---|---|
| **Rettangolare** | $\Pi(x)$ (vale 1 in $[-\frac12,\frac12]$) |
| **Triangolare** | $\Lambda(x)$ (triangolo su $[-1,1]$, picco 1) |
| **Gaussiano** | $\frac{1}{\sqrt{2\pi}}\exp\left(-\frac{x^2}{2}\right)$ |
| **Esponenziale** | $\frac12\exp(-\lvert x\rvert)$ |
| **Cauchy** | $\frac{1}{\pi}\cdot\frac{1}{1+x^2}$ |
| **sinc²** | $\frac{1}{2\pi}\left(\frac{\sin(x/2)}{x/2}\right)^2$ |

## Proprietà ([[Machine Learning-Chapter-2.pdf#page=60|slide 60–61]])

### Bias
**L'idea del prof.** Pensiamo allo stimatore di Parzen come a una **scatola nera**: in ingresso gli diamo gli $N$ campioni, in uscita ci restituisce una densità $\hat p(\mathbf{x})$.
- I campioni sono **casuali**: con un altro dataset estratto dalla stessa $p$ otterremmo un'altra $\hat p$. Quindi $\hat p(\mathbf{x})$ è una **variabile aleatoria** (per ogni $\mathbf{x}$ fissato).
- L'**errore** in un punto è
$$
\varepsilon(\mathbf{x}) = \hat p(\mathbf{x}) - p(\mathbf{x})
$$
- La domanda è: **in media l'errore è nullo?** Cioè $E\{\varepsilon(\mathbf{x})\} = 0$, ovvero $E\{\hat p(\mathbf{x})\} = p(\mathbf{x})$? Se sì, lo stimatore è **unbiased**. Il **bias** è $E\{\hat p(\mathbf{x})\} - p(\mathbf{x})$.

**Calcolo.** Con $\delta(\mathbf{x}) = \frac{1}{h^n}\gamma\left(\frac{\mathbf{x}}{h}\right)$, cioè il kernel già scalato, si ha $\hat p(\mathbf{x}) = \frac1N\sum_k \delta(\mathbf{x}-\mathbf{x}_k)$. I campioni sono iid da $p$, quindi tutti i termini hanno la stessa media:
$$
E\{\hat p(\mathbf{x})\} = \frac1N\sum_{k=1}^N E\{\delta(\mathbf{x}-\mathbf{x}_k)\} = E\{\delta(\mathbf{x}-\mathbf{y})\}\Big|_{\mathbf{y}\sim p} = \int \delta(\mathbf{x}-\mathbf{y})\,p(\mathbf{y})\,d\mathbf{y}
$$
L'ultimo integrale è per definizione una **convoluzione**:
$$
E\{\hat p(\mathbf{x})\} = p(\mathbf{x}) * \frac{1}{h^n}\gamma\left(\frac{\mathbf{x}}{h}\right) \;\neq\; p(\mathbf{x})
$$
Quindi otteniamo **la vera $p$ "passata attraverso" il kernel**, non $p$ stessa: lo stimatore è **biased**.

**Cosa vuol dire "sfocata" (blurred).** L'integrale dice che in ogni punto $\mathbf{x}$ si prende una **media pesata dei valori di $p$ attorno a $\mathbf{x}$**, con pesi dati dal kernel, largo $h$. Con il kernel rettangolare in 1D è semplicemente la media di $p$ sull'intervallo $[x-\frac h2, x+\frac h2]$. Una media locale abbassa i **picchi**, perché li mescola con i valori più bassi vicini, e alza le **valli**. Più $h$ è grande, più la media è larga e più la stima media è sfocata.

![[07 Parzen Windows - bias.svg]]

> [!note] Il bias non dipende da N
> $E\{\hat p\}$ dipende solo da $p$ e da $h$, non dal numero di campioni. Aumentare $N$ con $h$ fisso **non** toglie il bias: serve far tendere $h \to 0$. È quello che dice il punto sotto.

La stima di Parzen è quindi **biased**, ma **asintoticamente unbiased** se $h_N\to 0$ per $N\to+\infty$:
$$
\lim_{N\to+\infty}\frac{1}{h_N^n}\gamma\left(\frac{\mathbf{x}}{h_N}\right) = \delta(\mathbf{x}) \;\Rightarrow\; \lim_{N\to+\infty}E\{\hat p(\mathbf{x})\} = p(\mathbf{x})
$$
(convolvere con la delta di Dirac restituisce la funzione stessa)

### Varianza
Il bias ci dice se la stima è giusta **in media**. La varianza ci dice **quanto cambia la stima da un dataset all'altro**, cioè quanto è "ballerina" attorno alla sua media $\bar{\hat p}(\mathbf{x}) = E\{\hat p(\mathbf{x})\}$.

La stima è una somma di funzioni di variabili **indipendenti**, quindi (slide 61):
$$
\text{Var}\{\hat p(\mathbf{x})\} = E\{(\hat p(\mathbf{x}) - \bar{\hat p}(\mathbf{x}))^2\} \le \frac{\sup(\gamma(\cdot))\,\bar{\hat p}(\mathbf{x})}{N h_N^n}
$$
- $\sup(\gamma(\cdot))$ è il **valore massimo del kernel**, quindi è solo una **costante** che dipende dal kernel scelto. Per esempio vale 1 per il rettangolo e $\frac{1}{\sqrt{2\pi}}$ per la gaussiana. Non dipende né da $N$ né da $h$.
- $\bar{\hat p}(\mathbf{x})$ è la stima media, ed è limitata.
- Quindi ciò che conta è il denominatore: **la varianza va a 0 se $N h_N^n \to \infty$**.

> [!info]- Da dove viene la disuguaglianza (facoltativo)
> Con $\delta(\mathbf{x}) = \frac{1}{h^n}\gamma\left(\frac{\mathbf{x}}{h}\right)$, i termini $\delta(\mathbf{x}-\mathbf{x}_k)$ sono iid. La varianza della media di $N$ termini iid è $\frac1N$ la varianza di un termine:
> $$\text{Var}\{\hat p\} = \frac1N\text{Var}\{\delta(\mathbf{x}-\mathbf{y})\} \le \frac1N E\{\delta(\mathbf{x}-\mathbf{y})^2\} = \frac1N\int \delta(\mathbf{x}-\mathbf{y})\cdot\delta(\mathbf{x}-\mathbf{y})\,p(\mathbf{y})\,d\mathbf{y}$$
> Uno dei due $\delta$ si maggiora con il suo massimo, $\sup\delta = \frac{\sup\gamma}{h^n}$, e quello che resta, $\int\delta(\mathbf{x}-\mathbf{y})p(\mathbf{y})d\mathbf{y}$, è proprio $\bar{\hat p}(\mathbf{x})$ (vedi il bias). Si ottiene così $\frac{\sup\gamma\;\bar{\hat p}}{N h^n}$.

**Perché bias e varianza sono in contrapposizione.** Tutto dipende da $h$:
- **Bias**: per toglierlo serve $h$ **piccolo**, così il kernel sfoca poco.
- **Varianza**: $h^n$ è al **denominatore**, quindi con $h$ piccolo il limite superiore **esplode**.

Intuitivamente, $N h^n$ è circa il **numero di campioni che cadono nella finestra** (più precisamente $\approx N\,p(\mathbf{x})\,h^n$). Con una finestra minuscola ci cadono pochissimi campioni, a volte 1 e a volte 0, quindi la stima cambia moltissimo da un dataset all'altro: sono i "picchi" della stima con $h$ piccolo. Con una finestra larga ci cadono tanti campioni e la stima è stabile, però sfocata.

| $h$ | bias | varianza | stima |
|---|---|---|---|
| grande | alto (sfocata) | bassa | liscia, perde dettagli |
| piccolo | basso | alta | piena di picchi, rumorosa |

Con $N$ fisso non si possono avere entrambi bassi. **Aumentando $N$** invece sì: si fa rimpicciolire $h$ (bias → 0), ma **più lentamente di quanto cresca $N$**, così nella finestra continuano a cadere sempre più campioni (varianza → 0). Sono esattamente le due condizioni di consistenza qui sotto.

### Consistenza
La stima di Parzen è **consistente** se:
$$
\lim_{N\to+\infty}h_N = 0, \qquad \lim_{N\to+\infty}N h_N^n = +\infty
$$
Esempio: $h_N = \dfrac{1}{\sqrt[2n]{N}}$ (allora $Nh_N^n = \sqrt N\to\infty$).

> [!important] Il trade-off bias–varianza
> - $h_N\to 0$ annulla il **bias** (meno sfocatura).
> - $Nh_N^n\to\infty$ annulla la **varianza** (il volume si restringe più lentamente di quanto crescano i campioni, quindi ogni finestra contiene sempre più punti).
> È lo stesso schema del K-NN: $K_N\to\infty$ e $K_N/N\to 0$.

## Esempi ([[Machine Learning-Chapter-2.pdf#page=62|slide 62–64]])
- **Normale 1-D** (slide 62) con $h_N = h_1/\sqrt N$, $h_1 = 1, 0.5, 0.1$ e $N = 1, 10, 100, \infty$: con $h_1$ piccolo e pochi campioni la stima è rumorosa; per $N\to\infty$ tutte convergono.
- **Bimodale 1-D** (slide 63): stesso comportamento.
- **Normale 2-D** (slide 64): con $h$ piccolo compaiono molti picchi.

## Kernel Gaussiano (metodo di Specht) ([[Machine Learning-Chapter-2.pdf#page=65|slide 65–66]])
Kernel **Gaussiano a simmetria sferica**:
$$
\hat p(\mathbf{x}) = \frac{1}{N}\sum_{k=1}^N\frac{1}{(2\pi\sigma^2)^{n/2}}\exp\left(-\frac{\lVert\mathbf{x}-\mathbf{x}_k\rVert^2}{2\sigma^2}\right)
$$
- La **deviazione standard $\sigma$** è il parametro di smoothing: va scelta con cura per evitare **over-fitting** ($\sigma$ piccolo) e **under-fitting** ($\sigma$ grande).
- Poiché $\sigma$ è la **stessa su tutte le feature**, bisogna **normalizzare** le feature prima della stima.
- **Versione adattiva**: un $\sigma_k$ per ogni campione $\mathbf{x}_k$, per esempio la distanza euclidea media dai suoi $L$ vicini più prossimi $\mathbf{y}_1,\dots,\mathbf{y}_L$:
$$
\sigma_k = \frac{1}{L}\sum_{l=1}^L\lVert\mathbf{x}_k-\mathbf{y}_l\rVert
$$
  (zone dense → kernel stretti; zone sparse → kernel larghi)
- Il metodo di Specht si implementa con le **Probabilistic Neural Networks (PNN)**.

![[07 Parzen Windows - kernel sferico.svg]]

> **Simmetria sferica** vuol dire che il kernel dipende da $\mathbf{x}$ **solo attraverso la distanza** $\lVert\mathbf{x}-\mathbf{x}_k\rVert$: tutti i punti alla stessa distanza da $\mathbf{x}_k$ ricevono lo stesso peso, qualunque sia la direzione. In 2D ogni campione è quindi una "collina" con curve di livello **circolari** (in nD, ipersfere) ①.
> Il raggio del cerchio è lo stesso $\sigma$ su tutti gli assi. Se le feature hanno scale diverse ②, lo stesso $\sigma$ è enorme su una e minuscolo sull'altra, e la collina si schiaccia. Normalizzando ③ il cerchio torna a coprire la stessa porzione su ogni asse.
> Nella versione adattiva ④ il raggio cambia da campione a campione: stretto dove i dati sono densi, largo dove sono radi.

## Autoverifica
> [!question]- Ricava la stima di Parzen partendo dall'ipercubo.
> $V=h^n$, $K=\sum_k\gamma((\mathbf{x}_k-\mathbf{x}^*)/h)$, quindi $\hat p = K/(NV) = \frac1N\sum_k\frac{1}{h^n}\gamma(\cdot)$.

> [!question]- Che condizioni deve rispettare il kernel?
> $\gamma\ge0$, integrale 1 (così $\hat p$ è una pdf); e per una buona stima: massimo nell'origine, continuo, tende a 0 all'infinito.

> [!question]- Effetto di h?
> h grande → stima liscia ma sfocata (bias alto); h piccolo → stima con picchi (varianza alta).

> [!question]- Perché la stima di Parzen è biased? Quando è consistente?
> La sua media è la convoluzione di $p$ con il kernel (versione sfocata). Consistente se $h_N\to0$ e $Nh_N^n\to\infty$.

> [!question]- Perché bisogna normalizzare le feature con il kernel Gaussiano sferico?
> Perché usa lo stesso $\sigma$ in tutte le direzioni: feature su scale diverse verrebbero trattate in modo squilibrato.
