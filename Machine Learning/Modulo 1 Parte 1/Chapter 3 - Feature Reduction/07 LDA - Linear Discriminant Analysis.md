---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – LDA: Linear Discriminant Analysis
Slide: [[Machine Learning-Chapter-3.pdf#page=50|slide 50]] → [[Machine Learning-Chapter-3.pdf#page=56|slide 56]] · [[00 Indice Chapter 3|↑ Indice]]

## Obiettivo ([[Machine Learning-Chapter-3.pdf#page=50|slide 50]])
Mentre la PCA cerca direzioni efficienti per la **rappresentazione**, l'analisi discriminante cerca direzioni efficienti per la **discriminazione**.

Dati $\mathbf{x}_1,\dots,\mathbf{x}_N\in\mathbb{R}^n$ divisi in due sottoinsiemi $X_1$ e $X_2$ (classi $\omega_1$ e $\omega_2$), l'obiettivo è trovare una **proiezione su una retta**
$$
y=\mathbf{w}^t\mathbf{x}
$$
tale che i punti di $X_1$ e di $X_2$ risultino **ben separati**.

Da $n$ dimensioni a **1 sola** (per due classi). È un metodo **supervisionato**: usa le etichette.

## Illustrazione ([[Machine Learning-Chapter-3.pdf#page=51|slide 51]])
Lo stesso insieme di campioni (punti neri e rossi in 2-D) proiettato su due rette diverse, di direzione $\mathbf{w}$:
- **A sinistra**: $\mathbf{w}$ a 45°, i punti proiettati delle due classi si **mescolano**.
- **A destra**: $\mathbf{w}$ quasi orizzontale, i punti neri finiscono tutti a sinistra e i rossi a destra: **separazione** netta.

Morale: la **direzione** su cui proietti fa tutta la differenza. LDA la sceglie in modo ottimo.

## Criterio di Fisher ([[Machine Learning-Chapter-3.pdf#page=52|slide 52]])
Dopo la proiezione, per ogni classe $i$ definiamo:
- **media campionaria proiettata**: $\tilde m_i=\dfrac{1}{\#(X_i)}\sum_{y\in\omega_i}y$
- **scatter** (dispersione) dei campioni proiettati: $\tilde s_i^2=\sum_{y\in\omega_i}(y-\tilde m_i)^2$

Funzione criterio per la miglior separazione:
$$
J(\mathbf{w})=\frac{\lVert\tilde m_1-\tilde m_2\rVert^2}{\tilde s_1^2+\tilde s_2^2}
$$
È il **discriminante lineare di Fisher**. Interpretazione geometrica: la miglior proiezione rende la **differenza tra le medie il più grande possibile rispetto alla varianza**.

![[07 LDA - criterio di Fisher.svg]]

> [!note] Il grafico della lavagna
> Dopo la proiezione ogni classe è un insieme di numeri sulla retta $y$, e la sua distribuzione si disegna come una **campana**:
> - $\tilde m_i$ è il **centro** della campana;
> - $\tilde s_i$ ne misura la **larghezza**. $\tilde s_i^2$ è una somma e non una media, quindi è la varianza della classe moltiplicata per $\#(X_i)$. La deviazione standard vera è $\tilde s_i/\sqrt{\#(X_i)}$, ma l'idea non cambia: $\tilde s_i$ grande vuol dire campana larga.
>
> $J$ è grande quando i centri sono **lontani** e le campane sono **strette**, cioè quando le due campane si sovrappongono poco. A parità di distanza tra i centri (pannello ②), la direzione con le campane strette vince.

> [!tip] Perché non basta massimizzare la distanza tra le medie
> Potrei allontanare le medie proiettate scegliendo una direzione in cui però anche ogni classe si "spalma" molto → le classi si sovrappongono lo stesso. Il denominatore penalizza esattamente questo: voglio classi **lontane** (numeratore) **e compatte** (denominatore). Nota che $J$ non dipende dalla **lunghezza** di $\mathbf{w}$, solo dalla direzione.

## Scatter matrices ([[Machine Learning-Chapter-3.pdf#page=53|slide 53]])
Per calcolare il $\mathbf{w}$ ottimo si definiscono, **nello spazio originale**:

**Scatter matrix di classe** $S_i$ (dispersione dentro la classe $i$):
$$
S_i=\sum_{\mathbf{x}\in X_i}(\mathbf{x}-\mathbf{m}_i)(\mathbf{x}-\mathbf{m}_i)^t,\qquad \mathbf{m}_i=\frac{1}{\#(X_i)}\sum_{\mathbf{x}\in X_i}\mathbf{x}
$$

**Within-class scatter matrix** $S_W$ (dispersione intra-classe totale):
$$
S_W=S_1+S_2
$$

**Between-class scatter matrix** $S_B$ (dispersione inter-classe):
$$
S_B=(\mathbf{m}_1-\mathbf{m}_2)(\mathbf{m}_1-\mathbf{m}_2)^t
$$

> [!example] Come si collegano al criterio di Fisher
> Proiettando: $\tilde m_i=\mathbf{w}^t\mathbf{m}_i$, quindi $(\tilde m_1-\tilde m_2)^2=\mathbf{w}^t(\mathbf{m}_1-\mathbf{m}_2)(\mathbf{m}_1-\mathbf{m}_2)^t\mathbf{w}=\mathbf{w}^tS_B\mathbf{w}$.
> $\tilde s_i^2=\sum(\mathbf{w}^t\mathbf{x}-\mathbf{w}^t\mathbf{m}_i)^2=\mathbf{w}^tS_i\mathbf{w}$, quindi $\tilde s_1^2+\tilde s_2^2=\mathbf{w}^tS_W\mathbf{w}$.

## Soluzione ([[Machine Learning-Chapter-3.pdf#page=54|slide 54]])
Il criterio diventa un **rapporto di forme quadratiche** (Rayleigh quotient generalizzato):
$$
J(\mathbf{w})=\frac{\mathbf{w}^tS_B\mathbf{w}}{\mathbf{w}^tS_W\mathbf{w}}
$$
> [!important] $\mathbf{w}$ ottimo
> $$\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$$

> [!example] Derivazione (per capire, non richiesta)
> Ponendo il gradiente di $J$ a zero si ottiene il problema agli autovalori generalizzato $S_B\mathbf{w}=\lambda S_W\mathbf{w}$. Ma $S_B\mathbf{w}=(\mathbf{m}_1-\mathbf{m}_2)\underbrace{(\mathbf{m}_1-\mathbf{m}_2)^t\mathbf{w}}_{\text{scalare}}$ è sempre **parallelo** a $(\mathbf{m}_1-\mathbf{m}_2)$. Quindi $S_W\mathbf{w}\propto\mathbf{m}_1-\mathbf{m}_2$, cioè $\mathbf{w}\propto S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$. La scala di $\mathbf{w}$ è irrilevante.

**Interpretazione**: parti dalla direzione "ingenua" $\mathbf{m}_1-\mathbf{m}_2$ (congiungente delle medie) e la **correggi** con $S_W^{-1}$, che schiaccia le direzioni in cui le classi sono molto disperse (→ [[00a Prerequisiti Chapter 3#3.6 Matrice inversa in una formula: cosa fa|prerequisiti]]). Se $S_W\propto I$, $\mathbf{w}\propto\mathbf{m}_1-\mathbf{m}_2$.

**Proprietà delle matrici**:
- $S_W$ è **simmetrica** e **semidefinita positiva**; è di solito **non singolare** (invertibile) se $N>n$ (più campioni che dimensioni: se no, l'Hughes effect colpisce anche qui).
- $S_B$ è anch'essa simmetrica e semidefinita positiva, ma ha **rango al più 1** (è colonna × riga, → [[00a Prerequisiti Chapter 3#3.5 Rango|rango]]).

> [!example] Esempio numerico da fare a mano (non nelle slide)
> Classe 1: $(0,0),(2,2),(1,0),(1,2)$ → $\mathbf{m}_1=(1,1)$. Classe 2: $(3,0),(5,2),(4,0),(4,2)$ → $\mathbf{m}_2=(4,1)$.
> Scarti classe 1: $(-1,-1),(1,1),(0,-1),(0,1)$ → $S_1=\begin{pmatrix}2&2\\2&4\end{pmatrix}$; la classe 2 ha la stessa forma → $S_2=S_1$, $S_W=\begin{pmatrix}4&4\\4&8\end{pmatrix}$.
> $S_W^{-1}=\frac1{16}\begin{pmatrix}8&-4\\-4&4\end{pmatrix}$, $\mathbf{m}_1-\mathbf{m}_2=(-3,0)^t$.
> $\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)=\frac1{16}(-24,12)^t\propto(2,-1)^t$.
>
> **Confronto**: la direzione ingenua $(1,0)$ (congiungente delle medie) dà $J=\frac{9}{4}=2.25$; la direzione LDA $(2,-1)$ dà $J=\frac{36}{8}=4.5$, il doppio. Le classi sono allungate lungo $(1,1)$; LDA inclina la retta di proiezione per "sfuggire" a quella dispersione.

## Caso multiclasse ([[Machine Learning-Chapter-3.pdf#page=55|slide 55]])
La generalizzazione a $C$ classi comporta $C-1$ **funzioni discriminanti**: la proiezione va da uno spazio a $n$ dimensioni a uno a **$(C-1)$ dimensioni** ($n\ge C$).

**Within-class scatter matrix**:
$$
S_W=\sum_{i=1}^C S_i
$$
**Between-class scatter matrix** (con $\mathbf{m}$ = **media globale** $\frac1N\sum_{\mathbf{x}\in X}\mathbf{x}$):
$$
S_B=\sum_{i=1}^C\#(X_i)\,(\mathbf{m}_i-\mathbf{m})(\mathbf{m}_i-\mathbf{m})^t
$$
(ogni classe contribuisce con la distanza della propria media dalla media globale, pesata dal suo numero di campioni).

## Criterio e soluzione multiclasse ([[Machine Learning-Chapter-3.pdf#page=56|slide 56]])
$$
J(W)=\frac{|W^tS_BW|}{|W^tS_WW|}
$$
- $W$ è la matrice di trasformazione $n\times(C-1)$ (le colonne sono le $C-1$ direzioni);
- $|\cdot|$ è il **determinante** (generalizza il rapporto di scalari del caso a 2 classi: il determinante di una scatter matrix è un "volume" di dispersione).

> [!tip] Perché il determinante
> Con più direzioni $W^tSW$ è una matrice e non più un numero, quindi serve un modo per ridurla a un solo valore. Il determinante è il **prodotto degli autovalori**, cioè delle varianze lungo gli assi principali: misura il **volume** (l'area dell'ellisse in 2-D, al quadrato) occupato dalla dispersione.
> - **Numeratore** $|W^tS_BW|$: volume delle **medie** attorno alla media globale. Lo voglio **grande**, cioè classi lontane tra loro.
> - **Denominatore** $|W^tS_WW|$: volume dei **campioni** di ogni classe attorno alla propria media. Lo voglio **piccolo**, cioè classi compatte.
>
> È lo stesso rapporto "distanza tra medie / larghezza delle campane" del caso a 2 classi, portato in più dimensioni.

![[07 LDA - determinanti multiclasse.svg]]

> [!important] Soluzione
> $J(W)$ è massima quando le colonne di $W$ sono gli **autovettori di $S_W^{-1}S_B$ con gli autovalori più grandi**.

**Perché al più $C-1$ direzioni**: $S_B$ è la somma di $C$ matrici di rango ≤ 1, e solo $C-1$ di esse sono indipendenti (i vettori $\mathbf{m}_i-\mathbf{m}$ sommano a zero pesati) → **rango di $S_B$ ≤ $C-1$** → **al più $C-1$ autovalori non nulli** di $S_W^{-1}S_B$. Le altre direzioni non separano nulla.

> [!tip] Confronto con il caso a 2 classi
> $C=2$ → $C-1=1$ direzione, $S_B$ di rango 1, e l'unico autovettore utile di $S_W^{-1}S_B$ è proprio $S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$. Tutto torna.

## Algoritmo LDA
```
1. Per ogni classe i:  m_i = media di X_i,   S_i = Σ_{x∈X_i} (x − m_i)(x − m_i)^t
2. S_W = Σ_i S_i
3. m = media globale;   S_B = Σ_i #(X_i) (m_i − m)(m_i − m)^t
4. Autovettori di S_W^{-1} S_B, ordinati per autovalore decrescente
5. W = i primi (C − 1) autovettori         [2 classi: w = S_W^{-1}(m_1 − m_2)]
6. y = W^t x
```

## Autoverifica
> [!question]- Scrivi il criterio di Fisher e spiegalo a parole.
> $J(\mathbf{w})=\frac{(\tilde m_1-\tilde m_2)^2}{\tilde s_1^2+\tilde s_2^2}$: distanza tra le medie proiettate grande **rispetto** alla dispersione delle classi proiettate.

> [!question]- Definisci $S_i$, $S_W$, $S_B$ per 2 classi.
> $S_i=\sum_{X_i}(\mathbf{x}-\mathbf{m}_i)(\cdot)^t$; $S_W=S_1+S_2$; $S_B=(\mathbf{m}_1-\mathbf{m}_2)(\mathbf{m}_1-\mathbf{m}_2)^t$.

> [!question]- Qual è il $\mathbf{w}$ ottimo? Perché compare $S_W^{-1}$?
> $\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$: la congiungente delle medie corretta per la dispersione intra-classe.

> [!question]- Proprietà di $S_W$ e $S_B$?
> Entrambe simmetriche semidefinite positive; $S_W$ non singolare se $N>n$; $S_B$ rango ≤ 1 (2 classi) o ≤ $C-1$ ($C$ classi).

> [!question]- Caso multiclasse: dimensione dello spazio proiettato e soluzione?
> $C-1$ dimensioni; colonne di $W$ = autovettori di $S_W^{-1}S_B$ con autovalori maggiori; al più $C-1$ autovalori non nulli perché $\operatorname{rank}(S_B)\le C-1$.

> [!question]- Cosa cambia in $S_B$ nel caso multiclasse?
> Si misura la distanza di ogni media di classe dalla media **globale**, pesata da $\#(X_i)$: $S_B=\sum_i\#(X_i)(\mathbf{m}_i-\mathbf{m})(\mathbf{m}_i-\mathbf{m})^t$.
