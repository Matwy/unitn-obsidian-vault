---
date: 2026/09/21
tags:
  - ML/modulo1
  - ML/chapter2
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 2
[[00 Indice Chapter 2|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 2 usa tre "lingue": **probabilità**, **algebra lineare** (vettori e matrici) e un po' di **analisi** (derivate, log, integrali). Le slide danno per scontato che tu le conosca già.
> Qui trovi **solo quello che serve davvero**, spiegato da zero e con esempi numerici. Ogni sezione indica **dove viene usata** negli appunti.
>
> **Ordine consigliato**: leggi le sezioni 1→8 in ordine, facendo gli esempi a mano con carta e penna. Poi passa a [[01 Introduzione e PDF Estimation]].

---

## 0. L'idea di tutto il capitolo, senza formule
Hai dei **dati** (es. le altezze di 100 persone). Sai che vengono da una qualche "legge" che dice quali valori sono frequenti e quali rari. Questa legge è la **pdf** $p(x)$, ma **non la conosci**.

Il capitolo spiega come **ricostruire $p(x)$ dai dati**. Ci sono due strade:
- **"Scommetto sulla forma"** (parametrico): "secondo me è una campana (Gaussiana), devo solo capire dove sta il centro e quanto è larga". → ML, Bayes, EM
- **"Non scommetto niente"** (non parametrico): "guardo dove i dati sono fitti e dove sono radi". → K-NN, Parzen (in pratica sono istogrammi "furbi")

Tutto il resto sono dettagli di queste due idee.

---

## 1. Notazione: come leggere le formule
Il primo ostacolo spesso sono i simboli, non i concetti. Ecco quelli del capitolo.

| Simbolo | Si legge | Significa |
|---|---|---|
| $x$ | "x" | un numero (una feature) |
| $\mathbf{x}$ (grassetto) | "vettore x" | un elenco di numeri: $\mathbf{x}=(x_1,\dots,x_n)$, es. (altezza, peso) |
| $n$ | | numero di **feature** (dimensioni) di ogni campione |
| $N$ | | numero di **campioni** (dati) che hai |
| $\mathbf{x}_k$ | "x con k" | il **k-esimo campione** del dataset |
| $X=\{\mathbf{x}_1,\dots,\mathbf{x}_N\}$ | | **tutto il dataset** |
| $\theta$ | "theta" | i **parametri** del modello (es. media e varianza) |
| $\hat\theta$ | "theta cappello" | una **stima** di $\theta$ (calcolata dai dati). Il cappello = "stimato" |
| $\bar x$ | "x barrato" | una **media** |
| $\sum_{k=1}^N a_k$ | "sommatoria" | $a_1+a_2+\dots+a_N$ |
| $\prod_{k=1}^N a_k$ | "produttoria" | $a_1\cdot a_2\cdots a_N$ |
| $p(\mathbf{x}\mid\theta)$ | "p di x dato theta" | densità di $\mathbf{x}$ **supponendo di conoscere** $\theta$ |
| $E\{\cdot\}$ | "valore atteso" | la **media teorica** (sezione 3) |
| $\mathbf{x}^t$ | "x trasposto" | il vettore girato da colonna a riga (sezione 5) |
| $\Sigma$ | "sigma maiuscola" | **matrice di covarianza** (attenzione: non è la sommatoria!) |
| $\lvert\Sigma\rvert$ | | **determinante** di $\Sigma$ |
| $\lVert\mathbf{x}\rVert$ | "norma di x" | **lunghezza** del vettore = distanza dall'origine |
| $\arg\max_\theta f(\theta)$ | "arg max" | il **valore di $\theta$** che rende $f$ massima (non il massimo stesso!) |
| $\sim$ | "è distribuito come" | $x\sim\mathcal{N}(\mu,\sigma^2)$ = "$x$ segue una Gaussiana" |
| $\mathcal{N}(\mu,\sigma^2)$ | "normale" | Gaussiana con media $\mu$ e varianza $\sigma^2$ |
| $\forall$ | "per ogni" | |
| $\in$ | "appartiene a" | $\mathbf{x}\in R$ = il punto sta nella regione $R$ |
| $\mathbb{R}^n$ | "R enne" | lo spazio dei vettori con $n$ componenti |
| $\lim_{N\to+\infty}$ | "limite per N che tende a infinito" | "cosa succede se ho **tantissimi** dati" |
| $\nabla_\theta$ | "gradiente rispetto a theta" | vettore delle derivate (sezione 7) |
| $*$ | "convoluzione" | "sfocatura" di una funzione con un'altra (sezione 7) |

> [!example] Esempio di lettura
> $\hat\theta=\arg\max_\theta\prod_{k=1}^N p(\mathbf{x}_k\mid\theta)$
>
> "La stima di theta è il valore di theta che rende massimo il prodotto, su tutti i campioni, della densità di ogni campione supponendo che il parametro sia theta."
> In parole povere: **scegli i parametri che rendono i tuoi dati più "probabili"**.

> [!example] argmax vs max
> $f(\theta)=-(\theta-3)^2+10$. Il **max** è $10$; l'**argmax** è $3$ (il punto in cui si raggiunge). Nel capitolo ci interessa quasi sempre l'**argmax**.

---

## 2. Probabilità di base
*Usata ovunque, in particolare in [[02 Stima parametrica e bontà dello stimatore]] e [[05 Stima Bayesiana]].*

### 2.1 Variabile aleatoria
Una quantità il cui valore **dipende dal caso**: il risultato di un dado, l'altezza di una persona presa a caso, il rumore di un sensore.
- **Discreta**: assume valori separati (dado: 1,…,6).
- **Continua**: assume qualunque valore reale (altezza: 172.35 cm…).

### 2.2 Probabilità vs densità (pdf) ⚠️ concetto chiave
Per una variabile **discreta** ogni valore ha una probabilità: $P(\text{dado}=3)=1/6$.

Per una variabile **continua** la probabilità di un valore **esatto** è 0 (qual è la probabilità che tu sia alto *esattamente* 172.000000… cm? Zero). Si usa allora la **densità di probabilità** $p(x)$ (**pdf**, *probability density function*):

> [!important] La regola d'oro della pdf
> **La probabilità è l'AREA sotto la curva**, non l'altezza della curva.
> $$P(a\le x\le b)=\int_a^b p(x)\,dx$$

Proprietà di una pdf:
1. $p(x)\ge 0$ sempre
2. **Area totale = 1**: $\int_{-\infty}^{+\infty}p(x)\,dx=1$ (qualcosa deve pur succedere)
3. $p(x)$ **può essere maggiore di 1**! (Una campana molto stretta è molto alta, ma l'area resta 1.)

**Intuizione**: $p(x)$ alta = "qui ci sono tanti dati"; $p(x)$ bassa = "qui ce ne sono pochi". Se hai un istogramma molto fine e normalizzato (area 1), quello **è** una stima della pdf.

> [!example] Da area a probabilità "in un intervallino"
> Se l'intervallo è piccolo (larghezza $V$) e $p$ è quasi costante lì dentro:
> $$P(x\in\text{intervallino})\approx p(x)\cdot V$$
> (area di un rettangolo = altezza × base). **Questa è esattamente la formula da cui partono K-NN e Parzen** ([[06 Stima non parametrica e K-NN]]).

### 2.3 Probabilità congiunta, marginale, condizionata
Esempio: estraggo una persona a caso; $A$ = "è alta", $B$ = "gioca a basket".
- **Congiunta** $p(A,B)$: probabilità che succedano **entrambe**.
- **Marginale** $p(A)$: probabilità di $A$ **ignorando** $B$. Si ottiene "sommando via" l'altra: $p(A)=\sum_B p(A,B)$ (continuo: $\int p(a,b)\,db$).
- **Condizionata** $p(A\mid B)$: probabilità di $A$ **sapendo che** $B$ è vero.

$$p(A\mid B)=\frac{p(A,B)}{p(B)}\qquad\Longleftrightarrow\qquad p(A,B)=p(A\mid B)\,p(B)$$

> [!example] Esempio
> In una classe di 100 persone: 30 alte, 10 giocano a basket, 8 sono alte **e** giocano a basket.
> - $p(\text{alto})=0.30$
> - $p(\text{alto},\text{basket})=0.08$
> - $p(\text{alto}\mid\text{basket})=0.08/0.10=0.8$ → tra chi gioca a basket, l'80% è alto.

**Dove si usa**: $p(\mathbf{x}\mid\theta)$ = "densità dei dati **se** i parametri fossero $\theta$". In EM: $p(X,Y\mid\theta)=p(Y\mid X,\theta)\,p(X\mid\theta)$ è proprio la regola sopra.

### 2.4 Indipendenza e iid ⚠️
$A$ e $B$ sono **indipendenti** se sapere $B$ non cambia niente su $A$: $p(A\mid B)=p(A)$. Allora:
$$p(A,B)=p(A)\,p(B)$$
**La congiunta diventa un prodotto.**

**iid** = *independent and identically distributed*: tutti i campioni vengono **dalla stessa pdf** e **non si influenzano** tra loro (es. lanci ripetuti dello stesso dado). Conseguenza fondamentale:
$$p(X\mid\theta)=p(\mathbf{x}_1,\dots,\mathbf{x}_N\mid\theta)=\prod_{k=1}^N p(\mathbf{x}_k\mid\theta)$$
**Questa è la likelihood**: è un prodotto proprio perché i dati sono iid.

### 2.5 Teorema di Bayes ⚠️
Dalla regola della condizionata scritta in due modi ($p(A,B)=p(A\mid B)p(B)=p(B\mid A)p(A)$):
$$p(A\mid B)=\frac{p(B\mid A)\,p(A)}{p(B)}$$

Serve a **"girare" la condizionata**: so quanto è probabile l'effetto data la causa, voglio la causa dato l'effetto.

> [!example] Esempio classico (fallo a mano!)
> Una malattia colpisce l'1% delle persone. Un test la trova nel 90% dei malati, ma dà "positivo" anche al 5% dei sani. Sei positivo: che probabilità hai di essere malato?
> - $p(M)=0.01$ (**prior**: cosa sapevo prima del test)
> - $p(+\mid M)=0.9$ (**likelihood**)
> - $p(+)=p(+\mid M)p(M)+p(+\mid S)p(S)=0.9\cdot0.01+0.05\cdot0.99=0.0585$
> - $p(M\mid +)=\dfrac{0.9\cdot0.01}{0.0585}\approx 0.15$ (**posterior**)
>
> Solo 15%! La prior bassa "pesa" molto. **Tieni in mente questo esempio**: la stima Bayesiana è identica, con $\theta$ al posto di "malato" e i dati $X$ al posto di "+":
> $$p(\theta\mid X)=\frac{p(X\mid\theta)\,p(\theta)}{p(X)}\qquad\text{posterior}=\frac{\text{likelihood}\times\text{prior}}{\text{normalizzazione}}$$

Il denominatore $p(X)$ **non dipende da $\theta$**: serve solo a far venire area 1. Per questo nelle slide viene nascosto in una costante $\alpha$ ("normalization factor").

---

## 3. Valore atteso, varianza, covarianza
*Usati in [[02 Stima parametrica e bontà dello stimatore]], [[04 Modelli statistici e modello Gaussiano]].*

### 3.1 Valore atteso $E\{x\}$
La **media teorica**: il valore medio che otterresti ripetendo l'esperimento infinite volte.
- Discreto: $E\{x\}=\sum_x x\,P(x)$ → dado: $(1+2+\dots+6)/6=3.5$
- Continuo: $E\{x\}=\int x\,p(x)\,dx$

**Proprietà (linearità)**: $E\{ax+b\}=aE\{x\}+b$, $E\{x+y\}=E\{x\}+E\{y\}$.

La **media campionaria** $\bar x=\frac1N\sum_k x_k$ è quella che calcoli sui dati: è una **stima** di $E\{x\}$.

### 3.2 Varianza e deviazione standard
Quanto i valori sono **sparpagliati** attorno alla media:
$$\operatorname{var}\{x\}=\sigma^2=E\{(x-\mu)^2\}=E\{x^2\}-\mu^2$$
- $\sigma=\sqrt{\sigma^2}$ = **deviazione standard**, nella stessa unità di misura di $x$.
- Varianza piccola = dati concentrati; grande = dati dispersi.

> [!example] Esempio
> Dati $\{2,3,4\}$: media $3$; scarti al quadrato $1,0,1$; varianza $=2/3\approx0.67$; $\sigma\approx0.82$.

### 3.3 Covarianza (due variabili)
Misura se due variabili **crescono insieme**:
$$\operatorname{cov}(x,y)=E\{(x-\mu_x)(y-\mu_y)\}$$
- $>0$: quando una è sopra la media, anche l'altra tende a esserlo (altezza e peso).
- $<0$: una sale, l'altra scende.
- $=0$: nessuna relazione **lineare** (se sono indipendenti, la covarianza è 0).

### 3.4 Matrice di covarianza $\Sigma$
Con un vettore di $n$ feature si mettono tutte le varianze e covarianze in una tabella $n\times n$:
$$\Sigma=\begin{pmatrix}\operatorname{var}(x_1)&\operatorname{cov}(x_1,x_2)\\\operatorname{cov}(x_2,x_1)&\operatorname{var}(x_2)\end{pmatrix}$$
- Sulla **diagonale**: le varianze.
- **Fuori diagonale**: le covarianze.
- È **simmetrica** ($\operatorname{cov}(x_1,x_2)=\operatorname{cov}(x_2,x_1)$).
- Se le feature sono **indipendenti** → fuori diagonale tutto 0 → **matrice diagonale**.

> [!example] Esempio da fare a mano
> Punti $(1,2),(2,4),(3,6)$. Media $\mathbf{m}=(2,4)$.
> Scarti: $(-1,-2),(0,0),(1,2)$.
> - $\operatorname{var}(x_1)=(1+0+1)/3=2/3$
> - $\operatorname{var}(x_2)=(4+0+4)/3=8/3$
> - $\operatorname{cov}=((-1)(-2)+0+(1)(2))/3=4/3$ → **positiva**: crescono insieme (infatti $x_2=2x_1$).
> $$\Sigma=\begin{pmatrix}2/3&4/3\\4/3&8/3\end{pmatrix}$$
> In forma compatta è $\Sigma=\frac1N\sum_k(\mathbf{x}_k-\mathbf{m})(\mathbf{x}_k-\mathbf{m})^t$: la formula della stima ML di [[04 Modelli statistici e modello Gaussiano|slide 31]]!

---

## 4. La Gaussiana (distribuzione normale)
*Il modello protagonista: [[03 Maximum Likelihood Estimation]], [[04 Modelli statistici e modello Gaussiano]], [[05 Stima Bayesiana]], [[08 EM Algorithm]].*

### 4.1 Caso 1-D
$$p(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$
Come leggerla pezzo per pezzo:
- $(x-\mu)^2$: **quanto sei lontano dal centro** (al quadrato, quindi sempre ≥ 0).
- diviso $2\sigma^2$: la distanza viene misurata "in unità di $\sigma$".
- $\exp(-\dots)$: più sei lontano, più il valore crolla verso 0 → **forma a campana**.
- $\frac{1}{\sigma\sqrt{2\pi}}$: solo una costante perché l'area venga 1.

Parametri: $\mu$ = **dove sta il centro**, $\sigma$ = **quanto è larga**.
Regola 68–95–99.7: il 68% dei dati sta entro $\mu\pm\sigma$, il 95% entro $\pm2\sigma$, il 99.7% entro $\pm3\sigma$.

### 4.2 Caso n-D (multivariata)
$$p(\mathbf{x})=\frac{1}{(2\pi)^{n/2}\lvert\Sigma\rvert^{1/2}}\exp\left[-\frac12(\mathbf{x}-\mathbf{m})^t\Sigma^{-1}(\mathbf{x}-\mathbf{m})\right]$$
È **la stessa formula** del caso 1-D "tradotta in vettori":

| 1-D | n-D |
|---|---|
| $\mu$ (numero) | $\mathbf{m}$ (vettore delle medie) |
| $\sigma^2$ (numero) | $\Sigma$ (matrice di covarianza) |
| $\frac{(x-\mu)^2}{\sigma^2}$ | $(\mathbf{x}-\mathbf{m})^t\Sigma^{-1}(\mathbf{x}-\mathbf{m})$ |
| $\sigma$ nel denominatore | $\lvert\Sigma\rvert^{1/2}$ |

In 2-D è una **collina**; le "curve di livello" (come sulle cartine geografiche) sono **ellissi**. $\mathbf{m}$ dice dove sta la cima, $\Sigma$ dice quanto è larga e **in che direzione è inclinata** (sezione 5.5).

---

## 5. Algebra lineare: vettori e matrici
*Serve per leggere la Gaussiana multivariata: [[04 Modelli statistici e modello Gaussiano]].*

### 5.1 Vettori e trasposta
Per convenzione un vettore è una **colonna**. La trasposta $^t$ lo fa diventare una **riga**:
$$\mathbf{x}=\begin{pmatrix}1\\2\end{pmatrix},\qquad \mathbf{x}^t=(1\;\;2)$$

### 5.2 Prodotto scalare e norma
- $\mathbf{x}^t\mathbf{y}=x_1y_1+x_2y_2+\dots$ → un **numero**.
- $\lVert\mathbf{x}\rVert=\sqrt{\mathbf{x}^t\mathbf{x}}$ = **lunghezza**. $\lVert\mathbf{x}-\mathbf{y}\rVert$ = **distanza euclidea** tra due punti (usata in K-NN e nel kernel Gaussiano).

> [!example] Esempio
> $\mathbf{x}=(1,2)$, $\mathbf{y}=(4,6)$: $\lVert\mathbf{x}-\mathbf{y}\rVert=\sqrt{9+16}=5$.

### 5.3 Riga × colonna vs colonna × riga
- $\mathbf{x}^t\mathbf{x}$ (riga × colonna) = **numero**
- $\mathbf{x}\mathbf{x}^t$ (colonna × riga) = **matrice** $n\times n$
$$\begin{pmatrix}1\\2\end{pmatrix}(1\;\;2)=\begin{pmatrix}1&2\\2&4\end{pmatrix}$$
Per questo $(\mathbf{x}-\mathbf{m})(\mathbf{x}-\mathbf{m})^t$ nella covarianza produce una **matrice**.

### 5.4 Forma quadratica $\mathbf{x}^tA\mathbf{x}$
Riga × matrice × colonna = **un numero**. È una "distanza al quadrato" pesata dalla matrice.
> [!example] Esempio
> Con $A=I$ (identità) e $\mathbf{x}=(1,2)$: $\mathbf{x}^tI\mathbf{x}=1+4=5=\lVert\mathbf{x}\rVert^2$.
> Con $A=\begin{pmatrix}1/4&0\\0&1\end{pmatrix}$: $\frac{1}{4}\cdot1+1\cdot4=4.25$ → la prima coordinata "conta meno".

Nella Gaussiana, $(\mathbf{x}-\mathbf{m})^t\Sigma^{-1}(\mathbf{x}-\mathbf{m})$ è la **distanza dal centro misurata tenendo conto di quanto sono dispersi i dati** in ogni direzione (si chiama *distanza di Mahalanobis*). In una direzione dove i dati sono molto sparpagliati, allontanarsi "costa poco".

### 5.5 Inversa, determinante, autovalori e autovettori
- **Inversa** $A^{-1}$: la matrice tale che $AA^{-1}=I$. È l'analogo di "dividere per $\sigma^2$".
- **Determinante** $\lvert A\rvert$: un numero che misura quanto la matrice "gonfia" le aree/volumi. Per $\Sigma$: grande = dati molto sparpagliati.
- **Matrice diagonale**: numeri solo sulla diagonale. Inversa e determinante sono facilissimi: $\operatorname{diag}(a,b)^{-1}=\operatorname{diag}(1/a,1/b)$, $\lvert\operatorname{diag}(a,b)\rvert=ab$.

**Autovettori e autovalori** ⚠️ Un **autovettore** $\mathbf{e}$ di $A$ è una direzione che la matrice **non ruota**, ma solo allunga o accorcia; l'**autovalore** $\lambda$ è il fattore di allungamento:
$$A\mathbf{e}=\lambda\mathbf{e}$$
> [!example] Esempio (verificalo moltiplicando)
> $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$
> - $\mathbf{e}_1=(1,1)$: $A\mathbf{e}_1=(3,3)=3\,\mathbf{e}_1$ → $\lambda_1=3$
> - $\mathbf{e}_2=(1,-1)$: $A\mathbf{e}_2=(1,-1)=1\,\mathbf{e}_2$ → $\lambda_2=1$

**Perché ci interessano**: per una matrice di covarianza,
- gli **autovettori** sono le **direzioni degli assi dell'ellisse** della Gaussiana;
- gli **autovalori** dicono **quanto sono dispersi i dati** lungo ciascun asse (il semiasse è proporzionale a $\sqrt\lambda$).

Nell'esempio sopra (se fosse una $\Sigma$): i dati sono allungati lungo la diagonale $(1,1)$ (varianza 3) e stretti lungo $(1,-1)$ (varianza 1) → un'ellisse inclinata di 45°.

**Semidefinita positiva**: $\mathbf{x}^t\Sigma\mathbf{x}\ge0$ per ogni $\mathbf{x}$ ⇔ tutti gli autovalori $\ge0$. Ha senso: una varianza non può essere negativa.

---

## 6. Logaritmo ed esponenziale
*Usati in tutta la parte su ML e EM.*

Proprietà da sapere a memoria:
| Proprietà | Perché serve |
|---|---|
| $\ln(ab)=\ln a+\ln b$ | trasforma la likelihood (**prodotto**) in una **somma** |
| $\ln\prod_k a_k=\sum_k\ln a_k$ | idem, con tanti termini |
| $\ln(e^{y})=y$ | "cancella" l'esponenziale della Gaussiana |
| $\ln(a^b)=b\ln a$ | |
| $\ln$ è **crescente** | se $a>b$ allora $\ln a>\ln b$ ⇒ **il massimo di $f$ e di $\ln f$ sta nello stesso punto** |
| $e^{a}e^{b}=e^{a+b}$ | per moltiplicare Gaussiane (stima Bayesiana) |

> [!example] Log di una Gaussiana
> $\ln\left[\frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}\right]=-\ln(\sigma\sqrt{2\pi})-\frac{(x-\mu)^2}{2\sigma^2}$
> Niente più esponenziali: è una **parabola** in $\mu$. Molto più facile da derivare.

Perché anche per motivi pratici: moltiplicare 1000 numeri tipo 0.01 dà $10^{-2000}$, che il computer arrotonda a 0. Sommare i log no.

---

## 7. Analisi: derivate, integrali, limiti
*Derivate → ML ed EM. Integrali → Bayes e pdf. Limiti → proprietà asintotiche, K-NN, Parzen.*

### 7.1 Derivata e ricerca del massimo ⚠️
La derivata $f'(\theta)$ è la **pendenza** della funzione. In un **massimo** (o minimo) la funzione è "piatta": **derivata = 0**.

Ricetta per trovare un argmax:
1. scrivi la funzione (di solito la log-likelihood);
2. derivala rispetto al parametro;
3. poni la derivata $=0$ e risolvi.

> [!example] La stima ML più semplice (fallo a mano!)
> Dati $\{2,3,4\}$, Gaussiana con $\sigma=1$, voglio stimare $\mu$.
> Log-likelihood (senza le costanti): $l(\mu)=-\frac12[(2-\mu)^2+(3-\mu)^2+(4-\mu)^2]$
> Derivata: $l'(\mu)=(2-\mu)+(3-\mu)+(4-\mu)=9-3\mu$
> Pongo $=0$: $\mu=3$ → **la media dei dati**. Questo è tutto il [[03 Maximum Likelihood Estimation|ML]]!

> [!example] Confronto numerico tra due candidati
> Stessi dati, confronta $\mu=3$ e $\mu=5$ (con $\ln(2\pi)\approx1.84$):
> - $\mu=3$: $l=-\frac32(1.84)-\frac12(1+0+1)\approx-3.76$
> - $\mu=5$: $l=-\frac32(1.84)-\frac12(9+4+1)\approx-9.76$
>
> $\mu=3$ ha log-likelihood più alta → "spiega meglio" i dati. È il grafico di [[02 Stima parametrica e bontà dello stimatore|slide 10]].

### 7.2 Derivate parziali e gradiente
Con più parametri $\theta=(\theta_1,\dots,\theta_r)$ si deriva rispetto a **uno alla volta**, tenendo fissi gli altri: $\frac{\partial f}{\partial\theta_i}$ (derivata parziale). Il **gradiente** $\nabla_\theta f$ è il vettore di tutte le derivate parziali. Massimo ⇒ $\nabla_\theta f=\mathbf{0}$.
Compare nella **Fisher information** (slide 14).

### 7.3 Integrale
- $\int_a^b f(x)\,dx$ = **area** sotto $f$ tra $a$ e $b$.
- Integrale "su tutto lo spazio dei parametri" ($\int\dots d\theta$) = **somma pesata su tutti i valori possibili** di $\theta$. Nella stima Bayesiana:
$$p(\mathbf{x}\mid X)=\int p(\mathbf{x}\mid\theta)\,p(\theta\mid X)\,d\theta$$
si legge: "**media** delle pdf possibili, ognuna pesata da quanto è credibile il suo $\theta$". È come un valore atteso.

### 7.4 Limiti ($N\to\infty$)
$\lim_{N\to+\infty}$ = "cosa succede con **tantissimi dati**". Le proprietà "asintotiche" rispondono alla domanda: *se avessi dati infiniti, lo stimatore darebbe la risposta giusta?*
- $\frac{1}{N}\to0$, $\sqrt N\to\infty$, $\frac{\sqrt N}{N}=\frac{1}{\sqrt N}\to0$ ← questo spiega perché $K=\sqrt N$ va bene nel K-NN ($K\to\infty$ ma $K/N\to0$).

### 7.5 Delta di Dirac $\delta(x)$
Un "picco infinitamente stretto e infinitamente alto" in $0$, con **area 1**. Pensalo come il limite di una Gaussiana con $\sigma\to0$. Proprietà: fare la convoluzione di una funzione con $\delta$ restituisce la funzione stessa.
Compare in: posterior Bayesiana che "diventa una delta" (slide 38) e kernel di Parzen con $h\to0$ (slide 60).

### 7.6 Convoluzione $f*g$ (solo l'intuizione)
"Fai scorrere $g$ sopra $f$ e fai una media pesata" → il risultato è una **versione sfocata** di $f$. Esempio: la sfocatura di una foto è una convoluzione con una piccola "macchia".
Nel capitolo: la media della stima di Parzen è $p$ sfocata dal kernel (slide 60). Kernel stretto = poca sfocatura.

---

## 8. Concetti di statistica e ML
*Il "perché" dietro [[02 Stima parametrica e bontà dello stimatore]], [[06 Stima non parametrica e K-NN]], [[07 Parzen Windows]].*

### 8.1 Parametro vs stima
- **Parametro** $\theta$: il valore **vero**, fisso, che non conosci (es. l'altezza media vera di tutti gli italiani).
- **Stima** $\hat\theta$: il numero che **calcoli dai tuoi dati** (media di 100 persone).
- Con un altro campione di 100 persone otterresti un'altra stima → **la stima è una variabile aleatoria**, ha una sua media e una sua varianza.

### 8.2 Bias e varianza: il bersaglio 🎯
Immagina di rifare la stima tante volte con dataset diversi e di segnare ogni risultato su un bersaglio (centro = valore vero):
| | Bassa varianza (colpi vicini tra loro) | Alta varianza (colpi sparsi) |
|---|---|---|
| **Basso bias** (centrati sul bersaglio) | ideale ✅ | giusto "in media" ma instabile |
| **Alto bias** (spostati) | preciso ma sbagliato | pessimo ❌ |

- **Bias** = errore **sistematico** (la media dei colpi non è al centro).
- **Varianza** = quanto i colpi sono **sparpagliati**.
- **Unbiased** = in media centri il bersaglio.
- **Efficiente** = hai la varianza più piccola possibile (il limite di Cramér-Rao dice qual è).
- **Consistente** = con infiniti dati **tutti** i colpi finiscono al centro.

### 8.3 Legge dei grandi numeri
Più dati hai, più la **frequenza osservata** si avvicina alla **probabilità vera**. Lanci una moneta 10 volte: magari 7 teste. 10000 volte: circa 50%.
Nel capitolo: $\hat P_R=K/N$ (frazione di campioni in una regione) si avvicina alla probabilità vera $P_R$.

### 8.4 Teorema del limite centrale
La **somma di tante variabili indipendenti** (con varianza finita) tende a una **Gaussiana**, qualunque sia la loro distribuzione di partenza. Per questo la Gaussiana è ovunque: l'errore di misura, per esempio, è la somma di tanti piccoli disturbi.

### 8.5 Dall'istogramma a K-NN e Parzen
Il modo più ingenuo di stimare una pdf è un **istogramma normalizzato**:
$$\hat p(x)=\frac{\text{n° campioni nella barra}}{N\cdot\text{larghezza barra}}=\frac{K}{NV}$$
> [!example] Esempio
> $N=100$ dati; nell'intervallo $[1,\,1.5]$ (larghezza $V=0.5$) ne cadono $K=20$.
> $\hat p\approx\frac{20}{100\cdot0.5}=0.4$

Il problema è **scegliere la larghezza**:
- barre **larghe** → stima liscia ma "sfocata" (alto bias);
- barre **strette** → stima piena di buchi e picchi (alta varianza).

**K-NN** e **Parzen** sono istogrammi migliorati: la "barra" è centrata sul punto che ti interessa invece di essere fissa. **Parzen** fissa la larghezza e conta i punti; **K-NN** fissa quanti punti vuole e allarga la finestra finché li trova.

### 8.6 Overfitting e underfitting
- **Overfitting**: il modello si adatta troppo ai dati specifici, compreso il rumore (Parzen con $h$ piccolissimo = un picco per ogni punto).
- **Underfitting**: il modello è troppo semplice e perde la struttura (Parzen con $h$ enorme = una sola collina piatta).

### 8.7 Variabile latente (nascosta)
Una variabile che influenza i dati ma **non osservi**. Esempio: hai le altezze di un gruppo di persone ma **non** il loro sesso; le altezze formano due "gobbe" (uomini e donne). Il sesso è la variabile latente. Stimare le due gobbe senza sapere chi è chi è esattamente il problema che risolve **EM** ([[08 EM Algorithm]]).

---

## 9. Mini-dizionario inglese → italiano
| Inglese (slide) | Italiano |
|---|---|
| sample / training sample | campione / campione di addestramento |
| feature | caratteristica, variabile misurata |
| pdf (probability density function) | funzione densità di probabilità |
| likelihood | verosimiglianza |
| estimate / estimator | stima / stimatore |
| unbiased / biased | non distorto / distorto |
| mean vector | vettore delle medie |
| covariance matrix | matrice di covarianza |
| prior / posterior | a priori / a posteriori |
| consistent | consistente |
| asymptotic | asintotico (per $N\to\infty$) |
| kernel / window | nucleo / finestra |
| mixture | miscuglio (somma pesata) di distribuzioni |
| latent variable / missing data | variabile nascosta / dati mancanti |
| eigenvalue / eigenvector | autovalore / autovettore |

---

## 10. Checklist: sei pronto?
Se sai rispondere a queste domande, puoi passare agli appunti del capitolo.

> [!question]- Perché $p(x)$ può essere maggiore di 1?
> Perché la probabilità è l'**area**, non l'altezza. Una campana stretta è alta ma ha comunque area 1.

> [!question]- Se i dati sono iid, come si scrive $p(X\mid\theta)$?
> Come prodotto: $\prod_k p(\mathbf{x}_k\mid\theta)$.

> [!question]- Scrivi il teorema di Bayes e dai un nome a ogni pezzo.
> $p(\theta\mid X)=\frac{p(X\mid\theta)p(\theta)}{p(X)}$: posterior = likelihood × prior / normalizzazione.

> [!question]- Cosa c'è sulla diagonale di Σ? E fuori?
> Varianze sulla diagonale, covarianze fuori. Feature indipendenti → Σ diagonale.

> [!question]- Cosa rappresentano autovettori e autovalori di Σ?
> Autovettori: direzioni degli assi dell'ellisse. Autovalori: dispersione lungo quegli assi.

> [!question]- Perché si massimizza il log invece della likelihood?
> Il log è crescente (stesso argmax), trasforma prodotti in somme e cancella gli esponenziali.

> [!question]- Come si trova l'argmax di una funzione?
> Si deriva e si pone la derivata uguale a 0.

> [!question]- Differenza tra bias e varianza di uno stimatore?
> Bias = errore sistematico medio; varianza = quanto la stima cambia da un dataset all'altro.

> [!question]- Da dove viene $\hat p=K/(NV)$?
> Probabilità ≈ densità × volume, e probabilità ≈ frazione di campioni $K/N$ ⇒ densità ≈ $K/(NV)$. È un istogramma.

> [!question]- Cos'è una variabile latente? Fai un esempio.
> Una variabile non osservata che influenza i dati: es. il sesso quando hai solo le altezze.
