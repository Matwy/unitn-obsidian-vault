---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 09 – SVM su larga scala: Pegasos
Slide: [[15_svm.pdf#page=32|32]]–[[15_svm.pdf#page=35|35]], appendice [[15_svm.pdf#page=37|37]]–[[15_svm.pdf#page=38|38]] · Indice: [[00 Indice SVM]] · Prima: [[08 Bound sull'errore di margine]] · Ripasso: [[99 Formulario e domande SVM]]

> [!abstract] In breve
> Con milioni di esempi il QP duale ($m$ variabili) è troppo costoso. Si torna al primale nella forma "hinge + regolarizzazione" ([[06 Soft margin SVM e hinge loss#Perché la slack ottima è la hinge loss|nota 06 §4]]) e lo si minimizza con **discesa del subgradiente stocastica**: un esempio a caso per passo, learning rate $1/(\lambda t)$. Il tempo non dipende da $m$. Esiste una versione duale che usa solo prodotti scalari (→ kernel).

---

## 1. Discesa del gradiente stocastica
([[15_svm.pdf#page=32|slide 32]])

Si torna al **primale** in forma "loss + regolarizzazione":
$$
\min_\mathbf w\ \frac\lambda2\lVert\mathbf w\rVert^2+\frac1m\sum_{i=1}^m\lvert1-y_i\langle\mathbf w,\mathbf x_i\rangle\rvert_+
$$
($\langle\mathbf w,\mathbf x\rangle=\mathbf w^T\mathbf x$; qui **niente bias**, si può assorbire nei vettori aumentati.) È la soft margin divisa per $Cm$: $\lambda=\frac{1}{Cm}$.

Obiettivo per **un solo esempio** $(\mathbf x_i,y_i)$:
$$
E(\mathbf w;(\mathbf x_i,y_i))=\frac\lambda2\lVert\mathbf w\rVert^2+\lvert1-y_i\langle\mathbf w,\mathbf x_i\rangle\rvert_+
$$
**Subgradiente** (la hinge non è derivabile in $y\langle\mathbf w,\mathbf x\rangle=1$):
$$
\boxed{\;\nabla_\mathbf wE(\mathbf w;(\mathbf x_i,y_i))=\lambda\mathbf w-\mathbb 1\big[y_i\langle\mathbf w,\mathbf x_i\rangle<1\big]\,y_i\mathbf x_i\;}
$$
- primo termine: derivata di $\frac\lambda2\lVert\mathbf w\rVert^2$;
- secondo: se l'esempio viola il margine la hinge vale $1-y_i\mathbf w^T\mathbf x_i$, con derivata $-y_i\mathbf x_i$; altrimenti la hinge è 0 e la derivata è 0.

---

## 2. Indicatore e subgradiente
([[15_svm.pdf#page=33|slide 33]])

- $\mathbb 1[y_i\langle\mathbf w,\mathbf x_i\rangle<1]$ vale 1 se la condizione è vera, 0 altrimenti.
- Il **subgradiente** di $f$ in $\mathbf x_0$ è qualunque vettore $\mathbf v$ tale che per ogni $\mathbf x$: $f(\mathbf x)-f(\mathbf x_0)\ge\mathbf v^T(\mathbf x-\mathbf x_0)$ ([[00a Prerequisiti SVM#7. Parte positiva, hinge, subgradiente|prerequisiti §7]]).

---

## 3. Pseudocodice Pegasos
([[15_svm.pdf#page=34|slide 34]])

(Nella slide è scritto "pegasus": il nome giusto è **Pegasos**, *Primal Estimated sub-GrAdient SOlver for SVM*.)
1. Inizializza $\mathbf w_1=\mathbf 0$.
2. Per $t=1,\dots,T$:
   1. scegli a caso un esempio $(\mathbf x_{i_t},y_{i_t})$ da $D$;
   2. poni $\eta_t=\dfrac{1}{\lambda t}$;
   3. aggiorna $\mathbf w_{t+1}=\mathbf w_t-\eta_t\nabla_\mathbf wE(\mathbf w_t;(\mathbf x_{i_t},y_{i_t}))$.
3. Restituisci $\mathbf w_{T+1}$.

Esplicitando l'aggiornamento:
$$
\mathbf w_{t+1}=\Big(1-\frac1t\Big)\mathbf w_t+\frac{1}{\lambda t}\,\mathbb 1[y_{i_t}\langle\mathbf w_t,\mathbf x_{i_t}\rangle<1]\,y_{i_t}\mathbf x_{i_t}
$$
Il primo termine **rimpicciolisce** sempre $\mathbf w$ (effetto della regolarizzazione); il secondo è un passo "alla perceptron" ma scatta anche per gli esempi corretti con margine $<1$.

**Nota**: con questa scelta del learning rate il tempo per una soluzione $\epsilon$-accurata è $O(d/(\lambda\epsilon))$, con $d$ = numero massimo di feature non nulle in un esempio. **Non dipende da $m$**: utile con dataset enormi e sparsi (es. testi).

---

## 4. Riferimenti e software
([[15_svm.pdf#page=35|slide 35]])

Burges (1998), tutorial sulle SVM; Shalev-Shwartz et al. (2011), Pegasos. Software: modulo `svm` di scikit-learn, libsvm, svmlight.

---

## 5. Appendice: versione duale di Pegasos
([[15_svm.pdf#page=37|slide 37]]–[[15_svm.pdf#page=38|38]])

Si può dimostrare che
$$
\mathbf w_{t+1}=\frac{1}{\lambda t}\sum_{t'=1}^{t}\mathbb 1[y_{i_{t'}}\langle\mathbf w_{t'},\mathbf x_{i_{t'}}\rangle<1]\,y_{i_{t'}}\mathbf x_{i_{t'}}
$$
**Dimostrazione** (per induzione, non nella slide): chiamo $S_t$ la somma. Se $\mathbf w_t=\frac{S_{t-1}}{\lambda(t-1)}$, allora $(1-\frac1t)\mathbf w_t=\frac{t-1}{t}\cdot\frac{S_{t-1}}{\lambda(t-1)}=\frac{S_{t-1}}{\lambda t}$; aggiungendo il nuovo termine $\frac{1}{\lambda t}\mathbb 1[\dots]y\mathbf x$ si ottiene $\frac{S_t}{\lambda t}$. ∎

Quindi $\mathbf w_{t+1}$ si può rappresentare **implicitamente** con un vettore $\boldsymbol\alpha_{t+1}$ che conta, per ogni esempio, **quante volte è stato scelto con loss non nulla**:
$$
\alpha_{t+1}[j]=\big\lvert\{t'\le t:\ i_{t'}=j\ \wedge\ y_j\langle\mathbf w_{t'},\mathbf x_j\rangle<1\}\big\rvert
$$
e $\mathbf w_{t+1}=\frac{1}{\lambda t}\sum_j\alpha_{t+1}[j]\,y_j\mathbf x_j$ (stessa forma $\sum\alpha_jy_j\mathbf x_j$ della SVM duale, [[04 Il duale della hard margin SVM#3. Passo 2 – Derivate rispetto alle variabili primali|nota 04 §3]]).

**Pseudocodice duale**:
1. Inizializza $\boldsymbol\alpha_1=\mathbf 0$.
2. Per $t=1,\dots,T$:
   1. scegli a caso $(\mathbf x_{i_t},y_{i_t})$;
   2. $\boldsymbol\alpha_{t+1}=\boldsymbol\alpha_t$;
   3. se $y_{i_t}\dfrac{1}{\lambda t}\sum_j\alpha_t[j]\,y_j\langle\mathbf x_j,\mathbf x_{i_t}\rangle<1$: $\alpha_{t+1}[i_t]\mathrel{+}=1$.
3. Restituisci $\boldsymbol\alpha_{T+1}$.

Il test usa **solo prodotti scalari tra esempi** → servirà con i **kernel**.

---

## 6. Esempio: tre passi di Pegasos
(esempio mio)

$\lambda=0.5$, niente bias. Dati: $\mathbf x_1=(1,2)$, $y_1=+1$; $\mathbf x_2=(-1,1)$, $y_2=-1$. $\mathbf w_1=(0,0)$.

**$t=1$**, scelgo $\mathbf x_1$: $y\langle\mathbf w,\mathbf x\rangle=0<1$ (viola). $\eta_1=\frac{1}{0.5\cdot1}=2$.
Subgradiente $=0.5\cdot(0,0)-(1,2)=(-1,-2)$ → $\mathbf w_2=(0,0)-2(-1,-2)=(2,4)$.

**$t=2$**, scelgo $\mathbf x_2$: $y\langle\mathbf w,\mathbf x\rangle=-1\cdot(-2+4)=-2<1$ (viola). $\eta_2=\frac{1}{0.5\cdot2}=1$.
Subgradiente $=0.5\cdot(2,4)-(-1)(-1,1)=(1,2)-(1,-1)=(0,3)$ → $\mathbf w_3=(2,4)-(0,3)=(2,1)$.

**$t=3$**, scelgo $\mathbf x_1$: $\langle(2,1),(1,2)\rangle=4\ge1$ (ok, solo regolarizzazione). $\eta_3=\frac{1}{1.5}=\frac23$.
Subgradiente $=0.5\cdot(2,1)=(1,0.5)$ → $\mathbf w_4=(2,1)-\frac23(1,0.5)=(\frac43,\frac23)$.

**Verifica con la forma duale**: $\boldsymbol\alpha_4=[1,1]$ (ognuno ha avuto loss una volta), quindi $\mathbf w_4=\frac{1}{0.5\cdot3}\big[1\cdot(1,2)+1\cdot(-1)(-1,1)\big]=\frac23(2,1)=(\frac43,\frac23)$ ✓.

> [!question]- Come si addestra una SVM su larga scala? Descrivi Pegasos.
> Discesa del subgradiente stocastica sul primale $\frac\lambda2\lVert\mathbf w\rVert^2+\frac1m\sum$ hinge. Per un esempio il subgradiente è $\lambda\mathbf w-\mathbb 1[y\langle\mathbf w,\mathbf x\rangle<1]y\mathbf x$; learning rate $1/(\lambda t)$; tempo $O(d/(\lambda\epsilon))$ indipendente da $m$. Esiste una versione duale che conta quante volte ogni esempio ha avuto loss non nulla e usa solo prodotti scalari (utile con i kernel).
