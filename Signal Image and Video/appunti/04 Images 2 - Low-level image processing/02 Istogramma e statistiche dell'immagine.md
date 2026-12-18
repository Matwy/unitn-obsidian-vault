---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Istogramma e statistiche dell'immagine
Slide: [[04-images-2.pdf#page=12|slide 12]] → [[04-images-2.pdf#page=17|slide 17]] · [[00 Indice Images 2|↑ Indice]]

## Manipolazione dell'istogramma: introduzione ([[04-images-2.pdf#page=12|slide 12]])
Insieme di operazioni semplici che modificano l'immagine **in base al suo istogramma**.
- Sono **operazioni puntuali** (*pointwise*): agiscono su **singoli pixel**, cambiandone il valore secondo una funzione data $i_{out}=T(i_{in})$.
- Sono tipicamente trasformazioni **non lineari** → si studiano tramite la **relazione ingresso-uscita** (la curva $T$), non con PSF e risposta in frequenza.

Prima serve definire l'istogramma e, più in generale, le **statistiche** dell'immagine.

## Istogramma di un'immagine ([[04-images-2.pdf#page=13|slide 13]])
L'**istogramma** $h(p)$ è la **frequenza di occorrenza** dei valori di intensità dei pixel.
- Immagine quantizzata a $b$ bpp → $2^b$ livelli → istogramma con **$2^b$ bin** (es. 8 bpp → 256 bin).
- Il bin $p$-esimo = numero di pixel che valgono $p$, **normalizzato** per la dimensione dell'immagine $N\cdot M$:
$$
h(p)=\frac{\displaystyle\sum_{x=1}^{N}\sum_{y=1}^{M}\begin{cases}1 & i(x,y)=p\\ 0 & \text{altrimenti}\end{cases}}{N\cdot M}
$$
- Poiché i bin sono **pochi** rispetto al numero di pixel (256 contro milioni), l'istogramma approssima molto bene la **PDF** (densità di probabilità) dei livelli di grigio. Per costruzione $\sum_p h(p)=1$.

> [!warning] Immagini a colori
> Di solito si calcolano tre istogrammi **separati** R, G, B. Danno però un'**informazione incompleta** sui colori reali: perdono la correlazione tra i canali (due immagini con colori molto diversi possono avere gli stessi tre istogrammi marginali).

> [!info] Cosa l'istogramma NON dice
> Non contiene alcuna informazione **spaziale**: rimescolando i pixel a caso l'istogramma resta identico. Per questo è adatto a operazioni puntuali, non a descrivere la struttura dell'immagine.

## Leggere un istogramma ([[04-images-2.pdf#page=14|slide 14]] → [[04-images-2.pdf#page=16|slide 16]])
L'istogramma dà un'idea immediata di alcune **caratteristiche/difetti** dell'immagine:

| Forma dell'istogramma | Difetto |
|---|---|
| concentrato a **sinistra** (toni scuri) | **sottoesposta** (*under-exposed*) |
| concentrato a **destra** (toni chiari) | **sovraesposta** (*over-exposed*) |
| stretto, concentrato **al centro** | **basso contrasto** (*low-contrast*): usa pochi livelli della dinamica |

- **Modi** dell'istogramma: i **picchi** (o componenti pseudo-gaussiane).
- Istogramma **bimodale**: spesso indica un'immagine con **sfondo e primo piano ben separati** (due popolazioni di livelli) → base per la segmentazione con soglia (vedi thresholding in [[03 Operatori sull'istogramma ed equalizzazione]]).
- Slide 16: esempio di istogrammi R, G, B e della luminanza Y della stessa immagine.

## Misure statistiche derivate dall'istogramma ([[04-images-2.pdf#page=17|slide 17]])
**Istogramma cumulativo** (funzione di distribuzione, l'equivalente discreto della CDF):
$$
C_h(\alpha)=\Pr\{i<\alpha\}=\sum_{i=0}^{\alpha}h(i)
$$
È monotono non decrescente, va da $\approx0$ a $1$.

**Media** (valore atteso):
$$
\mu=\frac{1}{N\cdot M}\sum_{x=1}^{N}\sum_{y=1}^{M}i(x,y)=\sum_{i=0}^{2^b-1}i\cdot h(i)
$$

**Varianza**:
$$
\sigma^2=\frac{1}{N\cdot M}\sum_{x=1}^{N}\sum_{y=1}^{M}\big(i(x,y)-\mu\big)^2=\sum_{i=0}^{2^b-1}(i-\mu)^2\cdot h(i)
$$

> [!tip] Perché la doppia forma conviene
> La forma a sinistra somma su **tutti i pixel** ($N\cdot M$ termini, milioni); quella a destra somma sui **livelli** ($2^b$ termini, es. 256). Una volta calcolato l'istogramma, media e varianza costano pochissimo.
> Interpretazione: $\mu$ ≈ **luminosità** media, $\sigma$ ≈ **contrasto** globale.

## Autoverifica
> [!question]- Definisci l'istogramma di un'immagine. Perché approssima bene la PDF?
> $h(p)$ = numero di pixel con valore $p$ diviso $N\cdot M$; ha $2^b$ bin. I bin sono pochi rispetto ai pixel, quindi ogni bin è stimato con moltissimi campioni.

> [!question]- Come riconosci dall'istogramma un'immagine sottoesposta, sovraesposta, poco contrastata?
> Istogramma spostato a sinistra, spostato a destra, stretto al centro. Un istogramma bimodale indica sfondo e oggetto ben separati.

> [!question]- Limiti dell'istogramma per le immagini a colori?
> Gli istogrammi separati R, G, B non descrivono la distribuzione congiunta dei colori; inoltre nessun istogramma contiene informazione spaziale.

> [!question]- Scrivi istogramma cumulativo, media e varianza.
> $C_h(\alpha)=\sum_{i\le\alpha}h(i)$; $\mu=\sum_i i\,h(i)$; $\sigma^2=\sum_i(i-\mu)^2h(i)$ (equivalenti alle somme sui pixel divise per $N\cdot M$).
