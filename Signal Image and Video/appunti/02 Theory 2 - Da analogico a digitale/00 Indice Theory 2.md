---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Theory 2 – From analog to digital signals

Slide: [[02-theory-2.pdf]] (37 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa devi già sapere (da [[00 Indice Theory 1|Theory 1]])
> - **Impulso** $\delta(t)$ e la sua proprietà di campionamento: $x(t)\,\delta(t-t_0)=x(t_0)\,\delta(t-t_0)$
> - **Trasformata di Fourier** $X(f)=\mathcal{F}\{x(t)\}$ e le sue proprietà, in particolare: **prodotto nel tempo ⇔ convoluzione in frequenza** (e viceversa)
> - **Sistemi LTI**: risposta all'impulso $h(t)$, uscita $y=x*h$, risposta in frequenza $H(f)$, filtro passa-basso (LPF)
> - **Banda** $W$ di un segnale = massima frequenza presente nel suo spettro

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Segnali analogici vs digitali e ADC]] | 2–5 |
| 2 | [[02 Campionamento, Nyquist e aliasing]] | 6–15 |
| 3 | [[03 Quantizzazione, rumore di quantizzazione e SNR]] | 16–21 |
| 4 | [[04 Codifica e bitrate]] | 22–23 |
| 5 | [[05 Sistemi numerici e convoluzione discreta]] | 24–30 |
| 6 | [[06 DFT e filtraggio nel dominio digitale]] | 31–36 |
| ★ | [[99 Formulario e domande Theory 2]] | 37 + ripasso |

## Mappa della sezione
```mermaid
graph LR
  A[Segnale analogico x t] --> B[Campionamento<br/>discretizza il tempo]
  B --> C[Quantizzazione<br/>discretizza l'ampiezza]
  C --> D[Codifica<br/>B bit per campione]
  D --> E[Sequenza numerica x n]
  E --> F[Sistemi numerici]
  F --> G[Convoluzione discreta<br/>dominio del tempo]
  F --> H[DFT / FFT<br/>dominio della frequenza]
  G <--> H
```

## Il filo logico in 6 righe
1. I sensori producono segnali **analogici** (continui in tempo e ampiezza); il computer vuole **bit** → serve una **conversione analogico-digitale (ADC)**.
2. L'ADC fa tre cose in sequenza: **campionamento** (tempo discreto), **quantizzazione** (ampiezza discreta), **codifica** (bit).
3. Il campionamento **non perde informazione** se $f_S \ge 2W$ (**criterio di Nyquist**); altrimenti le repliche dello spettro si sovrappongono → **aliasing**.
4. La quantizzazione **perde sempre** informazione (rumore di quantizzazione, potenza $\Delta^2/12$), ma ogni bit in più guadagna **6 dB** di SNR.
5. Campioni + bit al secondo = **bitrate** $= 2W\,\lfloor Q/6\rfloor$.
6. Sui segnali numerici si lavora come su quelli analogici: **convoluzione discreta** (risposta all'impulso campionata, FIR) e **DFT** (convoluzione ⇔ prodotto), calcolata velocemente con la **FFT**.
