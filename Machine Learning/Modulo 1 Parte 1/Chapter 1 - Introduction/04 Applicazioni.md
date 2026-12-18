---
date: 2026/11/26
tags:
  - ML/modulo1
  - ML/chapter1
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Domini applicativi
Slide: [[Machine Learning-Chapter-1.pdf#page=21|slide 21]] → [[Machine Learning-Chapter-1.pdf#page=43|slide 43]] · [[00 Indice Chapter 1|↑ Indice]]

Queste slide sono **solo immagini** di applicazioni, molte dal gruppo di ricerca di Melgani. Non serve impararle a memoria: servono come **riserva di esempi** da citare all'orale. Per ognuna ho indicato il tipo di task (vedi [[01 Segnali e tipi di apprendimento|file 01]]).

| Slide | Applicazione | Segnale | Tipo di task |
|---|---|---|---|
| [[Machine Learning-Chapter-1.pdf#page=22\|22–24]] | **Analisi di immagini da drone (UAV)**: classificazione pixel per pixel in erba, albero, asfalto, auto, pannello solare, vigneto, tetti, suolo, persone, facciate, strisce pedonali, ombra; confronto con la ground-truth | 2-D / n-D | multiclasse (pixel-based) |
| [[Machine Learning-Chapter-1.pdf#page=25\|25]] | **Mappatura su larga scala** | immagini satellitari | multiclasse |
| [[Machine Learning-Chapter-1.pdf#page=26\|26]] | **Batimetria** (profondità dei fondali) | multispettrale | regressione |
| [[Machine Learning-Chapter-1.pdf#page=27\|27]] | **Object detection** | immagine | localizzazione + classificazione |
| [[Machine Learning-Chapter-1.pdf#page=28\|28]] | **Riconoscimento di eventi** | immagine / video | classificazione |
| [[Machine Learning-Chapter-1.pdf#page=29\|29]] | **Segmentazione semantica** | immagine | multiclasse per pixel |
| [[Machine Learning-Chapter-1.pdf#page=30\|30]] | **Image captioning**: "Lots of cars parked closely with many empty parking spaces in the parking lot." | immagine | captioning |
| [[Machine Learning-Chapter-1.pdf#page=31\|31]] | **Image retrieval** (ricerca di immagini simili) | immagine | ranking |
| [[Machine Learning-Chapter-1.pdf#page=32\|32]] | **Sintesi testo → immagine** | testo | generazione |
| [[Machine Learning-Chapter-1.pdf#page=33\|33]] | **Videosorveglianza**: tracciamento di più persone, analisi del comportamento | video | detection + tracking + classificazione |
| [[Machine Learning-Chapter-1.pdf#page=34\|34–35]] | **Biometria** (riconoscimento di persone) | immagine | multiclasse / verifica binaria |
| [[Machine Learning-Chapter-1.pdf#page=36\|36–37]] | **Georadar (GPR)**: serbatoi interrati, ispezione del calcestruzzo, discariche, archeologia, strutture sotterranee. Catena: pre-processing → segmentazione → **localizzazione** dell'oggetto (posizione e profondità) → riconoscimento del **materiale** | 2-D (radargramma) | detection + regressione + classificazione |
| [[Machine Learning-Chapter-1.pdf#page=38\|38]] | **Chemometria** (analisi chimica da spettri) | 1-D (spettro) | regressione (es. il saccarosio della slide 11) |
| [[Machine Learning-Chapter-1.pdf#page=39\|39]] | **Previsione della radiazione solare** | serie temporale 1-D | regressione |
| [[Machine Learning-Chapter-1.pdf#page=40\|40]] | **Agricoltura** | immagini | classificazione / regressione |
| [[Machine Learning-Chapter-1.pdf#page=41\|41]] | **Tecnologie assistive** (es. aiuto a persone non vedenti) | immagine | detection / captioning |
| [[Machine Learning-Chapter-1.pdf#page=42\|42]] | **Rilevamento di patologie cardiache**: cuore → segnale ECG → pre-processing → feature extraction/selection → classificazione → patologia | 1-D (ECG) | binaria / multiclasse |
| [[Machine Learning-Chapter-1.pdf#page=43\|43]] | **Rilevamento del COVID-19** (casi 0–3, immagini mediche) | 2-D | multiclasse (casi 0–3) |

> [!example] Due esempi da tenere pronti per l'orale
> **ECG (slide 42)**: ripercorre **esattamente** lo schema a blocchi (acquisizione → pre-processing → feature extraction/selection → classificazione → decisione). È un ottimo esempio per la domanda 34. È anche un caso in cui i costi degli errori sono molto diversi: un **mancato allarme** (malato non rilevato) costa molto più di un **falso allarme** → rischio minimo e ROC.
> **GPR (slide 37)**: mostra che un sistema reale è una **catena di più task** (segmentazione, localizzazione = regressione, materiale = classificazione).
