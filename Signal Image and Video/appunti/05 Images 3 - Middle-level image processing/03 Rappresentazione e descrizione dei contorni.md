---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Rappresentazione e descrizione dei contorni
Slide: [[05-images-3.pdf#page=31|slide 31]] → [[05-images-3.pdf#page=45|slide 45]] · [[00 Indice Images 3|↑ Indice]]

## Dall'edge map alla curva ([[05-images-3.pdf#page=31|slide 31]])
- Gli edge detector producono **immagini binarie**: non sono ancora una vera **rappresentazione di contorno**.
- Serve estrarre le **catene di contorno** come **curve 2D**, con algoritmi che **seguono** sequenze di punti connessi.
- L'algoritmo più noto è il **codice a catena di Freeman**.

## Connettività ([[05-images-3.pdf#page=32|slide 32]] → [[05-images-3.pdf#page=33|slide 33]])
Dato un pixel A:
- **4-connessi**: i vicini in direzione **orizzontale e verticale**;
- **8-connessi**: i vicini in direzione **orizzontale, verticale e diagonale**.

> [!important] Regola standard
> **8-connettività per i contorni**, **4-connettività per le regioni**. Così non ci sono **ambiguità** nel definire il bordo di una regione (un contorno diagonale resta connesso, una regione diagonale no).

## Codice a catena di Freeman ([[05-images-3.pdf#page=34|slide 34]])
Estrae un contorno da una catena **8-connessa** di punti di edge.
- Da un punto di edge ci si sposta al successivo (se c'è) lungo una delle **8 direzioni**.
- Ogni direzione ha un **codice** (8 direzioni → **3 bit**).
- Partendo da un punto, la catena è la **sequenza dei codici** di direzione.
- Costo: **$3N$ bit**, con $N$ lunghezza del contorno in pixel.

## Esempio ([[05-images-3.pdf#page=35|slide 35]])
Codici (convenzione della slide, in ordine da 0 a 7; coordinate (riga, colonna)):

| Codice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Binario | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| Spostamento (riga, col) | (−1,0) su | (−1,1) | (0,1) destra | (1,1) | (1,0) giù | (1,−1) | (0,−1) sinistra | (−1,−1) |

- Edge 1 (giallo) da $(1,1)$: `010, 011, 101, 011, 010, 001, 001, 010, 010, 001, 001`.
- Edge 2 (blu) da $(3,9)$: `100, 101`.
- In caso di **biforcazioni** si segue per prima la direzione col **codice più basso**.

## Pseudo-codice ([[05-images-3.pdf#page=36|slide 36]])
```c
int dir[8][2] = ((-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)) // direzioni
int codes[8] = 0,1,2,3,4,5,6,7                                         // codici Freeman
bool edges[N][M]                                                       // edge map binaria

func Freeman(int n, int m, bool edges[][]) {      // ricorsiva
  edges[n][m] = 0                                 // cancella il punto dalla edge map
  for d in 0...7 {                                // scansiona le direzioni
    if (edges[n+dir[d][0]][m+dir[d][1]] != 0) {   // trovato il punto successivo
      output(code[d])                             // emette il codice
      Freeman(n+dir[d][0], m+dir[d][1], edges)    // ricorsione sul nuovo punto
      return
    }
  }
}
load(edges)
for n in ks...N-1 { for m in ls...M-1 {           // scansione raster
  if (edges[n][m] != 0) Freeman(n, m, edges)      // lancia Freeman sul primo edge trovato
}}
```
Cancellando i punti già visitati ogni punto è emesso una volta sola.

## Il problema dei contorni spessi ([[05-images-3.pdf#page=37|slide 37]] → [[05-images-3.pdf#page=38|slide 38]])
- Con contorni **spessi** ci sono **ambiguità** nel seguire il percorso: i contorni risultano **frammentati, replicati** o con **percorsi contorti**.
- Se l'edge detector produce edge spessi, bisogna **assottigliarli** (*thinning*) **prima** del chain code.
- Esistono molti algoritmi (parola chiave "edge thinning"); non sono trattati nel corso.

## Altre rappresentazioni: approssimate ([[05-images-3.pdf#page=39|slide 39]])
Alternative al chain code che descrivono la curva in modo **approssimato**:
- approssimazione **lineare a tratti** (poligonale) e **polinomiale a tratti** (spline);
- rappresentazione più **compatta** (si memorizza solo un **sottoinsieme** di punti) **MA** la curva ricostruita **non coincide** con l'originale;
- interpolazione lineare e spline danno rappresentazioni **vettoriali**, molto usate in **computer graphics e CAD**.

| | Chain code | Poligonale / spline |
|---|---|---|
| Fedeltà | **esatta** | **approssimata** |
| Dati | $3N$ bit | **meno** (solo alcuni punti) |
| Tipo | raster | **vettoriale** |

## Interpolazione lineare a tratti ([[05-images-3.pdf#page=40|slide 40]])
Algoritmo **ricorsivo**:
1. data una curva dal punto A al punto B, la si approssima con il **segmento AB**;
2. si chiama C il punto della curva a **massima distanza** dal segmento AB;
3. se la distanza di C da AB **supera una soglia TH**, si sostituisce AB con la **poligonale ACB**;
4. si applicano **ricorsivamente** i passi 2 e 3 su AC e CB.

La soglia TH controlla il compromesso **accuratezza ↔ numero di vertici**.

## Interpolazione spline ([[05-images-3.pdf#page=41|slide 41]])
- Interpolazione **polinomiale a tratti**: un po' più complessa, ma approssimazioni più **graziose**.
- Ogni segmento è approssimato da una **curva parametrica polinomiale** di dato grado (tipicamente **cubica**).
- Difficoltà: trovare le curve migliori. Non bastano i **punti di taglio**, servono anche i **parametri** delle curve.
- Una possibilità: controllare la **curvatura locale** imponendo le **derivate di ordine N** nei nodi.

## Feature dei contorni ([[05-images-3.pdf#page=42|slide 42]])
Dopo l'estrazione l'immagine è un **insieme di curve**. Si associa a ogni curva un insieme di **feature** che ne sintetizza le caratteristiche. Obiettivo: un **insieme minimo** di parametri che descrivano in modo significativo l'immagine, **rispetto all'applicazione**.

## Esempio: biscotti su un nastro ([[05-images-3.pdf#page=43|slide 43]] → [[05-images-3.pdf#page=44|slide 44]])
Un nastro trasportatore porta biscotti: si vuole **distinguere i tipi** e controllare se ogni pezzo è **intatto o rotto**. Servono un **modello** degli oggetti e dei parametri, e un **confronto** col dato a runtime.

| Modello | Concavità | Buchi | Forma (ovale=0, tonda=1) | Vettore |
|---|---|---|---|---|
| Biscotto 1 | 1 | 3 | ovale (0) | $(1,3,0)$ |
| Biscotto 2 | 0 | 1 | tonda (1) | $(0,1,1)$ |
| Oggetto **anomalo** | 3 | 2 | 1 | $(3,2,1)$ → non corrisponde a nessun modello (rotto) |

## Esempi di feature ([[05-images-3.pdf#page=45|slide 45]])
- **lungo / corto** (lunghezza)
- **lineare / curvo**
- **frastagliato / liscio**
- **chiuso / aperto**
- **convesso / concavo** (numero di concavità)
- **con angoli / arrotondato** (numero di angoli)

Ogni feature si esprime con valori **numerici** o **booleani**. Applicazioni diverse richiedono feature diverse.

## Autoverifica
> [!question]- Perché 8-connettività per i contorni e 4 per le regioni?
> Per evitare ambiguità nel definire il bordo di una regione: un contorno diagonale resta connesso con 8-connettività, mentre una regione è definita con 4-connettività, così contorno e regione sono complementari senza sovrapposizioni.

> [!question]- Come funziona il codice di Freeman? Quanti bit servono?
> Da un punto di edge si passa al successivo 8-connesso e si registra il codice di direzione (0–7, 3 bit). Il contorno è la sequenza di codici dal punto iniziale: $3N$ bit per $N$ pixel. Con biforcazioni si segue il codice più basso.

> [!question]- Perché i contorni spessi sono un problema per il chain code?
> Ci sono ambiguità sui percorsi: i contorni vengono frammentati, replicati o seguono percorsi contorti. Bisogna fare thinning prima.

> [!question]- Descrivi l'approssimazione poligonale ricorsiva. Differenza rispetto alle spline?
> Segmento AB, punto C a distanza massima dalla curva; se la distanza supera TH si usa ACB e si ricorre su AC e CB. Le spline usano polinomi (cubici) a tratti: più lisce ma serve trovare anche i parametri delle curve, non solo i punti di taglio.

> [!question]- Che feature si usano per i contorni e a cosa servono?
> Lunghezza, linearità, frastagliatura, chiusura, concavità, angoli... Sintetizzano la curva con pochi numeri per confrontarla con un modello (es. controllo di prodotti su un nastro).
