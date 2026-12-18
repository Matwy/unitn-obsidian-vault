---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 05 – Rappresentazione del colore
Slide: [[03-images-1.pdf#page=36|slide 36]] → [[03-images-1.pdf#page=43|slide 43]] · [[00 Indice Images 1|↑ Indice]]

## Il colore: un segnale vettoriale ([[03-images-1.pdf#page=36|slide 36]])
Il **colore** è una caratteristica peculiare dei segnali immagine. Rappresentarlo non è banale: **un solo valore non basta più**, serve una **rappresentazione vettoriale** (ogni pixel è un vettore).

Tappe storiche:

| Anno | Chi | Contributo |
|---|---|---|
| **1802** | Thomas **Young** | **teoria tricromatica**: l'HVS percepisce il colore grazie alla risposta combinata di **3 tipi di recettori** (i coni) |
| **1850–1920** | Helmholtz, Grassmann, Schrödinger | **teoria del tristimolo**: i colori si possono generare mescolando opportunamente **3 colori primari**; le sorgenti primarie possono cambiare (**metamerismo**) |
| **1931** | **CIE** (Commission Internationale de l'Éclairage) | definizione e standardizzazione degli spazi colore **RGB** e **XYZ** |

> [!info] Metamerismo (approfondimento)
> Due stimoli con **spettri diversi** possono produrre **la stessa risposta** dei 3 coni e quindi apparire dello **stesso colore**. È proprio ciò che permette a un monitor con 3 sole sorgenti di "imitare" lo spettro continuo di un oggetto reale.

## Coni e bastoncelli ([[03-images-1.pdf#page=37|slide 37]])
Nell'occhio umano ci sono più tipi di recettori neurali:
- **Bastoncelli** (*rods*): sensibili alla luce **monocromatica** (bianco/nero), lavorano con poca luce;
- **Coni** (*cones*): divisi in **3 tipi**, sensibili a **lunghezze d'onda diverse** → **colore**. Le curve di risposta (slide) hanno picchi nella zona del blu (corte, S), del verde (medie, M) e del rosso/giallo (lunghe, L).

## Come si generano i colori ([[03-images-1.pdf#page=38|slide 38]])
Un colore è descritto dalla sua distribuzione spettrale $C(\lambda)$. Il modo in cui lo **percepiamo** è funzione delle **risposte dei 3 coni** allo stimolo:
$$
\alpha_i(C)=\int_{\lambda_{\min}}^{\lambda_{\max}} S_i(\lambda)\,C(\lambda)\,d\lambda\,;\qquad i\in\{0,1,2\}
$$
- $S_i(\lambda)$: **sensibilità spettrale** del cono $i$-esimo
- $\alpha_i(C)$: **risposta** del cono $i$ al colore $C$

Per **sintetizzare** un colore che produca le **stesse risposte** $\alpha_i(C)$ servono **3 sorgenti** $P_k(\lambda)$ mescolate con pesi $\beta_k$:
$$
\alpha_i(C)=\int_{\lambda_{\min}}^{\lambda_{\max}} S_i(\lambda)\left[\sum_{k=0}^{2}\beta_k P_k(\lambda)\right]d\lambda
=\sum_{k=0}^{2}\beta_k\int_{\lambda_{\min}}^{\lambda_{\max}} S_i(\lambda)\,P_k(\lambda)\,d\lambda
=\sum_{k=0}^{2}\beta_k\,\alpha_{i,k}
$$
dove $\alpha_{i,k}$ è la **risposta del cono $i$ alla sorgente $k$**.

> [!info] Cosa dice in pratica
> Il passaggio sfrutta la **linearità** dell'integrale. Si ottiene un **sistema lineare 3×3**: note le $\alpha_{i,k}$ (dipendono solo da coni e primari) e le risposte $\alpha_i(C)$ desiderate, si risolve per i **pesi** $\beta_0,\beta_1,\beta_2$. Quei 3 numeri sono le **coordinate del colore** nello spazio definito dai primari $P_k$. Ecco perché 3 numeri bastano a descrivere un colore *percepito*.

## Spazi colore ([[03-images-1.pdf#page=39|slide 39]])
Cambiando le 3 sorgenti primarie $P_k$ si possono definire **infiniti spazi colore**, ma non tutti sono utili:
- alcuni sono **fisicamente irrealizzabili**;
- alcuni sono **incompleti** (per generare certi colori servirebbero componenti $\beta_k$ **negative**) oppure **sovracompleti** (alcune miscele lecite producono "colori" non percepiti dall'HVS);
- alcuni sono **poco adatti** a un'applicazione (es. per misurare **distanze tra colori** in modo coerente con la percezione).

## Spazio RGB ([[03-images-1.pdf#page=40|slide 40]])
Lo spazio **Red, Green, Blue** (CIE 1931) si rappresenta come un **cubo**, i cui assi sono le intensità dei 3 primari:
- **R = 700 nm**, **G = 546.1 nm**, **B = 435.8 nm**.

Geometria del cubo:
- lungo gli **assi principali**: variazioni di intensità dei colori **puri** R, G, B;
- lungo la **diagonale principale** (da $(0,0,0)$ a $(1,1,1)$): i **livelli di grigio**, con **nero** e **bianco** ai vertici;
- i vertici **opposti** a R, G, B rappresentano i colori **complementari** **CMY** (**ciano, magenta, giallo**).

## Sintesi del colore ([[03-images-1.pdf#page=41|slide 41]])
Dallo spazio RGB si definiscono **2 modelli fisicamente realizzabili**:

| | **Sintesi additiva (RGB)** | **Sintesi sottrattiva (CMY)** |
|---|---|---|
| Si parte da | **nero** | **bianco** |
| Si fa | si **aggiungono** luci primarie | si mescolano pigmenti che **sottraggono** (assorbono) componenti |
| Tipico di | TV, proiettori, monitor (emettono luce) | stampanti (la carta riflette la luce) |

> [!info] Relazione (non nelle slide)
> $C=1-R$, $M=1-G$, $Y=1-B$: il ciano è "bianco meno rosso", ecc. In stampa si aggiunge il nero K (CMYK) perché C+M+Y reali danno un marrone scuro, non un nero pieno.

## Quantizzazione del colore ([[03-images-1.pdf#page=42|slide 42]])
Due possibilità:
1. **Quantizzazione vettoriale** dei colori nello spazio 3D: forse più efficiente in bpp, ma **complessa**;
2. **Quantizzazione delle singole componenti**: semplice estensione di quanto già visto, applicata a ciascuna componente.

Si preferisce tipicamente la **seconda**:
- per mantenere l'allineamento al byte, ogni componente è quantizzata a **8 bpp** → **24 bpp** totali;
- circa **16 milioni di colori** ($2^{24}=16\,777\,216$), detto **true color**.

> [!warning] NB (slide 42)
> 16 milioni di colori sono **ben oltre** le capacità percettive del nostro sistema visivo.

## Conversione tra spazi colore ([[03-images-1.pdf#page=43|slide 43]])
Esistono decine di spazi colore pensati per applicazioni diverse. Tipicamente la conversione tra spazi è una semplice **trasformazione lineare** (un'operazione matriciale, eventualmente con un offset).

**Esempio 1: RGB → YCbCr** (usato nello standard **JPEG**)
$$
\begin{bmatrix}Y\\C_b\\C_r\end{bmatrix}=
\begin{bmatrix}0\\128\\128\end{bmatrix}+
\begin{bmatrix}0.299&0.587&0.114\\-0.169&-0.331&0.500\\0.500&-0.419&-0.081\end{bmatrix}
\begin{bmatrix}R\\G\\B\end{bmatrix}
$$

**Esempio 2: RGB → YUV** (usato nella trasmissione TV analogica **NTSC**)
$$
\begin{bmatrix}Y\\U\\V\end{bmatrix}=
\begin{bmatrix}0.299&0.587&0.114\\0.596&-0.274&-0.322\\0.211&-0.523&0.312\end{bmatrix}
\begin{bmatrix}R\\G\\B\end{bmatrix}
$$

> [!info] Come leggere queste matrici (non nelle slide)
> - **Y** = **luminanza** (versione in bianco e nero): media pesata di R, G, B con il **verde che pesa di più** (0.587) e il blu meno (0.114), perché l'occhio è più sensibile al verde. I pesi sommano a 1 → un grigio $R=G=B$ ha $Y$ uguale a quel grigio.
> - $C_b, C_r$ (o $U,V$) = **crominanza**: differenze di colore (≈ "blu meno luminanza", "rosso meno luminanza"). Le righe sommano a 0 → per un grigio sono nulle (a parte l'offset 128 che centra il valore nel range 0–255).
> - **Perché serve**: l'HVS è molto più sensibile alla luminanza che al colore, quindi JPEG può **sottocampionare la crominanza** (es. 4:2:0) perdendo poco visivamente. Separare Y serviva anche alla TV a colori per restare compatibile con i televisori in bianco e nero.

## Autoverifica
> [!question]- Cosa afferma la teoria tricromatica e quella del tristimolo?
> Tricromatica (Young, 1802): percepiamo il colore tramite la risposta combinata di 3 tipi di coni. Tristimolo (Helmholtz, Grassmann, Schrödinger): ogni colore si può ottenere mescolando 3 primari, scelti con una certa libertà (metamerismo).

> [!question]- Ricava perché bastano 3 primari per sintetizzare un colore.
> La percezione è descritta da $\alpha_i(C)=\int S_i C\,d\lambda$, $i=0,1,2$. Con $C=\sum_k\beta_kP_k$, per linearità $\alpha_i=\sum_k\beta_k\alpha_{i,k}$: un sistema lineare 3×3 nei pesi $\beta_k$, che riproduce le stesse 3 risposte dei coni.

> [!question]- Perché non tutti gli spazi colore vanno bene?
> Alcuni sono irrealizzabili fisicamente, incompleti (servono pesi negativi), sovracompleti (generano colori non percepiti) o inadatti a un'applicazione (es. distanze tra colori).

> [!question]- Descrivi il cubo RGB.
> Assi = intensità di R (700 nm), G (546.1 nm), B (435.8 nm); diagonale = grigi da nero a bianco; vertici opposti a R, G, B = complementari C, M, Y.

> [!question]- Differenza tra sintesi additiva e sottrattiva?
> Additiva (RGB): si parte dal nero e si sommano luci, monitor/TV/proiettori. Sottrattiva (CMY): si parte dal bianco e i pigmenti assorbono componenti, stampanti.

> [!question]- Come si quantizza il colore e quanti colori si ottengono?
> Di solito componente per componente a 8 bit → 24 bpp, ~16.7 milioni di colori (true color), più di quanti l'HVS ne distingua. L'alternativa (quantizzazione vettoriale) è più efficiente ma complessa.

> [!question]- Come si passa da RGB a YCbCr e perché lo usa JPEG?
> Con una trasformazione lineare (matrice 3×3 + offset 128 sulle crominanze). Separa luminanza Y e crominanze Cb, Cr: l'occhio è meno sensibile al colore, quindi le crominanze si possono comprimere/sottocampionare di più.
