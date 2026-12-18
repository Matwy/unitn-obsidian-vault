---
date: 2026/10/13
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
  - prerequisiti
Materia: "[[Machine Learning/Machine Learning]]"
---
# 00a – Prerequisiti: cosa serve prima delle SVM
Indice: [[00 Indice SVM]] · Slide: [[15_svm.pdf]]

> [!info] Come usare questo file
> Le SVM sono un classificatore lineare (lezione 14) addestrato risolvendo un **problema di ottimizzazione con vincoli di disuguaglianza**. Il grosso della matematica nuova è lì: moltiplicatori di Lagrange con disuguaglianze, condizioni KKT, problema duale. Qui c'è un riepilogo di margini e iperpiani, più tutti gli strumenti di ottimizzazione usati senza spiegazione. Nella triennale: [[9 SVM]].

---

## 1. Riepilogo dalla lezione 14: iperpiani e margini
- Classificatore lineare: $f(\mathbf x)=\mathbf w^T\mathbf x+w_0$, predizione $\operatorname{sign}f(\mathbf x)$, etichette $y\in\{-1,+1\}$.
- $y\,f(\mathbf x)>0$ ⇔ esempio classificato **correttamente**; più è grande, più la predizione è "sicura".
- **Margine funzionale** $f(\mathbf x)$; **margine geometrico** (distanza con segno dall'iperpiano) $f(\mathbf x)/\lVert\mathbf w\rVert$.
- Moltiplicare $(\mathbf w,w_0)$ per una costante $\alpha>0$ lascia **lo stesso iperpiano**, scala i margini funzionali di $\alpha$ e non cambia quelli geometrici.

Dettagli e dimostrazioni: [[01 Linear Discriminant Functions#3. Margine funzionale e geometrico|lezione 14 §3]].

### Distanza tra due iperpiani paralleli
Gli iperpiani $\mathbf w^T\mathbf x+w_0=+1$ e $\mathbf w^T\mathbf x+w_0=-1$ distano dall'iperpiano $\mathbf w^T\mathbf x+w_0=0$ esattamente $\dfrac{1}{\lVert\mathbf w\rVert}$ ciascuno (un punto su quello "+1" ha $f=1$, quindi distanza $1/\lVert\mathbf w\rVert$), e quindi tra loro $\dfrac{2}{\lVert\mathbf w\rVert}$.

---

## 2. Ottimizzazione convessa e programmazione quadratica
- Un insieme è **convesso** se il segmento tra due suoi punti qualsiasi sta tutto dentro l'insieme.
- Una funzione è **convessa** se il segmento tra due punti del suo grafico sta sopra il grafico (forma "a scodella"). Esempio: $\lVert\mathbf w\rVert^2$.
- **Problema convesso** = minimizzare una funzione convessa su un insieme convesso. Proprietà chiave: **ogni minimo locale è globale**. Niente problemi di inizializzazione (a differenza di EM o delle reti neurali).
- **Programmazione quadratica (QP)**: obiettivo quadratico + vincoli lineari. Esistono solver efficienti e affidabili.

Perché i vincoli $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$ formano un insieme convesso: ognuno è **lineare** in $(\mathbf w,w_0)$, quindi definisce un **semispazio** (convesso); l'intersezione di convessi è convessa.

---

## 3. Moltiplicatori di Lagrange: vincoli di uguaglianza
Già visto in [[00a Prerequisiti Learning BN#3. Massimizzare con un vincolo - moltiplicatori di Lagrange|prerequisiti Learning BN §3]]:
- per $\min f(\mathbf z)$ con $h(\mathbf z)=0$ si costruisce $\mathcal L=f(\mathbf z)-\lambda h(\mathbf z)$ e si annullano le derivate rispetto a $\mathbf z$ e $\lambda$;
- $\lambda$ può avere **qualunque segno**.

Interpretazione geometrica: al punto ottimo il gradiente di $f$ è **parallelo** al gradiente del vincolo ($\nabla f=\lambda\nabla h$): non ci si può muovere lungo il vincolo facendo scendere $f$.

---

## 4. Vincoli di disuguaglianza e condizioni KKT
Riassunto in tre righe (spiegazione completa, con geometria ed esempi risolti: [[02 Ottimizzazione vincolata - Lagrangiana e KKT]]):
- per $\min f(\mathbf z)$ con $g_i(\mathbf z)\ge0$ si costruisce $\mathcal L=f-\sum_i\alpha_ig_i$ con $\alpha_i\ge0$ (ora **non negativi**);
- **KKT**: $\nabla_\mathbf z\mathcal L=0$; $g_i\ge0$; $\alpha_i\ge0$; $\alpha_ig_i=0$;
- la **complementary slackness** $\alpha_ig_i=0$ dice: o il vincolo è attivo ($g_i=0$) o il suo moltiplicatore è zero. È questa condizione che produce i **support vector**.

---

## 5. Min-max, punto di sella, dualità
Riassunto (spiegazione completa, con dimostrazione della dualità debole ed esempi: [[03 Dualità - dal primale al duale]]):
- **primale** $\min_\mathbf z\max_{\boldsymbol\alpha\ge0}\mathcal L$: il max interno fa da barriera ($+\infty$ fuori dai vincoli);
- **duale** $\max_{\boldsymbol\alpha\ge0}\min_\mathbf z\mathcal L$: il min interno si calcola annullando le derivate e lascia la **funzione duale** delle sole $\boldsymbol\alpha$;
- **dualità debole** $\max\min\le\min\max$ sempre; **forte** (uguaglianza) per problemi convessi come le SVM;
- la soluzione è un **punto di sella** di $\mathcal L$.

---

## 6. Espandere la norma di una somma
Serve per sostituire $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ nella Lagrangiana:
$$
\lVert\mathbf w\rVert^2=\mathbf w^T\mathbf w=\Big(\sum_i\alpha_iy_i\mathbf x_i\Big)^T\Big(\sum_j\alpha_jy_j\mathbf x_j\Big)=\sum_{i,j}\alpha_i\alpha_jy_iy_j\,\mathbf x_i^T\mathbf x_j
$$
(il prodotto di due somme è la somma di tutti i prodotti incrociati; per questo servono due indici diversi $i,j$).

Analogamente:
$$
\sum_i\alpha_iy_i\mathbf w^T\mathbf x_i=\sum_i\alpha_iy_i\Big(\sum_j\alpha_jy_j\mathbf x_j\Big)^T\mathbf x_i=\sum_{i,j}\alpha_i\alpha_jy_iy_j\,\mathbf x_j^T\mathbf x_i
$$
che è **la stessa** doppia somma ($\mathbf x_j^T\mathbf x_i=\mathbf x_i^T\mathbf x_j$).

> [!example] Con due vettori
> $\lVert a\mathbf u+b\mathbf v\rVert^2=a^2\mathbf u^T\mathbf u+ab\,\mathbf u^T\mathbf v+ba\,\mathbf v^T\mathbf u+b^2\mathbf v^T\mathbf v$: 4 termini = tutte le coppie $(i,j)$.

---

## 7. Parte positiva, hinge, subgradiente
- **Parte positiva**: $\lvert z\rvert_+=\max(0,z)$ (vale $z$ se $z>0$, altrimenti 0).
- **Indicatore**: $\mathbb 1[A]=1$ se $A$ è vero, 0 altrimenti.
- Funzioni come $\max(0,z)$ o $\lvert z\rvert$ sono convesse ma hanno un **angolo** (non derivabili in un punto). Lì si usa il **subgradiente**: qualunque pendenza $v$ di una retta che passa per il punto e sta **tutta sotto** la funzione:
$$
f(\mathbf x)-f(\mathbf x_0)\ge\mathbf v^T(\mathbf x-\mathbf x_0)\quad\forall\mathbf x
$$
> [!example]
> $f(z)=\lvert z\rvert$ in $z_0=0$: ogni $v\in[-1,1]$ è un subgradiente (le rette $vz$ con pendenza tra $-1$ e $1$ stanno sotto la "V"). Dove $f$ è derivabile, l'unico subgradiente è la derivata.
>
> $\max(0,z)$: derivata 0 per $z<0$, 1 per $z>0$, qualunque valore in $[0,1]$ in $z=0$. Per comodità si sceglie 0 lì: è quello che fa l'indicatore $\mathbb 1[\cdot<1]$ nella slide 32 (con disuguaglianza **stretta**).

---

## 8. Regolarizzazione e overfitting
- **Overfitting**: il modello si adatta troppo al training set (anche al rumore) e generalizza male.
- **Regolarizzazione**: si minimizza **errore + penalità sulla complessità**, $\;E(\mathbf w)+\lambda\,\Omega(\mathbf w)$. Con $\Omega=\lVert\mathbf w\rVert^2$ si preferiscono pesi piccoli = funzioni più "lisce".
- Equivale a un **prior** che preferisce soluzioni semplici (MAP): [[00a Prerequisiti Linear Discriminant#7. Regolarizzazione L2 = prior Gaussiano (MAP)|prerequisiti lezione 14 §7]]. Triennale: [[10 Regularization]].

---

## 9. Bound di generalizzazione (cosa vuol dire)
Un **bound di generalizzazione** è un teorema del tipo:
> con probabilità almeno $1-\delta$ (rispetto all'estrazione casuale del training set), **errore sul test** $\le$ **errore sul training** + **termine di complessità**.

- $\delta$ = probabilità di essere "sfortunati" con il training set (es. $\delta=0.05$).
- Il termine di complessità **cala con il numero di esempi** $m$ e **cresce con la complessità** del modello.
- Vale "per tutte le distribuzioni" → non serve sapere come sono generati i dati.

Non serve saperlo dimostrare: serve saperlo **leggere** (da cosa dipende l'errore e in che direzione).
