---
date: 2026/10/01
tags:
  - SIV/images1
pdf: "[[03-images-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 01 – Segnali multidimensionali e acquisizione delle immagini
Slide: [[03-images-1.pdf#page=2|slide 2]] → [[03-images-1.pdf#page=10|slide 10]] · [[00 Indice Images 1|↑ Indice]]

## Cosa vedremo ([[03-images-1.pdf#page=2|slide 2]])
- **Da segnali 1D a m-D** (immagini): processo di acquisizione, rappresentazione nel dominio dello spazio e della frequenza
- **Sistemi analogici multidimensionali**: estensione di risposta all'impulso e convoluzione
- **Conversione A/D**: campionamento 2D, quantizzazione dei segnali visivi, rappresentazione del colore
- **Sistemi digitali multidimensionali**: convoluzione 2D discreta, DFT 2D e filtraggio in frequenza

## Segnali multidimensionali ([[03-images-1.pdf#page=3|slide 3]])
Alcuni segnali hanno bisogno di **più di una dimensione** per essere espressi:

| Segnale | Dimensioni | Notazione |
|---|---|---|
| Immagine "classica" | 2 (spazio) | $i(x,y)$ |
| Dati volumetrici (TAC, risonanza magnetica NMR) | 3 (spazio) | $d(x,y,z)$ |
| Video | 3 (spazio + tempo) | $v(x,y,t)$ |
| Point cloud in movimento | 4 (spazio 3D + tempo) | $c(x,y,z,t)$ |

- Parte della teoria vista per i segnali 1D va **adattata** a questi domini più complessi.
- Per ora ci concentriamo sulle **immagini** (segnali 2D nel dominio dello spazio):
  - l'estensione al 3D spaziale $(x,y,z)$ è quasi banale;
  - il dominio misto spazio-tempo (video) verrà introdotto più avanti.

> [!info] Cambio di "variabile indipendente"
> In 1D la variabile era il **tempo** $t$; ora sono le **coordinate spaziali** $(x,y)$. Di conseguenza la frequenza diventa **frequenza spaziale** (quante oscillazioni per unità di spazio) e l'invarianza temporale diventa **invarianza spaziale**.

## Acquisizione dell'immagine ([[03-images-1.pdf#page=4|slide 4]])
Un'immagine è generata da un **dispositivo di acquisizione** che traduce uno **stimolo fisico m-D** in un **segnale 2D**.

- Lo stimolo può essere **qualunque grandezza fisica**: serve un **sensore** appropriato che converta quel fenomeno in un segnale elettrico.
- Esempi: immagine **ottica** (luce visibile), **SAR** (radar ad apertura sintetica), **raggi X**, **termica** (infrarosso).

## Processo di acquisizione ([[03-images-1.pdf#page=5|slide 5]], [[03-images-1.pdf#page=6|slide 6]])
Indipendentemente dal fenomeno misurato, il processo è sempre simile ed è composto da:

1. **Sistema di formazione dell'immagine**: proietta la "fotografia" desiderata del mondo m-D sul **piano immagine 2D**.
2. **Sensore**: traduce la grandezza fisica sul piano immagine in un **segnale elettrico**.
3. **Registratore** (*recorder*): memorizza il segnale acquisito su un supporto fisico.

L'hardware cambia con la natura del segnale (un sensore ottico è sensibile alla luce visibile, uno termico all'infrarosso, ecc.).

**Esempio: fotocamera digitale** (slide 6)

| Componente | Nella fotocamera | Ruolo |
|---|---|---|
| Formazione dell'immagine | **lenti** | messa a fuoco |
| | **diaframma** | apertura (quanta luce entra) |
| | **otturatore** (*shutter*) | esposizione (per quanto tempo) |
| Sensore | **CCD** o **CMOS** | luce → segnale elettrico |
| Recorder | **RAM**, **memoria flash** | memorizzazione |

## Acquisizione artificiale vs percezione umana ([[03-images-1.pdf#page=7|slide 7]])
- L'uomo percepisce solo un **sottoinsieme** degli stimoli fisici possibili (es. solo la luce **visibile**, non infrarosso o ultravioletto); le macchine possono fare di più.
- I meccanismi di percezione umana sono però **molto simili** a quelli artificiali:

| Fotocamera | 1ª lente | diaframma | 2ª lente | pellicola / sensore |
|---|---|---|---|---|
| **Occhio umano** | cornea | iride | cristallino | retina |

## Immagini come segnali matematici ([[03-images-1.pdf#page=8|slide 8]] → [[03-images-1.pdf#page=10|slide 10]])
Prendiamo un'immagine in **toni di grigio**: è un **segnale continuo** $i(x,y)$ la cui **ampiezza** è il valore di **luminanza** nel punto $(x,y)$.

Tre modi utili di "guardarla":
1. **Come immagine** (slide 8): piano $(x,y)$ con il valore codificato come livello di grigio.
2. **Come superficie** nello spazio (slide 9): $i(x,y)$ è l'altezza sopra il punto $(x,y)$ → zone chiare = "montagne", zone scure = "valli".
3. **Come scan line** (slide 10): si estrae il **profilo di intensità** lungo una riga ($y=y_0$) o una colonna, ottenendo un segnale **1D** $i(x, y_0)$ su cui ragionare come nelle Theory 1–2.

> [!tip] Perché la scan line è utile
> Molti concetti 2D (bordi, quantizzazione, dithering, PSF) si capiscono meglio guardando una sola riga: un bordo netto nell'immagine è un **gradino** nella scan line.

## Autoverifica
> [!question]- Fai esempi di segnali a 2, 3 e 4 dimensioni.
> Immagine $i(x,y)$; volume TAC/NMR $d(x,y,z)$ o video $v(x,y,t)$; point cloud in movimento $c(x,y,z,t)$.

> [!question]- Quali sono le tre componenti di un sistema di acquisizione? Esempio in una fotocamera.
> Formazione dell'immagine (lenti, diaframma, otturatore), sensore (CCD/CMOS), registratore (RAM/flash).

> [!question]- Che analogia c'è tra occhio umano e fotocamera?
> Cornea ↔ 1ª lente, iride ↔ diaframma, cristallino ↔ 2ª lente, retina ↔ pellicola/sensore.

> [!question]- In quali modi si può rappresentare un'immagine in scala di grigi?
> Come segnale $i(x,y)$ con ampiezza = luminanza, come superficie 3D, oppure tramite scan line (profilo di intensità 1D lungo una riga o colonna).
