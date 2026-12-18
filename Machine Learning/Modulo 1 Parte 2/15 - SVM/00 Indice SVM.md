---
date: 2026/10/14
tags:
  - ML/modulo1
  - ML/parte2
  - ML/svm
Materia: "[[Machine Learning/Machine Learning]]"
---
# 15 – Support Vector Machines

Slide: [[15_svm.pdf]] (38 slide, di cui 36–38 appendice) · Lezione precedente: [[01 Linear Discriminant Functions]] · Triennale: [[9 SVM]]

> [!abstract] In una riga
> Una SVM è un classificatore lineare che, tra tutti gli iperpiani che separano i dati, sceglie quello a **margine massimo**. Fissando la forma canonica (margine funzionale minimo = 1), massimizzare il margine $1/\lVert\mathbf w\rVert$ diventa **minimizzare $\frac12\lVert\mathbf w\rVert^2$** con vincoli $y_i(\mathbf w^T\mathbf x_i+w_0)\ge1$: un problema quadratico convesso. Con i moltiplicatori di Lagrange si passa al **duale**, in cui i dati compaiono solo tramite **prodotti scalari** e $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$. Per le condizioni **KKT**, $\alpha_i>0$ solo per i punti sul margine: i **support vector** (soluzione sparsa). La versione **soft margin** tollera errori con variabili slack $\xi_i$ pesate da $C$; equivale a minimizzare **hinge loss + regolarizzazione**, che si può fare anche con discesa del subgradiente stocastica (**Pegasos**).

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella pagina del PDF.

> [!tip] Parti da qui
> Le note **02** e **03** sono il cuore matematico della lezione (le slide 9–10 le liquidano in due pagine, ma senza di esse il resto non si capisce). Sono scritte in modo generale, senza SVM, con esempi piccoli risolti a mano: leggile con calma prima di 04, 05 e 07. Se ti mancano convessità, norme di somme, subgradiente: [[00a Prerequisiti SVM]].

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti SVM]] | – |
| 1 | [[01 Margine massimo e hard margin SVM]] | 2–8 |
| 2 | [[02 Ottimizzazione vincolata - Lagrangiana e KKT]] | 9–10 (+ molto di più) |
| 3 | [[03 Dualità - dal primale al duale]] | 9–10, 14 (teoria) |
| 4 | [[04 Il duale della hard margin SVM]] | 11–16 |
| 5 | [[05 KKT e support vector]] | 17–19 |
| 6 | [[06 Soft margin SVM e hinge loss]] | 20–23 |
| 7 | [[07 Il duale della soft margin SVM]] | 24–29 |
| 8 | [[08 Bound sull'errore di margine]] | 30–31 |
| 9 | [[09 SVM su larga scala - Pegasos]] | 32–35, 37–38 |
| ★ | [[99 Formulario e domande SVM]] | ripasso |

## Mappa della lezione
```mermaid
graph TD
  A[Margine massimo<br/>01] --> B[Primale hard margin<br/>min ½‖w‖² s.a. y f ≥ 1]
  K[Lagrangiana e KKT<br/>02] --> D
  Du[Dualità<br/>03] --> D
  B --> D[Duale hard margin<br/>04]
  D --> S[KKT ⇒ support vector, bias<br/>05]
  B --> SM[Soft margin, slack, hinge<br/>06]
  SM --> SD[Duale soft: 0 ≤ α ≤ C<br/>07]
  K --> SD
  SD --> T[Tipi di SV]
  SM --> BO[Bound: perché il margine<br/>08]
  SM --> P[Pegasos: SGD sul primale<br/>09]
  D --> KM[Kernel: lezione 17]
  P --> KM
```

## Esempio che uso in tutti gli appunti (non nelle slide)
Tre punti in $\mathbb R^2$: $A=(0,0)$ con $y=-1$; $B=(2,0)$ e $C=(0,2)$ con $y=+1$. Più un quarto punto $D=(3,3)$, $y=+1$, lontano da tutto.

Risultato (ricavato in [[04 Il duale della hard margin SVM#7. Esempio completo risolto a mano|04 §7]] e [[05 KKT e support vector#5. Esempio - verifica completa delle KKT|05 §5]]): $\alpha_A=1$, $\alpha_B=\alpha_C=\tfrac12$, $\alpha_D=0$; $\mathbf w=(1,1)$, $w_0=-1$; frontiera $x_1+x_2=1$; margine $1/\sqrt2$.

> [!warning] Nome dei punti
> Il punto "$C$" dell'esempio non c'entra con il parametro di regolarizzazione $C$ della soft margin. Nelle note 06–07 il punto lo chiamo sempre $\mathbf x_C$.
