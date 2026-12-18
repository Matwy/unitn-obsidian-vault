---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
  - formulario
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame: Kernel Machines
Indice: [[00 Indice Kernel Machines]] · Slide: [[17_kernel_machines.pdf]]

## Formule
### Feature map e kernel trick
| Cosa | Formula | Nota |
|---|---|---|
| Feature map | $\Phi:\mathcal X\to\mathcal H$, $f(\mathbf x)=\mathbf w^T\Phi(\mathbf x)+w_0$ | [[01 Feature map e SVM non lineari\|01]] |
| Monomi di grado $d$ in $n$ variabili | $\binom{n+d-1}{d}$ (fino a $d$: $\binom{n+d}{d}$) | 01 |
| Kernel | $k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')$ | [[02 Kernel trick e kernel polinomiale\|02]] |
| Duale SVM con kernel | $\max\sum\alpha_i-\frac12\sum\alpha_i\alpha_jy_iy_jk(\mathbf x_i,\mathbf x_j)$, $0\le\alpha_i\le C$, $\sum\alpha_iy_i=0$ | 02 |
| Decisione | $f(\mathbf x)=\sum_i\alpha_iy_ik(\mathbf x_i,\mathbf x)+w_0$ | 02 |
| Bias | $w_0=y_i-\sum_j\alpha_jy_jk(\mathbf x_j,\mathbf x_i)$, SV con $0<\alpha_i<C$ | 02 |
| Polinomiale omog., $d=2$ | $\Phi(\mathbf x)=(x_1^2,\sqrt2x_1x_2,x_2^2)$ | 02 |
| Polinomiale non omog., $d=2$ | $\Phi(\mathbf x)=(1,\sqrt2x_1,\sqrt2x_2,x_1^2,\sqrt2x_1x_2,x_2^2)$ | 02 |

### Validità
| Cosa | Formula | Nota |
|---|---|---|
| Gram | $K_{ij}=k(\mathbf x_i,\mathbf x_j)$ | [[03 Kernel validi - Gram e positive definiteness\|03]] |
| p.d. (= p.s.d.) | $\sum_{ij}c_ic_jK_{ij}\ge0\ \forall\mathbf c$ ⇔ autovalori $\ge0$ ⇔ $K=B^TB$ | 03 |
| Necessità | $\sum c_ic_jK_{ij}=\lVert\sum_ic_i\Phi(\mathbf x_i)\rVert^2\ge0$ | 03 |
| Cauchy–Schwarz | $k(\mathbf x,\mathbf x')^2\le k(\mathbf x,\mathbf x)k(\mathbf x',\mathbf x')$ | 03 |
| Chiusura | $k_1+k_2$, $ak_1$ ($a>0$), $k_1k_2$, $f(\mathbf x)f(\mathbf x')$, $\exp(k_1)$, polinomi a coeff. $\ge0$ | 03 |
| Normalizzazione | $k(\mathbf x,\mathbf x')/\sqrt{k(\mathbf x,\mathbf x)k(\mathbf x',\mathbf x')}$ | 03 |
| Distanza in $\mathcal H$ | $\lVert\Phi(\mathbf x)-\Phi(\mathbf x')\rVert^2=k(\mathbf x,\mathbf x)-2k(\mathbf x,\mathbf x')+k(\mathbf x',\mathbf x')$ | 03 |

### Kernel di base
| Kernel | Formula | Nota |
|---|---|---|
| Lineare | $\mathbf x^T\mathbf x'$ | [[04 Kernel di base - lineare, polinomiale, Gaussiano\|04]] |
| Polinomiale | $(\mathbf x^T\mathbf x'+c)^d=\sum_k\binom dkc^{d-k}(\mathbf x^T\mathbf x')^k$ | 04 |
| Gaussiano | $\exp(-\lVert\mathbf x-\mathbf x'\rVert^2/2\sigma^2)$; $\sigma\downarrow$ locale/overfit, $\sigma\uparrow$ liscio/underfit | 04 |
| Gaussiano 1D, $\Phi$ | $\Phi_k(x)=e^{-x^2/2}x^k/\sqrt{k!}$, $k=0,1,\dots$ ($\sigma=1$) | 04 |

### Kernel su strutture
| Cosa | Formula | Nota |
|---|---|---|
| Delta | $k_\delta(x,x')=\mathbb 1[x=x']$ | [[05 Kernel su dati strutturati - stringhe e grafi\|05]] |
| Spectrum | $k(s,t)=\sum_{u\in\Sigma^k}\Phi_u(s)\Phi_u(t)$, $\Phi_u$ = occorrenze del $k$-gramma $u$ | 05 |
| WL relabel | $l_i(v)=\text{label}\big(l_{i-1}(v)\circ\text{sort}\{l_{i-1}(u):u\in\mathcal N(v)\}\big)$ | 05 |
| WL kernel | $k_{WL}^h(G,G')=\sum_{i=0}^hk(G_i,G'_i)$ | 05 |
| WL subtree | prodotto scalare tra istogrammi delle etichette di tutte le iterazioni | 05 |

### Appendice: GP regression
| Cosa | Formula | Nota |
|---|---|---|
| Prior + rumore | $\mathbf f\sim\mathcal N(\mathbf 0,K)$, $\mathbf y=\mathbf f+\boldsymbol\epsilon$, $\mathbf y\sim\mathcal N(\mathbf 0,K+\sigma_n^2I)$ | [[06 Appendice - Gaussian Process regression\|06]] |
| Congiunta | $(\mathbf y,f_*)\sim\mathcal N\big(\mathbf 0,\begin{psmallmatrix}K+\sigma_n^2I&\mathbf k_*\\\mathbf k_*^T&k_{**}\end{psmallmatrix}\big)$ | 06 |
| Condizionata | $\mathbf b\mid\mathbf a\sim\mathcal N(\boldsymbol\mu_b+C^TA^{-1}(\mathbf a-\boldsymbol\mu_a),\ B-C^TA^{-1}C)$ | 06 |
| Media predittiva | $\mu_*=\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf y$ | 06 |
| Varianza predittiva | $\sigma_*^2=k_{**}-\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf k_*$ | 06 |

---

## Domande d'esame (orale)
> [!question]- Perché servono i kernel? Cos'è il kernel trick?
> Per dati non linearmente separabili si mappa con $\Phi$ in uno spazio più grande e si usa una SVM lineare lì. $\Phi$ può essere enorme o infinita, ma nel duale compaiono solo prodotti scalari $\Phi(\mathbf x_i)^T\Phi(\mathbf x_j)$: li si sostituisce con $k(\mathbf x_i,\mathbf x_j)$ calcolato in input. Si tengono margine, convessità e sparsità. → [[02 Kernel trick e kernel polinomiale|02]]

> [!question]- Mostra che $(\mathbf x^T\mathbf x')^2$ è un kernel in $\mathbb R^2$.
> Sviluppa $(x_1x_1'+x_2x_2')^2=x_1^2x_1'^2+2x_1x_2x_1'x_2'+x_2^2x_2'^2=\Phi(\mathbf x)^T\Phi(\mathbf x')$ con $\Phi=(x_1^2,\sqrt2x_1x_2,x_2^2)$. Fai anche il non omogeneo. → [[02 Kernel trick e kernel polinomiale#3. Kernel polinomiale omogeneo|02 §3–4]]

> [!question]- Dove compare il kernel nella SVM? Si calcola $\mathbf w$?
> Nel duale, nella funzione di decisione e nel bias. $\mathbf w=\sum\alpha_iy_i\Phi(\mathbf x_i)$ non si calcola (può vivere in uno spazio infinito): si tengono $\alpha_i$ e support vector. → [[02 Kernel trick e kernel polinomiale#2. SVM con il kernel|02 §2]]

> [!question]- Quando una funzione è un kernel valido?
> Quando corrisponde a un prodotto scalare in qualche spazio; equivalentemente se è simmetrica e la Gram è p.d. (nel senso $\ge0$) per ogni insieme finito di punti. Dimostra la necessità con $\lVert\sum c_i\Phi(\mathbf x_i)\rVert^2$. Tre modi di verificarla: p.d. diretta, $\Phi$ esplicita, proprietà di chiusura. → [[03 Kernel validi - Gram e positive definiteness|03]]

> [!question]- Cos'è la matrice di Gram? Che proprietà ha?
> $K_{ij}=k(\mathbf x_i,\mathbf x_j)$; simmetrica, p.s.d., diagonale $\ge0$. È tutto ciò che la SVM vede dei dati. Definizioni equivalenti di p.d.: forma quadratica, autovalori, $B^TB$. → [[03 Kernel validi - Gram e positive definiteness#2. Matrice di Gram|03 §2–3]]

> [!question]- Mostra che $\lVert\mathbf x-\mathbf x'\rVert^2$ non è un kernel.
> Gram di due punti: $\begin{psmallmatrix}0&\delta^2\\\delta^2&0\end{psmallmatrix}$, determinante $-\delta^4<0$. → [[03 Kernel validi - Gram e positive definiteness#Dimostrare che un kernel NON è valido|03 §5]]

> [!question]- Il kernel Gaussiano: formula, ruolo di $\sigma$, perché è speciale?
> $\exp(-\lVert\mathbf x-\mathbf x'\rVert^2/2\sigma^2)$. $\sigma$ piccolo: la predizione dipende solo dai vicini più prossimi (overfitting, $K\to I$); grande: tutto simile (underfitting). Spazio delle feature infinito-dimensionale; kernel universale (approssima qualunque funzione continua, servono dati e $\sigma$ giusto). → [[04 Kernel di base - lineare, polinomiale, Gaussiano#3. Kernel Gaussiano (RBF)|04 §3]]

> [!question]- Come si definisce un kernel su oggetti non vettoriali? Esempi.
> Similarità p.d., di solito conteggio di sottostrutture comuni (prodotto scalare tra conteggi). Delta kernel; spectrum kernel ($k$-grammi comuni, suffix tree); Weisfeiler–Lehman per grafi. → [[05 Kernel su dati strutturati - stringhe e grafi|05]]

> [!question]- Descrivi il test di WL e il kernel WL.
> Iterativamente: nuova etichetta = compressione di (etichetta propria + etichette ordinate dei vicini), con dizionario condiviso. Se i multiinsiemi di etichette differiscono → non isomorfi; se no, non si può concludere. Kernel: $\sum_{i=0}^hk(G_i,G'_i)$; subtree kernel = prodotto scalare tra istogrammi di etichette (sottoalberi comuni). Costo lineare negli archi. → [[05 Kernel su dati strutturati - stringhe e grafi#3. Kernel su grafi - Weisfeiler–Lehman|05 §3–5]]

> [!question]- (Appendice) Ricava la predizione di una GP regression.
> Prior $\mathbf f\sim\mathcal N(\mathbf 0,K)$, rumore → $\mathbf y\sim\mathcal N(\mathbf 0,K+\sigma_n^2I)$. Congiunta di $(\mathbf y,f_*)$ con covarianza incrociata $\mathbf k_*$ (il rumore è indipendente). Condizionamento Gaussiano → $\mu_*=\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf y$, $\sigma_*^2=k_{**}-\mathbf k_*^T(K+\sigma_n^2I)^{-1}\mathbf k_*$. → [[06 Appendice - Gaussian Process regression#5. Media e varianza a posteriori|06 §1–5]]

---

## Esercizi veloci
1. Calcola $k(\mathbf x,\mathbf x')=(1+\mathbf x^T\mathbf x')^2$ per $\mathbf x=(1,2)$, $\mathbf x'=(3,-1)$, sia con la formula sia con $\Phi$ esplicita. → $\mathbf x^T\mathbf x'=1$, $k=4$. Con $\Phi$: $(1,\sqrt2,2\sqrt2,1,2\sqrt2,4)\cdot(1,3\sqrt2,-\sqrt2,9,-3\sqrt2,1)=1+6-4+9-12+4=4$ ✓.
2. La matrice $\begin{psmallmatrix}1&2\\2&1\end{psmallmatrix}$ può essere una Gram? → No, $\det=-3<0$ (viola anche Cauchy–Schwarz: $4>1$).
3. (Appendice) Kernel RBF, $\sigma=1$, GP senza rumore con un solo dato $(0,2)$: predizione in $x_*=1$? → $\mu_*=2e^{-1/2}\approx1.21$, $\sigma_*^2=1-e^{-1}\approx0.63$.
4. Spectrum kernel $k=2$ tra "ABBA" e "BAB". → ABBA: AB, BB, BA; BAB: BA, AB → $1+1=2$.
