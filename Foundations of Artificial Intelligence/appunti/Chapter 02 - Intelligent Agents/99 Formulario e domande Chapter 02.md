---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter02
  - ripasso
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 99 – Formulario e domande d'esame (Chapter 02)
[[00 Indice Chapter 02|↑ Indice]]

## Formulario

### Agenti

| | Definizione |
|---|---|
| Agente | percepisce con **sensori**, agisce con **attuatori** |
| Percept / percept sequence | input di un istante / storia completa |
| Agent function | $f:P^*\to A$ (astratta) |
| Agent program | implementazione di $f$ |
| Agente razionale | per ogni percept sequence sceglie l'azione che **massimizza la performance attesa**, date le prove e la conoscenza incorporata |
| 4 ingredienti | azioni, prior knowledge, percept sequence, performance measure |
| Aspirapolvere | $[A,Dirty]\to Suck$; sporco ⟹ Suck, altrimenti vai nell'altro quadrato |

### PEAS e ambienti

| | |
|---|---|
| PEAS | Performance, Environment, Actuators, Sensors |
| Dimensioni | single/multi-agent; fully/partially observable; deterministic/stochastic; episodic/sequential; static/dynamic; discrete/continuous |
| Multi-agent | competitive (comportamento randomizzato) / cooperative (comunicazione) |
| Stocastico vs nondeterministico | con probabilità / senza |
| Semidynamic | cambia il punteggio, non l'ambiente (scacchi con orologio) |
| Known vs unknown | conoscenza delle "leggi" dell'ambiente; **ortogonale** a observable |
| Più semplice | fully obs., single-agent, deterministic, episodic, static, discrete |
| Più realistico | partially obs., multi-agent, stochastic, sequential, dynamic, continuous |

### Rappresentazioni

| | Stato | Aree |
|---|---|---|
| Atomic | scatola nera | search, giochi, HMM, MDP |
| Factored | vettore di attributi | CSP, logica proposizionale, planning, reti bayesiane, ML |
| Structured | oggetti + relazioni | DB relazionali, FOL, NLU |

## Domande tipiche d'esame

> [!question]- Definisci agente razionale e i suoi ingredienti.
> Vedi [[01 Agenti e ambienti - agente razionale]].

> [!question]- Dai il PEAS di un sistema (taxi, diagnosi medica, robot raccoglitore, aspirapolvere).
> Vedi [[02 Task environments - PEAS e proprietà]].

> [!question]- Classifica un ambiente (es. scacchi, poker, taxi) sulle 6 dimensioni.
> Scacchi con orologio: fully observable, multi-agent competitive, deterministic, sequential, semidynamic, discrete. Taxi: partial, multi, stochastic, sequential, dynamic, continuous.

> [!question]- Differenza tra stocastico e nondeterministico; tra deterministico e parzialmente osservabile?
> Stocastico: esiti con probabilità; nondeterministico: possibili esiti senza probabilità. Un ambiente parzialmente osservabile può sembrare stocastico perché non si traccia tutto lo stato.

> [!question]- Known vs. fully observable?
> Ortogonali: solitario = known ma partially observable; gioco sconosciuto = unknown ma fully observable.

> [!question]- Perché l'aspirapolvere razionale dipende dalla misura di performance?
> Con penalità per i movimenti l'agente che continua a muoversi non è razionale: meglio no_op quando tutto è pulito.

> [!question]- Atomic, factored, structured: differenze ed esempi.
> Vedi [[03 Rappresentazione degli stati]].
