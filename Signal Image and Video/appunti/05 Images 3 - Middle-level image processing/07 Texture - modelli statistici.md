---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 07 – Texture: analisi e modelli statistici
Slide: [[05-images-3.pdf#page=87|slide 87]] → [[05-images-3.pdf#page=113|slide 113]] · [[00 Indice Images 3|↑ Indice]]

## Cos'è una texture ([[05-images-3.pdf#page=87|slide 87]] → [[05-images-3.pdf#page=89|slide 89]])
- Una **texture** è l'**aspetto visivo di una superficie**: una **disposizione spaziale di colori** (pattern) che mostra una certa **regolarità**. Nel caso più semplice è un **colore uniforme**.
- È una feature **complementare**: associata a una **forma** (contorno o regione) completa la descrizione di un oggetto (forma 3D → forma + texture).
- Esempi: database **Brodatz**.

## Analisi delle texture ([[05-images-3.pdf#page=90|slide 90]])
Le texture tipicamente **non si "rilevano"**, ma si **analizzano** per:
- definire **parametri** che identifichino una texture (es. misurare l'**omogeneità** nella segmentazione);
- rilevare **irregolarità** (difetti in superfici texturizzate, **ispezione visiva**);
- **classificare** le texture (riconoscimento di oggetti caratterizzati da una texture);
- definire **modelli** per **sintetizzare** texture simili (computer graphics, realtà virtuale).

Esempi: segmentazione basata sulla **similarità di texture** ([[05-images-3.pdf#page=91|slide 91]]), **difetto in un tessuto** rilevato come anomalia ([[05-images-3.pdf#page=92|slide 92]]), **sintesi** a partire da un campione ([[05-images-3.pdf#page=93|slide 93]]).

## Approcci ([[05-images-3.pdf#page=94|slide 94]])
| Modelli **statistici** | Modelli **strutturali** |
|---|---|
| dalla teoria statistica: la texture è la **realizzazione di un processo stocastico** | più **deterministici**: la texture è **composizione/replicazione di strutture** secondo regole |

Strutturali: [[08 Texture - modelli strutturali]].

## Modelli statistici e texel ([[05-images-3.pdf#page=95|slide 95]] → [[05-images-3.pdf#page=96|slide 96]])
- Le texture sono associate alla **ripetizione**: non sono segnali periodici in senso stretto ma hanno **regolarità significativa**.
  - texture **artificiali** (es. un tessuto): più **regolari**;
  - texture **naturali** (legno, pietre): più **stocastiche**.
- Una texture è la **replicazione spaziale** di un elemento 2D base, il **texel**; sia il texel sia il modo in cui è replicato sono governati da **proprietà statistiche**.
- Il **texel** è la **patch di dimensione minima** che contiene l'informazione di texture (analogo a un **periodo** di un segnale periodico). **Non è facile da definire né univoco**, può avere forma irregolare; forma e dimensione danno informazioni sulla texture.

Misure usate dai metodi statistici:
- **funzione di autocorrelazione** (ACF) e parametri associati;
- parametri nel **dominio trasformato**;
- **istogrammi multidimensionali** e parametri associati.

## Funzione di autocorrelazione (ACF) ([[05-images-3.pdf#page=97|slide 97]])
Misura la **memoria** di un processo (**auto-similarità** a shift crescenti). Stima, assumendo **ergodicità**:
$$
m_2(k,l)=\sum_m\sum_n u(m,n)\,u(m+k,\,n+l)\qquad
r(k,l)=\frac{m_2(k,l)}{m_2(0,0)}\ \ (\text{normalizzata})
$$
Per segnali **periodici** anche l'ACF è **periodica**.

## Parametri della texture dall'ACF ([[05-images-3.pdf#page=98|slide 98]])
| Parametro | Definizione | Significato |
|---|---|---|
| **Memoria direzionale** | $m_x,m_y$ tali che $r(m_x,0)=r(0,m_y)=0.5$ | **granularità**: texture **ruvida** → memoria **più corta** di una liscia |
| **Valori medi** | $\bar m=\sum_m\sum_n m\,r(m,n)$, $\bar n=\sum_m\sum_n n\,r(m,n)$ | |
| **Momenti** | $M_{pq}=\sum_m\sum_n(m-\bar m)^p(n-\bar n)^q\,r(m,n)$ | |

Momenti di ordine basso più usati: $M_{20},M_{02}$ → **spread dei profili**; $M_{11}$ → **cross-correlazione**; $M_{22}$ → **spread di secondo grado**.

## Qualità dell'ACF come descrittore ([[05-images-3.pdf#page=99|slide 99]])
**Facile e veloce** da calcolare, ma **non univoco**: texture **diverse** (anche se visivamente simili) possono avere ACF molto vicine. Esempio: due texture diverse con **la stessa statistica del secondo ordine**.

## ACF per la sintesi di texture ([[05-images-3.pdf#page=100|slide 100]] → [[05-images-3.pdf#page=102|slide 102]])
Metodo semplice di **sintesi**:

1. **Analisi e generazione del modello**
   - si calcola l'ACF e si genera un **filtro decorrelatore** $H_W(f_x,f_y)$;
   - si applica il filtro alla texture;
   - si misura l'**istogramma (PDF)** della texture decorrelata;
   - si **memorizzano** filtro e PDF (= il **modello**).
2. **Sintesi dal modello**
   - si genera **rumore bianco** a distribuzione uniforme;
   - si impone al rumore la **stessa PDF** del modello;
   - si impone la **stessa correlazione** del modello (filtro di correlazione).

```mermaid
graph LR
  subgraph Analisi
    A[Texture in ingresso] --> B[ACF] --> C[Filtro decorrelatore] --> D[Calcola PDF] --> E[Modello]
  end
  subgraph Sintesi
    F[Generatore rumore] --> G[Impone PDF] --> H[Filtro di correlazione] --> I[Texture in uscita]
  end
  E -.-> G
  E -.-> H
```

Il meccanismo è **troppo semplice** per buone texture; metodi più sofisticati usano gli stessi principi, es. **Portilla–Simoncelli** (imporre le statistiche su una **rappresentazione multi-scala**).

## Metodi basati su trasformata ([[05-images-3.pdf#page=103|slide 103]] → [[05-images-3.pdf#page=105|slide 105]])
- Le trasformate (DFT e altre) danno la **distribuzione di energia in frequenza**: si vede se l'immagine ha frequenze più alte/basse e le **direzioni dominanti**.
- Le texture producono **picchi in frequenza** in zone specifiche della trasformata.
- Per estrarre feature: si **suddivide il dominio trasformato in celle** e si calcola l'**energia di ogni cella** (somma dei moduli dei coefficienti).
- Solo una **piccola percentuale** di celle dà valori significativi: sono quelle **caratteristiche** della texture.
- Esempio con **trasformata di Gabor** (non trattata nel corso).
- **MPEG-7**: standard ISO di descrittori per archiviazione e ricerca **basata sul contenuto**; per le texture suggerisce **descrittori basati su Fourier**, con lo stesso concetto.

## Local Binary Patterns (LBP) ([[05-images-3.pdf#page=106|slide 106]])
Approccio **popolare e semplice**: analizza l'**intorno locale** dei pixel in piccole **celle** di texture. Algoritmo base in 5 passi:
1. si divide la texture in **celle** (es. $16\times16$ pixel);
2. per ogni pixel della cella si scorrono gli **8 vicini in senso orario**;
3. se il pixel **centrale è maggiore** del vicino si scrive **0**, altrimenti **1** (→ **parola di 8 bit** per pixel);
4. si calcola l'**istogramma normalizzato** delle parole sulla cella;
5. si **concatenano** gli istogrammi di tutte le celle.

## LBP: esempio ([[05-images-3.pdf#page=107|slide 107]])
Intorno $3\times3$ con centro $10$:

$$
\begin{matrix}5&3&20\\6&\mathbf{10}&9\\7&25&21\end{matrix}
$$

Si parte dal vicino in alto (freccia) e si va in senso orario: $3,20,9,21,25,7,6,5$. Risultato nella slide: **1 0 1 0 0 1 1 1 → 167**.

> [!warning] Convenzione di segno
> Il testo della slide dice "centro maggiore → 0, altrimenti 1", ma l'esempio ($1\,0\,1\,0\,0\,1\,1\,1$) corrisponde alla regola **opposta** (1 se il centro è **maggiore** del vicino): $10>3\to1$, $10<20\to0$, $10>9\to1$, $10<21\to0$, $10<25\to0$, $10>7\to1$, $10>6\to1$, $10>5\to1$. Con la regola scritta si otterrebbe il complemento ($01011000=88$). Ciò che conta è usare **sempre la stessa** convenzione.

Poi si ripete per ogni pixel della cella e si costruisce l'istogramma dei valori decimali.

## LBP: applicazione e varianti ([[05-images-3.pdf#page=108|slide 108]])
- I descrittori sono **pesanti** (ogni cella produce un istogramma da **256 bin**) e **difficili da interpretare**.
- Si usano come ingresso di **classificatori statistici** (SVM, reti neurali...).
- Varianti per ridurre la dimensione:
  - **dLBP**: solo i vicini **4-connessi** → parole da **4 bit**, istogrammi da **16 bin**;
  - **Uniform LBP**: considera separatamente i **pattern uniformi**, cioè con **non più di 2 transizioni** (1-0, 0-1).

## Istogrammi 2D: matrici di co-occorrenza ([[05-images-3.pdf#page=109|slide 109]])
Le texture sono pseudo-periodiche: hanno **pattern ripetitivi** che si individuano guardando la **probabilità congiunta** che due pixel, a una data **distanza** $r$ e **direzione** $\theta$, assumano una coppia di valori $(l_a,l_b)$:
$$
P(r,\theta,l_a,l_b)=\frac{\#\{\text{coppie }(u_1,u_2):\ d_\theta(u_1,u_2)=r\ \wedge\ u_1=l_a\ \wedge\ u_2=l_b\}}{\#\{\text{coppie }(u_1,u_2):\ d_\theta(u_1,u_2)=r\}}
$$
La distribuzione su tutte le coppie $(l_a,l_b)$ è una **PDF 2D** $f_{r,\theta}(l_a,l_b)$: nel dominio discreto è un **istogramma 2D** detto **matrice di co-occorrenza** (di dimensione $N\times N$, con $N$ = numero di valori possibili del pixel).

## Quanti dati? ([[05-images-3.pdf#page=110|slide 110]])
In linea di principio una matrice per **ogni** $r$ e **ogni** $\theta$. Esempio: 8 bpp ($N=256$), 18 angoli (ogni $20°$), 20 distanze (1–20):
$$
256\times256\times18\times20\approx23\times10^6\ \text{bin}
$$
**Troppi**: non si possono usare i bin come feature.

## Esempio di calcolo ([[05-images-3.pdf#page=111|slide 111]])
Immagine binaria $8\times8$ (2 livelli), distanza 1, orientamento $45°$: si contano le coppie di pixel, in tutto $7\times7=49$ coppie. Matrice (da normalizzare con $1/49$):

| | 0 | 1 |
|---|---|---|
| **0** | 19 | 4 |
| **1** | 4 | 22 |

Somma $=49$ ✓. La matrice rende evidente un **pattern diagonale** (strisce diagonali larghe 1 pixel).

## Riduzione delle matrici ([[05-images-3.pdf#page=112|slide 112]])
Si riduce quantizzando i parametri:
- **meno angoli** (es. ogni $45°$);
- **meno distanze** (range limitato, passo);
- **meno livelli** (es. 3 bit → matrici $8\times8$).

In ogni caso le matrici sono **molto sparse**: pochi valori significativi, a volte intere matrici irrilevanti (equidistribuite). Si estraggono **pochi parametri significativi** (tipicamente **momenti delle PDF**) invece delle matrici intere.

## Parametri di co-occorrenza ([[05-images-3.pdf#page=113|slide 113]])
| Parametro | Formula | Cosa dà |
|---|---|---|
| **Inerzia** | $I(r,\theta)=\sum_{l_a}\sum_{l_b}(l_a-l_b)^2f_{r,\theta}(l_a,l_b)$ | **un valore per matrice**: **granularità** a diverse distanze e orientamenti |
| **Media** | $\mu(r,l_a,l_b)=\dfrac1{N_\theta}\sum_\theta f_{r,\theta}(l_a,l_b)$ | **una matrice per distanza**: caratterizzazione di texture **isotrope** |
| **Spread** | $\eta(r,l_a,l_b)=\max_\theta f_{r,\theta}-\min_\theta f_{r,\theta}$ | una matrice per distanza: **dispersione** su tutti gli angoli, misura l'**estensione spaziale** della texture |

> [!example] Perché l'inerzia misura la granularità (non nelle slide)
> $(l_a-l_b)^2$ pesa molto le coppie con **grandi differenze**. Se la texture è **grossolana** (macchie uniformi), a distanza piccola i pixel sono simili: massa vicino alla diagonale → inerzia **bassa**. Se è **fine**, i pixel vicini differiscono: massa lontana dalla diagonale → inerzia **alta**.

## Autoverifica
> [!question]- Cos'è una texture? Perché si "analizza" invece di "rilevarla"?
> Disposizione spaziale di colori con regolarità. Non la si rileva come un edge: serve a caratterizzare (omogeneità), trovare anomalie, classificare, sintetizzare.

> [!question]- Cos'è un texel? Differenza tra texture artificiali e naturali?
> La patch minima che contiene l'informazione di texture (come il periodo di un segnale periodico), non univoca. Artificiali: più regolari; naturali: più stocastiche.

> [!question]- Come si calcola l'ACF e cosa si ricava?
> $m_2(k,l)=\sum_m\sum_n u(m,n)u(m+k,n+l)$, normalizzata per $m_2(0,0)$. Memoria direzionale (shift a cui $r=0.5$): granularità, più corta se ruvida. Momenti $M_{pq}$ (spread, cross-correlazione). Facile ma non univoca.

> [!question]- Come si sintetizza una texture con l'ACF?
> Analisi: ACF → filtro decorrelatore → PDF del risultato; modello = filtro + PDF. Sintesi: rumore bianco uniforme → impongo la PDF → filtro che impone la correlazione. Troppo semplice; Portilla–Simoncelli lavora su una rappresentazione multi-scala.

> [!question]- Perché la DFT serve per le texture?
> Le texture danno picchi di energia in zone specifiche della trasformata: si divide il dominio in celle e si usa l'energia di ogni cella come feature; solo poche celle sono significative (usato anche in MPEG-7).

> [!question]- Calcola e descrivi l'LBP. Svantaggi e varianti?
> Cella → per ogni pixel confronto con 8 vicini in senso orario → parola di 8 bit → istogramma normalizzato (256 bin) → concatenazione. Pesante e poco interpretabile, si dà in pasto a SVM/reti. Varianti: dLBP (4 vicini, 16 bin), uniform LBP (≤ 2 transizioni).

> [!question]- Cos'è la matrice di co-occorrenza? Perché si estraggono parametri?
> Istogramma 2D della probabilità che due pixel a distanza $r$ e direzione $\theta$ valgano $(l_a,l_b)$. Per ogni $(r,\theta)$ una matrice $N\times N$: con 256 livelli, 18 angoli e 20 distanze sono $\approx23\cdot10^6$ bin. Si riduce quantizzando e si usano parametri (inerzia, media, spread).
