---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 07 – Operazioni tra più immagini
Slide: [[04-images-2.pdf#page=61|slide 61]] → [[04-images-2.pdf#page=64|slide 64]] · [[00 Indice Images 2|↑ Indice]]

## Combinare 2+ immagini ([[04-images-2.pdf#page=61|slide 61]])
A volte è utile **combinare** più immagini. Tre famiglie di operatori:
| Famiglia | Esempi |
|---|---|
| **Matematici** (algebrici) | somma, differenza, prodotto |
| **Logici** | AND, OR, XOR |
| **A maschera** | composizione basata su maschera, **chroma-key** |

## Operatori algebrici ([[04-images-2.pdf#page=62|slide 62]])
**Prerequisito**: le immagini vanno prima **allineate** e **ridimensionate** (*registrazione*), in modo da avere una corrispondenza **pixel a pixel**. Poi si applica l'operazione desiderata pixel per pixel.

Esempi:
- **Differenza** → rileva le **variazioni** tra immagini. Es. *frame difference*: frame $i$ − frame $i+1$ di un video → resta solo ciò che si è **mosso** (lo sfondo statico si annulla). Base della rilevazione del movimento.
- **Image blending** (fusione): *fade*, *dissolve*, *mix*... es. dissolvenza $i_{out}=(1-\alpha)\,i_1+\alpha\,i_2$ con $\alpha$ che va da 0 a 1 nel tempo.

> [!warning] Attenzione alla dinamica
> Somma e differenza possono uscire dall'intervallo $[0,2^b-1]$: la differenza può essere negativa, la somma superare 255. Serve **saturare** (clipping), **riscalare**, oppure usare il **valore assoluto** della differenza.

## Operatori logici ([[04-images-2.pdf#page=63|slide 63]])
Allo stesso modo si applicano operatori **logici** (binari), bit a bit.
- Più utili per immagini **binarie** (1 bpp) o lavorando sui **bitplane** (i singoli piani di bit di un'immagine a più bpp).
- Esempio: **XOR** per rilevare le **differenze locali**: vale 1 solo dove le due immagini differiscono.

> [!example] Tabella XOR
> $0\oplus0=0$, $1\oplus1=0$, $0\oplus1=1\oplus0=1$: dove le due immagini binarie coincidono si ottiene nero, dove differiscono bianco.
> AND tipicamente si usa per **ritagliare** (tenere un'immagine solo dove la maschera vale 1), OR per **unire** due forme.

## Operatori a maschera ([[04-images-2.pdf#page=64|slide 64]])
Le immagini si combinano usando una **maschera**: una **terza immagine** (di solito **binaria**) che decide, in ogni punto, **da quale immagine** deve provenire il pixel (ed eventualmente **come**).
$$
i_{out}(x,y)=m(x,y)\,i_1(x,y)+\big(1-m(x,y)\big)\,i_2(x,y)
$$
(con $m$ binaria si sceglie; con $m\in[0,1]$, *alpha matte*, si sfuma.)
- Permette **stitching** (cucitura di panorami), **composizione**, ecc.

**Chroma-key** (esempio tipico):
- un **colore particolare** (il *key color*, es. verde o blu del green/blue screen) serve a costruire la maschera;
- ogni pixel che ha quel colore viene **sostituito** con il pixel di un'altra immagine (lo sfondo).
- Si usano anche **marker** (punti di riferimento sul telo) per tracciare il movimento della camera e allineare lo sfondo inserito.

> [!info] Perché verde o blu
> Si sceglie un colore **lontano dalla pelle umana** e poco presente nei vestiti, così la maschera non "buca" il soggetto. Il verde è spesso preferito perché i sensori hanno più pixel verdi (Bayer) → meno rumore nel canale usato per la chiave.

## Autoverifica
> [!question]- Cosa serve prima di applicare operatori algebrici tra immagini?
> Allinearle e ridimensionarle (registrazione) per avere corrispondenza pixel a pixel; poi gestire la dinamica dell'uscita (saturazione/riscalatura).

> [!question]- A cosa serve la differenza tra frame consecutivi?
> A rilevare le variazioni: lo sfondo statico si annulla e resta ciò che si è mosso.

> [!question]- Quando si usano gli operatori logici? Esempio.
> Su immagini binarie o sui bitplane. XOR evidenzia dove due immagini differiscono.

> [!question]- Come funziona il chroma-key?
> Si costruisce una maschera dai pixel con il colore chiave (es. verde) e li si sostituisce con i pixel dello sfondo desiderato; eventuali marker aiutano ad allineare lo sfondo al movimento della camera.
