---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
  - ML/ottimizzazione
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Ottimizzazione vincolata: Lagrangiana e condizioni KKT
Slide: [[15_svm.pdf#page=9|9]]–[[15_svm.pdf#page=10|10]] (che sono solo l'idea: qui c'è tutto il ragionamento) · Indice: [[00 Indice SVM]] · Prima: [[01 Margine massimo e hard margin SVM]] · Dopo: [[03 Dualità - dal primale al duale]]

> [!abstract] In breve
> Per minimizzare $f(\mathbf z)$ con vincoli $g_i(\mathbf z)\ge0$ si introduce un **moltiplicatore** $\alpha_i\ge0$ per vincolo e si costruisce la **Lagrangiana** $\mathcal L=f-\sum_i\alpha_ig_i$. All'ottimo valgono le quattro **condizioni KKT**: (1) gradiente di $\mathcal L$ nullo rispetto a $\mathbf z$; (2) vincoli rispettati; (3) $\alpha_i\ge0$; (4) $\alpha_ig_i=0$. La (4), **complementary slackness**, dice che un vincolo o è "toccato" ($g_i=0$) o ha moltiplicatore nullo: nelle SVM è la condizione che produce i **support vector**.
>
> Immagine da tenere in mente: $f$ è un paesaggio, una pallina rotola verso il basso, i vincoli sono **muri**. $\alpha_i$ è la **forza** con cui il muro $i$ spinge la pallina. Un muro può solo **spingere** ($\alpha_i\ge0$), e un muro che la pallina **non tocca** non spinge ($\alpha_i=0$).

Questa nota non parla di SVM: è teoria generale con esempi piccoli. L'applicazione è in [[04 Il duale della hard margin SVM]] e [[05 KKT e support vector]].

---

## 1. Il problema
$$
\min_{\mathbf z}\ f(\mathbf z)\qquad\text{soggetto a}\quad g_i(\mathbf z)\ge0,\quad i=1,\dots,m
$$
- $\mathbf z$ = variabili da scegliere (nella SVM: $\mathbf w,w_0$);
- $f$ = obiettivo (nella SVM: $\frac12\lVert\mathbf w\rVert^2$);
- $g_i(\mathbf z)\ge0$ = vincoli di disuguaglianza (nella SVM: $y_i(\mathbf w^T\mathbf x_i+w_0)-1\ge0$).

L'insieme dei $\mathbf z$ che rispettano tutti i vincoli si chiama **regione ammissibile** (*feasible region*).

> [!warning] Convenzione dei segni
> Le slide scrivono i vincoli come $g_i\ge0$ e la Lagrangiana con il **meno**: $f-\sum\alpha_ig_i$. Molti libri (Boyd, Wikipedia) scrivono $g_i\le0$ e la Lagrangiana con il **più**: $f+\sum\alpha_ig_i$. È la stessa cosa con $g\to-g$. Basta non mescolare le due convenzioni. Qui uso sempre quella delle slide.

---

## 2. Punto di partenza: vincoli di uguaglianza
(Ripasso da [[00a Prerequisiti SVM#3. Moltiplicatori di Lagrange: vincoli di uguaglianza|prerequisiti §3]].)

Problema: $\min f(\mathbf z)$ con $h(\mathbf z)=0$. Ci si deve muovere **lungo** la curva $h=0$.

**Idea geometrica.** In un punto della curva, se $\nabla f$ ha una componente **tangente** alla curva, posso muovermi lungo la curva in direzione opposta e far scendere $f$ → non è il minimo. Quindi all'ottimo $\nabla f$ è **perpendicolare** alla curva. Ma anche $\nabla h$ è perpendicolare alla curva (il gradiente è sempre perpendicolare alle curve di livello). Quindi sono **paralleli**:
$$
\nabla f(\mathbf z^*)=\lambda\,\nabla h(\mathbf z^*)\qquad\text{per qualche }\lambda\in\mathbb R
$$
Questa è esattamente la condizione $\nabla_\mathbf z\mathcal L=\mathbf 0$ per $\mathcal L=f-\lambda h$. Il segno di $\lambda$ è **libero**.

> [!example] $\min x^2+y^2$ con $x+y=2$
> Il punto della retta $x+y=2$ più vicino all'origine.
> $\mathcal L=x^2+y^2-\lambda(x+y-2)$.
> - $\partial_x$: $2x-\lambda=0$; $\partial_y$: $2y-\lambda=0$ → $x=y=\lambda/2$.
> - Vincolo: $\lambda/2+\lambda/2=2\Rightarrow\lambda=2$, quindi $x=y=1$, $f^*=2$.
>
> Verifica: $\nabla f=(2x,2y)=(2,2)$, $\nabla h=(1,1)$: paralleli con $\lambda=2$ ✓.

---

## 3. Vincoli di disuguaglianza: un vincolo solo
Problema: $\min f(\mathbf z)$ con $g(\mathbf z)\ge0$. Ora ci si può muovere **dentro** una regione, non solo lungo una curva. All'ottimo $\mathbf z^*$ ci sono solo due possibilità.

### Caso A: vincolo inattivo, $g(\mathbf z^*)>0$
L'ottimo è **all'interno** della regione: il vincolo non lo tocca. Intorno a $\mathbf z^*$ posso muovermi liberamente in ogni direzione, quindi deve essere un minimo "normale":
$$
\nabla f(\mathbf z^*)=\mathbf 0
$$
Il vincolo **non conta**: togliendolo l'ottimo sarebbe lo stesso. Lo scrivo come $\nabla f=\alpha\nabla g$ con $\alpha=0$.

### Caso B: vincolo attivo, $g(\mathbf z^*)=0$
L'ottimo sta **sul bordo** della regione. Il minimo "libero" di $f$ sarebbe fuori, e il vincolo ci ferma.
- Lungo il bordo vale lo stesso ragionamento delle uguaglianze: $\nabla f=\alpha\nabla g$ per qualche $\alpha$.
- In più, ora conta il **segno**. $\nabla g$ punta dove $g$ cresce, cioè **verso l'interno** della regione ammissibile. Se fosse $\alpha<0$, $\nabla f$ punterebbe verso l'esterno, quindi $-\nabla f$ (la direzione in cui $f$ scende) punterebbe **verso l'interno**: potrei entrare nella regione e far scendere $f$ → non sarebbe il minimo.
- Quindi deve essere $\alpha\ge0$: la direzione di discesa di $f$ punta **fuori**, ed è il muro che impedisce di seguirla.

### I due casi in una formula sola
$$
\nabla f(\mathbf z^*)=\alpha\,\nabla g(\mathbf z^*),\qquad\alpha\ge0,\qquad g(\mathbf z^*)\ge0,\qquad\alpha\,g(\mathbf z^*)=0
$$
L'ultima equazione è il trucco che unisce i due casi: se $g>0$ (caso A) forza $\alpha=0$; se $\alpha>0$ forza $g=0$ (caso B).

> [!example] $\min z^2$ con $z\ge1$ (cioè $g(z)=z-1\ge0$)
> Il minimo libero è $z=0$, che **non** è ammissibile.
> $\mathcal L=z^2-\alpha(z-1)$, stazionarietà: $2z-\alpha=0\Rightarrow z=\alpha/2$.
> - Caso A ($\alpha=0$): $z=0$, ma $g(0)=-1<0$ ✗ viola il vincolo.
> - Caso B ($g=0$): $z=1$, $\alpha=2z=2\ge0$ ✓.
>
> Soluzione $z^*=1$, $\alpha^*=2$, $f^*=1$. Il muro in $z=1$ spinge con "forza" 2 (la pendenza di $z^2$ in quel punto).
>
> **Stesso obiettivo, vincolo $z\ge-1$**: caso A, $z=0$, $g(0)=1>0$ ✓, $\alpha=0$. Il muro c'è ma la pallina non lo tocca.

---

## 4. Tanti vincoli: la Lagrangiana
Con $m$ vincoli $g_1,\dots,g_m$ si mette un moltiplicatore per ognuno e si definisce la **Lagrangiana**
$$
\boxed{\;\mathcal L(\mathbf z,\boldsymbol\alpha)=f(\mathbf z)-\sum_{i=1}^m\alpha_i\,g_i(\mathbf z),\qquad\alpha_i\ge0\;}
$$
- $\mathbf z$ = **variabili primali**;
- $\boldsymbol\alpha=(\alpha_1,\dots,\alpha_m)$ = **variabili duali** (moltiplicatori di Lagrange).

La condizione del §3 diventa: $\nabla f=\sum_i\alpha_i\nabla g_i$, che è esattamente $\nabla_\mathbf z\mathcal L=\mathbf 0$. Interpretazione: all'ottimo la "forza" che spinge giù ($-\nabla f$) è **bilanciata** dalla somma delle spinte dei muri toccati.

---

## 5. Le condizioni KKT
Le condizioni di **Karush-Kuhn-Tucker** per il problema $\min f$ s.a. $g_i\ge0$:

| # | Nome | Formula | Da dove viene / cosa vuol dire |
|---|---|---|---|
| 1 | **Stazionarietà** | $\nabla_\mathbf z\mathcal L(\mathbf z^*,\boldsymbol\alpha^*)=\mathbf 0$, cioè $\nabla f=\sum_i\alpha_i\nabla g_i$ | le spinte dei muri bilanciano la discesa di $f$ |
| 2 | **Ammissibilità primale** | $g_i(\mathbf z^*)\ge0\ \ \forall i$ | la soluzione rispetta i vincoli |
| 3 | **Ammissibilità duale** | $\alpha_i^*\ge0\ \ \forall i$ | un muro spinge, non tira (§3 caso B) |
| 4 | **Complementary slackness** | $\alpha_i^*\,g_i(\mathbf z^*)=0\ \ \forall i$ | o il vincolo è attivo, o non spinge |

### La complementary slackness, caso per caso
Siccome $\alpha_i\ge0$ e $g_i\ge0$, il prodotto è zero se e solo se **almeno uno dei due** è zero:

| $g_i(\mathbf z^*)$ | $\alpha_i^*$ | Situazione |
|---|---|---|
| $>0$ | $=0$ | vincolo **inattivo**: non toccato, nessuna forza |
| $=0$ | $>0$ | vincolo **attivo** e "determinante": senza di lui l'ottimo si sposterebbe |
| $=0$ | $=0$ | **degenere**: il bordo è toccato ma per caso, il vincolo non serve |
| $>0$ | $>0$ | **impossibile** |

Le implicazioni utili sono due, una per direzione:
$$
g_i>0\ \Rightarrow\ \alpha_i=0\qquad\qquad\alpha_i>0\ \Rightarrow\ g_i=0
$$
Il viceversa di ciascuna **non** vale (riga degenere). Nelle SVM: $\alpha_i>0\Rightarrow$ il punto sta sul margine, ma un punto sul margine può avere $\alpha_i=0$.

> [!info] "Slackness" = gioco, lasco
> $g_i(\mathbf z)$ è il "gioco" che rimane prima di violare il vincolo $i$ (la slack). Complementary = le due slack, quella del vincolo ($g_i$) e quella del moltiplicatore ($\alpha_i$), non possono essere entrambe positive.

### Necessarie e sufficienti
- **Necessarie**: se $\mathbf z^*$ è un ottimo, esistono $\boldsymbol\alpha^*$ che soddisfano le KKT. Serve un'ipotesi tecnica sui vincoli (*constraint qualification*), sempre vera se i vincoli sono **lineari**.
- **Sufficienti** se il problema è **convesso** ($f$ convessa, regione ammissibile convessa): qualunque $(\mathbf z,\boldsymbol\alpha)$ che soddisfa le quattro condizioni dà **l'ottimo globale**.

Le SVM sono convesse con vincoli lineari: le KKT sono **una caratterizzazione completa** dell'ottimo. In pratica: per verificare che una soluzione sia giusta basta controllare le quattro condizioni.

### Cosa misura $\alpha_i$: la sensibilità
$\alpha_i^*$ dice **quanto migliorerebbe** l'ottimo se allentassi il vincolo $i$ di una unità: con $g_i\ge-\varepsilon$ invece di $g_i\ge0$, il valore ottimo scende di circa $\alpha_i^*\varepsilon$.
- $\alpha_i=0$: allentare il vincolo non serve a niente (non è quello che ci blocca).
- $\alpha_i$ grande: è un vincolo che "pesa" tanto.

Nell'esempio $\min z^2$, $z\ge1$: con $z\ge1-\varepsilon$ l'ottimo è $(1-\varepsilon)^2\approx1-2\varepsilon$. Scende di $2\varepsilon$, e infatti $\alpha^*=2$ ✓.

---

## 6. Come si usano le KKT per risolvere un problema
Metodo "per casi": per ogni vincolo si prova a supporlo **attivo** ($g_i=0$) o **inattivo** ($\alpha_i=0$), si risolve il sistema e si tiene il caso in cui **tutte** le condizioni sono soddisfatte.

> [!example] Due vincoli in 2D
> $$\min_{x,y}\ (x-2)^2+(y-1)^2\qquad\text{s.a.}\quad g_1=1-x\ge0\ \ (x\le1),\qquad g_2=y\ge0$$
> Senza vincoli il minimo sarebbe $(2,1)$, che viola $x\le1$.
>
> **Lagrangiana**: $\mathcal L=(x-2)^2+(y-1)^2-\alpha_1(1-x)-\alpha_2y$.
>
> **Stazionarietà**:
> - $\partial_x\mathcal L=2(x-2)+\alpha_1=0$
> - $\partial_y\mathcal L=2(y-1)-\alpha_2=0$
>
> **I quattro casi**:
>
> | Attivi | Si pone | Soluzione | Controllo | Esito |
> |---|---|---|---|---|
> | nessuno | $\alpha_1=\alpha_2=0$ | $x=2,\ y=1$ | $g_1=-1<0$ | ✗ non ammissibile |
> | solo $g_1$ | $x=1,\ \alpha_2=0$ | $\alpha_1=2,\ y=1$ | $\alpha_1\ge0$ ✓, $g_2=1\ge0$ ✓ | ✓ |
> | solo $g_2$ | $y=0,\ \alpha_1=0$ | $x=2,\ \alpha_2=-2$ | $g_1<0$, $\alpha_2<0$ | ✗ |
> | entrambi | $x=1,\ y=0$ | $\alpha_1=2,\ \alpha_2=-2$ | $\alpha_2<0$ | ✗ (il muro $y\ge0$ dovrebbe "tirare") |
>
> **Soluzione**: $(x^*,y^*)=(1,1)$, $\alpha_1^*=2$, $\alpha_2^*=0$, $f^*=1$.
>
> **Lettura**: il muro $x\le1$ è toccato e spinge con forza 2; il muro $y\ge0$ è lontano ($g_2=1$) e quindi $\alpha_2=0$. Il quarto caso è istruttivo: forzare un vincolo attivo quando non lo è produce un moltiplicatore **negativo**, ed è così che le KKT segnalano l'errore.

> [!tip] Nelle SVM non si fa a mano così
> Con $m$ vincoli i casi sono $2^m$: impossibile enumerarli. Le KKT nelle SVM servono soprattutto a **interpretare** la soluzione (chi è support vector, come trovare $w_0$) e a **verificarla**; il calcolo vero lo fa un solver sul duale ([[03 Dualità - dal primale al duale]]).

---

## 7. Il trucco del min-max
([[15_svm.pdf#page=9|slide 9]]–[[15_svm.pdf#page=10|10]])

Le slide arrivano alla Lagrangiana da un'altra strada, che mostra perché il problema vincolato si può trasformare in un problema **non vincolato con la stessa soluzione**:
$$
\min_\mathbf z f(\mathbf z)\ \ \text{s.a.}\ \ g_i(\mathbf z)\ge0\qquad\Longleftrightarrow\qquad\min_\mathbf z\ \max_{\boldsymbol\alpha\ge0}\ \Big[f(\mathbf z)-\sum_i\alpha_ig_i(\mathbf z)\Big]
$$

### Perché ha la stessa soluzione
Fisso un $\mathbf z'$ e guardo il **max interno** (come se un avversario scegliesse gli $\alpha$ per farmi più male possibile):
- **almeno un vincolo violato** ($g_i(\mathbf z')<0$): il termine $-\alpha_ig_i(\mathbf z')$ è positivo e cresce con $\alpha_i$ → l'avversario manda $\alpha_i\to\infty$ e il max è $+\infty$. Un valore infinito **non è un minimo** (a meno che non esista nessun punto ammissibile);
- **tutti i vincoli rispettati** ($g_i(\mathbf z')\ge0$): ogni termine $-\alpha_ig_i(\mathbf z')$ è $\le0$, quindi all'avversario conviene renderli tutti **zero** (con $\alpha_i=0$ dove $g_i>0$; dove $g_i=0$ qualunque $\alpha_i$ va bene) → il max vale $f(\mathbf z')$.

Quindi
$$
\max_{\boldsymbol\alpha\ge0}\mathcal L(\mathbf z,\boldsymbol\alpha)=\begin{cases}f(\mathbf z)&\text{se }\mathbf z\text{ è ammissibile}\\+\infty&\text{altrimenti}\end{cases}
$$
è una **barriera infinita** che codifica i vincoli, e il min esterno minimizza $f$ sui soli punti ammissibili.

> [!example] Con $\min z^2$, $z\ge1$
> | $z'$ | $g(z')$ | $\max_{\alpha\ge0}[z'^2-\alpha(z'-1)]$ |
> |---|---|---|
> | $0.5$ | $-0.5$ (violato) | $\max[0.25+0.5\alpha]=+\infty$ |
> | $1$ | $0$ (attivo) | $\max[1-0\cdot\alpha]=1$ (qualunque $\alpha$) |
> | $2$ | $1$ | $\max[4-\alpha]=4$ con $\alpha=0$ |
>
> Il minimo dei valori finiti è $1$, in $z=1$ ✓.

### Dal min-max alle KKT
Il ragionamento qui sopra contiene già le KKT:
- l'avversario manda a $+\infty$ chi viola un vincolo → all'ottimo vale l'**ammissibilità primale** (2);
- i moltiplicatori sono definiti $\ge0$ → **ammissibilità duale** (3);
- per un punto ammissibile il max si ottiene azzerando ogni termine $\alpha_ig_i$ → **complementary slackness** (4);
- il min esterno su $\mathbf z$, con gli $\alpha$ ottimi fissati, annulla il gradiente → **stazionarietà** (1).

La soluzione $(\mathbf z^*,\boldsymbol\alpha^*)$ è un **punto di sella** di $\mathcal L$: minimo rispetto a $\mathbf z$, massimo rispetto a $\boldsymbol\alpha$. Cosa succede scambiando min e max è l'argomento di [[03 Dualità - dal primale al duale]].

---

## 8. Riepilogo
1. Problema: $\min f$ s.a. $g_i\ge0$.
2. Lagrangiana: $\mathcal L=f-\sum_i\alpha_ig_i$, con $\alpha_i\ge0$.
3. KKT: $\nabla_\mathbf z\mathcal L=0$; $g_i\ge0$; $\alpha_i\ge0$; $\alpha_ig_i=0$.
4. Complementary slackness: $g_i>0\Rightarrow\alpha_i=0$ e $\alpha_i>0\Rightarrow g_i=0$.
5. Problema convesso con vincoli lineari (SVM): KKT necessarie **e** sufficienti.
6. $\alpha_i$ = forza del muro = sensibilità dell'ottimo al vincolo $i$.

> [!question]- Perché il moltiplicatore di un vincolo di disuguaglianza deve essere $\ge0$, mentre per un'uguaglianza ha segno libero?
> Con l'uguaglianza ci si muove solo lungo la curva: basta che $\nabla f$ sia parallelo a $\nabla h$, in un verso o nell'altro. Con la disuguaglianza ci si può anche muovere verso l'interno della regione (direzione $\nabla g$): se $\alpha<0$, $-\nabla f$ punterebbe verso l'interno e potrei far scendere $f$ restando ammissibile. Quindi all'ottimo $\alpha\ge0$.

> [!question]- Enuncia le condizioni KKT e spiega la complementary slackness.
> Stazionarietà $\nabla_\mathbf z\mathcal L=0$, ammissibilità primale $g_i\ge0$, ammissibilità duale $\alpha_i\ge0$, complementary slackness $\alpha_ig_i=0$. L'ultima: per ogni vincolo o $g_i=0$ (attivo, l'ottimo sta sul bordo) o $\alpha_i=0$ (il vincolo non influisce sulla soluzione). Mai entrambi positivi.

> [!question]- Perché il min-max della Lagrangiana equivale al problema vincolato?
> Per $\mathbf z$ non ammissibile il max sugli $\alpha\ge0$ è $+\infty$; per $\mathbf z$ ammissibile è $f(\mathbf z)$ (si azzerano i termini $\alpha_ig_i$). Il min esterno quindi minimizza $f$ sui soli punti ammissibili.
