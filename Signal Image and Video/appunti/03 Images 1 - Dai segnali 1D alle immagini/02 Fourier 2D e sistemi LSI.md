---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Trasformata di Fourier 2D e sistemi LSI
Slide: [[03-images-1.pdf#page=11|slide 11]] → [[03-images-1.pdf#page=16|slide 16]] · [[00 Indice Images 1|↑ Indice]]

> [!tip] Ripasso 1D
> $X(f)=\int x(t)e^{-j2\pi ft}dt$; un sistema LTI risponde con $y=x*h$. Vedi [[03 Frequenza e trasformata di Fourier]] e [[02 Sistemi LTI, risposta all'impulso e convoluzione]].

## Trasformata di Fourier 2D ([[03-images-1.pdf#page=11|slide 11]])
La FT si estende **direttamente** al dominio 2D: si integra su entrambe le coordinate e compaiono **due frequenze**, $f_x$ (orizzontale) e $f_y$ (verticale).

**FT 2D diretta**
$$
I(f_x,f_y)=\int_{-\infty}^{+\infty}\!\int_{-\infty}^{+\infty} i(x,y)\,e^{-j2\pi(f_x x+f_y y)}\,dx\,dy
$$

**FT 2D inversa**
$$
i(x,y)=\int_{-\infty}^{+\infty}\!\int_{-\infty}^{+\infty} I(f_x,f_y)\,e^{\,j2\pi(f_x x+f_y y)}\,df_x\,df_y
$$

- $f_x, f_y$: **frequenze spaziali** (cicli per unità di lunghezza, o per pixel dopo il campionamento)
- **NB** (slide 11): stiamo implicitamente dicendo che un segnale 2D è una **combinazione di componenti in frequenza orizzontali ($f_x$) e verticali ($f_y$)**.

> [!info] Interpretazione delle funzioni base (non nelle slide)
> $e^{j2\pi(f_x x+f_y y)}$ è un'**onda piana**: un "ondulato" di righe parallele.
> - $f_y=0$ → strisce **verticali** che variano lungo $x$;
> - $f_x=0$ → strisce **orizzontali** che variano lungo $y$;
> - entrambe $\neq0$ → strisce **oblique**, con direzione perpendicolare al vettore $(f_x,f_y)$ e periodo $1/\sqrt{f_x^2+f_y^2}$.
>
> Inoltre $e^{-j2\pi(f_x x+f_y y)}=e^{-j2\pi f_x x}\,e^{-j2\pi f_y y}$: la FT 2D si può calcolare come **FT 1D sulle righe seguita da FT 1D sulle colonne**.

## Spettro di un'immagine ([[03-images-1.pdf#page=12|slide 12]])
Confrontando immagine e modulo del suo spettro (con la frequenza zero al centro):
- l'energia è concentrata **vicino all'origine** → lo spettro 2D rende evidente la **natura passa-basso** delle immagini;
- è una caratteristica **molto comune nelle immagini naturali**, legata a concetti come **smoothness** (regolarità), **correlazione** tra pixel vicini, **variazione lenta**.

> [!example] Intuizione
> In una foto la maggior parte dell'area è fatta di zone uniformi o sfumate (cielo, muri, pelle): basse frequenze. Le alte frequenze stanno solo nei **bordi** e nelle **texture fini**, che occupano poca area. Questo è il motivo per cui la compressione (es. JPEG) funziona.

## Sistemi 2D (filtri) e proprietà LSI ([[03-images-1.pdf#page=13|slide 13]])
Per elaborare segnali m-D servono **sistemi m-D**. In 2D:
$$
f\big(i(x,y)\big)=\hat{i}(x,y)
$$

Linearità e invarianza rispetto al dominio restano fondamentali. Un sistema 2D è **LSI** (*Linear, Space-Invariant*) se soddisfa:

**Sovrapposizione** (linearità): se $f(i)=\hat i$ e $f(j)=\hat j$, allora
$$
f\big(\alpha\, i(x,y)+\beta\, j(x,y)\big)=\alpha\,\hat i(x,y)+\beta\,\hat j(x,y)\qquad\forall\alpha,\beta
$$

**Invarianza alla traslazione** (*shift invariance*):
$$
f\big(i(x-x_0,\,y-y_0)\big)=\hat i(x-x_0,\,y-y_0)
$$

> [!info] LTI → LSI
> È la stessa definizione dei sistemi LTI, con la **traslazione nello spazio** al posto del ritardo nel tempo: spostare l'immagine in ingresso sposta l'uscita della stessa quantità, senza cambiarla.

## Risposta dei sistemi LSI: convoluzione 2D e PSF ([[03-images-1.pdf#page=14|slide 14]])
Come un sistema LTI 1D restituisce la convoluzione tra ingresso e risposta all'impulso, un sistema m-D risponde con una **convoluzione m-D**. In 2D (dimostrazione analoga al caso 1D, saltata):
$$
\hat i(x,y)=\int_{-\infty}^{+\infty}\!\int_{-\infty}^{+\infty} i(\xi,\eta)\,h(x-\xi,\,y-\eta)\,d\xi\,d\eta = i(x,y)*h(x,y)
$$

- $h(x,y)$ = **risposta all'impulso 2D**: come il sistema reagisce a un impulso 2D in ingresso.
- Un impulso 2D si può pensare come un **punto** nello spazio, e il sistema tipicamente "**allarga**" quel punto → la risposta all'impulso 2D prende il nome di **Point Spread Function (PSF)**.

> [!info] Nel dominio della frequenza (non nelle slide, ma vale come in 1D)
> $\hat I(f_x,f_y)=I(f_x,f_y)\cdot H(f_x,f_y)$: convoluzione nello spazio ⇔ prodotto in frequenza.

## PSF: esempio ([[03-images-1.pdf#page=15|slide 15]])
- Un impulso nello spazio si può vedere come un **punto bianco su sfondo nero** (nero = assenza di segnale).
- La PSF è l'**uscita 2D** quando in ingresso c'è un impulso; la sua forma dipende dalle caratteristiche del sistema.
- Esempio in slide: una **PSF passa-basso** trasforma il punto in una **macchia sfumata** (*blob*); guardandone la scan line 1D, l'impulso diventa una "campana".

> [!example] Esempi concreti
> Una lente fuori fuoco ha una PSF a disco; il mosso ha una PSF a segmento; un obiettivo reale non è mai perfetto e ha sempre una PSF un po' allargata → **sfocatura** (*blur*) = filtraggio passa-basso.

## Convoluzione 2D: come funziona ([[03-images-1.pdf#page=16|slide 16]])
Immagine di ingresso $*$ risposta del filtro (PSF) = immagine di uscita. Graficamente: **ogni punto** dell'immagine di ingresso viene sostituito da una copia della PSF scalata per la sua intensità, e tutte le copie si **sommano**. Con una PSF passa-basso il risultato è l'immagine **sfocata**.

## Autoverifica
> [!question]- Scrivi la FT 2D diretta e inversa. Cosa rappresentano $f_x$ e $f_y$?
> $I(f_x,f_y)=\iint i(x,y)e^{-j2\pi(f_xx+f_yy)}dx\,dy$, inversa con segno $+$ integrando in $df_x\,df_y$. Sono le frequenze spaziali orizzontale e verticale: l'immagine è una combinazione di componenti in queste due direzioni.

> [!question]- Perché si dice che le immagini naturali sono passa-basso?
> Lo spettro 2D ha l'energia concentrata attorno all'origine: le immagini sono per lo più regolari, con pixel vicini correlati e variazioni lente; le alte frequenze stanno solo nei bordi/dettagli.

> [!question]- Definisci un sistema LSI.
> Lineare (sovrapposizione: $f(\alpha i+\beta j)=\alpha\hat i+\beta\hat j$) e invariante alla traslazione spaziale ($f(i(x-x_0,y-y_0))=\hat i(x-x_0,y-y_0)$).

> [!question]- Cos'è la PSF e perché si chiama così?
> È la risposta all'impulso 2D di un sistema LSI. L'impulso 2D è un punto, e il sistema lo "spalma" (spread) in una macchia: da qui Point Spread Function. L'uscita del sistema è $i*h$.
