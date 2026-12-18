---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – PCA: Principal Component Analysis
Slide: [[Machine Learning-Chapter-3.pdf#page=41|slide 41]] → [[Machine Learning-Chapter-3.pdf#page=49|slide 49]] · [[00 Indice Chapter 3|↑ Indice]]

## Definizione e criterio ([[Machine Learning-Chapter-3.pdf#page=41|slide 41]])
La **Principal Component Analysis (PCA)**, o **trasformata di Karhunen-Loève**, è un metodo di feature extraction **non supervisionato**, molto usato in pattern recognition e nell'elaborazione di segnali/immagini.

Dati $\mathbf{x}_1,\dots,\mathbf{x}_N\in\mathbb{R}^n$, l'obiettivo è trovare un **sottospazio a $m$ dimensioni** in cui l'**errore di ricostruzione** di ogni $\mathbf{x}_i$ sia **minimo**.

Criterio (errore di ricostruzione nel senso dei **minimi quadrati**):
$$
J_m=\sum_{i=1}^N\left\lVert\sum_{k=1}^m y_{ik}\,\phi_k-\mathbf{x}_i\right\rVert^2
$$
- $\phi_1,\dots,\phi_m$: le **basi** del sottospazio (colonne di $\Phi$);
- $\mathbf{y}_i=(y_{i1},\dots,y_{im})^t$: la **proiezione** di $\mathbf{x}_i$ sul sottospazio;
- $\sum_k y_{ik}\phi_k=\Phi\mathbf{y}_i$: la **ricostruzione** di $\mathbf{x}_i$ usando solo $m$ direzioni.

> Si legge: "somma, su tutti i campioni, del quadrato della distanza tra il campione e la sua ricostruzione da $m$ componenti". Vogliamo le direzioni che rendono questa distanza totale più piccola possibile.

## Soluzione ([[Machine Learning-Chapter-3.pdf#page=42|slide 42]])
> [!important] Teorema
> $J_m$ è minimo quando $\phi_1,\dots,\phi_m$ sono gli $m$ **autovettori della scatter matrix**
> $$S=\sum_{i=1}^N(\mathbf{x}_i-\mathbf{m})(\mathbf{x}_i-\mathbf{m})^t$$
> **con gli autovalori più grandi**. ($S$ è $N$ volte la matrice di covarianza $\Sigma$, oppure $N-1$ volte quella unbiased: stessi autovettori.)

- I coefficienti $\mathbf{y}=(y_1,\dots,y_m)^t$ si chiamano **componenti principali**.
- Ordinando gli autovettori per autovalore **decrescente**: la **massima varianza** dei dati sta sulla **prima** componente principale, la seconda massima sulla seconda, ecc. (→ [[00a Prerequisiti Chapter 3#3.3 Autovettori come "direzioni di massima varianza" ⚠️|prerequisiti]])
- Spesso ci sono **pochi autovalori grandi**: il sottospazio a $m$ dimensioni contiene il **segnale**, le restanti $n-m$ dimensioni contengono in genere **rumore**.

> [!note] Informazione ed entropia
> Perché "varianza grande = informazione"? L'**entropia** misura l'incertezza di una variabile, cioè quanta informazione guadagno quando ne osservo il valore. Una feature quasi costante (varianza ≈ 0) è prevedibile: osservarla non mi dice quasi nulla. Una feature molto dispersa invece è incerta, e osservarla porta molta informazione.
>
> Per una gaussiana 1-D l'entropia (differenziale) cresce col logaritmo della varianza:
> $$h(y)=\tfrac12\log\!\left(2\pi e\,\sigma^2\right)$$
> Nel caso $n$-D:
> $$h(\mathbf x)=\tfrac12\log\!\left((2\pi e)^n\det\Sigma\right)=\sum_{k=1}^n\tfrac12\log\!\left(2\pi e\,\lambda_k\right)$$
> (il determinante è il prodotto degli autovalori).
>
> Cosa significa per la PCA:
> - **Decorrelazione**: nella base degli autovettori la covarianza delle componenti $\mathbf y$ è diagonale, $\mathrm{diag}(\lambda_1,\dots,\lambda_n)$. Le componenti sono scorrelate (indipendenti, se i dati sono gaussiani), quindi non c'è **ridondanza**: l'entropia totale è la **somma** delle entropie delle singole componenti, e ognuna contribuisce $\tfrac12\log(2\pi e\lambda_k)$.
> - **Cosa tenere**: le componenti con $\lambda_k$ grande sono quelle con più entropia, cioè più informazione. Tenere i primi $m$ autovettori conserva la parte di informazione più grande possibile con $m$ numeri (sotto ipotesi gaussiana).
> - **Segnale vs rumore**: nel modello dati = segnale + rumore isotropo, la PCA è anche la proiezione che **massimizza l'informazione mutua** tra $\mathbf x$ e $\mathbf y$ (principio *infomax*). Le direzioni con $\lambda$ piccolo contengono soprattutto rumore.
>
> *Esempio del cubo*: $\lambda_1=\lambda_2=\frac13$, $\lambda_3=\frac1{12}$. La differenza di entropia tra una componente tenuta e quella scartata è $\tfrac12\log_2\frac{1/3}{1/12}=\tfrac12\log_2 4=1$ bit: la direzione $(1,1,1)$ porta 1 bit in meno delle altre due.
>
> ⚠️ L'equivalenza "varianza = informazione" è esatta solo per dati **gaussiani**. Per distribuzioni non gaussiane la varianza non basta: servono metodi come ICA.

> [!tip] Le due facce della PCA
> **Minimizzare l'errore di ricostruzione** ⇔ **massimizzare la varianza conservata**. Infatti varianza totale = varianza conservata + errore di ricostruzione (teorema di Pitagora applicato alle proiezioni ortogonali). L'errore che si commette scartando le componenti $m+1,\dots,n$ è $J_m=\sum_{k=m+1}^n\lambda_k$: la somma degli autovalori scartati.

> [!tip] Come scegliere $m$
> Guarda la **frazione di varianza spiegata** $\frac{\sum_{k\le m}\lambda_k}{\sum_{k\le n}\lambda_k}$ e fermati quando supera una soglia (es. 95%), oppure dove gli autovalori "crollano" (scree plot). Non è nelle slide ma è la pratica standard.

## Illustrazione grafica ([[Machine Learning-Chapter-3.pdf#page=43|slide 43]])
Due nuvole $\omega_1$ e $\omega_2$ in 2-D, allungate lungo una diagonale.
- $\phi_1$ (asse $y_1$): la direzione in cui i dati sono **più dispersi** → **prima componente principale**.
- $\phi_2$ (asse $y_2$): direzione **ortogonale** a $\phi_1$, dispersione minore.
- Il nuovo sistema di assi è **ruotato** rispetto a $(x_1,x_2)$ e centrato nel baricentro $\mathbf{b}$.
- In questo esempio $\phi_1$ coincide anche con la direzione che separa le classi, ma è un **caso fortunato**: PCA non guarda le etichette (vedi [[08 PCA vs LDA]]).

## Algoritmo PCA
```
1. Calcola il baricentro          m = (1/N) Σ_i x_i
2. Centra i dati                  x'_i = x_i − m
3. Calcola la covarianza          Σ = (1/N) Σ_i x'_i x'_i^t   (o la scatter matrix S)
4. Autovalori/autovettori di Σ    λ_1 ≥ λ_2 ≥ … ≥ λ_n,  φ_1, …, φ_n  (ortonormali)
5. Tieni i primi m                Φ = [φ_1 … φ_m]   (n × m)
6. Proietta                       y_i = Φ^t x'_i    (m componenti)
```

## Esempio numerico completo ([[Machine Learning-Chapter-3.pdf#page=44|slide 44–49]])
### Dati (slide 44)
Sei punti in 3-D, vertici di un cubo unitario, due classi (le etichette **non** vengono usate da PCA, servono solo per guardare il risultato):

| Classe $\omega_1$ (●)       | Classe $\omega_2$ (○)       |
| --------------------------- | --------------------------- |
| $\mathbf{x}_{11}=(1,0,0)^t$ | $\mathbf{x}_{21}=(0,0,1)^t$ |
| $\mathbf{x}_{12}=(1,0,1)^t$ | $\mathbf{x}_{22}=(0,1,0)^t$ |
| $\mathbf{x}_{13}=(1,1,0)^t$ | $\mathbf{x}_{23}=(0,1,1)^t$ |

Obiettivo: ridurre da 3 a 2 feature, e da 3 a 1.

### Step 1 – Baricentro (slide 45)
$$\mathbf{m}=\frac16\sum\mathbf{x}=\begin{pmatrix}0.5\\0.5\\0.5\end{pmatrix}$$
(ogni coordinata vale 1 in esattamente 3 punti su 6).

### Step 2 – Centratura $\mathbf{x}'=\mathbf{x}-\mathbf{m}$ (slide 45)
| | | |
|---|---|---|
| $\mathbf{x}'_{11}=(0.5,-0.5,-0.5)^t$ | $\mathbf{x}'_{12}=(0.5,-0.5,0.5)^t$ | $\mathbf{x}'_{13}=(0.5,0.5,-0.5)^t$ |
| $\mathbf{x}'_{21}=(-0.5,-0.5,0.5)^t$ | $\mathbf{x}'_{22}=(-0.5,0.5,-0.5)^t$ | $\mathbf{x}'_{23}=(-0.5,0.5,0.5)^t$ |

### Step 3 – Matrice di covarianza (slide 46)
$$\Sigma_{X'}=\frac1N\sum_i\mathbf{x}'_i{\mathbf{x}'_i}^t=\frac1{12}\begin{pmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}$$

> [!example] Verifica a mano
> Diagonale: ogni coordinata centrata è $\pm0.5$, quindi $\frac16\sum(\pm0.5)^2=\frac16\cdot6\cdot0.25=0.25=\frac3{12}$ ✓.
> Fuori diagonale, es. $(1,2)$: prodotti $x'_1x'_2$ = $-0.25,-0.25,+0.25,+0.25,-0.25,-0.25$ → somma $-0.5$, diviso 6 = $-\frac1{12}$ ✓.

### Step 4 – Autovalori e autovettori (slide 46)
$$\lambda_1=\tfrac13,\quad\lambda_2=\tfrac13,\quad\lambda_3=\tfrac1{12}$$
$$\phi_1=\begin{pmatrix}0.79\\-0.23\\-0.56\end{pmatrix},\quad\phi_2=\begin{pmatrix}0.19\\-0.78\\0.59\end{pmatrix},\quad\phi_3=\begin{pmatrix}0.58\\0.58\\0.58\end{pmatrix}$$

> [!example] Perché questi autovalori
> $\Sigma=\frac1{12}(4I-\mathbf{1}\mathbf{1}^t)$ con $\mathbf{1}=(1,1,1)^t$. Il vettore $\mathbf{1}$ è autovettore di $\mathbf{1}\mathbf{1}^t$ con autovalore 3 → $\Sigma\mathbf{1}=\frac{4-3}{12}\mathbf{1}=\frac1{12}\mathbf{1}$: ecco $\lambda_3=\frac1{12}$ e $\phi_3=\frac{1}{\sqrt3}(1,1,1)\approx(0.58,0.58,0.58)$. Ogni vettore **ortogonale** a $\mathbf{1}$ è annullato da $\mathbf{1}\mathbf{1}^t$ → autovalore $\frac4{12}=\frac13$, con molteplicità 2. Quindi $\phi_1,\phi_2$ sono **una qualunque** coppia ortonormale nel piano $x_1+x_2+x_3=0$ (le slide ne scelgono una): la direzione $(1,1,1)$ è quella in cui i dati variano **meno** (è la diagonale del cubo, e i punti sono "attorno" al centro rispetto a essa).

### Step 5 – Riduzione a 2 feature (slide 47–48)
Matrice di trasformazione (righe = i primi due autovettori):
$$\Phi^t=[\phi_1\;\phi_2]^t=\begin{pmatrix}0.79&-0.23&-0.56\\0.19&-0.78&0.59\end{pmatrix}$$
Applico $\mathbf{y}=\Phi^t\mathbf{x}$ a tutti i campioni:

| | | |
|---|---|---|
| $\mathbf{y}_{11}=(0.79,\;0.19)^t$ | $\mathbf{y}_{12}=(0.23,\;0.78)^t$ | $\mathbf{y}_{13}=(0.56,\;-0.59)^t$ |
| $\mathbf{y}_{21}=(-0.56,\;0.59)^t$ | $\mathbf{y}_{22}=(-0.23,\;-0.78)^t$ | $\mathbf{y}_{23}=(-0.79,\;-0.19)^t$ |

> [!example] Verifica
> $\mathbf{y}_{12}=\Phi^t\mathbf{x}_{12}$ con $\mathbf{x}_{12}=(1,0,1)^t$: $y_1=0.79-0.56=0.23$, $y_2=0.19+0.59=0.78$ ✓.
> Nota: qui proiettare $\mathbf{x}$ o $\mathbf{x}'$ dà lo **stesso** risultato perché $\phi_1,\phi_2\perp(1,1,1)\propto\mathbf{m}$, quindi $\phi_k^t\mathbf{m}=0$. In generale si proietta il dato **centrato**.

**Distribuzione nelle prime due componenti (slide 48)**: nel piano $(y_1,y_2)$ i tre punti ● stanno a destra ($y_1>0$) e i tre ○ a sinistra ($y_1<0$), simmetrici rispetto all'origine. Le due classi risultano separate lungo $y_1$.

### Step 5' – Riduzione a 1 feature (slide 49)
$\Phi=\phi_1$ (solo il primo autovettore). $z=\phi_1^t\mathbf{x}$:

| $\omega_1$ | $\omega_2$ |
|---|---|
| $z_{11}=0.79$ | $z_{21}=-0.56$ |
| $z_{12}=0.23$ | $z_{22}=-0.23$ |
| $z_{13}=0.56$ | $z_{23}=-0.79$ |

Sull'asse $z$: ○ ○ ○ | 0 | ● ● ●. Una sola feature (una combinazione lineare delle tre originali) **separa perfettamente** le due classi. Nessuna delle feature originali da sola ci riuscirebbe: es. $x_2$ vale 0 per $\mathbf{x}_{11},\mathbf{x}_{12},\mathbf{x}_{21}$ (classi miste).

> [!warning] Ma attenzione
> Qui PCA "funziona" per classificare perché la direzione di massima varianza $\phi_1$ ha una componente forte lungo $x_1$, che è proprio la feature che distingue ● ($x_1=1$) da ○ ($x_1=0$). È un caso fortunato: **PCA non sa nulla delle classi**. Vedi i controesempi in [[08 PCA vs LDA]].

## Autoverifica
> [!question]- Qual è il criterio ottimizzato dalla PCA?
> L'errore di ricostruzione ai minimi quadrati $J_m=\sum_i\lVert\sum_ky_{ik}\phi_k-\mathbf{x}_i\rVert^2$, equivalente a massimizzare la varianza conservata.

> [!question]- Dove sta il cambio base e dove nasce l'errore in $J_m$?
> Il cambio base è $y_{ik}=\phi_k^t\mathbf x_i$ (rotazione, nessuna perdita). L'errore nasce dal troncamento a $m$ termini: $\mathbf x-\hat{\mathbf x}=\sum_{k>m}y_k\phi_k$, e per Pitagora $\lVert\mathbf x-\hat{\mathbf x}\rVert^2=\sum_{k>m}y_k^2$. Sommando sui campioni: $J_m=\sum_{k>m}\phi_k^tS\phi_k$, minimo con gli autovettori → $J_m=\sum_{k>m}\lambda_k$.

> [!question]- Qual è la soluzione?
> Le colonne di $\Phi$ sono gli $m$ autovettori della scatter matrix $S=\sum_i(\mathbf{x}_i-\mathbf{m})(\mathbf{x}_i-\mathbf{m})^t$ con gli autovalori più grandi.

> [!question]- Cosa sono le componenti principali? In che ordine vanno?
> Le coordinate $\mathbf{y}=\Phi^t\mathbf{x}$ nelle nuove direzioni; ordinate per autovalore decrescente → varianza decrescente. Prime = segnale, ultime = rumore.

> [!question]- PCA è supervisionata?
> No: usa solo i campioni, non le etichette. Può quindi scegliere direzioni pessime per la classificazione.

> [!question]- Elenca i passi dell'algoritmo.
> Baricentro → centratura → covarianza (o scatter) → autovalori/autovettori → tieni i primi $m$ → proietta.

> [!question]- Nell'esempio delle slide, perché $\lambda_3=1/12$ con autovettore $(1,1,1)/\sqrt3$?
> Perché $\Sigma=\frac1{12}(4I-\mathbf{1}\mathbf{1}^t)$: lungo la diagonale $(1,1,1)$ i dati variano meno; nel piano ortogonale $\lambda=1/3$ (doppio).
