---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 05 – Global motion estimation
Slide: [[06-video-1.pdf#page=51|slide 51]] → [[06-video-1.pdf#page=58|slide 58]] · [[00 Indice Video 1|↑ Indice]]

## Moto globale ([[06-video-1.pdf#page=51|slide 51]] → [[06-video-1.pdf#page=52|slide 52]])
- La motion estimation stima il moto **apparente**, che è una combinazione di:
  - moto della **scena** (oggetti che si muovono, moto **locale**);
  - moto della **camera**, che interessa **tutta la scena** (pattern di **moto globale**) secondo un certo **modello geometrico**.
- In generale il moto globale è una **combinazione** di più movimenti simultanei della camera (es. traslazione + rotazione + zoom).

Stimare il moto globale serve a:
- **separare** il moto reale (scena) da quello apparente (camera): in teoria, sottraendo il moto della camera dal campo di moto restano solo i movimenti degli oggetti;
- **eliminare** il moto indesiderato della camera (**vibrazioni**, tremolio → stabilizzazione);
- estrarre l'**ego-motion** della camera (es. per **odometria visiva** o auto-localizzazione).

> [!definition] Ego-motion
> Il **movimento 3D di una camera** all'interno di una scena **rigida**.

## Modelli di moto globale ([[06-video-1.pdf#page=53|slide 53]] → [[06-video-1.pdf#page=54|slide 54]])
Serve un **modello parametrico** di moto globale. Alternative a complessità crescente:
- **modelli 2D** (trasformazioni sul piano): **traslazione**, **affine**, **proiettivo planare** (**omografia**);
- **modelli 3D** (trasformazioni nello spazio): più complessi, non trattati.

Il modello dà lo spostamento $(u,v)$ nello spazio di destinazione per ogni punto $(x,y)$ di origine, dati i parametri $\mathbf a=(a_1,\dots,a_N)$:

| Modello | Parametri | Spostamento |
|---|---|---|
| **Traslazione** | 2: $(a_1,a_2)$ | $u=a_1,\quad v=a_2$ |
| **Affine** | 6: $(a_1\dots a_6)$ | $u=a_1x+a_2y+a_3,\quad v=a_4x+a_5y+a_6$ |
| **Proiettivo (omografia)** | 9: $(a_1\dots a_9)$ | $u=\dfrac{a_1x+a_2y+a_3}{a_7x+a_8y+a_9}-x,\quad v=\dfrac{a_4x+a_5y+a_6}{a_7x+a_8y+a_9}-y$ |

- La **traslazione** sposta tutto di uno stesso vettore (è il modello della BBME, ma su tutto il frame).
- L'**affine** gestisce anche rotazione, scala, shear (le rette parallele restano parallele).
- L'**omografia** gestisce la **prospettiva** di un piano (le parallele possono convergere). Nell'omografia il $-x$/$-y$ serve perché $(u,v)$ è uno **spostamento**, non la posizione di arrivo.

> [!note]
> L'omografia ha 9 coefficienti ma è definita **a meno di un fattore di scala** (moltiplicare tutti gli $a_i$ per una costante non cambia $u,v$): i gradi di libertà effettivi sono 8.

## Metodi di stima ([[06-video-1.pdf#page=55|slide 55]])
- **Stima diretta**: si applica il modello parametrico **direttamente nel dominio dei pixel**.
- **Stima indiretta**: prima si estrae un **campo di moto** (con uno qualsiasi dei metodi visti), poi si adatta il modello **nel dominio dei motion vector**.

Limiti comuni:
- molto difficile stimare il moto globale se nella scena c'è **troppo moto reale**;
- molto difficile stimare il moto lungo **$z$** (**dolly**, la camera che avanza/arretra).

## Stima diretta ([[06-video-1.pdf#page=56|slide 56]])
Si riparte dall'equazione dell'optical flow:
$$
\frac{\partial I}{\partial x}\Delta x+\frac{\partial I}{\partial y}\Delta y+\frac{\partial I}{\partial t}\Delta t=0
\;\Rightarrow\;
I_x\,\Delta x+I_y\,\Delta y=-I_t\,\Delta t
$$
- $I_x,I_y,I_t$: derivate dell'anchor frame lungo $x,y,t$ (note, calcolate dai frame).
- $\Delta x,\Delta y$: spostamenti dati dal **modello**. Con l'affine:
$$
\Delta x=u(x,y)=a_1x+a_2y+a_3\qquad \Delta y=v(x,y)=a_4x+a_5y+a_6
$$
- $\Delta t$: intervallo temporale, **uguale per tutti i punti**.

Quindi **6 incognite** e **1 equazione per pixel** → sistema **sovradeterminato** (si può anche usare solo un sottoinsieme di pixel). Si risolve con **ottimizzazione**, es. **minimi quadrati**: si minimizza la somma dei quadrati degli errori pixel per pixel
$$
\min_{\mathbf a}\sum_{(x,y)}\big[I_x\,u(x,y;\mathbf a)+I_y\,v(x,y;\mathbf a)+I_t\,\Delta t\big]^2
$$

> [!tip] Collegamento
> Qui il problema mal posto dell'optical flow ([[02 Motion analysis e optical flow]]) diventa ben posto: invece di 2 incognite **per pixel** ci sono pochi parametri **condivisi** da tutti i pixel.

## Stima diretta: raffinamento iterativo ([[06-video-1.pdf#page=57|slide 57]])
Con molto **moto locale** la stima globale è **rumorosa**: i due moti sono mescolati e quello locale disturba la stima di quello globale. Processo iterativo:
1. si assume che **tutti** i pixel seguano lo stesso modello globale e se ne stimano i parametri;
2. si calcola l'**errore locale** e si **scartano** i pixel sopra soglia (non rispettano il modello globale: sono **outlier**, es. oggetti in moto);
3. si ristima il modello sui pixel **rimasti**;
4. si ripete dal punto 2 finché **non vengono più scartati pixel**.

```mermaid
graph TD
  A[Stima su tutti i pixel] --> B[Errore locale per pixel]
  B --> C{Pixel sopra soglia?}
  C -- sì --> D[Scarta gli outlier]
  D --> E[Ristima sui pixel rimasti]
  E --> B
  C -- no --> F[Parametri del moto globale]
```

## Stima indiretta ([[06-video-1.pdf#page=58|slide 58]])
1. Si stimano i motion vector $(dx_i,dy_i)$ su un insieme **abbastanza denso** di punti $i=1,\dots,N$ (va bene la **BBME**, purché i blocchi siano **abbastanza piccoli**).
2. Si definisce una **funzione di costo**: la distanza fra i MV calcolati e quelli previsti dal modello globale
$$
E=\sum_{i=1}^{N}\Big[\big(dx_i-u(x_i,y_i)\big)^2+\big(dy_i-v(x_i,y_i)\big)^2\Big]
$$
   con $u(\cdot),v(\cdot)$ dal modello scelto, di parametri incogniti $\mathbf a=(a_1\dots a_N)$.
3. Si stimano i parametri risolvendo il **sistema sovradeterminato** con un metodo di **ottimizzazione**.

## Diretta vs indiretta

| | Diretta | Indiretta |
|---|---|---|
| Dominio | **pixel** (derivate $I_x,I_y,I_t$) | **motion vector** (campo di moto) |
| Equazioni | 1 per pixel (equazione dell'optical flow) | 2 per punto ($dx_i$, $dy_i$) |
| Prerequisito | solo i due frame | un campo di moto denso (es. BBME a blocchi piccoli) |
| Robustezza al moto locale | raffinamento iterativo con scarto degli outlier | dipende dalla qualità del campo di moto |
| Limiti comuni | troppo moto locale, moto lungo $z$ (dolly) | idem |

## Autoverifica
> [!question]- Cos'è il moto globale e perché stimarlo?
> Il moto della camera, che interessa tutta la scena secondo un modello geometrico. Serve a separare il moto degli oggetti da quello della camera, stabilizzare (togliere vibrazioni), stimare l'ego-motion (odometria visiva).

> [!question]- Elenca i modelli 2D con numero di parametri e formule.
> Traslazione (2): $u=a_1, v=a_2$. Affine (6): $u=a_1x+a_2y+a_3$, $v=a_4x+a_5y+a_6$. Omografia (9): rapporto di funzioni lineari meno $x$ (o $y$).

> [!question]- Differenza fra stima diretta e indiretta?
> Diretta: si inserisce il modello nell'equazione dell'optical flow, nel dominio dei pixel, e si risolve ai minimi quadrati. Indiretta: si calcola prima un campo di moto, poi si adattano i parametri minimizzando la distanza fra MV osservati e previsti.

> [!question]- Perché con l'affine la stima diretta è risolvibile, mentre l'optical flow è mal posto?
> Ci sono solo 6 incognite condivise da tutti i pixel e un'equazione per pixel: sistema sovradeterminato, risolvibile ai minimi quadrati.

> [!question]- Come si rende robusta la stima diretta al moto locale?
> Iterando: stima su tutti i pixel, calcolo dell'errore locale, scarto dei pixel sopra soglia, nuova stima, fino a quando non si scarta più nulla.

> [!question]- Quali sono i limiti della global motion estimation?
> Troppo moto reale nella scena e moto lungo l'asse $z$ (dolly) rendono la stima molto difficile.
