---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – Filtri lineari FIR: progetto del kernel, LPF, HPF, sharpening, direzionali
Slide: [[04-images-2.pdf#page=30|slide 30]] → [[04-images-2.pdf#page=42|slide 42]] · [[00 Indice Images 2|↑ Indice]]

> [!tip] Ripasso
> Un filtro LSI digitale si applica con la **convoluzione 2D discreta** dell'immagine con la PSF finestrata, costo $K\cdot L$ per pixel ($K+L$ se separabile). Vedi [[06 Filtraggio digitale 2D - convoluzione e DFT 2D]].

## Filtering ([[04-images-2.pdf#page=30|slide 30]])
Algoritmi di basso livello che usano un **intorno** del pixel, applicati per esempio a:
- **ridurre** vari tipi di **rumore**;
- **restaurare** un'immagine danneggiata;
- **ricampionare / interpolare**;
- **esaltare / attenuare** certe caratteristiche (es. contorni).

Due grandi famiglie: filtri **lineari** e **non lineari** ([[06 Filtri non lineari - adattivi e rank-order]]).

## Filtri lineari: FIR e IIR ([[04-images-2.pdf#page=31|slide 31]])
Un filtro lineare si implementa convolvendo l'immagine con la **PSF discreta** del filtro, ma questo è fattibile **solo se la PSF è finita** nello spazio. Da qui:

| Tipo | Significato | Implementazione |
|---|---|---|
| **FIR** | *Finite Impulse Response* | **convoluzione discreta** (i più comuni) |
| **IIR** | *Infinite Impulse Response* | **autoregressione** o nel dominio della **frequenza** → [[05 Filtri iterativi e IIR autoregressivi]] |

## Cosa può fare un filtro lineare ([[04-images-2.pdf#page=32|slide 32]])
Un filtro lineare può **solo tagliare (attenuare)** frequenze **già presenti** nel segnale: non crea frequenze nuove (in frequenza è un prodotto $\hat I=I\cdot H$: dove $I=0$ resta 0).

| Filtro | Cosa taglia | Risultato visivo |
|---|---|---|
| **LPF** passa-basso | alte frequenze | immagine più **liscia/sfocata**, contorni più deboli, meno dettaglio, ma più **pulita** (meno rumore) |
| **HPF** passa-alto | basse frequenze | immagine a **media nulla** in cui emergono **contorni e dettagli**, insieme al rumore ad alta frequenza |
| **BPF** passa-banda | basse **e** alte (cascata LPF+HPF) | contorni e dettagli emergono, ma più **lisci e puliti** |
| **BSF** elimina-banda (*notch*) | solo le frequenze **intermedie** (inverso del BPF) | immagine più **nitida** (*sharper*) |

> [!info] Perché l'HPF dà un'immagine a media nulla
> La media dell'immagine è la componente a frequenza zero, $I(0,0)$. Un HPF ha $H(0,0)=0$ → la elimina. Nell'immagine filtrata le zone uniformi diventano 0 (grigio medio se si visualizza con offset) e restano solo le variazioni.

## Progettare un kernel di convoluzione ([[04-images-2.pdf#page=33|slide 33]])
Il kernel (o **maschera**) si definisce tramite:
- **dimensione/forma** (righe × colonne): l'estensione spaziale, cioè quali pixel entrano nel calcolo per un punto (il **punto di riferimento** della maschera, di solito il centro);
- **coefficienti**: sono la **PSF** del filtro e ne determinano il comportamento in **frequenza**.

**Procedura di progetto** (parte dal dominio della frequenza):
1. definire la **risposta in frequenza** desiderata (quali frequenze tagliare);
2. tornare nello spazio con la **FT inversa** → PSF;
3. **campionare** la PSF → rappresentazione discreta;
4. **finestrare** (*windowing*) → estensione spaziale finita.

## Esempio di progetto: un LPF ([[04-images-2.pdf#page=34|slide 34]])
1. Risposta in frequenza desiderata: passa-basso (la frequenza di taglio può essere scelta liberamente).
2. FT inversa → PSF 2D (una specie di sinc 2D, con lobo centrale e oscillazioni).
3. Campionamento → in teoria **infiniti** coefficienti.
4. Data la **simmetria** della PSF, finestra **quadrata**, es. $5\times5$.
5. **Normalizzazione**: si dividono i coefficienti per la loro somma, per **non alterare il valore medio**.

$$
h=\frac{1}{54}\begin{bmatrix}
1&0&2&0&1\\
0&3&5&3&0\\
2&5&10&5&2\\
0&3&5&3&0\\
1&0&2&0&1
\end{bmatrix}
$$
(somma dei coefficienti = 54)

> [!info] Perché si normalizza a somma 1
> La somma dei coefficienti è $H(0,0)$, il guadagno in continua. Se vale 1, una zona uniforme di valore $c$ resta $c$ dopo il filtro: la luminosità media non cambia. Con somma $\ne1$ l'immagine diventerebbe più chiara o più scura.

## Media mobile (moving average) ([[04-images-2.pdf#page=35|slide 35]] → [[04-images-2.pdf#page=36|slide 36]])
Il **LPF più semplice**: tutti i coefficienti **uguali** → si fa la media dei pixel nella finestra.
- L'unico parametro è la **dimensione** della maschera: più grande → effetto passa-basso **più forte** (taglio più basso).
- È un filtro **separabile** (riga × colonna di uno).
- **NB**: è il **LPF più forte possibile** a parità di dimensione del kernel.

$$
h_{3\times3}=\frac{1}{9}\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}
=\frac13\begin{bmatrix}1\\1\\1\end{bmatrix}*\frac13\begin{bmatrix}1&1&1\end{bmatrix}
$$

Esempio (slide 36): originale, media mobile $3\times3$, media mobile $5\times5$ → la $5\times5$ sfoca molto di più.

> [!warning] Il difetto della media mobile (non nelle slide)
> La sua risposta in frequenza è un **sinc** (FT di un rettangolo): ha lobi laterali, cioè lascia passare in parte alcune alte frequenze e può introdurre piccoli artefatti. Il gaussiano non ha questo problema (la FT di una gaussiana è una gaussiana).

## Passa-basso gaussiano (GLP) ([[04-images-2.pdf#page=37|slide 37]] → [[04-images-2.pdf#page=38|slide 38]])
I coefficienti seguono una **gaussiana 2D**:
$$
h_{GLP}(n,m)=\frac{1}{2\pi\sigma^2}\,e^{-\frac{n^2+m^2}{2\sigma^2}}
$$
- **$\sigma$ più grande** → effetto LP **più forte**.
- Esempio $5\times5$ con $\sigma=1$:
$$
h=\frac{1}{273}\begin{bmatrix}
1&4&7&4&1\\
4&16&26&16&4\\
7&26&41&26&7\\
4&16&26&16&4\\
1&4&7&4&1
\end{bmatrix}
$$
- **NB**: a parità di dimensione, l'effetto è **più debole** della media mobile, perché i pixel **centrali** pesano più di quelli periferici.
- Anche il gaussiano è **separabile**: $e^{-(n^2+m^2)/2\sigma^2}=e^{-n^2/2\sigma^2}\cdot e^{-m^2/2\sigma^2}$.

Esempio (slide 38): GLP $5\times5$ con $\sigma=1$ sfoca meno della media mobile $5\times5$.

## Filtri passa-alto ([[04-images-2.pdf#page=39|slide 39]] → [[04-images-2.pdf#page=40|slide 40]])
Un HPF si può vedere come **all-pass − low-pass**: $H_{HP}=1-H_{LP}$.
- La PSF di un **all-pass** è semplicemente un **impulso** (un 1 al centro).
- La frequenza di taglio superiore del LPF diventa la frequenza di taglio **inferiore** dell'HPF.
- Il kernel è quindi: maschera con **1 al centro** − PSF del LPF.

Esempio con la media mobile $3\times3$:
$$
\begin{bmatrix}0&0&0\\0&1&0\\0&0&0\end{bmatrix}
-\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}
=\frac19\begin{bmatrix}-1&-1&-1\\-1&8&-1\\-1&-1&-1\end{bmatrix}
\equiv\begin{bmatrix}-1&-1&-1\\-1&8&-1\\-1&-1&-1\end{bmatrix}
$$
- **NB**: **non serve normalizzare**: gli HPF hanno per definizione **somma zero** (guadagno nullo in continua). Il fattore $1/9$ cambia solo l'ampiezza dell'uscita.

Esempio (slide 40): l'HPF $3\times3$ restituisce un'immagine quasi nera (media nulla) con i soli contorni in evidenza.

## Filtri di sharpening ([[04-images-2.pdf#page=41|slide 41]])
I filtri possono anche **amplificare** certi intervalli di frequenze. Esempio: il **crispening filter**
$$
\begin{bmatrix}-1&-1&-1\\-1&9&-1\\-1&-1&-1\end{bmatrix}
$$
- Sembra un HPF, ma la **somma è 1** → **non taglia** le basse frequenze (la media resta), invece **esalta i contrasti**.
- In pratica è **originale + HPF**: $\delta+(\text{kernel con }8)$ → l'immagine con i contorni rinforzati.

> [!info] Lettura in frequenza
> $H_{crisp}=1+9\,H_{HP}$ (con $H_{HP}$ normalizzato $1/9$): guadagno 1 a frequenza zero e guadagno > 1 alle alte frequenze. Attenzione: amplifica anche il **rumore**.

## Filtri direzionali ([[04-images-2.pdf#page=42|slide 42]])
Cambiando **forma** e/o **coefficienti** del kernel si ottengono filtri che agiscono diversamente in **direzioni diverse**.
- Per **sfocare solo i contorni verticali**, il filtro deve lavorare **solo in direzione orizzontale**.
- Esempio: media mobile $1\times5$:
$$
h=\frac15\begin{bmatrix}1&1&1&1&1\end{bmatrix}
$$
Mescola pixel della stessa riga: i bordi verticali (variazioni lungo $x$) vengono sfumati, quelli orizzontali restano intatti.

## Autoverifica
> [!question]- Differenza tra FIR e IIR e come si implementano?
> FIR: PSF finita, si implementa con la convoluzione discreta. IIR: PSF infinita, non calcolabile con la convoluzione diretta; si implementa per autoregressione o in frequenza.

> [!question]- Cosa può e cosa non può fare un filtro lineare?
> Può solo attenuare (o amplificare) frequenze già presenti; non può creare frequenze nuove. LPF: sfoca e riduce il rumore. HPF: immagine a media nulla con i contorni. BPF: contorni più puliti. BSF: immagine più nitida.

> [!question]- Descrivi la procedura di progetto di un kernel.
> Risposta in frequenza desiderata → FT inversa → PSF → campionamento → finestratura (es. quadrata 5×5) → normalizzazione a somma 1 (per i LPF).

> [!question]- Media mobile vs gaussiano.
> Media mobile: coefficienti uguali, LPF più forte a parità di dimensione, separabile, risposta in frequenza tipo sinc. Gaussiano: pesi decrescenti dal centro, effetto più debole a parità di dimensione, controllato da $\sigma$, separabile.

> [!question]- Come si costruisce un HPF da un LPF? Perché non va normalizzato?
> $h_{HP}=\delta-h_{LP}$ (impulso centrale meno PSF passa-basso). Ha somma zero per definizione: deve annullare la componente continua.

> [!question]- Differenza tra il kernel con 8 al centro e quello con 9?
> Quello con 8 ha somma 0: è un HPF, toglie la media. Quello con 9 ha somma 1: è originale + HPF, mantiene la media ed esalta i contorni (sharpening/crispening).

> [!question]- Come faccio a sfocare solo i bordi verticali?
> Con un filtro direzionale che media solo in orizzontale, es. media mobile 1×5.
