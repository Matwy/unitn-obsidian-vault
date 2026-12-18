---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter02
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 02 – Task environments: PEAS e proprietà
Slide: [[HANDOUTS-02-IntelligentAgents.pdf#page=12|slide 12]] → [[HANDOUTS-02-IntelligentAgents.pdf#page=23|slide 23]] · [[00 Indice Chapter 02|↑ Indice]]

## PEAS ([[HANDOUTS-02-IntelligentAgents.pdf#page=12|slide 12]])
Per progettare un agente razionale si deve specificare il suo **task environment**, cioè i "problemi" di cui gli agenti razionali sono le "soluzioni". Si descrive con quattro elementi (**PEAS**):

| Lettera | Elemento |
|---|---|
| **P** | **Performance measure** |
| **E** | **Environment** |
| **A** | **Actuators** |
| **S** | **Sensors** |

**Esempio semplice: aspirapolvere**
- P: 1 punto per quadrato pulito per time step;
- E: quadrati $A$ e $B$, possibilmente sporchi;
- A: muovi left/right, suck;
- S: posizione propria, presenza di sporco.

### Esempio complesso: taxi autonomo ([[HANDOUTS-02-IntelligentAgents.pdf#page=13|slide 13]])
- **P**: sicurezza, destinazione, profitto, comfort…
- **E**: strade/autostrade, altro traffico, pedoni…
- **A**: sterzo, acceleratore, freno, clacson, altoparlante/display…
- **S**: video, sonar, tachimetro, sensori del motore, GPS…

> [!warning] Obiettivi in conflitto
> Alcuni obiettivi da misurare **possono confliggere** (profitto vs sicurezza, profitto vs comfort) ⟹ servono **compromessi** (*tradeoff*).

### Altri esempi ([[HANDOUTS-02-IntelligentAgents.pdf#page=14|slide 14]])

| Agente | Performance | Environment | Actuators | Sensors |
|---|---|---|---|---|
| **Diagnosi medica** | paziente sano, costi ridotti | paziente, ospedale, personale | domande, test, diagnosi, trattamenti, rinvii | inserimenti da tastiera (sintomi, risultati, risposte) |
| **Analisi immagini satellitari** | categorizzazione corretta | link dal satellite in orbita | display della categorizzazione | array di pixel a colori |
| **Robot raccoglitore** | % di pezzi nei contenitori giusti | nastro con pezzi; contenitori | braccio snodato e mano | camera, sensori degli angoli dei giunti |
| **Controllore di raffineria** | purezza, resa, sicurezza | raffineria, operatori | valvole, pompe, riscaldatori, display | temperatura, pressione, sensori chimici |
| **Tutor di inglese** | punteggio degli studenti al test | studenti, agenzia di test | esercizi, suggerimenti, correzioni | tastiera |

## Le sei dimensioni degli ambienti ([[HANDOUTS-02-IntelligentAgents.pdf#page=15|slide 15]])
Gli ambienti si classificano lungo **6 dimensioni**:
1. single-agent vs. **multi-agent**
2. **fully** vs. **partially** observable
3. **deterministic** vs. **stochastic**
4. **episodic** vs. **sequential**
5. **static** vs. **dynamic**
6. **discrete** vs. **continuous**

### 1. Single-agent vs. multi-agent ([[HANDOUTS-02-IntelligentAgents.pdf#page=16|slide 16]])
Un ambiente è **multi-agent** se contiene **altri agenti** che massimizzano a loro volta una misura di performance **che dipende dalle azioni dell'agente corrente** (condizione essenziale: la distinzione a volte è sottile).

| Caso | Definizione | Esempi | Conseguenza di progetto |
|---|---|---|---|
| **Competitive** | gli obiettivi degli altri **confliggono** o si oppongono ai nostri | scacchi, guerra, taxi (competizione per il parcheggio) | spesso è razionale un comportamento **randomizzato** (imprevedibile) |
| **Cooperative** | gli obiettivi **coincidono** in tutto o in parte | formicaio, fabbrica, taxi (evitare collisioni) | spesso è razionale **comunicare** con gli altri agenti |

### 2. Fully vs. partially observable ([[HANDOUTS-02-IntelligentAgents.pdf#page=17|slide 17]])
- **Fully observable**: i sensori rilevano **lo stato completo** dell'ambiente ⟹ **non serve mantenere uno stato interno** per tenerne traccia.
- **Effectively fully observable**: i sensori rilevano **tutti gli aspetti dello stato rilevanti per la scelta dell'azione** ("rilevante" dipende dalla misura di performance).
- **Partially observable** (es. taxi): sensori **rumorosi o imprecisi**, oppure parti dello stato **inaccessibili** ai sensori.
- Può essere persino **unobservable** (nessun sensore), es. con azioni completamente deterministiche.

### 3. Deterministic vs. stochastic ([[HANDOUTS-02-IntelligentAgents.pdf#page=18|slide 18]])
- **Deterministic**: lo stato successivo è **completamente determinato** dallo stato corrente e dall'azione dell'agente (es. cruciverba).
- Altrimenti:

| Tipo | Significato | Esempi |
|---|---|---|
| **Stochastic** | l'incertezza sugli esiti è **quantificata con probabilità** | dadi, poker, guasti di componenti |
| **Nondeterministic** | le azioni sono caratterizzate dai **possibili esiti**, **senza probabilità** | – |

- In un ambiente **multi-agent** si **ignora l'incertezza** dovuta alle azioni degli altri agenti (gli scacchi sono deterministici anche se nessun agente può prevedere le mosse altrui).
- Un ambiente **parzialmente osservabile** può **sembrare** nondeterministico/stocastico: in pratica, se è impossibile tracciare tutti gli aspetti non osservati, vanno trattati **come** nondeterministici/stocastici (es. taxi).

### 4. Episodic vs. sequential ([[HANDOUTS-02-IntelligentAgents.pdf#page=19|slide 19]])
- **Episodic**: l'esperienza dell'agente è divisa in **episodi atomici**; in ciascuno riceve un percept ed esegue **una sola azione** ⟹ **gli episodi non dipendono dalle azioni precedenti e non influenzano quelli futuri**. Es. agente che individua pezzi difettosi su una linea di montaggio.
- **Sequential**: la decisione corrente **può influenzare le decisioni future** ⟹ le azioni hanno **conseguenze a lungo termine** (scacchi, taxi).
- Gli episodici sono **molto più semplici**: **non serve pianificare in avanti**.

### 5. Static vs. dynamic ([[HANDOUTS-02-IntelligentAgents.pdf#page=20|slide 20]])
- **Dynamic**: può **cambiare mentre l'agente sceglie un'azione** ⟹ deve **continuare a osservare** il mondo mentre decide. **Static** altrimenti. Es.: cruciverba static, taxi dynamic.
- **Semidynamic**: l'ambiente non cambia col tempo, ma **cambia il punteggio** dell'agente. Es.: scacchi con orologio.
- Gli ambienti statici sono più facili.

### 6. Discrete vs. continuous ([[HANDOUTS-02-IntelligentAgents.pdf#page=21|slide 21]])
Lo **stato dell'ambiente**, la gestione del **tempo**, i **percept** e le **azioni** possono essere discreti o continui.
- Cruciverba: stato, tempo, percept e azioni **discreti**.
- Taxi: **continui**.

### Riepilogo ([[HANDOUTS-02-IntelligentAgents.pdf#page=22|slide 22]])

| | Caratteristiche | Esempio |
|---|---|---|
| **Ambiente più semplice** | fully observable, single-agent, deterministic, episodic, static, discrete | aspirapolvere semplice |
| **Ambienti reali (tipicamente)** | partially observable, multi-agent, stochastic, sequential, dynamic, continuous | guida di un taxi |

> [!example] Classificazioni utili
>
> | Ambiente | Obs. | Agenti | Determinismo | Episodi | Dinamica | Discreto |
> |---|---|---|---|---|---|---|
> | Cruciverba | full | single | deterministic | sequential | static | discrete |
> | Scacchi con orologio | full | multi (competitive) | deterministic | sequential | semidynamic | discrete |
> | Poker | partial | multi | stochastic | sequential | static | discrete |
> | Taxi | partial | multi | stochastic | sequential | dynamic | continuous |
>
> (Cruciverba, scacchi con orologio e taxi sono nelle slide; il poker è una mia classificazione e, come in AIMA, può variare con le assunzioni. Le slide rimandano ad AIMA per altri esempi. Ispezione di pezzi difettosi = esempio di ambiente **episodic**.)

## Known vs. unknown ([[HANDOUTS-02-IntelligentAgents.pdf#page=23|slide 23]])
Descrive lo stato di **conoscenza dell'agente (o del progettista)** sulle "leggi fisiche" dell'ambiente.
- **Known**: gli **esiti** (o le probabilità degli esiti, se stocastico) di **tutte le azioni sono dati**.
- **Unknown**: l'agente deve **imparare come funziona** per decidere bene.

> [!important] Ortogonale alle proprietà del task environment
> **Known ≠ fully observable**:
> - un ambiente **known** può essere **partially observable** (es. solitario con carte coperte);
> - un ambiente **unknown** può essere **fully observable** (es. un gioco di cui non conosco le regole).

## Autoverifica
> [!question]- Cosa significa PEAS?
> Performance measure, Environment, Actuators, Sensors.

> [!question]- Dai il PEAS del taxi autonomo.
> P: sicurezza, destinazione, profitto, comfort. E: strade, traffico, pedoni. A: sterzo, acceleratore, freno, clacson, display. S: video, sonar, tachimetro, GPS, sensori motore.

> [!question]- Quali sono le 6 dimensioni degli ambienti?
> Single/multi-agent, fully/partially observable, deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous.

> [!question]- Differenza tra stocastico e nondeterministico?
> Stocastico: esiti con probabilità. Nondeterministico: elenco dei possibili esiti senza probabilità.

> [!question]- Cosa significa semidinamico? Esempio.
> L'ambiente non cambia nel tempo ma il punteggio dell'agente sì: scacchi con orologio.

> [!question]- Perché gli ambienti episodici sono più semplici?
> Ogni episodio è indipendente: non serve pianificare in avanti.

> [!question]- Known e fully observable sono la stessa cosa?
> No: sono ortogonali. Known riguarda la conoscenza delle regole, observable la visibilità dello stato (solitario: known e partially observable).
