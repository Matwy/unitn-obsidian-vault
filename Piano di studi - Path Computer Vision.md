# Piano di studi: LM Artificial Intelligence Systems, path Computer Vision

**Curriculum:** A - Methodologies and Applications, **path:** Computer Vision
**Totale:** 120 CFU, cioè 4 semestri da 30 CFU

> [!info] Fonti
> - Struttura (coorte 2026-27): [pagina del programma](https://corsi.unitn.it/en/artificial-intelligence-systems/program/overview)
> - Semestri e docenti: [Manifesto 2025-26](https://corsi.unitn.it/sites/cds/files/2025-10/manifesto-lm-ais-25-26_0.pdf), l'ultimo pubblicato; il 2026-27 non l'ho trovato
> - ⚠️ Deep Learning Lab e MDP & RL non compaiono nel manifesto 2025-26, quindi il loro semestre va **verificato**

---

## 1. Da cosa sono fatti i 120 CFU

| Blocco | CFU | Cosa |
|---|---|---|
| Obbligatori comuni | 42 | FAI 12, ML 12, Deep Learning Lab 6, NLU 6, + 1 a scelta tra 3 (6) |
| Path Computer Vision | 18 | CV 6, Advanced CV 6, Trends & Applications of CV 6 |
| Depth requirement | 18 | 3 corsi da una lista (1° o 2° anno) |
| Libera scelta | 12 | qualsiasi corso attivato, in genere 2 corsi |
| Tirocinio | 6 | Internship |
| Tesi | 24 | Thesis |
| **Totale** | **120** | |

---

## 2. Le scelte da fare

### A) Obbligatorio "1 su 3" (6 CFU), 1° anno

| Corso | Sem | Note |
|---|---|---|
| **Signal, Image and Video** ⭐ | I | **consigliato per il path CV** (a meno che non sia già coperto da "Tecnologie multimediali" in triennale) |
| Law and Ethics in AI | I | |
| Markov Decision Processes and RL | ? | nuovo, semestre da verificare |

### B) Depth requirement (18 CFU, cioè 3 corsi)

| Corso                                    | Anno           | Sem |
| ---------------------------------------- | -------------- | --- |
| Artificial and Biological Neural Systems | 1              | I   |
| Automated Reasoning                      | 1              | II  |
| Introduction to Robotics                 | 1              | II  |
| Autonomous Software Agents               | 1 (2 sul sito) | II  |
| Bio-Inspired AI                          | 2              | I   |
| Automated Planning: Theory and Practice  | 2              | I   |
| Human-Machine Dialogue                   | 2              | I   |

### C) Libera scelta (12 CFU)

Il manifesto consiglia di pescare **prima** tra i corsi di path e depth che non hai già scelto (sono approvati in automatico), **poi** dalla lista dei corsi a libera scelta. Quelli utili per CV/DL:

| Corso                                  | Anno | Sem  | Perché                                                    |
| -------------------------------------- | ---- | ---- | --------------------------------------------------------- |
| Foundation Models                      | 2    | I    | modelli vision-language, è del path Methodologies         |
| Advanced Topics in ML and Optimization | 2    | I    | teoria ML/ottimizzazione                                  |
| GPU Computing                          | 1    | II   | CUDA, training efficiente                                 |
| Causality                              | 2    | I    |                                                           |
| Quantum Machine Learning               | 2    | I    |                                                           |
| Immersive Technologies                 | 1    | II   | AR/VR, collegato alla visione                             |
| Research Project (12 CFU)              | 1-2  | I-II | da solo copre tutti i 12 CFU, utile come anticipo di tesi |

---

## 3. Piano semestre per semestre (proposta, 30 CFU ciascuno)

### 🟦 1° anno, semestre I: 30 CFU

| Corso | CFU | Tipo |
|---|---|---|
| Foundations of Artificial Intelligence | 12 | obbligatorio |
| Machine Learning (parte I + parte II) | 12 | obbligatorio |
| Signal, Image and Video | 6 | 1 su 3 |

### 🟦 1° anno, semestre II: 30 CFU

| Corso                                            | CFU | Tipo                 |
| ------------------------------------------------ | --- | -------------------- |
| Natural Language Understanding                   | 6   | obbligatorio         |
| Deep Learning Lab                                | 6   | obbligatorio (sem ?) |
| **Computer Vision**                              | 6   | path CV              |
| **Introduction to Robotics** ✅                   | 6   | depth #1             |
| Automated Reasoning / Autonomous Software Agents | 6   | depth #2             |

### 🟩 2° anno, semestre I: 30 CFU

| Corso | CFU | Tipo |
|---|---|---|
| **Advanced Computer Vision** | 6 | path CV |
| **Trends and Applications of CV** | 6 | path CV |
| Bio-Inspired AI / Automated Planning / Human-Machine Dialogue | 6 | depth #3 |
| Libera scelta (es. Foundation Models) | 6 | libera |
| Libera scelta (es. Advanced Topics in ML) | 6 | libera |

### 🟩 2° anno, semestre II: 30 CFU

| Corso | CFU | Tipo |
|---|---|---|
| Internship (tirocinio) | 6 | obbligatorio |
| Thesis | 24 | obbligatorio |

> [!tip] Dove c'è flessibilità
> - **Machine Learning (12 CFU)** dal 2026-27 si fa tutto nel semestre I (parte I + parte II): con FAI e SIV il semestre è già pieno, quindi Artificial and Biological Neural Systems (sem I) non ci sta.
> - **Se Deep Learning Lab è nel semestre I:** il semestre I sale a 36 CFU, e nel semestre II si libera posto per un depth o un libera scelta in più.
> - **Per alleggerire il 2° anno:** anticipa al 1° anno un libera scelta del semestre II (es. GPU Computing) e lascia un solo libera scelta nel semestre 2-I.
> - **Per anticipare la tesi:** usa il Research Project (12 CFU) come libera scelta, sullo stesso tema della tesi.
> - Tirocinio e tesi si possono anche spostare in parte nel semestre 2-I, se gli esami lo permettono.

---

## 4. Riepilogo visivo

```
ANNO 1 ─ Sem I   │ FAI(12) │ ML(12) │ SIV(6)
ANNO 1 ─ Sem II  │ NLU(6) │ DL Lab(6) │ CV(6) │ Intro Robotics(6) │ Depth(6)
ANNO 2 ─ Sem I   │ ACV(6) │ Trends CV(6) │ Depth(6) │ Free(6) │ Free(6)
ANNO 2 ─ Sem II  │ Tirocinio(6) │ Tesi(24)
```

Corsi del filone CV: **SIV → CV → Advanced CV + Trends of CV** (+ Deep Learning Lab, Foundation Models)
