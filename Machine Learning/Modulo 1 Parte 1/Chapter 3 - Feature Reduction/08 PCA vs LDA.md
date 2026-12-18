---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 08 – PCA vs LDA: esempi
Slide: [[Machine Learning-Chapter-3.pdf#page=57|slide 57]] → [[Machine Learning-Chapter-3.pdf#page=60|slide 60]] · [[00 Indice Chapter 3|↑ Indice]]

## Esempio 1 ([[Machine Learning-Chapter-3.pdf#page=57|slide 57]])
Due classi in 2-D (cerchi rossi e croci blu), entrambe **allungate lungo la diagonale** a 45° e affiancate.
- **PCA**: la prima componente è la diagonale (direzione di massima varianza **complessiva**). Proiettando su di essa gli istogrammi delle due classi si **sovrappongono quasi completamente**: PCA ha scelto la direzione lungo cui le classi sono allungate, non quella lungo cui sono affiancate.
- **LDA**: la direzione (linea tratteggiata verde) è quasi **ortogonale** alla diagonale. Gli istogrammi delle due classi proiettate sono **ben separati**.

## Esempio 2 ([[Machine Learning-Chapter-3.pdf#page=58|slide 58]])
Stesso schema con classi disposte diversamente (una in basso a sinistra, una in alto a destra, entrambe allungate a 45°).
- **PCA** proietta di nuovo sulla diagonale: gli istogrammi si sovrappongono parzialmente.
- **LDA** trova una direzione quasi orizzontale: istogrammi separati.

> [!important] La lezione dei due esempi
> **La direzione di massima varianza non è, in generale, la direzione di massima separabilità.** PCA massimizza la varianza *totale*, che è dominata dalla dispersione *interna* alle classi quando queste sono allungate. LDA divide esplicitamente per la dispersione intra-classe ($S_W$) e cerca solo la dispersione *tra* classi ($S_B$).

## Esempio 3: immagine da telerilevamento ([[Machine Learning-Chapter-3.pdf#page=59|slide 59–60]])
Un'immagine iperspettrale (molte bande spettrali = molte feature per pixel), con equalizzazione dell'istogramma per la visualizzazione.
- **Slide 59 – le prime 6 bande PCA**: la prima componente contiene quasi tutta l'informazione visiva (l'immagine "sembra" una foto in bianco e nero); le componenti successive contengono sempre meno struttura e sempre più **rumore** (le ultime sono granulose). Conferma: pochi autovalori grandi = segnale, il resto = rumore.
- **Slide 60 – le 6 bande LDA**: ogni banda evidenzia **contrasti tra classi** (es. vegetazione vs edifici vs strade), anche dove la PCA mostrava solo rumore. LDA usa le etichette delle classi di copertura del suolo e produce feature pensate per **distinguerle**.

## Tabella di confronto
| | PCA | LDA |
|---|---|---|
| Supervisionata? | **No** | **Sì** |
| Obiettivo | minimo errore di ricostruzione / massima varianza | massima separabilità (Fisher) |
| Matrice da diagonalizzare | $S$ (scatter totale) | $S_W^{-1}S_B$ |
| Numero max di componenti utili | $n$ (tutte, ordinate per $\lambda$) | $C-1$ (rango di $S_B$) |
| Quando funziona bene per classificare | se la varianza è dominata dalla differenza tra classi | sempre che $S_W$ sia invertibile ($N>n$) e le classi siano ~unimodali |
| Rischi | scarta direzioni a bassa varianza ma discriminanti | overfitting se $N$ piccolo; al più $C-1$ feature; ipotesi implicita di classi Gaussiane con stessa $\Sigma$ |
| Usi tipici | compressione, denoising, visualizzazione, pre-processing | riduzione prima di un classificatore |

> [!tip] Da saper dire all'orale
> "PCA e LDA sono entrambe trasformazioni lineari $\mathbf{y}=\Phi^t\mathbf{x}$ ottenute da un problema agli autovalori, ma PCA diagonalizza la scatter matrix totale (non usa le classi, conserva la varianza), LDA diagonalizza $S_W^{-1}S_B$ (usa le classi, conserva la separabilità). Con classi allungate nella stessa direzione PCA proietta lungo l'allungamento e le confonde; LDA proietta ortogonalmente e le separa."

> [!tip] In pratica si usano insieme
> Quando $N<n$ (poche immagini, tanti pixel: es. riconoscimento volti), $S_W$ è singolare e LDA non si può applicare direttamente. Si fa prima **PCA** per ridurre a $m<N$ dimensioni, poi **LDA** nello spazio ridotto ("Fisherfaces"). Non è nelle slide, ma collega bene i due metodi all'Hughes effect.

## Autoverifica
> [!question]- Perché nell'esempio 1 la PCA fallisce e la LDA no?
> Le classi sono allungate lungo la stessa diagonale: la varianza totale massima è lungo l'allungamento, dove le classi si sovrappongono. LDA divide per $S_W$ e trova la direzione quasi ortogonale, dove le medie sono lontane rispetto alla dispersione.

> [!question]- Cosa si vede nelle bande PCA di un'immagine iperspettrale?
> Le prime contengono il segnale, le ultime rumore: pochi autovalori grandi.

> [!question]- Perché LDA produce al massimo $C-1$ bande?
> Perché $S_B$ ha rango ≤ $C-1$, quindi $S_W^{-1}S_B$ ha al più $C-1$ autovalori non nulli.

> [!question]- Quando conviene PCA anche per classificare?
> Quando la differenza tra classi domina la varianza totale, oppure come pre-riduzione prima di LDA quando $N<n$.
