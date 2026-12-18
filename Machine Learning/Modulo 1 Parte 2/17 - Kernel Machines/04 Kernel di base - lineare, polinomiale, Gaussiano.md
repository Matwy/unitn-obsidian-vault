---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Kernel di base: lineare, polinomiale, Gaussiano
Slide: [[17_kernel_machines.pdf#page=15|15]]–[[17_kernel_machines.pdf#page=16|16]] · Indice: [[00 Indice Kernel Machines]] · Prima: [[03 Kernel validi - Gram e positive definiteness]] · Dopo: [[05 Kernel su dati strutturati - stringhe e grafi]]

> [!abstract] In breve
> I tre kernel "di serie" su vettori. **Lineare**: nessuna mappa, SVM lineare. **Polinomiale** $(\mathbf x^T\mathbf x'+c)^d$: tutti i monomi fino al grado $d$. **Gaussiano** (RBF) $\exp(-\lVert\mathbf x-\mathbf x'\rVert^2/2\sigma^2)$: spazio delle feature **infinito-dimensionale**, similarità **locale** controllata dalla larghezza $\sigma$. Piccolo $\sigma$ → conta solo il vicinato (rischio overfitting); grande $\sigma$ → quasi costante (rischio underfitting). È un kernel **universale**.

---

## 1. Kernel lineare
([[17_kernel_machines.pdf#page=15|slide 15]])
$$
k(\mathbf x,\mathbf x')=\mathbf x^T\mathbf x'
$$
$\Phi$ è l'identità: si ritrova la SVM lineare della lezione 15. Da usare quando $n$ è già grande (testi, bag of words): spesso i dati sono già quasi separabili e conviene addestrare nel primale (Pegasos, [[09 SVM su larga scala - Pegasos]]).

---

## 2. Kernel polinomiale
([[17_kernel_machines.pdf#page=15|slide 15]])
$$
k_{d,c}(\mathbf x,\mathbf x')=(\mathbf x^T\mathbf x'+c)^d
$$
- $c=0$: omogeneo (solo monomi di grado $d$); $c=1$: il non omogeneo di [[02 Kernel trick e kernel polinomiale#4. Kernel polinomiale non omogeneo|nota 02 §4]].
- **Ruolo di $c$** (non nelle slide): col binomio, $(\mathbf x^T\mathbf x'+c)^d=\sum_{k=0}^d\binom dk c^{d-k}(\mathbf x^T\mathbf x')^k$. Il termine di grado $k$ ha peso $\binom dkc^{d-k}$: **$c$ grande dà più peso ai monomi di grado basso**, $c$ piccolo a quelli di grado alto.
- $d$ alto → frontiere molto flessibili, ma valori del kernel che esplodono o si annullano (per $\lvert\mathbf x^T\mathbf x'+c\rvert$ maggiore o minore di 1): problemi numerici. Conviene normalizzare i dati.

---

## 3. Kernel Gaussiano (RBF)
([[17_kernel_machines.pdf#page=16|slide 16]])
$$
\boxed{\;k_\sigma(\mathbf x,\mathbf x')=\exp\!\Big(-\frac{\lVert\mathbf x-\mathbf x'\rVert^2}{2\sigma^2}\Big)=\exp\!\Big(-\frac{\mathbf x^T\mathbf x-2\mathbf x^T\mathbf x'+\mathbf x'^T\mathbf x'}{2\sigma^2}\Big)\;}
$$
La seconda forma mostra che anche questo si calcola **solo con prodotti scalari** (quindi si può comporre con altri kernel: basta sostituire $\mathbf x^T\mathbf x'$ con $k'(\mathbf x,\mathbf x')$).

Proprietà immediate:
- $k(\mathbf x,\mathbf x)=1$: ogni punto ha norma 1 in $\mathcal H$ (tutti su una sfera);
- $0<k\le1$, vale 1 solo se $\mathbf x=\mathbf x'$, tende a 0 quando i punti si allontanano: è una **similarità locale**;
- dipende solo dalla **distanza** $\lVert\mathbf x-\mathbf x'\rVert$ (kernel *radiale*, da cui RBF = *radial basis function*).

### La larghezza $\sigma$
- Più è **piccola**, più la predizione su un punto **dipende solo dai suoi vicini più prossimi** (slide 16).

Numeri: due punti a distanza 1.

| $\sigma$ | $k$ |
|---|---|
| 0.1 | $e^{-50}\approx2\cdot10^{-22}$ (praticamente estranei) |
| 1 | $e^{-0.5}\approx0.61$ |
| 10 | $e^{-0.005}\approx0.995$ (quasi identici) |

Casi limite (non nelle slide):
- **$\sigma\to0$**: $K\to I$. Ogni esempio è simile solo a se stesso, la SVM **memorizza** il training (si comporta come un 1-NN, ogni punto diventa SV) → **overfitting**. Su un punto lontano da tutti $f(\mathbf x)\approx w_0$.
- **$\sigma\to\infty$**: tutti i $k\to1$, la Gram è quasi tutta di 1, i punti diventano indistinguibili → **underfitting** (al primo ordine $k\approx1-\lVert\mathbf x-\mathbf x'\rVert^2/2\sigma^2$, un modello quasi lineare).

$\sigma$ (insieme a $C$) si sceglie con **cross-validation** ([[07 Errore di generalizzazione e cross-validation]]). Analogia stretta con la larghezza $h$ delle **finestre di Parzen** ([[07 Parzen Windows]], sezione "Effetto della larghezza h"): stesso compromesso bias–varianza.

### Spazio delle feature infinito
(Non nelle slide.) In 1D, con $\sigma=1$:
$$
e^{-(x-x')^2/2}=e^{-x^2/2}\,e^{-x'^2/2}\,e^{xx'}=e^{-x^2/2}\,e^{-x'^2/2}\sum_{k=0}^\infty\frac{(xx')^k}{k!}=\sum_{k=0}^\infty\Phi_k(x)\Phi_k(x')
$$
con $\Phi_k(x)=e^{-x^2/2}\,\dfrac{x^k}{\sqrt{k!}}$. Una componente per **ogni potenza** di $x$: $\mathcal H$ ha dimensione infinita, eppure il kernel costa $O(n)$. Qui il kernel trick non è solo un risparmio: **senza** non si potrebbe proprio fare.

### Kernel universale
È un esempio di **kernel universale**: le funzioni $f(\mathbf x)=\sum_i\beta_ik(\mathbf x_i,\mathbf x)$ possono approssimare uniformemente **qualunque funzione continua** (su un compatto). Due avvertenze (slide 16):
- servono abbastanza **esempi di training** per vederlo in pratica;
- bisogna scegliere bene **$\sigma$**.

Conseguenza (non nelle slide): per punti distinti la Gram Gaussiana è **strettamente** definita positiva, quindi in $\mathcal H$ i punti sono sempre linearmente separabili, **qualunque** siano le etichette. La hard margin trova sempre una soluzione: ecco perché con l'RBF serve la soft margin e un buon $C$.

---

## 4. Esempio - lo XOR con il kernel Gaussiano
(Non nelle slide.) Stessi quattro punti, $\sigma=1$. Distanze al quadrato: 8 tra punti della stessa classe ($\mathbf x_1,\mathbf x_2$ e $\mathbf x_3,\mathbf x_4$), 4 tra punti di classi diverse:
$$
K=\begin{pmatrix}1&e^{-4}&e^{-2}&e^{-2}\\e^{-4}&1&e^{-2}&e^{-2}\\e^{-2}&e^{-2}&1&e^{-4}\\e^{-2}&e^{-2}&e^{-4}&1\end{pmatrix}\approx\begin{pmatrix}1&.018&.135&.135\\.018&1&.135&.135\\.135&.135&1&.018\\.135&.135&.018&1\end{pmatrix}
$$
Per simmetria $\alpha_i=\alpha$ e $w_0=0$. Imponendo che tutti siano sul margine ($y_1f(\mathbf x_1)=1$):
$$
\alpha\,(1+e^{-4}-2e^{-2})=1\ \Rightarrow\ \alpha=\frac{1}{0.748}\approx1.34
$$
(È l'ottimo: $\alpha_i>0$, tutti con $y_if=1$, $\sum\alpha_iy_i=0$ → KKT soddisfatte.)

$$
f(\mathbf x)=1.34\Big[e^{-\frac{\lVert\mathbf x-\mathbf x_1\rVert^2}2}+e^{-\frac{\lVert\mathbf x-\mathbf x_2\rVert^2}2}-e^{-\frac{\lVert\mathbf x-\mathbf x_3\rVert^2}2}-e^{-\frac{\lVert\mathbf x-\mathbf x_4\rVert^2}2}\Big]
$$

| $\mathbf x$ | $f$ (RBF) | $f=x_1x_2$ (polinomiale, nota 02) |
|---|---|---|
| $(1,1)$ | 1.00 | 1 |
| $(0.5,0.5)$ | 0.42 | 0.25 |
| $(2,3)$ | 0.11 | 6 |
| $(10,10)$ | ≈ 0 | 100 |

Stesso segno ovunque, ma **comportamento diverso lontano dai dati**: il polinomiale estrapola con fiducia crescente, l'RBF torna a 0 (= $w_0$, "non so"). È la località del kernel Gaussiano (la stessa cosa, con l'incertezza esplicita, si vede nella GP regression dell'appendice, [[06 Appendice - Gaussian Process regression#6. Esempi numerici|nota 06 §6]]).

> [!question] Autoverifica
> 1. Quanto vale $k_\sigma(\mathbf x,\mathbf x)$? E $\lVert\Phi(\mathbf x)-\Phi(\mathbf x')\rVert^2$? → 1; $2-2k_\sigma(\mathbf x,\mathbf x')$.
> 2. SVM con RBF: training accuracy 100%, test pessimo. Cosa cambi? → aumenti $\sigma$ e/o diminuisci $C$.
> 3. Perché la Gaussiana è un kernel valido? → $f(\mathbf x)\exp(\mathbf x^T\mathbf x'/\sigma^2)f(\mathbf x')$, con $\exp$ di un kernel valido ([[03 Kernel validi - Gram e positive definiteness#Applicazioni|nota 03 §6]]).
