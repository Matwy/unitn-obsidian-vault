---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 17 – Kernel Machines

Slide: [[17_kernel_machines.pdf]] (31 slide, di cui 26–31 appendice) · Lezione precedente: [[00 Indice SVM]] · Triennale: [[9 SVM#9. Kernel Trick|9 SVM §9]]

> [!abstract] In una riga
> Per separare dati non linearmente separabili si mappano gli esempi in uno spazio di feature più ricco con una **feature map** $\Phi$ e lì si usa una SVM lineare. Nel duale gli esempi compaiono solo nei **prodotti scalari** $\Phi(\mathbf x_i)^T\Phi(\mathbf x_j)$, quindi basta saper calcolare una **funzione kernel** $k(\mathbf x,\mathbf x')=\Phi(\mathbf x)^T\Phi(\mathbf x')$ direttamente nello spazio di input, senza mai costruire $\Phi$ (**kernel trick**). Un kernel è valido se e solo se le sue **matrici di Gram** sono sempre **semidefinite positive**. Kernel classici: lineare, polinomiale, **Gaussiano** (RBF). Infine i kernel funzionano su oggetti **non vettoriali**: stringhe (**spectrum kernel**) e grafi (**Weisfeiler–Lehman**). In appendice: la regressione con **Gaussian Process**, dove il kernel fa da covarianza.

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre quella pagina del PDF.

> [!tip] Parti da qui
> Il cuore della lezione è **02** (kernel trick) + **03** (validità). Se non ricordi bene il duale della SVM, rileggi prima [[07 Il duale della soft margin SVM]]: qui si cambia solo $\mathbf x_i^T\mathbf x_j\to k(\mathbf x_i,\mathbf x_j)$. Per l'appendice sui Gaussian Process (06) serve la Gaussiana multivariata condizionata: è in [[00a Prerequisiti Kernel Machines]].

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Kernel Machines]] | – |
| 1 | [[01 Feature map e SVM non lineari]] | 2–6 |
| 2 | [[02 Kernel trick e kernel polinomiale]] | 7–10 |
| 3 | [[03 Kernel validi - Gram e positive definiteness]] | 11–14 (+ proprietà di chiusura) |
| 4 | [[04 Kernel di base - lineare, polinomiale, Gaussiano]] | 15–16 |
| 5 | [[05 Kernel su dati strutturati - stringhe e grafi]] | 17–24 |
| 6 | [[06 Appendice - Gaussian Process regression]] | 27–31 (appendice) |
| ★ | [[99 Formulario e domande Kernel Machines]] | ripasso |

## Mappa della lezione
```mermaid
graph TD
  SVM[SVM lineare<br/>lezione 15] --> NL[Problemi non lineari]
  NL --> FM[Feature map Φ<br/>01]
  FM --> KT[Kernel trick<br/>k = ΦᵀΦ, 02]
  D[Duale SVM:<br/>solo prodotti scalari] --> KT
  KT --> V[Validità: Gram p.s.d.<br/>03]
  V --> B[Lineare, polinomiale,<br/>Gaussiano 04]
  V --> GP[Appendice: GP regression<br/>kernel = covarianza 06]
  V --> S[Kernel su strutture<br/>stringhe, grafi 05]
  B --> GP
```

## Esempio che uso in tutti gli appunti (non nelle slide)
Lo **XOR** in $\mathbb R^2$: $\mathbf x_1=(1,1)$ e $\mathbf x_2=(-1,-1)$ con $y=+1$; $\mathbf x_3=(1,-1)$ e $\mathbf x_4=(-1,1)$ con $y=-1$. Non è separabile da nessuna retta.

Risultato (ricavato in [[02 Kernel trick e kernel polinomiale#5. Esempio completo - lo XOR col kernel quadratico|02 §5]]): con il kernel $k(\mathbf x,\mathbf x')=(\mathbf x^T\mathbf x')^2$ tutti gli $\alpha_i=\tfrac18$, tutti e quattro i punti sono support vector, $w_0=0$ e la funzione di decisione è
$$
f(\mathbf x)=x_1x_2 .
$$
Positivo nel 1° e 3° quadrante, negativo nel 2° e 4°: esattamente lo XOR. In input è un'iperbole, nello spazio delle feature è un piano.
