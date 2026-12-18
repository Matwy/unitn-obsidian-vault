---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter02
Materia: "[[Foundations of Artificial Intelligence]]"
---
# Chapter 02 – Intelligent Agents

Slide: [[HANDOUTS-02-IntelligentAgents.pdf]] (Sebastiani, 28 slide, versione del 14/09/2026; HANDOUTS = senza animazioni. Con animazioni: [[02-IntelligentAgents.pdf]])

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre direttamente quella slide negli HANDOUTS.

> [!tip] Perché è importante
> È il capitolo di **vocabolario** di tutto il corso. Le proprietà degli ambienti (osservabile, deterministico, …) e i tre tipi di rappresentazione dello stato vengono richiamati in ogni capitolo successivo ([[00a Prerequisiti Chapter 04]], [[00a Prerequisiti Chapter 05]], [[00a Prerequisiti Chapter 06]]). Non ha prerequisiti: non serve un file dedicato.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Agenti e ambienti - agente razionale]] | 3–10 |
| 2 | [[02 Task environments - PEAS e proprietà]] | 11–23 |
| 3 | [[03 Rappresentazione degli stati]] | 24–28 |
| ★ | [[99 Formulario e domande Chapter 02]] | ripasso |

## Mappa del capitolo
```mermaid
graph TD
  A["Agente = sensori + attuatori"] --> B["Agent function f: P* → A<br/>implementata da un agent program"]
  B --> C["Agente razionale:<br/>massimizza la performance attesa"]
  C --> D["Task environment: PEAS"]
  D --> E["6 dimensioni dell'ambiente<br/>+ known/unknown"]
  C --> F["Rappresentazione dello stato:<br/>atomic / factored / structured"]
```

## Il filo logico in 5 righe
1. Un **agente** percepisce l'ambiente con **sensori** e agisce con **attuatori**. Il suo comportamento è la **agent function** $f:P^*\to A$ (da sequenze di percept ad azioni), realizzata da un **agent program**.
2. Un agente è **razionale** se per ogni sequenza di percept sceglie l'azione che **massimizza la performance attesa**, date le prove percepite e la conoscenza incorporata. Razionale non vuol dire onnisciente: conta la **misura di performance**.
3. Per progettare un agente si specifica il **task environment** con **PEAS**: Performance, Environment, Actuators, Sensors.
4. Gli ambienti si classificano su **6 dimensioni** (agenti, osservabilità, determinismo, episodi, dinamica, discretezza) e si distingue **known/unknown**.
5. Gli stati si rappresentano in modo **atomic**, **factored** o **structured**: più potere espressivo, più costo computazionale.
