---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/clustering
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Scegliere k: elbow e silhouette
Slide: [[21_clustering.pdf#page=16|16]]–[[21_clustering.pdf#page=21|21]] · Indice: [[00 Indice Clustering]] · Prima: [[04 EM formale e derivazione]] · Dopo: [[06 Clustering gerarchico]]

> [!abstract] In breve
> La SSE scende sempre quando $k$ aumenta (con $k=n$ vale 0), quindi non si può scegliere $k$ minimizzandola. **Metodo del gomito** (elbow): disegna la SSE in funzione di $k$ e prendi il punto dove la curva smette di scendere in fretta; può essere ambiguo. **Silhouette**: per ogni esempio confronta la distanza media dal proprio cluster ($a_i$) con quella dal cluster vicino più prossimo ($b_i$), $s_i=(b_i-a_i)/\max(a_i,b_i)$; si sceglie il $k$ con **silhouette media massima**.

---

## 1. Metodo del gomito: idea
([[21_clustering.pdf#page=16|slide 16]])

- Aumentare il numero di cluster permette di **modellare meglio** i dati.
- Bisogna però bilanciare **qualità** dei cluster e **quantità**.
- Si smette di aumentare $k$ quando il **vantaggio diventa limitato**.

Perché non basta minimizzare la SSE (non nelle slide): l'SSE ottimale **non aumenta mai** con $k$ (con un cluster in più posso sempre dividere un cluster esistente), e con $k=n$ ogni punto è il centro di sé stesso e SSE $=0$. Minimizzarla porterebbe sempre a $k=n$.

---

## 2. Metodo del gomito: procedura e problema
([[21_clustering.pdf#page=17|slide 17]]–[[21_clustering.pdf#page=18|18]])

1. Esegui l'algoritmo di clustering per valori crescenti di $k$.
2. Disegna una metrica di valutazione, ad esempio la **within-cluster SSE**, contro $k$.
3. Scegli $k$ vicino al **"gomito"**, dove aggiungere cluster dà solo un piccolo miglioramento in più.

La figura (SSE totale da circa 200 a $k=1$, poi 100, 80, 55 a $k=4$ e quasi piatta dopo) indica $k=4$ con la linea tratteggiata.

> [!warning] Problema
> Il gomito può essere **ambiguo**, con più punti candidati: nella figura sia $k=2$ (il salto da 200 a 100 è il più grande) sia $k=4$. È una scelta "a occhio", non un criterio preciso.

---

## 3. Esempio - elbow
(Non nelle slide.) $X=\{1,2,3,7,9\}$, SSE del miglior clustering per ogni $k$:

| $k$ | Cluster | SSE |
|---|---|---|
| 1 | $\{1,2,3,7,9\}$, media 4.4 | 47.2 |
| 2 | $\{1,2,3\},\{7,9\}$ | 4 |
| 3 | $\{1,2,3\},\{7\},\{9\}$ | 2 |
| 4 | $\{1,2\},\{3\},\{7\},\{9\}$ | 0.5 |
| 5 | tutti singoli | 0 |

Da 1 a 2 la SSE scende di 43.2, da 2 a 3 solo di 2: il gomito è netto a **$k=2$**.

Calcolo per $k=1$: $(1-4.4)^2+(2-4.4)^2+(3-4.4)^2+(7-4.4)^2+(9-4.4)^2=11.56+5.76+1.96+6.76+21.16=47.2$.

---

## 4. Silhouette: idea
([[21_clustering.pdf#page=19|slide 19]])

- Aumentare il numero di cluster rende ogni cluster più **omogeneo** (bene).
- Ma può rendere **cluster diversi più simili** tra loro (male: si spezza in due un gruppo naturale).
- Si usa una metrica che bilancia **similarità intra-cluster** e **dissimilarità inter-cluster**.

La SSE guarda solo la prima cosa; la silhouette guarda entrambe.

---

## 5. Il coefficiente di silhouette
([[21_clustering.pdf#page=20|slide 20]])

Per l'esempio $i$, che sta nel cluster $C$:
1. **Coesione**: dissimilarità media tra $i$ e gli esempi del suo cluster:
$$
a_i=d(i,C)=\frac{1}{|C|}\sum_{j\in C}d(i,j)
$$
2. **Separazione**: dissimilarità media tra $i$ e gli esempi di ogni altro cluster $C'\ne C$; si prende la minima (il cluster "vicino"):
$$
b_i=\min_{C'\ne C}d(i,C')
$$
3. **Coefficiente**:
$$
\boxed{\;s_i=\frac{b_i-a_i}{\max(a_i,b_i)}\in[-1,1]\;}
$$

Come leggerlo:
- $s_i\approx1$: $a_i\ll b_i$, l'esempio è ben dentro il suo cluster e lontano dagli altri;
- $s_i\approx0$: $a_i\approx b_i$, l'esempio è sul confine tra due cluster;
- $s_i<0$: $a_i>b_i$, l'esempio è più vicino in media a un altro cluster: probabilmente assegnato male.

> [!warning] Il denominatore di $a_i$
> La slide divide per $|C|$ sommando su tutti i $j\in C$, quindi **include $i$ stesso** (con $d(i,i)=0$). La definizione standard (Rousseeuw 1987, scikit-learn) esclude $i$ e divide per $|C|-1$, e pone $s_i=0$ se $i$ è da solo nel suo cluster. La differenza non è solo un dettaglio: con la formula della slide un cluster con un solo punto ha $a_i=0$ e quindi $s_i=1$, il massimo possibile. Questo **premia i cluster singoli** (vedi l'esempio sotto). All'orale conviene citare la versione standard e far notare il caso del singleton.

---

## 6. Esempio - silhouette
(Non nelle slide.) $X=\{1,2,3,7,9\}$, $d(i,j)=|x_i-x_j|$, definizione **standard** ($|C|-1$, singleton → 0).

**$k=2$: $\{1,2,3\},\{7,9\}$**

| $x_i$ | $a_i$ | $b_i$ | $s_i$ |
|---|---|---|---|
| 1 | $(1+2)/2=1.5$ | $(6+8)/2=7$ | $5.5/7=0.786$ |
| 2 | $(1+1)/2=1$ | $(5+7)/2=6$ | $5/6=0.833$ |
| 3 | $(2+1)/2=1.5$ | $(4+6)/2=5$ | $3.5/5=0.700$ |
| 7 | $2/1=2$ | $(6+5+4)/3=5$ | $3/5=0.600$ |
| 9 | $2/1=2$ | $(8+7+6)/3=7$ | $5/7=0.714$ |

Media: **0.727**.

**$k=3$: $\{1,2,3\},\{7\},\{9\}$**: per $1,2,3$ ora $b_i$ è la distanza dal singolo più vicino (7): $s=(6-1.5)/6=0.75$, $(5-1)/5=0.8$, $(4-1.5)/4=0.625$. I singoli 7 e 9 hanno $s=0$. Media: $(0.75+0.8+0.625)/5=$ **0.435**.

**$k=2$ sbagliato: $\{1,2\},\{3,7,9\}$**: il punto 3 ha $a=(4+6)/2=5$, $b=(2+1)/2=1.5$, $s=(1.5-5)/5=-0.7$: negativo, è nel cluster sbagliato. Media 0.361.

→ La silhouette sceglie **$k=2$** con la partizione giusta.

Con la formula **letterale della slide** invece: $k=2$ dà 0.841, ma $k=3$ dà **0.890** perché i singoli 7 e 9 ottengono $s=1$. Si sceglierebbe $k=3$: è il problema del riquadro sopra.

---

## 7. Silhouette media: procedura
([[21_clustering.pdf#page=21|slide 21]])

1. Esegui l'algoritmo di clustering per numeri crescenti di cluster.
2. Disegna la silhouette **media** (sugli esempi) per i diversi $k$.
3. Scegli il $k$ con silhouette media **massima**.

Nella figura il massimo (circa 0.41) è a $k=2$; a $k=1$ vale 0 (con un solo cluster $b_i$ non è definito). Rispetto al gomito dà un criterio **preciso** (un massimo) invece di una valutazione a occhio. Costo: servono tutte le distanze tra coppie, $O(n^2)$.

> [!question] Autoverifica
> 1. Perché non si sceglie $k$ minimizzando la SSE? → la SSE non aumenta mai con $k$ e vale 0 con $k=n$.
> 2. Cosa significa $s_i<0$? → l'esempio è in media più vicino a un altro cluster che al proprio.
> 3. Problema del metodo del gomito? → è ambiguo, possono esserci più gomiti.
> 4. Cosa misurano $a_i$ e $b_i$? → coesione (distanza media dal proprio cluster) e separazione (distanza media dal cluster più vicino).
