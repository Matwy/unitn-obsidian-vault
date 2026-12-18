---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter05
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Chapter 05 – Constraint Satisfaction Problems

Slide: [[HANDOUTS-05-CSPs.pdf]] (Sebastiani, 57 slide, versione del 07/09/2026; HANDOUTS = senza animazioni. Con animazioni: [[05-CSPs.pdf]])

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella slide negli HANDOUTS (che hanno più pagine PDF per alcune slide, il link punta alla versione finale/completa).

> [!tip] Parti da qui
> Il capitolo cambia **rappresentazione degli stati**: da atomica (Ch. 03–04) a **fattorizzata** (variabili + valori + vincoli). Se non ti è chiaro cosa sia DFS/backtracking, un'euristica, o cosa voglia dire "arco" in un grafo, leggi prima [[00a Prerequisiti Chapter 05]].

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Chapter 05]] | – |
| 1 | [[01 CSP - definizioni ed esempi]] | 3–18 |
| 2 | [[02 Constraint Propagation - Node e Arc Consistency]] | 19–31 |
| 3 | [[03 Path Consistency e K-Consistency]] | 32–34 |
| 4 | [[04 Backtracking Search e euristiche]] | 35–42 |
| 5 | [[05 Interleaving Search and Inference - FC e MAC]] | 43–45 |
| 6 | [[06 Local Search con CSP - Min-Conflicts]] | 46–49 |
| 7 | [[07 Sfruttare la struttura dei CSP]] | 50–57 |
| ★ | [[99 Formulario e domande Chapter 05]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A["CSP = ⟨X, D, C⟩<br/>stato fattorizzato"] --> B["Search con CSP"]
  A --> L["Local search<br/>(Min-Conflicts)"]
  A --> S["Struttura del grafo<br/>dei vincoli"]
  B --> P["Inferenza = constraint propagation"]
  B --> BT["Backtracking search<br/>(DFS + test incrementale)"]
  P --> P1["node consistency (1)"]
  P --> P2["arc consistency (2): FC, AC-3"]
  P --> P3["path / k-consistency"]
  BT --> H1["Variabile: MRV, degree"]
  BT --> H2["Valore: least constraining"]
  BT --> I["Interleaving: FC o MAC"]
  S --> S1["componenti indipendenti"]
  S --> S2["alberi: O(n d²)"]
  S --> S3["cutset conditioning"]
  S --> S4["symmetry breaking"]
```

## Il filo logico in 6 righe
1. Un **CSP** è definito da **variabili**, **domini** e **vincoli**; una **soluzione** è un assegnamento **completo e consistente**. Lo stato è **fattorizzato**: gli algoritmi sfruttano la struttura e usano euristiche **generali**, non specifiche del problema.
2. Idea chiave: **eliminare grandi porzioni dello spazio di ricerca in un colpo solo**, scoprendo quali combinazioni variabile/valore violano i vincoli.
3. **Constraint propagation** (inferenza): usa i vincoli per **ridurre i domini**. Livelli crescenti di forza (e costo): node → **arc** (FC, AC-3) → path → k-consistency.
4. **Backtracking search** = DFS che assegna **una variabile per volta** con test incrementale dei vincoli. Si accelera con **MRV + degree** (quale variabile), **least constraining value** (quale valore) e **inferenza** a ogni passo (FC o **MAC**).
5. **Local search** sui CSP: parto da un assegnamento **completo** (anche violato) e riassegno variabili in conflitto con **min-conflicts**.
6. Se il **grafo dei vincoli** ha struttura: sottoproblemi **indipendenti** si risolvono a parte; un **albero** si risolve in $O(nd^2)$; un grafo "quasi albero" con **cutset conditioning**; le **simmetrie** sui valori si rompono con vincoli d'ordine.
