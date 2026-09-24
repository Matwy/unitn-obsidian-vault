---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 08 – Expectation-Maximization (EM) Algorithm
Slide: [[Machine Learning-Chapter-2.pdf#page=67|slide 67]] → [[Machine Learning-Chapter-2.pdf#page=77|slide 77]] · [[00 Indice Chapter 2|↑ Indice]]

## Stima con dati incompleti ([[Machine Learning-Chapter-2.pdf#page=67|slide 67]])
- Finora il modello dipendeva solo da **variabili osservabili**.
- In alcuni casi reali il modello dipende da **variabili latenti non osservate**.
- Per i **problemi con dati incompleti** si usa di solito l'approccio **parametrico**.
- Una soluzione è l'**Expectation-Maximization (EM) algorithm**.

## Esempio tipico: mixture di Gaussiane ([[Machine Learning-Chapter-2.pdf#page=68|slide 68–69]])
$N$ osservazioni iid $\mathbf{x}_i$ in uno spazio n-dimensionale, estratte da una **mixture di $M$ modi Gaussiani**:
$$
p(\mathbf{x}) = \sum_{i=1}^M P_i\,p(\mathbf{x}\mid\mathbf{m}_i,\Sigma_i)
$$
- $P_i$: probabilità a priori della componente $i$ (con $\sum_i P_i = 1$)
- $\mathbf{m}_i$, $\Sigma_i$: media e covarianza della componente $i$
- Parametri da stimare: $\theta = [P_1,\dots,P_M;\;\mathbf{m}_1,\dots,\mathbf{m}_M;\;\Sigma_1,\dots,\Sigma_M]$

**Obiettivo**: stimare la distribuzione di ogni modo Gaussiano.

**Perché i dati sono "incompleti"**
- abbiamo solo le osservazioni della **$p(\mathbf{x})$ complessiva**, non quelle dei singoli modi;
- **non sappiamo a quale modo appartiene ogni campione** (quali campioni usare per stimare ciascun modo?);
- sappiamo solo che c'è una relazione **di tipo somma** tra i modi (nascosti).

![[08 EM - mixture e dati incompleti.svg]]

> In alto ① c'è il processo che genera i dati: ogni campione nasce da **un** modo, e il colore è la sua etichetta $y$. Noi però vediamo solo il pannello in basso ②: punti **grigi**, senza etichetta. Nelle zone dove i modi si sovrappongono non si può dire da quale Gaussiana venga un punto. Anche vicino a una media si può dirlo solo **con una certa probabilità**, mai con certezza. Le etichette $Y$ sono i **missing data**: $X$ è l'incomplete dataset, $Z=(X,Y)$ il complete dataset.

> [!tip] Il circolo vizioso
> Se sapessi a quale componente appartiene ogni punto, stimerei ogni Gaussiana con ML ([[04 Modelli statistici e modello Gaussiano#Stima ML dei parametri della Gaussiana (slide 31)|slide 31]]). Se conoscessi le Gaussiane, saprei assegnare i punti. EM risolve alternando i due passi.

## Formulazione del problema ([[Machine Learning-Chapter-2.pdf#page=70|slide 70–71]])
ML classico:
$$
\theta^* = \arg\max_\theta\, l(\theta\mid X), \qquad l(\theta\mid X) = p(X\mid\theta) = \prod_{i=1}^N p(\mathbf{x}_i\mid\theta)
$$
A seconda della forma di $p(X\mid\theta)$ il problema può essere facile o difficile; spesso **non c'è soluzione analitica**. EM è una delle tecniche per questi casi.

**Ipotesi**
- $X$ è **osservato** → **incomplete dataset**.
- Esiste un **complete dataset** $Z = (X, Y)$, dove $Y$ sono i **missing data**.
- Densità congiunta:
$$
p(Z\mid\theta) = p(X,Y\mid\theta) = p(Y\mid X,\theta)\cdot p(X\mid\theta)
$$
- **Complete-data likelihood**: $l(\theta\mid Z) = p(Z\mid\theta) = p(X,Y\mid\theta)$
- **Incomplete-data likelihood**: $l(\theta\mid X) = p(X\mid\theta)$

## L'algoritmo ([[Machine Learning-Chapter-2.pdf#page=72|slide 72–73]])
EM calcola il **valore atteso di $\log p(X,Y\mid\theta)$**
- rispetto a $Y$,
- dati $X$ e una **stima corrente** $\theta^{(k)}$.

Si definisce la **conditional expectation**:
$$
Q(\theta,\theta^{(k)}) = E\left\{\log p(X,Y\mid\theta)\;\middle|\;X,\theta^{(k)}\right\} = \int \log p(X,\mathbf{y}\mid\theta)\;p(\mathbf{y}\mid X,\theta^{(k)})\,d\mathbf{y}
$$

> [!important] I due passi
> **E-step**: $\;Q(\theta,\theta^{(k)}) = E\left\{\log p(X,Y\mid\theta)\mid X,\theta^{(k)}\right\}$
> → calcola l'aspettativa della likelihood **includendo le variabili latenti come se fossero osservate**.
>
> **M-step**: $\;\theta^{(k+1)} = \arg\max_\theta Q(\theta,\theta^{(k)})$
> → calcola le stime ML dei parametri **massimizzando l'aspettativa** trovata nell'E-step.
>
> I parametri dell'M-step servono per un nuovo E-step, e **il processo si ripete** fino a convergenza.

## Convergenza ([[Machine Learning-Chapter-2.pdf#page=74|slide 74–75]])
- La sequenza $\{\theta^{[k]}\}$ **fa crescere a ogni iterazione** la log-likelihood:
$$
l(\theta^{(i+1)}) \ge l(\theta^{(i)})
$$
- **Non** è garantito che converga al **massimo globale** di $L(\theta)$ (cioè alla stima ML di $\theta$).
- Può soffrire di **massimi locali** e **punti di sella**. Il risultato dipende dall'inizializzazione.
- Nonostante questo, si è dimostrato **molto efficace** per stimare i parametri delle mixture.

## EM per mixture di Gaussiane ([[Machine Learning-Chapter-2.pdf#page=76|slide 76]])

$\sum \frac{P(mode1|x_{1})}{N}$ da sta roba il prof arriva a quella sotto
assumiamo che i sample appartengando a tutte le mode usando la posterior probability
Conviene definire la **responsibility** (probabilità a posteriori che $\mathbf{x}_j$ appartenga al modo $i$):
$$
\gamma_{ij}^{[k]} = \frac{P_i^{[k]}\,p(\mathbf{x}_j\mid\mathbf{m}_i^{[k]},\Sigma_i^{[k]})}{p(\mathbf{x}_j\mid\theta^{[k]})}, \qquad p(\mathbf{x}_j\mid\theta^{[k]}) = \sum_{l=1}^M P_l^{[k]}\,p(\mathbf{x}_j\mid\mathbf{m}_l^{[k]},\Sigma_l^{[k]})
$$
Così le equazioni delle slide diventano:

$$
P_i^{[k+1]} = \frac{1}{N}\sum_{j=1}^N\gamma_{ij}^{[k]}
$$
$$
\mathbf{m}_i^{[k+1]} = \frac{\sum_{j=1}^N\gamma_{ij}^{[k]}\,\mathbf{x}_j}{\sum_{j=1}^N\gamma_{ij}^{[k]}}
$$
$$
\Sigma_i^{[k+1]} = \frac{\sum_{j=1}^N\gamma_{ij}^{[k]}\,(\mathbf{x}_j-\mathbf{m}_i^{[k+1]})(\mathbf{x}_j-\mathbf{m}_i^{[k+1]})^t}{\sum_{j=1}^N\gamma_{ij}^{[k]}}
$$

> [!note] Nota sulla slide 76
> Nella formula di $\Sigma_i^{[k+1]}$ la slide scrive $p(\mathbf{x}_j\mid\mathbf{m}_i^{[k+1]},\Sigma_i^{[k]})$ nel peso. Nella formulazione standard le responsibility sono tutte calcolate con $\theta^{[k]}$ (E-step); la media aggiornata $\mathbf{m}_i^{[k+1]}$ compare solo nel termine $(\mathbf{x}_j-\mathbf{m}_i^{[k+1]})(\cdot)^t$. Verifica con il docente quale versione vuole.

> [!tip] Interpretazione
> Sono le formule ML della Gaussiana ([[04 Modelli statistici e modello Gaussiano#Stima ML dei parametri della Gaussiana (slide 31)|slide 31]]) in versione **pesata**: ogni punto contribuisce a ogni modo con peso $\gamma_{ij}$ ("assegnazione soft").
> - $P_i$ = frazione media di responsabilità del modo $i$
> - $\mathbf{m}_i$ = media pesata dei punti
> - $\Sigma_i$ = covarianza pesata

### Pseudocodice
```
inizializza P_i, m_i, Σ_i  (es. random o con k-means)
ripeti fino a convergenza (Δ log-likelihood < soglia):
    # E-step
    per ogni j, i:  γ_ij = P_i N(x_j | m_i, Σ_i) / Σ_l P_l N(x_j | m_l, Σ_l)
    # M-step
    per ogni i:
        N_i = Σ_j γ_ij
        P_i = N_i / N
        m_i = Σ_j γ_ij x_j / N_i
        Σ_i = Σ_j γ_ij (x_j - m_i)(x_j - m_i)^t / N_i
```

## Esempio ([[Machine Learning-Chapter-2.pdf#page=77|slide 77]])
Quattro punti 2-D, uno dei quali **manca della componente $x_1$** (conosciamo solo $x_2 = 4$, linea rossa orizzontale). EM stima una Gaussiana: partendo dalla stima iniziale (ellisse 0), le iterazioni 1, 2, 3 spostano e deformano l'ellisse fino a convergere. È un caso di **dato mancante** vero e proprio (non di mixture).

## Autoverifica
> [!question]- Perché la stima di una mixture di Gaussiane è un problema a dati incompleti?
> Non si sa a quale componente appartiene ogni campione (variabile latente); si osserva solo la somma.

> [!question]- Scrivi E-step e M-step.
> E: $Q(\theta,\theta^{(k)}) = E\{\log p(X,Y\mid\theta)\mid X,\theta^{(k)}\}$. M: $\theta^{(k+1)} = \arg\max_\theta Q$.

> [!question]- EM converge? A cosa?
> La log-likelihood non decresce mai; converge a un massimo **locale** (o punto di sella), non necessariamente globale.

> [!question]- Scrivi le formule di aggiornamento per le mixture di Gaussiane.
> Vedi sopra: responsibility, poi $P_i$, $\mathbf{m}_i$, $\Sigma_i$ come medie pesate.

> [!question]- Complete vs incomplete likelihood?
> Complete: $p(X,Y\mid\theta)$ (osservati + mancanti); incomplete: $p(X\mid\theta)$ (solo osservati), quella che vorremmo massimizzare.
