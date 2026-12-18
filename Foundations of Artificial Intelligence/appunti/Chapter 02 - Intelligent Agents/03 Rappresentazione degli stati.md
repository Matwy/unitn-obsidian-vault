---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter02
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 03 – Rappresentazione degli stati
Slide: [[HANDOUTS-02-IntelligentAgents.pdf#page=25|slide 25]] → [[HANDOUTS-02-IntelligentAgents.pdf#page=28|slide 28]] · [[00 Indice Chapter 02|↑ Indice]]

## Tre modi di rappresentare stati e transizioni ([[HANDOUTS-02-IntelligentAgents.pdf#page=25|slide 25]])

| Rappresentazione | Uno stato è… |
|---|---|
| **Atomic** | una **scatola nera** senza struttura interna |
| **Factored** | un **vettore di valori di attributi** |
| **Structured** | contiene **oggetti**, ciascuno con attributi propri e **relazioni** con altri oggetti |

- **Potere espressivo** e **complessità computazionale** crescono da atomic a structured.
- La realtà è rappresentata a **diversi livelli di astrazione**.

## Atomic ([[HANDOUTS-02-IntelligentAgents.pdf#page=26|slide 26]])
- Ogni stato del mondo è **indivisibile**, senza struttura interna.
- Stato = uno tra una collezione di **valori di stato discreti**. Es. percorsi: $\{Trento,Rovereto,Verona,\dots\}$.
- ⟹ **unica proprietà**: essere **identico o diverso** da un altro stato.
- **Altissimo livello di astrazione** ⟹ molti dettagli ignorati.
- Algoritmi che lavorano con rappresentazioni atomiche (o le trattano come tali): **search e game-playing**, **hidden Markov models**, **Markov decision processes**.

## Factored ([[HANDOUTS-02-IntelligentAgents.pdf#page=27|slide 27]])
- Ogni stato è un **vettore di valori di attributi**. Es. di attributi: $\langle zone,\{dirty,clean\}\rangle$, $\langle town,speed\rangle$.
- Stato = **combinazione di valori**. Es. $\langle A,dirty\rangle$, $\langle Trento,40\text{km/h}\rangle$.
- Stati distinti possono **condividere** alcuni valori ($\langle Trento,40\rangle$ e $\langle Trento,47\rangle$); sono **identici sse tutti gli attributi coincidono**, quindi per essere diversi devono differire **in almeno un valore**.
- Può rappresentare **incertezza** (es. ignoranza sulla benzina nel serbatoio ⟹ attributo lasciato **vuoto**).
- **Livello di astrazione più basso** ⟹ meno dettagli ignorati.
- Aree di AI basate su rappresentazioni factored: **constraint satisfaction** e **logica proposizionale**, **planning**, **reti bayesiane**, (la maggior parte del) **machine learning**.

## Structured ([[HANDOUTS-02-IntelligentAgents.pdf#page=28|slide 28]])
- Stati rappresentati con **oggetti** e **relazioni** tra essi. Es. $\forall x.(Men(x)\to Mortal(x))$, $Woman(Maria)$, $Mother\equiv Woman\cap\exists hasChild.Person$.
- **Livello di astrazione più basso**: può rappresentare la realtà **nei dettagli**.
- Aree: **database relazionali**, **logica del primo ordine**, **modelli probabilistici del primo ordine**, **knowledge-based learning**, **comprensione del linguaggio naturale**.

> [!tip] Come si collega al resto del corso
> - **Atomic**: [[00 Indice FAI Chapter 03|Chapter 03]] (search), [[00 Indice Chapter 04|Chapter 04]] e [[00 Indice Chapter 06|Chapter 06]] (giochi).
> - **Factored**: [[00 Indice Chapter 05|Chapter 05]] (CSP: variabili con valori).
> - **Structured**: logica del primo ordine (capitoli successivi).

## Autoverifica
> [!question]- Quali sono i tre tipi di rappresentazione e come variano espressività e costo?
> Atomic, factored, structured: espressività e complessità computazionale crescono.

> [!question]- Cosa si può dire di due stati in una rappresentazione atomica?
> Solo se sono identici o diversi.

> [!question]- Quando due stati factored sono identici?
> Se e solo se tutti gli attributi hanno gli stessi valori.

> [!question]- Come si rappresenta l'incertezza in una rappresentazione factored?
> Lasciando vuoto un attributo (es. benzina ignota).

> [!question]- Un esempio di area per ogni rappresentazione?
> Atomic: search/game-playing. Factored: CSP, planning, reti bayesiane. Structured: logica del primo ordine, database relazionali.
