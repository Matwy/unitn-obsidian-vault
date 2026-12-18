---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 05 – Filtri iterativi e IIR autoregressivi (ARMA)
Slide: [[04-images-2.pdf#page=43|slide 43]] → [[04-images-2.pdf#page=48|slide 48]] · [[00 Indice Images 2|↑ Indice]]

## Filtri iterativi ([[04-images-2.pdf#page=43|slide 43]] → [[04-images-2.pdf#page=44|slide 44]])
**Aggiunta a lezione**  in realtà se andassimo ad applicare un filtro ideale tiene uguali un tipo di frequenze e cancella un altro tipo, quindi iterare non dovrebbe servire a niente. però hanno senso perché stiamo approssimando i filtri.

I filtri FIR si possono **iterare** (applicare più volte di seguito).
- **Perché ha senso**: un FIR è solo un'**approssimazione** del comportamento desiderato (la finestratura fa sì che le frequenze non vengano tagliate come vorremmo).
- Iterando si **allarga virtualmente** l'estensione spaziale del kernel: applicare $h$ due volte equivale a convolvere con $h*h$, che è più grande.
- **NB**: l'effetto **tende a svanire asintoticamente** con le iterazioni (ogni passaggio cambia l'immagine sempre meno).

> [!info] Perché si allarga (non nelle slide)
> Due passaggi di una media $1\times3$ equivalgono a un unico kernel $\frac13[1\ 1\ 1]*\frac13[1\ 1\ 1]=\frac19[1\ 2\ 3\ 2\ 1]$, lungo 5. Dopo $k$ iterazioni il kernel è lungo $2k+1$ e, per il teorema del limite centrale, tende a una **gaussiana**.

### Esempio numerico 1D (slide 43)
Media mobile $1\times3$, $h=\frac13[1\ 1\ 1]$, bordi con **zero-padding**, arrotondamento all'intero:

|              |     |     |     |     |     |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| originale    | 6   | 7   | 9   | 8   | 0   | 1   | 6   | 5   | 4   | 4   |
| iterazione 1 | 4   | 7   | 8   | 6   | 3   | 2   | 4   | 5   | 4   | 3   |
| iterazione 2 | 4   | 6   | 7   | 6   | 4   | 3   | 4   | 4   | 4   | 2   |

Es. iterazione 1, quarta posizione: $(9+8+0)/3=5.67\to6$; prima posizione: $(0+6+7)/3=4.33\to4$.
La sequenza diventa sempre più liscia: il "buco" in corrispondenza di 0, 1 viene riempito progressivamente.

Esempio su immagine (slide 44): media mobile $1\times5$ iterata 1, 3 e 10 volte → sfocatura orizzontale sempre più forte.

## Filtri IIR ([[04-images-2.pdf#page=45|slide 45]])
Se potessimo usare kernel di estensione **infinita** (IIR), **non servirebbe iterare** (sarebbe inutile).
- Ma la convoluzione con un kernel infinito richiederebbe un **calcolo infinito** → impossibile con la convoluzione normale.
- **Soluzione**: il **filtraggio autoregressivo**.

**Filtraggio autoregressivo**: i valori dei campioni **già calcolati** (filtrati) vengono usati per filtrare i campioni successivi.
- Così il filtro si **estende virtualmente all'infinito** in **una sola passata**: ogni uscita dipende da un'uscita precedente, che a sua volta dipende da un'altra, e così via fino all'inizio dell'immagine.
- È un'operazione **ricorsiva**.
- **NB**: resta comunque un'**approssimazione** e il risultato **dipende dalla direzione di scansione** (non è simmetrico: l'informazione "si trascina" nel verso della scansione).

> [!info] Il legame con il 1D (non nelle slide)
> È la stessa idea dei filtri IIR 1D: $y[n]=\sum_k b_k x[n-k]+\sum_k a_k y[n-k]$. La parte con $y[n-k]$ (le uscite passate) è la **retroazione** che rende la risposta all'impulso infinita.

## Auto-regressive moving average (ARMA) ([[04-images-2.pdf#page=46|slide 46]])
Applichiamo lo **stesso kernel** dell'esempio iterativo (media mobile $1\times3$) in modalità **autoregressiva**: il risultato di ogni posizione **sovrascrive** il valore nella sequenza e viene usato subito per la posizione successiva. Questo filtro si chiama **ARMA** e si può applicare con qualsiasi dimensione.

Passo per passo (scansione da sinistra, zero-padding, arrotondamento):

| passo | calcolo | sequenza dopo il passo |
|---|---|---|
| 0 | — | 6 7 9 8 0 1 6 5 4 4 |
| 1 | $(0+6+7)/3=4.33\to$ **4** | **4** 7 9 8 0 1 6 5 4 4 |
| 2 | $(\mathbf{4}+7+9)/3=6.67\to$ **7** | 4 **7** 9 8 0 1 6 5 4 4 |
| 3 | $(\mathbf{7}+9+8)/3=$ **8** | 4 7 **8** 8 0 1 6 5 4 4 |
| 4 | $(\mathbf{8}+8+0)/3=5.33\to$ **5** | 4 7 8 **5** 0 1 6 5 4 4 |
| 5 | $(\mathbf{5}+0+1)/3=$ **2** | 4 7 8 5 **2** 1 6 5 4 4 |
| 6 | $(\mathbf{2}+1+6)/3=$ **3** | 4 7 8 5 2 **3** 6 5 4 4 |
| 7 | $(\mathbf{3}+6+5)/3=4.67\to$ **5** | 4 7 8 5 2 3 **5** 5 4 4 |
| 8 | $(\mathbf{5}+5+4)/3=4.67\to$ **5** | … **5** 4 4 |
| 9 | $(\mathbf{5}+4+4)/3=4.33\to$ **4** | … **4** 4 |
| 10 | $(\mathbf{4}+4+0)/3=2.67\to$ **3** | **4 7 8 5 2 3 5 5 4 3** |

Il campione a sinistra (in grassetto nel calcolo) è **già filtrato**: è questo che rende il filtro ricorsivo/IIR.

## Pseudo-codice ([[04-images-2.pdf#page=47|slide 47]])
```c
int img[N][M]                    // immagine di ingresso E uscita (stessa!)
int PSF[K][L]                    // point spread function
int ks=floor(K/2), ls=floor(L/2) // semi-dimensioni del filtro
load(img), load(PSF)
for m in ks...N-ks-1 {           // scansione immagine senza bordi
  for n in ls...M-ls-1 {
    tmp = 0
    for k in -ks...ks {          // scansione del filtro
      for l in -ls...ls {
        tmp += img[m+k][n+l] * PSF[k+ks][l+ls]
    }}
    img[m][n] = tmp              // scrive il risultato SULLA STESSA immagine
}}
```
**L'unica differenza** rispetto a una convoluzione FIR normale è l'ultima riga: il risultato si scrive **sulla stessa matrice** `img` invece che su un'immagine di uscita separata. Così i pixel già visitati (sopra e a sinistra) sono già filtrati quando servono ai pixel successivi.

> [!warning] Errore tipico
> Se in un FIR scrivi per sbaglio l'uscita sull'immagine d'ingresso, ottieni un ARMA, non il filtro che volevi! Per un FIR servono due buffer distinti (vedi lo pseudo-codice ROF in [[06 Filtri non lineari - adattivi e rank-order]]).

## ARMA: esempio ([[04-images-2.pdf#page=48|slide 48]])
Confronto media mobile $3\times3$ vs ARMA $3\times3$: con lo **stesso kernel** l'effetto di sfocatura dell'ARMA è **molto più forte**, perché ogni uscita incorpora (con pesi decrescenti) tutti i pixel precedenti nella scansione.

## Autoverifica
> [!question]- Perché ha senso iterare un filtro FIR? Cosa succede al crescere delle iterazioni?
> Il FIR approssima il comportamento ideale; iterandolo si allarga virtualmente il kernel ($h*h*\dots$) e l'effetto si rafforza. L'effetto aggiuntivo di ogni iterazione tende a svanire asintoticamente.

> [!question]- Cos'è il filtraggio autoregressivo e perché realizza un IIR?
> Si usano i valori già filtrati per calcolare i successivi: ogni uscita dipende ricorsivamente da tutte le precedenti, quindi la risposta all'impulso è virtualmente infinita, in una sola passata e con costo finito.

> [!question]- Quali sono i limiti dei filtri autoregressivi?
> Sono un'approssimazione e dipendono dalla direzione di scansione (risultato non simmetrico).

> [!question]- Calcola i primi passi di un ARMA 1×3 sulla sequenza 6 7 9 8 0.
> Zero-padding: $(0+6+7)/3\to4$; $(4+7+9)/3\to7$; $(7+9+8)/3=8$; $(8+8+0)/3\to5$; ...

> [!question]- Cosa cambia nello pseudo-codice tra FIR e ARMA?
> Nel FIR si scrive su un'immagine di uscita separata; nell'ARMA si scrive sulla stessa immagine di ingresso, così i pixel già elaborati vengono riusati.
