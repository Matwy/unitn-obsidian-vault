---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter02
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 01 – Agenti e ambienti, agente razionale
Slide: [[HANDOUTS-02-IntelligentAgents.pdf#page=4|slide 4]] → [[HANDOUTS-02-IntelligentAgents.pdf#page=10|slide 10]] · [[00 Indice Chapter 02|↑ Indice]]

## Agenti ([[HANDOUTS-02-IntelligentAgents.pdf#page=4|slide 4]]–[[HANDOUTS-02-IntelligentAgents.pdf#page=5|5]])
> [!info] Definizione
> Un **agente** è qualunque entità che può essere vista come:
> - che **percepisce** il proprio ambiente tramite **sensori**;
> - che **agisce** sull'ambiente tramite **attuatori**.

Gli agenti includono esseri umani, robot, **softbot**, termostati, ecc.

| Agente | Percepisce con (sensori) | Agisce con (attuatori) |
|---|---|---|
| **Umano** | occhi, orecchie, naso, mani… | voce, mani, braccia, gambe… |
| **Robot** | videocamere, sensori a infrarossi, radar… | ruote, motori… |
| **Softbot** | tasti premuti, file, pacchetti di rete | schermo, scrittura di file, invio di pacchetti |
| **Termostato** | sensore di calore | impulsi elettrici a valvole, dispositivi… |

## Percept e sequenze di percept ([[HANDOUTS-02-IntelligentAgents.pdf#page=6|slide 6]])
- **Percept**: l'insieme degli input percettivi dell'agente **in un dato istante**.
- **Percept sequence**: la **storia completa** di tutto ciò che l'agente ha percepito.
- La scelta dell'azione in un istante:
	- **può dipendere** dall'intera sequenza di percept osservata fino a quel momento;
	- **non dipende** da ciò che non ha percepito.
- *Remark*: un agente può **percepire le proprie azioni**, ma **non sempre i loro effetti**.

## Agent function e agent program
- **Agent function** $f:P^*\mapsto A$: associa a ogni sequenza di percept un'azione. Idealmente è una **tabella** [sequenza di percept, azione].
- **Agent program**: l'implementazione interna dell'agent function in un agente artificiale.

> [!tip] Funzione vs programma
> La funzione è la **descrizione astratta** (cosa fa l'agente per ogni storia possibile, infinita in generale); il programma è il **codice concreto** che la realizza, di solito molto più compatto di una tabella.

## Esempio: l'aspirapolvere semplice ([[HANDOUTS-02-IntelligentAgents.pdf#page=7|slide 7]]–[[HANDOUTS-02-IntelligentAgents.pdf#page=8|8]])
- **Ambiente**: due quadrati $A$ e $B$.
- **Percept**: posizione ($\{A,B\}$) e contenuto ($\{Dirty,Clean\}$), es. $[A,Dirty]$.
- **Azioni**: $\{left,right,suck,no\_op\}$.

**Agent function** (tabella parziale): $[A,Clean]\to Right$, $[A,Dirty]\to Suck$, $[B,Clean]\to Left$, $[B,Dirty]\to Suck$, poi sequenze più lunghe come $[A,Clean],[A,Clean]\to Right$, ecc.

**Agent program** (stessa funzione, in 4 righe):
```
function REFLEX-VACUUM-AGENT([location, status]) returns un'azione
    if status = Dirty then return Suck
    else if location = A then return Right
    else if location = B then return Left
```
Regola: *se il quadrato corrente è sporco, aspira; altrimenti spostati nell'altro*.

## Agente razionale ([[HANDOUTS-02-IntelligentAgents.pdf#page=9|slide 9]])
> [!important] Definizione
> Un **agente razionale**, **per ogni possibile sequenza di percept**, dovrebbe **scegliere un'azione che ci si aspetta massimizzi la sua misura di performance**, date le **prove fornite dalla sequenza di percept** e l'eventuale **conoscenza incorporata** dell'agente.

**Quattro ingredienti**:

| Ingrediente | |
|---|---|
| **Azioni** | le azioni che l'agente può compiere |
| **Prior knowledge** | la conoscenza a priori dell'ambiente |
| **Percept sequence** | la sequenza di percept fino a ora (dai sensori) |
| **Performance measure** | la misura che definisce il **criterio di successo** |

> [!note] Razionale ≠ onnisciente ≠ perfetto
> Si massimizza la performance **attesa** (non quella effettiva) rispetto a ciò che l'agente **può sapere**. Un agente può sbagliare per informazioni che non poteva avere senza essere irrazionale.

## Esempio: l'aspirapolvere è razionale? ([[HANDOUTS-02-IntelligentAgents.pdf#page=10|slide 10]])
Assunzioni:
- **Azioni**: Left, Right, Suck.
- **Conoscenza dell'ambiente**: la "geografia" è nota a priori; **distribuzione dello sporco** e **posizione iniziale ignote**; i quadrati puliti **non si risporcano**.
- **Percezione**: la propria posizione e la presenza di sporco.
- **Misura di performance**: **un punto per ogni quadrato pulito a ogni time step**, su 1000 passi.

⟹ Con queste assunzioni l'agente **è razionale** (data quella misura di performance).

> [!warning] Cambiando la misura cambia tutto
> Se si aggiunge una **penalità per ogni movimento**, l'agente si comporta **male** (continua a muoversi anche con tutto pulito). Un agente **migliore** non fa nulla (`no_op`) quando è **sicuro** che tutti i quadrati sono puliti. La razionalità dipende **dalla misura di performance** scelta.

## Autoverifica
> [!question]- Cos'è un agente?
> Un'entità che percepisce l'ambiente tramite sensori e agisce tramite attuatori.

> [!question]- Differenza tra percept e percept sequence?
> Percept: input percettivi di un istante. Percept sequence: storia completa di tutti i percept.

> [!question]- Differenza tra agent function e agent program?
> La funzione $f:P^*\to A$ è la mappa astratta; il programma è la sua implementazione concreta.

> [!question]- Quali sono i 4 ingredienti della razionalità?
> Azioni possibili, conoscenza a priori, sequenza di percept, misura di performance.

> [!question]- Perché l'aspirapolvere con penalità per i movimenti non è razionale?
> Perché continua a muoversi anche dopo aver pulito tutto, perdendo punti; l'agente razionale con questa misura smette (no_op) quando è sicuro che tutto è pulito.
