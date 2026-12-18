---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – L'idea: il metodo dei transiti

← [[00 Indice Progetto]]

## Il problema: un pianeta non si vede
Un esopianeta è un pianeta che orbita attorno a una stella diversa dal Sole. Fotografarlo direttamente è quasi impossibile: è minuscolo, vicinissimo alla sua stella e miliardi di volte meno luminoso. Quindi non si cerca il pianeta, si cerca **l'effetto che ha sulla luce della stella**.

## Il transito
Se l'orbita è allineata con la nostra linea di vista, a ogni giro il pianeta passa davanti alla stella e ne copre una piccola parte. Per qualche ora la luce che riceviamo cala un po', poi torna normale. Al giro successivo succede di nuovo, esattamente un periodo $P$ dopo.

```
luminosità
  1.000 ─────────┐      ┌──────────────────┐      ┌─────────
                 │      │                  │      │
  1.000-δ        └──────┘                  └──────┘
                 ←  D  →
                 ←────────────  P  ────────────→
```

Tre numeri descrivono il segnale:

| Parametro | Significato | Ordine di grandezza |
| --- | --- | --- |
| $P$ (periodo) | tempo tra due transiti = durata dell'orbita | da ~1 giorno a più di 1 anno |
| $D$ (durata) | quanto dura il calo | da 1 a ~15 ore |
| $\delta$ (profondità) | di quanto cala la luce | da 1% a meno di 0.01% |

## Quanto è profondo il calo
La frazione di luce bloccata è il rapporto tra l'area del disco del pianeta e quella della stella:

$$\delta \approx \left(\frac{R_p}{R_\star}\right)^2$$

- **Giove davanti al Sole**: $R_p/R_\star \approx 0.1 \Rightarrow \delta \approx 1\%$
- **Terra davanti al Sole**: $R_p/R_\star \approx 0.0092 \Rightarrow \delta \approx 84$ ppm (parti per milione), cioè lo $0.0084\%$

Dalla profondità misurata si ricava quindi **la dimensione del pianeta**, se si conosce quella della stella.

## Perché serve guardare tante stelle
Il transito si vede solo se l'orbita è quasi "di taglio" rispetto a noi. La probabilità è circa $R_\star / a$ ($a$ = raggio dell'orbita): per una Terra attorno a un Sole è circa lo **0.5%**. Per questo Kepler ha osservato circa 150 000 stelle contemporaneamente per 4 anni.

## Perché è un problema di elaborazione dei segnali
Visto da vicino, il segnale ideale è un **treno periodico di impulsi rettangolari negativi**:

$$f(t) = 1 - \delta \sum_{k} \operatorname{rect}\!\left(\frac{t - t_0 - kP}{D}\right)$$

dove $t_0$ è l'istante del primo transito. In termini del corso: è un rettangolo largo $D$ **convoluto** con un treno di impulsi di passo $P$ (vedi [[02 Sistemi LTI, risposta all'impulso e convoluzione]]).

La difficoltà è che per i pianeti piccoli il calo $\delta$ è **più piccolo del rumore** di una singola misura. Un transito isolato è invisibile. La soluzione è sommare tutti i transiti: se ce ne sono $N$, il rumore casuale si media e il rapporto segnale/rumore cresce come $\sqrt{N}$:

$$\text{SNR} \approx \frac{\delta}{\sigma}\sqrt{N_{\text{punti in transito}}}$$

Per sommarli però bisogna sapere **dove** sono, cioè conoscere $P$ e $t_0$, che è proprio quello che cerchiamo. Tutto il progetto ruota attorno a questo: provare tanti periodi possibili e vedere quale fa "allineare" i cali.

> [!tip] In una frase
> Cerchiamo un segnale rettangolare periodico, molto stretto e molto debole, nascosto in un segnale rumoroso lungo anni.
