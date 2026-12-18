---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Images 2 – Low-level image processing

Slide: [[04-images-2.pdf]] (65 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa devi già sapere
> - Da [[00 Indice Theory 1|Theory 1]]: risposta in frequenza, filtri **passa-basso / passa-alto / passa-banda**
> - Da [[00 Indice Theory 2|Theory 2]]: progetto di un filtro numerico (PSF campionata e **finestrata**), **convoluzione discreta**
> - Da [[00 Indice Images 1|Images 1]]: **PSF** 2D, **convoluzione 2D discreta**, costo $K\cdot L$ e **separabilità**, bpp e livelli di grigio, **HVS**
> - Un minimo di probabilità: **PDF**, funzione di **distribuzione** (CDF), media e varianza
>
> Qui non c'è teoria nuova "pesante": si **usano** gli strumenti già visti per migliorare le immagini. Il nuovo sta nell'**istogramma** e nei **filtri non lineari**.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Low-level processing e correzione geometrica e del colore]] | 2–11 |
| 2 | [[02 Istogramma e statistiche dell'immagine]] | 12–17 |
| 3 | [[03 Operatori sull'istogramma ed equalizzazione]] | 18–29 |
| 4 | [[04 Filtri lineari FIR - progetto del kernel, LPF, HPF]] | 30–42 |
| 5 | [[05 Filtri iterativi e IIR autoregressivi]] | 43–48 |
| 6 | [[06 Filtri non lineari - adattivi e rank-order]] | 49–60 |
| 7 | [[07 Operazioni tra più immagini]] | 61–64 |
| ★ | [[99 Formulario e domande Images 2]] | 65 + ripasso |

## Mappa della sezione
```mermaid
graph LR
  A[Low-level processing<br/>pixel in → pixel out] --> B[Pre-processing<br/>pixelwise]
  A --> C[Filtering<br/>su un intorno]
  A --> D[Più immagini]
  B --> B1[Correzione geometrica<br/>calibrazione + dewarping]
  B --> B2[Correzione colore<br/>white balance]
  B --> B3[Istogramma<br/>stretching, clipping,<br/>threshold, negativo,<br/>equalizzazione]
  C --> L[Lineari]
  C --> N[Non lineari]
  L --> L1[FIR: kernel<br/>LPF, HPF, sharpening,<br/>direzionali, iterativi]
  L --> L2[IIR: autoregressivi<br/>ARMA]
  N --> N1[Adattivi<br/>edge-preserving]
  N --> N2[Rank-order<br/>min, max, mediana]
  D --> D1[Algebrici, logici,<br/>maschere, chroma-key]
```

## Il filo logico in 6 righe
1. Il **low-level processing** modifica direttamente i pixel (senza rappresentazioni di alto livello) per correggere difetti di acquisizione, togliere rumore, migliorare la qualità percepita. Due famiglie: **pre-processing** (pixel per pixel) e **filtering** (su un intorno del pixel).
2. Le distorsioni **geometriche** (barrel/pincushion) e di **colore** si correggono prima **misurandole** (**calibrazione**: modello parametrico + punti noti, es. scacchiera) e poi invertendo il modello; per il colore il metodo tipico è il **white balancing**.
3. L'**istogramma** $h(p)$ approssima la PDF dei livelli di grigio: rivela sotto/sovraesposizione e basso contrasto. Con una curva ingresso-uscita si fanno **stretching, clipping, thresholding, negativo**; l'**equalizzazione** usa come curva l'**istogramma cumulativo** per ottenere un istogramma piatto (massima entropia).
4. I **filtri lineari FIR** sono convoluzioni con un **kernel**: si progetta in frequenza → PSF → campionamento → finestratura → normalizzazione. Esempi: **media mobile**, **gaussiano**, **HPF** = all-pass − LPF, **sharpening** (somma 1), **direzionali**.
5. Iterare un FIR allarga virtualmente il kernel; un **IIR** si ottiene con il filtraggio **autoregressivo** (si riusano i valori già filtrati, es. **ARMA**): sfocatura molto più forte in un solo passaggio.
6. I **filtri non lineari** non hanno PSF: **adattivi** (edge-preserving, space-variant) e **rank-order** (ordinamento + somma pesata: **min, max, mediana**; la mediana è ottima per il rumore impulsivo **sale e pepe**). Infine si possono **combinare più immagini** con operatori algebrici, logici o maschere (**chroma-key**).
