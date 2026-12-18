---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa devi sapere prima del Chapter 3
[[00 Indice Chapter 3|↑ Indice]]

> [!info] Come usare questo file
> Il Chapter 3 dà per scontati: la **Gaussiana multivariata** e la **matrice di covarianza** (già visti in [[00a Prerequisiti Chapter 2]] e [[04 Modelli statistici e modello Gaussiano]]), un po' di **algebra lineare in più** (traccia, rango, autovettori come direzioni, proiezioni), il **classificatore di Bayes** (che verrà formalizzato nel Chapter 4 ma qui serve già l'idea) e due strumenti di **calcolo** (coefficiente binomiale e funzione Gamma).
> Ogni sezione indica **dove viene usata** negli appunti. Fai gli esempi a mano.

---

## 0. L'idea di tutto il capitolo, senza formule
Hai un problema di classificazione (es. riconoscere tipi di terreno da un'immagine satellitare) e per ogni campione hai misurato **tante** feature (es. 200 bande spettrali). Verrebbe da dire: più informazioni ho, meglio classifico. **Falso**: se i campioni di training sono pochi rispetto alle feature, il classificatore "impara a memoria" il rumore e sui dati nuovi va **peggio**. Questo è l'**Hughes effect**.

La cura è **ridurre** le feature, in uno di due modi:
- **Selection**: ne tengo alcune e butto le altre (es. tengo le bande 3, 17 e 42). Devo decidere **come giudicare** un sottoinsieme (misura di separabilità) e **come cercarlo** senza provare tutte le combinazioni.
- **Extraction**: le **mescolo** creando poche feature nuove (es. $y_1 = 0.3x_1 + 0.5x_2 - 0.1x_3+\dots$). Due ricette classiche: **PCA** (tieni le direzioni in cui i dati variano di più) e **LDA** (tieni le direzioni in cui le classi si separano di più).

---

## 1. Notazione nuova del capitolo
Oltre a quella del Chapter 2 ($\mathbf{x}$, $N$, $n$, $\Sigma$, $\mathbf{m}$, …):

| Simbolo | Si legge | Significa |
|---|---|---|
| $\omega_i$ | "omega i" | la **classe** $i$ (es. $\omega_1$ = acqua, $\omega_2$ = bosco) |
| $C$ | | numero di **classi** |
| $P(\omega_i)$ | | **probabilità a priori** della classe: quanto è frequente in generale |
| $p(\mathbf{x}\mid\omega_i)$ | | **densità condizionata alla classe**: com'è distribuito $\mathbf{x}$ dentro la classe $i$ |
| $F=\{x_1,\dots,x_n\}$ | | l'insieme delle $n$ **feature** disponibili (attenzione: qui $x_k$ è la $k$-esima *feature*, non il $k$-esimo campione) |
| $F'\subset F$ | | un **sottoinsieme** di feature candidato |
| $F^*$ | | il sottoinsieme **migliore** |
| $\operatorname{card}(F')$ | "cardinalità" | quante feature ci sono in $F'$ |
| $m$ | | numero di feature **dopo** la riduzione ($m<n$) |
| $J(\cdot)$ | | una **funzione criterio**: numero che dice "quanto è buono" un sottoinsieme o una proiezione |
| $\operatorname{Tr}\{A\}$ | "traccia" | somma degli elementi sulla diagonale di $A$ (sezione 3.1) |
| $\Phi$ | "phi maiuscola" | matrice $n\times m$ le cui **colonne** sono le nuove direzioni $\phi_1,\dots,\phi_m$ |
| $\mathbf{y}=\Phi^t\mathbf{x}$ | | il campione **proiettato** nel nuovo spazio a $m$ dimensioni |
| $\mathbf{w}$ | | un singolo vettore-direzione (LDA a 2 classi) |
| $S$, $S_W$, $S_B$ | "scatter matrix" | matrici di dispersione (= covarianze **non divise per $N$**) |
| $\binom{n}{m}$ | "n su m" | coefficiente binomiale (sezione 4.1) |
| $\Gamma(\cdot)$ | "gamma" | funzione Gamma (sezione 4.2) |
| $\#(X_i)$ | | numero di campioni della classe $i$ |
| $\tilde m_i$, $\tilde s_i^2$ | "m tilde" | media e dispersione **dopo la proiezione** (la tilde = "nello spazio proiettato") |

---

## 2. Il classificatore di Bayes e il suo errore
*Usato in [[02 Feature Selection e Divergenza]] e [[03 Bhattacharyya e Jeffries-Matusita]].*

### 2.1 L'idea
Devo assegnare un punto $\mathbf{x}$ a una classe. Il **teorema di Bayes** ([[00a Prerequisiti Chapter 2#2.5 Teorema di Bayes ⚠️|prereq. Ch. 2]]) dice quanto è credibile ogni classe **dopo** aver visto $\mathbf{x}$:
$$P(\omega_i\mid\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_i)\,P(\omega_i)}{p(\mathbf{x})}$$
Il **classificatore di Bayes** sceglie la classe con posterior più alta. Siccome il denominatore è uguale per tutte le classi, basta confrontare i numeratori:
$$\text{scegli }\omega_i\text{ se } P(\omega_i)\,p(\mathbf{x}\mid\omega_i) > P(\omega_j)\,p(\mathbf{x}\mid\omega_j)$$
È il classificatore **ottimo**: nessun altro può sbagliare meno (se le pdf sono quelle vere).

### 2.2 L'errore di Bayes ⚠️
Anche il classificatore ottimo sbaglia dove le due classi **si sovrappongono**. In ogni punto $\mathbf{x}$ scelgo il numeratore più grande, quindi la "quantità di errore" è quello più **piccolo**:
$$P_e=\int\min\big[P(\omega_i)p(\mathbf{x}\mid\omega_i),\;P(\omega_j)p(\mathbf{x}\mid\omega_j)\big]\,d\mathbf{x}$$
Graficamente: disegna le due curve $P(\omega_i)p(\mathbf{x}\mid\omega_i)$ e $P(\omega_j)p(\mathbf{x}\mid\omega_j)$; l'errore di Bayes è l'**area sotto la curva più bassa**, cioè l'area della zona di sovrapposizione.

> [!example] Intuizione
> Due campane: se sono lontane, la sovrapposizione è quasi zero → $P_e\approx0$. Se sono quasi coincidenti, $P_e$ è grande. **Le misure di separabilità del capitolo sono modi di quantificare "quanto si sovrappongono"** senza calcolare l'integrale (che in $n$ dimensioni è difficilissimo).

### 2.3 Likelihood ratio
Il rapporto $L_{ij}(\mathbf{x})=\dfrac{p(\mathbf{x}\mid\omega_i)}{p(\mathbf{x}\mid\omega_j)}$ dice, in un punto, **quanto la classe $i$ è più plausibile della classe $j$**. Vale 1 dove le due densità sono uguali (massima confusione), ≫1 dove domina $\omega_i$, ≪1 dove domina $\omega_j$. Il suo logaritmo $\ln L_{ij}$ è positivo/negativo/zero negli stessi casi.

---

## 3. Algebra lineare: quello che manca
*Traccia → divergenza; autovettori/proiezioni → PCA e LDA; rango → LDA.*

### 3.1 Traccia
$\operatorname{Tr}\{A\}$ = somma degli elementi sulla **diagonale**.
$$\operatorname{Tr}\begin{pmatrix}2&7\\1&5\end{pmatrix}=2+5=7$$
Proprietà utili: $\operatorname{Tr}\{A+B\}=\operatorname{Tr}\{A\}+\operatorname{Tr}\{B\}$; $\operatorname{Tr}\{AB\}=\operatorname{Tr}\{BA\}$; per un vettore, $\mathbf{v}^tA\mathbf{v}=\operatorname{Tr}\{A\mathbf{v}\mathbf{v}^t\}$ (un numero è la traccia di se stesso). È per questo che nella divergenza Gaussiana compaiono tracce di prodotti di matrici: sono **forme quadratiche mediate**.

### 3.2 Proiezione su una direzione ⚠️
Sia $\mathbf{w}$ un vettore di **lunghezza 1**. La **proiezione** di $\mathbf{x}$ su $\mathbf{w}$ è il numero
$$y=\mathbf{w}^t\mathbf{x}=w_1x_1+w_2x_2+\dots$$
Geometricamente: fai cadere una perpendicolare da $\mathbf{x}$ sulla retta di direzione $\mathbf{w}$ e misuri a che distanza dall'origine cade. **Riduci un vettore a un numero**, tenendo solo "quanto $\mathbf{x}$ va nella direzione $\mathbf{w}$".

> [!example] Esempio
> $\mathbf{w}=(1,0)$: $y=x_1$ → tieni solo la prima coordinata.
> $\mathbf{w}=\frac{1}{\sqrt2}(1,1)$: $\mathbf{x}=(3,1)$ → $y=\frac{3+1}{\sqrt2}\approx2.83$ → posizione lungo la diagonale.

Con $m$ direzioni $\phi_1,\dots,\phi_m$ messe come **colonne** di una matrice $\Phi$ ($n\times m$):
$$\mathbf{y}=\Phi^t\mathbf{x}=\begin{pmatrix}\phi_1^t\mathbf{x}\\ \vdots\\ \phi_m^t\mathbf{x}\end{pmatrix}\in\mathbb{R}^m$$
Ogni riga di $\Phi^t$ produce una nuova feature. **Questa è tutta la feature extraction lineare.** PCA e LDA differiscono solo nel *come scelgono le colonne di $\Phi$*.

**Ricostruzione**: se le $\phi_k$ sono ortonormali, da $\mathbf{y}$ puoi tornare (approssimativamente) indietro con $\hat{\mathbf{x}}=\Phi\mathbf{y}=\sum_k y_k\phi_k$. La differenza $\lVert\hat{\mathbf{x}}-\mathbf{x}\rVert^2$ è l'**errore di ricostruzione** che PCA minimizza.

### 3.3 Autovettori come "direzioni di massima varianza" ⚠️
Ripasso da [[00a Prerequisiti Chapter 2#5.5 Inversa, determinante, autovalori e autovettori|prereq. Ch. 2]]: $A\mathbf{e}=\lambda\mathbf{e}$. Per una **matrice di covarianza** (o scatter) $\Sigma$:
- la **varianza dei dati lungo una direzione unitaria $\mathbf{w}$** è $\mathbf{w}^t\Sigma\mathbf{w}$;
- la direzione che **massimizza** questa varianza è l'autovettore con autovalore **più grande**, e la varianza vale proprio $\lambda_{\max}$;
- gli autovettori di una matrice simmetrica sono **ortogonali** tra loro → formano un nuovo sistema di assi.

> [!example] Esempio da fare a mano
> $\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, autovettori $\mathbf{e}_1=\frac{1}{\sqrt2}(1,1)$ ($\lambda_1=3$) e $\mathbf{e}_2=\frac{1}{\sqrt2}(1,-1)$ ($\lambda_2=1$).
> Varianza lungo $\mathbf{e}_1$: $\mathbf{e}_1^t\Sigma\mathbf{e}_1=\frac12(1,1)\binom{3}{3}=3$ ✓. Lungo $\mathbf{e}_2$: $1$. Lungo l'asse $x_1$, $\mathbf{w}=(1,0)$: $2$ (in mezzo).
> **PCA** terrebbe $\mathbf{e}_1$: proietta i dati sulla diagonale, dove si "allargano" di più.

### 3.4 Come si trovano autovalori e autovettori (2×2)
1. Risolvi $\det(A-\lambda I)=0$ (equazione di 2° grado in $\lambda$).
2. Per ogni $\lambda$ trovato, risolvi $(A-\lambda I)\mathbf{e}=\mathbf{0}$ e normalizza $\mathbf{e}$.

> [!example] Esempio
> $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$: $\det\begin{pmatrix}2-\lambda&1\\1&2-\lambda\end{pmatrix}=(2-\lambda)^2-1=0\Rightarrow\lambda=3,\;1$.
> Per $\lambda=3$: $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}\mathbf{e}=0\Rightarrow e_1=e_2\Rightarrow\mathbf{e}=\frac{1}{\sqrt2}(1,1)$.

Per matrici più grandi (come la $3\times3$ dell'esempio PCA nelle slide) lo fa il computer; all'esame basta sapere **cosa** rappresentano.

### 3.5 Rango
Il **rango** di una matrice è il numero di righe (o colonne) **linearmente indipendenti**, cioè quante "direzioni" davvero contiene.
- La matrice $\mathbf{v}\mathbf{v}^t$ (colonna × riga) ha rango **1**: tutte le sue colonne sono multipli di $\mathbf{v}$.
- Somma di $k$ matrici di rango 1 → rango **al più $k$**.
- Una matrice $n\times n$ con rango $<n$ è **singolare** (determinante 0, non invertibile) e ha almeno un autovalore nullo.

**Dove serve**: $S_B=(\mathbf{m}_1-\mathbf{m}_2)(\mathbf{m}_1-\mathbf{m}_2)^t$ ha rango 1 → in LDA a 2 classi c'è **una sola** direzione utile. Con $C$ classi il rango è al più $C-1$ → al più $C-1$ direzioni.

### 3.6 Matrice inversa in una formula: cosa fa
$\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$: parte dalla direzione "ingenua" che unisce le due medie e la **corregge** tenendo conto di come sono sparpagliati i dati. Se $S_W$ è un multiplo dell'identità (dati sparpagliati ugualmente in tutte le direzioni), l'inversa non cambia niente e $\mathbf{w}\propto\mathbf{m}_1-\mathbf{m}_2$. Se i dati sono allungati in una direzione, $S_W^{-1}$ **penalizza** quella direzione (dividere per una varianza grande) e ruota $\mathbf{w}$.

### 3.7 Scatter matrix vs covarianza
$$S=\sum_{i=1}^N(\mathbf{x}_i-\mathbf{m})(\mathbf{x}_i-\mathbf{m})^t\qquad\Sigma=\frac1N S\;\;\text{(o }\tfrac{1}{N-1}S\text{)}$$
Stessa forma, stessi autovettori; gli autovalori differiscono solo per il fattore $N$. Le slide usano $S$ in PCA e LDA e $\Sigma$ nell'esempio numerico: **non cambia nulla nelle direzioni trovate**.

---

## 4. Strumenti di calcolo
### 4.1 Coefficiente binomiale
*Usato in [[04 Strategie di ricerca - SFS e SBS]].*
$$\binom{n}{m}=\frac{n!}{m!\,(n-m)!}$$
= in quanti modi puoi scegliere $m$ oggetti tra $n$, **senza contare l'ordine**.
> [!example] Esempio
> $\binom{4}{2}=\frac{24}{2\cdot2}=6$: le coppie da $\{1,2,3,4\}$ sono $12,13,14,23,24,34$ ✓.
> $\binom{10}{2}=45$, $\binom{10}{4}=210$, $\binom{200}{30}\approx4\cdot10^{35}$: **esplode**. È il motivo per cui la ricerca esaustiva è impraticabile.

### 4.2 Funzione Gamma
*Usata in [[01 Introduzione e Hughes Effect]] (volume dell'ipersfera).*
$\Gamma(x)$ è il "fattoriale esteso ai numeri reali": $\Gamma(k)=(k-1)!$ per $k$ intero, e $\Gamma(1/2)=\sqrt\pi$, $\Gamma(x+1)=x\,\Gamma(x)$.
Ti serve solo per leggere la formula del volume dell'ipersfera; non devi saperla calcolare.

### 4.3 Volume di ipercubo e ipersfera
- Ipercubo di lato $2r$ in $n$ dimensioni: $V_c=(2r)^n$ (quadrato: $(2r)^2$, cubo: $(2r)^3$ …).
- Ipersfera di raggio $r$: $V_s=\dfrac{2r^n\,\pi^{n/2}}{n\,\Gamma(n/2)}$. Verifica: $n=2$ → $\frac{2r^2\pi}{2\cdot\Gamma(1)}=\pi r^2$ ✓ (area del cerchio); $n=3$ → $\frac{2r^3\pi^{3/2}}{3\cdot\Gamma(3/2)}=\frac{2r^3\pi^{3/2}}{3\cdot\frac{\sqrt\pi}{2}}=\frac43\pi r^3$ ✓.

---

## 5. Concetti di ML che il capitolo dà per scontati
### 5.1 Overfitting con pochi dati e tante feature
Ripasso da [[00a Prerequisiti Chapter 2#8.6 Overfitting e underfitting|prereq. Ch. 2]]. Con $n$ feature, una Gaussiana ha $n$ medie e $n(n+1)/2$ elementi di covarianza da stimare. Con $n=200$ sono **20 100** numeri; con $N=1000$ campioni ne hai in media 0.05 per parametro. Le stime sono rumore, e il classificatore che le usa sbaglia.

### 5.2 Accuratezza su training vs test
Il grafico dell'Hughes effect (slide 11) è **sull'accuratezza su campioni di test** (mai visti in training). Su training l'accuratezza continuerebbe a salire aggiungendo feature: è proprio la differenza tra le due curve che rivela l'overfitting.

### 5.3 Supervisionato vs non supervisionato
- **Supervisionato**: uso le **etichette** di classe dei campioni di training. Feature selection con misure di separabilità e **LDA** sono supervisionati.
- **Non supervisionato**: uso solo i campioni, senza etichette. **PCA** è non supervisionata: cerca le direzioni di massima varianza **senza sapere** quali punti stanno in quale classe. Per questo può scegliere direzioni pessime per classificare ([[08 PCA vs LDA]]).

### 5.4 Ottimo vs subottimo
Un algoritmo **ottimo** trova la soluzione migliore in assoluto (ma può costare troppo). Un algoritmo **subottimo** trova una soluzione buona, non necessariamente la migliore, in tempo ragionevole. SFS e SBS sono subottimi per via del **nesting effect**: una scelta fatta non viene mai rivista.

---

## 6. Mini-dizionario inglese → italiano
| Inglese (slide) | Italiano |
|---|---|
| feature reduction | riduzione delle feature (delle dimensioni) |
| feature selection / extraction | selezione / estrazione di feature |
| curse of dimensionality | maledizione della dimensionalità |
| Hughes effect | effetto Hughes (= peggioramento oltre un certo numero di feature) |
| separability measure | misura di separabilità (tra classi) |
| class-conditional density | densità condizionata alla classe |
| prior probability | probabilità a priori |
| likelihood ratio | rapporto di verosimiglianza |
| upper bound | limite superiore (maggiorante) |
| saturating behavior | comportamento saturante (tende a un valore massimo) |
| exhaustive search | ricerca esaustiva (prova tutto) |
| bottom-up / top-down | dal basso (parti da vuoto) / dall'alto (parti da tutto) |
| nesting effect | effetto di annidamento (scelte irreversibili) |
| scatter matrix | matrice di dispersione |
| within-class / between-class | intra-classe / inter-classe |
| reconstruction error | errore di ricostruzione |
| least squares | minimi quadrati |
| eigenvalue / eigenvector | autovalore / autovettore |
| trace / determinant / rank | traccia / determinante / rango |
| nonsingular | non singolare (invertibile) |
| barycenter | baricentro (media dei punti) |
| band (remote sensing) | banda spettrale (= una feature per pixel) |

---

## 7. Checklist: sei pronto?
> [!question]- Cos'è l'errore di Bayes, geometricamente?
> L'area della zona in cui le curve $P(\omega_i)p(\mathbf{x}\mid\omega_i)$ si sovrappongono (integrale del minimo).

> [!question]- Cosa vuol dire proiettare $\mathbf{x}$ su $\mathbf{w}$?
> Calcolare $y=\mathbf{w}^t\mathbf{x}$: la coordinata di $\mathbf{x}$ lungo la retta di direzione $\mathbf{w}$. Da vettore a numero.

> [!question]- Qual è la direzione in cui i dati hanno varianza massima?
> L'autovettore di $\Sigma$ con autovalore massimo; la varianza lungo di esso vale $\lambda_{\max}$.

> [!question]- Che rango ha $\mathbf{v}\mathbf{v}^t$? E una somma di $k$ matrici di rango 1?
> 1; al più $k$.

> [!question]- Quanti sottoinsiemi di 30 feature su 200 esistono?
> $\binom{200}{30}\approx4\cdot10^{35}$.

> [!question]- Differenza tra scatter matrix e covarianza?
> Solo il fattore $1/N$: stessi autovettori.

> [!question]- PCA e LDA: quale usa le etichette?
> LDA (supervisionata). PCA no (non supervisionata).
