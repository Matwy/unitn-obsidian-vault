---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 08 – Bound sull'errore di margine
Slide: [[15_svm.pdf#page=30|30]]–[[15_svm.pdf#page=31|31]] · Indice: [[00 Indice SVM]] · Prima: [[07 Il duale della soft margin SVM]] · Dopo: [[09 SVM su larga scala - Pegasos]]

> [!abstract] In breve
> Un teorema dice che l'errore sul test è al più (frazione di errori di margine sul training) + (un termine che cresce con $1/\rho^2$ e cala con $m$). Un margine grande abbassa il secondo termine: è la **giustificazione teorica** del perché si massimizza il margine. Il trade-off tra i due termini è quello regolato da $C$.

---

## 1. Il teorema
([[15_svm.pdf#page=30|slide 30]])

Si considerano le funzioni di decisione $f(\mathbf x)=\operatorname{sign}(\mathbf w^T\mathbf x)$ con $\lVert\mathbf w\rVert\le\Lambda$ e $\lVert\mathbf x\rVert\le R$, per qualche $R,\Lambda>0$. Sia $\rho>0$ e sia $\nu$ la frazione di esempi di training con margine più piccolo di $\rho/\lVert\mathbf w\rVert$ (l'**errore di margine**).

Per **tutte** le distribuzioni $P$ che generano i dati, con probabilità almeno $1-\delta$ sull'estrazione degli $m$ esempi di training, per ogni $\rho>0$ e $\delta\in(0,1)$, la probabilità che un esempio di test estratto da $P$ sia classificato male è al più
$$
\boxed{\;\nu+\sqrt{\frac cm\Big(\frac{R^2\Lambda^2}{\rho^2}\ln^2m+\ln\frac1\delta\Big)}\;}
$$
dove $c$ è una costante universale. (Come leggere un bound: [[00a Prerequisiti SVM#9. Bound di generalizzazione (cosa vuol dire)|prerequisiti §9]].)

---

## 2. Interpretazione
([[15_svm.pdf#page=31|slide 31]])

La probabilità di errore sul test dipende (tra le altre cose) da:
- il numero di **errori di margine** $\nu$ (esempi con margine minore di $\rho/\lVert\mathbf w\rVert$): l'errore "di training";
- il numero di **esempi di training**: l'errore dipende da $\sqrt{\ln^2m/m}$, che va a 0 per $m\to\infty$;
- l'**ampiezza del margine**: l'errore dipende da $1/\rho^2$. Margine grande → termine di complessità piccolo.

**Nota**: se $\rho$ è fissato a 1 (iperpiano canonico), massimizzare il margine corrisponde a minimizzare $\lVert\mathbf w\rVert$ (cioè avere un $\Lambda$ piccolo). È la **giustificazione teorica** dell'obiettivo della SVM.

> [!important] Il trade-off di C, letto nel bound
> - Margine **grande** → secondo termine piccolo, ma più punti cadono dentro il margine → $\nu$ cresce.
> - Margine **piccolo** → $\nu$ piccolo, ma secondo termine grande.
>
> La soft margin SVM bilancia esattamente questi due termini: $\sum\xi_i$ ↔ $\nu$, $\lVert\mathbf w\rVert^2$ ↔ $R^2\Lambda^2/\rho^2$. Notare anche che il bound **non dipende dalla dimensione** $d$ dello spazio delle feature: per questo le SVM funzionano anche in spazi enormi (kernel).

> [!question]- Cosa dice il margin error bound e come giustifica le SVM?
> Errore di test $\le\nu+\sqrt{\frac cm(\frac{R^2\Lambda^2}{\rho^2}\ln^2m+\ln\frac1\delta)}$ con probabilità $1-\delta$. Dipende da errori di margine, numero di esempi ($\sqrt{\ln^2m/m}$) e margine ($1/\rho^2$). Con $\rho=1$ massimizzare il margine = minimizzare $\lVert\mathbf w\rVert$. Il trade-off $\nu$ / margine è quello regolato da $C$.
