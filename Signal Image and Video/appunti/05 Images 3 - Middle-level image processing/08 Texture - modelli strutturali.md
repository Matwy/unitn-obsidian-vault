---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 08 – Texture: modelli strutturali
Slide: [[05-images-3.pdf#page=114|slide 114]] → [[05-images-3.pdf#page=119|slide 119]] · [[00 Indice Images 3|↑ Indice]]

## Idea ([[05-images-3.pdf#page=114|slide 114]])
Nei **modelli strutturali** si identificano i **texel** e la loro **organizzazione spaziale** in modo più **deterministico**. Servono:
- alcune **primitive**: pattern 2D (patch di pixel o strutture geometriche);
- un insieme di **regole** per **replicarle** e **posizionarle** nello spazio. Le regole possono essere **strettamente deterministiche** (una data periodicità) o **pseudo-casuali** (perturbazioni stocastiche di una regola deterministica).

Queste descrizioni si traducono facilmente in un **linguaggio formale** (una **grammatica**). Proprietà interessante: si usano direttamente per la **sintesi** (basta **applicare le regole alle primitive**).

## Esempio semplice ([[05-images-3.pdf#page=115|slide 115]])
- Primitiva $b$: un cerchio blu.
- Regola $S\to b\ \text{lf}\ S$: $S$ è uguale a $S$ con la primitiva $b$ **a sinistra** (regola **ricorsiva**).

Partendo da $S=\emptyset$: iter 0 → vuoto; iter 1 → $\circ$; iter 2 → $\circ\ \circ$; ...; iter $N$ → $N$ cerchi in fila. Si crea una **replica infinita** di $b$.

## Estensione 2D ([[05-images-3.pdf#page=116|slide 116]])
Per pattern 2D si aggiungono regole. Seconda primitiva $c$: una stella rossa.

| Regola | Significato | Effetto |
|---|---|---|
| **2** $d\to c\ \text{up}\ a$ | $d$ = $c$ sopra $a$ (**non ricorsiva**) | definisce una nuova **primitiva composta** $d$ |
| **3** $S\to d\ \text{lf}\ S$ | $S$ con $d$ a sinistra (**ricorsiva**) | **replicazione orizzontale** |
| **4** $S\to S\ \text{dw}\ S$ | $S$ con $S$ sotto (**ricorsiva**) | **replicazione verticale** |

Applicando in sequenza le regole 2, 3, 4 si ottiene un **reticolo** di coppie stella/cerchio.

> [!info] Nota
> Nella slide la regola 2 è scritta con un simbolo $a$ che sembra indicare la primitiva del cerchio $b$ dell'esempio precedente: l'idea è comunque "primitiva $c$ sopra una primitiva già definita".

## Regole deterministiche vs stocastiche ([[05-images-3.pdf#page=117|slide 117]])
- Con **primitive fisse** e **regole deterministiche** si ottengono pattern **periodici**.
- Le texture **naturali** sono più **stocastiche** (pietra, legno): per questo sembrano più **realistiche**.
- Nei modelli strutturali si ottiene lo stesso effetto introducendo **perturbazioni casuali** nelle regole: es. il posizionamento entro un **intervallo** dato, con variazioni distribuite in un modo prefissato.
- Esempio: $S\to b\ \text{lf}^*\ S$, dove $\text{lf}^*$ = "replica a sinistra con **shift casuale**": $\circ\ \ \circ\circ\ \circ\circ\circ\ \ \circ\ \circ\ \circ\dots$

## Il problema delle texture reali ([[05-images-3.pdf#page=118|slide 118]])
Con pattern reali non è così semplice: possono esserci **problemi di allineamento**. Regole di posizionamento sofisticate considerano **vincoli aggiuntivi**, come la **minimizzazione delle distorsioni ai bordi**.

| Strategia | Risultato |
|---|---|
| replicazione su **griglia fissa** | giunzioni visibili, bordi non allineati |
| replicazione con **vincoli di bordo** | transizioni tra texel più naturali |

## Approccio della computer graphics ([[05-images-3.pdf#page=119|slide 119]])
- Le texture si sintetizzano con **più approcci**, a seconda dell'obiettivo.
- Si sviluppano **tecniche specifiche** per texture **realistiche di un dato tipo**, non riutilizzabili per altri scopi: es. un prato si può modellare con **ogni singolo filo d'erba come oggetto 3D**.
- Tecniche più generali usano metodi **stocastici o deterministici** (tipicamente per **viste lontane**, dove i dettagli non si percepiscono).

## Statistici vs strutturali
| | Statistici | Strutturali |
|---|---|---|
| Texture vista come | processo **stocastico** | **primitive + regole** |
| Strumenti | ACF, DFT, LBP, co-occorrenza | grammatiche, replicazione |
| Sintesi | possibile ma indiretta (impongo statistiche) | **diretta** (applico le regole) |
| Adatti a | texture naturali e stocastiche | texture regolari/artificiali |

## Autoverifica
> [!question]- Cosa sono primitive e regole in un modello strutturale?
> Primitive: patch 2D o strutture geometriche (texel). Regole: come replicarle e posizionarle, deterministiche (periodicità) o pseudo-casuali. Descrivibili con una grammatica formale.

> [!question]- Perché i modelli strutturali sono comodi per la sintesi?
> Basta applicare le regole alle primitive per generare la texture.

> [!question]- Come si ottengono texture realistiche (non periodiche)?
> Perturbazioni casuali nelle regole (es. shift casuale nel posizionamento, $\text{lf}^*$), tenendo conto di vincoli sul bordo per evitare problemi di allineamento.

> [!question]- Come si crea una griglia 2D di primitive con le regole?
> Una regola crea la primitiva composta, una seconda replica in orizzontale ($S\to d\ \text{lf}\ S$), una terza in verticale ($S\to S\ \text{dw}\ S$).
