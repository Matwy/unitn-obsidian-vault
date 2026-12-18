---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Edge detection: gradiente, LoG e Canny
Slide: [[05-images-3.pdf#page=11|slide 11]] → [[05-images-3.pdf#page=30|slide 30]] · [[00 Indice Images 3|↑ Indice]]

## Contorni ([[05-images-3.pdf#page=11|slide 11]] → [[05-images-3.pdf#page=12|slide 12]])
L'**espressività** dei contorni nel rappresentare la natura degli oggetti è evidente. Il processo ha 3 fasi:
1. **Edge detection**: immagine (grigi o colore) → **mappa binaria** di edge.
2. **Contour extraction**: si scorrono i punti di edge trovati per creare **catene connesse** (curve).
3. **Feature extraction**: si associano **parametri** a ogni catena.

## Edge detection: idea ([[05-images-3.pdf#page=13|slide 13]])
- Gli **edge** sono **variazioni ripide** di luminanza/colore, presenti ai **bordi degli oggetti**.
- Una variazione ripida = **alte frequenze spaziali** → si rivelano con **filtri di gradiente** (passa-alto).
- Su una scanline $i(x,y_0)$ l'edge è un **massimo** della derivata prima $\partial i/\partial x$.

## Matematica di base ([[05-images-3.pdf#page=14|slide 14]])
Derivata direzionale lungo il versore $\vec r$ di angolo $\theta$:
$$
D_{\vec r}\,i(x,y)=\nabla i\cdot\vec r=\frac{\partial i}{\partial x}\frac{\partial x}{\partial r}+\frac{\partial i}{\partial y}\frac{\partial y}{\partial r}=i_x\cos\theta+i_y\sin\theta
$$
È **massima** quando $\vec r$ è **perpendicolare** al contorno. Imponendo $\frac{\partial}{\partial\theta}D_{\vec r}i=-i_x\sin\theta+i_y\cos\theta=0$ si ottengono:
$$
\theta_n=\arctan\frac{i_y}{i_x}\quad\text{(direzione)}\qquad
|\nabla i(x,y)|=\sqrt{i_x^2+i_y^2}\quad\text{(intensità)}
$$

## Operatori di gradiente (quadratici) ([[05-images-3.pdf#page=15|slide 15]])
Per trovare i punti di edge:
1. si calcolano le **derivate parziali** lungo due direzioni ortogonali (di solito $x,y$);
2. si calcola il **modulo** del vettore $(i_x,i_y)$;
3. si fa **thresholding** per selezionare i massimi locali.

Le derivate si realizzano con **FIR direzionali**:

| Filtro | Kernel (derivata lungo una direzione) | Kernel (ortogonale) |
|---|---|---|
| **Prewitt** | $\begin{bmatrix}1&1&1\\0&0&0\\-1&-1&-1\end{bmatrix}$ | $\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}$ |
| **Sobel** | $\begin{bmatrix}1&2&1\\0&0&0\\-1&-2&-1\end{bmatrix}$ | $\begin{bmatrix}1&0&-1\\2&0&-2\\1&0&-1\end{bmatrix}$ |

## Denoising nel gradiente ([[05-images-3.pdf#page=16|slide 16]])
- Il gradiente **enfatizza anche il rumore** → **falsi edge**.
- Prewitt e Sobel riducono l'effetto con un **LPF "nascosto"** nel kernel.
- Il **Sobel è separabile**:
$$
\begin{bmatrix}1&2&1\\0&0&0\\-1&-2&-1\end{bmatrix}
=\begin{bmatrix}1\\0\\-1\end{bmatrix}*\begin{bmatrix}1&2&1\end{bmatrix}
$$
  HPF (derivata) lungo $y$, **LPF gaussiano semplice** lungo la direzione ortogonale $x$.
- L'LPF **non peggiora** il rivelatore (i picchi restano) ma toglie un po' di rumore.

## Sobel: esempio e pseudo-codice ([[05-images-3.pdf#page=17|slide 17]] → [[05-images-3.pdf#page=18|slide 18]])
Esempio: derivata in $x$, derivata in $y$, **modulo**.
```c
int img[N][M], edges[N][M]            // ingresso, uscita
int grad_x[N][M], grad_y[N][M]        // gradienti direzionali
int kernel_x = [[1,2,1],[0,0,0],[-1,-2,-1]]   // Sobel
int kernel_y = [[1,0,-1],[2,0,-2],[1,0,-1]]   // Sobel
load(img)
grad_x = convolve(img, kernel_x)
grad_y = convolve(img, kernel_y)
for n in 0...N-1 { for m in 0...M-1 {
  tmp = grad_x[n][m]^2 + grad_y[n][m]^2     // modulo al quadrato
  if (tmp > THR) edges[n][m] = 1 else edges[n][m] = 0   // soglia
}}
```
Si confronta il modulo **al quadrato** con la soglia: si evita la radice.

## Operatori di gradiente: pro e contro ([[05-images-3.pdf#page=19|slide 19]])
| PRO | CONTRO |
|---|---|
| facili da implementare | rivelano a fatica i contorni **deboli** |
| complessità limitata (due FIR $3\times3$) | contorni **spessi** e **disconnessi** (dipende dalla soglia) |
| abbastanza accurati se l'immagine non è troppo rumorosa | **localizzazione** imprecisa |

## Il problema della derivata prima ([[05-images-3.pdf#page=20|slide 20]])
Se la variazione di contrasto **non è ripida**, il picco della derivata è **basso e largo**:
- **soglia alta** → i contorni **deboli** non vengono rilevati;
- **soglia bassa** → contorni **spessi** (troppi punti attorno al contorno).

## Derivata seconda (Laplaciano) ([[05-images-3.pdf#page=21|slide 21]])
Si usa la **derivata seconda**: il massimo della derivata prima diventa uno **zero** della seconda, in corrispondenza del **punto di flesso** della funzione immagine.
- Si cercano gli **zero-crossing** (che sono **unici**) invece dei massimi locali.
- Funziona sia per contorni **netti** sia **deboli**.

## Operatore LoG ([[05-images-3.pdf#page=22|slide 22]] → [[05-images-3.pdf#page=23|slide 23]])
- La derivata seconda è **ancora più sensibile al rumore** → molti zero-crossing spuri.
- Soluzione: **denoising intenso** (LPF forte) **prima** del Laplaciano. Non compromette la rivelazione perché gli **zero-crossing sopravvivono** al filtraggio passa-basso.
- La cascata **LPF gaussiano + Laplaciano** è il filtro **LoG** (Laplacian of Gaussian) di **Marr e Hildreth**.

```mermaid
graph LR
  A[Immagine] --> B[GLP<br/>gaussiano passa-basso]
  B --> C["Laplaciano ∇²f"]
  C --> D[Zero-crossing<br/>detector]
  D --> E[Edge map]
```

$$
h_{GLP}(m,n)=\frac{1}{2\pi\sigma^2}e^{-\frac{m^2+n^2}{2\sigma^2}}\qquad
h_{LoG}(m,n)=C\left[1-\frac{m^2+n^2}{\sigma^2}\right]e^{-\frac{m^2+n^2}{2\sigma^2}}
$$
(la formula è quella scritta nella slide; $C$ è una costante di normalizzazione). Poiché GLP e Laplaciano sono **lineari**, si **fondono** in un unico filtro.

## LoG: complessità ([[05-images-3.pdf#page=24|slide 24]])
- Il LoG è detto anche **funzione a cappello messicano** (*Mexican hat*).
- Richiede **kernel molto grandi** ($31\times31$ o più) → costo molto più alto di Sobel.
- Per la binarizzazione si tengono solo gli **zero significativi**, in base alla **derivata prima sogliata**.

Esempio: [[05-images-3.pdf#page=25|slide 25]].

## Operatori Laplaciani: pro e contro ([[05-images-3.pdf#page=26|slide 26]])
| PRO | CONTRO |
|---|---|
| buona **localizzazione** | **costosi** |
| contorni **sottili** | tendono ad **arrotondare** ogni forma (forte GLP) |
| buona **continuità** delle linee | creano piccoli **artefatti** |
| abbastanza **robusti al rumore** | |

## Canny ([[05-images-3.pdf#page=27|slide 27]])
**John Canny** ha affrontato l'edge detection **ottimo** in modo formale. Un rivelatore ottimo deve avere:
- **bassa mancata rivelazione**: trovare più edge reali possibile;
- **buona localizzazione**: individuare il **centro** dell'edge;
- **basso tasso di falsi edge**: ogni edge marcato **una volta sola**, il rumore non crea falsi edge.

Canny ottimizza un **funzionale** (somma di 4 termini esponenziali). Nelle implementazioni reale l'ottimizzazione è **approssimata** da una sequenza di filtri tradizionali.

## Canny: i 5 passi ([[05-images-3.pdf#page=28|slide 28]])
```mermaid
graph TD
  A[1. Filtro gaussiano<br/>FIR 5×5] --> B[2. Gradiente x,y tipo Sobel<br/>intensità + angolo in 4 direzioni]
  B --> C[3. Non-maximum suppression<br/>thinning]
  C --> D[4. Doppia soglia<br/>strong / weak / soppressi]
  D --> E[5. Edge tracking per isteresi]
```

1. **Filtro gaussiano** per togliere rumore (tipico FIR $5\times5$).
2. **Gradienti** lungo $x$ e $y$ (come Sobel): a ogni punto si associano **intensità** e **angolo**, quantizzato su **4 direzioni**.
3. **Non-maximum suppression**: una specie di **thinning**; l'intensità si confronta con i vicini **lungo la direzione dell'edge** e si tiene solo il punto con gradiente **maggiore**.
4. **Doppia soglia**: i pixel sono **strong edge**, **weak edge** o **soppressi** a seconda di una soglia **bassa** e una **alta**.
5. **Isteresi**: un weak edge è **conservato** solo se è **8-connesso** ad almeno uno strong.

Esempio: [[05-images-3.pdf#page=29|slide 29]].

## Canny: pro e contro ([[05-images-3.pdf#page=30|slide 30]])
| PRO | CONTRO |
|---|---|
| **ottima** localizzazione | **molti parametri/soglie** |
| contorni **sottili** | relativamente **complesso** |
| alta continuità, **anche per i contorni deboli** | |
| **molto resistente** al rumore | |

## Confronto dei tre approcci
| | Gradiente (Sobel) | LoG | Canny |
|---|---|---|---|
| Derivata | prima | seconda | prima + non-max suppression |
| Cerca | massimi del modulo | zero-crossing | massimi, con isteresi |
| Spessore | spesso | sottile | sottile |
| Contorni deboli | persi | ok | ok (isteresi) |
| Rumore | sensibile | abbastanza robusto | molto robusto |
| Costo | basso | alto (kernel $\ge31\times31$) | medio-alto |

## Autoverifica
> [!question]- Perché le alte frequenze servono a trovare gli edge? Come si calcolano modulo e direzione del gradiente?
> Un edge è una variazione ripida, quindi alta frequenza spaziale. Il modulo è $\sqrt{i_x^2+i_y^2}$, la direzione $\arctan(i_y/i_x)$ (perpendicolare al contorno).

> [!question]- Perché il Sobel è meno sensibile al rumore del gradiente semplice? È separabile?
> Il kernel contiene un LPF gaussiano $[1\ 2\ 1]$ lungo la direzione ortogonale alla derivata, quindi smussa il rumore senza compromettere il picco. È separabile: derivata $[1\ 0\ -1]^T$ per LPF $[1\ 2\ 1]$.

> [!question]- Perché i gradienti danno contorni spessi o mancano quelli deboli?
> Se la variazione non è ripida il picco della derivata è basso e largo: con soglia alta lo perdo, con soglia bassa prendo molti punti attorno al contorno.

> [!question]- Cos'è il LoG e perché si fa un denoising prima?
> Cascata di LPF gaussiano e Laplaciano (cappello messicano, Marr-Hildreth). Si cercano gli zero-crossing della derivata seconda, unici e ben localizzati. Il Laplaciano amplifica il rumore, quindi serve un LPF forte; gli zero-crossing sopravvivono al LPF.

> [!question]- Descrivi i 5 passi di Canny. Cosa sono NMS e isteresi?
> Gaussiano, gradiente (intensità + angolo su 4 direzioni), non-maximum suppression (si tiene solo il massimo lungo la direzione dell'edge: contorni sottili), doppia soglia (strong/weak), isteresi (weak tenuti solo se 8-connessi a uno strong, per la continuità).

> [!question]- Pro e contro di gradiente, Laplaciano e Canny?
> Gradiente: semplice ma spesso, impreciso, deboli persi. Laplaciano: sottile e continuo ma costoso e arrotonda. Canny: il migliore ma complesso e con molti parametri.
