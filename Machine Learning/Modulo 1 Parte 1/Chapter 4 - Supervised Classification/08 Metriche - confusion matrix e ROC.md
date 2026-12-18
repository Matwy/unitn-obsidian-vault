---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 08 – Metriche: confusion matrix e curva ROC
Slide: [[Machine Learning-Chapter-4.pdf#page=68|slide 68]] → [[Machine Learning-Chapter-4.pdf#page=73|slide 73]] · [[00 Indice Chapter 4|↑ Indice]]

## Classificatori binari: le quattro probabilità ([[Machine Learning-Chapter-4.pdf#page=68|slide 68]])
Due ipotesi: $H_0$ (negativo, es. "sano", "niente fuoco") e $H_1$ (positivo, es. "malato", "fuoco"). Caso 1-D con due Gaussiane $p(x\mid H_0)$ e $p(x\mid H_1)$ e una **soglia** $x^*$: a sinistra decido $D_0$, a destra $D_1$.

| Nome (radar/detection) | Nome (ML) | Area | Significato |
|---|---|---|---|
| **Probabilità di detection** $P_D$ | **True positive rate** (TPR) | area di $p(x\mid H_1)$ a destra di $x^*$ | è positivo e dico positivo |
| **Probabilità di missed alarm** $P_M$ | **False negative rate** (FNR) | area di $p(x\mid H_1)$ a sinistra di $x^*$ | è positivo ma dico negativo |
| **Probabilità di false alarm** $P_F$ | **False positive rate** (FPR) | area di $p(x\mid H_0)$ a destra di $x^*$ | è negativo ma dico positivo |
| **Probabilità di correct rejection** $P_C$ | **True negative rate** (TNR) | area di $p(x\mid H_0)$ a sinistra di $x^*$ | è negativo e dico negativo |

Relazioni (ogni densità ha area 1, e la soglia la taglia in due):
$$P_D+P_M=1\qquad P_C+P_F=1\qquad\Longleftrightarrow\qquad TPR+FNR=1\qquad TNR+FPR=1$$
Spostando $x^*$ a destra: $P_F\downarrow$ (meno falsi allarmi) ma anche $P_D\downarrow$ (più mancati allarmi). **Non si possono migliorare entrambi** muovendo solo la soglia.

## Confusion matrix binaria e metriche derivate ([[Machine Learning-Chapter-4.pdf#page=69|slide 69]])
| | **Decisione $D_0$** | **Decisione $D_1$** |
|---|---|---|
| **Vero $H_0$** | TN | FP |
| **Vero $H_1$** | FN | TP |

(Righe = verità, colonne = decisione. T/F = giusto/sbagliato, P/N = cosa ho **deciso**.)

| Metrica | Formula | Domanda a cui risponde |
|---|---|---|
| **Accuracy** | $\dfrac{TN+TP}{TN+TP+FN+FP}$ | che frazione classifico bene? |
| **Precision** | $\dfrac{TP}{TP+FP}$ | quando dico "positivo", quanto spesso ho ragione? |
| **Sensitivity** = **Recall** (= TPR) | $\dfrac{TP}{TP+FN}$ | dei positivi veri, quanti ne trovo? |
| **Specificity** (= TNR) | $\dfrac{TN}{TN+FP}$ | dei negativi veri, quanti riconosco come tali? |
| **$F_\beta$** | $\dfrac{(1+\beta^2)\,\text{Precision}\cdot\text{Sensitivity}}{\beta^2\,\text{Precision}+\text{Sensitivity}}$ | compromesso pesato ($\beta>1$ privilegia la recall) |
| **$F_1$** | $\dfrac{2\,\text{Precision}\cdot\text{Sensitivity}}{\text{Precision}+\text{Sensitivity}}$ | media **armonica** di precision e recall |

> [!example] Esempio numerico
> 100 pazienti: 40 malati ($H_1$), 60 sani ($H_0$). TP = 35, FN = 5, TN = 50, FP = 10.
> - Accuracy $=\frac{85}{100}=0.85$
> - Precision $=\frac{35}{45}=0.778$
> - Recall $=\frac{35}{40}=0.875$
> - Specificity $=\frac{50}{60}=0.833$
> - $F_1=\frac{2\cdot0.778\cdot0.875}{0.778+0.875}=0.824$

> [!warning] Perché non basta l'accuracy
> Con classi **sbilanciate** l'accuracy inganna: se l'1% dei pazienti è malato, il classificatore "tutti sani" ha accuracy 99% e recall 0. Precision, recall ed $F_1$ guardano la classe positiva e smascherano il trucco.

---

## Curva ROC
Slide [[Machine Learning-Chapter-4.pdf#page=70|70–72]].

> [!tip] Versione interattiva
> [[08 ROC - interattivo.html]]: soglia e $h$ modificabili, ROC disegnata in tempo reale, formule passo passo (si apre nel browser).

### Definizione ([[Machine Learning-Chapter-4.pdf#page=70|slide 70]])
- La **ROC** (Receiver Operating Characteristic) è uno strumento importante per valutare le prestazioni di un classificatore **binario** e quindi per scegliere la **strategia di decisione** migliore.
- La curva ROC descrive l'andamento della **TPR** ($P_D$) in funzione della **FPR** ($P_F$), **al variare della soglia di decisione** $\eta$.
- Dipende **solo** dalle pdf condizionate $p(\mathbf{x}\mid H_0)$ e $p(\mathbf{x}\mid H_1)$: **non** dipende né dalla matrice dei costi né dalle priori.

> [!tip] Perché è utile
> Priori e costi cambiano solo **quale punto** della curva scelgo (la soglia del [[03 Teoria del rischio minimo#Caso C = R = 2|rischio minimo]]), non la curva. Quindi la ROC valuta il classificatore **indipendentemente** dal punto di lavoro. Il criterio di **Neyman-Pearson** ([[02 Classificazione Bayesiana - MAP e ML|file 02]]) sceglie sulla ROC il punto con $P_D$ massima tra quelli con $P_F\le$ un valore fissato.

### Caso Gaussiano 1-D ([[Machine Learning-Chapter-4.pdf#page=71|slide 71]])
$$n=1,\qquad p(x\mid H_0)=\mathcal N(0,\sigma^2),\qquad p(x\mid H_1)=\mathcal N(m,\sigma^2)$$
Con una soglia $\gamma$: decido $H_0$ nella zona $Z_0$ ($x<\gamma$) e $H_1$ nella zona $Z_1$ ($x>\gamma$). $P_D$ = area di $p(x\mid H_1)$ in $Z_1$, $P_F$ = area di $p(x\mid H_0)$ in $Z_1$.

Le curve ROC si possono **parametrizzare** con
$$h=\frac m\sigma=0.5,\ 1,\ 2,\ \dots$$
(distanza tra le medie misurata in deviazioni standard: una specie di rapporto segnale/rumore).

**Formule esplicite** (non nelle slide), con $Q(z)=P(Z>z)$ la coda della Gaussiana standard:
$$P_F=Q\!\left(\frac\gamma\sigma\right),\qquad P_D=Q\!\left(\frac{\gamma-m}{\sigma}\right)=Q\!\left(\frac\gamma\sigma-h\right)$$
La curva dipende solo da $h$ ✓.

### Forma delle curve e AUC ([[Machine Learning-Chapter-4.pdf#page=72|slide 72]])
- $\eta=0$ (soglia bassissima, dico sempre $H_1$): punto $(1,1)$. $\eta=+\infty$ (dico sempre $H_0$): punto $(0,0)$.
- $h=0$: le due pdf coincidono → la ROC è la **diagonale** (classificatore che tira a caso).
- $h$ cresce → la curva si "gonfia" verso l'angolo **$(0,1)$** (TPR = 1, FPR = 0: classificatore perfetto). $h=+\infty$ → la curva passa per $(0,1)$.
- Un **singolo valore numerico** per valutare le prestazioni si ottiene calcolando l'**Area Under the Curve (AUC)**: 0.5 = a caso, 1 = perfetto.

![[08 ROC - curve Gaussiane.svg]]

> [!note] AUC nel caso Gaussiano (non nelle slide)
> $AUC=\Phi\!\left(\frac{h}{\sqrt2}\right)$: $h=0.5\to0.64$, $h=1\to0.76$, $h=2\to0.92$.
> Interpretazione generale: l'AUC è la probabilità che un campione positivo preso a caso abbia un punteggio **più alto** di un negativo preso a caso.

## Classificatori multiclasse ([[Machine Learning-Chapter-4.pdf#page=73|slide 73]])
Confusion matrix $C\times C$: righe = classe **vera** $\omega_i$, colonne = classe **stimata** $\hat\omega_j$; $N_{ij}$ = numero di campioni di $\omega_i$ classificati come $\omega_j$. La diagonale contiene i corretti.

| Metrica | Formula |
|---|---|
| **Overall Accuracy** (OA) | $\dfrac{\sum_{i=1}^CN_{ii}}{\sum_{i=1}^C\sum_{j=1}^CN_{ij}}$ |
| **Accuratezza della classe** $\omega_i$ | $\text{Accuracy}(\omega_i)=\dfrac{N_{ii}}{\sum_{j=1}^CN_{ij}}$ (corretti della riga / totale della riga) |
| **Average Accuracy** (AA) | $\dfrac{\sum_{i=1}^C\text{Accuracy}(\omega_i)}{C}$ |

> [!example] Esempio numerico
> | vero \ stimato | $\hat\omega_1$ | $\hat\omega_2$ | $\hat\omega_3$ | tot |
> |---|---|---|---|---|
> | $\omega_1$ | **45** | 3 | 2 | 50 |
> | $\omega_2$ | 4 | **30** | 6 | 40 |
> | $\omega_3$ | 1 | 2 | **7** | 10 |
>
> OA $=\frac{45+30+7}{100}=0.82$. Accuratezze per classe: $0.90$, $0.75$, $0.70$. AA $=\frac{0.90+0.75+0.70}{3}=0.783$.
> L'OA è dominata dalla classe grande ($\omega_1$); l'AA dà **lo stesso peso a ogni classe** e rivela che la piccola $\omega_3$ è classificata peggio.

## Autoverifica
> [!question]- Definisci $P_D$, $P_F$, $P_M$, $P_C$ e i nomi TPR/FPR/FNR/TNR. Che relazioni valgono?
> $P_D$=TPR (positivo detto positivo), $P_M$=FNR, $P_F$=FPR (negativo detto positivo), $P_C$=TNR. $P_D+P_M=1$, $P_C+P_F=1$.

> [!question]- Scrivi accuracy, precision, recall, specificity, $F_1$.
> $\frac{TP+TN}{\text{tot}}$, $\frac{TP}{TP+FP}$, $\frac{TP}{TP+FN}$, $\frac{TN}{TN+FP}$, $\frac{2PR}{P+R}$.

> [!question]- Cos'è la curva ROC e da cosa dipende?
> TPR in funzione di FPR al variare della soglia; dipende solo dalle pdf condizionate, non da priori né costi.

> [!question]- Nel caso Gaussiano 1-D, che parametro descrive le curve? Come cambiano?
> $h=m/\sigma$. $h=0$ diagonale; al crescere di $h$ la curva si avvicina all'angolo $(0,1)$.

> [!question]- Cos'è l'AUC?
> L'area sotto la ROC: un numero unico di prestazione (0.5 a caso, 1 perfetto).

> [!question]- Differenza tra overall accuracy e average accuracy?
> OA = corretti totali / totale (pesa di più le classi grandi); AA = media delle accuratezze per classe (ogni classe pesa uguale).
