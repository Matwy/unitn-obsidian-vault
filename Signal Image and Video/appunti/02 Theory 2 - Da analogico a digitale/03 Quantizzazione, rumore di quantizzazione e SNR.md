---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Quantizzazione, rumore di quantizzazione e SNR
Slide: [[02-theory-2.pdf#page=16|slide 16]] → [[02-theory-2.pdf#page=21|slide 21]] · [[00 Indice Theory 2|↑ Indice]]

## Quantizzazione ([[02-theory-2.pdf#page=16|slide 16]])
Nel segnale campionato ogni campione ha ancora **ampiezza continua**, quindi non può essere espresso in forma numerica. Bisogna discretizzare anche l'ampiezza → **quantizzazione**.

- Un **quantizzatore** è un componente **non lineare** che associa i campioni in ingresso (continui) a un insieme **predefinito** di valori possibili, detti **livelli di quantizzazione**.
- L'associazione tra valore in ingresso (continuo) e valore in uscita (discreto) avviene con un criterio di **minima distanza** (si sceglie il livello più vicino).

> [!warning] NB
> Questa operazione introduce **sempre** un errore, detto **errore di quantizzazione** o **rumore di quantizzazione**: la distanza tra il campione originale e quello quantizzato. A differenza del campionamento, qui l'informazione **si perde davvero**.

## Quantizzatore uniforme ([[02-theory-2.pdf#page=17|slide 17]])
Un **quantizzatore uniforme** suddivide l'intervallo di ingresso in **$M$ intervalli uguali**, associati a **$M$ livelli equispaziati**. Si descrive con una **funzione a gradini** (*stair function*) con gradini tutti uguali.

Con ingresso normalizzato in $[-1,+1]$, il passo di quantizzazione è:
$$
\Delta = \frac{2}{M}
$$

Nella figura: le soglie in ingresso sono in $\pm\Delta, \pm 2\Delta, \pm 3\Delta,\dots$ e i livelli di uscita sono in $\pm\Delta/2, \pm 3\Delta/2, \pm 5\Delta/2,\dots$ (i livelli stanno **a metà** di ogni intervallo, così l'errore massimo è $\Delta/2$).


## Errore di quantizzazione ([[02-theory-2.pdf#page=18|slide 18]])
Prendendo un singolo gradino della funzione, l'**errore** in funzione dell'ingresso è un'**onda a dente di sega** (*sawtooth*) che oscilla tra $-\Delta/2$ e $+\Delta/2$:
$$
x(nT) = x_q(nT) + e_q(nT)
$$
- $x(nT)$: campione originale
- $x_q(nT)$: campione quantizzato
- $e_q(nT)$: **errore di quantizzazione**, che si comporta come un **rumore casuale**

## Rumore di quantizzazione ([[02-theory-2.pdf#page=19|slide 19]])
L'errore è **sistematico** (dato $x$, $e_q$ è determinato), ma il segnale in ingresso può essere considerato una **variabile aleatoria**. Se assumiamo il segnale **uniformemente distribuito**, l'errore eredita le stesse proprietà statistiche:

- $e_q$ è una variabile aleatoria **uniforme in $[-\Delta/2, \Delta/2]$**, con densità $f_{e_q}(e_q) = 1/\Delta$.

La **potenza** del rumore di quantizzazione è il **valore quadratico medio** dell'errore $\overline{e_q^2}$. Poiché il valore atteso di $e_q$ è zero, $\overline{e_q^2}=\sigma_q^2$ (potenza = varianza):
$$
\sigma_q^2 = \int_{-\Delta/2}^{\Delta/2} e_q^2\, f_{e_q}(e_q)\, de_q
= \frac{1}{\Delta}\int_{-\Delta/2}^{\Delta/2} e_q^2\, de_q
= \frac{1}{\Delta}\left.\frac{e_q^3}{3}\right|_{-\Delta/2}^{\Delta/2}
= \boxed{\frac{\Delta^2}{12}}
$$

> [!example] Conti dell'ultimo passaggio
> $\frac{1}{\Delta}\cdot\frac{1}{3}\left[\left(\frac{\Delta}{2}\right)^3-\left(-\frac{\Delta}{2}\right)^3\right] = \frac{1}{3\Delta}\cdot 2\cdot\frac{\Delta^3}{8} = \frac{\Delta^2}{12}$

## Rapporto segnale-rumore, SNR ([[02-theory-2.pdf#page=20|slide 20]])
Confrontando la potenza del **segnale** con quella del **rumore** otteniamo una stima di quanto è "buono" il segnale rumoroso: è il **SNR** (*Signal to Noise Ratio*), misurato tipicamente in scala logaritmica (**dB**, decibel).

**Potenza del segnale**: stesso calcolo del rumore, con segnale uniforme in $[-1,1]$ (densità $1/2$):
$$
\sigma_x^2 = \int_{-1}^{1} x^2 f_x(x)\,dx = \frac{1}{2}\int_{-1}^{1}x^2\,dx = \frac{1}{2}\left.\frac{x^3}{3}\right|_{-1}^{1} = \frac{1}{3} = \frac{4}{12}
$$

**SNR**:
$$
SNR = 10\log_{10}\frac{\sigma_x^2}{\sigma_q^2} = 10\log_{10}\frac{4/12}{\Delta^2/12} = 10\log_{10}\frac{4}{\Delta^2}
$$

Ma con $M = 2^B$ livelli (cioè $B$ bit per campione) si ha $\Delta = \dfrac{2}{M} = \dfrac{2}{2^B}$, quindi $\dfrac{4}{\Delta^2} = 2^{2B}$:
$$
\boxed{\,SNR = 10\log_{10}\!\left(2^{2B}\right) = 20B\log_{10}2 \approx 6B \text{ dB}\,}
$$

> [!important] Regola dei 6 dB
> **Ogni bit aggiunto al quantizzatore aumenta l'SNR di circa 6 dB** (per la precisione $20\log_{10}2 = 6.02$ dB). Un bit in più = $\Delta$ dimezzato = potenza del rumore divisa per 4 = $+6$ dB.

## SNR: esempi pratici ([[02-theory-2.pdf#page=21|slide 21]])
- SNR **sotto i 20 dB** → segnali di **scarsa qualità**.
- Aumentando i dB la qualità migliora:

| Sistema | SNR tipico | Bit necessari ($\approx$ SNR/6) |
|---|---|---|
| Telefonia vocale | 40 dB | 7 |
| Radio AM | 50 dB | 8 |
| Radio FM | 70 dB | 12 |
| CD player | 90 dB | 16 |
| Registrazione HiFi da studio | 120 dB | 20 |

- Per ottenere i **90 dB** dei CD musicali si quantizza a **16 bit/campione** ($16\times 6 = 96$ dB), cioè $2^{16} = 65536$ livelli.
- NB: si preferiscono **multipli di 8 bit/campione** per ragioni pratiche (**allineamento al byte** nei computer).

## Autoverifica
> [!question]- Cos'è un quantizzatore e perché introduce sempre un errore?
> Componente non lineare che mappa il campione continuo sul più vicino di $M$ livelli predefiniti. Il valore continuo quasi mai coincide con un livello: la differenza è l'errore di quantizzazione.

> [!question]- Quanto vale il passo $\Delta$ di un quantizzatore uniforme su $[-1,1]$ con $M$ livelli?
> $\Delta = 2/M$; con $B$ bit, $M=2^B$ e $\Delta = 2/2^B$.

> [!question]- Ricava la potenza del rumore di quantizzazione.
> $e_q$ uniforme in $[-\Delta/2,\Delta/2]$, media nulla → $\sigma_q^2 = \frac{1}{\Delta}\int_{-\Delta/2}^{\Delta/2}e^2de = \Delta^2/12$.

> [!question]- Ricava la formula SNR ≈ 6B dB.
> $\sigma_x^2 = 1/3 = 4/12$ (segnale uniforme in $[-1,1]$); $SNR = 10\log_{10}(4/\Delta^2)$; con $\Delta = 2/2^B$ → $4/\Delta^2 = 2^{2B}$ → $SNR = 20B\log_{10}2 \approx 6B$.

> [!question]- Quanti bit servono per un CD (90 dB)? E perché 16 e non 15?
> $90/6 = 15$ → 16 bit ($16\times 6=96$ dB, 65536 livelli), perché si preferiscono multipli di 8 bit (allineamento al byte).

> [!question]- Perché sotto i 20 dB il segnale è di scarsa qualità?
> Perché il rapporto tra potenza del segnale e del rumore è solo 100: il rumore è chiaramente percepibile. Per confronto la telefonia è a 40 dB (rapporto 10 000).
