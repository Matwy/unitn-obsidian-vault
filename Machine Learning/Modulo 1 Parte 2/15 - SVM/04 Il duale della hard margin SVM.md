---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Il duale della hard margin SVM
Slide: [[15_svm.pdf#page=11|11]]–[[15_svm.pdf#page=16|16]] · Indice: [[00 Indice SVM]] · Teoria: [[02 Ottimizzazione vincolata - Lagrangiana e KKT|02 KKT]], [[03 Dualità - dal primale al duale|03 Dualità]] · Dopo: [[05 KKT e support vector]]

> [!abstract] In breve
> Si applica la ricetta della [[03 Dualità - dal primale al duale#4. Ricetta: come si costruisce il duale|nota 03 §4]] al primale $\min\frac12\lVert\mathbf w\rVert^2$ s.a. $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$. Le derivate danno $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ (si sostituisce) e $\sum_i\alpha_iy_i=0$ (diventa un vincolo). Sostituendo resta
> $$\max_{\boldsymbol\alpha}\ \sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j\quad\text{s.a.}\quad\alpha_i\ge0,\ \sum_i\alpha_iy_i=0$$
> Un QP con $m$ variabili in cui i dati compaiono **solo come prodotti scalari**.

---

## 1. Punto di partenza
Primale ([[01 Margine massimo e hard margin SVM#6. Hard margin SVM: il problema primale|nota 01 §6]]):
$$
\min_{\mathbf w,w_0}\ \frac12\lVert\mathbf w\rVert^2\qquad\text{s.a.}\quad y_i(\mathbf w^T\mathbf x_i+w_0)-1\ge0,\quad i=1,\dots,m
$$
- variabili **primali**: $\mathbf w\in\mathbb R^d$ e $w_0\in\mathbb R$;
- vincolo $i$-esimo: $g_i(\mathbf w,w_0)=y_i(\mathbf w^T\mathbf x_i+w_0)-1$;
- $m=\lvert D\rvert$ esempi → $m$ vincoli → $m$ moltiplicatori $\alpha_1,\dots,\alpha_m$ (variabili **duali**), **uno per esempio di training**.

---

## 2. Passo 1 – La Lagrangiana
([[15_svm.pdf#page=11|slide 11]])

Obiettivo meno somma di moltiplicatore × vincolo:
$$
\boxed{\;L(\mathbf w,w_0,\boldsymbol\alpha)=\frac12\lVert\mathbf w\rVert^2-\sum_{i=1}^m\alpha_i\big(y_i(\mathbf w^T\mathbf x_i+w_0)-1\big),\qquad\alpha_i\ge0\;}
$$
Si **minimizza** rispetto a $\mathbf w,w_0$ e si **massimizza** rispetto agli $\alpha_i$: la soluzione è un **punto di sella** ([[03 Dualità - dal primale al duale#Il punto di sella|nota 03 §3]]).

Per i passi successivi conviene **aprire la parentesi** e separare i quattro pezzi:
$$
L=\underbrace{\frac12\lVert\mathbf w\rVert^2}_{\text{(a)}}\ \underbrace{-\sum_i\alpha_iy_i\,\mathbf w^T\mathbf x_i}_{\text{(b)}}\ \underbrace{-\,w_0\sum_i\alpha_iy_i}_{\text{(c)}}\ \underbrace{+\sum_i\alpha_i}_{\text{(d)}}
$$
(Il $-1$ dentro la parentesi, moltiplicato per $-\alpha_i$, dà $+\alpha_i$: è il pezzo (d).)

Chi dipende da cosa:

| Pezzo | dipende da $\mathbf w$? | da $w_0$? |
|---|---|---|
| (a) | sì, quadratico | no |
| (b) | sì, lineare | no |
| (c) | no | sì, **lineare** |
| (d) | no | no |

---

## 3. Passo 2 – Derivate rispetto alle variabili primali
([[15_svm.pdf#page=12|slide 12]])

### Rispetto a $w_0$
Solo il pezzo (c) contiene $w_0$:
$$
\frac{\partial L}{\partial w_0}=-\sum_{i=1}^m\alpha_iy_i=0\quad\Rightarrow\quad\boxed{\sum_{i=1}^m\alpha_iy_i=0}
$$
Questa equazione **non contiene $w_0$**: non permette di ricavarlo. È il caso "variabile che compare solo linearmente" della [[03 Dualità - dal primale al duale#5. Il punto delicato: perché alcune derivate diventano vincoli|nota 03 §5]]: se $\sum\alpha_iy_i\ne0$, il min su $w_0$ di $-w_0\sum\alpha_iy_i$ è $-\infty$. Quindi diventa un **vincolo del duale**.

> [!tip] Lettura
> $\sum_{i:y_i=+1}\alpha_i=\sum_{i:y_i=-1}\alpha_i$: il "peso" totale dato agli esempi positivi è uguale a quello dato ai negativi. Le due classi "spingono" sulla frontiera con la stessa forza totale.

### Rispetto a $\mathbf w$
Contribuiscono (a) e (b). Componente per componente, con $\mathbf w=(w_1,\dots,w_d)$:
- (a): $\frac12\lVert\mathbf w\rVert^2=\frac12\sum_kw_k^2$ → $\dfrac{\partial}{\partial w_k}=w_k$, quindi $\nabla_\mathbf w(a)=\mathbf w$;
- (b): $\mathbf w^T\mathbf x_i=\sum_kw_kx_{ik}$ → $\dfrac{\partial}{\partial w_k}\big(-\alpha_iy_i\mathbf w^T\mathbf x_i\big)=-\alpha_iy_ix_{ik}$, quindi $\nabla_\mathbf w(b)=-\sum_i\alpha_iy_i\mathbf x_i$.

$$
\nabla_\mathbf wL=\mathbf w-\sum_{i=1}^m\alpha_iy_i\mathbf x_i=\mathbf 0\quad\Rightarrow\quad\boxed{\mathbf w=\sum_{i=1}^m\alpha_iy_i\mathbf x_i}
$$
Questa **esprime** $\mathbf w$ in funzione delle $\boldsymbol\alpha$ → la **sostituisco**.

Lettura: **il vettore dei pesi è una combinazione lineare degli esempi di training**, ognuno pesato da $\alpha_iy_i$. Gli esempi positivi tirano $\mathbf w$ verso di sé, quelli negativi lo spingono via; un esempio con $\alpha_i=0$ non conta.

---

## 4. Passo 3 – Sostituzione
([[15_svm.pdf#page=13|slide 13]])

Sostituisco $\mathbf w=\sum_j\alpha_jy_j\mathbf x_j$ (uso l'indice $j$ per non confonderlo con la $i$ delle somme già presenti) nei quattro pezzi.

**(a)** Norma di una somma ([[00a Prerequisiti SVM#6. Espandere la norma di una somma|prerequisiti §6]]):
$$
\frac12\lVert\mathbf w\rVert^2=\frac12\Big(\sum_i\alpha_iy_i\mathbf x_i\Big)^T\Big(\sum_j\alpha_jy_j\mathbf x_j\Big)=\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j
$$

**(b)** Metto la somma dentro il prodotto scalare:
$$
-\sum_i\alpha_iy_i\,\mathbf w^T\mathbf x_i=-\sum_i\alpha_iy_i\Big(\sum_j\alpha_jy_j\mathbf x_j\Big)^T\mathbf x_i=-\sum_{i,j}\alpha_i\alpha_jy_iy_j\,\mathbf x_j^T\mathbf x_i
$$
È **la stessa doppia somma** di (a) (perché $\mathbf x_j^T\mathbf x_i=\mathbf x_i^T\mathbf x_j$), con coefficiente $-1$ invece di $+\frac12$.

> [!tip] Scorciatoia
> (b) si può scrivere anche come $-\mathbf w^T\big(\sum_i\alpha_iy_i\mathbf x_i\big)=-\mathbf w^T\mathbf w=-\lVert\mathbf w\rVert^2$. Quindi (a)+(b) $=\frac12\lVert\mathbf w\rVert^2-\lVert\mathbf w\rVert^2=-\frac12\lVert\mathbf w\rVert^2$. Stesso risultato in una riga.

**(c)** $-w_0\sum_i\alpha_iy_i=-w_0\cdot0=0$ per il vincolo del passo 2. Ecco perché $w_0$ **sparisce** dal duale.

**(d)** $\sum_i\alpha_i$: resta così.

**Somma**: (a)+(b) $=\big(\frac12-1\big)\sum_{i,j}(\dots)=-\frac12\sum_{i,j}(\dots)$, quindi
$$
\boxed{\;L(\boldsymbol\alpha)=\sum_{i=1}^m\alpha_i-\frac12\sum_{i=1}^m\sum_{j=1}^m\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j\;}
$$
È la **funzione duale** $q(\boldsymbol\alpha)$: dipende solo dalle $\boldsymbol\alpha$, e va **massimizzata**.

---

## 5. Passo 4 – Il problema duale
([[15_svm.pdf#page=14|slide 14]])

$$
\boxed{\;\max_{\boldsymbol\alpha\in\mathbb R^m}\ \sum_{i=1}^m\alpha_i-\frac12\sum_{i,j=1}^m\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j\qquad\text{s.a.}\quad\alpha_i\ge0\ \ \forall i,\qquad\sum_{i=1}^m\alpha_iy_i=0\;}
$$

### Da dove viene ogni pezzo
| Pezzo del duale | Origine |
|---|---|
| variabili $\alpha_1,\dots,\alpha_m$ | un moltiplicatore per vincolo, cioè per esempio |
| $\sum_i\alpha_i$ | il "$-1$" dei vincoli (pezzo d) |
| $-\frac12\sum_{i,j}\dots$ | $\frac12\lVert\mathbf w\rVert^2$ e $-\sum\alpha_iy_i\mathbf w^T\mathbf x_i$ dopo aver sostituito $\mathbf w$ |
| $\alpha_i\ge0$ | definizione dei moltiplicatori per vincoli di disuguaglianza (KKT 3) |
| $\sum_i\alpha_iy_i=0$ | derivata rispetto a $w_0$ (che compare solo linearmente) |
| $\max$ | nel duale si massimizza sugli $\alpha$ ([[03 Dualità - dal primale al duale|nota 03]]) |

- È ancora un problema di **ottimizzazione quadratica** (obiettivo quadratico, vincoli lineari).
- Per la **dualità forte** il suo ottimo coincide con quello del primale ([[03 Dualità - dal primale al duale#3. Dualità forte: per le SVM il gap è zero|nota 03 §3]]).

### Forma matriciale
Definisco la matrice $m\times m$
$$
Q_{ij}=y_iy_j\,\mathbf x_i^T\mathbf x_j
$$
(la **matrice di Gram** $G_{ij}=\mathbf x_i^T\mathbf x_j$ con i segni delle etichette). Il duale diventa
$$
\max_{\boldsymbol\alpha}\ \mathbf 1^T\boldsymbol\alpha-\frac12\boldsymbol\alpha^TQ\boldsymbol\alpha\qquad\text{s.a.}\quad\boldsymbol\alpha\ge\mathbf 0,\ \ \mathbf y^T\boldsymbol\alpha=0
$$
$Q$ è semidefinita positiva: $\boldsymbol\alpha^TQ\boldsymbol\alpha=\lVert\sum_i\alpha_iy_i\mathbf x_i\rVert^2\ge0$. Quindi l'obiettivo è **concavo** (una "cupola") e il massimo è unico in valore: problema facile per un solver QP.

> [!important] Un'identità utile all'ottimo
> Il duale si può leggere come $\sum_i\alpha_i-\frac12\lVert\mathbf w\rVert^2$. All'ottimo, per la dualità forte, vale $\frac12\lVert\mathbf w\rVert^2$ (il primale). Quindi
> $$\sum_i\alpha_i^*=\lVert\mathbf w^*\rVert^2\qquad\Rightarrow\qquad\text{margine}=\frac1{\lVert\mathbf w^*\rVert}=\frac1{\sqrt{\sum_i\alpha_i^*}}$$
> Utile per controllare i conti a mano.

---

## 6. Primale o duale?
([[15_svm.pdf#page=15|slide 15]])

| | Primale | Duale |
|---|---|---|
| variabili | $d+1$ ($\mathbf w$ e $w_0$: numero di feature + 1) | $m$ (una $\alpha_i$ per esempio di training) |
| vincoli | $m$ vincoli lineari "generici" | vincoli **semplici**: $\alpha_i\ge0$ (box) + una sola uguaglianza |
| dati | dentro i vincoli, come vettori | solo prodotti scalari $\mathbf x_i^T\mathbf x_j$ |

- Il duale ha vincoli più semplici → più facile da risolvere.
- Si può scegliere il primale se ha **molte meno variabili** (dipende dal problema: poche feature e tantissimi esempi → primale, vedi anche [[09 SVM su larga scala - Pegasos|Pegasos]]).
- Vantaggio decisivo del duale (si vedrà con i kernel, lezione 17): i dati compaiono **solo** tramite i prodotti scalari $\mathbf x_i^T\mathbf x_j$.

---

## 7. Esempio completo risolto a mano
(calcolo mio, non nelle slide)

$A=(0,0)$, $y_A=-1$; $B=(2,0)$, $y_B=+1$; $C=(0,2)$, $y_C=+1$.

**Prodotti scalari** (matrice di Gram):

| | $A$ | $B$ | $C$ |
|---|---|---|---|
| $A$ | 0 | 0 | 0 |
| $B$ | 0 | 4 | 0 |
| $C$ | 0 | 0 | 4 |

**Matrice $Q_{ij}=y_iy_jG_{ij}$**: uguale a $G$ (gli unici elementi non nulli sono sulla diagonale, dove $y_i^2=1$).

**Funzione duale**: la doppia somma ha solo i termini $(B,B)$ e $(C,C)$:
$$
L(\boldsymbol\alpha)=(\alpha_A+\alpha_B+\alpha_C)-\frac12\big(4\alpha_B^2+4\alpha_C^2\big)
$$

**Vincolo di uguaglianza** $\sum\alpha_iy_i=0$: $-\alpha_A+\alpha_B+\alpha_C=0\Rightarrow\alpha_A=\alpha_B+\alpha_C$. Lo **sostituisco** per eliminare $\alpha_A$:
$$
L(\alpha_B,\alpha_C)=2(\alpha_B+\alpha_C)-2\alpha_B^2-2\alpha_C^2
$$

**Massimizzo** (derivate nulle, poi controllo $\alpha\ge0$):
- $\partial_{\alpha_B}$: $2-4\alpha_B=0\Rightarrow\alpha_B=\frac12$
- $\partial_{\alpha_C}$: $2-4\alpha_C=0\Rightarrow\alpha_C=\frac12$
- $\alpha_A=\frac12+\frac12=1$

Tutti $\ge0$ ✓ (se uno fosse uscito negativo, il massimo vincolato sarebbe stato sul bordo $\alpha=0$, come nella [[03 Dualità - dal primale al duale#7. Esempio 2: due vincoli, e il bordo alpha = 0|nota 03 §7]]). Valore: $L=2-\frac12-\frac12=1$.

**Recupero $\mathbf w$** dalla formula del passo 2:
$$
\mathbf w=\alpha_Ay_A\mathbf x_A+\alpha_By_B\mathbf x_B+\alpha_Cy_C\mathbf x_C=1\cdot(-1)(0,0)+\tfrac12(2,0)+\tfrac12(0,2)=(1,1)
$$

**Controlli**:
- primale $\frac12\lVert\mathbf w\rVert^2=\frac12\cdot2=1$ = duale ✓ (dualità forte);
- $\sum\alpha_i=2=\lVert\mathbf w\rVert^2$ ✓ (identità del §5);
- margine $1/\sqrt2\approx0.707$ = distanza di $A$ dalla retta $x_1+x_2=1$ ✓.

$w_0$ **non** esce da qui: si ricava con le KKT nella [[05 KKT e support vector#4. Il bias w0|nota 05 §4]] (viene $w_0=-1$).

> [!note] Curiosità: $A$ è nell'origine
> $\mathbf x_A=\mathbf 0$, quindi $A$ non contribuisce a $\mathbf w$ anche se $\alpha_A=1$. Però conta eccome: entra nel vincolo $\sum\alpha_iy_i=0$ e determina $w_0$.

---

## 8. La funzione di decisione
([[15_svm.pdf#page=16|slide 16]])

Sostituendo $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ in $f(\mathbf x)=\mathbf w^T\mathbf x+w_0$:
$$
\boxed{\;f(\mathbf x)=\sum_{i=1}^m\alpha_iy_i\,\mathbf x_i^T\mathbf x+w_0\;}
$$
- È una **combinazione lineare di prodotti scalari** tra i punti di training e il punto di test.
- Il prodotto scalare è una specie di **similarità** tra punti.
- I pesi sono $\alpha_iy_i$: un $\alpha_i$ grande dà un grande contributo **verso la classe $y_i$** (moltiplicato per la similarità).
- Solo i termini con $\alpha_i>0$ contano: nella somma bastano i **support vector** ([[05 KKT e support vector]]).

Lettura intuitiva: "il nuovo punto somiglia di più ai support vector positivi o a quelli negativi?" (è parente del k-NN, ma con pesi imparati e pochi punti).

> [!example] Classifico $\mathbf x=(1,2)$ con la forma duale
> $$f(\mathbf x)=\underbrace{1\cdot(-1)\cdot0}_{A}+\underbrace{\tfrac12\cdot(+1)\cdot2}_{B:\ (2,0)^T(1,2)=2}+\underbrace{\tfrac12\cdot(+1)\cdot4}_{C:\ (0,2)^T(1,2)=4}+\underbrace{(-1)}_{w_0}=2>0\ \Rightarrow\ +1$$
> Con la forma primale: $(1,1)^T(1,2)-1=2$ ✓.

---

## 9. Riepilogo della derivazione
| Passo | Cosa si fa | Risultato |
|---|---|---|
| 1 | Lagrangiana | $L=\frac12\lVert\mathbf w\rVert^2-\sum\alpha_i(y_i(\mathbf w^T\mathbf x_i+w_0)-1)$ |
| 2a | $\partial L/\partial w_0=0$ | $\sum\alpha_iy_i=0$ → **vincolo** |
| 2b | $\nabla_\mathbf wL=0$ | $\mathbf w=\sum\alpha_iy_i\mathbf x_i$ → **sostituzione** |
| 3 | sostituisco | $\sum\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\mathbf x_i^T\mathbf x_j$ |
| 4 | duale | max di quella, s.a. $\alpha_i\ge0$, $\sum\alpha_iy_i=0$ |
| 5 | dopo il solver | $\mathbf w$ dalla 2b, $w_0$ dalle KKT (nota 05) |
