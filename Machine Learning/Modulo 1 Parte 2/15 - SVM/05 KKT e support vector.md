---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Condizioni KKT e support vector
Slide: [[15_svm.pdf#page=17|17]]–[[15_svm.pdf#page=19|19]] · Indice: [[00 Indice SVM]] · Teoria: [[02 Ottimizzazione vincolata - Lagrangiana e KKT|02 KKT]] · Prima: [[04 Il duale della hard margin SVM]] · Dopo: [[06 Soft margin SVM e hinge loss]]

> [!abstract] In breve
> Le KKT della hard margin SVM, scritte esplicitamente, dicono che all'ottimo ogni esempio o ha $\alpha_i=0$ (non conta nulla) o sta **esattamente** su uno dei due iperpiani $y_if(\mathbf x_i)=1$. Gli esempi con $\alpha_i>0$ sono i **support vector**: la soluzione dipende solo da loro (**sparsità**). Il bias $w_0$, che il duale non fornisce, si ricava proprio da un support vector: $w_0=y_i-\mathbf w^T\mathbf x_i$.

---

## 1. Le quattro KKT della hard margin SVM
Applico la tabella della [[02 Ottimizzazione vincolata - Lagrangiana e KKT#5. Le condizioni KKT|nota 02 §5]] con $g_i=y_i(\mathbf w^T\mathbf x_i+w_0)-1$:

| # | Condizione | Nella SVM | Cosa dice |
|---|---|---|---|
| 1a | Stazionarietà in $\mathbf w$ | $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$ | $\mathbf w$ è combinazione degli esempi |
| 1b | Stazionarietà in $w_0$ | $\sum_i\alpha_iy_i=0$ | le due classi pesano uguale |
| 2 | Ammissibilità primale | $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$ | ogni punto è fuori dalla striscia, dal lato giusto |
| 3 | Ammissibilità duale | $\alpha_i\ge0$ | i pesi non sono negativi |
| 4 | Complementary slackness | $\alpha_i\big(y_i(\mathbf w^T\mathbf x_i+w_0)-1\big)=0$ | **o** $\alpha_i=0$ **o** il punto è sul margine |

Il problema è convesso con vincoli lineari, quindi queste condizioni sono **necessarie e sufficienti**: una terna $(\mathbf w,w_0,\boldsymbol\alpha)$ che le soddisfa tutte **è** la soluzione.

Le condizioni 1a, 1b e 3 sono già "dentro" il duale (1a è la sostituzione, 1b e 3 sono i suoi vincoli). Le 2 e 4 sono quelle nuove, e servono a **interpretare** la soluzione.

---

## 2. Complementary slackness
([[15_svm.pdf#page=17|slide 17]])

Al punto di sella, per ogni $i$:
$$
\boxed{\;\alpha_i\big(y_i(\mathbf w^T\mathbf x_i+w_0)-1\big)=0\;}
$$
Il prodotto di due quantità **non negative** ($\alpha_i\ge0$ per la 3, la parentesi $\ge0$ per la 2) è zero solo se almeno una delle due è zero. Quindi per ogni esempio, **o**:
- $\alpha_i=0$: l'esempio **non contribuisce** alla $f(\mathbf x)$ finale (nella somma $\sum\alpha_iy_i\mathbf x_i^T\mathbf x$ il suo termine è zero); **oppure**
- $y_i(\mathbf w^T\mathbf x_i+w_0)=1$: l'esempio sta **sull'iperpiano di confidenza minima** (una delle due rette tratteggiate).

### Tutti i casi, con la geometria
| $y_if(\mathbf x_i)$ | Posizione | $\alpha_i$ | Perché |
|---|---|---|---|
| $>1$ | oltre il margine, lato giusto | $=0$ | vincolo inattivo → moltiplicatore nullo |
| $=1$ | **sul margine** | $\ge0$ (di solito $>0$) | vincolo attivo |
| $<1$ | dentro la striscia o sbagliato | – | **impossibile** nella hard margin (violerebbe la KKT 2) |

> [!tip] Rileggere con la metafora dei muri ([[02 Ottimizzazione vincolata - Lagrangiana e KKT|nota 02]])
> Ogni esempio è un muro che impedisce alla striscia del margine di allargarsi. Il margine si allarga finché non tocca qualche punto: quei punti sono i muri toccati e spingono ($\alpha_i>0$). I punti lontani sono muri che la striscia non raggiunge: non spingono ($\alpha_i=0$). E $\alpha_i$ è anche la **sensibilità**: se sposto un po' un support vector con $\alpha_i$ grande, il margine cambia molto.

---

## 3. Support vector
([[15_svm.pdf#page=18|slide 18]])

- I punti sugli iperpiani di confidenza minima (con $\alpha_i>0$) si chiamano **support vector**.
- Tutti gli altri punti **non contribuiscono** alla funzione di decisione: si potrebbero **togliere dal training set** e la soluzione non cambierebbe.
- Le SVM sono **sparse**: di solito hanno **pochi** support vector.

La figura riprende la slide 6 evidenziando i punti che toccano le rette tratteggiate: sono loro a "sostenere" (*support*) la striscia del margine.

> [!question] Perché togliere un non-SV non cambia nulla?
> La soluzione $(\mathbf w^*,w_0^*,\boldsymbol\alpha^*)$ soddisfa le KKT. Se tolgo un esempio $k$ con $\alpha_k=0$, le KKT del nuovo problema sono le stesse senza le righe di $k$: la 1a e la 1b non cambiano (il termine di $k$ era zero), le altre valgono ancora per gli esempi rimasti. Quindi la stessa soluzione soddisfa le KKT del nuovo problema e, per la sufficienza, ne è l'ottimo.

> [!warning] Il "viceversa" non vale sempre
> $\alpha_i>0\Rightarrow$ punto sul margine. Ma un punto sul margine **può** avere $\alpha_i=0$ (riga "degenere" della [[02 Ottimizzazione vincolata - Lagrangiana e KKT#La complementary slackness, caso per caso|nota 02 §5]]): tocca la striscia per caso, ma la striscia sarebbe uguale anche senza di lui. Per esempio tre punti allineati sul margine dove ne bastano due. Di solito si chiama support vector chi ha $\alpha_i>0$.

---

## 4. Il bias w0
([[15_svm.pdf#page=19|slide 19]])

$w_0$ **non** esce dal duale: compariva solo linearmente, è sparito con il vincolo $\sum\alpha_iy_i=0$ ([[03 Dualità - dal primale al duale#5. Il punto delicato: perché alcune derivate diventano vincoli|nota 03 §5]]). Si ricava dalla **complementary slackness**: preso un support vector qualsiasi $\mathbf x_i$ ($\alpha_i>0$), la parentesi deve essere zero:
$$
y_i(\mathbf w^T\mathbf x_i+w_0)=1\quad\Rightarrow\quad y_i\mathbf w^T\mathbf x_i+y_iw_0=1\quad\Rightarrow\quad\boxed{\;w_0=\frac{1-y_i\mathbf w^T\mathbf x_i}{y_i}\;}
$$
Siccome $y_i=\pm1$, dividere per $y_i$ è come moltiplicare per $y_i$ (e $y_i^2=1$), quindi è lo stesso di
$$
w_0=y_i-\mathbf w^T\mathbf x_i
$$
Per **robustezza** (gli $\alpha_i$ escono da un solver numerico e sono approssimati) di solito si fa la **media su tutti i support vector**:
$$
w_0=\frac1{\lvert SV\rvert}\sum_{i\in SV}\big(y_i-\mathbf w^T\mathbf x_i\big)
$$

> [!warning] Serve un SV con $\alpha_i>0$, non un punto qualunque
> Per un punto con $\alpha_i=0$ si sa solo $y_if(\mathbf x_i)\ge1$: è una disuguaglianza, non dà $w_0$.

---

## 5. Esempio - verifica completa delle KKT
Dati: $A=(0,0),y=-1$; $B=(2,0),y=+1$; $C=(0,2),y=+1$; $D=(3,3),y=+1$.

Dalla [[04 Il duale della hard margin SVM#7. Esempio completo risolto a mano|nota 04 §7]] (risolta con $A,B,C$): $\alpha_A=1$, $\alpha_B=\alpha_C=\frac12$, $\mathbf w=(1,1)$. Propongo $\alpha_D=0$.

**Bias** (§4):
- da $B$: $w_0=1-(1,1)^T(2,0)=1-2=-1$;
- da $A$: $w_0=-1-(1,1)^T(0,0)=-1$;
- da $C$: $w_0=1-2=-1$. Tutti uguali ✓.

Frontiera: $x_1+x_2-1=0$.

**Controllo le quattro KKT** con tutti e quattro i punti:

| Punto | $\alpha_i$ | $y_if(\mathbf x_i)$ | KKT 2 ($\ge1$) | KKT 3 ($\ge0$) | KKT 4 ($\alpha_i\cdot(yf-1)$) |
|---|---|---|---|---|---|
| $A$ | 1 | $(-1)(0+0-1)=1$ | ✓ | ✓ | $1\cdot0=0$ ✓ |
| $B$ | ½ | $2+0-1=1$ | ✓ | ✓ | $\frac12\cdot0=0$ ✓ |
| $C$ | ½ | $0+2-1=1$ | ✓ | ✓ | $\frac12\cdot0=0$ ✓ |
| $D$ | 0 | $3+3-1=5$ | ✓ | ✓ | $0\cdot4=0$ ✓ |

- **KKT 1a**: $\sum\alpha_iy_i\mathbf x_i=-(0,0)+\frac12(2,0)+\frac12(0,2)+0\cdot(3,3)=(1,1)=\mathbf w$ ✓
- **KKT 1b**: $-1+\frac12+\frac12+0=0$ ✓

Tutte soddisfatte → per la sufficienza delle KKT, è **l'ottimo** anche con $D$ nel training set.

**Lettura**:
- $A,B,C$ sono **support vector** (sul margine, $\alpha>0$);
- $D$ ha vincolo **inattivo** ($yf=5>1$) → $\alpha_D=0$. Aggiungerlo al training set non cambia nulla: è la sparsità.

> [!example] E se aggiungo un punto sul margine?
> $E=(1,1)$ con $y=+1$: $yf(E)=1+1-1=1$, sta sul margine. Con $\alpha_E=0$ tutte le KKT restano vere (la riga di $E$ dà $0\cdot0=0$), quindi la soluzione non cambia. $E$ tocca il margine ma non è necessario: è il caso degenere del §3.

---

## 6. Riepilogo
- KKT hard margin: $\mathbf w=\sum\alpha_iy_i\mathbf x_i$; $\sum\alpha_iy_i=0$; $y_if(\mathbf x_i)\ge1$; $\alpha_i\ge0$; $\alpha_i(y_if(\mathbf x_i)-1)=0$.
- $y_if>1\Rightarrow\alpha_i=0$; $\alpha_i>0\Rightarrow y_if=1$ (support vector).
- Solo i SV determinano $\mathbf w$ e $f$; gli altri si possono togliere.
- $w_0=y_i-\mathbf w^T\mathbf x_i$ per un SV, mediato su tutti i SV.

> [!question]- Cosa sono i support vector? Perché le SVM sono sparse?
> Dalla complementary slackness $\alpha_i(y_if(\mathbf x_i)-1)=0$: o $\alpha_i=0$ (l'esempio non conta) o il punto sta sull'iperpiano di confidenza minima. I punti con $\alpha_i>0$ sono i SV; gli altri si possono togliere senza cambiare la soluzione. Di solito sono pochi.

> [!question]- Come si calcola il bias $w_0$?
> Dalle KKT: per un SV la complementary slackness impone $y_i(\mathbf w^T\mathbf x_i+w_0)=1\Rightarrow w_0=(1-y_i\mathbf w^T\mathbf x_i)/y_i=y_i-\mathbf w^T\mathbf x_i$. Per robustezza si fa la media su tutti i SV.

> [!question]- Come verifichi che una soluzione proposta sia l'ottimo?
> Controllando le quattro KKT su tutti gli esempi: stazionarietà ($\mathbf w=\sum\alpha_iy_i\mathbf x_i$, $\sum\alpha_iy_i=0$), $y_if\ge1$, $\alpha_i\ge0$, $\alpha_i(y_if-1)=0$. Il problema è convesso, quindi sono sufficienti.
