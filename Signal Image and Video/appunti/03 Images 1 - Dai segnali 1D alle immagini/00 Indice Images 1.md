---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Images 1 – From 1D to m-D signals

Slide: [[03-images-1.pdf]] (53 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa devi già sapere
> - Da [[00 Indice Theory 1|Theory 1]]: **trasformata di Fourier**, sistemi **LTI**, **risposta all'impulso** $h(t)$, **convoluzione** $y=x*h$, filtri passa-basso
> - Da [[00 Indice Theory 2|Theory 2]]: **campionamento** e **criterio di Nyquist** ($f_S\ge 2W$), **aliasing**, **quantizzazione** uniforme ($SNR\approx 6B$ dB), **convoluzione discreta** con PSF finestrata, **DFT/FFT** e filtraggio con zero-padding
>
> Questa parte è quasi tutta un'**estensione da 1D a 2D** di quei concetti: se li hai chiari, il nuovo sta soprattutto nella **percezione visiva** (HVS) e nel **colore**.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Segnali multidimensionali e acquisizione]] | 2–10 |
| 2 | [[02 Fourier 2D e sistemi LSI]] | 11–16 |
| 3 | [[03 Campionamento delle immagini e pixel]] | 17–26 |
| 4 | [[04 Quantizzazione delle immagini, contouring e dithering]] | 27–35 |
| 5 | [[05 Rappresentazione del colore]] | 36–43 |
| 6 | [[06 Filtraggio digitale 2D - convoluzione e DFT 2D]] | 44–52 |
| ★ | [[99 Formulario e domande Images 1]] | 53 + ripasso |

## Mappa della sezione
```mermaid
graph LR
  A[Stimolo fisico m-D] --> B[Acquisizione<br/>ottica + sensore + recorder]
  B --> C[Immagine analogica i x,y]
  C --> D[FT 2D<br/>spettro passa-basso]
  C --> E[Sistemi LSI<br/>PSF e convoluzione 2D]
  C --> F[Campionamento 2D<br/>pixel, Nyquist su fx e fy]
  F --> G[Quantizzazione<br/>8 bpp, Weber, dithering]
  G --> H[Colore<br/>RGB, 24 bpp, YCbCr]
  H --> I[Immagine digitale i n,m]
  I --> J[Convoluzione 2D discreta]
  I --> K[DFT 2D / FFT]
  J <--> K
```

## Il filo logico in 6 righe
1. Un'**immagine** è un segnale a **2 dimensioni spaziali** $i(x,y)$; volumi, video e point cloud aggiungono dimensioni. L'acquisizione = **formazione dell'immagine** (ottica) + **sensore** + **registratore**.
2. Fourier, linearità e invarianza (ora **spaziale**: sistemi **LSI**) si estendono a 2D; la risposta all'impulso 2D si chiama **PSF** (*Point Spread Function*). Le immagini naturali hanno spettro **passa-basso**.
3. Il **campionamento** produce una matrice di **pixel**; Nyquist va rispettato su **entrambe** le direzioni ($f_{sx}\ge 2f_{x\max}$, $f_{sy}\ge 2f_{y\max}$), altrimenti aliasing → serve **pre-filtraggio** prima del sottocampionamento.
4. La **quantizzazione** deve fare i conti con l'occhio umano (HVS): a 4 bpp compare il **contouring**, a **8 bpp** sparisce; con quantizzazione del **contrasto** (legge di Weber, log) bastano ~6 bit; col **dithering** si scende a 3–4 bpp, con l'**halftoning** a 1 bpp.
5. Il **colore** è un vettore di 3 componenti (teoria tricromatica, 3 tipi di coni): spazio **RGB**, sintesi additiva (RGB) e sottrattiva (CMY), **24 bpp** = true color; altri spazi (YCbCr, YUV) si ottengono con una **trasformazione lineare**.
6. Il **filtraggio digitale 2D** si fa con la **convoluzione 2D discreta** (costo $K\cdot L$ per pixel, ridotto a $K+L$ se il filtro è **separabile**) oppure in frequenza con la **DFT 2D** (prodotto degli spettri, zero-padding, FFT).
