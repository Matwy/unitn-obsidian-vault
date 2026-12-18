---
date: 2026/10/13
tags:
  - ML/modulo1
  - ML/parte2
  - ML/linear-discriminant
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Linear Discriminant Functions
Slide: [[14_linear_discriminant.pdf]] (42 slide) · Prerequisiti: [[00a Prerequisiti Linear Discriminant]] · Prima: [[01 Naive Bayes]]

> [!abstract] In una riga
> Approccio **discriminativo**: invece di modellare le distribuzioni dei dati, si modella direttamente la frontiera di decisione. La più semplice è un **iperpiano** $f(\mathbf x)=\mathbf w^T\mathbf x+w_0$. Si classifica con il segno (**perceptron**), con una probabilità $\sigma(\mathbf w^T\mathbf x+w_0)$ (**logistic regression**) o si predice un numero (**linear regression**, soluzione chiusa $\mathbf w=(X^TX)^{-1}X^T\mathbf y$). I parametri si imparano **minimizzando una loss** sul training set, di solito con **discesa del gradiente**. Più classi: one-vs-all o all-pairs. Anche alcuni classificatori generativi (Gaussiane con Σ condivisa, Naive Bayes) sono lineari.

**Indice**
1. [[#1. Discriminativo vs generativo]] (slide 2–3)
2. [[#2. Funzioni discriminanti lineari]] (slide 4–5)
3. [[#3. Margine funzionale e geometrico]] (slide 6–8)
4. [[#4. Il perceptron]] (slide 9–13)
5. [[#5. Apprendimento - minimizzare l'errore]] (slide 14–16)
6. [[#6. La regola di apprendimento del perceptron]] (slide 17–24)
7. [[#7. Logistic regression]] (slide 25–31)
8. [[#8. Linear regression]] (slide 32–37)
9. [[#9. Classificazione multiclasse]] (slide 38–40)
10. [[#10. Classificatori generativi lineari]] (slide 41–42)
11. [[#11. Formulario e domande d'esame]]

---

## 1. Discriminativo vs generativo
### Definizioni ([[14_linear_discriminant.pdf#page=2|slide 2]])
- **Generativo**: assume di conoscere (e quindi stima) la **distribuzione che genera i dati**, es. $P(\mathbf x\mid y)$ e $P(y)$; la frontiera si ricava poi con Bayes. Tutto quello visto finora: stima di parametri, reti bayesiane, Naive Bayes, i classificatori Gaussiani di Melgani.
- **Discriminativo**: modella **direttamente la funzione discriminante**. Per la classificazione: si impara direttamente la **frontiera di decisione**, invece di dedurla dalle distribuzioni stimate.

### Pro e contro ([[14_linear_discriminant.pdf#page=3|slide 3]])
| PRO del discriminativo | CONTRO del discriminativo |
|---|---|
| Con dati complessi modellarne la distribuzione è molto difficile | Il modello è **meno flessibile** nell'uso |
| Se l'obiettivo è solo distinguere le classi, la distribuzione **non serve** | Non permette **inferenze arbitrarie** (es. calcolare $P(x_1\mid x_2,y)$, gestire feature mancanti) |
| Concentra i parametri (e quindi gli esempi di training) **sull'obiettivo** | Non si possono **generare** in modo efficiente nuovi dati di una classe |

> [!example] Intuizione (non nelle slide)
> Per distinguere foto di gatti da foto di cani, un modello generativo dovrebbe imparare "come è fatta una foto di gatto" in tutti i dettagli (sfondo, luce, posa…). Uno discriminativo deve solo trovare **cosa li distingue** (forma delle orecchie, muso…): un problema molto più piccolo.

---

## 2. Funzioni discriminanti lineari
### La funzione ([[14_linear_discriminant.pdf#page=4|slide 4]])
$$
f(\mathbf x)=\mathbf w^T\mathbf x+w_0
$$
- **combinazione lineare** delle feature dell'esempio (ogni feature pesata da $w_i$);
- $w_0$ si chiama **bias** o **soglia** (*threshold*);
- è la funzione discriminante **più semplice possibile**;
- a seconda della complessità del task e della quantità di dati, può essere **la scelta migliore** (e comunque **la prima da provare**).

Perché "la migliore" a volte: pochi parametri ($d+1$) → con pochi dati sbaglia poco per overfitting.

### Classificatore binario lineare ([[14_linear_discriminant.pdf#page=5|slide 5]])
$$
f(\mathbf x)=\operatorname{sign}(\mathbf w^T\mathbf x+w_0)\in\{-1,+1\}
$$
- si prende il **segno** della funzione lineare: classe $+1$ da un lato, $-1$ dall'altro;
- la **frontiera di decisione** ($\mathbf w^T\mathbf x+w_0=0$) è un **iperpiano** $H$ ([[00a Prerequisiti Linear Discriminant#2. Iperpiani|prerequisiti §2]]);
- il vettore dei pesi $\mathbf w$ è **ortogonale** all'iperpiano.

**Dimostrazione** dell'ortogonalità: prendo due punti qualsiasi $\mathbf x,\mathbf x'$ **sull'iperpiano**:
$$
\begin{aligned}
\mathbf w^T\mathbf x+w_0&=0\quad\text{e}\quad\mathbf w^T\mathbf x'+w_0=0\\
\mathbf w^T\mathbf x+w_0-\mathbf w^T\mathbf x'-w_0&=0 &&\text{(sottraggo)}\\
\mathbf w^T(\mathbf x-\mathbf x')&=0
\end{aligned}
$$
$\mathbf x-\mathbf x'$ è un vettore **che giace sull'iperpiano** (va da un suo punto a un altro). Il prodotto scalare con $\mathbf w$ è zero per **qualunque** coppia → $\mathbf w$ è perpendicolare a ogni direzione dell'iperpiano.

> [!tip] Come leggere la figura
> $\mathbf w$ è una freccia perpendicolare alla retta di separazione, che punta verso il lato **positivo**. Ruotare $\mathbf w$ ruota la retta; cambiare $w_0$ la trasla.

---

## 3. Margine funzionale e geometrico
### Due "margini" ([[14_linear_discriminant.pdf#page=6|slide 6]])
- **Margine funzionale**: il valore $f(\mathbf x)=\mathbf w^T\mathbf x+w_0$ in un punto (qui $f$ **senza** segno). Si può vedere come una **confidenza** nella predizione: più è grande in valore assoluto, più il punto è lontano dalla frontiera.
- **Margine geometrico**: la **distanza** (con segno) di $\mathbf x$ dall'iperpiano:
$$
\boxed{\;r^{\mathbf x}=\frac{f(\mathbf x)}{\lVert\mathbf w\rVert}\;}
$$
  È una versione **normalizzata** del margine funzionale.
- Distanza dell'**origine** dall'iperpiano:
$$
r^0=\frac{f(\mathbf 0)}{\lVert\mathbf w\rVert}=\frac{w_0}{\lVert\mathbf w\rVert}
$$

> [!important] Perché serve normalizzare
> Il margine funzionale **non è una misura affidabile**: moltiplicando $\mathbf w$ e $w_0$ per 10 l'iperpiano è **lo stesso** (stessi punti con $f=0$), ma tutti i margini funzionali diventano 10 volte più grandi. Il margine geometrico non cambia ($f$ e $\lVert\mathbf w\rVert$ crescono dello stesso fattore). Questa distinzione sarà centrale nelle **SVM**.

### Dimostrazione della formula ([[14_linear_discriminant.pdf#page=7|slide 7]]–[[14_linear_discriminant.pdf#page=8|8]])
**Figura (slide 7)**: in $\mathbb R^2$ c'è la retta $H$, un punto $\mathbf x$, la sua **proiezione** $\mathbf x^p$ su $H$ (il piede della perpendicolare), il segmento da $\mathbf x^p$ a $\mathbf x$ lungo $r^{\mathbf x}$ e parallelo a $\mathbf w$, e la distanza $r^0$ dell'origine da $H$.

**Idea**: un punto si scrive come la sua proiezione su $H$ **più** la distanza da $H$ moltiplicata per il versore perpendicolare:
$$
\mathbf x=\mathbf x^p+r^{\mathbf x}\frac{\mathbf w}{\lVert\mathbf w\rVert}
$$
**Conto** (slide 8), usando $f(\mathbf x^p)=0$ perché $\mathbf x^p\in H$:
$$
\begin{aligned}
f(\mathbf x)&=\mathbf w^T\mathbf x+w_0\\
&=\mathbf w^T\Big(\mathbf x^p+r^{\mathbf x}\frac{\mathbf w}{\lVert\mathbf w\rVert}\Big)+w_0 &&\text{(sostituisco }\mathbf x)\\
&=\underbrace{\mathbf w^T\mathbf x^p+w_0}_{f(\mathbf x^p)=0}+r^{\mathbf x}\frac{\mathbf w^T\mathbf w}{\lVert\mathbf w\rVert} &&\text{(distribuisco)}\\
&=r^{\mathbf x}\lVert\mathbf w\rVert &&(\mathbf w^T\mathbf w=\lVert\mathbf w\rVert^2)
\end{aligned}
$$
quindi $\dfrac{f(\mathbf x)}{\lVert\mathbf w\rVert}=r^{\mathbf x}$. ∎

Il **segno** di $r^{\mathbf x}$ dice da che parte sta il punto: positivo se dalla parte verso cui punta $\mathbf w$.

> [!example] Numeri (esempio mio)
> $\mathbf w=(3,4)$, $w_0=-5$ → $\lVert\mathbf w\rVert=5$. Retta $H$: $3x_1+4x_2=5$.
> - Punto $\mathbf x=(3,1)$: margine funzionale $f=9+4-5=8$; geometrico $r=8/5=1.6$.
> - Origine: $r^0=-5/5=-1$ → l'origine dista 1 da $H$ e sta dal lato **negativo**.
> - Proiezione: $\mathbf x^p=\mathbf x-r\frac{\mathbf w}{\lVert\mathbf w\rVert}=(3,1)-1.6\,(0.6,0.8)=(2.04,\,-0.28)$. Verifica: $3\cdot2.04+4\cdot(-0.28)-5=6.12-1.12-5=0$ ✓.
> - Con $\mathbf w=(30,40)$, $w_0=-50$ (stessa retta): $f(\mathbf x)=80$, ma $r=80/50=1.6$, invariato.

---

## 4. Il perceptron
### Motivazione biologica ([[14_linear_discriminant.pdf#page=9|slide 9]]–[[14_linear_discriminant.pdf#page=10|10]])
Il cervello è una rete fittissima di **neuroni**. Un neurone è fatto di:
- **soma**: corpo centrale con il nucleo;
- **dendriti**: filamenti che partono dal corpo (ricevono i segnali);
- **assone**: un filamento più lungo (fino a 100 volte il diametro del corpo) che trasmette il segnale;
- **sinapsi**: connessioni tra i dendriti di un neurone e gli assoni di altri.

Funzionamento: reazioni elettrochimiche propagano i segnali lungo assoni, sinapsi e dendriti; le sinapsi possono **eccitare** o **inibire** il potenziale del neurone; quando il potenziale **supera una soglia**, il neurone genera un segnale che viaggia lungo l'assone.

### Architettura a singolo neurone ([[14_linear_discriminant.pdf#page=11|slide 11]])
$$
f(\mathbf x)=\operatorname{sign}(\mathbf w^T\mathbf x+w_0)
$$
- **combinazione lineare** delle feature di input (i pesi $w_i$ = sinapsi: positivi eccitano, negativi inibiscono);
- **funzione di attivazione a soglia** (il segno: "spara" o no).

```mermaid
graph LR
    x1((x1)) -- w1 --> S[Σ + w0]
    x2((x2)) -- w2 --> S
    xd((xd)) -- wd --> S
    S --> T[sign]
    T --> y((±1))
```

È esattamente il classificatore binario lineare di §2.

### Potere rappresentativo ([[14_linear_discriminant.pdf#page=12|slide 12]])
**Cosa sa rappresentare**: insiemi di esempi **linearmente separabili**, ad esempio le funzioni booleane primitive AND, OR, NAND, NOT.
⇒ **qualunque formula logica** si può rappresentare con una rete di **due livelli** di perceptron (forma normale disgiuntiva o congiuntiva): primo livello = gli AND (o OR), secondo livello = l'OR (o AND) finale.

**Problemi**:
- insiemi **non linearmente separabili** non si possono separare (con un solo perceptron);
- rappresentare formule logiche complesse può richiedere un numero di perceptron **esponenziale** nella dimensione dell'input (la DNF può avere esponenzialmente tanti termini, [[00a Prerequisiti Linear Discriminant#9. Funzioni booleane e separabilità lineare|prerequisiti §9]]).

> [!example] Pesi per le porte logiche (esempio mio; input in $\{0,1\}$, uscita $+1$ = vero)
> | Porta | $\mathbf w$ | $w_0$ | Controllo |
> |---|---|---|---|
> | AND | $(1,1)$ | $-1.5$ | solo $(1,1)$ dà $1+1-1.5=0.5>0$; $(1,0)$ dà $-0.5$ |
> | OR | $(1,1)$ | $-0.5$ | $(0,0)$ dà $-0.5<0$; tutti gli altri $\ge0.5$ |
> | NAND | $(-1,-1)$ | $1.5$ | è AND con segno invertito |
> | NOT | $-1$ | $0.5$ | $x=0\to0.5>0$; $x=1\to-0.5<0$ |
>
> L'AND "scatta" solo se la somma degli input supera 1.5, cioè se sono entrambi 1; l'OR se supera 0.5.

> [!example] XOR non è rappresentabile (dimostrazione)
> Servirebbero $w_1,w_2,w_0$ con:
> 1. $(0,0)\to-$: $w_0<0$
> 2. $(1,0)\to+$: $w_1+w_0>0$
> 3. $(0,1)\to+$: $w_2+w_0>0$
> 4. $(1,1)\to-$: $w_1+w_2+w_0<0$
>
> Sommando 2 e 3: $w_1+w_2+2w_0>0$, cioè $w_1+w_2+w_0>-w_0>0$ (per la 1). Contraddice la 4. ∎
>
> Con due livelli invece si fa: $\text{XOR}=(x_1\wedge\neg x_2)\vee(\neg x_1\wedge x_2)$ → due perceptron "AND con un input negato" ($\mathbf w=(1,-1)$, $w_0=-0.5$ e $\mathbf w=(-1,1)$, $w_0=-0.5$) e un OR sulle loro uscite.

### Vettori aumentati ([[14_linear_discriminant.pdf#page=13|slide 13]])
Trucco per non portarsi dietro il bias separatamente:
$$
f(\mathbf x)=\operatorname{sign}(\hat{\mathbf w}^T\hat{\mathbf x}),\qquad
\hat{\mathbf w}=\begin{pmatrix}w_0\\\mathbf w\end{pmatrix},\quad
\hat{\mathbf x}=\begin{pmatrix}1\\\mathbf x\end{pmatrix}
$$
Infatti $\hat{\mathbf w}^T\hat{\mathbf x}=w_0\cdot1+\mathbf w^T\mathbf x$. Si aggiunge una feature **costante 1** e il bias diventa un peso come gli altri. **Da qui in poi le slide omettono il cappello**: $\mathbf w$ e $\mathbf x$ sono già aumentati.

> [!warning] Margine geometrico con vettori aumentati
> La formula $r=f(\mathbf x)/\lVert\mathbf w\rVert$ vale con $\mathbf w$ **non** aumentato (senza $w_0$ nella norma). Con i vettori aumentati va tenuto a mente.

---

## 5. Apprendimento - minimizzare l'errore
### Funzione obiettivo ([[14_linear_discriminant.pdf#page=14|slide 14]])
- Serve una **funzione dei parametri da ottimizzare** (come la likelihood per le distribuzioni).
- Scelta ragionevole: una misura dell'**errore sul training set** $D$, sommando una **loss** $\ell$ su tutti gli esempi:
$$
E(\mathbf w;D)=\sum_{(\mathbf x,y)\in D}\ell\big(y,f(\mathbf x)\big)
$$
  $\ell(y,f(\mathbf x))$ = quanto "costa" predire $f(\mathbf x)$ quando la verità è $y$.
- Problema: **overfitting** del training set (meno grave per i classificatori lineari, che hanno pochi parametri; se ne riparlerà).

### Discesa del gradiente ([[14_linear_discriminant.pdf#page=15|slide 15]])
1. Inizializza $\mathbf w$ (es. $\mathbf w=\mathbf 0$).
2. Itera finché il gradiente è circa zero:
$$
\mathbf w\leftarrow\mathbf w-\eta\,\nabla E(\mathbf w;D)
$$
Note:
- $\eta$ = **learning rate**, controlla quanto ci si muove a ogni passo;
- per $\eta$ abbastanza piccolo l'algoritmo **converge a un ottimo locale** di $E$;
- $\eta$ troppo piccolo → convergenza **lenta** (e troppo grande → oscilla/diverge, [[00a Prerequisiti Linear Discriminant#4. Discesa del gradiente (idea)|prerequisiti §4]]);
- esistono tecniche per modificare $\eta$ in modo **adattivo**.

### Intuizione geometrica ([[14_linear_discriminant.pdf#page=16|slide 16]])
La figura mostra le **curve di livello** dell'errore (ellissi concentriche, errore alto fuori e basso al centro) e la sequenza $\mathbf w^{(0)}\to\mathbf w^{(1)}\to\mathbf w^{(2)}\to\dots$ che scende verso il minimo.
- Il gradiente punta nella direzione di **massima crescita** dell'errore;
- muoversi nella direzione **opposta** riduce l'obiettivo;
- si ripete finché si raggiunge un minimo (locale).

Ogni passo è **perpendicolare alla curva di livello** in cui ci si trova (il gradiente è sempre ortogonale alle curve di livello).

---

## 6. La regola di apprendimento del perceptron
### Quale loss? ([[14_linear_discriminant.pdf#page=17|slide 17]])
**Problema**: la loss più naturale, la **misclassification loss** (1 se sbaglio, 0 se no), è **costante a tratti** in funzione di $\mathbf w$: spostando di poco $\mathbf w$ il numero di errori non cambia, poi salta di 1. Il gradiente è **zero quasi ovunque** (e indefinito sui salti) → inutile per la discesa del gradiente.

**Loss del perceptron**:
$$
\boxed{\;E(\mathbf w;D)=\sum_{(\mathbf x,y)\in D_E}-y\,f(\mathbf x)\;}
$$
- $D_E$ = insieme degli **errori correnti** sul training set, quelli con $y f(\mathbf x)\le0$;
- qui $f(\mathbf x)=\mathbf w^T\mathbf x$ **senza segno** (il margine funzionale), $y\in\{-1,+1\}$.
- L'errore è la **somma dei margini funzionali** (cambiati di segno) degli esempi **classificati male**.

Perché funziona:
- $yf(\mathbf x)>0$ ⇔ classificazione corretta (segno di $f$ = $y$); $\le0$ ⇔ errore;
- per un errore $-yf(\mathbf x)\ge0$, e cresce quanto più il punto è "dalla parte sbagliata": non conta solo **se** sbaglio ma **di quanto**;
- è **lineare a tratti** in $\mathbf w$ → ha un gradiente utilizzabile;
- $E=0$ ⇔ nessun errore.

### Il gradiente ([[14_linear_discriminant.pdf#page=18|slide 18]])
$$
\nabla E(\mathbf w;D)=\nabla\sum_{(\mathbf x,y)\in D_E}-y\,\mathbf w^T\mathbf x=\sum_{(\mathbf x,y)\in D_E}-y\,\mathbf x
$$
(regola $\nabla_\mathbf w(\mathbf a^T\mathbf w)=\mathbf a$ con $\mathbf a=-y\mathbf x$, [[00a Prerequisiti Linear Discriminant#3. Gradiente e derivate con vettori|prerequisiti §3]]). L'aggiornamento è quindi
$$
-\eta\nabla E(\mathbf w;D)=\eta\sum_{(\mathbf x,y)\in D_E}y\,\mathbf x
$$
"Aggiungi a $\mathbf w$ gli esempi positivi sbagliati e sottrai quelli negativi sbagliati."

### Versione stocastica ([[14_linear_discriminant.pdf#page=19|slide 19]])
1. Inizializza i pesi a caso.
2. Itera finché **tutti** gli esempi sono classificati correttamente:
   - per ogni esempio di training **classificato male** $(\mathbf x,y)$:
$$
\boxed{\;\mathbf w\leftarrow\mathbf w+\eta\,y\,\mathbf x\;}
$$

**Stocastico** vs **batch**:
- si fa un passo di gradiente **per ogni errore**, invece che sulla somma di tutti (batch);
- ogni passo è **velocissimo**;
- la stocasticità a volte aiuta a **evitare minimi locali**: ogni esempio ha un suo gradiente con minimi locali diversi.

> [!tip] Perché l'aggiornamento corregge l'errore
> Dopo l'aggiornamento il margine dell'esempio diventa
> $$y(\mathbf w+\eta y\mathbf x)^T\mathbf x=y\mathbf w^T\mathbf x+\eta\underbrace{y^2}_{1}\lVert\mathbf x\rVert^2$$
> cioè **aumenta** di $\eta\lVert\mathbf x\rVert^2>0$: l'esempio si sposta verso il lato giusto (magari non abbastanza in un solo passo).

> [!note] Convergenza (non nelle slide, ma classico)
> **Teorema di convergenza del perceptron**: se il training set è **linearmente separabile**, l'algoritmo trova un iperpiano separatore in un numero **finito** di aggiornamenti. Se non è separabile, non si ferma mai (i pesi oscillano). L'iperpiano trovato è **uno qualsiasi** tra quelli che separano, non necessariamente il "migliore".

### Le figure ([[14_linear_discriminant.pdf#page=20|slide 20–24]])
Animazione dell'algoritmo in 2D:
- **slide 20**: i dati, cerchi rossi (una classe, a sinistra) e quadrati blu (l'altra, a destra), linearmente separabili;
- **slide 21–24**: a ogni passo è disegnato il vettore $\mathbf w$ corrente (freccia nera) con la sua retta di separazione (tratteggiata, perpendicolare a $\mathbf w$). Si sceglie un punto **classificato male** (la freccia colorata dall'origine al punto, cioè $\mathbf x$); il nuovo $\mathbf w$ è la somma vettoriale $\mathbf w+y\mathbf x$ (per un punto negativo si sottrae $\mathbf x$). Il vettore **ruota** verso i positivi sbagliati / via dai negativi sbagliati, e la retta ruota con lui (la retta precedente resta in grigio). Dopo pochi passi la retta separa le due classi.

> [!example] Perceptron passo passo (esempio mio, $\eta=1$, vettori aumentati $(1,x_1,x_2)$, $\mathbf w=(w_0,w_1,w_2)$)
> **Dati**:
>
> | | $\mathbf x$ | $\hat{\mathbf x}$ | $y$ |
> |---|---|---|---|
> | p1 | $(2,1)$ | $(1,2,1)$ | $+1$ |
> | p2 | $(0,2)$ | $(1,0,2)$ | $+1$ |
> | p3 | $(-1,-1)$ | $(1,-1,-1)$ | $-1$ |
> | p4 | $(1,-2)$ | $(1,1,-2)$ | $-1$ |
>
> Inizio $\mathbf w=(0,0,0)$. Errore se $y\,\mathbf w^T\hat{\mathbf x}\le0$.
>
> **Epoca 1**
> - p1: $\mathbf w^T\hat{\mathbf x}=0$ → $y\cdot0=0\le0$ **errore** → $\mathbf w=(0,0,0)+(1,2,1)=(1,2,1)$
> - p2: $1+0+2=3$, $y=+1$ → ok
> - p3: $1-2-1=-2$, $y=-1$ → $(-1)(-2)=2>0$ ok
> - p4: $1+2-2=1$, $y=-1$ → $-1\le0$ **errore** → $\mathbf w=(1,2,1)-(1,1,-2)=(0,1,3)$
>
> **Epoca 2** con $\mathbf w=(0,1,3)$: p1 → 5 ✓; p2 → 6 ✓; p3 → $-4$, $y=-1$ ✓; p4 → $1-6=-5$, $y=-1$ ✓. Nessun errore: **fine**.
>
> Frontiera finale: $x_1+3x_2=0$. Due soli aggiornamenti.

---

## 7. Logistic regression
### Da un punteggio a una probabilità ([[14_linear_discriminant.pdf#page=25|slide 25]])
- La funzione lineare produce un **punteggio illimitato** $a(\mathbf x)=\mathbf w^T\mathbf x+w_0\in\mathbb R$.
- La **sigmoide logistica** lo schiaccia nell'intervallo $(0,1)$:
$$
\sigma(a)=\frac{1}{1+\exp(-a)}
$$
- La logistic regression modella
$$
\boxed{\;P(y=1\mid\mathbf x)=\sigma(\mathbf w^T\mathbf x+w_0)\;}
$$
(Nonostante il nome è un metodo di **classificazione**.)

> [!warning] Cambio di convenzione sulle etichette
> Perceptron: $y\in\{-1,+1\}$. Logistic regression: $y\in\{0,1\}$. Le formule cambiano di conseguenza.

### Predizione ([[14_linear_discriminant.pdf#page=26|slide 26]])
La figura è il grafico della sigmoide: a forma di S, vale 0.5 in $a=0$, tende a 0 a sinistra e a 1 a destra.
$$
\hat y=\begin{cases}1&\text{se }P(y=1\mid\mathbf x)\ge0.5\\0&\text{altrimenti}\end{cases}
$$
Siccome $\sigma(a)\ge0.5\iff a\ge0$, logistic regression e perceptron usano **lo stesso tipo di frontiera lineare** ($\mathbf w^T\mathbf x+w_0=0$).

**Differenza**: la logistic regression restituisce una **probabilità**, non solo un'etichetta. Un punto vicino alla frontiera ha $P\approx0.5$ (incerto), uno lontano $P\approx0$ o $1$: è il margine geometrico/funzionale trasformato in confidenza.

### Likelihood condizionata ([[14_linear_discriminant.pdf#page=27|slide 27]])
Per $y\in\{0,1\}$ sia $p_i=P(y_i=1\mid\mathbf x_i)=\sigma(\mathbf w^T\mathbf x_i+w_0)$. La **likelihood condizionata** delle etichette di training è
$$
P(\mathbf y\mid X,\mathbf w)=\prod_{i=1}^n p_i^{\,y_i}(1-p_i)^{1-y_i}
$$
(Bernoulli per ogni esempio, esempi indipendenti: [[00a Prerequisiti Linear Discriminant#6. Likelihood di etichette binarie (Bernoulli)|prerequisiti §6]]).

"Condizionata": si modella solo $P(y\mid\mathbf x)$, **non** $P(\mathbf x)$. È proprio ciò che rende il modello discriminativo.

Massimizzare la likelihood equivale a minimizzare la **negative log-likelihood** (cross-entropy):
$$
\boxed{\;E(\mathbf w)=-\sum_{i=1}^n\big[y_i\log p_i+(1-y_i)\log(1-p_i)\big]\;}
$$

### Il gradiente ([[14_linear_discriminant.pdf#page=28|slide 28]], derivazione [[14_linear_discriminant.pdf#page=29|slide 29]]–[[14_linear_discriminant.pdf#page=30|30]])
**Risultato**:
$$
\boxed{\;\nabla_\mathbf wE=\sum_{i=1}^n(p_i-y_i)\,\mathbf x_i=X^T(\mathbf p-\mathbf y)\;}
$$
**Derivazione** per un esempio ($E_i=-[y_i\log p_i+(1-y_i)\log(1-p_i)]$, $a_i=\mathbf w^T\mathbf x_i$), con la regola della catena $\frac{\partial E_i}{\partial\mathbf w}=\frac{\partial E_i}{\partial p_i}\frac{\partial p_i}{\partial a_i}\frac{\partial a_i}{\partial\mathbf w}$:
1. derivata della loss rispetto a $p_i$: $\dfrac{\partial E_i}{\partial p_i}=-\Big(\dfrac{y_i}{p_i}-\dfrac{1-y_i}{1-p_i}\Big)$ (la derivata di $\log(1-p)$ è $-\frac1{1-p}$);
2. derivata della sigmoide: $\dfrac{\partial p_i}{\partial a_i}=p_i(1-p_i)$ ([[00a Prerequisiti Linear Discriminant#5. La sigmoide e la sua derivata|prerequisiti §5]]);
3. $\dfrac{\partial a_i}{\partial\mathbf w}=\mathbf x_i$.

Moltiplicando:
$$
\frac{\partial E_i}{\partial\mathbf w}=-\Big(\frac{y_i}{p_i}-\frac{1-y_i}{1-p_i}\Big)p_i(1-p_i)\mathbf x_i=-y_i(1-p_i)\mathbf x_i+(1-y_i)p_i\mathbf x_i=(p_i-y_i)\mathbf x_i
$$
(nell'ultimo passaggio: $-y_i+y_ip_i+p_i-y_ip_i=p_i-y_i$). Sommando su tutti gli esempi (slide 30) si ottiene il risultato; in forma matriciale $X$ ha gli esempi come righe, $\mathbf p$ e $\mathbf y$ sono i vettori delle $p_i$ e $y_i$.

### Discesa del gradiente e interpretazione ([[14_linear_discriminant.pdf#page=31|slide 31]])
$$
\mathbf w\leftarrow\mathbf w-\eta\sum_{i=1}^n(p_i-y_i)\,\mathbf x_i=\mathbf w-\eta X^T(\mathbf p-\mathbf y)
$$
Ogni esempio contribuisce con un aggiornamento proporzionale a **errore di predizione × vettore delle feature**:
- $p_i>y_i$: il modello dà una probabilità **troppo alta** → $\mathbf w$ si allontana da $\mathbf x_i$;
- $p_i<y_i$: probabilità **troppo bassa** → $\mathbf w$ si avvicina a $\mathbf x_i$.

> [!note] Confronto con il perceptron (non nelle slide)
> Perceptron: $\mathbf w\leftarrow\mathbf w+\eta y\mathbf x$, **solo** per gli esempi sbagliati e con peso fisso. Logistic: **tutti** gli esempi contribuiscono, pesati da quanto sono sbagliati ($y_i-p_i$, un numero tra $-1$ e $1$). Un esempio giusto ma incerto ($p=0.6$, $y=1$) spinge ancora un po'. Non c'è soluzione in forma chiusa (equazioni non lineari): si usa la discesa del gradiente. La loss è **convessa**, quindi l'ottimo locale è globale.

### Regolarizzazione ([[14_linear_discriminant.pdf#page=28|slide 28]])
Aggiungendo una penalità L2:
$$
E_\lambda(\mathbf w)=E(\mathbf w)+\lambda\lVert\mathbf w\rVert_2^2
$$
Corrisponde alla **stima MAP con prior Gaussiano sui pesi** ([[00a Prerequisiti Linear Discriminant#7. Regolarizzazione L2 = prior Gaussiano (MAP)|prerequisiti §7]]). Il gradiente diventa $X^T(\mathbf p-\mathbf y)+2\lambda\mathbf w$.

Perché serve: con dati **linearmente separabili** la likelihood si può far crescere all'infinito ingrandendo $\mathbf w$ (le probabilità si avvicinano sempre più a 0 e 1) → $\lVert\mathbf w\rVert\to\infty$, overfitting. La penalità lo impedisce.

> [!example] Un passo di discesa del gradiente (esempio mio)
> 1D con vettori aumentati $\hat{\mathbf x}=(1,x)$, $\mathbf w=(w_0,w_1)$. Dati: $(x=1,y=1)$, $(x=-1,y=0)$, $(x=2,y=1)$. Inizio $\mathbf w=(0,0)$, $\eta=0.5$.
>
> **Predizioni iniziali**: $a=0$ per tutti → $p_i=0.5$. Loss $E=-3\log0.5\approx2.079$.
>
> **Gradiente** $\sum(p_i-y_i)\hat{\mathbf x}_i$:
> - es. 1: $(0.5-1)(1,1)=(-0.5,-0.5)$
> - es. 2: $(0.5-0)(1,-1)=(0.5,-0.5)$
> - es. 3: $(0.5-1)(1,2)=(-0.5,-1)$
> - somma: $(-0.5,-2)$
>
> **Aggiornamento**: $\mathbf w=(0,0)-0.5\cdot(-0.5,-2)=(0.25,\,1)$.
>
> **Nuove predizioni**:
> - $x=1$: $\sigma(1.25)\approx0.777$ (doveva salire verso 1 ✓)
> - $x=-1$: $\sigma(-0.75)\approx0.321$ (doveva scendere verso 0 ✓)
> - $x=2$: $\sigma(2.25)\approx0.905$ ✓
>
> Loss: $-(\log0.777+\log0.679+\log0.905)\approx0.252+0.387+0.100=0.739$ (era 2.079).

---

## 8. Linear regression
Ora l'output è un **numero reale** $y\in\mathbb R$ (regressione), e $f(\mathbf x)=\mathbf w^T\mathbf x$ (vettori aumentati) senza segno.

### Soluzione "esatta" ([[14_linear_discriminant.pdf#page=32|slide 32]])
- $X\in\mathbb R^{n\times d}$ = matrice di input del training: $X=[\mathbf x_1\cdots\mathbf x_n]^T$, **una riga per esempio**, $n=\lvert D\rvert$, $d=\lvert\mathbf x\rvert$.
- $\mathbf y\in\mathbb R^n$ = vettore degli output ($y_i$ = output dell'esempio $\mathbf x_i$).
- L'apprendimento si potrebbe scrivere come un sistema lineare $X\mathbf w=\mathbf y$ ("voglio $f(\mathbf x_i)=y_i$ per ogni $i$"), con soluzione $\mathbf w=X^{-1}\mathbf y$.

### Il problema ([[14_linear_discriminant.pdf#page=33|slide 33]])
- $X$ è **rettangolare**, di solito con **più righe che colonne** (più esempi che feature) → non ha inversa;
- il sistema è **sovradeterminato** (più equazioni che incognite);
- in genere **non esiste** una soluzione esatta (i punti non stanno tutti su un iperpiano, per il rumore) ([[00a Prerequisiti Linear Discriminant#8. Sistemi lineari, rango, inversa|prerequisiti §8]]).

### Mean squared error ([[14_linear_discriminant.pdf#page=34|slide 34]])
- Si passa alla **minimizzazione di una loss**.
- La loss standard per la regressione è l'errore quadratico:
$$
\boxed{\;E(\mathbf w;D)=\sum_{(\mathbf x,y)\in D}\big(y-f(\mathbf x)\big)^2=(\mathbf y-X\mathbf w)^T(\mathbf y-X\mathbf w)\;}
$$
  (il prodotto $\mathbf r^T\mathbf r$ del vettore dei residui $\mathbf r=\mathbf y-X\mathbf w$ con sé stesso = somma dei quadrati; la slide la chiama "mean" ma non divide per $n$, il minimo non cambia).
- Esiste una **soluzione in forma chiusa**.
- Si può **sempre** risolvere anche con la discesa del gradiente (a volte più veloce).
- Si può usare anche come **loss di classificazione** (regredendo le etichette $\pm1$).

### Soluzione in forma chiusa ([[14_linear_discriminant.pdf#page=35|slide 35]])
Gradiente uguale a zero ([[00a Prerequisiti Linear Discriminant#Derivata del quadrato dei residui (serve per la regressione lineare)|prerequisiti §3]]):
$$
\begin{aligned}
\nabla E(\mathbf w;D)&=\nabla(\mathbf y-X\mathbf w)^T(\mathbf y-X\mathbf w)\\
&=2(\mathbf y-X\mathbf w)^T(-X)=0 &&\text{(regola della catena, gradiente come riga)}\\
&=-2\mathbf y^TX+2\mathbf w^TX^TX=0\\
\mathbf w^TX^TX&=\mathbf y^TX\\
X^TX\mathbf w&=X^T\mathbf y &&\text{(traspongo entrambi i lati; } X^TX\text{ è simmetrica)}\\
\mathbf w&=(X^TX)^{-1}X^T\mathbf y
\end{aligned}
$$
L'equazione $X^TX\mathbf w=X^T\mathbf y$ si chiama **equazione normale**.

### Pseudo-inversa sinistra ([[14_linear_discriminant.pdf#page=36|slide 36]])
$$
\boxed{\;\mathbf w=(X^TX)^{-1}X^T\mathbf y\;}
$$
- $(X^TX)^{-1}X^T$ si chiama **inversa sinistra** (*left-inverse*): moltiplicata a sinistra per $X$ dà l'identità, $(X^TX)^{-1}X^TX=I$.
- Se $X$ è **quadrata e non singolare**, inversa e inversa sinistra **coincidono** ($(X^TX)^{-1}X^T=X^{-1}X^{-T}X^T=X^{-1}$) e la soluzione MSE è quella **esatta**.
- L'inversa sinistra esiste se $X^TX\in\mathbb R^{d\times d}$ ha **rango pieno** → le feature sono **linearmente indipendenti** (altrimenti basta togliere quelle ridondanti!).

> [!example] Retta per tre punti (esempio mio)
> Punti $(x,y)$: $(0,1),(1,3),(2,4)$. Vettori aumentati: righe di $X$ = $(1,x)$.
> $$X=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix},\quad\mathbf y=\begin{pmatrix}1\\3\\4\end{pmatrix}$$
> 1. $X^TX=\begin{pmatrix}3&3\\3&5\end{pmatrix}$ (in alto a sinistra: $n=3$; fuori diagonale: $\sum x=3$; in basso: $\sum x^2=5$)
> 2. $X^T\mathbf y=\begin{pmatrix}1+3+4\\0+3+8\end{pmatrix}=\begin{pmatrix}8\\11\end{pmatrix}$
> 3. $\det=15-9=6$, $(X^TX)^{-1}=\frac16\begin{pmatrix}5&-3\\-3&3\end{pmatrix}$
> 4. $\mathbf w=\frac16\begin{pmatrix}40-33\\-24+33\end{pmatrix}=\begin{pmatrix}7/6\\3/2\end{pmatrix}\approx\begin{pmatrix}1.167\\1.5\end{pmatrix}$
>
> Retta: $y\approx1.167+1.5x$. Predizioni $1.167,\,2.667,\,4.167$; residui $-0.167,\,+0.333,\,-0.167$ (sommano a 0, come deve essere col bias); $E\approx0.167$.

### Discesa del gradiente ([[14_linear_discriminant.pdf#page=37|slide 37]])
- La forma chiusa richiede di invertire $X^TX$ ($d\times d$): **costoso** se $d$ è grande (circa $d^3$ operazioni).
- Si può usare la discesa del gradiente:
$$
\mathbf w\leftarrow\mathbf w-\eta\nabla E(\mathbf w;D),\qquad\nabla E(\mathbf w;D)=2(\mathbf y-X\mathbf w)^T(-X)
$$
  in forma colonna: $\nabla E=-2X^T(\mathbf y-X\mathbf w)$, quindi $\mathbf w\leftarrow\mathbf w+2\eta X^T(\mathbf y-X\mathbf w)$.

> [!tip] Stessa struttura della logistic regression
> Logistic: $\nabla E=X^T(\mathbf p-\mathbf y)$. Lineare: $\nabla E=2X^T(X\mathbf w-\mathbf y)$. In entrambi i casi **(predizione − verità) × feature**, sommato sugli esempi. Cambia solo cosa è la predizione ($\sigma(\mathbf w^T\mathbf x)$ contro $\mathbf w^T\mathbf x$).

---

## 9. Classificazione multiclasse
Un classificatore lineare binario separa **due** classi. Con $C>2$ classi si combinano più classificatori binari.

### One-vs-all ([[14_linear_discriminant.pdf#page=38|slide 38]])
- Si impara **un classificatore binario per ogni classe** ($C$ classificatori):
  - **positivi**: gli esempi di quella classe;
  - **negativi**: gli esempi di **tutte le altre** classi.
- Un nuovo esempio va nella classe con **margine funzionale massimo**: $y^*=\arg\max_i f_i(\mathbf x)=\arg\max_i\mathbf w_i^T\mathbf x$.
- Le frontiere tra due classi, dove $f_i(\mathbf x)=f_j(\mathbf x)$, sono **pezzi di iperpiani**:
$$
\mathbf w_i^T\mathbf x=\mathbf w_j^T\mathbf x\quad\Longleftrightarrow\quad(\mathbf w_i-\mathbf w_j)^T\mathbf x=0
$$

**Figura (slide 39)**: tre classi (rossi a sinistra, blu in alto, verdi in basso a destra), lo spazio è diviso in tre regioni da tre semirette che si incontrano in un punto; quella tra rossi e verdi è etichettata $(\mathbf w_i-\mathbf w_j)^T\mathbf x=0$. Le regioni sono **convesse**.

> [!note] Perché l'argmax e non il segno
> Se usassi solo i segni dei $C$ classificatori ci sarebbero zone in cui **nessuno** dice "è mio" o **più di uno** lo dice. L'argmax dei margini assegna sempre una e una sola classe. Attenzione: i margini di classificatori diversi vanno confrontati, quindi devono essere su scale comparabili.

### All-pairs ([[14_linear_discriminant.pdf#page=40|slide 40]])
- Si impara **un classificatore binario per ogni coppia di classi**: $\binom C2=\frac{C(C-1)}{2}$ classificatori:
  - positivi: esempi di una classe;
  - negativi: esempi dell'altra.
- Un nuovo esempio va nella classe che **vince più confronti a coppie** (votazione).

| | One-vs-all | All-pairs |
|---|---|---|
| numero di classificatori | $C$ | $C(C-1)/2$ |
| dati per classificatore | tutto il training set | solo gli esempi di 2 classi (più piccolo e veloce) |
| problemi | classi sbilanciate (1 contro tutte), margini da rendere confrontabili | molti classificatori, possibili pareggi nel voto |

(il confronto in tabella è mio: le slide danno solo le due definizioni)

> [!example] Numero di classificatori
> $C=10$ (cifre 0–9): one-vs-all 10 classificatori; all-pairs 45.

---

## 10. Classificatori generativi lineari
Anche alcuni modelli **generativi** producono frontiere lineari.

### Gaussiane con covarianza condivisa ([[14_linear_discriminant.pdf#page=41|slide 41]])
Si ottengono frontiere lineari quando la **covarianza è condivisa** tra le classi ($\Sigma_i=\Sigma$). È il "Caso 2" di Melgani: il termine quadratico $\mathbf x^T\Sigma^{-1}\mathbf x$ è uguale per tutte le classi e si cancella, resta
$$
g_i(\mathbf x)=\mathbf w_i^T\mathbf x+w_{i0},\qquad \mathbf w_i=\Sigma^{-1}\boldsymbol\mu_i,\quad w_{i0}=-\tfrac12\boldsymbol\mu_i^T\Sigma^{-1}\boldsymbol\mu_i+\ln P(\omega_i)
$$
Dettagli: [[04 Funzioni discriminanti Gaussiane]].

### Naive Bayes ([[14_linear_discriminant.pdf#page=41|slide 41]]–[[14_linear_discriminant.pdf#page=42|42]])
Il punteggio del NB per testi ([[01 Naive Bayes#5. Esempio - classificazione di testi|NB §5]]):
$$
f_i(\mathbf x)=P(\mathbf x\mid y_i)P(y_i)=\prod_{j=1}^{\lvert\mathbf x\rvert}\prod_{k=1}^K\theta_{ky_i}^{z_k(x[j])}\frac{\lvert D_i\rvert}{\lvert D\rvert}=\prod_{k=1}^K\theta_{ky_i}^{N_{k\mathbf x}}\frac{\lvert D_i\rvert}{\lvert D\rvert}
$$
con $N_{k\mathbf x}$ = numero di volte in cui la feature $k$ (es. una parola) compare in $\mathbf x$ (si raccolgono gli esponenti: $\sum_j z_k(x[j])=N_{k\mathbf x}$).

Passando al log:
$$
\log f_i(\mathbf x)=\underbrace{\sum_{k=1}^K N_{k\mathbf x}\log\theta_{ky_i}}_{\mathbf w^T\mathbf x'}+\underbrace{\log\frac{\lvert D_i\rvert}{\lvert D\rvert}}_{w_0}
$$
con
$$
\mathbf x'=[N_{1\mathbf x}\cdots N_{K\mathbf x}]^T\ (\text{i conteggi delle parole}),\qquad \mathbf w=[\log\theta_{1y_i}\cdots\log\theta_{Ky_i}]^T
$$
→ il Naive Bayes è un **modello log-lineare**: nel log, il punteggio di ogni classe è una funzione **lineare** del vettore dei conteggi (come le Gaussiane con $\Sigma$ condivisa). La frontiera tra due classi, $\log f_i=\log f_j$, è quindi un iperpiano.

> [!tip] Generativo vs discriminativo con la stessa frontiera (non nelle slide)
> Naive Bayes e logistic regression producono **lo stesso tipo** di frontiera (lineare), ma la trovano in modo diverso:
> - NB: stima i $\theta$ **contando** (veloce, nessuna ottimizzazione) massimizzando $P(\mathbf x,y)$;
> - LR: cerca direttamente i $\mathbf w$ con la discesa del gradiente massimizzando $P(y\mid\mathbf x)$.
>
> Tipicamente NB va meglio con **pochi** dati, LR con **tanti** (non fa l'ipotesi naive). È il classico esempio dei pro/contro di §1.

---

## 11. Formulario e domande d'esame
### Formule
| Cosa | Formula |
|---|---|
| Discriminante lineare | $f(\mathbf x)=\mathbf w^T\mathbf x+w_0$ |
| Classificatore binario | $f(\mathbf x)=\operatorname{sign}(\mathbf w^T\mathbf x+w_0)$ |
| $\mathbf w$ ortogonale ad $H$ | $\mathbf w^T(\mathbf x-\mathbf x')=0$ per $\mathbf x,\mathbf x'\in H$ |
| Margine geometrico | $r^{\mathbf x}=f(\mathbf x)/\lVert\mathbf w\rVert$; $r^0=w_0/\lVert\mathbf w\rVert$ |
| Scomposizione del punto | $\mathbf x=\mathbf x^p+r^{\mathbf x}\,\mathbf w/\lVert\mathbf w\rVert$ |
| Vettori aumentati | $\hat{\mathbf w}=(w_0,\mathbf w)$, $\hat{\mathbf x}=(1,\mathbf x)$ |
| Errore sul training | $E(\mathbf w;D)=\sum_{(\mathbf x,y)\in D}\ell(y,f(\mathbf x))$ |
| Discesa del gradiente | $\mathbf w\leftarrow\mathbf w-\eta\nabla E(\mathbf w;D)$ |
| Loss perceptron | $E=\sum_{D_E}-y\,f(\mathbf x)$, $D_E=\{yf(\mathbf x)\le0\}$ |
| Gradiente perceptron | $\nabla E=\sum_{D_E}-y\mathbf x$ |
| Regola stocastica | $\mathbf w\leftarrow\mathbf w+\eta y\mathbf x$ (per ogni errore) |
| Sigmoide | $\sigma(a)=1/(1+e^{-a})$, $\sigma'=\sigma(1-\sigma)$ |
| Logistic regression | $P(y=1\mid\mathbf x)=\sigma(\mathbf w^T\mathbf x+w_0)$ |
| Likelihood condizionata | $\prod_i p_i^{y_i}(1-p_i)^{1-y_i}$ |
| NLL (cross-entropy) | $E=-\sum_i[y_i\log p_i+(1-y_i)\log(1-p_i)]$ |
| Gradiente LR | $\nabla E=\sum_i(p_i-y_i)\mathbf x_i=X^T(\mathbf p-\mathbf y)$ |
| LR regolarizzata | $E_\lambda=E+\lambda\lVert\mathbf w\rVert^2$ (= MAP con prior Gaussiano) |
| MSE | $E=\sum(y-f(\mathbf x))^2=(\mathbf y-X\mathbf w)^T(\mathbf y-X\mathbf w)$ |
| Equazione normale | $X^TX\mathbf w=X^T\mathbf y$ |
| Soluzione chiusa | $\mathbf w=(X^TX)^{-1}X^T\mathbf y$ |
| Gradiente MSE | $\nabla E=-2X^T(\mathbf y-X\mathbf w)$ |
| One-vs-all | $y^*=\arg\max_i\mathbf w_i^T\mathbf x$; frontiere $(\mathbf w_i-\mathbf w_j)^T\mathbf x=0$ |
| All-pairs | $C(C-1)/2$ classificatori, voto |
| NB log-lineare | $\log f_i(\mathbf x)=\sum_k N_{k\mathbf x}\log\theta_{ky_i}+\log\frac{\lvert D_i\rvert}{\lvert D\rvert}$ |

### Domande tipiche
> [!question]- Differenza tra apprendimento generativo e discriminativo? Pro e contro?
> Generativo: modella la distribuzione dei dati e ricava la frontiera con Bayes. Discriminativo: modella direttamente la funzione discriminante / la frontiera. Pro del discriminativo: non serve modellare distribuzioni complesse, i parametri sono concentrati sull'obiettivo. Contro: meno flessibile, niente inferenze arbitrarie, non si generano dati.

> [!question]- Dimostra che $\mathbf w$ è ortogonale all'iperpiano di decisione.
> Per $\mathbf x,\mathbf x'\in H$: $\mathbf w^T\mathbf x+w_0=0=\mathbf w^T\mathbf x'+w_0$; sottraendo $\mathbf w^T(\mathbf x-\mathbf x')=0$, e $\mathbf x-\mathbf x'$ è una direzione qualsiasi dell'iperpiano.

> [!question]- Margine funzionale e geometrico: definizioni e derivazione della distanza punto-iperpiano.
> Funzionale: $f(\mathbf x)$, confidenza, dipende dalla scala di $\mathbf w$. Geometrico: $r=f(\mathbf x)/\lVert\mathbf w\rVert$, distanza con segno. Derivazione: $\mathbf x=\mathbf x^p+r\mathbf w/\lVert\mathbf w\rVert$, si applica $f$ e si usa $f(\mathbf x^p)=0$ e $\mathbf w^T\mathbf w=\lVert\mathbf w\rVert^2$.

> [!question]- Cos'è il perceptron e cosa può rappresentare?
> Un neurone: combinazione lineare degli input + attivazione a soglia (segno). Rappresenta insiemi linearmente separabili, tra cui AND, OR, NAND, NOT; quindi ogni formula logica con due livelli (DNF/CNF). Non rappresenta XOR con un solo neurone; formule complesse possono richiedere un numero esponenziale di perceptron.

> [!question]- Perché non si usa la misclassification loss? Qual è la loss del perceptron e la sua regola di aggiornamento?
> È costante a tratti: gradiente nullo quasi ovunque. Loss del perceptron: somma di $-yf(\mathbf x)$ sugli esempi sbagliati (margini funzionali degli errori). Gradiente $\sum_{D_E}-y\mathbf x$; regola stocastica $\mathbf w\leftarrow\mathbf w+\eta y\mathbf x$ per ogni errore. Converge se i dati sono linearmente separabili.

> [!question]- Discesa del gradiente: algoritmo, ruolo del learning rate, versione stocastica.
> $\mathbf w\leftarrow\mathbf w-\eta\nabla E$ finché il gradiente è circa zero; converge a un ottimo locale per $\eta$ piccolo; $\eta$ troppo piccolo è lento, troppo grande diverge. Stocastica: un passo per esempio, passi veloci e può aiutare a uscire dai minimi locali.

> [!question]- Descrivi la logistic regression e deriva il gradiente.
> $P(y=1\mid\mathbf x)=\sigma(\mathbf w^T\mathbf x+w_0)$, frontiera lineare (come il perceptron) ma output probabilistico. Si massimizza la likelihood condizionata = si minimizza la cross-entropy. Con la catena e $\sigma'=\sigma(1-\sigma)$: $\nabla E=\sum(p_i-y_i)\mathbf x_i$. Aggiornamento proporzionale a errore × feature. Regolarizzazione L2 = MAP con prior Gaussiano.

> [!question]- Regressione lineare: perché non basta risolvere $X\mathbf w=\mathbf y$? Deriva la soluzione ai minimi quadrati.
> $X$ è rettangolare ($n>d$), sistema sovradeterminato, nessuna soluzione esatta. Si minimizza $(\mathbf y-X\mathbf w)^T(\mathbf y-X\mathbf w)$: gradiente nullo → $X^TX\mathbf w=X^T\mathbf y$ → $\mathbf w=(X^TX)^{-1}X^T\mathbf y$ (inversa sinistra, esiste se le feature sono linearmente indipendenti). Se $d$ è grande si usa la discesa del gradiente.

> [!question]- Come si fa classificazione multiclasse con classificatori lineari binari?
> One-vs-all: $C$ classificatori (classe contro resto), predizione = argmax del margine funzionale, frontiere $(\mathbf w_i-\mathbf w_j)^T\mathbf x=0$. All-pairs: $C(C-1)/2$ classificatori (classe contro classe), predizione per voto.

> [!question]- Quali classificatori generativi sono lineari? Mostra che il Naive Bayes è log-lineare.
> Gaussiane con covarianza condivisa e Naive Bayes. NB: $\log f_i(\mathbf x)=\sum_kN_{k\mathbf x}\log\theta_{ky_i}+\log P(y_i)$, lineare nel vettore dei conteggi $\mathbf x'$ con pesi $\log\theta_{ky_i}$ e bias $\log P(y_i)$.
