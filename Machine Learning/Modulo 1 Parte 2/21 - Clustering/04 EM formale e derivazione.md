---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# **SKIPPATA DAL PROF NON SERVE SAPERE LA DERIVAZIONE DI STA ROBA**
# 04 – EM formale e derivazione
Slide: [[21_clustering.pdf#page=11|11]]–[[21_clustering.pdf#page=15|15]] · Indice: [[00 Indice Clustering]] · Prima: [[03 GMM ed EM - le medie di k Gaussiane]] · Dopo: [[05 Scegliere k - elbow e silhouette]]

> [!abstract] In breve
> In generale i dati hanno una parte osservata $X$ e una nascosta $Z$. EM cerca l'ipotesi che massimizza la **log-verosimiglianza attesa** dei dati completi, dove il valore atteso è preso su $Z$ con la sua distribuzione secondo l'ipotesi attuale. **E-step**: costruisci $Q(h';h)=E_Z[\ln p(X,Z\mid h')\mid h,X]$. **M-step**: $h\leftarrow\arg\max_{h'}Q(h';h)$. Applicato alle medie di $k$ Gaussiane, per linearità del valore atteso basta sostituire $z_{ij}\to E[z_{ij}]$; l'M-step diventa un problema di **minimi quadrati pesati** e dà le medie pesate della nota 03.

---

## 1. Il setting formale
([[21_clustering.pdf#page=11|slide 11]])

- Abbiamo un dataset con una parte **osservata** $X$ e una **non osservata** $Z$.
- Vogliamo l'ipotesi che massimizza la **log-verosimiglianza attesa** dei dati, con il valore atteso preso sui dati non osservati:
$$
h^*=\arg\max_h\ E_Z\big[\ln p(X,Z\mid h)\big]
$$

**Il problema**: i dati non osservati $Z$ vanno trattati come **variabili casuali**, la cui distribuzione dipende da $X$ e proprio da $h$, cioè da ciò che stiamo cercando. Il valore atteso dipende dall'incognita: circolo vizioso. EM lo spezza usando l'ipotesi **attuale** $h$ per la distribuzione di $Z$ e ottimizzandone una **nuova** $h'$.

---

## 2. L'algoritmo generico
([[21_clustering.pdf#page=12|slide 12]])

1. Inizializza l'ipotesi $h$.
2. Ripeti fino a convergenza:
   - **E-step**: calcola la verosimiglianza attesa di un'ipotesi $h'$ per i dati completi, dove la distribuzione dei dati non osservati segue l'ipotesi attuale $h$ e i dati osservati:
$$
\boxed{\;Q(h';h)=E_Z\big[\ln p(X,Z\mid h')\ \big|\ h,X\big]\;}
$$
   - **M-step**: sostituisci l'ipotesi attuale con quella che massimizza $Q$:
$$
\boxed{\;h\leftarrow\arg\max_{h'}Q(h';h)\;}
$$

$Q$ è una funzione di $h'$; $h$ è fisso e serve solo a calcolare le probabilità di $Z$. In pratica "E-step" vuol dire calcolare le quantità attese che servono a scrivere $Q$ (per la mixture: le $E[z_{ij}]$).

> [!note] Proprietà di EM (non nelle slide)
> - Ogni iterazione **non diminuisce** la vera log-verosimiglianza $\ln p(X\mid h)$ (quella dei soli dati osservati). Si dimostra con la disuguaglianza di Jensen: $Q$ è, a meno di costanti, un limite inferiore della log-verosimiglianza che la tocca nel punto $h$ attuale.
> - Converge a un **massimo locale** (o punto stazionario): dipende dall'inizializzazione, come k-means. Spesso si inizializza EM con il risultato di k-means.
> - Nella parte 1 la stessa idea è in [[08 EM Algorithm]] (sezioni "L'algoritmo" e "Convergenza").

---

## 3. Derivazione per le medie di k Gaussiane: la verosimiglianza
([[21_clustering.pdf#page=13|slide 13]])

Ipotesi nuova $h'=\langle\mu_1',\dots,\mu_k'\rangle$. La verosimiglianza di un esempio **completo** $(x_i,z_{i1},\dots,z_{ik})$:
$$
p(x_i,z_{i1},\dots,z_{ik}\mid h')=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\Big(-\sum_{j=1}^kz_{ij}\frac{(x_i-\mu_j')^2}{2\sigma^2}\Big)
$$
**Perché la somma all'esponente**: solo una delle $z_{ij}$ vale 1 (one-hot), quindi $\sum_jz_{ij}(x_i-\mu_j')^2=(x_i-\mu_{j^*}')^2$, dove $j^*$ è la Gaussiana che ha generato $x_i$. La formula è un modo compatto di scrivere "la densità della Gaussiana giusta" senza un "se".

(Rigore, non nelle slide: manca il fattore $P(z_{ij}=1)=1/k$; con Gaussiane equiprobabili è una costante e non cambia l'argmax.)

Log-verosimiglianza del dataset (esempi i.i.d. → somma dei log):
$$
\ln p(X,Z\mid h')=\sum_{i=1}^n\Big(\ln\frac{1}{\sqrt{2\pi\sigma^2}}-\sum_{j=1}^kz_{ij}\frac{(x_i-\mu_j')^2}{2\sigma^2}\Big)
$$

---

## 4. E-step
([[21_clustering.pdf#page=14|slide 14]])

L'espressione è **lineare nelle $z_{ij}$**, quindi per linearità del valore atteso ([[00a Prerequisiti Clustering#5. Variabili indicatrici e valore atteso|prerequisiti §5]]) basta sostituire ogni $z_{ij}$ con $E[z_{ij}]$:
$$
\begin{aligned}
Q(h';h)=E_Z\big[\ln p(X,Z\mid h')\big]&=E_Z\Big[\sum_{i=1}^n\Big(\ln\frac{1}{\sqrt{2\pi\sigma^2}}-\sum_{j=1}^kz_{ij}\frac{(x_i-\mu_j')^2}{2\sigma^2}\Big)\Big]\\
&=\sum_{i=1}^n\Big(\ln\frac{1}{\sqrt{2\pi\sigma^2}}-\sum_{j=1}^kE[z_{ij}]\frac{(x_i-\mu_j')^2}{2\sigma^2}\Big)
\end{aligned}
$$
Il valore atteso, data l'ipotesi attuale $h$ e i dati osservati $X$, è (la stessa formula della nota 03):
$$
E[z_{ij}]=\frac{p(x_i\mid\mu_j)}{\sum_{l=1}^kp(x_i\mid\mu_l)}=\frac{\exp\!\big(-\frac{1}{2\sigma^2}(x_i-\mu_j)^2\big)}{\sum_{l=1}^k\exp\!\big(-\frac{1}{2\sigma^2}(x_i-\mu_l)^2\big)}
$$
**Attenzione alle due medie**: in $E[z_{ij}]$ compaiono le medie **attuali** $\mu_j$ (dell'ipotesi $h$), che sono numeri fissi. In $Q$ compaiono le medie **nuove** $\mu_j'$, le incognite da ottimizzare.

---

## 5. M-step
([[21_clustering.pdf#page=15|slide 15]])

Massimizzo $Q$ in $h'$. Il primo termine è costante; il secondo ha un segno meno e un fattore positivo $\frac1{2\sigma^2}$, quindi massimizzare equivale a minimizzare:
$$
\arg\max_{h'}Q(h';h)=\arg\min_{h'}\sum_{i=1}^n\sum_{j=1}^kE[z_{ij}](x_i-\mu_j')^2
$$
È una somma di **errori quadratici pesati**: k-means con assegnamenti soft. Ogni $\mu_j'$ compare solo nei termini con quel $j$, quindi si minimizza separatamente per ogni $j$. Derivata a zero:
$$
\frac{\partial}{\partial\mu_j'}=-2\sum_{i=1}^nE[z_{ij}](x_i-\mu_j')=0
\quad\Rightarrow\quad
\sum_iE[z_{ij}]x_i=\mu_j'\sum_iE[z_{ij}]
\quad\Rightarrow\quad
\boxed{\;\mu_j'=\frac{\sum_{i=1}^nE[z_{ij}]\,x_i}{\sum_{i=1}^nE[z_{ij}]}\;}
$$
È la media pesata del [[00a Prerequisiti Clustering#2. La media minimizza la somma dei quadrati|prerequisiti §2]].

> [!tip] Schema da ripetere all'orale
> 1. Scrivo la verosimiglianza dei dati completi con le $z_{ij}$ all'esponente.
> 2. Passo al log: diventa lineare nelle $z_{ij}$.
> 3. **E-step**: valore atteso → sostituisco $z_{ij}$ con $E[z_{ij}]$ (posterior via Bayes).
> 4. **M-step**: tolgo le costanti → minimi quadrati pesati → derivata a zero → media pesata.

---

## 6. GMM generale (non nelle slide)
Se si stimano anche pesi $\pi_j$ e covarianze $\Sigma_j$, con $\gamma_{ij}=E[z_{ij}]$ e $N_j=\sum_i\gamma_{ij}$:
$$
\gamma_{ij}=\frac{\pi_j\,\mathcal N(\mathbf x_i\mid\boldsymbol\mu_j,\Sigma_j)}{\sum_l\pi_l\,\mathcal N(\mathbf x_i\mid\boldsymbol\mu_l,\Sigma_l)},\qquad
\pi_j=\frac{N_j}{n},\quad
\boldsymbol\mu_j=\frac{1}{N_j}\sum_i\gamma_{ij}\mathbf x_i,\quad
\Sigma_j=\frac1{N_j}\sum_i\gamma_{ij}(\mathbf x_i-\boldsymbol\mu_j)(\mathbf x_i-\boldsymbol\mu_j)^T
$$
Stesso schema: ogni parametro è la sua stima ML ma con gli esempi pesati dalle responsabilità. Sono le formule di [[08 EM Algorithm]] (sezione "EM per mixture di Gaussiane").

> [!question] Autoverifica
> 1. Cos'è $Q(h';h)$? → la log-verosimiglianza dei dati completi sotto $h'$, mediata sulla distribuzione di $Z$ data dall'ipotesi attuale $h$ e dai dati osservati.
> 2. Perché si può sostituire $z_{ij}$ con $E[z_{ij}]$? → la log-verosimiglianza è lineare nelle $z_{ij}$, e il valore atteso è lineare.
> 3. Perché nell'esponente c'è $\sum_jz_{ij}(\dots)$? → con $z$ one-hot seleziona il termine della Gaussiana che ha generato l'esempio.
> 4. EM garantisce il massimo globale? → No, solo che la verosimiglianza non diminuisce; arriva a un massimo locale.
