---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – Quantizzazione delle immagini: contouring, Weber, dithering, halftoning
Slide: [[03-images-1.pdf#page=27|slide 27]] → [[03-images-1.pdf#page=35|slide 35]] · [[00 Indice Images 1|↑ Indice]]

> [!tip] Ripasso 1D
> Quantizzatore uniforme a $B$ bit: $2^B$ livelli, rumore $\sigma_q^2=\Delta^2/12$, $SNR\approx 6B$ dB. Vedi [[03 Quantizzazione, rumore di quantizzazione e SNR]].

## Quantizzazione dei pixel ([[03-images-1.pdf#page=27|slide 27]])
Dopo il campionamento i pixel hanno ancora **valori continui** in un certo intervallo; per completare la conversione vanno **quantizzati**.
- **In principio** è identica alla quantizzazione di qualsiasi altro segnale.
- **In pratica** bisogna tener conto dell'**impatto percettivo** della quantizzazione sulle immagini: il "giudice" finale è l'occhio umano.

## Matematica vs percezione umana ([[03-images-1.pdf#page=28|slide 28]])
- Due blocchi grigi affiancati: tutti vedono che quello a destra è più chiaro. Fin qui percezione = matematica.
- **Scacchiera di Adelson** (1995): due caselle con **lo stesso identico valore di grigio** sembrano di luminosità molto diversa, perché il cervello interpreta il contesto (ombra, contrasto con le caselle vicine).

**Messaggio**: il sistema visivo umano (**HVS**, *Human Visual System*) non misura valori assoluti ma è sensibile ai **contrasti** e al contesto → la qualità di una quantizzazione non si giudica solo con l'SNR.

## Quantizzazione uniforme e contouring ([[03-images-1.pdf#page=29|slide 29]])
Quantizzatore uniforme a $B$ **bit per pixel** (**bpp**) su un'immagine in scala di grigi: come visto nella Theory 2, $SNR\approx 6B$ dB.
- A **4 bpp** (16 livelli) si ottengono **24 dB**: in teoria qualità bassa ma quasi accettabile...
- ...ma compare il **contouring** (*falsi contorni*): nelle zone sfumate (es. guance e spalla di Lena) appaiono **bande** a gradini con bordi visibili, che nell'originale non c'erano.

## Perché nasce il contouring ([[03-images-1.pdf#page=30|slide 30]])
- È dovuto alla **sensibilità dell'HVS ai contrasti**: una sfumatura continua diventa una scala di gradini, e il salto tra un livello e l'altro è percepito come un **bordo**.
- Per evitarlo, le transizioni tra livelli di grigio quantizzati devono stare **sotto la soglia di percezione**.
- **Raddoppiando** i bpp a **8 bpp** (**256 livelli di grigio**) si è praticamente sicuri che il contouring **non sia visibile**.
  - Coincidenza fortunata: 8 bpp = **1 byte per pixel** (perfetto per l'allineamento in memoria) e circa **50 dB** di SNR ($6\cdot8=48$) → **alta qualità**.

## Quantizzazione del contrasto: legge di Weber ([[03-images-1.pdf#page=31|slide 31]])
Si può scendere **sotto gli 8 bpp** senza contouring? **Sì**, ma non con un quantizzatore uniforme.

**Legge di Weber**: l'HVS non riesce a percepire più di **~50 variazioni di contrasto**. Più precisamente, non distingue variazioni di livello di grigio inferiori al **2%**:
$$
\frac{l_{fg}-l_{bg}}{l_{bg}}<0.02
$$
- $l_{fg}$: luminanza dell'oggetto in primo piano (*foreground*)
- $l_{bg}$: luminanza dello sfondo (*background*)
- Lo stimolo usato per testarla: cerchi leggermente più chiari dello sfondo, su sfondi di luminanza diversa.

Conseguenze:
- circa **50 livelli di contrasto percepibili** → bastano **6 bit** ($2^6=64\ge50$);
- per **quantizzare il contrasto** si applica una **trasformazione non lineare (logaritmo)** seguita da **quantizzazione uniforme**.

> [!info] Perché proprio il logaritmo (non nelle slide)
> Weber dice che conta la variazione **relativa** $\Delta l/l$, non quella assoluta. Il log trasforma rapporti in differenze: $\log l_{fg}-\log l_{bg}=\log(l_{fg}/l_{bg})$. Un passo **costante** sul $\log l$ corrisponde quindi a una variazione relativa costante → passi piccoli sui toni scuri, grandi sui toni chiari, esattamente come serve all'occhio. (È lo stesso principio della correzione **gamma**.)

## Dithering ([[03-images-1.pdf#page=32|slide 32]] → [[03-images-1.pdf#page=34|slide 34]])
E per scendere ancora, a **3–4 bpp**, senza contouring? Ancora **sì**, ma non basta un quantizzatore: si "inganna" l'HVS con un **trucco**.

**Dithering**: si **aggiunge un rumore pseudo-casuale** $n(x,y)$ (il *dither*) all'immagine **prima** di quantizzarla:
$$
i(x,y)\;\longrightarrow\;\oplus\;\longrightarrow\;\boxed{\text{quantizzatore uniforme}}\;\longrightarrow\; i_q(x,y)
\qquad\text{con } n(x,y) \text{ sommato in } \oplus
$$

Come funziona:
- il rumore fa sì che i pixel **vicini a una transizione** tra livelli **commutino casualmente** tra il valore inferiore e quello superiore;
- l'occhio, che agisce da **passa-basso**, **media** i due valori e produce **virtualmente livelli di grigio intermedi** lungo la transizione.

**Su una scan line** (slide 33), attraverso due livelli di quantizzazione:
1. *Originale non quantizzato*: rampa continua.
2. *Quantizzato senza dithering*: un **gradino netto** → il bordo che percepiamo come contouring.
3. *Con dither aggiunto*: la rampa diventa rumorosa.
4. *Quantizzato dopo il dithering*: i valori **saltano** tra i due livelli; la **densità** di pixel "alti" cresce gradualmente lungo la rampa → in media si ricostruisce la sfumatura.

**Esempio** (slide 34): Lena a **3 bpp** con quantizzazione uniforme (contouring evidente) vs **3 bpp con dithering** (sfumature restituite, al prezzo di una leggera "grana").

> [!info] Il compromesso
> Il dithering **non riduce** l'errore di quantizzazione (anzi l'SNR peggiora perché aggiungiamo rumore), ma lo trasforma da **strutturato** (bordi, molto visibili) a **casuale** (grana, poco fastidiosa). Si sfrutta il fatto che l'HVS tollera il rumore molto più dei falsi contorni.

## Halftoning ([[03-images-1.pdf#page=35|slide 35]])
E nel caso limite di **1 bpp** (solo bianco/nero)? È ancora possibile rappresentare l'immagine con qualità percettiva accettabile:
- si usa ancora il **dithering**, ma **aumentando la risoluzione** e quantizzando a **1 bit** (bianco & nero);
- si può usare **rumore casuale** o **pattern deterministici**;
- è il processo usato nella **stampa** (stampanti laser, stampa offset): i grigi diventano **densità di punti** neri.

> [!example] Scambio risoluzione ↔ livelli
> Un blocco $4\times4$ di punti B/N può mostrare 17 "grigi" diversi (da 0 a 16 punti neri). Si guadagnano livelli di grigio percepiti pagando in risoluzione spaziale: funziona perché da distanza l'occhio media il blocco.

## Riepilogo: quanti bpp servono?
| bpp | Tecnica | Risultato |
|---|---|---|
| 8 | uniforme | nessun contouring, ~48–50 dB, 1 byte/pixel |
| ~6 | log + uniforme (contrasto, Weber) | nessun contouring percepito |
| 3–4 | dithering + uniforme | sfumature preservate, un po' di grana |
| 1 | halftoning (dithering + più risoluzione) | qualità accettabile, usato in stampa |
| 4 | uniforme senza trucchi | 24 dB, **contouring** visibile |

## Autoverifica
> [!question]- Cos'è il contouring e perché si presenta?
> Comparsa di falsi contorni (bande) nelle zone sfumate quando si quantizza con pochi livelli (es. 4 bpp). L'HVS è molto sensibile ai contrasti e percepisce i gradini tra livelli come bordi.

> [!question]- Perché 8 bpp è lo standard per le immagini in grigio?
> 256 livelli rendono i gradini impercettibili (niente contouring), ~48–50 dB di SNR e 1 byte per pixel (allineamento in memoria).

> [!question]- Enuncia la legge di Weber e come si sfrutta in quantizzazione.
> L'HVS non distingue variazioni relative di luminanza sotto il 2%: $(l_{fg}-l_{bg})/l_{bg}<0.02$ → ~50 livelli percepibili (6 bit). Si applica un log seguito da quantizzazione uniforme (quantizzazione del contrasto).

> [!question]- Come funziona il dithering e perché migliora la qualità percepita pur peggiorando l'SNR?
> Si somma un rumore pseudo-casuale prima del quantizzatore: vicino alle transizioni i pixel commutano a caso tra i due livelli e l'occhio (passa-basso) li media creando grigi intermedi. L'errore diventa rumore non strutturato, molto meno visibile dei falsi contorni.

> [!question]- Cos'è l'halftoning e dove si usa?
> Dithering a 1 bpp con risoluzione maggiorata: i grigi sono resi con densità di punti B/N (casuali o a pattern). Si usa nella stampa laser e offset.
