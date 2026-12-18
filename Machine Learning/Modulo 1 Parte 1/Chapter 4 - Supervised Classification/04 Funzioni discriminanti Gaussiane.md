---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Funzioni discriminanti e caso Gaussiano
Slide: [[Machine Learning-Chapter-4.pdf#page=23|slide 23]] → [[Machine Learning-Chapter-4.pdf#page=42|slide 42]] · [[00 Indice Chapter 4|↑ Indice]]

## Funzioni discriminanti ([[Machine Learning-Chapter-4.pdf#page=23|slide 23]])
Un modo utile di rappresentare un classificatore è con $C$ **funzioni discriminanti** $g_i(\mathbf{x})$, $i=1,\dots,C$: il classificatore assegna $\mathbf{x}$ alla classe $\omega_i$ se
$$g_i(\mathbf{x})>g_j(\mathbf{x})\qquad\forall j\ne i$$
Queste funzioni dividono lo spazio delle feature in $C$ **regioni di decisione** $\Re_1,\dots,\Re_C$, separate da **frontiere di decisione** (dove i due $g$ più grandi sono uguali).

| Classificatore | Funzione discriminante |
|---|---|
| minimo **rischio** condizionato | $g_i(\mathbf{x})=-R(\alpha_i\mid\mathbf{x})$ |
| minimo **errore** (MAP) | $g_i(\mathbf{x})=P(\omega_i\mid\mathbf{x})$ |

> [!important] Nota della slide
> I risultati **non cambiano** se sostituiamo ogni $g_i(\mathbf{x})$ con $f(g_i(\mathbf{x}))$, dove $f(\cdot)$ è una funzione **monotona crescente** (es. il logaritmo). (→ [[00a Prerequisiti Chapter 4#3. Funzioni monotone e il trucco del logaritmo ⚠️|prerequisiti]])
>
> Quindi per MAP vanno bene tutte queste, equivalenti:
> $$g_i=P(\omega_i\mid\mathbf{x})\quad\equiv\quad g_i=p(\mathbf{x}\mid\omega_i)P(\omega_i)\quad\equiv\quad g_i=\ln p(\mathbf{x}\mid\omega_i)+\ln P(\omega_i)$$

## Discriminanti per classi Gaussiane ([[Machine Learning-Chapter-4.pdf#page=24|slide 24]])
Studiamo i discriminanti a **minimo errore** per $C$ classi con distribuzione **Gaussiana multivariata**:
$$p(\mathbf{x}\mid\omega_i)=\frac{1}{(2\pi)^{n/2}\lvert\Sigma_i\rvert^{1/2}}\exp\!\left[-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)\right]=\mathcal N(\mathbf{m}_i,\Sigma_i),\quad i=1,\dots,C$$
Con la forma logaritmica $g_i(\mathbf{x})=\ln p(\mathbf{x}\mid\omega_i)+\ln P(\omega_i)$:
$$\boxed{g_i(\mathbf{x})=-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)-\frac n2\ln2\pi-\frac12\ln\lvert\Sigma_i\rvert+\ln P(\omega_i)}$$

| Termine                                                                     | Significato                                                                                           |
| --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| $-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)$ | meno metà della **distanza di Mahalanobis** al quadrato: più sei vicino alla classe, più $g_i$ è alto |
| $-\frac n2\ln2\pi$                                                          | costante uguale per tutti → **si può togliere**                                                       |
| $-\frac12\ln\lvert\Sigma_i\rvert$                                           | penalizza le classi molto "larghe" (densità più bassa in media)                                       |
| $\ln P(\omega_i)$                                                           | premia le classi frequenti                                                                            |
Partendo da questa formula e andando a sostituire la matrice di covarianza con quella dei nostri dati possiamo trovare dei decision boundaries con forme diverse. primi due casi lineari il terzo no.

Tre casi, dal più semplice al più generale.

![[04 Discriminanti Gaussiani - tre casi.svg]]

---

## Caso 1 — Σᵢ = σ²I
Slide [[Machine Learning-Chapter-4.pdf#page=25|25–29]]. Feature **statisticamente indipendenti**, tutte con la **stessa varianza** $\sigma^2$, uguale per tutte le classi: le classi sono "sfere" della stessa dimensione.

### Discriminante lineare ([[Machine Learning-Chapter-4.pdf#page=25|slide 25]])
$$g_i(\mathbf{x})=\mathbf{w}_i^t\mathbf{x}+w_{i0}\qquad\text{(discriminante lineare)}$$
$$\begin{cases}\mathbf{w}_i=\dfrac{1}{\sigma^2}\mathbf{m}_i\\[2mm]w_{i0}=-\dfrac{1}{2\sigma^2}\mathbf{m}_i^t\mathbf{m}_i+\ln P(\omega_i)\qquad\text{(soglia / bias)}\end{cases}$$

**Derivazione** (non nelle slide): con $\Sigma_i=\sigma^2I$, $\lvert\Sigma_i\rvert$ è uguale per tutti (si toglie) e $\Sigma_i^{-1}=I/\sigma^2$:
$$g_i=-\frac{\lVert\mathbf{x}-\mathbf{m}_i\rVert^2}{2\sigma^2}+\ln P(\omega_i)=-\frac{\mathbf{x}^t\mathbf{x}-2\mathbf{m}_i^t\mathbf{x}+\mathbf{m}_i^t\mathbf{m}_i}{2\sigma^2}+\ln P(\omega_i)$$
$\mathbf{x}^t\mathbf{x}$ è uguale per tutte le classi → lo tolgo → resta $\frac{\mathbf{m}_i^t}{\sigma^2}\mathbf{x}-\frac{\mathbf{m}_i^t\mathbf{m}_i}{2\sigma^2}+\ln P(\omega_i)$ ✓.

Le **frontiere di decisione** sono le ipersuperfici $g_i(\mathbf{x})=g_j(\mathbf{x})$.

### Frontiera: iperpiano ortogonale alle medie ([[Machine Learning-Chapter-4.pdf#page=26|slide 26]])
$$\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$$
$$\begin{cases}\mathbf{w}=\mathbf{m}_i-\mathbf{m}_j\\[1mm]\mathbf{x}_0=\dfrac12(\mathbf{m}_i+\mathbf{m}_j)-\dfrac{\sigma^2}{\lVert\mathbf{m}_i-\mathbf{m}_j\rVert^2}\ln\dfrac{P(\omega_i)}{P(\omega_j)}\,(\mathbf{m}_i-\mathbf{m}_j)\end{cases}$$
L'**iperpiano** che separa $\Re_i$ e $\Re_j$ **passa per $\mathbf{x}_0$** ed è **ortogonale** al vettore $\mathbf{w}$, cioè alla retta che congiunge le medie.

Come si muove $\mathbf{x}_0$:
- **Priori uguali**: $\ln1=0$ → $\mathbf{x}_0$ è il **punto medio** → è esattamente il classificatore **MDM** ([[01 Introduzione, MDM e Box classifier|file 01]]).
- $P(\omega_i)>P(\omega_j)$: il termine sottratto è lungo $+(\mathbf{m}_i-\mathbf{m}_j)$, quindi $\mathbf{x}_0$ si sposta **verso $\mathbf{m}_j$**: la regione della classe più probabile **si allarga**.
- Lo spostamento è ∝ $\sigma^2/\lVert\mathbf{m}_i-\mathbf{m}_j\rVert^2$: se le classi sono strette e lontane, le priori contano poco.

> [!example] Esempio 1-D
> $m_1=0$, $m_2=4$, $\sigma^2=1$.
> - Priori uguali: $x_0=2$.
> - $P(\omega_1)=0.8$, $P(\omega_2)=0.2$: $x_0=2-\frac{1}{16}\ln4\cdot(0-4)=2+\frac{4\cdot1.386}{16}=2.35$. La frontiera si sposta verso $m_2$: $\Re_1$ si allarga ✓.

### Esempi grafici ([[Machine Learning-Chapter-4.pdf#page=27|slide 27–29]])
- **1-D** (slide 27): due campane di uguale larghezza. Con $P(\omega_1)=P(\omega_2)=0.5$ la soglia sta a metà; con $P(\omega_1)=0.7$, $P(\omega_2)=0.3$ la soglia si sposta verso $\omega_2$.
- **2-D** (slide 28): due "colline" circolari; la frontiera è una **retta** perpendicolare alla congiungente delle medie. Passando da $P(\omega_2)=0.5$ a $0.2$ la retta scivola verso $\omega_2$.
- **3-D** (slide 29): due sfere; la frontiera è un **piano**. Stesso effetto delle priori.

---

## Caso 2 — Σᵢ = Σ
Slide [[Machine Learning-Chapter-4.pdf#page=30|30–33]]. Tutte le classi hanno la **stessa covarianza** (arbitraria): stessa forma e orientazione (ellissoidi uguali), centri diversi.

### Discriminante lineare ([[Machine Learning-Chapter-4.pdf#page=30|slide 30]])
$$g_i(\mathbf{x})=\mathbf{w}_i^t\mathbf{x}+w_{i0}\qquad\begin{cases}\mathbf{w}_i=\Sigma^{-1}\mathbf{m}_i\\[1mm]w_{i0}=-\dfrac12\mathbf{m}_i^t\Sigma^{-1}\mathbf{m}_i+\ln P(\omega_i)\end{cases}$$
Ancora **lineare**: nell'espansione della forma quadratica il termine $\mathbf{x}^t\Sigma^{-1}\mathbf{x}$ è comune a tutte le classi e si cancella (→ [[00a Prerequisiti Chapter 4#4.2 Espandere una forma quadratica|prerequisiti]]); anche $\ln\lvert\Sigma\rvert$ è comune.

Con **priori uguali** è il classificatore a **minima distanza di Mahalanobis**: assegno $\mathbf{x}$ alla media più vicina, misurando la distanza con $\Sigma^{-1}$ (→ [[00a Prerequisiti Chapter 4#4.1 Distanza di Mahalanobis|prerequisiti]]).

### Frontiera: iperpiano non ortogonale ([[Machine Learning-Chapter-4.pdf#page=31|slide 31]])
$$\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$$
$$\begin{cases}\mathbf{w}=\Sigma^{-1}(\mathbf{m}_i-\mathbf{m}_j)\\[1mm]\mathbf{x}_0=\dfrac12(\mathbf{m}_i+\mathbf{m}_j)-\dfrac{\ln[P(\omega_i)/P(\omega_j)]}{(\mathbf{m}_i-\mathbf{m}_j)^t\Sigma^{-1}(\mathbf{m}_i-\mathbf{m}_j)}(\mathbf{m}_i-\mathbf{m}_j)\end{cases}$$
L'iperpiano passa per $\mathbf{x}_0$ ma **non è necessariamente ortogonale** alla retta tra le medie: $\mathbf{w}$ è $\mathbf{m}_i-\mathbf{m}_j$ "ruotato" da $\Sigma^{-1}$.

> [!note] Collegamento con LDA
> $\mathbf{w}=\Sigma^{-1}(\mathbf{m}_1-\mathbf{m}_2)$ è **la stessa direzione** di Fisher/LDA $\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$ ([[07 LDA - Linear Discriminant Analysis|Chapter 3]]). LDA trova, senza ipotesi Gaussiane, la direzione che per classi Gaussiane con uguale covarianza è anche quella del classificatore di Bayes.

Il Caso 1 è un caso particolare: se $\Sigma=\sigma^2I$ allora $\mathbf{w}\propto\mathbf{m}_i-\mathbf{m}_j$ e il denominatore diventa $\lVert\mathbf{m}_i-\mathbf{m}_j\rVert^2/\sigma^2$: si ritrovano le formule della slide 26 ✓.

### Esempi grafici ([[Machine Learning-Chapter-4.pdf#page=32|slide 32–33]])
- **2-D** (slide 32): due Gaussiane allungate con la stessa orientazione; frontiera = retta **obliqua** rispetto alla congiungente. Con $P(\omega_2)=0.9$, $P(\omega_1)=0.1$ la retta si sposta verso $\omega_1$.
- **3-D** (slide 33): due ellissoidi uguali; frontiera = piano inclinato. Con $P(\omega_2)=0.9$ il piano si avvicina a $\omega_1$.

---

## Caso 3 — Σᵢ arbitrarie
Slide [[Machine Learning-Chapter-4.pdf#page=34|34–40]]. Ogni classe ha la **sua** covarianza: forma, dimensione e orientazione diverse. È il caso generale.

### Discriminante quadratico ([[Machine Learning-Chapter-4.pdf#page=34|slide 34]])
$$g_i(\mathbf{x})=\mathbf{x}^t\mathbf{W}_i\mathbf{x}+\mathbf{w}_i^t\mathbf{x}+w_{i0}\qquad\text{(discriminante quadratico)}$$
$$\begin{cases}\mathbf{W}_i=-\dfrac12\Sigma_i^{-1}\\[1mm]\mathbf{w}_i=\Sigma_i^{-1}\mathbf{m}_i\\[1mm]w_{i0}=-\dfrac12\mathbf{m}_i^t\Sigma_i^{-1}\mathbf{m}_i-\dfrac12\ln\lvert\Sigma_i\rvert+\ln P(\omega_i)\end{cases}$$
Ora il termine $\mathbf{x}^t\Sigma_i^{-1}\mathbf{x}$ **dipende dalla classe** e non si cancella → le **frontiere di decisione sono iperquadriche** (→ [[00a Prerequisiti Chapter 4#5.3 Iperquadrica|prerequisiti]]).

### Esempi grafici ([[Machine Learning-Chapter-4.pdf#page=35|slide 35–40]])
- **2-D** (slide 35–37): a seconda delle due covarianze la frontiera può essere un'**iperbole** (slide 35, due classi allungate in direzioni diverse), una **parabola**, un'**ellisse** (slide 36, una classe stretta dentro una larga), una **coppia di rette**, o una frontiera **chiusa** attorno alla classe più concentrata (slide 37 a destra: medie quasi coincidenti, varianze diverse → la classe stretta vince al centro, quella larga **tutto attorno**).
- **3-D** (slide 38–39): coppie di piani, cilindri, paraboloidi, iperboloidi, ellissoidi.
- **Slide 40**: 4 classi Gaussiane in 2-D con covarianze diverse → regioni delimitate da archi di coniche.

> [!warning] Le regioni possono essere sconnesse
> Con covarianze diverse una regione di decisione può essere fatta di **pezzi separati**.
> Esempio 1-D: $\omega_1\sim\mathcal N(0,1)$, $\omega_2\sim\mathcal N(0,4)$, priori uguali.
> $g_1=-\frac{x^2}{2}$, $g_2=-\frac{x^2}{8}-\ln2$ (il $-\frac12\ln\lvert\Sigma\rvert$ dà $-\frac12\ln4=-\ln2$).
> $g_1=g_2\Rightarrow x^2\left(\frac12-\frac18\right)=\ln2\Rightarrow x=\pm1.36$.
> $\Re_1=\{\lvert x\rvert<1.36\}$, $\Re_2=\{x<-1.36\}\cup\{x>1.36\}$: **due pezzi**.

## Riassunto dei tre casi
| | $\Sigma_i$ | Discriminante | Frontiera | Priori uguali ⇒ |
|---|---|---|---|---|
| Caso 1 | $\sigma^2I$ | lineare | iperpiano **⊥** alla retta delle medie | MDM euclideo |
| Caso 2 | $\Sigma$ (comune) | lineare | iperpiano **non ⊥** | minima distanza di Mahalanobis |
| Caso 3 | arbitrarie | **quadratico** | **iperquadrica** | – |

> [!tip] Da saper dire all'orale
> "Con classi Gaussiane $g_i=\ln p(\mathbf{x}\mid\omega_i)+\ln P(\omega_i)$. Se le covarianze sono tutte uguali il termine quadratico in $\mathbf{x}$ si cancella e il discriminante è lineare: con $\Sigma=\sigma^2I$ la frontiera è ortogonale alla congiungente delle medie, con $\Sigma$ generica è obliqua. Se le covarianze sono diverse il discriminante è quadratico e le frontiere sono iperquadriche. Le priori spostano la frontiera verso la classe meno probabile."

---

## Esempio numerico ([[Machine Learning-Chapter-4.pdf#page=41|slide 41–42]])
### Dati (slide 41)
Due classi Gaussiane $p(\mathbf{x}\mid\omega_i)=\mathcal N(\mathbf{m}_i,\Sigma_i)$ con priori uguali e **stessa covarianza** (→ **Caso 2**, discriminante lineare). La slide riporta
$$\mathbf{m}_1=(8,-4,-4),\quad\mathbf{m}_2=(-96,80,80),\quad\Sigma=\begin{pmatrix}8&-4&-4\\-4&8&4\\-4&4&8\end{pmatrix}$$

### Risultato (slide 42)
$$\begin{cases}g_1(\mathbf{x})=\mathbf{w}_1^t\mathbf{x}+w_{10}=4x_1-\frac32\\[1mm]g_2(\mathbf{x})=-4x_1+8x_2+8x_3-\frac{11}{2}\end{cases}$$
Frontiera di decisione:
$$f_{12}(\mathbf{x})=g_1(\mathbf{x})-g_2(\mathbf{x})=8x_1-8x_2-8x_3+4=0$$
$\mathbf{x}\in\omega_1$ se $f_{12}(\mathbf{x})>0$, $\omega_2$ se $<0$.

> [!warning] I numeri della slide 41 non tornano con quelli della slide 42
> Se si calcola con i dati **così come scritti** si ottiene $\mathbf{w}_1=\Sigma^{-1}\mathbf{m}_1=(1,0,0)$ e non $(4,0,0)$. I risultati della slide 42 sono invece **esatti** con i dati dell'esercizio originale (Duda–Hart–Stork, cap. 2):
> $$\mathbf{m}_1=\left(\tfrac34,\tfrac14,\tfrac14\right)^t,\quad\mathbf{m}_2=\left(\tfrac14,\tfrac34,\tfrac34\right)^t,\quad\Sigma^{-1}=\begin{pmatrix}8&-4&-4\\-4&8&4\\-4&4&8\end{pmatrix}$$
> cioè la matrice mostrata nella slide è $\Sigma^{-1}$, non $\Sigma$ (con $\Sigma=\frac1{16}\begin{pmatrix}3&1&1\\1&3&-1\\1&-1&3\end{pmatrix}$). All'esame usa il procedimento; se ti chiedono i numeri della slide, fai notare la cosa.

> [!example] Verifica a mano (con $\Sigma^{-1}$ come sopra)
> $\mathbf{w}_1=\Sigma^{-1}\mathbf{m}_1$: riga 1: $8\cdot\frac34-4\cdot\frac14-4\cdot\frac14=6-1-1=4$; riga 2: $-3+2+1=0$; riga 3: $-3+1+2=0$ → $\mathbf{w}_1=(4,0,0)$ ✓.
> $w_{10}=-\frac12\mathbf{m}_1^t\mathbf{w}_1=-\frac12\cdot\frac34\cdot4=-\frac32$ ✓ (il $\ln P$ è uguale per entrambe e si ignora).
> $\mathbf{w}_2=\Sigma^{-1}\mathbf{m}_2$: $2-3-3=-4$; $-1+6+3=8$; $-1+3+6=8$ → $(-4,8,8)$ ✓. $w_{20}=-\frac12(-1+6+6)=-\frac{11}2$ ✓.
> $f_{12}=(4+4)x_1-8x_2-8x_3+\left(-\frac32+\frac{11}2\right)=8x_1-8x_2-8x_3+4$ ✓.
> Controllo: il punto medio $\frac12(\mathbf{m}_1+\mathbf{m}_2)=(\frac12,\frac12,\frac12)$ dà $4-4-4+4=0$: sta sulla frontiera, come deve (priori uguali). $\mathbf{m}_1$ dà $6-2-2+4=6>0$ → $\omega_1$ ✓.

## Autoverifica
> [!question]- Cos'è una funzione discriminante? Quali sono quelle per rischio minimo e per errore minimo?
> Una funzione per classe; si sceglie la classe col $g_i$ massimo. Rischio minimo: $g_i=-R(\alpha_i\mid\mathbf{x})$. Errore minimo: $g_i=P(\omega_i\mid\mathbf{x})$ (o qualunque trasformazione monotona crescente, es. $\ln p(\mathbf{x}\mid\omega_i)+\ln P(\omega_i)$).

> [!question]- Scrivi $g_i(\mathbf{x})$ per classi Gaussiane.
> $g_i=-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)-\frac n2\ln2\pi-\frac12\ln\lvert\Sigma_i\rvert+\ln P(\omega_i)$.

> [!question]- Caso 1: $\mathbf{w}_i$, $w_{i0}$, frontiera, $\mathbf{x}_0$.
> $\mathbf{w}_i=\mathbf{m}_i/\sigma^2$, $w_{i0}=-\frac{\mathbf{m}_i^t\mathbf{m}_i}{2\sigma^2}+\ln P(\omega_i)$. Frontiera $\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$ con $\mathbf{w}=\mathbf{m}_i-\mathbf{m}_j$, $\mathbf{x}_0=\frac12(\mathbf{m}_i+\mathbf{m}_j)-\frac{\sigma^2}{\lVert\mathbf{m}_i-\mathbf{m}_j\rVert^2}\ln\frac{P(\omega_i)}{P(\omega_j)}(\mathbf{m}_i-\mathbf{m}_j)$: iperpiano ortogonale alle medie.

> [!question]- Perché nei casi 1 e 2 il discriminante è lineare e nel caso 3 no?
> Perché nei casi 1 e 2 la matrice $\Sigma^{-1}$ è uguale per tutte le classi e il termine $\mathbf{x}^t\Sigma^{-1}\mathbf{x}$ si cancella nel confronto; nel caso 3 dipende dalla classe e resta.

> [!question]- Caso 2: la frontiera è ortogonale alla congiungente delle medie?
> Non necessariamente: $\mathbf{w}=\Sigma^{-1}(\mathbf{m}_i-\mathbf{m}_j)$ è la differenza delle medie ruotata da $\Sigma^{-1}$.

> [!question]- Che effetto hanno le priori sulla frontiera?
> La spostano verso la media della classe meno probabile, allargando la regione di quella più probabile; l'effetto è tanto più forte quanto più le classi sono larghe rispetto alla distanza tra le medie.

> [!question]- Che forma hanno le frontiere nel caso 3? Le regioni sono sempre connesse?
> Iperquadriche (ellissi, parabole, iperboli, coppie di rette in 2-D). No: una regione può essere sconnessa (es. $\mathcal N(0,1)$ vs $\mathcal N(0,4)$ in 1-D).
