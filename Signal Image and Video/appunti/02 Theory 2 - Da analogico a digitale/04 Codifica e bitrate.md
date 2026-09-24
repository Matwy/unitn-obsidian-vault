---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – Codifica e bitrate
Slide: [[02-theory-2.pdf#page=22|slide 22]] → [[02-theory-2.pdf#page=23|slide 23]] · [[00 Indice Theory 2|↑ Indice]]

## Codifica (encoding) ([[02-theory-2.pdf#page=22|slide 22]])
L'ultimo passo della conversione analogico-digitale è la **codifica** dei campioni quantizzati.

A questo punto abbiamo un **numero finito di livelli discreti**, quindi possiamo codificarli con un **numero finito di bit**:
- Con $M$ livelli di quantizzazione servono $\log_2 M$ bit (arrotondato all'**intero superiore** se $M$ non è una potenza di 2).
- Tipicamente si sceglie $M$ **potenza di 2**:
$$
M = 2^B \quad\Longleftrightarrow\quad B = \log_2 M \text{ bit per campione}
$$

Il segnale continuo $x(t)$ è stato infine convertito in una **sequenza discreta $x(n)$**, in cui ogni elemento è rappresentato da un **codice binario a $B$ bit**.

> [!success] Traguardo
> Abbiamo ottenuto una **rappresentazione binaria** del nostro segnale: $x(t)$ analogico → $x(n)$ sequenza di numeri a $B$ bit.

## Bitrate ([[02-theory-2.pdf#page=23|slide 23]])
Una volta campionato, quantizzato e codificato, il segnale genera un **flusso di bit** (*stream*).

Per i segnali temporali è utile calcolare il **numero di bit generati nell'unità di tempo** (1 secondo): questo valore si chiama **bitrate** (bit/s, bps).

In generale:
$$
\text{bitrate} = f_S \cdot B \qquad [\text{bit/s}]
$$

Un segnale di **banda $W$**, campionato alla **frequenza di Nyquist** ($f_S = 2W$) e quantizzato per ottenere un SNR di circa **$Q$ dB** (quindi $B \approx Q/6$ bit, dalla [[03 Quantizzazione, rumore di quantizzazione e SNR|regola dei 6 dB]]) genera uno stream a bitrate:
$$
\boxed{\;\text{bitrate} = 2W\cdot\left\lfloor\frac{Q}{6}\right\rfloor\;}
$$

> [!example] Esempio (slide 23)
> Segnale audio con banda $W = 20$ kHz e qualità desiderata **~50 dB**:
> - $f_S = 2W = 40$ kHz
> - $B = 50/6 \approx 8$ bit
> - bitrate $= 2\times 20\times 10^3\times 8 = 320$ **kbps**

> [!info] Nota sull'arrotondamento
> Nella slide il termine $Q/6$ è scritto tra barre $\lvert Q/6\rvert$: l'esempio usa **8 bit** per 50 dB ($50/6 = 8.3$), quindi in pratica si arrotonda al numero di bit "comodo" (spesso multiplo di 8, vedi slide 21). Con 8 bit l'SNR effettivo è $8\times 6 = 48$ dB, "intorno a 50".

> [!example] Altro esempio (non nelle slide): CD audio
> $f_S = 44.1$ kHz, $B = 16$ bit, 2 canali (stereo):
> bitrate $= 44100\times 16\times 2 = 1\,411\,200$ bit/s $\approx 1.4$ Mbps. È il motivo per cui la musica si comprime (MP3 a 128–320 kbps).

## Riepilogo della catena ADC
| Passo | Ingresso | Uscita | Parametro | Perde informazione? |
|---|---|---|---|---|
| Campionamento | $x(t)$ continuo | $x(nT)$, ampiezza continua | $f_S \ge 2W$ | **No** (se Nyquist rispettato) |
| Quantizzazione | $x(nT)$ | $x_q(nT)$, $M$ livelli | $M = 2^B$, $\Delta = 2/M$ | **Sì** (rumore $\Delta^2/12$, SNR $\approx 6B$ dB) |
| Codifica | $x_q(nT)$ | $x(n)$ codici a $B$ bit | $B = \log_2 M$ | No |
| → Stream | | bit/s | bitrate $= f_S\cdot B = 2W\lfloor Q/6\rfloor$ | |

## Autoverifica
> [!question]- Quanti bit servono per codificare $M$ livelli?
> $\lceil\log_2 M\rceil$; scegliendo $M=2^B$ servono esattamente $B$ bit.

> [!question]- Definisci il bitrate e scrivi la formula in funzione di banda e qualità.
> Numero di bit generati al secondo: bitrate $= f_S\cdot B$. Con campionamento a Nyquist e $Q$ dB di SNR: bitrate $= 2W\lfloor Q/6\rfloor$.

> [!question]- Calcola il bitrate di un segnale audio con banda 20 kHz e qualità ~50 dB.
> $2\cdot 20\,000\cdot 8 = 320$ kbps.

> [!question]- Calcola il bitrate della voce telefonica ($W \approx 4$ kHz, 8 bit).
> $2\cdot 4000\cdot 8 = 64$ kbps (è proprio lo standard PCM della telefonia digitale).
