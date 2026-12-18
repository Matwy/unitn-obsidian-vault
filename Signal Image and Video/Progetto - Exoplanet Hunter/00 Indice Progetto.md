---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Progetto – Exoplanet Hunter

Trovare esopianeti nelle curve di luce di Kepler usando tecniche di elaborazione dei segnali.

## Obiettivo della demo
1. Si sceglie una stella osservata da Kepler.
2. Si scarica la sua curva di luce.
3. Si mostra il segnale grezzo, con tutto il rumore.
4. Preprocessing: si vede come cambia il segnale.
5. BLS (Box Least Squares) trova una periodicità sospetta.
6. Si mostra il transito e la curva ripiegata (*folded*) sul periodo.
7. Si stimano periodo, profondità e durata del transito.

**Extra (verso 9/10):** *Exoplanet Discovery Challenge*: una stella a caso tra quelle preparate, il sistema la analizza e confronta il risultato con l'etichetta nota; uno slider di rumore mostra quando il pianeta smette di essere rilevabile.

> [!warning] Da non promettere
> Nessuna "nuova scoperta". Il punto forte è recuperare da soli segnali debolissimi da osservazioni reali.

## Base di partenza
Il metodo è noto: riferimenti e possibile contributo personale in [[00b Stato dell'arte e riferimenti]].

## Test di fattibilità
Pipeline completa provata su dati Kepler reali: [[99 Test di fattibilità - risultati]] (codice in `codice/`).

## Percorso di studio

| # | Argomento | Stato |
| --- | --- | --- |
| 01 | [[01 L'idea - il metodo dei transiti]] | fatto |
| 02 | [[02 Il dato - la curva di luce di Kepler]] | fatto |
| 03 | [[03 Il rumore e il preprocessing]] | in corso |
| 04 | Cercare la periodicità: BLS | |
| 05 | Phase folding e stima dei parametri | |
| 06 | Affidabilità e falsi positivi | |
| 07 | Architettura software e dashboard | |
