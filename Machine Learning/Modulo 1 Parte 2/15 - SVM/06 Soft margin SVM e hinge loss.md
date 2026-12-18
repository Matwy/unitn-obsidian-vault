---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – Soft margin SVM e hinge loss
Slide: [[15_svm.pdf#page=20|20]]–[[15_svm.pdf#page=23|23]] · Indice: [[00 Indice SVM]] · Prima: [[05 KKT e support vector]] · Dopo: [[07 Il duale della soft margin SVM]]

> [!abstract] In breve
> La hard margin non ha soluzione se i dati non sono separabili e soffre gli outlier. La **soft margin** permette a ogni esempio di violare il margine di una quantità $\xi_i\ge0$ (**slack**), pagando $C\xi_i$ nell'obiettivo. All'ottimo $\xi_i=\max(0,1-y_if(\mathbf x_i))$, la **hinge loss**: la soft margin SVM è **minimizzazione della loss regolarizzata**, con il margine che fa da regolarizzatore.

---

## 1. Il problema della hard margin
([[15_svm.pdf#page=20|slide 20]])

Figura: gli stessi dati, ma con un **quadrato blu "anomalo"** in basso, dentro la zona dei cerchi rossi. In nero la soluzione hard margin, costretta a passare stretta (margine piccolissimo, tratteggiato fitto); in grigio una soluzione a margine **molto più largo** che accetta di violare il vincolo per quel punto.

Problemi della hard margin:
- se i dati **non sono separabili** il problema non ha soluzione (nessun punto ammissibile);
- anche se lo sono, **un solo outlier** può forzare un margine minuscolo → probabile overfitting.

---

## 2. Variabili slack
([[15_svm.pdf#page=21|slide 21]])

$$
\boxed{\;\min_{\mathbf w,w_0,\boldsymbol\xi}\ \frac12\lVert\mathbf w\rVert^2+C\sum_{i=1}^m\xi_i\qquad\text{s.a.}\quad y_i(\mathbf w^T\mathbf x_i+w_0)\ge1-\xi_i,\quad\xi_i\ge0\quad\forall i\;}
$$
- La **variabile slack** $\xi_i$ è la **penalità** per l'esempio $\mathbf x_i$ che non rispetta il vincolo di margine (quanto gli "manca" per arrivare a margine 1).
- La somma delle slack si minimizza **insieme** all'inverso del margine.
- Il parametro di **regolarizzazione** $C\ge0$ bilancia **adattamento ai dati** e **ampiezza del margine**.
- Ora le variabili primali sono $\mathbf w,w_0$ **e** $\xi_1,\dots,\xi_m$; i vincoli sono $2m$ (due per esempio). Il problema è sempre **ammissibile** (basta prendere $\xi_i$ grandi) ed è ancora un QP convesso.

| $\xi_i$ | $y_if(\mathbf x_i)$ | Significato |
|---|---|---|
| $0$ | $\ge1$ | rispetta il margine |
| $0<\xi_i<1$ | $\in(0,1)$ | classificato **bene** ma **dentro** il margine |
| $=1$ | $=0$ | esattamente sulla frontiera |
| $>1$ | $<0$ | classificato **male** |

$\sum_i\xi_i$ è quindi un limite superiore al numero di errori di training (ogni errore ha $\xi_i>1$).

| $C$ grande | $C$ piccolo |
|---|---|
| le violazioni costano tanto → poche slack, margine stretto | violazioni tollerate → margine largo |
| rischio overfitting | rischio underfitting |
| $C\to\infty$: hard margin | |

---

## 3. Teoria della regolarizzazione
([[15_svm.pdf#page=22|slide 22]])

Riscritto in modo generale:
$$
\min_{\mathbf w,w_0}\ \frac12\lVert\mathbf w\rVert^2+C\sum_{i=1}^m\ell\big(y_i,f(\mathbf x_i)\big)
$$
È un problema di **minimizzazione della loss regolarizzata**:
- il termine di **loss** si occupa di minimizzare l'errore;
- il termine di **massimizzazione del margine** fa da **regolarizzazione**: si preferiscono soluzioni con margine più grande.

La regolarizzazione è un approccio standard per **prevenire l'overfitting**: corrisponde a un **prior** per soluzioni più semplici (più regolari, più lisce) ([[00a Prerequisiti SVM#8. Regolarizzazione e overfitting|prerequisiti §8]]).

---

## 4. Hinge loss
([[15_svm.pdf#page=23|slide 23]])

$$
\boxed{\;\ell\big(y_i,f(\mathbf x_i)\big)=\lvert1-y_if(\mathbf x_i)\rvert_+=\lvert1-y_i(\mathbf w^T\mathbf x_i+w_0)\rvert_+\;}
$$
con $\lvert z\rvert_+=z$ se $z>0$, 0 altrimenti (parte positiva).

**Grafico** (in figura): sull'asse x $y f(\mathbf x)$, sull'asse y la loss. È una retta discendente con pendenza $-1$ fino a $yf=1$, poi **piatta a zero**. Ha la forma di un cardine (*hinge*).

### Perché la slack ottima è la hinge loss
Fisso $\mathbf w,w_0$ e guardo cosa conviene fare con $\xi_i$. I vincoli su $\xi_i$ sono due:
$$
\xi_i\ge1-y_if(\mathbf x_i)\qquad\text{e}\qquad\xi_i\ge0
$$
L'obiettivo contiene $+C\xi_i$, quindi conviene $\xi_i$ **il più piccolo possibile**: lo abbasso finché non tocco il più alto dei due limiti:
$$
\xi_i^*=\max\big(0,\ 1-y_if(\mathbf x_i)\big)=\lvert1-y_if(\mathbf x_i)\rvert_+
$$
Sostituendo nell'obiettivo, il problema con vincoli diventa il problema **senza vincoli**
$$
\min_{\mathbf w,w_0}\ \frac12\lVert\mathbf w\rVert^2+C\sum_i\lvert1-y_if(\mathbf x_i)\rvert_+
$$
che è la forma "loss + regolarizzazione" del §3 con la hinge. È la forma usata da Pegasos ([[09 SVM su larga scala - Pegasos]]).

- Tutti gli esempi che **non violano** il vincolo di margine hanno **loss zero** → insieme **sparso** di support vector.

> [!tip] Confronto con le loss della lezione 14 (non nelle slide)
> | Loss | Formula (in $z=yf$) | Esempi corretti ma vicini alla frontiera |
> |---|---|---|
> | misclassification | $\mathbb 1[z\le0]$ | nessuna penalità |
> | perceptron | $\max(0,-z)$ | nessuna penalità |
> | **hinge** | $\max(0,1-z)$ | **penalizzati** se $z<1$ |
> | logistica | $\log(1+e^{-z})$ | sempre un po' (mai esattamente 0 → non sparsa) |
>
> La hinge è "il perceptron spostato di 1": non basta classificare bene, bisogna farlo **con margine**.

---

## 5. Esempio: slack su punti nuovi
(calcolo mio)

Con $\mathbf w=(1,1)$, $w_0=-1$ (la soluzione hard dell'esempio $A,B,\mathbf x_C$), aggiungo due punti positivi:
- $E=(0.75,0.5)$: $f=0.25$, $yf=0.25$ → $\xi_E=1-0.25=0.75$ (giusto ma dentro il margine);
- $F=(0.25,0.25)$: $f=-0.5$, $yf=-0.5$ → $\xi_F=1.5$ (sbagliato).

Obiettivo soft con questa $(\mathbf w,w_0)$: $\tfrac12\cdot2+C(0.75+1.5)=1+2.25C$.
- $C$ grande: conviene cambiare $\mathbf w$ per ridurre le slack, anche a costo di un margine più stretto;
- $C$ piccolo: conviene tenere questa soluzione larga e pagare le slack.

---

## 6. Riepilogo
- Primale soft: $\min\frac12\lVert\mathbf w\rVert^2+C\sum\xi_i$ s.a. $y_if(\mathbf x_i)\ge1-\xi_i$, $\xi_i\ge0$.
- $\xi_i$ = violazione del margine; $\xi_i>1$ = errore.
- $C$ grande → poche violazioni, margine stretto; $C\to\infty$ = hard.
- All'ottimo $\xi_i=\lvert1-y_if(\mathbf x_i)\rvert_+$ = hinge loss → loss regolarizzata.

> [!question]- Soft margin SVM: formulazione, ruolo di C, legame con la hinge loss.
> $\min\frac12\lVert\mathbf w\rVert^2+C\sum\xi_i$ con $y_if(\mathbf x_i)\ge1-\xi_i$, $\xi_i\ge0$. $\xi_i$ = violazione del margine; $C$ bilancia errore sui dati e ampiezza del margine ($C\to\infty$ = hard). All'ottimo $\xi_i$ scende fino al più grande dei due limiti, $\xi_i=\lvert1-y_if(\mathbf x_i)\rvert_+$: la hinge loss. È minimizzazione della loss regolarizzata.
