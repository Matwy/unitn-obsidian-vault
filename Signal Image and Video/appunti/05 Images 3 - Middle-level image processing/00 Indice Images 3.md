---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Images 3 – Middle-level image processing

Slide: [[05-images-3.pdf]] (120 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa devi già sapere
> - Da [[00 Indice Images 1|Images 1]]: **convoluzione 2D**, kernel FIR, **separabilità**, FT 2D e contenuto in frequenza di un'immagine
> - Da [[00 Indice Images 2|Images 2]]: **LPF gaussiano**, **HPF**, **istogramma**, soglia (thresholding), filtri rank-order
> - Un minimo di probabilità: **PDF**, probabilità congiunta, **autocorrelazione**
>
> Si passa dai **pixel** a una descrizione fatta di **oggetti**: meno dati, più significato.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Middle-level processing e descrittori]] | 2–10 |
| 2 | [[02 Edge detection - gradiente, LoG e Canny]] | 11–30 |
| 3 | [[03 Rappresentazione e descrizione dei contorni]] | 31–45 |
| 4 | [[04 Segmentazione - clustering e split&merge]] | 46–66 |
| 5 | [[05 Segmentazione - region growing e watershed]] | 67–75 |
| 6 | [[06 Rappresentazione e descrizione delle regioni]] | 76–86 |
| 7 | [[07 Texture - modelli statistici]] | 87–113 |
| 8 | [[08 Texture - modelli strutturali]] | 114–119 |
| ★ | [[99 Formulario e domande Images 3]] | 120 + ripasso |

## Mappa della sezione
```mermaid
graph LR
  M[Middle-level<br/>pixel → descrittori] --> C[Contorni]
  M --> R[Regioni]
  M --> T[Texture]
  M --> S[Strutture]
  C --> C1[Edge detection<br/>Sobel, LoG, Canny]
  C --> C2[Rappresentazione<br/>Freeman, poligonale, spline]
  C --> C3[Feature<br/>concavità, buchi, angoli]
  R --> R1[Segmentazione<br/>clustering, split&merge,<br/>region growing, watershed]
  R --> R2[Rappresentazione<br/>bounding box, contorno]
  R --> R3[Feature<br/>area, centroide, momenti]
  T --> T1[Statistici<br/>ACF, DFT, LBP,<br/>co-occorrenza]
  T --> T2[Strutturali<br/>primitive + regole]
```

## Il filo logico in 6 righe
1. Il **middle-level processing** converte l'immagine in rappresentazioni **semanticamente più ricche** (oggetti descritti da forma, colore, texture) senza ancora sapere **cosa** sia un oggetto. Ogni descrittore passa per **detection → representation → feature extraction**.
2. I **contorni** si trovano con l'**edge detection**: **gradiente** (Prewitt, Sobel: veloce ma contorni spessi e deboli persi), **Laplaciano** (zero-crossing, **LoG** = gaussiano + Laplaciano: contorni sottili ma costoso), **Canny** (5 passi, il migliore, più parametri).
3. La mappa binaria degli edge diventa una **curva** con il **codice di Freeman** (3 bit per passo, serve l'**8-connettività** e contorni sottili) oppure con approssimazioni **poligonali** o **spline**; si descrive poi con **feature** (lunghezza, chiusura, angoli, concavità).
4. Le **regioni** si ottengono con la **segmentazione**, problema **mal posto** (sovra- e sotto-segmentazione): **K-means**, **split&merge** (quadtree + RAG), **region growing** (semi), **watershed** (bacini sul gradiente).
5. Una regione si rappresenta con **bounding box** binarizzato o con il **contorno** e si descrive con **area, perimetro, centroide, fattore di forma, proiezioni, momenti** (centrali, normalizzati, **di Hu**).
6. Le **texture** non si "rilevano" ma si **analizzano**: modelli **statistici** (autocorrelazione, DFT, **LBP**, **matrici di co-occorrenza**) e **strutturali** (primitive + regole di replicazione, anche stocastiche); servono per segmentare, classificare, trovare difetti e **sintetizzare**.
