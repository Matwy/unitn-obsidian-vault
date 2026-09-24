---
date: 2026/09/22
tags:
  - SIV/theory1
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Segnali e sistemi
Slide: [[01-theory-1.pdf#page=2|slide 2]] → [[01-theory-1.pdf#page=6|slide 6]] · [[00 Indice Theory 1|↑ Indice]]

## Cosa vedremo in questa sezione ([[01-theory-1.pdf#page=2|slide 2]])
- Cos'è un **segnale**
- Cos'è un **sistema**, con il caso speciale dei sistemi **LTI**
- Come segnali e sistemi **interagiscono**
  - caso lineare → **convoluzione**
  - caso non lineare → **relazione ingresso/uscita**
- Segnali nel **dominio della frequenza** e **trasformata di Fourier**
- **Filtri** nel dominio della frequenza

## Segnali ([[01-theory-1.pdf#page=3|slide 3]])
Un **segnale** è una **funzione che trasporta informazione** su un dato fenomeno.
- Può essere visto come la **variazione, in un dato dominio** (tempo, spazio), **di una grandezza fisica** (corrente, luce, pressione, tensione, ...).
- La **stessa informazione** può essere associata a **segnali diversi** che la rappresentano.

**Esempio della slide** (catena radio):
```mermaid
graph LR
  A[segnale acustico] -->|trasduttore: microfono| B[segnale elettrico]
  B -->|trasmettitore radio| C[segnale elettromagnetico]
  C -->|ricevitore radio| D[segnale elettrico]
  D -->|trasduttore: altoparlante| E[segnale acustico]
```
La voce è la stessa informazione, ma passa per quattro segnali fisicamente diversi.

## Sistemi ([[01-theory-1.pdf#page=4|slide 4]])
Un **sistema** è un generico apparato, **hardware o software**, che **modifica il segnale** in qualche modo.
- Nell'esempio precedente microfono, trasmettitore, ricevitore e altoparlante sono tutti sistemi. Ma **anche il cavo** che collega il microfono al trasmettitore è un sistema (lo attenua, aggiunge rumore...).
- Più in generale il segnale può essere **smussato, attenuato, amplificato, tagliato, memorizzato**, ecc.: ogni operazione richiede un sistema che la esegua.

## Segnali vs matematica ([[01-theory-1.pdf#page=5|slide 5]])
I segnali si rappresentano come **funzioni di una o più variabili**:

| Segnale | Funzione | Descrive |
|---|---|---|
| **Audio** | $x(t)$ | l'intensità del suono a un dato istante |
| **Immagine** | $I(x,y)$ | luminanza e/o colore di un punto dello spazio |
| **Video** | $V(x,y,t)$ | luminanza e/o colore di un punto dello spazio a un dato istante |

Il video è quindi un segnale a **tre dimensioni** (due spaziali + una temporale).

## Sistemi vs matematica ([[01-theory-1.pdf#page=6|slide 6]])
Un sistema si rappresenta come una **funzione composta** che mappa un segnale in un altro:
$$
x(\cdot)\;\longrightarrow\;\boxed{\text{SYSTEM}}\;\longrightarrow\; y(\cdot) = \Im\big(x(\cdot)\big)
$$

Sarebbe utile esprimere $\Im(\cdot)$ in **forma analitica**, per poter **predire la risposta** del sistema a qualsiasi ingresso.
- Questo è **difficile o impossibile in generale**...
- ...**tranne** per una classe speciale di sistemi: i sistemi **lineari e tempo-invarianti** (LTI) → [[02 Sistemi LTI, risposta all'impulso e convoluzione]].

## Autoverifica
> [!question]- Cos'è un segnale? Fai un esempio in cui la stessa informazione è portata da segnali diversi.
> Una funzione che trasporta informazione: la variazione di una grandezza fisica in un dominio (tempo, spazio). Es. la voce: acustico → elettrico (microfono) → elettromagnetico (radio) → elettrico → acustico (altoparlante).

> [!question]- Cos'è un sistema? Un cavo è un sistema?
> Qualsiasi apparato hw o sw che modifica un segnale. Sì: anche un cavo lo modifica (attenuazione, rumore).

> [!question]- Come si rappresentano matematicamente audio, immagine e video?
> $x(t)$, $I(x,y)$, $V(x,y,t)$.

> [!question]- Perché ci interessano in particolare i sistemi LTI?
> Perché solo per loro si riesce a scrivere in forma analitica la mappa $\Im$ ingresso→uscita, e quindi a predire la risposta a qualsiasi ingresso.
