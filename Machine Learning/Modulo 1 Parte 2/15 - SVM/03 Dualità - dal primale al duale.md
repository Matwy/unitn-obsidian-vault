---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
  - ML/ottimizzazione
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Dualità: dal primale al duale
Slide: teoria dietro le [[15_svm.pdf#page=9|slide 9–10]] e [[15_svm.pdf#page=14|14]] · Indice: [[00 Indice SVM]] · Prima: [[02 Ottimizzazione vincolata - Lagrangiana e KKT]] · Dopo: [[04 Il duale della hard margin SVM]]

> [!abstract] In breve
> Il problema vincolato è $\min_\mathbf z\max_{\boldsymbol\alpha\ge0}\mathcal L$ (**primale**). Il **duale** si ottiene scambiando l'ordine: $\max_{\boldsymbol\alpha\ge0}\min_\mathbf z\mathcal L$. Il min interno si calcola **a mano** (derivate rispetto a $\mathbf z$ uguali a zero), si sostituisce e resta una funzione dei soli $\boldsymbol\alpha$, la **funzione duale** $q(\boldsymbol\alpha)$, da massimizzare. Sempre $\max q\le\min f$ (**dualità debole**); per problemi convessi come le SVM vale l'uguaglianza (**dualità forte**), quindi risolvere il duale equivale a risolvere il primale.

---

## 1. Primale e duale: lo stesso $\mathcal L$, due ordini diversi
Lagrangiana del problema $\min f(\mathbf z)$ s.a. $g_i(\mathbf z)\ge0$ ([[02 Ottimizzazione vincolata - Lagrangiana e KKT#4. Tanti vincoli: la Lagrangiana|nota 02 §4]]):
$$
\mathcal L(\mathbf z,\boldsymbol\alpha)=f(\mathbf z)-\sum_i\alpha_ig_i(\mathbf z)
$$

| | **Primale** | **Duale** |
|---|---|---|
| Forma | $p^*=\min_\mathbf z\ \max_{\boldsymbol\alpha\ge0}\ \mathcal L$ | $d^*=\max_{\boldsymbol\alpha\ge0}\ \min_\mathbf z\ \mathcal L$ |
| Chi sceglie per primo | io scelgo $\mathbf z$, poi l'avversario sceglie $\boldsymbol\alpha$ | l'avversario sceglie $\boldsymbol\alpha$, poi io scelgo $\mathbf z$ |
| Il passo interno | $\max_\alpha$ = barriera: $f$ o $+\infty$ ([[02 Ottimizzazione vincolata - Lagrangiana e KKT#7. Il trucco del min-max|nota 02 §7]]) | $\min_\mathbf z$ = **funzione duale** $q(\boldsymbol\alpha)$ |
| Variabili del problema finale | $\mathbf z$ | $\boldsymbol\alpha$ (una per vincolo) |

### La funzione duale
$$
\boxed{\;q(\boldsymbol\alpha)=\min_\mathbf z\ \mathcal L(\mathbf z,\boldsymbol\alpha)\;}\qquad\text{e il duale è}\qquad\boxed{\;\max_{\boldsymbol\alpha\ge0}\ q(\boldsymbol\alpha)\;}
$$
Per ogni $\boldsymbol\alpha$ fissato, $q(\boldsymbol\alpha)$ è il minimo **senza vincoli** di $\mathcal L$ su $\mathbf z$. Se $\mathcal L$ è convessa e derivabile in $\mathbf z$, quel minimo si trova annullando il gradiente: è un calcolo che si fa **una volta per tutte, a mano**, e lascia una formula nelle sole $\boldsymbol\alpha$.

---

## 2. Dualità debole: il duale è sempre un limite inferiore
**Teorema**: $d^*\le p^*$.

**Dimostrazione** (tre righe). Prendo un qualunque $\mathbf z$ **ammissibile** e un qualunque $\boldsymbol\alpha\ge0$:
$$
q(\boldsymbol\alpha)=\min_{\mathbf z'}\mathcal L(\mathbf z',\boldsymbol\alpha)\ \le\ \mathcal L(\mathbf z,\boldsymbol\alpha)=f(\mathbf z)-\underbrace{\sum_i\alpha_ig_i(\mathbf z)}_{\ge0\text{ (}\alpha_i\ge0,\ g_i\ge0\text{)}}\ \le\ f(\mathbf z)
$$
- il primo $\le$: il minimo su tutti gli $\mathbf z'$ non supera il valore in un $\mathbf z$ particolare;
- il secondo $\le$: tolgo una quantità non negativa.

Quindi **ogni** valore del duale sta sotto **ogni** valore del primale ammissibile. In particolare il più grande dei primi sta sotto il più piccolo dei secondi: $d^*\le p^*$. ∎

> [!tip] Intuizione: chi sceglie per secondo è avvantaggiato
> Nel primale l'avversario ($\max_\alpha$) sceglie **dopo** di me e vede la mia mossa; nel duale sono io ($\min_\mathbf z$) a scegliere dopo. Muovere per secondo non può peggiorare la propria situazione: $\max\min\le\min\max$ vale per **qualunque** funzione.

**Utilità pratica**: qualunque $\boldsymbol\alpha\ge0$ dà un **certificato**: "l'ottimo vero non è sotto $q(\boldsymbol\alpha)$". La differenza $p^*-d^*$ si chiama **duality gap**.

---

## 3. Dualità forte: per le SVM il gap è zero
**Teorema** (condizione di Slater, versione semplice): se
- $f$ è **convessa**,
- i vincoli definiscono una regione **convessa** (per esempio sono **lineari**),
- esiste almeno un punto ammissibile (per vincoli non lineari serve un punto **strettamente** ammissibile, $g_i>0$ per tutti),

allora $d^*=p^*$ (**dualità forte**).

In più, in questo caso:
- se $\boldsymbol\alpha^*$ risolve il duale, il $\mathbf z^*$ che realizza il min in $q(\boldsymbol\alpha^*)$ risolve il **primale**;
- la coppia $(\mathbf z^*,\boldsymbol\alpha^*)$ è un **punto di sella** di $\mathcal L$ e soddisfa le **KKT**.

Le SVM rientrano esattamente qui: $\frac12\lVert\mathbf w\rVert^2$ convessa, vincoli lineari in $(\mathbf w,w_0)$, dati separabili (hard) o sempre ammissibili (soft, basta $\xi_i$ grande). Quindi **risolvere il duale = risolvere il primale**.

### Il punto di sella
$$
\mathcal L(\mathbf z^*,\boldsymbol\alpha)\ \le\ \mathcal L(\mathbf z^*,\boldsymbol\alpha^*)\ \le\ \mathcal L(\mathbf z,\boldsymbol\alpha^*)\qquad\forall\mathbf z,\ \forall\boldsymbol\alpha\ge0
$$
Muovendo solo $\boldsymbol\alpha$, $\mathcal L$ non sale (è un massimo in $\boldsymbol\alpha$); muovendo solo $\mathbf z$, non scende (è un minimo in $\mathbf z$). Come il centro di una sella da cavallo: punto più basso nella direzione testa-coda, più alto nella direzione fianco-fianco. In quel punto $\min\max=\max\min$.

---

## 4. Ricetta: come si costruisce il duale
Questo è lo schema che si applica **identico** alla hard margin ([[04 Il duale della hard margin SVM]]) e alla soft margin ([[07 Il duale della soft margin SVM]]).

1. **Lagrangiana**: un $\alpha_i\ge0$ per ogni vincolo, $\mathcal L=f-\sum_i\alpha_ig_i$.
2. **Minimizza rispetto alle primali**: derivate di $\mathcal L$ rispetto a ogni variabile primale $=0$.
3. **Classifica ciascuna equazione ottenuta**:
   - se permette di **esprimere** una variabile primale in funzione delle $\boldsymbol\alpha$ → la si **sostituisce** in $\mathcal L$;
   - se invece **non contiene** la variabile primale (succede quando $\mathcal L$ è **lineare** in quella variabile) → diventa un **vincolo del duale** (vedi §5).
4. **Sostituisci** e semplifica: resta $q(\boldsymbol\alpha)$.
5. **Scrivi il duale**: $\max q(\boldsymbol\alpha)$ con i vincoli $\alpha_i\ge0$ + quelli del passo 3.
6. **Recupera la soluzione primale** dalle formule del passo 3 (e dalle KKT per ciò che manca).

---

## 5. Il punto delicato: perché alcune derivate diventano vincoli
Supponiamo che $\mathcal L$ contenga una variabile primale $b$ solo in modo **lineare**: $\mathcal L=\dots+c(\boldsymbol\alpha)\,b$. La derivata rispetto a $b$ è $c(\boldsymbol\alpha)=0$, che **non contiene $b$**: non posso ricavare $b$. Cosa significa?

Guardo $\min_b\ c(\boldsymbol\alpha)\,b$, una **retta** in $b$:
- se $c(\boldsymbol\alpha)>0$: mando $b\to-\infty$ e la retta va a $-\infty$;
- se $c(\boldsymbol\alpha)<0$: mando $b\to+\infty$, di nuovo $-\infty$;
- se $c(\boldsymbol\alpha)=0$: la retta è piatta, il minimo vale $0$ (e $b$ è indeterminato).

Quindi $q(\boldsymbol\alpha)=-\infty$ per **ogni** $\boldsymbol\alpha$ con $c(\boldsymbol\alpha)\ne0$. Nel duale si **massimizza** $q$: gli $\boldsymbol\alpha$ che danno $-\infty$ non verranno mai scelti, e tanto vale escluderli con il **vincolo** $c(\boldsymbol\alpha)=0$.

Nella SVM: $\mathcal L$ è lineare in $w_0$ con coefficiente $-\sum_i\alpha_iy_i$, da cui il vincolo duale $\sum_i\alpha_iy_i=0$. E $w_0$ non esce dal duale: va recuperato dopo, con le KKT ([[05 KKT e support vector#4. Il bias w0|nota 05 §4]]).

---

## 6. Esempio 1: $\min z^2$ con $z\ge1$
Lo stesso problema della nota 02, ora risolto con il duale. Primale: $p^*=1$ in $z^*=1$.

1. **Lagrangiana**: $\mathcal L(z,\alpha)=z^2-\alpha(z-1)$.
2. **Min su $z$**: $\partial_z\mathcal L=2z-\alpha=0\Rightarrow z=\alpha/2$.
3. È un'equazione che esprime $z$ → la sostituisco.
4. **Funzione duale**:
$$q(\alpha)=\Big(\frac\alpha2\Big)^2-\alpha\Big(\frac\alpha2-1\Big)=\frac{\alpha^2}4-\frac{\alpha^2}2+\alpha=-\frac{\alpha^2}4+\alpha$$
5. **Duale**: $\max_{\alpha\ge0}\ -\frac{\alpha^2}4+\alpha$. Derivata $-\frac\alpha2+1=0\Rightarrow\alpha^*=2$ (che è $\ge0$ ✓). $d^*=-1+2=1$.
6. **Recupero**: $z^*=\alpha^*/2=1$.

$d^*=p^*=1$ ✓ (dualità forte).

**Verifica della dualità debole**: con $\alpha=1$, $q(1)=-\frac14+1=0.75\le1$; con $\alpha=4$, $q(4)=-4+4=0\le1$. Ogni $\alpha$ dà un limite inferiore, il migliore è $\alpha=2$.

| $\alpha$ | 0 | 1 | **2** | 3 | 4 |
|---|---|---|---|---|---|
| $q(\alpha)$ | 0 | 0.75 | **1** | 0.75 | 0 |

---

## 7. Esempio 2: due vincoli, e il bordo alpha = 0
Il problema 2D della [[02 Ottimizzazione vincolata - Lagrangiana e KKT#6. Come si usano le KKT per risolvere un problema|nota 02 §6]]:
$$\min\ (x-2)^2+(y-1)^2\quad\text{s.a.}\quad1-x\ge0,\ \ y\ge0\qquad(p^*=1\text{ in }(1,1))$$

1. **Lagrangiana**: $\mathcal L=(x-2)^2+(y-1)^2-\alpha_1(1-x)-\alpha_2y$.
2. **Min su $x,y$**:
   - $\partial_x$: $2(x-2)+\alpha_1=0\Rightarrow x=2-\frac{\alpha_1}2$
   - $\partial_y$: $2(y-1)-\alpha_2=0\Rightarrow y=1+\frac{\alpha_2}2$
3. **Sostituisco** termine per termine:
   - $(x-2)^2=\frac{\alpha_1^2}4$
   - $(y-1)^2=\frac{\alpha_2^2}4$
   - $-\alpha_1(1-x)=-\alpha_1\big(1-2+\frac{\alpha_1}2\big)=\alpha_1-\frac{\alpha_1^2}2$
   - $-\alpha_2y=-\alpha_2-\frac{\alpha_2^2}2$
4. **Funzione duale** (sommo):
$$q(\alpha_1,\alpha_2)=\Big(-\frac{\alpha_1^2}4+\alpha_1\Big)+\Big(-\frac{\alpha_2^2}4-\alpha_2\Big)$$
5. **Duale**: $\max_{\alpha_1,\alpha_2\ge0}q$. Le due parti sono separate:
   - in $\alpha_1$: derivata $-\frac{\alpha_1}2+1=0\Rightarrow\alpha_1^*=2\ge0$ ✓;
   - in $\alpha_2$: derivata $-\frac{\alpha_2}2-1<0$ **sempre** → la funzione scende per ogni $\alpha_2\ge0$ → il massimo è **sul bordo**, $\alpha_2^*=0$.
   
   $d^*=(-1+2)+0=1$.
6. **Recupero**: $x^*=2-1=1$, $y^*=1+0=1$ ✓.

> [!important] Il bordo $\alpha_i=0$ del duale = vincolo inattivo del primale
> Il vincolo $\alpha_2\ge0$ del duale è "attivo" proprio per il vincolo $y\ge0$ del primale, che è **inattivo**. È la complementary slackness vista dal lato duale. Nelle SVM: gli esempi lontani dal margine sono quelli per cui il solver del duale si ferma sul bordo $\alpha_i=0$.

---

## 8. Perché passare al duale (in generale e nelle SVM)
| Aspetto | Primale | Duale |
|---|---|---|
| Numero di variabili | quelle originali ($d+1$ nella SVM) | una per vincolo ($m$ nella SVM) |
| Vincoli | $g_i(\mathbf z)\ge0$, possono essere complicati | $\alpha_i\ge0$ (semplicissimi) + poche uguaglianze |
| Nelle SVM | dati dentro i vincoli | dati **solo** come prodotti scalari $\mathbf x_i^T\mathbf x_j$ → **kernel** |
| Nelle SVM | $\mathbf w$ esplicito | sparsità visibile: quasi tutti gli $\alpha_i=0$ |

Il duale è sempre un problema di **massimizzazione di una funzione concava** (il min di funzioni lineari in $\boldsymbol\alpha$ è concavo), anche quando il primale non è convesso: è "facile" per costruzione.

---

## 9. Riepilogo
- Primale $\min_\mathbf z\max_{\alpha\ge0}\mathcal L$; duale $\max_{\alpha\ge0}\min_\mathbf z\mathcal L$.
- Funzione duale $q(\boldsymbol\alpha)=\min_\mathbf z\mathcal L$: si calcola annullando $\nabla_\mathbf z\mathcal L$ e sostituendo.
- Le derivate rispetto a variabili che compaiono solo linearmente diventano **vincoli** del duale (altrimenti $q=-\infty$).
- Debole: $d^*\le p^*$ sempre. Forte: $d^*=p^*$ per problemi convessi (Slater), e la soluzione è un punto di sella che soddisfa le KKT.
- Dalla soluzione duale si recupera la primale con le formule di stazionarietà.

> [!question]- Cos'è il problema duale e come si ottiene?
> Si scambia l'ordine di min e max nella Lagrangiana: $\max_{\alpha\ge0}\min_\mathbf z\mathcal L$. Si minimizza $\mathcal L$ rispetto alle variabili primali annullando le derivate, si sostituisce, e resta la funzione duale $q(\boldsymbol\alpha)$ da massimizzare con $\alpha_i\ge0$ più i vincoli nati dalle derivate che non contengono variabili primali.

> [!question]- Dimostra la dualità debole.
> Per $\mathbf z$ ammissibile e $\boldsymbol\alpha\ge0$: $q(\boldsymbol\alpha)=\min_{\mathbf z'}\mathcal L(\mathbf z',\boldsymbol\alpha)\le\mathcal L(\mathbf z,\boldsymbol\alpha)=f(\mathbf z)-\sum\alpha_ig_i(\mathbf z)\le f(\mathbf z)$, perché $\alpha_ig_i\ge0$. Quindi $d^*\le p^*$.

> [!question]- Quando vale la dualità forte? Perché è importante per le SVM?
> Per problemi convessi con vincoli "buoni" (lineari e ammissibili, o condizione di Slater). Le SVM lo sono, quindi l'ottimo del duale coincide con quello del primale: si risolve il duale (vincoli semplici, prodotti scalari, kernel) e si ricava $\mathbf w$ da $\mathbf w=\sum\alpha_iy_i\mathbf x_i$.
