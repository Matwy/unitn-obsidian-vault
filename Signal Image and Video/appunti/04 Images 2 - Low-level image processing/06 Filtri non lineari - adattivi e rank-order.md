---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 06 – Filtri non lineari: adattivi (edge-preserving) e rank-order (min, max, mediana)
Slide: [[04-images-2.pdf#page=49|slide 49]] → [[04-images-2.pdf#page=60|slide 60]] · [[00 Indice Images 2|↑ Indice]]

## Filtri non lineari ([[04-images-2.pdf#page=49|slide 49]])
- **Non** si possono descrivere con una **PSF**: non rispettano la **sovrapposizione** oppure l'**invarianza spaziale** (shift).
- Complessi da realizzare in **hardware** (analogico), ma **facili in software**: è uno dei vantaggi dell'elaborazione **digitale**.

Due esempi:
1. **filtri adattivi** (edge-preserving)
2. **filtri rank-order**

## Filtri localmente adattivi ([[04-images-2.pdf#page=50|slide 50]])
- I LPF si usano per **ridurre il rumore**...
- ...ma hanno un difetto: **sfocano** anche i **contorni**.
- **Idea**: filtrare in modo **selettivo**, **adattando** il filtro alle **strutture locali** dell'immagine.
- Il filtro diventa **space-variant** (cambia da punto a punto) → **non** si può realizzare con una semplice convoluzione.

> [!info] Perché è non lineare / non LSI
> Ogni singolo filtraggio è lineare, ma la **scelta** del filtro dipende dall'immagine stessa. Quindi il sistema complessivo non è invariante (il filtro cambia con la posizione) e nemmeno lineare (la scelta per $i_1+i_2$ non è la combinazione delle scelte per $i_1$ e $i_2$).

## Un semplice LPF edge-preserving ([[04-images-2.pdf#page=51|slide 51]] → [[04-images-2.pdf#page=52|slide 52]])
Un passa-basso **lineare** (es. una maschera allungata, tipo $1\times N$) il cui **angolo di applicazione** cambia in base alla presenza di contorni:
1. in ogni punto il filtro **prova tutti gli angoli** possibili;
2. sceglie quello che **minimizza** una misura di **contrasto** locale (es. la **varianza locale** dei pixel sotto la maschera);
3. applica il LP **in quella direzione**.

- Maschera **attraverso** il bordo → impatto **massimo** (mescola i due lati: alta varianza) → scartata.
- Maschera **lungo** il bordo → impatto **minimo** (pixel tutti simili: bassa varianza) → scelta.

Risultato: il rumore si riduce **senza intaccare le strutture**. Esempio (slide 52): immagine rumorosa → **Gaussian blur** (rumore ridotto ma bordi impastati) vs **edge-preserving blur** (rumore ridotto, bordi netti).

## Filtri rank-order (ROF) ([[04-images-2.pdf#page=53|slide 53]])
Ampia classe di filtri caratterizzati da un'operazione di **ordinamento** (*sorting*) all'interno del filtro.

**Schema generale**:
```mermaid
graph LR
  A["immagine i(x,y)<br/>scansione raster"] --> B["estrai la maschera<br/>in (xᵢ,yᵢ): p₁ … p_N"]
  B --> C["SORT<br/>p₍₁₎ ≤ p₍₂₎ ≤ … ≤ p₍N₎"]
  C --> D["pesi a₁ … a_N<br/>somma Σ aₖ p₍ₖ₎"]
  D --> E["i*(xᵢ,yᵢ)"]
```
$$
i^*(x_i,y_i)=\sum_{k=1}^{N}a_k\,p_{(k)}
$$
dove $p_{(k)}$ è il $k$-esimo valore **in ordine crescente** nella finestra.

## ROF: min, max, mediana ([[04-images-2.pdf#page=54|slide 54]])
- L'elaborazione è **molto simile a un FIR** (somma pesata su finestra mobile); la differenza è il **blocco di ordinamento**.
- Con l'ordinamento i pixel vengono pesati in base al loro **valore** e **non** alla loro **posizione** → operazione **fortemente non lineare**.
- Come per i FIR, il risultato dipende da **dimensione/forma** della maschera e dai **coefficienti**.

Tre esempi (ordinamento crescente), un solo coefficiente vale 1, gli altri 0:

| Filtro | Coefficiente non nullo | Cosa seleziona |
|---|---|---|
| **Min** | il **primo** ($a_{(1)}=1$) | il valore minimo della finestra |
| **Max** | l'**ultimo** ($a_{(N)}=1$) | il valore massimo |
| **Mediana** | quello **centrale** ($a_{(N/2+1)}=1$) | il valore mediano |

> [!info] Altri ROF
> Con pesi diversi si ottengono altri filtri: tutti i pesi $=1/N$ → media mobile (l'ordinamento diventa irrilevante); pesi uniformi solo sui valori centrali → **media troncata** (*alpha-trimmed mean*), un compromesso tra media e mediana.

## Filtri min e max ([[04-images-2.pdf#page=55|slide 55]] → [[04-images-2.pdf#page=56|slide 56]])
- **Min** elimina gli outlier **chiari**, **Max** quelli **scuri**: piccoli dettagli sopra/sotto i valori più frequenti nella maschera vengono sostituiti dal livello più basso/alto presente.
- **Non introducono nuovi livelli di grigio** (l'uscita è sempre un valore già presente), ma l'immagine tende a diventare più **scura** (min) / più **chiara** (max).
- Un outlier viene eliminato se è **più piccolo della maschera**: non deve occupare il primo/ultimo elemento della sequenza ordinata.

> [!info] Nomi alternativi
> Min e max sono l'**erosione** e la **dilatazione** in scala di grigi della morfologia matematica.

### Esempio: filtro min $3\times3$ (slide 55)
$$
\begin{array}{ccccc}
2&3&2&1&2\\
2&\mathbf{40}&\mathbf{50}&3&2\\
3&1&\mathbf{45}&2&1\\
0&2&3&2&1
\end{array}
\quad\xrightarrow{\ \min\ }\quad
\begin{array}{ccccc}
2&3&2&1&2\\
2&\mathbf{1}&\mathbf{1}&\mathbf{1}&2\\
3&\mathbf{0}&\mathbf{1}&\mathbf{1}&1\\
0&2&3&2&1
\end{array}
$$
(i bordi restano invariati). Calcolo per il pixel che vale 40:
finestra $\{2,3,2,2,40,50,3,1,45\}$ → ordinata $\{1,2,2,2,3,3,40,45,50\}$ → **min = 1**.
Il blocchetto chiaro (40, 50, 45) è di 3 pixel, più piccolo della finestra da 9 → **sparisce completamente**.

Esempio su immagine (slide 56): **Max ROF $5\times5$** → i dettagli scuri piccoli spariscono e le zone chiare si allargano.

## Filtro mediano ([[04-images-2.pdf#page=57|slide 57]] → [[04-images-2.pdf#page=58|slide 58]])
Nonostante la semplicità è **molto popolare**.
- Seleziona il **valore centrale** dell'array ordinato → elimina sia outlier **alti** sia **bassi**.
- **Dimensione massima** dell'outlier eliminabile: **metà** della maschera.
- Più precisamente: un mediano di dimensione $N$ lascia **inalterate** le sequenze costanti di lunghezza $\ge\frac{N+1}{2}$ (e quindi anche bordi a gradino).
- **Non introduce nuovi livelli di grigio**.
- A differenza di min/max, **preserva il valore medio** (non scurisce né schiarisce sistematicamente).

**Effetto**:
- agisce **approssimativamente** come un **passa-basso edge-preserving**, ma più precisamente è un filtro di **regolarizzazione**;
- funziona **molto bene** con il **rumore impulsivo** (*speckle*, **sale e pepe**).

Esempio (slide 58): immagine con rumore **sale e pepe** → il **mediano** lo rimuove quasi del tutto mantenendo i bordi; il **LPF** lo "spalma" in macchie grigie e sfoca.

> [!example] Perché la mediana batte la media sul sale e pepe (1D, non nelle slide)
> Finestra $\{10,\ 12,\ 255,\ 11,\ 10\}$ (un pixel "sale").
> Media: $298/5\approx60$ → il picco si diffonde sui vicini.
> Mediana: ordinata $\{10,10,11,12,255\}$ → **11** → il picco sparisce, valore plausibile.
> Bordo a gradino $\{10,10,10,200,200\}$: mediana = 10, il bordo resta netto (la media darebbe 86, cioè un bordo sfumato).

## ROF: pseudo-codice ([[04-images-2.pdf#page=59|slide 59]])
```c
int input[N][M], output[N][M]     // immagini di ingresso e uscita (separate)
int buff[K*L], coeff[K*L]         // buffer e coefficienti
int ks=floor(K/2), ls=floor(L/2)  // semi-dimensioni del filtro
load(input), load(coeff)
for m in ks...N-ks-1 {            // scansione immagine senza bordi
  for n in ls...M-ls-1 {
    i = 0; tmp = 0
    for k in -ks...ks {
      for l in -ls...ls {
        buff[i++] = input[m+k][n+l]   // riempi il buffer per il pixel (m,n)
    }}
    sort(buff)                         // ordinamento (rank-order)
    for i in 0...K*L-1 { tmp += buff[i]*coeff[i] }  // somma pesata
    output[m][n] = tmp                 // scrivi sull'immagine di USCITA
}}
```
Rispetto al FIR c'è solo il `sort(buff)` prima della somma pesata; uscita su un'immagine **separata** (altrimenti diventerebbe autoregressivo).

## ROF: complessità e separabilità ([[04-images-2.pdf#page=60|slide 60]])
**Complessità** più alta dei FIR: stesse operazioni (somma pesata su finestra mobile) **+ ordinamento**.
- Gli algoritmi di ordinamento semplici sono **quadratici** $O(N^2)$, ma si scende a $O(N\log N)$ per sequenze abbastanza lunghe (**quicksort**).
- In alternativa si mantiene un **istogramma locale** aggiornato a ogni spostamento della maschera (esce una colonna, ne entra una): la mediana si legge dall'istogramma cumulativo.

**Separabilità**:
- i ROF **non sono separabili**;
- tuttavia la mediana viene talvolta applicata **per righe e poi per colonne** per risparmiare calcolo → risultato **simile ma non uguale**.

## Riepilogo lineari vs non lineari
| | FIR lineare | ROF |
|---|---|---|
| Pesi associati a | **posizione** nella finestra | **rango** (valore) |
| Descrivibile con PSF / FT | sì | no |
| Separabile | a volte (rango 1) | no (mediana per righe/colonne è solo un'approssimazione) |
| Nuovi livelli di grigio | sì (medie) | no |
| Bordi | sfocati (LPF) | preservati (mediana) |
| Rumore impulsivo | spalmato | rimosso (mediana) |
| Costo per pixel | $K\cdot L$ | $K\cdot L$ + sort $O(KL\log KL)$ |

## Autoverifica
> [!question]- Perché i filtri non lineari non hanno una PSF? Che vantaggio dà il digitale?
> Violano sovrapposizione o invarianza spaziale, quindi la risposta non è descritta da una convoluzione. In hardware sono difficili, in software facili.

> [!question]- Come funziona un LPF edge-preserving?
> È un LPF lineare orientabile: in ogni punto prova tutti gli angoli, sceglie quello a varianza locale minima (lungo il bordo) e filtra in quella direzione. Riduce il rumore senza sfocare i contorni. È space-variant, quindi non è una convoluzione.

> [!question]- Disegna lo schema di un filtro rank-order.
> Finestra mobile → estrazione dei $N$ pixel → ordinamento → somma pesata $\sum a_kp_{(k)}$ → pixel in uscita. I pesi dipendono dal rango, non dalla posizione.

> [!question]- Min, max e mediana: coefficienti ed effetti.
> Min: peso 1 al primo valore ordinato, elimina outlier chiari e scurisce. Max: peso 1 all'ultimo, elimina outlier scuri e schiarisce. Mediana: peso 1 al centrale, elimina outlier alti e bassi fino a metà maschera e preserva la media. Nessuno introduce nuovi livelli.

> [!question]- Perché il mediano è adatto al rumore sale e pepe meglio di un LPF?
> Gli impulsi finiscono agli estremi della sequenza ordinata e non vengono mai scelti; il LPF invece li media e li spalma sui vicini, oltre a sfocare i bordi. Il mediano lascia intatte le sequenze costanti di lunghezza $\ge(N+1)/2$, quindi preserva i bordi.

> [!question]- Complessità dei ROF e come ridurla. Sono separabili?
> FIR + ordinamento: $O(N\log N)$ con quicksort, oppure istogramma locale aggiornato a ogni spostamento. Non sono separabili; il mediano per righe e colonne dà un risultato simile ma non identico.
