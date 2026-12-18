---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Il duale della soft margin SVM
Slide: [[15_svm.pdf#page=24|24]]–[[15_svm.pdf#page=29|29]] · Indice: [[00 Indice SVM]] · Teoria: [[02 Ottimizzazione vincolata - Lagrangiana e KKT|02 KKT]], [[03 Dualità - dal primale al duale|03 Dualità]] · Prima: [[06 Soft margin SVM e hinge loss]] · Dopo: [[08 Bound sull'errore di margine]]

> [!abstract] In breve
> Stessa ricetta della hard margin ([[04 Il duale della hard margin SVM|nota 04]]), con due famiglie di moltiplicatori: $\alpha_i$ per i vincoli di margine e $\beta_i$ per $\xi_i\ge0$. La derivata rispetto a $\xi_i$ dà $C-\alpha_i-\beta_i=0$: le slack spariscono e la funzione duale è **identica** a quella hard. L'unica differenza è il **box constraint** $0\le\alpha_i\le C$. Le KKT classificano gli esempi in tre tipi: $\alpha_i=0$ (fuori dal margine), $0<\alpha_i<C$ (sul margine, *unbound SV*), $\alpha_i=C$ (sul margine o dentro/oltre, *bound SV*).

---

## 1. Punto di partenza
Primale soft ([[06 Soft margin SVM e hinge loss#2. Variabili slack|nota 06 §2]]):
$$
\min_{\mathbf w,w_0,\boldsymbol\xi}\ \frac12\lVert\mathbf w\rVert^2+C\sum_i\xi_i\qquad\text{s.a.}\quad y_i(\mathbf w^T\mathbf x_i+w_0)-1+\xi_i\ge0,\qquad\xi_i\ge0
$$

| | Variabili primali | Vincoli (per ogni $i$) | Moltiplicatori |
|---|---|---|---|
| hard | $\mathbf w,w_0$ | $y_if(\mathbf x_i)-1\ge0$ | $\alpha_i$ |
| soft | $\mathbf w,w_0,\xi_1,\dots,\xi_m$ | $y_if(\mathbf x_i)-1+\xi_i\ge0$ | $\alpha_i\ge0$ |
| | | $\xi_i\ge0$ | $\beta_i\ge0$ |

---

## 2. Passo 1 – Lagrangiana
([[15_svm.pdf#page=24|slide 24]])

Obiettivo meno moltiplicatore × vincolo, per **entrambe** le famiglie di vincoli:
$$
\boxed{\;L=\frac12\lVert\mathbf w\rVert^2+C\sum_{i=1}^m\xi_i-\sum_{i=1}^m\alpha_i\big(y_i(\mathbf w^T\mathbf x_i+w_0)-1+\xi_i\big)-\sum_{i=1}^m\beta_i\xi_i\;}
$$
Aprendo le parentesi e raccogliendo i termini con $\xi_i$:
$$
L=\underbrace{\frac12\lVert\mathbf w\rVert^2-\sum_i\alpha_iy_i\mathbf w^T\mathbf x_i-w_0\sum_i\alpha_iy_i+\sum_i\alpha_i}_{\text{identico alla hard margin (pezzi a, b, c, d della nota 04)}}\ +\ \underbrace{\sum_i\xi_i\,(C-\alpha_i-\beta_i)}_{\text{(e) nuovo}}
$$
I $\xi_i$ arrivano da tre posti: $+C\xi_i$ (obiettivo), $-\alpha_i\xi_i$ (vincolo di margine), $-\beta_i\xi_i$ (vincolo $\xi_i\ge0$).

---

## 3. Passo 2 – Derivate
| Variabile | Derivata nulla | Cosa ci faccio |
|---|---|---|
| $w_0$ | $\sum_i\alpha_iy_i=0$ | **vincolo** del duale (come nella hard) |
| $\mathbf w$ | $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ | **sostituzione** (come nella hard) |
| $\xi_i$ | $C-\alpha_i-\beta_i=0$ | **vincolo** (nuovo) |

La terza: $\xi_i$ compare **solo linearmente** nel pezzo (e), con coefficiente $C-\alpha_i-\beta_i$. È di nuovo il caso della [[03 Dualità - dal primale al duale#5. Il punto delicato: perché alcune derivate diventano vincoli|nota 03 §5]]: se il coefficiente non fosse zero, minimizzando su $\xi_i$ si andrebbe a $-\infty$. Quindi non si ricava $\xi_i$ ma si ottiene un vincolo sui moltiplicatori.

---

## 4. Passo 3 – Sostituzione
([[15_svm.pdf#page=25|slide 25]])

- Pezzo (e): $\sum_i\xi_i\cdot\underbrace{(C-\alpha_i-\beta_i)}_{=0}=0$ → **le slack spariscono**.
- Il resto è esattamente come nella hard margin ([[04 Il duale della hard margin SVM#4. Passo 3 – Sostituzione|nota 04 §4]]).

$$
L(\boldsymbol\alpha)=\sum_{i=1}^m\alpha_i-\frac12\sum_{i,j=1}^m\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j
$$
**La stessa funzione duale** della hard margin. Non contiene né $\xi$ né $\beta$, né $C$.

---

## 5. Passo 4 – Il problema duale e il box constraint
([[15_svm.pdf#page=26|slide 26]])

Dove sono finiti i $\beta_i$? Compaiono solo in due posti:
$$
\beta_i=C-\alpha_i\quad(\text{dalla derivata in }\xi_i)\qquad\text{e}\qquad\beta_i\ge0\quad(\text{sono moltiplicatori})
$$
Mettendoli insieme: $C-\alpha_i\ge0$, cioè $\alpha_i\le C$. I $\beta$ si eliminano e lasciano solo questo vincolo sugli $\alpha$. Con $\alpha_i\ge0$:
$$
\boxed{\;\max_{\boldsymbol\alpha\in\mathbb R^m}\ \sum_{i=1}^m\alpha_i-\frac12\sum_{i,j=1}^m\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j\qquad\text{s.a.}\quad0\le\alpha_i\le C,\ \ \sum_{i=1}^m\alpha_iy_i=0\;}
$$

| | Hard margin | Soft margin |
|---|---|---|
| funzione duale | $\sum\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\mathbf x_i^T\mathbf x_j$ | **identica** |
| vincolo di uguaglianza | $\sum\alpha_iy_i=0$ | **identico** |
| vincoli sugli $\alpha_i$ | $\alpha_i\ge0$ | $0\le\alpha_i\le C$ (**box**) |
| $\mathbf w$ | $\sum\alpha_iy_i\mathbf x_i$ | **identico** |

L'**unica differenza** è il tetto $\alpha_i\le C$. Per $C\to\infty$ il tetto sparisce e si torna alla hard margin.

> [!tip] Interpretazione del tetto
> $\alpha_i$ è la "forza" con cui l'esempio $i$ spinge sulla soluzione, e $\mathbf w=\sum\alpha_iy_i\mathbf x_i$. $C$ è il **massimo peso** che un singolo esempio può avere: un outlier non può "tirare" la soluzione più di tanto. Nella hard margin invece un outlier vicino alla frontiera può avere $\alpha_i$ enorme e deformare tutto.

---

## 6. Le KKT della soft margin, tutte
([[15_svm.pdf#page=27|slide 27]])

| # | Condizione | Formule |
|---|---|---|
| 1 | Stazionarietà | $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$; $\sum_i\alpha_iy_i=0$; $C-\alpha_i-\beta_i=0$ |
| 2 | Ammissibilità primale | $y_if(\mathbf x_i)\ge1-\xi_i$; $\xi_i\ge0$ |
| 3 | Ammissibilità duale | $\alpha_i\ge0$; $\beta_i\ge0$ |
| 4 | Complementary slackness | $\alpha_i\big(y_if(\mathbf x_i)-1+\xi_i\big)=0$; $\beta_i\xi_i=0$ |

Le due complementary slackness, in parole:
- $\alpha_i>0\ \Rightarrow\ y_if(\mathbf x_i)=1-\xi_i$: il vincolo di margine (allentato) è **attivo**;
- $\beta_i>0\ \Rightarrow\ \xi_i=0$: l'esempio **non** usa slack.

Quindi i support vector ($\alpha_i>0$) sono gli esempi con $y_if(\mathbf x_i)=1-\xi_i\le1$: **sul margine o dentro/oltre**.

---

## 7. I tipi di support vector, ricavati passo per passo
([[15_svm.pdf#page=28|slide 28]])

La chiave è la catena $\alpha_i\ \xrightarrow{\ \beta_i=C-\alpha_i\ }\ \beta_i\ \xrightarrow{\ \beta_i\xi_i=0\ }\ \xi_i\ \xrightarrow{\ \text{KKT 4a}\ }\ y_if(\mathbf x_i)$.

**Caso 1: $\alpha_i=0$**
- $\beta_i=C-0=C>0$ → (da $\beta_i\xi_i=0$) $\xi_i=0$;
- vincolo di margine: $y_if\ge1-0=1$.
- → **fuori dal margine** (o sopra), lato giusto. **Non SV**.

**Caso 2: $0<\alpha_i<C$**
- $\beta_i=C-\alpha_i>0$ → $\xi_i=0$;
- $\alpha_i>0$ → $y_if=1-\xi_i=1$.
- → **esattamente sul margine**. **Unbound SV** (lontano dai bordi della scatola $[0,C]$).

**Caso 3: $\alpha_i=C$**
- $\beta_i=C-C=0$ → la condizione $\beta_i\xi_i=0$ non dice nulla: $\xi_i$ **può** essere $>0$;
- $\alpha_i>0$ → $y_if=1-\xi_i\le1$, e $\xi_i=1-y_if$.
- → sul margine ($\xi_i=0$, raro) o **dentro/oltre** ($\xi_i>0$). **Bound SV** (sul bordo $\alpha_i=C$ della scatola). Se $\xi_i>0$ sono **errori di margine** (*margin errors*).

| $\alpha_i$ | $\beta_i$ | $\xi_i$ | $y_if(\mathbf x_i)$ | Posizione | Nome |
|---|---|---|---|---|---|
| $0$ | $C$ | $0$ | $\ge1$ | fuori dal margine, lato giusto | non SV |
| $0<\alpha_i<C$ | $>0$ | $0$ | $=1$ | sul margine | unbound SV |
| $C$ | $0$ | $0<\xi_i\le1$ | $[0,1)$ | dentro il margine, lato giusto | bound SV, errore di margine |
| $C$ | $0$ | $>1$ | $<0$ | lato sbagliato | bound SV, errore di classificazione |

### Al contrario: dalla posizione ad $\alpha_i$
Utile per ragionare su una figura.
- $y_if>1$ → vincolo inattivo → $\alpha_i=0$.
- $y_if<1$ → $\xi_i=1-y_if>0$ → $\beta_i=0$ → $\alpha_i=C$.
- $y_if=1$ → $\alpha_i$ può essere qualunque valore in $[0,C]$.

> [!important] Il bias si calcola solo con gli unbound SV
> $w_0=y_i-\mathbf w^T\mathbf x_i$ vale solo se $y_if(\mathbf x_i)=1$ esatto. Per un bound SV si sa solo $y_if=1-\xi_i$ con $\xi_i$ incognito. Quindi si media sugli **unbound** SV ($0<\alpha_i<C$), gli unici sicuramente sul margine.

---

## 8. La figura
([[15_svm.pdf#page=29|slide 29]])

- Punti **sbiaditi**: non support vector ($\alpha_i=0$).
- Punti pieni **sulle rette tratteggiate**: unbound SV.
- Punti pieni indicati dalle frecce "**margin errors ($\xi_i>0$)**": quelli dentro la striscia e quelli oltre la frontiera (un cerchio rosso nella zona blu e un quadrato blu in quella rossa).

---

## 9. Esempio 1D con due outlier
(costruito da me, per vedere i tre tipi di punti e l'effetto di $C$)

Punti su una retta: $x_1=-2$ ($y=-1$), $x_2=2$ ($y=+1$), e due outlier "dalla parte sbagliata": $x_3=1$ ($y=-1$), $x_4=-1$ ($y=+1$). I dati **non** sono separabili → la hard margin non ha soluzione.

Per simmetria $w_0=0$, $\alpha_1=\alpha_2=a$, $\alpha_3=\alpha_4=b$.
- Vincolo $\sum\alpha_iy_i=0$: $-a+a-b+b=0$ ✓ per qualunque $a,b$.
- $w=\sum\alpha_iy_ix_i=a(-1)(-2)+a(1)(2)+b(-1)(1)+b(1)(-1)=4a-2b$.

### Con $C=\frac12$
Ipotesi: gli outlier sono bound ($b=C=\frac12$) e $x_1,x_2$ sono unbound, quindi sul margine: $y_2f(x_2)=2w=1\Rightarrow w=\frac12$. Allora $4a-1=\frac12\Rightarrow a=\frac38$.

**Verifica di tutte le KKT**:

| Punto | $\alpha_i$ | $\beta_i=C-\alpha_i$ | $y_if$ | $\xi_i$ | KKT 4a: $\alpha_i(yf-1+\xi_i)$ | KKT 4b: $\beta_i\xi_i$ |
|---|---|---|---|---|---|---|
| $x_1$ | $\frac38$ | $\frac18$ | $(-1)(\frac12)(-2)=1$ | 0 | $0$ ✓ | $0$ ✓ |
| $x_2$ | $\frac38$ | $\frac18$ | $1$ | 0 | $0$ ✓ | $0$ ✓ |
| $x_3$ | $\frac12$ | 0 | $(-1)(\frac12)(1)=-\frac12$ | $\frac32$ | $\frac12(-\frac12-1+\frac32)=0$ ✓ | $0$ ✓ |
| $x_4$ | $\frac12$ | 0 | $-\frac12$ | $\frac32$ | $0$ ✓ | $0$ ✓ |

Stazionarietà: $w=4\cdot\frac38-2\cdot\frac12=\frac12$ ✓. Box: $0\le\frac38,\frac12\le\frac12$ ✓. Bias dagli unbound: $w_0=y_2-wx_2=1-1=0$ ✓.

Tutte vere → **è l'ottimo**. $x_1,x_2$ = unbound SV sul margine (margine $1/w=2$); $x_3,x_4$ = bound SV, classificati male ($\xi=1.5>1$).

### Con $C=0.1$ (piccolo)
L'ipotesi di prima darebbe $a=\frac18+\frac C2=0.175>C$: viola il box ✗. Allora anche $x_1,x_2$ sono bound: $a=b=C$, $w=4C-2C=2C=0.2$. Margine $1/w=5$: **larghissimo**, tutti e quattro i punti stanno dentro ($y_2f(x_2)=0.4<1$, $\xi_2=0.6$). Tutti hanno $\alpha_i=C$.

| $C$ | $w$ | margine $1/w$ | tipi di SV |
|---|---|---|---|
| $\le\frac14$ | $2C$ | $\frac1{2C}$ (largo) | tutti bound |
| $>\frac14$ | $\frac12$ | $2$ | $x_1,x_2$ unbound; $x_3,x_4$ bound |

Con $C$ piccolo le violazioni costano poco e il margine si allarga a dismisura; oltre $C=\frac14$ i due outlier sono "saturi" (peso massimo $C$) e la soluzione è decisa da $x_1,x_2$.

---

## 10. Riepilogo
- Lagrangiana con $\alpha_i$ (margine) e $\beta_i$ (slack $\ge0$).
- Derivate: $\sum\alpha_iy_i=0$; $\mathbf w=\sum\alpha_iy_i\mathbf x_i$; $C-\alpha_i-\beta_i=0$.
- Le slack e i $\beta$ spariscono; da $\beta_i=C-\alpha_i\ge0$ viene il box $0\le\alpha_i\le C$.
- $\alpha_i=0$: fuori dal margine; $0<\alpha_i<C$: sul margine (unbound); $\alpha_i=C$: dentro/oltre (bound).
- $w_0$ mediato sugli unbound SV.

> [!question]- Deriva il duale della soft margin. Cosa cambia rispetto alla hard?
> Moltiplicatori $\alpha_i$ e $\beta_i$; derivate come prima più $C-\alpha_i-\beta_i=0$. I termini in $\xi$ si raccolgono in $\sum\xi_i(C-\alpha_i-\beta_i)=0$ e la funzione duale è identica; da $\beta_i=C-\alpha_i\ge0$ viene il box constraint $0\le\alpha_i\le C$.

> [!question]- Classifica i support vector nella soft margin SVM.
> $\alpha_i=0$: $\beta_i=C>0\Rightarrow\xi_i=0$, non SV, fuori dal margine. $0<\alpha_i<C$: $\beta_i>0\Rightarrow\xi_i=0$ e $\alpha_i>0\Rightarrow y_if=1$: unbound SV sul margine. $\alpha_i=C$: $\beta_i=0$, $\xi_i\ge0$ libero, $y_if=1-\xi_i$: bound SV; se $\xi_i>0$ è un errore di margine (dentro il margine se $\xi_i\le1$, classificato male se $\xi_i>1$).

> [!question]- Perché per calcolare $w_0$ si usano solo gli unbound SV?
> Solo per loro si sa che $y_if(\mathbf x_i)=1$ esattamente ($\xi_i=0$). Per i bound SV $y_if=1-\xi_i$ con $\xi_i$ non noto dal duale.
