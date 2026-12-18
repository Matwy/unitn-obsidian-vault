---
date: 2026/10/26
tags:
  - FAI
  - FAI/chapter05
  - FAI/esercizi
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Esercizio 2 – MRV + DH + LCS + Forward Checking
[[00 Indice Chapter 05|↑ Indice]] · teoria: [[04 Backtracking Search e euristiche]], [[05 Interleaving Search and Inference - FC e MAC]]

## Testo
Graph coloring con $D_i=\{R,G,B\}$ per ogni nodo. A ogni passo:
1. scegli la variabile con **MRV**; a parità **DH**; a parità il nodo **più a sinistra**. Scegli il valore con **LCS**; a parità l'ordine $\{Red, Green, Blue\}$;
2. applica il **Forward Checking**;

finché trovi una soluzione o un dominio diventa vuoto. Notazione: un valore eliminato si scrive come blank “ ”.

## Dati del grafo
Archi: $X_5X_4,\ X_5X_1,\ X_4X_1,\ X_4X_7,\ X_1X_3,\ X_3X_7,\ X_7X_6,\ X_7X_8,\ X_7X_2,\ X_6X_8,\ X_6X_2,\ X_8X_2$ (nota: $\{X_7,X_6,X_8,X_2\}$ è una **clique $K_4$**).

Ordine da sinistra a destra: $X_5, X_1, X_4, X_3, X_7, X_8, X_6, X_2$.

| Nodo | Vicini | Grado |
|---|---|---|
| $X_1$ | $X_5,X_4,X_3$ | 3 |
| $X_2$ | $X_7,X_6,X_8$ | 3 |
| $X_3$ | $X_1,X_7$ | 2 |
| $X_4$ | $X_5,X_1,X_7$ | 3 |
| $X_5$ | $X_4,X_1$ | 2 |
| $X_6$ | $X_7,X_8,X_2$ | 3 |
| $X_7$ | $X_4,X_3,X_6,X_8,X_2$ | **5** |
| $X_8$ | $X_7,X_6,X_2$ | 3 |

> [!note] DH
> Il degree heuristic conta i vincoli verso variabili **non ancora assegnate**: il grado "dinamico" cala man mano che si assegna.

![[FAI Es2 FC step 0.svg]]

## Step 1 – $X_7 = Red$
- **MRV**: tutti hanno 3 valori → parità.
- **DH**: $X_7$ ha grado 5 (massimo) → scelgo $X_7$.
- **LCS**: qualsiasi colore toglie 1 valore a ciascuno dei 5 vicini → parità → **Red**.
- **FC**: tolgo Red dai vicini non assegnati.

$X_4=\{\text{“ ”}, G, B\}$, $X_3=\{\text{“ ”}, G, B\}$, $X_6=\{\text{“ ”}, G, B\}$, $X_8=\{\text{“ ”}, G, B\}$, $X_2=\{\text{“ ”}, G, B\}$

![[FAI Es2 FC step 1.svg]]

## Step 2 – $X_4 = Green$
- **MRV**: $X_4,X_3,X_6,X_8,X_2$ hanno 2 valori.
- **DH** (vicini non assegnati): $X_4\to\{X_5,X_1\}=2$, $X_3\to\{X_1\}=1$, $X_6\to\{X_8,X_2\}=2$, $X_8\to 2$, $X_2\to 2$.
- **Leftmost** tra $X_4,X_6,X_8,X_2$ → $X_4$.
- **LCS**: Green toglie G a $X_5$ e $X_1$ (restano 2+2 = 4 valori); Blue idem (4) → parità → **Green**.
- **FC**:

$X_5=\{R, \text{“ ”}, B\}$, $X_1=\{R, \text{“ ”}, B\}$

![[FAI Es2 FC step 2.svg]]

## Step 3 – $X_1 = Red$
- **MRV**: $X_5,X_1,X_3,X_6,X_8,X_2$ hanno tutti 2 valori.
- **DH**: $X_5\to\{X_1\}=1$, $X_1\to\{X_5,X_3\}=2$, $X_3\to\{X_1\}=1$, $X_6,X_8,X_2\to 2$.
- **Leftmost** tra $X_1,X_6,X_8,X_2$ → $X_1$.
- **LCS** ($D_{X_1}=\{R,B\}$, vicini $X_5=\{R,B\}$, $X_3=\{G,B\}$):

| Valore | $X_5$ | $X_3$ | Valori rimasti |
|---|---|---|---|
| Red | $\{B\}$ | $\{G,B\}$ | **3** |
| Blue | $\{R\}$ | $\{G\}$ | 2 |

→ **Red** (lascia più scelte).
- **FC**: solo $X_5$ cambia ($X_3$ aveva già perso Red).

$X_5=\{\text{“ ”}, \text{“ ”}, B\}$

![[FAI Es2 FC step 3.svg]]

## Step 4 – $X_5 = Blue$
- **MRV**: $X_5$ ha 1 solo valore → scelta forzata.
- **LCS**: unico valore **Blue**.
- **FC**: i vicini $X_4, X_1$ sono già assegnati → **nessun dominio aggiornato**.

![[FAI Es2 FC step 4.svg]]

## Step 5 – $X_8 = Green$
- **MRV**: $X_3,X_6,X_8,X_2$ hanno 2 valori.
- **DH**: $X_3\to 0$ (vicini tutti assegnati), $X_6\to\{X_8,X_2\}=2$, $X_8\to\{X_6,X_2\}=2$, $X_2\to\{X_6,X_8\}=2$.
- **Leftmost** tra $X_8,X_6,X_2$ → $X_8$ (sta a sinistra di $X_6$ e $X_2$).
- **LCS**: Green e Blue tolgono entrambi 1 valore a $X_6$ e $X_2$ → parità → **Green**.
- **FC**:

$X_6=\{\text{“ ”}, \text{“ ”}, B\}$, $X_2=\{\text{“ ”}, \text{“ ”}, B\}$

![[FAI Es2 FC step 5.svg]]

## Step 6 – $X_6 = Blue$ → dominio vuoto
- **MRV**: $X_6$ e $X_2$ hanno 1 valore.
- **DH**: $X_6\to\{X_2\}=1$, $X_2\to\{X_6\}=1$ → parità.
- **Leftmost** → $X_6$.
- **LCS**: unico valore **Blue**.
- **FC**: tolgo Blue da $X_2$:

$X_2=\{\text{“ ”}, \text{“ ”}, \text{“ ”}\} = \emptyset$ → **STOP**

![[FAI Es2 FC step 6.svg]]

## Risultato
La procedura termina **senza soluzione**: dopo $X_6=Blue$ il dominio di $X_2$ è vuoto.

| Step | Assegnamento | Domini aggiornati |
|---|---|---|
| 1 | $X_7=R$ | $X_4,X_3,X_6,X_8,X_2 = \{\text{“ ”},G,B\}$ |
| 2 | $X_4=G$ | $X_5,X_1=\{R,\text{“ ”},B\}$ |
| 3 | $X_1=R$ | $X_5=\{\text{“ ”},\text{“ ”},B\}$ |
| 4 | $X_5=B$ | — |
| 5 | $X_8=G$ | $X_6,X_2=\{\text{“ ”},\text{“ ”},B\}$ |
| 6 | $X_6=B$ | $X_2=\emptyset$ ✗ |

> [!warning] Perché fallisce
> $\{X_7,X_6,X_8,X_2\}$ è una clique $K_4$: servirebbero **4 colori distinti**, ma ne abbiamo 3. Il problema è **insoddisfacibile** comunque si scelga: il FC se ne accorge solo quando restano $X_6$ e $X_2$ entrambi con $\{B\}$.
