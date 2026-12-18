---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 06 – Filtraggio digitale 2D: convoluzione discreta e DFT 2D
Slide: [[03-images-1.pdf#page=44|slide 44]] → [[03-images-1.pdf#page=52|slide 52]] · [[00 Indice Images 1|↑ Indice]]

> [!tip] Ripasso 1D
> Convoluzione discreta con PSF finestrata $y(n)=\sum_k x(k)h_{DW}(n-k)$ ($M$ operazioni per campione); DFT/IDFT, FFT $O(N\log N)$, filtraggio in frequenza = prodotto degli spettri con zero-padding. Vedi [[05 Sistemi numerici e convoluzione discreta]] e [[06 DFT e filtraggio nel dominio digitale]].

## Filtraggio nello spazio ([[03-images-1.pdf#page=44|slide 44]])
Ora che abbiamo un'immagine digitale, estendiamo il filtraggio, partendo dal dominio dello **spazio**:
1. $i(x,y)$ immagine analogica, $h(x,y)$ PSF di un sistema **LSI**.
2. Si applica la conversione A/D a entrambe → versioni digitali $i(n,m)$ e $h(n,m)$.
3. $h(n,m)$ ha in genere **estensione infinita** → va **finestrata** su $[K,L]$ ottenendo la PSF discreta di lunghezza finita $h_{DW}(n,m)$.
4. Estendendo il caso 1D, l'immagine filtrata è la **convoluzione 2D discreta**:
$$
\hat i(n,m)=i(n,m)*h_{DW}(n,m)=\sum_{k=-K/2}^{K/2}\;\sum_{l=-L/2}^{L/2} i(n-k,\,m-l)\,h_{DW}(k,l)
$$

> [!info] Nomenclatura pratica
> $h_{DW}$ è il **kernel** (o *maschera*, *filtro*): una piccola matrice $K\times L$ (es. $3\times3$). Ogni pixel di uscita è una **combinazione lineare** dei pixel nel suo intorno $K\times L$, pesati dal kernel.

## Convoluzione 2D discreta: esempio ([[03-images-1.pdf#page=45|slide 45]])
$$
x(n,m)=\begin{bmatrix}1&2&1&0\\0&1&1&1\\1&0&2&0\end{bmatrix}
\qquad
h_{DW}(n,m)=\begin{bmatrix}0&1&0\\1&1&2\\0&2&0\end{bmatrix}
\;\rightarrow\;
h_{DW}(-n,-m)=\begin{bmatrix}0&2&0\\2&1&1\\0&1&0\end{bmatrix}
$$

Procedura:
1. **Ribalta** il kernel in entrambe le direzioni ($h_{DW}(-n,-m)$, cioè ruotato di 180°).
2. **Circonda $x$ di zeri** (zero-padding) quanto serve.
3. **Fai scorrere** il kernel ribaltato su tutte le posizioni: in ciascuna, moltiplica elemento per elemento e **somma**.

Risultato (convoluzione "piena", $(3+3-1)\times(4+3-1)=5\times6$):
$$
y(n,m)=\begin{bmatrix}0&1&2&1&0&0\\1&3&6&6&3&0\\0&4&6&8&3&2\\1&1&6&4&6&0\\0&2&0&4&0&0\end{bmatrix}
$$
Nella slide il riquadro interno $3\times4$ (stessa dimensione di $x$) è evidenziato: è l'uscita "same", centrata sull'immagine.

> [!example] Verifica di un elemento
> $y$ in riga 1, colonna 1 (indici da 0): il kernel ribaltato centrato su $x(0,0)$ copre $x(0,0)=1$, $x(0,1)=2$, $x(1,0)=0$, $x(1,1)=1$ con pesi rispettivamente $1, 1, 1, 0$ → $1+2+0+0=3$ ✓.

## Pseudo-codice ([[03-images-1.pdf#page=46|slide 46]])
```
int input[N][M], output[N][M]   // immagini di ingresso e uscita
int PSF[K][L]                   // point spread function (kernel)
int ks = floor(K/2)             // metà dimensione orizzontale del filtro
int ls = floor(L/2)             // metà dimensione verticale del filtro
load(input), load(PSF)

for m in ks ... N-ks-1 {        // scansione dell'immagine senza bordi
  for n in ls ... M-ls-1 {
    tmp = 0
    for k in -ks ... ks {       // scansione del filtro
      for l in -ls ... ls {
        tmp += input[m+k][n+l] * PSF[k+ks][l+ls]
    }}
    output[m][n] = tmp
}}
```

Osservazioni:
- I **bordi** (larghi `ks`, `ls`) vengono **saltati**: lì il kernel uscirebbe dall'immagine. In alternativa si fa zero-padding (come nell'esempio) o si replicano/riflettono i bordi.
- Il codice usa `input[m+k][n+l]` con il kernel **non ribaltato**: tecnicamente è una **correlazione**; coincide con la convoluzione se il kernel è già stato ribaltato (o è simmetrico, come quasi tutti i filtri di smoothing).
- **Quattro cicli annidati** → costo $N\cdot M\cdot K\cdot L$.

## Complessità e separabilità ([[03-images-1.pdf#page=47|slide 47]])
Dal pseudo-codice: la convoluzione 2D ha complessità **quadratica** rispetto alla dimensione della PSF ($K\cdot L$ moltiplicazioni per pixel, cioè $K^2$ per un kernel quadrato).

Si può ridurre con la **proprietà di separabilità**. Un filtro è **separabile** se si scrive come convoluzione di un filtro **colonna** e uno **riga**:
$$
h(n,m)=h_1(n)*h_2(m)\quad\text{(nella slide: } h_1(1,m)*h_2(n,1)\text{, cioè vettori } 1\times K \text{ e } L\times1)
$$
allora
$$
i(n,m)*h(n,m)=\big(i(n,m)*h_1\big)*h_2
$$
cioè una **cascata di due convoluzioni 1D** → complessità **lineare** ($K+L$ operazioni per pixel invece di $K\cdot L$).

**Esempio** (slide 47), filtro separabile:
$$
\begin{bmatrix}1&2&1\\0&0&0\\-1&-2&-1\end{bmatrix}=
\begin{bmatrix}1\\0\\-1\end{bmatrix}*\begin{bmatrix}1&2&1\end{bmatrix}
$$
(la convoluzione di una colonna con una riga è il loro **prodotto esterno**: ogni riga della matrice è $[1\ 2\ 1]$ moltiplicata per l'elemento della colonna.)

> [!warning] NB (slide 47)
> La separabilità **non è garantita in generale**! (Un kernel è separabile se e solo se la matrice ha **rango 1**.)

> [!example] Guadagno (non nelle slide)
> Kernel $9\times9$: 81 moltiplicazioni per pixel se 2D, $9+9=18$ se separabile → ~4.5× più veloce. Il filtro dell'esempio è il **filtro di Sobel** per i bordi orizzontali: liscia lungo $x$ con $[1\ 2\ 1]$ e deriva lungo $y$ con $[1\ 0\ -1]^T$.

## DFT 2D ([[03-images-1.pdf#page=48|slide 48]])
Per il filtraggio in frequenza serve la rappresentazione in frequenza nel dominio **discreto 2D** (DFT 2D). L'estensione è diretta: le **funzioni base diventano 2D**:
$$
e^{-j\frac{2\pi}{N}kn}\cdot e^{-j\frac{2\pi}{M}lm}=e^{-j2\pi\left(\frac{kn}{N}+\frac{lm}{M}\right)}
$$
con $(n,m)$ indici **spaziali** e $(k,l)$ indici **di frequenza**.

- **NB1**: le funzioni base mostrano che la rappresentazione in frequenza 2D si separa in **2 componenti ortogonali** (verticale e orizzontale); le componenti **diagonali** derivano dalla loro combinazione.
- **NB2**: si ottengono **tanti coefficienti quanti campioni** → l'immagine trasformata ha la **stessa dimensione** di quella originale.

## Immagini base ([[03-images-1.pdf#page=49|slide 49]])
Essendo 2D, le funzioni base si chiamano **immagini base** (*basis images*):
- per trasformare un'immagine $N\times M$ servono **$N\times M$ immagini base**;
- ciascuna immagine base ha dimensione **$N\times M$**.

Nella slide (caso $4\times4$): l'immagine base $(0,0)$ è uniforme; spostandosi lungo un indice compaiono strisce sempre più fitte in una direzione; con entrambi gli indici $\neq0$ si ottengono pattern a scacchiera/obliqui.

> [!info] Interpretazione
> La DFT 2D scrive l'immagine come **somma pesata delle immagini base**: il coefficiente $I(k,l)$ dice "quanto" di quel pattern è presente nell'immagine.

## DFT e IDFT 2D ([[03-images-1.pdf#page=50|slide 50]])
**DFT 2D**
$$
I(k,l)=\sum_{n=0}^{N-1}\sum_{m=0}^{M-1} i(n,m)\,e^{-j2\pi\left(\frac{kn}{N}+\frac{lm}{M}\right)}
$$
**IDFT 2D**
$$
i(n,m)=\sum_{k=0}^{N-1}\sum_{l=0}^{M-1} I(k,l)\,e^{\,j2\pi\left(\frac{kn}{N}+\frac{lm}{M}\right)}
$$
(la slide omette il fattore di normalizzazione: nella versione standard l'IDFT ha davanti $\frac{1}{NM}$, come l'$\frac1N$ del caso 1D.)

Significato dei coefficienti:
| Indici | Significato |
|---|---|
| $(0,0)$ | componente continua (**DC**) = somma (∝ media) dei pixel |
| $(0,i)$ | $i$-esima frequenza **verticale pura** (cresce con $i$) |
| $(j,0)$ | $j$-esima frequenza **orizzontale pura** (cresce con $j$) |
| $(i,j)$ | frequenze **miste** (crescono con $i,j$) |

**NB**: anche qui si usa la **FFT** per velocizzare, complessità $O(N\log N)$.

> [!info] Separabilità della DFT 2D (non nelle slide)
> Poiché il nucleo si fattorizza, la DFT 2D = **DFT 1D su tutte le righe**, poi **DFT 1D su tutte le colonne** del risultato. Con la FFT il costo è $O(NM\log(NM))$.

## Rappresentazione convenzionale ([[03-images-1.pdf#page=51|slide 51]])
- Il dominio trasformato è **discreto e periodico** (conseguenza del campionamento: repliche dello spettro).
- Il risultato "grezzo" della DFT ha la frequenza zero **nell'angolo** in alto a sinistra; per convenzione si sceglie un periodo in cui la **frequenza zero sta al centro** (scambio dei quadranti, la funzione `fftshift`).
- Così le basse frequenze sono al centro e le alte verso i bordi, come nello spettro continuo visto in [[02 Fourier 2D e sistemi LSI]].

## Filtraggio nel dominio della DFT ([[03-images-1.pdf#page=52|slide 52]])
Estensione banale del metodo 1D:
1. Applica la **DFT 2D** all'**immagine** e alla **PSF zero-paddata** (portata alla stessa dimensione);
2. **Moltiplica** gli spettri;
3. Applica la **IDFT** al risultato → immagine filtrata.

```mermaid
graph LR
  A[immagine] -->|DFT| B[spettro immagine]
  C[filtro + padding] -->|DFT| D[spettro filtro]
  B --> E((×))
  D --> E
  E --> F[spettro filtrato]
  F -->|IDFT| G[immagine filtrata]
```

> [!warning] Zero-padding e convoluzione circolare
> Il prodotto di DFT corrisponde a una convoluzione **circolare**. Per ottenere quella **lineare** (come nell'esempio della slide 45) bisogna paddare immagine e PSF almeno a $(N+K-1)\times(M+L-1)$, altrimenti i bordi "si avvolgono". Conviene per kernel **grandi**; per kernel piccoli ($3\times3$) la convoluzione diretta è più veloce.

## Autoverifica
> [!question]- Scrivi la convoluzione 2D discreta e spiega da dove viene $h_{DW}$.
> $\hat i(n,m)=\sum_{k=-K/2}^{K/2}\sum_{l=-L/2}^{L/2}i(n-k,m-l)h_{DW}(k,l)$. $h_{DW}$ è la PSF analogica campionata (spesso infinita) e finestrata su $K\times L$.

> [!question]- Descrivi i passi per calcolare a mano una convoluzione 2D.
> Ribaltare il kernel di 180°, fare zero-padding dell'immagine, far scorrere il kernel su ogni posizione sommando i prodotti elemento per elemento. Uscita piena $(N+K-1)\times(M+L-1)$.

> [!question]- Qual è la complessità della convoluzione 2D e come si riduce?
> $K\cdot L$ operazioni per pixel (quadratica nella dimensione del kernel). Se il kernel è separabile ($h=h_1*h_2$, colonna × riga, rango 1) si fanno due convoluzioni 1D: $K+L$ operazioni. Esempio: $[1\,2\,1;0\,0\,0;-1\,-2\,-1]=[1;0;-1]*[1\,2\,1]$.

> [!question]- Scrivi DFT e IDFT 2D e interpreta i coefficienti.
> $I(k,l)=\sum_n\sum_m i(n,m)e^{-j2\pi(kn/N+lm/M)}$, inversa con segno $+$ (e $1/NM$). $(0,0)$ = DC, $(0,i)$ frequenze verticali pure, $(j,0)$ orizzontali pure, $(i,j)$ miste. Tanti coefficienti quanti pixel.

> [!question]- Cosa sono le immagini base?
> Le funzioni base 2D della DFT: per un'immagine $N\times M$ ce ne sono $N\times M$, ciascuna $N\times M$. L'immagine è la loro somma pesata dai coefficienti DFT.

> [!question]- Come si filtra un'immagine in frequenza?
> DFT dell'immagine e della PSF zero-paddata, prodotto degli spettri, IDFT. Spettro mostrato con lo zero al centro perché il dominio è periodico.
