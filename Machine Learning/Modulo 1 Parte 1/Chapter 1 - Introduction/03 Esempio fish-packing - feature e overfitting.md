---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Esempio: impianto di confezionamento del pesce
Slide: [[Machine Learning-Chapter-1.pdf#page=14|slide 14]] → [[Machine Learning-Chapter-1.pdf#page=20|slide 20]] · [[00 Indice Chapter 1|↑ Indice]]

> [!tip] Perché studiarlo bene
> È l'esempio classico del Duda-Hart. In 7 slide anticipa **tutti** i temi del corso: scelta delle feature, soglia di decisione, modello, funzione di costo, overfitting e generalizzazione. All'orale è l'esempio perfetto da citare quando chiede "fammi un esempio".

## Il problema ([[Machine Learning-Chapter-1.pdf#page=14|slide 14–15]])
Una telecamera riprende i pesci su un nastro; bisogna separare automaticamente **salmone** (salmon) e **branzino** (sea bass).

```mermaid
graph LR
  A[Telecamera] --> B[Pre-processing<br/>& Feature extraction]
  B --> C[Classificazione]
  C --> D[Sea bass]
  C --> E[Salmon]
```

- **Pre-processing**: **segmentazione** dell'immagine per isolare ogni pesce dagli altri e dallo sfondo.
- **Feature extraction**: misuro proprietà che aiutano a distinguere le due specie, ad esempio **lunghezza** e **larghezza**.
- **Classificazione**: valuto le misure e prendo la decisione finale sulla specie.

## Una feature: la lunghezza ([[Machine Learning-Chapter-1.pdf#page=16|slide 16]])
Istogrammi della lunghezza per le due classi, con una soglia $l^*\approx 15$:
- i branzini sono in media più lunghi, ma gli istogrammi si **sovrappongono moltissimo**: ci sono salmoni lunghi 20–25 e branzini corti;
- qualunque soglia sbagli molti campioni.

**→ La lunghezza da sola non è efficace.**

## Una feature: la luminosità ([[Machine Learning-Chapter-1.pdf#page=17|slide 17]])
Istogrammi della luminosità (lightness), con soglia $x^*\approx 5.5$:
- i salmoni sono più scuri (2–5), i branzini più chiari (6–10);
- la **sovrapposizione è molto minore**, ma intorno a $x^*$ restano errori.

**→ Meglio, ma ancora non soddisfacente.**

> [!note] Cosa c'è dietro (collegamenti)
> - Gli istogrammi sono **stime delle pdf condizionate** $p(x\mid\omega_i)$: come stimarle bene è il [[00 Indice Chapter 2|Chapter 2]].
> - La **sovrapposizione** delle pdf è l'**errore di Bayes** irriducibile con quella feature; misurarla serve a scegliere le feature ([[02 Feature Selection e Divergenza|divergenza]], [[03 Bhattacharyya e Jeffries-Matusita|Bhattacharyya/JM]]).
> - **Dove** mettere la soglia dipende dal criterio: minimo numero di errori (**MAP**) oppure costi diversi. Se un cliente non vuole trovare salmone nelle scatole di branzino, quell'errore costa di più e la soglia si sposta: è la [[03 Teoria del rischio minimo|teoria del rischio minimo]].

## Due feature: luminosità + larghezza ([[Machine Learning-Chapter-1.pdf#page=18|slide 18]])
Per aumentare la capacità di discriminazione uso **due feature**:
$$\mathbf{x}=[x_1,\,x_2]=[\text{luminosità},\ \text{larghezza}]$$
Ogni pesce diventa un **punto nel piano delle feature**. A questo punto bisogna definire:
1. il **modello di classificazione** (che forma ha la frontiera di decisione);
2. la **funzione di costo** (es. **minimizzare il numero di errori**).

## Classificatore lineare ([[Machine Learning-Chapter-1.pdf#page=19|slide 19]])
La frontiera è una **retta**. Durante il **training** il classificatore stima la migliore separazione lineare **secondo la funzione di costo adottata**.
- Separa molto meglio delle singole feature, ma qualche punto resta dal lato sbagliato.
- "**Can we do better?**"

## Classificatore altamente non lineare ([[Machine Learning-Chapter-1.pdf#page=20|slide 20]])
Una frontiera molto contorta separa **perfettamente** i campioni di training (zero errori).

> [!warning] What about generalization?
> "È importante **non adattare eccessivamente (overfit)** il classificatore ai campioni di training, così da lasciare spazio a una classificazione corretta (almeno soddisfacente) di **nuovi pattern**."
> La frontiera contorta insegue il **rumore** e i casi particolari del training: su pesci nuovi sbaglierà più della retta.

```mermaid
graph LR
  A["Lineare<br/>semplice, qualche errore in training<br/>generalizza bene"] --> B["Compromesso<br/>(es. frontiera quadratica)<br/>scelto con cross-validation"]
  B --> C["Altamente non lineare<br/>0 errori in training<br/>generalizza male = overfitting"]
```

> [!tip] Il concetto chiave del corso
> L'obiettivo **non** è minimizzare l'errore sul training (rischio empirico), ma l'errore su dati **nuovi** (errore di generalizzazione). Tutto ciò che segue nasce da qui:
> - **Hughes effect**: troppe feature con pochi campioni peggiorano l'accuratezza ([[01 Introduzione e Hughes Effect|Chapter 3]]);
> - **errore di approssimazione vs errore di stima** e **rischio empirico** ([[07 Errore di generalizzazione e cross-validation|Chapter 4]]);
> - **pruning** degli alberi ([[06 CART - stop, pruning ed esempi|Chapter 4]]);
> - finestra di Parzen troppo stretta o $k$ troppo piccolo nel K-NN → stima troppo "rumorosa" ([[07 Parzen Windows|Chapter 2]]).

## Autoverifica
> [!question]- Quali blocchi compaiono nell'esempio dei pesci?
> Acquisizione (telecamera), pre-processing (segmentazione), feature extraction (lunghezza, luminosità, larghezza), classificazione (salmone/branzino).

> [!question]- Perché la lunghezza è una cattiva feature e la luminosità una migliore?
> Con la lunghezza gli istogrammi delle due classi si sovrappongono molto, quindi qualunque soglia sbaglia molti campioni. Con la luminosità la sovrapposizione è minore.

> [!question]- Cosa bisogna definire quando si passa a due feature?
> Il modello di classificazione (forma della frontiera) e la funzione di costo (es. minimo numero di errori).

> [!question]- Cos'è l'overfitting e come si vede nell'esempio?
> Il classificatore si adatta troppo ai campioni di training: la frontiera non lineare li separa tutti, ma insegue il rumore e sbaglia su campioni nuovi. Conta l'errore di generalizzazione, non quello di training.
