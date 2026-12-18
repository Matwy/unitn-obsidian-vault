---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 06 – Rappresentazione e descrizione delle regioni
Slide: [[05-images-3.pdf#page=76|slide 76]] → [[05-images-3.pdf#page=86|slide 86]] · [[00 Indice Images 3|↑ Indice]]

## Dall'immagine etichettata alle regioni ([[05-images-3.pdf#page=76|slide 76]])
- La segmentazione produce **immagini etichettate**: non è ancora una vera **rappresentazione di regione**.
- Bisogna **estrarre** ogni regione come **forma 2D**, rappresentarla in un **formato conveniente** e infine associarle **parametri** che ne descrivano la geometria.

## Rappresentazione: bounding box ([[05-images-3.pdf#page=77|slide 77]] → [[05-images-3.pdf#page=78|slide 78]])
1. Si **ritaglia** ogni regione $R_i$ con il **rettangolo di dimensione minima** che la contiene (*bounding box*).
2. L'area ritagliata si **binarizza**: 0 per lo sfondo, 1 per i pixel della regione:
$$
u(m,n)=\begin{cases}1&\text{se }(m,n)\in R_i\\0&\text{altrimenti}\end{cases}
$$
Il costo si può ridurre con tecniche di **codifica di immagini binarie** (viste più avanti nel corso).

## Rappresentazione: contorni ([[05-images-3.pdf#page=79|slide 79]] → [[05-images-3.pdf#page=80|slide 80]])
In alternativa una regione si rappresenta col suo **contorno**.
- I bordi si estraggono dall'immagine segmentata (o da ogni regione): **non è edge detection**, basta **seguire il bordo** della regione.
- I punti si rappresentano con gli stessi metodi visti per gli edge (**chain code**, poligonale, spline; vedi [[03 Rappresentazione e descrizione dei contorni]]).
- Ogni regione ha per definizione un contorno **chiuso**.
- Se ha dei **buchi** si hanno **contorni interni**, interpretati come aree da **sottrarre**.

| | Bounding box binarizzato | Contorno |
|---|---|---|
| Contiene | tutti i pixel della regione | solo il bordo |
| Dati | più grandi (comprimibili) | più compatti |
| Buchi | impliciti nella maschera | contorni interni (da sottrarre) |

## Feature delle regioni ([[05-images-3.pdf#page=81|slide 81]])
Dopo la segmentazione l'immagine è un insieme di **regioni**. A ognuna si associa un insieme di **feature** che sintetizza la **forma**, con lo scopo di definire un **insieme minimo** di parametri significativi per l'applicazione.
- Esempi: **concavità/convessità, allungamento, fattori di forma, presenza di buchi, regolarità del bordo, direzione**.
- Servono **espressioni matematiche** per calcolare valori numerici/booleani per ciascun parametro.

## Esempi di feature ([[05-images-3.pdf#page=82|slide 82]])
| Feature | Definizione |
|---|---|
| **Lunghezza del bordo** $P_i$ | numero di pixel sul bordo della regione (**buchi inclusi**) |
| **Area** $A_i$ | numero di pixel nella regione |
| **Numero di buchi** $NH_i$ | conteggio dei buchi |
| **Simmetrie** (verticale $S_v$, orizzontale $S_h$) | sì/no |
| **Centroide** $B_i=(B_x,B_y)$ | centro di massa |
| **Fattore di forma** $\alpha_i$ | $\alpha_i=\dfrac{R_{min}}{R_{max}}$ |

$$
B_x=\frac1A\sum_{i\in R_i}x_i\qquad B_y=\frac1A\sum_{i\in R_i}y_i
$$
$R_{min},R_{max}$ = **distanza minima e massima dal centroide** (al contorno). Un cerchio ha $\alpha=1$; più la forma è **allungata**, più $\alpha$ scende verso 0.

## Proiezioni ([[05-images-3.pdf#page=83|slide 83]])
Una forma 2D $R_i$ si associa a un insieme di **funzioni 1D** $g_{R_i}(s,\theta)$: le **proiezioni** di $R_i$ su un asse orientato di $\theta$.
- La proiezione è un semplice **istogramma**: $g_{R_i}(s_0,\theta)$ conta i pixel di $R_i$ che incrociano la **perpendicolare** all'asse in $s_0$.
- Rappresentazione **più semplice ma chiaramente incompleta**.

## Momenti ([[05-images-3.pdf#page=84|slide 84]])
I **momenti** forniscono parametri significativi e facili da calcolare. Momento di ordine $(p,q)$:
$$
m_{pq}=\sum_x\sum_y x^p\,y^q\,f(x,y),\quad p,q=0,1,2,\dots\qquad
f(x,y)=\begin{cases}1&(x,y)\in R_i\\0&\text{altrimenti}\end{cases}
$$
(nella slide l'esponente di $y$ appare come $x^q$ per un refuso: è $y^q$.)

| Parametro | Da momenti |
|---|---|
| **Area** | $m_{00}$ |
| **$B_x$** | $m_{10}/m_{00}$ |
| **$B_y$** | $m_{01}/m_{00}$ |

## Invarianza ([[05-images-3.pdf#page=85|slide 85]])
$m_{pq}$ dipende dalla **posizione** (traslazione), dalla **rotazione** e dalla **scala** della regione. È un **difetto** se si cerca un oggetto che corrisponda a un **template**: i momenti **non coincidono** se l'oggetto è in un'altra posizione, ruotato o scalato.

## Momenti invarianti ([[05-images-3.pdf#page=86|slide 86]])
| Invarianza | Definizione |
|---|---|
| **Traslazione** (momenti **centrali**) | $\mu_{pq}=\sum_x\sum_y(x-B_x)^p(y-B_y)^q f(x,y)$ |
| **Traslazione + scala** | $\eta_{pq}=\dfrac{\mu_{pq}}{(\mu_{00})^\gamma}$, con $\gamma=1+\dfrac{p+q}{2}$ |
| **Traslazione + scala + rotazione** | **momenti di Hu** (formule per i primi ordini) |

I primi tre di Hu secondo la slide:
$$
I_1=\eta_{20}+\eta_{02}\qquad
I_2=(\eta_{20}+\eta_{02})^2+4\eta_{11}^2\qquad
I_3=(\eta_{30}-3\eta_{12})^2+(3\eta_{12}-\eta_{03})^2
$$

> [!warning] Nota su $I_2$
> Nella letteratura (Hu) il secondo invariante è $I_2=(\eta_{20}-\eta_{02})^2+4\eta_{11}^2$, con il **segno meno**; la slide lo riporta con $+$. Per l'esame fa fede la slide, ma è bene sapere che l'originale ha il meno.

> [!example] Esempio (non nelle slide)
> Regione = rettangolo pieno $4\times2$ (8 pixel). $m_{00}=8$ → area. Con $x\in\{0,..,3\}$: $m_{10}=\sum x=2\cdot(0+1+2+3)=12$ → $B_x=12/8=1.5$.

## Autoverifica
> [!question]- Come si rappresenta una regione?
> Con il bounding box binarizzato ($u=1$ nella regione, 0 fuori) oppure col suo contorno chiuso (con contorni interni per i buchi, da sottrarre).

> [!question]- Elenca le feature di una regione e definisci il fattore di forma.
> Area, bordo, buchi, simmetrie, centroide, fattore di forma $\alpha=R_{min}/R_{max}$ (distanze min e max dal centroide). Anche proiezioni e momenti.

> [!question]- Cos'è un momento? Cosa si ricava da quelli di ordine basso?
> $m_{pq}=\sum x^py^qf(x,y)$ con $f$ indicatrice della regione. $m_{00}$ area, $m_{10}/m_{00}$ e $m_{01}/m_{00}$ coordinate del centroide.

> [!question]- Come si ottiene l'invarianza a traslazione, scala e rotazione?
> Traslazione: momenti centrali $\mu_{pq}$ (coordinate relative al centroide). Scala: $\eta_{pq}=\mu_{pq}/\mu_{00}^{1+(p+q)/2}$. Rotazione: combinazioni di Hu dei $\eta$ (es. $I_1=\eta_{20}+\eta_{02}$). Servono per confrontare con un template.
