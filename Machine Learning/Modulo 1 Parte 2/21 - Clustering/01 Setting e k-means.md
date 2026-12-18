---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Setting e k-means
Slide: [[21_clustering.pdf#page=2|2]]–[[21_clustering.pdf#page=3|3]], [[21_clustering.pdf#page=5|5]] · Indice: [[00 Indice Clustering]] · Dopo: [[02 Misure di dissimilarità]]

> [!abstract] In breve
> Etichettare costa, e a volte non sappiamo nemmeno come farlo: si raggruppano allora gli esempi in **cluster**. **k-means** fissa $k$, rappresenta ogni cluster con la sua **media** $\boldsymbol\mu_i$ e alterna (a) assegnamento di ogni esempio alla media più vicina e (b) ricalcolo delle medie, finché le medie non cambiano più. La qualità di un clustering si misura con la **somma degli errori quadratici** (SSE): ognuno dei due passi la fa scendere (o la lascia uguale), quindi l'algoritmo **converge**, ma solo a un **minimo locale**.

---

## 1. Il setting non supervisionato
([[21_clustering.pdf#page=2|slide 2]])

- L'apprendimento supervisionato richiede **esempi etichettati**.
- Etichettare può essere **molto costoso** (un esperto che annota immagini mediche, testi, ...).
- A volte **non sappiamo nemmeno come etichettare** (quali sono i "tipi" di clienti di un negozio?).
- Le tecniche **non supervisionate** raggruppano gli esempi in **cluster**: esempi simili nello stesso gruppo, esempi diversi in gruppi diversi.

Le scelte da fare (dalla triennale, [[12 Clustering#2. I problemi (issues) del clustering|12 Clustering §2]]): come **rappresentare** gli esempi, quale **misura di similarità** usare (nota 02), clustering **piatto o gerarchico** (nota 06), **quanti cluster** (nota 05).

---

## 2. L'algoritmo k-means
([[21_clustering.pdf#page=3|slide 3]])

**Setting**: si assume che gli esempi vadano divisi in $k$ cluster (con $k$ **dato**); il cluster $i$ è rappresentato dalla sua **media** $\boldsymbol\mu_i$ (il **centroide**).

**Algoritmo**:
1. Inizializza le medie $\boldsymbol\mu_1,\dots,\boldsymbol\mu_k$.
2. Ripeti finché nessuna media cambia:
   - (a) **assegna** ogni esempio al cluster con la media più vicina: $c(\mathbf x)=\arg\min_i\lVert\mathbf x-\boldsymbol\mu_i\rVert$;
   - (b) **aggiorna** ogni media come media degli esempi assegnati: $\boldsymbol\mu_i=\frac1{n_i}\sum_{\mathbf x\in D_i}\mathbf x$.

```
kmeans(X, k):
    scegli mu_1..mu_k (es. k esempi a caso)
    repeat
        for x in X: c(x) = argmin_i ||x - mu_i||
        for i in 1..k: mu_i = media degli x con c(x) = i
    until nessuna mu_i cambia
    return mu, c
```

Dettagli pratici (non nelle slide):
- **Inizializzazione**: tipicamente $k$ esempi scelti a caso. Una variante migliore è **k-means++**: il primo centro è casuale, ogni centro successivo è scelto con probabilità proporzionale al quadrato della distanza dal centro più vicino già scelto, così i centri partono sparpagliati.
- **Cluster vuoto**: se un cluster resta senza punti, la sua media non è definita; di solito lo si reinizializza (es. sul punto più lontano dal suo centro).
- **Costo**: ogni iterazione è $O(nkd)$ ($n$ esempi, $k$ cluster, $d$ dimensioni).
- Si fanno **più avvii** con inizializzazioni diverse e si tiene quello con SSE minore.

---

## 3. Il criterio: somma degli errori quadratici (SSE)
([[21_clustering.pdf#page=5|slide 5]])

Sia $n_i$ il numero di esempi nel cluster $D_i$ e $\boldsymbol\mu_i=\frac1{n_i}\sum_{\mathbf x\in D_i}\mathbf x$ la sua media. La **sum-of-squared errors** è
$$
\boxed{\;E=\sum_{i=1}^k\sum_{\mathbf x\in D_i}\lVert\mathbf x-\boldsymbol\mu_i\rVert^2\;}
$$
Misura l'errore quadratico che si commette **rappresentando ogni esempio con la media del suo cluster** (come in una compressione: invece di $\mathbf x$ salvo solo l'indice del cluster). Più è bassa, più i cluster sono compatti. Si chiama anche **within-cluster sum of squares** (WCSS) o *inertia* in scikit-learn.

### Perché k-means converge (non nelle slide)
Vedo $E$ come funzione di due cose: l'assegnamento $c$ e le medie $\boldsymbol\mu$. k-means fa **discesa a coordinate**:
- **passo (a)**, medie fisse: assegnare ogni $\mathbf x$ al centro più vicino minimizza il suo termine $\lVert\mathbf x-\boldsymbol\mu_{c(\mathbf x)}\rVert^2$ → $E$ non sale;
- **passo (b)**, assegnamento fisso: per ogni cluster la media è il punto che minimizza la somma dei quadrati ([[00a Prerequisiti Clustering#2. La media minimizza la somma dei quadrati|prerequisiti §2]]) → $E$ non sale.

$E\ge0$ non aumenta mai e gli assegnamenti possibili sono un numero **finito** ($k^n$): l'algoritmo si ferma in un numero finito di passi. Ma si ferma in un **minimo locale** che dipende dall'inizializzazione: trovare il minimo globale di $E$ è NP-hard.

> [!warning] Limiti di k-means
> - $k$ va fissato a priori (nota 05).
> - Con la distanza euclidea trova cluster **sferici** e di dimensione simile; fallisce con cluster allungati o non convessi (es. due mezzelune). Vedi i limiti in [[12 Clustering#4. I problemi di K-Means|triennale]].
> - Assegnamento **hard**: un punto a metà strada appartiene comunque a un solo cluster. Il GMM (nota 03) lo rende soft.
> - Sensibile agli **outlier**: la media si sposta verso di loro.

---

## 4. Esempio completo
(Non nelle slide.) $X=\{1,2,3,7,9\}$, $k=2$, medie iniziali $\mu_1=2$, $\mu_2=3$ (scelte male di proposito: due centri vicini).

**Iterazione 1**
- (a) Distanze: $1\to\mu_1$ ($1$ contro $2$); $2\to\mu_1$ ($0$ contro $1$); $3\to\mu_2$ ($1$ contro $0$); $7\to\mu_2$; $9\to\mu_2$. Cluster: $D_1=\{1,2\}$, $D_2=\{3,7,9\}$.
- (b) $\mu_1=1.5$, $\mu_2=19/3\approx6.33$.
- SSE: $0.25+0.25+(3.33^2+0.67^2+2.67^2)=0.5+18.67=19.17$.

**Iterazione 2**
- (a) Il punto 3: $|3-1.5|=1.5$ contro $|3-6.33|=3.33$ → passa al cluster 1. Cluster: $D_1=\{1,2,3\}$, $D_2=\{7,9\}$.
- (b) $\mu_1=2$, $\mu_2=8$.
- SSE: $(1+0+1)+(1+1)=4$.

**Iterazione 3**: gli assegnamenti non cambiano, le medie neanche → **stop**. Risultato $\mu=(2,8)$, SSE $=4$.

> [!example] Un minimo locale
> Con medie iniziali $\mu_1=1$, $\mu_2=8$ si arriva allo stesso risultato in un passo. Ma con $X=\{0,2,10,12\}$ e medie iniziali $1$ e $11$ si ottiene $\{0,2\},\{10,12\}$ (SSE $=4$); partendo invece da $\mu_1=6$ e $\mu_2=100$ tutti i punti vanno al primo cluster, il secondo resta **vuoto** e la soluzione è pessima (SSE $=104$). Da qui l'importanza dell'inizializzazione.

> [!question] Autoverifica
> 1. Cosa minimizza k-means? → la SSE, $\sum_i\sum_{\mathbf x\in D_i}\lVert\mathbf x-\boldsymbol\mu_i\rVert^2$.
> 2. Perché il passo di aggiornamento usa proprio la media? → è il punto che minimizza la somma dei quadrati delle distanze dagli esempi del cluster.
> 3. k-means trova sempre la soluzione ottima? → No: converge in un numero finito di passi, ma a un minimo locale che dipende dall'inizializzazione.
> 4. Se uso la distanza Manhattan nel passo (a), la media resta il centro giusto? → No: per la somma delle distanze $|x-c|$ il punto ottimo è la **mediana** (k-medians).
