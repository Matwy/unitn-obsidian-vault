---
date: 2026/10/20
tags:
  - SIV/images3
pdf: "[[05-images-3.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 05 – Segmentazione: region growing e watershed
Slide: [[05-images-3.pdf#page=67|slide 67]] → [[05-images-3.pdf#page=75|slide 75]] · [[00 Indice Images 3|↑ Indice]]

## Region growing ([[05-images-3.pdf#page=67|slide 67]])
Tipica segmentazione **bottom-up**: da un insieme di **elementi atomici** (singoli pixel o piccoli agglomerati molto omogenei) si procede **fondendo progressivamente** i pixel dell'immagine attorno a essi.

Due passi fondamentali:
1. **selezione dei punti di partenza** (**semi**, *seeds*);
2. **processo di crescita**.

## Selezione dei semi ([[05-images-3.pdf#page=68|slide 68]])
La scelta dei semi è **importante** per il risultato:

| Situazione | Rischio |
|---|---|
| oggetto rilevante **senza semi** | la regione **manca** nel risultato (**sotto-segmentazione**) |
| **molti semi** su un solo oggetto | l'oggetto è **spezzato** in più regioni (**sovra-segmentazione**) |
| seme **vicino al bordo** dell'oggetto | la crescita parte da un valore che non caratterizza né oggetto né sfondo |

Strategie tipiche:
- calcolare il **gradiente** e scegliere i pixel nei **centroidi delle aree a gradiente minimo**;
- **pre-segmentare** con un clustering semplice (soglia bassa) e usare i cluster come **regioni atomiche**.

## Processo di crescita ([[05-images-3.pdf#page=69|slide 69]])
- Si controllano iterativamente i pixel **4-connessi** a una regione e li si **fonde** se sono **omogenei**.
- A un certo punto **due regioni vengono a contatto**. Fonderle ha **più impatto**, quindi si usano **criteri aggiuntivi**. Sia $\omega$ = numero di pixel di bordo con contrasto **sotto una soglia**, $p_m$ = perimetro della regione **più piccola**, $l$ = lunghezza del **bordo comune**:

| Criterio | Condizione | Significato |
|---|---|---|
| **1** | $\dfrac{\omega}{p_m}>\theta_1$ | fondi regioni con **basso contrasto lungo il bordo**, purché **almeno una sia molto piccola** |
| **2** | $\dfrac{\omega}{l}>\theta_2$ | fondi regioni con **basso contrasto lungo il bordo**, purché il bordo sia **abbastanza corto** |

Esempio: [[05-images-3.pdf#page=70|slide 70]].

> [!info] Come leggere i criteri
> $\omega/p_m$ è la frazione del **perimetro della regione più piccola** che ha basso contrasto; $\omega/l$ è la frazione del **bordo comune** che ha basso contrasto. Se è alta, il "confine" tra le due regioni è in gran parte inesistente e conviene fonderle.

## Region growing: pro e contro ([[05-images-3.pdf#page=71|slide 71]])
| PRO | CONTRO |
|---|---|
| **buona qualità** | **calcolo elevato** |
| **regole personalizzabili** secondo il problema | **molte regole empiriche**, molti parametri/soglie (difficile da usare) |
| abbastanza facile da implementare (versione base) | residui di sotto/sovra-segmentazione (dipende da semi e regole di fusione) |

## Watershed ([[05-images-3.pdf#page=72|slide 72]])
L'idea viene dalla **geologia**: un *watershed* (spartiacque) è una **linea di separazione** tra **bacini idrografici**.
- Nelle immagini si costruisce partendo dal **gradiente**: i valori **alti** (tipicamente gli **edge**) diventano **barriere** tra le regioni.
- Definito lo spartiacque, i bacini interni vengono **allagati** virtualmente a partire da un insieme di **minimi locali** (**marker**).
- Se c'è **più di un marker per bacino** → **sovra-segmentazione**, serve una successiva fase di **merge**.
- Esistono molte varianti (diverse procedure per scegliere marker e fare il flooding).

## Watershed: gradiente ([[05-images-3.pdf#page=73|slide 73]])
Primo passo: definire i **bacini**, tipicamente con un **filtro passa-alto** (gradiente). Si ottiene una "**vista 3D**": l'immagine gradiente come **rilievo** con valli (regioni omogenee) e creste (edge).

## Watershed: flooding ([[05-images-3.pdf#page=74|slide 74]])
```mermaid
graph LR
  A[Gradiente] --> B[Marker<br/>minimi locali]
  B --> C[Flooding]
  C --> D[Merging]
  D --> E[Labelling]
```
- Dopo i marker parte il **flooding**. La prima fase produce tipicamente **sovra-segmentazione** → si risolve con **merge** con regole opportune.
- Può anche accadere **sotto-segmentazione** (l'acqua **tracima** da una regione all'altra): si possono creare **barriere artificiali** nello spartiacque per evitarla.

## Watershed: pro e contro ([[05-images-3.pdf#page=75|slide 75]])
| PRO | CONTRO |
|---|---|
| **buona qualità** | sotto/sovra-segmentazione (dipende da **marker** e **forza dei contorni**) |
| **efficiente** computazionalmente | **non adatto alle regioni texturizzate** (esistono modifiche) |
| facile da implementare (versione base) | **sensibile al rumore** (si può fare pre-processing) |

## Confronto dei quattro metodi
| Metodo | Approccio | Idea | Problema tipico |
|---|---|---|---|
| **K-means** | clustering | pixel → prototipo più vicino | non è vera segmentazione; sovra-seg. |
| **Split&merge** | top-down + bottom-up | quadtree + RAG | memoria, scalinata |
| **Region growing** | bottom-up | si cresce dai semi | molti parametri, costo alto |
| **Watershed** | gradiente + flooding | bacini e barriere sul gradiente | sensibile a rumore, texture |

## Autoverifica
> [!question]- Come funziona il region growing? Perché la scelta dei semi è critica?
> Semi iniziali, poi si aggregano iterativamente i pixel 4-connessi omogenei. Senza semi su un oggetto lo si perde (under); troppi semi lo spezzano (over); un seme sul bordo parte da un valore non rappresentativo. Si scelgono i semi nelle zone a gradiente minimo o dopo un clustering preliminare.

> [!question]- Che criteri si usano quando due regioni si toccano?
> Si fondono regioni con basso contrasto sul bordo comune se almeno una è molto piccola ($\omega/p_m>\theta_1$) oppure se il bordo è corto ($\omega/l>\theta_2$).

> [!question]- Spiega l'idea del watershed.
> Gradiente come rilievo: gli edge sono creste (barriere), i minimi locali sono i marker da cui si allaga. Le regioni sono i bacini. Più marker per bacino → sovra-segmentazione, da correggere con merge; il tracimare dell'acqua si evita con barriere artificiali.

> [!question]- Pro e contro di region growing e watershed?
> RG: qualità buona e regole personalizzabili ma costoso e pieno di parametri. Watershed: efficiente e di buona qualità ma sensibile a rumore, difficile con le texture e dipendente dai marker.
