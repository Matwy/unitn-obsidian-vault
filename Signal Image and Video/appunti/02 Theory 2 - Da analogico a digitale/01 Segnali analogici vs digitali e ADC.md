---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Segnali analogici vs digitali e conversione ADC
Slide: [[02-theory-2.pdf#page=2|slide 2]] → [[02-theory-2.pdf#page=5|slide 5]] · [[00 Indice Theory 2|↑ Indice]]

## Cosa vedremo in questa sezione ([[02-theory-2.pdf#page=2|slide 2]])
- Segnali analogici vs digitali
- Conversione analogico → digitale
  - campionamento ideale, teorema di Nyquist, aliasing
  - quantizzazione e rumore di quantizzazione
  - bitrate
- Sistemi digitali
  - convoluzione discreta
  - segnali discreti nel dominio della frequenza (DFT)
  - filtraggio nel dominio della frequenza digitale

## Segnali analogici ([[02-theory-2.pdf#page=3|slide 3]])
I segnali acquisiti dai **sensori** sono tipicamente in forma **analogica**, cioè:
- **continui nel tempo/spazio**: definiti in *ogni* istante (o in ogni punto, per le immagini)
- **continui in ampiezza**: possono assumere *qualsiasi* valore in un certo intervallo

Un segnale di questo tipo, $x(t)$, **non può essere gestito direttamente da un computer**: è necessario convertirlo in **formato binario**.

## Analogico vs digitale ([[02-theory-2.pdf#page=4|slide 4]])
I segnali digitali hanno diversi **vantaggi** rispetto alle controparti analogiche:

| Vantaggio | Perché |
|---|---|
| **Elaborazione più facile** | l'elaborazione analogica richiede hardware dedicato; quella digitale si fa in **software** su un computer |
| **Trasmissione più facile** | i segnali digitali si trasmettono più facilmente e in modo più **robusto** sulle reti dati (es. Internet) |
| **Memorizzazione più facile** | possono essere **compressi** e archiviati a costi bassissimi |
| **Interfacciamento / interoperabilità** | i dati digitali si trasferiscono, **transcodificano** e scambiano facilmente tra sistemi/standard diversi |

## Conversione analogico-digitale, ADC ([[02-theory-2.pdf#page=5|slide 5]])
Un **convertitore analogico-digitale** (*Analog-to-Digital Converter*) è un dispositivo che trasforma un segnale analogico in uno **numerico**.

Esegue **tre operazioni principali, in sequenza**:

| # | Operazione | Cosa discretizza | Appunti |
|---|---|---|---|
| 1 | **Campionamento** (*sampling*) | il **tempo** (o lo spazio) | [[02 Campionamento, Nyquist e aliasing]] |
| 2 | **Quantizzazione** (*quantization*) | l'**ampiezza** | [[03 Quantizzazione, rumore di quantizzazione e SNR]] |
| 3 | **Codifica** (*coding*) | rappresentazione **numerica** (binaria) dei campioni | [[04 Codifica e bitrate]] |

L'obiettivo è eseguire queste operazioni **preservando il contenuto del segnale**.

> [!info] Anticipazione del risultato chiave
> - Il **campionamento** può essere fatto **senza perdere informazione** (se rispetta il criterio di Nyquist).
> - La **quantizzazione** perde **sempre** un po' di informazione, ma la perdita si controlla con il numero di bit.

## Autoverifica
> [!question]- Perché un segnale analogico non può essere gestito da un computer?
> Perché è continuo nel tempo (infiniti istanti) e in ampiezza (infiniti valori possibili): un computer lavora con un numero finito di valori rappresentati in binario.

> [!question]- Quali sono i quattro vantaggi del digitale rispetto all'analogico?
> Elaborazione (software invece di hardware dedicato), trasmissione (più robusta sulle reti), memorizzazione (compressione, costo basso), interoperabilità (transcodifica e scambio tra sistemi).

> [!question]- Quali sono le tre operazioni di un ADC e in che ordine?
> Campionamento (tempo) → quantizzazione (ampiezza) → codifica (bit).
