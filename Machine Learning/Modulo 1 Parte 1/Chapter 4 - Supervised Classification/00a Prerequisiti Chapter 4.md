---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 4
[[00 Indice Chapter 4|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 4 dà per scontati: il **teorema di Bayes** e la **Gaussiana multivariata** (già visti in [[00a Prerequisiti Chapter 2]]), l'**errore di Bayes** (in [[00a Prerequisiti Chapter 3#2.2 L'errore di Bayes ⚠️|prereq. Ch. 3]]), la **geometria degli iperpiani**, il concetto di **funzione monotona**, l'**entropia** e le basi dei **test d'ipotesi** (t di Student, $\chi^2$).
> Ogni sezione indica **dove viene usata** negli appunti. Fai gli esempi a mano.

---

## 0. L'idea di tutto il capitolo, senza formule
Hai delle **etichette**: per ogni campione di training sai a che classe appartiene (acqua, bosco, città…). Vuoi una **regola** che, dato un campione nuovo $\mathbf{x}$, dica la classe.

- **Modo "geometrico" semplice**: per ogni classe calcolo il **centro** dei suoi campioni; il nuovo punto va alla classe col centro più vicino (**MDM**). Oppure disegno una **scatola** attorno a ogni classe (**Box**).
- **Modo "probabilistico" ottimo**: per ogni classe so (o stimo, col Chapter 2) **quanto è probabile** vedere $\mathbf{x}$ se il campione viene da quella classe; combino con quanto è frequente la classe e scelgo la più **credibile** (**MAP**). Se certi errori costano più di altri (non chiamare i pompieri quando c'è un incendio!), **peso gli errori con dei costi** (**rischio minimo**).
- **Modo "a domande"**: per dati non numerici ("colore = rosso?") costruisco un **albero di domande** (**Decision Tree**).
- Alla fine devo **misurare quanto è bravo** il classificatore su dati mai visti e **confrontarlo** con altri in modo statisticamente serio.

---

## 1. Notazione nuova del capitolo
Oltre a quella dei Chapter 2–3 ($\mathbf{x}$, $n$, $N$, $\omega_i$, $C$, $P(\omega_i)$, $p(\mathbf{x}\mid\omega_i)$, $\Sigma$, $\mathbf{m}$…):

| Simbolo | Si legge | Significa |
|---|---|---|
| $\Omega=\{\omega_1,\dots,\omega_C\}$ | "omega maiuscola" | l'insieme delle **classi** |
| $P(\omega_i\mid\mathbf{x})$ | "posterior" | probabilità della classe **dopo** aver visto $\mathbf{x}$ |
| $\mathbf{x}\in\omega_j$ | | "decido che $\mathbf{x}$ appartiene alla classe $\omega_j$" |
| $\Re_i$ (o $\mathcal{R}_i$) | "erre i" | **regione di decisione** della classe $i$: i punti che il classificatore assegna a $\omega_i$ |
| $P_e$ | | probabilità media d'**errore** |
| $\alpha_i$ | "alfa i" | **azione** $i$ (es. "chiamo i pompieri"); $A=\{\alpha_1,\dots,\alpha_R\}$ |
| $\lambda_{ij}=\lambda(\alpha_i\mid\omega_j)$ | "lambda i j" | **costo** di fare l'azione $\alpha_i$ quando la classe vera è $\omega_j$ |
| $\Lambda$ | "lambda maiuscola" | **matrice dei costi** $R\times C$ |
| $R(\alpha_i\mid\mathbf{x})$ | | **rischio condizionato**: costo atteso dell'azione $\alpha_i$ dato $\mathbf{x}$ |
| $R^*$ | | **rischio di Bayes**: il minimo rischio ottenibile |
| $L(\mathbf{x})$ o $\Lambda(\mathbf{x})$ | | **likelihood ratio** $p(\mathbf{x}\mid\omega_1)/p(\mathbf{x}\mid\omega_2)$ |
| $g_i(\mathbf{x})$ | | **funzione discriminante** della classe $i$ |
| $\mathbf{w}_i$, $w_{i0}$ | | **pesi** e **soglia (bias)** di un discriminante lineare |
| $\mathbf{W}_i$ | | matrice del termine **quadratico** |
| $i(N)$ | | **impurità** del nodo $N$ di un albero |
| $\Delta i(N)$ | | **diminuzione** di impurità dovuta a uno split |
| $P_L$ | | frazione di campioni che vanno nel figlio **sinistro** |
| $f(\mathbf{x},\alpha)$ | | la "macchina": funzione che predice $y$ da $\mathbf{x}$ con parametri $\alpha$ (attenzione: qui $\alpha$ sono **parametri**, non azioni!) |
| $R(\alpha)$, $R_{emp}(\alpha)$ | | rischio **atteso** (vero) e rischio **empirico** (sul training) |
| $H_0$, $H_1$ | "acca zero/uno" | le due **ipotesi** (classe negativa/positiva, oppure ipotesi nulla/alternativa nei test) |
| TP, TN, FP, FN | | veri positivi, veri negativi, falsi positivi, falsi negativi |
| $P_D, P_F, P_M, P_C$ | | probabilità di **detection**, **false alarm**, **missed alarm**, **correct rejection** |
| $T$, $T_c$ | | statistica del **t-test** e suo **valore critico** |
| $Z^2$ | | statistica del **test di McNemar** |
| $\chi^2_{1}$ | "chi quadro" | distribuzione chi quadro con 1 grado di libertà |

---

## 2. Teorema di Bayes nella forma "da classificatore" ⚠️
*Usato in [[02 Classificazione Bayesiana - MAP e ML]], [[03 Teoria del rischio minimo]].*

Ripasso da [[00a Prerequisiti Chapter 2#2.5 Teorema di Bayes ⚠️|prereq. Ch. 2]]:
$$P(\omega_i\mid\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_i)\,P(\omega_i)}{p(\mathbf{x})},\qquad p(\mathbf{x})=\sum_{j=1}^C p(\mathbf{x}\mid\omega_j)P(\omega_j)$$

| Termine | Nome | Da dove lo prendo |
|---|---|---|
| $P(\omega_i)$ | **prior** | frequenza della classe (es. % di pixel "acqua" nell'immagine) |
| $p(\mathbf{x}\mid\omega_i)$ | **likelihood** / densità condizionata | stimata dal training set della classe $i$ ([[00 Indice Chapter 2\|Chapter 2]]: ML, Parzen, K-NN…) |
| $p(\mathbf{x})$ | **evidence** | è solo una **normalizzazione**: uguale per tutte le classi |
| $P(\omega_i\mid\mathbf{x})$ | **posterior** | quello che serve per decidere |

> [!example] Esempio numerico
> Due classi, $P(\omega_1)=0.9$, $P(\omega_2)=0.1$. In un certo punto $\mathbf{x}$: $p(\mathbf{x}\mid\omega_1)=0.2$, $p(\mathbf{x}\mid\omega_2)=0.6$.
> Numeratori: $0.9\cdot0.2=0.18$ e $0.1\cdot0.6=0.06$. Evidence $=0.24$.
> Posterior: $P(\omega_1\mid\mathbf{x})=0.75$, $P(\omega_2\mid\mathbf{x})=0.25$.
> Anche se $\mathbf{x}$ è **tre volte più "tipico"** di $\omega_2$, la classe $\omega_1$ è così più frequente che vince lei.

**Trucco chiave**: per **confrontare** le posterior non serve calcolare $p(\mathbf{x})$, basta confrontare i **numeratori** $P(\omega_i)p(\mathbf{x}\mid\omega_i)$.

---

## 3. Funzioni monotone e il trucco del logaritmo ⚠️
*Usato in [[04 Funzioni discriminanti Gaussiane]].*

Una funzione $f$ è **monotona crescente** se $a>b\Rightarrow f(a)>f(b)$. Esempi: $\ln$, $\sqrt{\cdot}$ (per argomenti positivi), $a\cdot t+b$ con $a>0$.

Conseguenza: **l'ordine non cambia**. Se devo trovare l'indice $i$ con $g_i$ più grande, posso sostituire ogni $g_i$ con $f(g_i)$ e la risposta è la stessa.

Perché si usa il **logaritmo**:
- trasforma **prodotti in somme**: $\ln[P(\omega_i)p(\mathbf{x}\mid\omega_i)]=\ln P(\omega_i)+\ln p(\mathbf{x}\mid\omega_i)$;
- **uccide l'esponenziale** della Gaussiana: $\ln e^{-\frac12 q}=-\frac12 q$.

Posso anche **togliere o aggiungere costanti uguali per tutte le classi** (es. $-\frac n2\ln2\pi$): non cambiano chi vince.

---

## 4. La Gaussiana multivariata e il suo logaritmo
*Usato in [[04 Funzioni discriminanti Gaussiane]].*

Ripasso da [[04 Modelli statistici e modello Gaussiano]]:
$$p(\mathbf{x}\mid\omega_i)=\frac{1}{(2\pi)^{n/2}\lvert\Sigma_i\rvert^{1/2}}\exp\!\left[-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)\right]$$
Logaritmo (fallo a mano una volta!):
$$\ln p(\mathbf{x}\mid\omega_i)=-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)-\frac n2\ln2\pi-\frac12\ln\lvert\Sigma_i\rvert$$

### 4.1 Distanza di Mahalanobis
$$d_M^2(\mathbf{x},\mathbf{m}_i)=(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)$$
È una distanza "che tiene conto della forma" della classe: si misura in **numero di deviazioni standard** lungo ogni direzione. Se $\Sigma=\sigma^2I$ diventa $\lVert\mathbf{x}-\mathbf{m}\rVert^2/\sigma^2$: la distanza **euclidea** riscalata.

> [!example] Esempio
> $\Sigma=\begin{pmatrix}4&0\\0&1\end{pmatrix}$, $\mathbf{m}=\mathbf{0}$. Punti $\mathbf{a}=(2,0)$ e $\mathbf{b}=(0,2)$: stessa distanza euclidea (2).
> Mahalanobis: $d_M^2(\mathbf{a})=\frac{4}{4}=1$, $d_M^2(\mathbf{b})=\frac41=4$.
> $\mathbf{a}$ è lungo la direzione in cui la classe è **allungata**: è "vicino". $\mathbf{b}$ è in una direzione stretta: è "lontano".

### 4.2 Espandere una forma quadratica
Serve per capire perché certi discriminanti sono **lineari**:
$$(\mathbf{x}-\mathbf{m})^tA(\mathbf{x}-\mathbf{m})=\mathbf{x}^tA\mathbf{x}-2\mathbf{m}^tA\mathbf{x}+\mathbf{m}^tA\mathbf{m}\qquad(A\text{ simmetrica})$$
Se $A$ è **la stessa per tutte le classi**, il termine $\mathbf{x}^tA\mathbf{x}$ è uguale per tutti e **si cancella** nei confronti → resta una funzione **lineare** di $\mathbf{x}$.

---

## 5. Geometria: iperpiani e iperquadriche ⚠️
*Usato in [[01 Introduzione, MDM e Box classifier]], [[04 Funzioni discriminanti Gaussiane]].*

### 5.1 Iperpiano
L'insieme dei punti che soddisfano
$$\mathbf{w}^t\mathbf{x}+w_0=0$$
è un **iperpiano**: una retta in 2-D, un piano in 3-D, ecc.
- $\mathbf{w}$ è il **vettore normale**: perpendicolare all'iperpiano.
- $w_0$ sposta l'iperpiano (se $w_0=0$ passa per l'origine).
- Forma equivalente: $\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$ → l'iperpiano **passa per $\mathbf{x}_0$** ed è **ortogonale a $\mathbf{w}$**.
- Il segno di $\mathbf{w}^t\mathbf{x}+w_0$ dice da che **lato** sta $\mathbf{x}$.

> [!example] Esempio
> $\mathbf{w}=(1,1)$, $w_0=-2$: retta $x_1+x_2=2$. Il punto $(3,3)$ dà $+4$ (lato positivo), $(0,0)$ dà $-2$ (lato negativo). La normale $(1,1)$ punta verso il lato positivo.

### 5.2 Asse di un segmento
L'insieme dei punti **equidistanti** da $\mathbf{m}_1$ e $\mathbf{m}_2$:
$$\lVert\mathbf{x}-\mathbf{m}_1\rVert^2=\lVert\mathbf{x}-\mathbf{m}_2\rVert^2\iff(\mathbf{m}_1-\mathbf{m}_2)^t\left(\mathbf{x}-\tfrac{\mathbf{m}_1+\mathbf{m}_2}{2}\right)=0$$
È l'iperpiano **perpendicolare** al segmento $\mathbf{m}_1\mathbf{m}_2$ passante per il suo **punto medio**. È la frontiera del classificatore MDM.

### 5.3 Iperquadrica
L'insieme $\mathbf{x}^t\mathbf{W}\mathbf{x}+\mathbf{w}^t\mathbf{x}+w_0=0$ è una **iperquadrica**: in 2-D una **conica** (ellisse, parabola, iperbole, coppia di rette), in 3-D ellissoidi, paraboloidi, iperboloidi… È la frontiera tra due Gaussiane con covarianze **diverse**.

---

## 6. Valore atteso di un costo
*Usato in [[03 Teoria del rischio minimo]] e [[07 Errore di generalizzazione e cross-validation]].*

Se una grandezza vale $c_j$ con probabilità $p_j$, il suo **valore atteso** è $\sum_j c_jp_j$ (media pesata). Il **rischio condizionato** è esattamente questo: costo dell'azione per ogni possibile classe vera, pesato con la posterior di quella classe.

> [!example] Esempio
> Se esco senza ombrello: costo 10 se piove, 0 se non piove. $P(\text{pioggia})=0.3$. Costo atteso $=10\cdot0.3+0\cdot0.7=3$.
> Se prendo l'ombrello: costo 1 (fastidio) in entrambi i casi → costo atteso 1. **Prendo l'ombrello** anche se "probabilmente non piove".

Nel continuo la somma diventa un integrale: $E\{L\}=\int L\,p\,d\mathbf{x}$ (così nascono $R^*$ e $R(\alpha)$).

---

## 7. Entropia (per i Decision Trees)
*Usata in [[05 Decision Trees e impurità]].*

Per una variabile discreta con probabilità $P_1,\dots,P_C$:
$$H=-\sum_j P_j\log_2P_j\quad[\text{bit}],\qquad 0\log_20:=0$$
Misura l'**incertezza**: quanti bit servono in media per comunicare l'esito.

| Distribuzione | $H$ |
|---|---|
| $(1,0)$: certo | 0 |
| $(\frac12,\frac12)$: moneta | 1 bit |
| $(\frac14,\frac34)$ | $-\frac14\log_2\frac14-\frac34\log_2\frac34=0.5+0.311=0.811$ |
| $(\frac14,\frac14,\frac14,\frac14)$ | 2 bit |

Ricorda: $\log_2x=\ln x/\ln2$; $\log_2\frac12=-1$, $\log_2\frac14=-2$, $\log_2\frac34\approx-0.415$.

---

## 8. Test d'ipotesi in 5 minuti ⚠️
*Usato in [[09 Confronto tra classificatori - T-test e McNemar]].*

### 8.1 La logica
1. Formulo un'**ipotesi nulla** $H_0$ ("non c'è differenza") e un'**alternativa** $H_1$ ("c'è differenza").
2. Calcolo dai dati una **statistica** (un numero) la cui distribuzione è **nota se $H_0$ è vera**.
3. Se il valore osservato è **troppo estremo** per quella distribuzione (cade nella coda che ha probabilità $\le\alpha$), **rifiuto** $H_0$.
4. $\alpha$ = **livello di significatività** (tipicamente 5%) = probabilità di rifiutare $H_0$ quando è vera (falso allarme). $1-\alpha$ = **livello di confidenza** (95%).
5. Il **valore critico** è la soglia oltre la quale rifiuto.

> [!warning] Asimmetria
> "Non rifiuto $H_0$" **non** significa "ho dimostrato che $H_0$ è vera": significa solo che i dati non bastano per dire il contrario.

### 8.2 Una coda o due code
- **Due code** (two-tailed): $H_1$ = "diversi", in qualunque verso. Rifiuto se $\lvert T\rvert>T_c$, con $\alpha/2$ in ciascuna coda.
- **Una coda**: $H_1$ = "C1 **meglio** di C2". Tutta $\alpha$ in una coda.

### 8.3 Test appaiato (paired)
Due classificatori valutati **sulle stesse partizioni** (stessi fold o stesso test set): lavoro sulle **differenze** fold per fold. Toglie la variabilità dovuta a "fold facile/difficile", perché colpisce entrambi.

### 8.4 Distribuzione t di Student
Se $\Delta_1,\dots,\Delta_k$ sono Gaussiani con media $\mu$, allora
$$T=\frac{\bar\Delta-\mu}{s/\sqrt k}\quad\text{segue una }t\text{ con }k-1\text{ gradi di libertà}$$
dove $s$ è la deviazione standard campionaria (divisa per $k-1$). Assomiglia a una Gaussiana standard ma con **code più pesanti** (poca informazione con pochi campioni); per $k\to\infty$ diventa Gaussiana.

| df | 1 | 2 | 4 | 9 | 29 | $\infty$ |
|---|---|---|---|---|---|---|
| $T_c$ (2 code, $\alpha=5\%$) | 12.71 | 4.30 | 2.78 | 2.26 | 2.05 | 1.96 |

### 8.5 Distribuzione chi quadro
Se $Z\sim\mathcal N(0,1)$ allora $Z^2\sim\chi^2_1$ (chi quadro con 1 grado di libertà). Il valore critico al 95% è $3.84=1.96^2$.

---

## 9. Concetti di ML che il capitolo dà per scontati
### 9.1 Parametrico vs non parametrico
- **Parametrico**: assumo una forma per le classi (es. Gaussiana) e stimo pochi parametri. MDM, Box, Bayes Gaussiano.
- **Non parametrico**: non assumo una forma. K-NN, Parzen ([[00 Indice Chapter 2|Chapter 2]]), Decision Trees, reti neurali, SVM.

### 9.2 Training, validation, test
- **Training set**: per stimare i parametri (medie, covarianze, split dell'albero…).
- **Validation set**: per scegliere gli **iperparametri** (es. profondità dell'albero, $k$ del K-NN).
- **Test set**: mai toccato prima, per stimare l'accuratezza **finale**.
Usare il test set per scegliere qualcosa = barare: la stima diventa ottimistica.

### 9.3 Overfitting
Ripasso da [[00a Prerequisiti Chapter 2#8.6 Overfitting e underfitting|prereq. Ch. 2]] e [[01 Introduzione e Hughes Effect|Hughes effect]]: un modello troppo complesso (albero profondissimo) impara il **rumore** del training: errore di training ≈ 0, errore di test alto.

### 9.4 Algoritmo greedy
Un algoritmo **greedy** (goloso) fa a ogni passo la scelta **localmente** migliore senza tornare indietro. Veloce, ma non garantisce l'ottimo globale (come SFS nel [[04 Strategie di ricerca - SFS e SBS|Chapter 3]]). La costruzione di un Decision Tree è greedy.

---

## 10. Mini-dizionario inglese → italiano
| Inglese (slide) | Italiano |
|---|---|
| supervised classification | classificazione supervisionata |
| barycenter / class prototype | baricentro / prototipo della classe |
| minimum-distance-to-means (MDM) | minima distanza dalle medie |
| decision region / boundary | regione / frontiera di decisione |
| posterior / prior / likelihood / evidence | a posteriori / a priori / verosimiglianza / evidenza |
| average probability of error | probabilità media d'errore |
| cost (loss) matrix | matrice dei costi (delle perdite) |
| conditional risk / Bayes risk | rischio condizionato / rischio di Bayes |
| discriminant function | funzione discriminante |
| threshold / bias | soglia |
| hyperplane / hyperquadric | iperpiano / iperquadrica |
| nominal data | dati nominali (categorie senza ordine) |
| root / leaf node / branch | radice / foglia / ramo |
| split / impurity | divisione / impurità |
| stopped splitting (pre-pruning) / pruning (post-pruning) | arresto anticipato / potatura |
| generalization error | errore di generalizzazione |
| hypothesis space / target space | spazio delle ipotesi / spazio obiettivo |
| expected risk / empirical risk | rischio atteso / rischio empirico |
| hold-out / k-fold / leave-one-out | test separato / k partizioni / lascia-uno-fuori |
| confusion matrix | matrice di confusione |
| false alarm / missed alarm | falso allarme / mancato allarme |
| recall / sensitivity / specificity | richiamo / sensibilità / specificità |
| ROC (Receiver Operating Characteristic) / AUC | curva ROC / area sotto la curva |
| null hypothesis / critical value | ipotesi nulla / valore critico |
| degrees of freedom | gradi di libertà |
| contingency table | tabella di contingenza |

---

## 11. Checklist: sei pronto?
> [!question]- Perché per confrontare le posterior basta confrontare $P(\omega_i)p(\mathbf{x}\mid\omega_i)$?
> Perché il denominatore $p(\mathbf{x})$ è lo stesso per tutte le classi.

> [!question]- Posso usare $\ln g_i$ al posto di $g_i$ per decidere? Perché?
> Sì: il logaritmo è monotono crescente, non cambia quale $g_i$ è il più grande.

> [!question]- Cosa rappresenta $\mathbf{w}$ nell'iperpiano $\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$?
> Il vettore normale: l'iperpiano è perpendicolare a $\mathbf{w}$ e passa per $\mathbf{x}_0$.

> [!question]- Quanto vale la distanza di Mahalanobis se $\Sigma=\sigma^2I$?
> $\lVert\mathbf{x}-\mathbf{m}\rVert^2/\sigma^2$: la distanza euclidea al quadrato riscalata.

> [!question]- Entropia di un nodo con 3 campioni di una classe e 1 dell'altra?
> $H(\frac34,\frac14)\approx0.811$ bit.

> [!question]- Cosa significa "rifiuto $H_0$ al 5%"?
> Che, se $H_0$ fosse vera, un valore così estremo della statistica avrebbe probabilità ≤ 5%.

> [!question]- Differenza tra validation set e test set?
> Il validation serve a scegliere gli iperparametri; il test solo a stimare l'accuratezza finale.
