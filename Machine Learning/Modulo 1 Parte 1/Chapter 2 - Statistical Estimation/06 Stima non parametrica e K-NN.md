---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – Stima non parametrica e K-NN
Slide: [[Machine Learning-Chapter-2.pdf#page=41|slide 41]] → [[Machine Learning-Chapter-2.pdf#page=50|slide 50]] · [[00 Indice Chapter 2|↑ Indice]]

## Quando serve ([[Machine Learning-Chapter-2.pdf#page=41|slide 41–42]])
La stima non parametrica è necessaria quando:
- **non c'è conoscenza a priori sulla forma funzionale** della pdf del fenomeno;
- i modelli parametrici **non approssimano bene** la pdf.

I metodi non parametrici si applicano **direttamente sui campioni** di training. Si vedono due metodi:
- **K-nearest neighbor (K-NN)**
- **Parzen windows** → [[07 Parzen Windows]]

## Concetti base ([[Machine Learning-Chapter-2.pdf#page=43|slide 43]])
Sia $\mathbf{x}^*$ un campione e $R$ una regione dello spazio delle feature con $\mathbf{x}^*\in R$.

Se $p(\mathbf{x})$ è **continua** e $R$ è **abbastanza piccola** da far variare poco $p$ al suo interno:
$$
P_R = P\{\mathbf{x}\in R\} = \int_R p(\mathbf{x})\,d\mathbf{x} \approx p(\mathbf{x}^*)\,V
$$
con $V$ = **volume di $R$**.

Sia $K$ il numero di campioni di training (su $N$) che cadono in $R$. Una stima **consistente** di $P_R$ è la **frequenza relativa**:
$$
\hat P_R = \frac{K}{N}, \qquad \lim_{N\to+\infty}P\{\lvert\hat P_R - P_R\rvert<\delta\} = 1 \quad\forall\,\delta>0
$$
(**legge dei grandi numeri**)

## La formula fondamentale ([[Machine Learning-Chapter-2.pdf#page=44|slide 44]])
> [!important] Stima non parametrica della pdf
> $$
> \hat p(\mathbf{x}^*) = \frac{\hat P_R}{V} = \frac{K}{NV}
> $$

**Il compromesso sulla dimensione di $R$**
- $R$ **abbastanza grande** da contenere abbastanza campioni per applicare la legge dei grandi numeri;
- $R$ **abbastanza piccola** da limitare la variabilità di $p(\mathbf{x})$ al suo interno.

## Due metodi, a seconda di cosa si fissa ([[Machine Learning-Chapter-2.pdf#page=45|slide 45–46]])

| Metodo | Fissato | Calcolato dai dati |
|---|---|---|
| **K-NN** | $K$ | il volume $V$ necessario a contenere $K$ campioni |
| **Parzen** | $R$ (e quindi $V$) | $K$ = campioni che cadono in $R$ |

- Entrambi **convergono**, ma è difficile dire qualcosa di significativo sul loro comportamento con **campioni finiti**.
- Slide 46: illustrazione con $N = 1, 4, 9, 16, 100$. Parzen con $V = 1/\sqrt N$ (il cerchio si restringe comunque); K-NN con $K=\sqrt N$ (il cerchio si adatta per contenere $\sqrt N$ punti).

## K-NN Estimation ([[Machine Learning-Chapter-2.pdf#page=47|slide 47]])
**Ipotesi**
- $K$ fissato **a priori**.
- Si sceglie a priori la **forma** della cella centrata su $\mathbf{x}^*$ (es. ipersfera).

**Metodo**
- Si **espande la cella** attorno a $\mathbf{x}^*$ finché contiene **$K$ campioni** di training.
- Sia $V_K(\mathbf{x}^*)$ il volume ottenuto. Allora:
$$
\hat p(\mathbf{x}^*) = \frac{K}{N\,V_K(\mathbf{x}^*)}
$$

**Consistenza**: se $K$ è scelto come funzione di $N$, condizione **necessaria e sufficiente** per una stima consistente in tutti i punti dove $p$ è continua:
$$
\lim_{N\to+\infty}K_N = +\infty, \qquad \lim_{N\to+\infty}\frac{K_N}{N} = 0
$$
Esempio: $K(N) = \sqrt N$.

> [!tip] Perché queste due condizioni
> - $K_N\to\infty$: servono sempre più campioni nella cella perché $K/N$ sia una buona stima di $P_R$ (legge dei grandi numeri).
> - $K_N/N\to 0$: la cella deve contenere una frazione sempre più piccola dei dati, quindi il volume si restringe e l'approssimazione $P_R\approx p(\mathbf{x}^*)V$ diventa esatta.

## Esempi ([[Machine Learning-Chapter-2.pdf#page=48|slide 48–50]])
- **1-D, K=3 e K=5** (slide 48): la stima ha **picchi e discontinuità nelle pendenze**, che in genere **non** cadono sui campioni stessi. $K$ più grande → stima più liscia.
- **2-D, K=5** (slide 49): superficie irregolare, piena di picchi.
- **Due densità 1-D** (Gaussiana e bimodale, slide 50) con $N = 1, 16, 256, \infty$: con pochi campioni la stima è molto rumorosa; per $N\to\infty$ converge alla vera densità.

> [!warning] Limiti del K-NN come stimatore di densità
> - La stima **non è una vera pdf**: le code decadono come $1/\lvert x\rvert$ e l'integrale diverge.
> - È **discontinua nella derivata** e piena di picchi.

## Autoverifica
> [!question]- Ricava la formula $\hat p = K/(NV)$.
> $P_R=\int_R p \approx p(\mathbf{x}^*)V$ (R piccola, p continua); $\hat P_R = K/N$ (frequenza relativa) ⇒ $\hat p(\mathbf{x}^*) = K/(NV)$.

> [!question]- Che compromesso c'è nella scelta di R?
> Grande per avere abbastanza campioni (stima stabile), piccola perché $p$ sia circa costante in $R$ (stima non sfocata).

> [!question]- Differenza tra K-NN e Parzen?
> K-NN fissa $K$ e calcola $V$; Parzen fissa $V$ e conta $K$.

> [!question]- Condizioni di consistenza per il K-NN?
> $K_N\to\infty$ e $K_N/N\to 0$ (es. $K=\sqrt N$).
