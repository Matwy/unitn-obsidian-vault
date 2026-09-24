---
date: 2026/09/22
tags:
  - SIV/theory2
  - ripasso
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Theory 2
[[00 Indice Theory 2|↑ Indice]] · Slide riassuntiva: [[02-theory-2.pdf#page=37|slide 37]]

## Cosa abbiamo imparato ([[02-theory-2.pdf#page=37|slide 37]])
- I segnali **digitali** sono più robusti e più facili da manipolare.
- La conversione analogico-digitale richiede **campionamento** (discretizzazione nel tempo) e **quantizzazione** (discretizzazione in ampiezza).
- Il campionamento **non perde informazione** se fatto correttamente (**teorema del campionamento**), altrimenti produce artefatti (**aliasing**).
- La quantizzazione **perde sempre informazione**, ma la perdita si limita a un livello accettabile usando **abbastanza bit**.
- Per trattare segnali numerici servono **sistemi numerici**: come nel caso analogico, per i sistemi LTI si definiscono una **risposta all'impulso numerica** e una **convoluzione numerica**.
- Esiste un equivalente della rappresentazione in frequenza per i segnali digitali (**DFT**), con proprietà e usi simili alla controparte analogica.

## Formulario
| Concetto | Formula | Appunti |
|---|---|---|
| Campionamento ideale | $x_S(t)=x(t)\sum_n\delta(t-nT)=\sum_n x(nT)\,\delta(t-nT)$ | [[02 Campionamento, Nyquist e aliasing]] |
| Frequenza di campionamento | $f_S = 1/T$ | |
| FT del treno di impulsi | $\mathcal{F}\{\sum_n\delta(t-nT)\}=\frac{1}{T}\sum_k\delta(f-k/T)$ | |
| Spettro del segnale campionato | $X_S(f)=\frac{1}{T}\sum_k X(f-k/T)$ (repliche a distanza $f_S$) | |
| Criterio di Nyquist | $f_S \ge 2W$ ($W$ = banda del segnale) | |
| Passo di quantizzazione (ingresso in $[-1,1]$) | $\Delta = 2/M = 2/2^B$ | [[03 Quantizzazione, rumore di quantizzazione e SNR]] |
| Errore di quantizzazione | $x(nT)=x_q(nT)+e_q(nT)$, $e_q\sim U[-\Delta/2,\Delta/2]$ | |
| Potenza del rumore di quantizzazione | $\sigma_q^2=\Delta^2/12$ | |
| Potenza del segnale (uniforme in $[-1,1]$) | $\sigma_x^2 = 1/3 = 4/12$ | |
| SNR | $SNR=10\log_{10}\frac{\sigma_x^2}{\sigma_q^2}=10\log_{10}(2^{2B})\approx 6B$ dB | |
| Bit per $M$ livelli | $B=\lceil\log_2 M\rceil$, tipicamente $M=2^B$ | [[04 Codifica e bitrate]] |
| Bitrate | $f_S\cdot B = 2W\lfloor Q/6\rfloor$ bit/s | |
| Sinc campionata (LPF ideale) | $h_D(n)=2f_s\frac{\sin 2\pi nf_c}{2\pi nf_c}$ (infiniti campioni) | [[05 Sistemi numerici e convoluzione discreta]] |
| Convoluzione discreta | $y(n)=\sum_{k=-M/2}^{M/2}x(k)\,h_{DW}(n-k)$, $M$ op./campione | |
| DFT | $X_k=\sum_{n=0}^{N-1}x_n e^{-j\frac{2\pi}{N}kn}$ | [[06 DFT e filtraggio nel dominio digitale]] |
| IDFT | $x_n=\frac{1}{N}\sum_{k=0}^{N-1}X_k e^{+j\frac{2\pi}{N}kn}$ | |
| Complessità | DFT $O(N^2)$, FFT $O(N\log N)$ | |
| Filtraggio in DFT | convoluzione ⇔ prodotto, con zero-padding | |

## Numeri da ricordare
| Cosa | Valore |
|---|---|
| Voce umana | 300–3500 Hz → $f_S \ge 7$ kHz |
| Udito umano | fino a 20 kHz → audio a 48 kHz (oversampling 96 kHz) |
| Guadagno per bit | +6 dB di SNR |
| Qualità scarsa | SNR < 20 dB |
| Telefono / AM / FM / CD / studio | 40 / 50 / 70 / 90 / 120 dB |
| CD | 16 bit = 65536 livelli (96 dB) |
| Audio 20 kHz a ~50 dB | 320 kbps |
| Max frequenza DFT | $k=N/2$ cicli su $N$ campioni |

## Domande da orale
> [!question]- Perché i segnali digitali sono preferibili agli analogici?
> Elaborazione in software (no hardware dedicato), trasmissione robusta su reti dati, memorizzazione compressa a basso costo, interoperabilità tra sistemi (transcodifica).

> [!question]- Descrivi le tre fasi della conversione ADC e cosa perde ciascuna.
> Campionamento (tempo, non perde se $f_S\ge 2W$), quantizzazione (ampiezza, perde sempre: rumore $\Delta^2/12$), codifica (bit, non perde).

> [!question]- Dimostra perché lo spettro del segnale campionato è fatto di repliche.
> $x_S = x\cdot\sum\delta(t-nT)$; prodotto nel tempo = convoluzione in frequenza; la FT del treno di impulsi è un treno di impulsi a passo $1/T$; convolvere $X(f)$ con un impulso in $k/T$ lo trasla in $k/T$ → repliche $\frac{1}{T}\sum_k X(f-k/T)$.

> [!question]- Enuncia e spiega il criterio di Nyquist.
> $f_S\ge 2W$: la seconda replica (centrata in $f_S$) inizia in $f_S-W$ e non deve entrare nella banda $[-W,W]$ della replica centrale. Se rispettato, un LPF ricostruisce esattamente $x(t)$.

> [!question]- Cos'è l'aliasing e perché "paradossalmente" introduce alte frequenze?
> Sovrapposizione delle repliche spettrali quando $f_S<2W$. Le componenti a bassa frequenza della replica adiacente cadono sulle alte frequenze dello spettro originale: nel segnale ricostruito compaiono frequenze spurie che non esistevano.

> [!question]- Perché il campionamento reale è diverso da quello ideale?
> Non si possono generare impulsi ideali: si usa un sample & hold (mantiene il valore per $T$), che deforma lo spettro e richiede equalizzazione.

> [!question]- Ricava potenza del rumore di quantizzazione e SNR in funzione dei bit.
> $e_q\sim U[-\Delta/2,\Delta/2]$ → $\sigma_q^2=\frac{1}{\Delta}\int e^2de=\Delta^2/12$. Segnale $U[-1,1]$ → $\sigma_x^2=1/3$. $SNR=10\log_{10}(4/\Delta^2)$, con $\Delta=2/2^B$ → $10\log_{10}2^{2B}\approx 6B$ dB.

> [!question]- Perché i CD usano 16 bit?
> Qualità target 90 dB → $90/6=15$ bit; si sale a 16 per l'allineamento al byte → 96 dB, 65536 livelli.

> [!question]- Cos'è il bitrate e come si calcola?
> Bit generati al secondo: $f_S\cdot B$. A Nyquist e con $Q$ dB richiesti: $2W\lfloor Q/6\rfloor$. Es. 20 kHz, 50 dB → 320 kbps.

> [!question]- Differenza tra filtro IIR e FIR e come si passa dall'uno all'altro?
> IIR: risposta all'impulso infinita (es. sinc del LPF ideale), non implementabile. FIR: risposta finita, ottenuta finestrando (troncando) l'IIR; costo: regione di transizione e ripple nella risposta in frequenza.

> [!question]- Scrivi la convoluzione discreta e spiega il costo computazionale.
> $y(n)=\sum_{k=-M/2}^{M/2}x(k)h_{DW}(n-k)$: $M$ prodotti-somma per campione di uscita, $O(NM)$ totale. Alternativa via FFT: $O(N\log N)$.

> [!question]- Definisci la DFT, spiega cosa sono le funzioni base e la frequenza massima.
> $X_k=\sum_n x_ne^{-j2\pi kn/N}$; base = sinusoidi complesse con $k$ cicli su $N$ campioni ($k=0$ DC, $k=1$ fondamentale). Massima frequenza $k=N/2$; oltre c'è aliasing.

> [!question]- Perché si usa la FFT?
> Calcola esattamente la DFT ma in $O(N\log N)$ invece di $O(N^2)$; disponibile in tutte le librerie.

> [!question]- Come si realizza un filtro nel dominio DFT? Perché serve lo zero-padding?
> DFT del segnale e del filtro, prodotto elemento per elemento, IDFT. Il prodotto richiede sequenze della stessa lunghezza, quindi si allunga la più corta con zeri.
