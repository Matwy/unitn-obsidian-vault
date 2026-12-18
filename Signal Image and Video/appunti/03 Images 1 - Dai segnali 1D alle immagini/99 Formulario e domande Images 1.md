---
date: 2026/10/01
tags:
  - SIV/images1
  - ripasso
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Images 1
[[00 Indice Images 1|↑ Indice]] · Slide riassuntiva: [[03-images-1.pdf#page=53|slide 53]]

## Cosa abbiamo imparato ([[03-images-1.pdf#page=53|slide 53]])
- Le immagini sono segnali a **più dimensioni** (2 o più).
- La loro acquisizione si basa sul **sensing** (che imita i sensi umani).
- La teoria dei segnali e sistemi 1D si **estende direttamente** a m-D (rappresentazione in spazio e frequenza, risposta dei sistemi).
- Anche la conversione **A/D** si estende facilmente, ma gli **effetti visivi** di campionamento e quantizzazione vanno gestiti con cura: è importante capire come funziona l'**HVS** e adattarsi.
- Il **colore** è una caratteristica peculiare delle immagini e richiede attenzione; esistono varie rappresentazioni per scopi diversi.
- Il **filtraggio nel dominio 2D discreto**, sia nello spazio che in frequenza, è un'estensione diretta del caso 1D.

## Formulario
| Concetto | Formula | Appunti |
|---|---|---|
| FT 2D | $I(f_x,f_y)=\iint i(x,y)\,e^{-j2\pi(f_xx+f_yy)}dx\,dy$ | [[02 Fourier 2D e sistemi LSI]] |
| FT 2D inversa | $i(x,y)=\iint I(f_x,f_y)\,e^{j2\pi(f_xx+f_yy)}df_x\,df_y$ | |
| Sovrapposizione (LSI) | $f(\alpha i+\beta j)=\alpha\hat i+\beta\hat j$ | |
| Shift invariance | $f(i(x-x_0,y-y_0))=\hat i(x-x_0,y-y_0)$ | |
| Uscita sistema LSI | $\hat i(x,y)=\iint i(\xi,\eta)h(x-\xi,y-\eta)d\xi d\eta=i*h$, $h$ = PSF | |
| Nyquist 2D | $f_{sx}\ge2f_{x\max}$, $f_{sy}\ge2f_{y\max}$ | [[03 Campionamento delle immagini e pixel]] |
| SNR quantizzazione | $\approx 6B$ dB (4 bpp → 24 dB, 8 bpp → ~48–50 dB) | [[04 Quantizzazione delle immagini, contouring e dithering]] |
| Legge di Weber | $(l_{fg}-l_{bg})/l_{bg}<0.02$ → ~50 livelli, 6 bit | |
| Risposta dei coni | $\alpha_i(C)=\int S_i(\lambda)C(\lambda)d\lambda$, $i=0,1,2$ | [[05 Rappresentazione del colore]] |
| Sintesi con 3 primari | $\alpha_i(C)=\sum_{k=0}^2\beta_k\alpha_{i,k}$, $\alpha_{i,k}=\int S_iP_k\,d\lambda$ | |
| True color | $3\times8=24$ bpp → $2^{24}\approx16.7$ M colori | |
| RGB → Y | $Y=0.299R+0.587G+0.114B$ | |
| RGB → YCbCr (JPEG) | offset $[0,128,128]^T$ + matrice $[0.299\ 0.587\ 0.114;\ -0.169\ -0.331\ 0.500;\ 0.500\ -0.419\ -0.081]$ | |
| Convoluzione 2D discreta | $\hat i(n,m)=\sum_{k=-K/2}^{K/2}\sum_{l=-L/2}^{L/2}i(n-k,m-l)h_{DW}(k,l)$ | [[06 Filtraggio digitale 2D - convoluzione e DFT 2D]] |
| Costo per pixel | $K\cdot L$ (generale), $K+L$ (separabile) | |
| Separabilità | $h=h_1*h_2$ (colonna * riga) → $i*h=(i*h_1)*h_2$ | |
| DFT 2D | $I(k,l)=\sum_{n=0}^{N-1}\sum_{m=0}^{M-1}i(n,m)e^{-j2\pi(kn/N+lm/M)}$ | |
| IDFT 2D | $i(n,m)=\sum_{k}\sum_{l}I(k,l)e^{j2\pi(kn/N+lm/M)}$ (con $1/NM$) | |
| Filtraggio in frequenza | DFT(img) · DFT(PSF paddata) → IDFT | |

## Numeri da ricordare
| Cosa | Valore |
|---|---|
| Contouring visibile | 4 bpp (24 dB) |
| Standard grigio | 8 bpp = 256 livelli = 1 byte, ~50 dB |
| Contrasto (Weber) | soglia 2%, ~50 livelli, 6 bit |
| Dithering | 3–4 bpp |
| Halftoning | 1 bpp (stampa) |
| Primari CIE RGB | R 700 nm, G 546.1 nm, B 435.8 nm |
| Aspect ratio | 4:3 SDTV/VGA, 16:9 HDTV, 1.85:1 e 2.39:1 cinema |
| Esempio size | 4 Mpixel: 2592×1520 = 3 939 840 pixel |
| Complessità FFT | $O(N\log N)$ |

## Domande da orale
> [!question]- Quali concetti della teoria 1D si estendono alle immagini e cosa invece è nuovo?
> Si estendono: FT (ora 2D con $f_x,f_y$), linearità e invarianza (LSI), convoluzione e risposta all'impulso (PSF), campionamento e Nyquist (su due direzioni), quantizzazione, convoluzione discreta, DFT/FFT. Nuovo: l'impatto percettivo (HVS) su quantizzazione e campionamento, e il colore come segnale vettoriale.

> [!question]- Descrivi la catena di acquisizione di un'immagine.
> Formazione dell'immagine (ottica: lenti, diaframma, otturatore) → sensore (CCD/CMOS) → registratore (RAM/flash). Analogia con l'occhio: cornea, iride, cristallino, retina.

> [!question]- Perché lo spettro di un'immagine naturale è passa-basso? Che conseguenze ha?
> Le immagini sono per lo più regolari e i pixel vicini sono correlati: l'energia si concentra a basse frequenze. Ciò permette di campionare con frequenza limitata e di comprimere (es. JPEG).

> [!question]- Cos'è la PSF?
> La risposta all'impulso 2D di un sistema LSI: l'impulso è un punto, il sistema lo "allarga". L'uscita è la convoluzione 2D dell'ingresso con la PSF. Una PSF passa-basso produce sfocatura.

> [!question]- Come si sceglie la frequenza di campionamento di un'immagine?
> La frequenza massima è fissata dal sistema di acquisizione (passa-basso). Si fa la FT dell'immagine continua, si trovano $f_{x\max}$, $f_{y\max}$ e si impone Nyquist su entrambe, tipicamente usando la stessa frequenza (la maggiore) per una griglia quadrata.

> [!question]- Cosa serve per ridurre un'immagine senza aliasing?
> Un pre-filtraggio passa-basso prima del sottocampionamento, per eliminare le frequenze che la griglia più rada non può rappresentare.

> [!question]- Differenza tra size, resolution e quality.
> Size = numero di pixel; resolution = pixel per unità di spazio (DPI), da scegliere in base all'applicazione; quality dipende anche da ottica (blur, distorsione) e sensore (passa-basso, rumore), non solo dal numero di pixel.

> [!question]- Perché la quantizzazione delle immagini va trattata diversamente da quella di un segnale qualunque?
> Perché il giudice è l'HVS, sensibile ai contrasti e al contesto (scacchiera di Adelson): a 4 bpp l'SNR è "quasi accettabile" ma compaiono falsi contorni. Servono 8 bpp con quantizzazione uniforme, o tecniche percettive.

> [!question]- Come si può scendere sotto gli 8 bpp senza contouring?
> ~6 bpp con la quantizzazione del contrasto (log + uniforme, legge di Weber); 3–4 bpp col dithering (rumore pseudo-casuale prima del quantizzatore, l'occhio media); 1 bpp con l'halftoning (dithering + risoluzione maggiore, usato in stampa).

> [!question]- Spiega la sintesi del colore con tre primari partendo dalle risposte dei coni.
> $\alpha_i(C)=\int S_i(\lambda)C(\lambda)d\lambda$. Imponendo $C=\sum_k\beta_kP_k$ e per linearità $\alpha_i=\sum_k\beta_k\alpha_{i,k}$: sistema 3×3 nei pesi $\beta_k$. Se servono $\beta_k$ negativi lo spazio è incompleto per quel colore.

> [!question]- RGB vs CMY, e perché esistono altri spazi colore come YCbCr?
> RGB additivo (parte dal nero, monitor), CMY sottrattivo (parte dal bianco, stampanti). YCbCr separa luminanza e crominanza con una trasformazione lineare: utile in JPEG perché l'occhio è meno sensibile al colore, che si può comprimere di più.

> [!question]- Calcola una convoluzione 2D discreta e discuti il costo.
> Ribalta il kernel, zero-padding, scorri e somma i prodotti (vedi l'esempio di slide 45). Costo $K\cdot L$ per pixel; con kernel separabile (rango 1) $K+L$, es. Sobel $=[1;0;-1]*[1\ 2\ 1]$.

> [!question]- Come si filtra un'immagine nel dominio della frequenza?
> DFT 2D dell'immagine e della PSF zero-paddata, prodotto degli spettri, IDFT 2D. La DFT 2D si calcola con la FFT ($O(N\log N)$) e si visualizza con lo zero al centro perché lo spettro è periodico.
