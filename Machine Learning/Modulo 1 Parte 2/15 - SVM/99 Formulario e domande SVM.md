---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
  - formulario
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame: SVM
Indice: [[00 Indice SVM]] · Slide: [[15_svm.pdf]]

## Formule
### Margine e primale
| Cosa | Formula | Nota |
|---|---|---|
| Margine di confidenza | $\rho=\min_{(\mathbf x,y)\in D}yf(\mathbf x)$ | [[01 Margine massimo e hard margin SVM\|01]] |
| Margine geometrico | $\rho/\lVert\mathbf w\rVert$; canonico ($\rho=1$): $1/\lVert\mathbf w\rVert$ | 01 |
| Hard margin (primale) | $\min\frac12\lVert\mathbf w\rVert^2$ s.a. $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$ | 01 |

### Ottimizzazione vincolata (generale)
| Cosa | Formula | Nota |
|---|---|---|
| Lagrangiana | $\mathcal L=f-\sum_i\alpha_ig_i$, $\alpha_i\ge0$ (vincoli $g_i\ge0$) | [[02 Ottimizzazione vincolata - Lagrangiana e KKT\|02]] |
| KKT | $\nabla_\mathbf z\mathcal L=0$; $g_i\ge0$; $\alpha_i\ge0$; $\alpha_ig_i=0$ | 02 |
| Complementary slackness | $g_i>0\Rightarrow\alpha_i=0$; $\alpha_i>0\Rightarrow g_i=0$ | 02 |
| Primale / duale | $\min_\mathbf z\max_{\alpha\ge0}\mathcal L$ / $\max_{\alpha\ge0}\min_\mathbf z\mathcal L$ | [[03 Dualità - dal primale al duale\|03]] |
| Funzione duale | $q(\boldsymbol\alpha)=\min_\mathbf z\mathcal L(\mathbf z,\boldsymbol\alpha)$ | 03 |
| Dualità debole / forte | $d^*\le p^*$ sempre / $d^*=p^*$ se convesso (Slater) | 03 |

### Hard margin: duale e KKT
| Cosa | Formula | Nota |
|---|---|---|
| Lagrangiana | $L=\frac12\lVert\mathbf w\rVert^2-\sum_i\alpha_i(y_i(\mathbf w^T\mathbf x_i+w_0)-1)$ | [[04 Il duale della hard margin SVM\|04]] |
| Stazionarietà | $\sum_i\alpha_iy_i=0$ (vincolo); $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ (sostituzione) | 04 |
| Duale | $\max\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\mathbf x_i^T\mathbf x_j$ s.a. $\alpha_i\ge0$, $\sum\alpha_iy_i=0$ | 04 |
| Forma matriciale | $\max\mathbf 1^T\boldsymbol\alpha-\frac12\boldsymbol\alpha^TQ\boldsymbol\alpha$, $Q_{ij}=y_iy_j\mathbf x_i^T\mathbf x_j$ | 04 |
| All'ottimo | $\sum_i\alpha_i=\lVert\mathbf w\rVert^2$ | 04 |
| Funzione di decisione | $f(\mathbf x)=\sum_i\alpha_iy_i\mathbf x_i^T\mathbf x+w_0$ | 04 |
| Complementary slackness | $\alpha_i(y_i(\mathbf w^T\mathbf x_i+w_0)-1)=0$ | [[05 KKT e support vector\|05]] |
| Bias | $w_0=y_i-\mathbf w^T\mathbf x_i$ per un SV, mediato | 05 |

### Soft margin
| Cosa | Formula | Nota |
|---|---|---|
| Primale | $\min\frac12\lVert\mathbf w\rVert^2+C\sum\xi_i$ s.a. $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1-\xi_i$, $\xi_i\ge0$ | [[06 Soft margin SVM e hinge loss\|06]] |
| Hinge loss | $\xi_i^*=\lvert1-y_if(\mathbf x_i)\rvert_+$ | 06 |
| Stazionarietà in $\xi$ | $C-\alpha_i-\beta_i=0$ | [[07 Il duale della soft margin SVM\|07]] |
| Duale | come hard, ma $0\le\alpha_i\le C$ | 07 |
| KKT | $\alpha_i(y_if(\mathbf x_i)-1+\xi_i)=0$, $\beta_i\xi_i=0$ | 07 |
| Tipi | $\alpha_i=0$: fuori; $0<\alpha_i<C$: sul margine; $\alpha_i=C$: dentro/oltre | 07 |

### Bound e Pegasos
| Cosa | Formula | Nota |
|---|---|---|
| Margin error bound | $\nu+\sqrt{\frac cm\big(\frac{R^2\Lambda^2}{\rho^2}\ln^2m+\ln\frac1\delta\big)}$ | [[08 Bound sull'errore di margine\|08]] |
| Obiettivo Pegasos | $\frac\lambda2\lVert\mathbf w\rVert^2+\frac1m\sum_i\lvert1-y_i\langle\mathbf w,\mathbf x_i\rangle\rvert_+$ | [[09 SVM su larga scala - Pegasos\|09]] |
| Subgradiente | $\lambda\mathbf w-\mathbb 1[y_i\langle\mathbf w,\mathbf x_i\rangle<1]y_i\mathbf x_i$ | 09 |
| Pegasos | $\eta_t=1/(\lambda t)$, $\mathbf w_{t+1}=\mathbf w_t-\eta_t\nabla E$ | 09 |
| Pegasos duale | $\mathbf w_{t+1}=\frac{1}{\lambda t}\sum_j\alpha_{t+1}[j]y_j\mathbf x_j$ | 09 |

---

## Domande tipiche
> [!question]- Cos'è il margine di un classificatore e cos'è l'iperpiano canonico?
> Margine di confidenza: $\rho=\min yf(\mathbf x)$ sul training; geometrico $\rho/\lVert\mathbf w\rVert$. Lo stesso iperpiano ha infinite rappresentazioni $\alpha(\mathbf w,w_0)$; quella canonica ha $\rho=1$, quindi margine geometrico $1/\lVert\mathbf w\rVert$.

> [!question]- Scrivi il problema della hard margin SVM e spiega perché è fatto così.
> $\min\frac12\lVert\mathbf w\rVert^2$ s.a. $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$. I vincoli impongono classificazione corretta e forma canonica; minimizzare $\lVert\mathbf w\rVert^2$ = massimizzare il margine $1/\lVert\mathbf w\rVert$. È un QP convesso: un solo ottimo globale.

> [!question]- Spiega l'approccio KKT / Lagrangiano: perché il min-max ha la stessa soluzione?
> Si aggiunge $-\sum\alpha_ig_i(\mathbf z)$ con $\alpha_i\ge0$. Se un vincolo è violato il max sugli $\alpha$ dà $+\infty$; se sono tutti soddisfatti il max mette a zero la somma e resta $f(\mathbf z)$. Quindi il min esterno minimizza $f$ sui soli punti ammissibili.

> [!question]- Enuncia le condizioni KKT e spiega la complementary slackness.
> Stazionarietà $\nabla_\mathbf z\mathcal L=0$, ammissibilità primale $g_i\ge0$, ammissibilità duale $\alpha_i\ge0$, complementary slackness $\alpha_ig_i=0$. L'ultima: per ogni vincolo o $g_i=0$ (attivo) o $\alpha_i=0$ (il vincolo non influisce). Per problemi convessi con vincoli lineari sono necessarie e sufficienti.

> [!question]- Perché il moltiplicatore di un vincolo di disuguaglianza è $\ge0$?
> Se il vincolo è attivo, $\nabla g$ punta verso l'interno della regione ammissibile. Con $\alpha<0$ la direzione di discesa $-\nabla f$ punterebbe verso l'interno: potrei far scendere $f$ restando ammissibile. Quindi all'ottimo $\alpha\ge0$.

> [!question]- Cos'è il duale? Dimostra la dualità debole.
> $\max_{\alpha\ge0}q(\boldsymbol\alpha)$ con $q(\boldsymbol\alpha)=\min_\mathbf z\mathcal L$. Per $\mathbf z$ ammissibile: $q(\boldsymbol\alpha)\le\mathcal L(\mathbf z,\boldsymbol\alpha)=f(\mathbf z)-\sum\alpha_ig_i(\mathbf z)\le f(\mathbf z)$. Quindi $d^*\le p^*$. Per problemi convessi (SVM) vale l'uguaglianza.

> [!question]- Deriva il duale della hard margin SVM.
> Lagrangiana $\frac12\lVert\mathbf w\rVert^2-\sum\alpha_i(y_i(\mathbf w^T\mathbf x_i+w_0)-1)$. Derivate: $\sum\alpha_iy_i=0$ (diventa un vincolo, perché $w_0$ compare solo linearmente), $\mathbf w=\sum\alpha_iy_i\mathbf x_i$ (si sostituisce). Sostituendo: $\frac12\lVert\mathbf w\rVert^2-\lVert\mathbf w\rVert^2+\sum\alpha_i=\sum\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\mathbf x_i^T\mathbf x_j$, da massimizzare con $\alpha_i\ge0$ e $\sum\alpha_iy_i=0$.

> [!question]- Primale o duale: quando conviene l'uno o l'altro?
> Primale: $d+1$ variabili; duale: $m$ variabili ma vincoli semplici. Si sceglie quello con meno variabili; il duale ha il vantaggio di usare solo prodotti scalari (kernel).

> [!question]- Cosa sono i support vector? Perché le SVM sono sparse?
> Dalla complementary slackness $\alpha_i(y_if(\mathbf x_i)-1)=0$: o $\alpha_i=0$ (l'esempio non conta) o il punto sta sull'iperpiano di confidenza minima. I punti con $\alpha_i>0$ sono i SV; gli altri si possono togliere senza cambiare la soluzione. Di solito sono pochi.

> [!question]- Come si calcola il bias $w_0$?
> Dalle KKT: per un SV $y_i(\mathbf w^T\mathbf x_i+w_0)=1\Rightarrow w_0=y_i-\mathbf w^T\mathbf x_i$. Per robustezza si fa la media su tutti i SV (gli unbound nel caso soft).

> [!question]- Soft margin SVM: formulazione, ruolo di C, legame con la hinge loss.
> $\min\frac12\lVert\mathbf w\rVert^2+C\sum\xi_i$ con $y_if(\mathbf x_i)\ge1-\xi_i$, $\xi_i\ge0$. $\xi_i$ = violazione del margine; $C$ bilancia errore sui dati e ampiezza del margine ($C\to\infty$ = hard). All'ottimo $\xi_i=\lvert1-y_if(\mathbf x_i)\rvert_+$, la hinge loss: è minimizzazione della loss regolarizzata.

> [!question]- Deriva il duale della soft margin. Cosa cambia rispetto alla hard?
> Moltiplicatori $\alpha_i$ e $\beta_i$; derivate come prima più $C-\alpha_i-\beta_i=0$. I termini in $\xi$ si annullano e la funzione duale è identica; da $\beta_i=C-\alpha_i\ge0$ viene il box constraint $0\le\alpha_i\le C$.

> [!question]- Classifica i support vector nella soft margin SVM.
> $\alpha_i=0$: non SV, fuori dal margine. $0<\alpha_i<C$: $\beta_i>0\Rightarrow\xi_i=0$, unbound SV sul margine. $\alpha_i=C$: bound SV, $\xi_i\ge0$; se $\xi_i>0$ è un errore di margine (dentro il margine se $\xi_i\le1$, classificato male se $\xi_i>1$).

> [!question]- Cosa dice il margin error bound e come giustifica le SVM?
> Errore di test $\le\nu+\sqrt{\frac cm(\frac{R^2\Lambda^2}{\rho^2}\ln^2m+\ln\frac1\delta)}$ con probabilità $1-\delta$. Dipende da errori di margine, numero di esempi ($\sqrt{\ln^2m/m}$) e margine ($1/\rho^2$). Con $\rho=1$ massimizzare il margine = minimizzare $\lVert\mathbf w\rVert$. Il trade-off $\nu$ / margine è quello regolato da $C$.

> [!question]- Come si addestra una SVM su larga scala? Descrivi Pegasos.
> Discesa del subgradiente stocastica sul primale $\frac\lambda2\lVert\mathbf w\rVert^2+\frac1m\sum$ hinge. Per un esempio il subgradiente è $\lambda\mathbf w-\mathbb 1[y\langle\mathbf w,\mathbf x\rangle<1]y\mathbf x$; learning rate $1/(\lambda t)$; tempo $O(d/(\lambda\epsilon))$ indipendente da $m$. Esiste una versione duale che conta quante volte ogni esempio ha avuto loss non nulla e usa solo prodotti scalari (utile con i kernel).
