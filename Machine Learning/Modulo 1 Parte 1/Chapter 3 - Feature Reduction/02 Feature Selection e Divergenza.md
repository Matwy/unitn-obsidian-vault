---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Feature Selection e misura di Divergenza
Slide: [[Machine Learning-Chapter-3.pdf#page=13|slide 13]] → [[Machine Learning-Chapter-3.pdf#page=21|slide 21]] · [[00 Indice Chapter 3|↑ Indice]]

## Formulazione del problema ([[Machine Learning-Chapter-3.pdf#page=13|slide 13]])
- $F=\{x_1,\dots,x_n\}$: insieme delle $n$ feature disponibili.
- $f_k$ e $f_{\underline k}$: la $k$-esima feature **selezionata** e **scartata** da $F$.
- Obiettivo: selezionare un sottoinsieme $F^*$ di $m<n$ feature tale che
$$
F^*=\arg\max_{F'\subset F,\;\operatorname{card}(F')=m} J(F')
$$
dove $J(\cdot)$ è una funzione che **misura la separabilità tra le classi** nello spazio definito dal sottoinsieme di feature considerato.

> Si legge: "tra tutti i sottoinsiemi $F'$ di $F$ con esattamente $m$ elementi, prendi quello che rende massima la separabilità $J$".

## I due ingredienti ([[Machine Learning-Chapter-3.pdf#page=14|slide 14]])
1. Una **misura di separabilità** $J(\cdot)$ → questo file e [[03 Bhattacharyya e Jeffries-Matusita]].
2. Una **strategia di ricerca** nello spazio delle soluzioni → [[04 Strategie di ricerca - SFS e SBS]].

## Misure di separabilità ([[Machine Learning-Chapter-3.pdf#page=15|slide 15]])
- La misura migliore dovrebbe essere **compatibile con il criterio di discriminazione** del classificatore che si userà.
- Misura banale: l'**accuratezza** ottenuta dal classificatore adottato (ma costosa: devi addestrare il classificatore per ogni sottoinsieme).
- Alternativa: una misura basata sulla **probabilità di errore del classificatore di Bayes**.

Misure tipiche usate in feature selection:
- **Divergence measure** (divergenza)
- **Bhattacharyya distance**
- **Jeffries-Matusita distance**

## Divergenza: l'idea ([[Machine Learning-Chapter-3.pdf#page=16|slide 16]])
Problema a due classi $\omega_i$ e $\omega_j$ con prior $P(\omega_i)$, $P(\omega_j)$ e densità condizionate $p(\mathbf{x}\mid\omega_i)$, $p(\mathbf{x}\mid\omega_j)$.

> [!important] Idea di fondo
> Misurare la separabilità tra due classi in un sottospazio di feature calcolando il **grado di sovrapposizione** tra le due densità.

![[02 Divergenza - sovrapposizione.svg]]
*① Il likelihood ratio confronta le altezze delle due curve punto per punto. ② L'integrando della divergenza è ≈0 dove le curve si sovrappongono e grande dove una classe domina: la sua area è $D_{ij}$. ③ Meno sovrapposizione → divergenza più grande (e non satura).*

**Likelihood ratio** (rapporto di verosimiglianza):
$$
L_{ij}(\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_i)}{p(\mathbf{x}\mid\omega_j)}
$$
Nel grafico della slide: in un punto $\mathbf{x}^*$ si confrontano le altezze delle due curve. Dove una classe domina, $L_{ij}\gg1$ o $\ll1$; dove le curve si incrociano, $L_{ij}=1$ (massima ambiguità).

## Definizione ([[Machine Learning-Chapter-3.pdf#page=17|slide 17]])
Log-likelihood ratio:
$$
L'_{ij}(\mathbf{x})=\ln[L_{ij}(\mathbf{x})]=\ln[p(\mathbf{x}\mid\omega_i)]-\ln[p(\mathbf{x}\mid\omega_j)]
$$
**Divergenza** tra le distribuzioni delle due classi (con $\mathbf{x}\in F'$, cioè calcolata nel sottospazio delle feature scelte):
$$
D_{ij}(F')=E\{L'_{ij}(\mathbf{x})\}+E\{L'_{ji}(\mathbf{x})\}
$$
Il primo valore atteso è calcolato rispetto a $p(\mathbf{x}\mid\omega_i)$, il secondo rispetto a $p(\mathbf{x}\mid\omega_j)$. Si verifica facilmente che:
$$
D_{ij}(F')=\int_{\mathbf{x}}\Big[p(\mathbf{x}\mid\omega_i)-p(\mathbf{x}\mid\omega_j)\Big]\ln\left[\frac{p(\mathbf{x}\mid\omega_i)}{p(\mathbf{x}\mid\omega_j)}\right]d\mathbf{x}
$$

> [!example] Da dove viene l'integrale
> $E_i\{L'_{ij}\}=\int p(\mathbf{x}\mid\omega_i)\ln\frac{p_i}{p_j}\,d\mathbf{x}$ e $E_j\{L'_{ji}\}=\int p(\mathbf{x}\mid\omega_j)\ln\frac{p_j}{p_i}\,d\mathbf{x}=-\int p(\mathbf{x}\mid\omega_j)\ln\frac{p_i}{p_j}\,d\mathbf{x}$.
> Sommando: $\int(p_i-p_j)\ln\frac{p_i}{p_j}\,d\mathbf{x}$. L'integrando è **sempre ≥ 0**: dove $p_i>p_j$ il log è positivo e la differenza pure; dove $p_i<p_j$ sono entrambi negativi. Per questo $D_{ij}\ge0$.
> (È la somma delle due divergenze di Kullback-Leibler $KL(p_i\|p_j)+KL(p_j\|p_i)$: una versione **simmetrica** della KL.)

## Caso Gaussiano ([[Machine Learning-Chapter-3.pdf#page=18|slide 18]])
Se le distribuzioni delle classi sono **Gaussiane** $\mathcal{N}(\mathbf{m}_i,\Sigma_i)$ e $\mathcal{N}(\mathbf{m}_j,\Sigma_j)$:
$$
D_{ij}(F')=\frac12\operatorname{Tr}\Big\{(\Sigma_i-\Sigma_j)(\Sigma_j^{-1}-\Sigma_i^{-1})\Big\}+\frac12\operatorname{Tr}\Big\{(\Sigma_i^{-1}+\Sigma_j^{-1})(\mathbf{m}_i-\mathbf{m}_j)(\mathbf{m}_i-\mathbf{m}_j)^t\Big\}
$$
$\operatorname{Tr}\{\cdot\}$ è la **traccia** ([[00a Prerequisiti Chapter 3#3.1 Traccia|prerequisiti]]).

> [!note] Sulla forma della formula
> Le slide scrivono $\frac12\operatorname{Tr}\{(\Sigma_i-\Sigma_j)(\Sigma_i^{-1}-\Sigma_j^{-1})\}+\frac12\operatorname{Tr}\{(\Sigma_i^{-1}-\Sigma_j^{-1})(\mathbf{m}_i-\mathbf{m}_j)(\mathbf{m}_i-\mathbf{m}_j)^t\}$. La forma standard (Kullback) ha i segni come sopra: **primo termine** $(\Sigma_i-\Sigma_j)(\Sigma_j^{-1}-\Sigma_i^{-1})$, **secondo termine** con la **somma** delle inverse. Si vede dal caso 1-D qui sotto: con la versione a differenze, due Gaussiane con stessa varianza e medie diverse avrebbero $D=0$, il che è assurdo. All'orale porta la forma corretta e sappi spiegare il perché.

> [!example] Caso 1-D (fallo a mano)
> $\sigma_i=\sigma_j=\sigma$, medie $m_i\ne m_j$. Primo termine: $\Sigma_i-\Sigma_j=0$ → 0. Secondo: $\frac12\left(\frac1{\sigma^2}+\frac1{\sigma^2}\right)(m_i-m_j)^2=\frac{(m_i-m_j)^2}{\sigma^2}$.
> Con $m_i-m_j=2$, $\sigma=1$: $D=4$. Con $\sigma=2$: $D=1$. **Stessa distanza tra le medie, ma classi più larghe → più sovrapposizione → divergenza più bassa.** È esattamente l'intuizione della "distanza misurata in unità di σ".

**Lettura dei due termini**:
- il **primo** misura la differenza di **forma/dispersione** (covarianze diverse): è zero se $\Sigma_i=\Sigma_j$;
- il **secondo** misura la distanza tra le **medie**, pesata dalle covarianze (una distanza di Mahalanobis).

## Proprietà ([[Machine Learning-Chapter-3.pdf#page=19|slide 19]])
1. $\omega_i=\omega_j\;\Rightarrow\;D_{ij}=0$ (stessa distribuzione, nessuna separabilità).
2. $\omega_i\ne\omega_j\;\Rightarrow\;D_{ij}>0$.
3. **Simmetria**: $D_{ij}=D_{ji}$.
4. **Monotonia**: aggiungere una feature **non può diminuire** la divergenza:
$$D_{ij}(f_1,\dots,f_k)\le D_{ij}(f_1,\dots,f_k,f_{k+1})$$
5. Se le feature sono **indipendenti**, la divergenza è **additiva**:
$$D_{ij}(f_1,\dots,f_k)=\sum_{q=1}^k D_{ij}(f_q)$$

> [!important]
> **Più grande è la divergenza, migliore è la separabilità** tra le classi.

> [!tip] Attenzione alla proprietà 4
> La monotonia dice che *con le pdf vere* più feature non fanno mai male, coerentemente con la curva $N=\infty$ dell'Hughes effect. Il problema pratico resta che le pdf vanno **stimate** da pochi dati.

## Svantaggio: non satura ([[Machine Learning-Chapter-3.pdf#page=20|slide 20]])
Un difetto della divergenza è il suo **comportamento non saturante** al crescere della distanza tra le classi:
- la **probabilità di corretta classificazione** cresce con la distanza tra le classi ma **satura a 1** (la pendenza dipende dalla matrice di covarianza);
- la **divergenza** invece **continua a crescere** indefinitamente.

![[image.png]]
**Perché è un problema**: se ho una coppia di classi già perfettamente separate (accuratezza ≈ 1) e continuo ad allontanarle, la divergenza continua a salire pur non portando alcun beneficio reale. In un problema multiclasse una coppia di classi "facilissima" può **dominare** la media e nascondere coppie difficili. La soluzione è la [[03 Bhattacharyya e Jeffries-Matusita#Jeffries-Matusita distance (slide 27)|distanza di Jeffries-Matusita]].

## Caso multiclasse ([[Machine Learning-Chapter-3.pdf#page=21|slide 21]])
Quanto visto vale per problemi **binari**. Con $C$ classi si parte calcolando la divergenza binaria per **ogni coppia** di classi.

### La matrice delle divergenze (lavagna)
Le divergenze tra le coppie si organizzano in una matrice $C\times C$: la cella $(i,j)$ contiene la divergenza $D_{ij}$ tra la classe della riga $\omega_i$ e quella della colonna $\omega_j$.
$$
\mathbf{D}=\begin{array}{c|cccc}
 & \omega_1 & \omega_2 & \cdots & \omega_C\\\hline
\omega_1 & 0 & D_{12} & \cdots & D_{1C}\\
\omega_2 & D_{21} & 0 & \cdots & D_{2C}\\
\vdots & \vdots & & \ddots & \vdots\\
\omega_C & D_{C1} & D_{C2} & \cdots & 0
\end{array}
$$
- **Diagonale a 0**: una classe confrontata con sé stessa ha la stessa distribuzione, quindi $D_{ii}=0$ (proprietà 1).
- **Simmetrica**: $D_{ij}=D_{ji}$ (proprietà 3), quindi il triangolo sotto la diagonale è una copia di quello sopra.
- Basta quindi il **triangolo superiore** ($j>i$): sono $\frac{C(C-1)}{2}$ coppie distinte. È questo il significato di $\sum_{j>i}$ e di $i<j$ nelle formule qui sotto.

La matrice si riassume in un solo numero $J(F')$ da usare nella feature selection. Ci sono due modi per farlo.

**Media** delle celle del triangolo superiore, pesata dai prior:
$$
D_{ave}(F')=\sum_{i=1}^{C}\sum_{j>i}^{C}P(\omega_i)\,P(\omega_j)\,D_{ij}(F')
$$

**Caso peggiore**: la cella fuori diagonale **più piccola**, cioè la coppia di classi più difficile da separare:
$$
D_{\min}(F')=\min_{1\le i\le C,\;i<j}\{D_{ij}(F')\}
$$

> [!example] Esempio con 3 classi (prior uguali, $P=\frac13$)
> $$\mathbf{D}=\begin{array}{c|ccc} & \omega_1 & \omega_2 & \omega_3\\\hline \omega_1 & 0 & 2 & 40\\ \omega_2 & 2 & 0 & 5\\ \omega_3 & 40 & 5 & 0\end{array}$$
> - $D_{ave}=\frac19(2+40+5)\approx5.2$: sembra una buona separabilità...
> - $D_{\min}=2$: ...ma $\omega_1$ e $\omega_2$ si confondono parecchio.
>
> La coppia $(\omega_1,\omega_3)$, già separatissima, "gonfia" la media perché la divergenza **non satura**. È proprio il difetto visto sopra.

> [!tip] Quale usare
> $D_{ave}$ è "ottimista": soffre del problema di saturazione (una coppia facilissima alza la media). $D_{\min}$ è "pessimista": ottimizza la coppia più difficile, che è quella che genera più errori. Con misure saturanti (JM) la media diventa più affidabile.

## Autoverifica
> [!question]- Scrivi il problema di feature selection in forma matematica.
> $F^*=\arg\max_{F'\subset F,\,\operatorname{card}(F')=m}J(F')$: il sottoinsieme di $m$ feature con separabilità massima.

> [!question]- Quali sono i due ingredienti della feature selection?
> Una misura di separabilità $J$ e una strategia di ricerca.

> [!question]- Definisci la divergenza e spiega l'idea.
> $D_{ij}=E_i\{\ln L_{ij}\}+E_j\{\ln L_{ji}\}=\int(p_i-p_j)\ln(p_i/p_j)\,d\mathbf{x}$; misura il grado di sovrapposizione tra le due densità: più le classi sono separate, più il log-likelihood ratio è grande in modulo.

> [!question]- Divergenza per classi Gaussiane: cosa misurano i due termini?
> Primo termine (tracce delle covarianze): differenza di forma/dispersione. Secondo termine: distanza tra le medie pesata dalle inverse delle covarianze.

> [!question]- Proprietà della divergenza?
> Nulla per classi uguali, positiva altrimenti, simmetrica, monotona nel numero di feature, additiva per feature indipendenti. Difetto: non satura.

> [!question]- Come si estende al caso multiclasse?
> Si costruisce la matrice $C\times C$ delle divergenze tra coppie (diagonale nulla, simmetrica, basta il triangolo superiore) e la si riassume con la media pesata dai prior ($D_{ave}$) oppure con il minimo fuori diagonale ($D_{\min}$, caso peggiore).
