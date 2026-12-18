---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Classificazione Bayesiana: criteri MAP e ML
Slide: [[Machine Learning-Chapter-4.pdf#page=9|slide 9]] → [[Machine Learning-Chapter-4.pdf#page=15|slide 15]] · [[00 Indice Chapter 4|↑ Indice]]

## La teoria della decisione Bayesiana ([[Machine Learning-Chapter-4.pdf#page=9|slide 9]])
- È l'approccio **statistico fondamentale** al problema della classificazione di pattern.
- Si basa sul **quantificare i compromessi** tra le varie decisioni di classificazione usando la **probabilità** e i **costi** che accompagnano tali decisioni.
- **Assunzione**: il problema di decisione è posto in termini probabilistici e **tutte le probabilità rilevanti sono note** (in pratica: stimate col [[00 Indice Chapter 2|Chapter 2]]).
- A seconda delle peculiarità e dei requisiti del problema si possono usare **criteri di decisione diversi**.

## Mappa dei criteri ([[Machine Learning-Chapter-4.pdf#page=10|slide 10]])
```mermaid
graph TD
  A[Criterio di decisione Bayesiano] --> B[Parametrizzazione completa del problema]
  A --> C[Parametrizzazione incompleta]
  B --> D[Rischio minimo]
  D --> E[MAP]
  D --> F[ML]
  C --> G[Minimax]
  C --> H[Neyman-Pearson]
```
- **Parametrizzazione completa**: conosco tutto (priori, likelihood, eventualmente costi) → rischio minimo, di cui MAP e ML sono **casi particolari**.
- **Parametrizzazione incompleta**: manca qualcosa, tipicamente le **priori** o i **costi** → **Minimax** (minimizza il rischio nel caso peggiore di priori) e **Neyman-Pearson** (massimizza la probabilità di detection con un vincolo sulla probabilità di falso allarme). Nelle slide sono solo nominati; Neyman-Pearson si ricollega alla [[08 Metriche - confusion matrix e ROC#Curva ROC|curva ROC]].

---

## Criterio MAP – Maximum A Posteriori ([[Machine Learning-Chapter-4.pdf#page=11|slide 11]])
- **Ipotesi**: le probabilità **a posteriori** $P(\omega_i\mid\mathbf{x})$, $i=1,\dots,C$, sono note.
- **Obiettivo**: **minimizzare la probabilità media d'errore**.
- **Regola di decisione**: $\mathbf{x}$ va alla classe che **massimizza la posterior**:
$$\mathbf{x}\in\omega_j\iff P(\omega_j\mid\mathbf{x})\ge P(\omega_i\mid\mathbf{x}),\quad\forall i=1,\dots,C$$

Siccome le posterior di solito **non sono note direttamente**, si riscrive la regola con il **teorema di Bayes** $\left(\text{posterior}=\frac{\text{likelihood}\times\text{prior}}{\text{evidence}}\right)$, eliminando l'evidence che è comune a tutte le classi (→ [[00a Prerequisiti Chapter 4#2. Teorema di Bayes nella forma "da classificatore" ⚠️|prerequisiti]]):
$$\boxed{\mathbf{x}\in\omega_j\iff P(\omega_j)\,p(\mathbf{x}\mid\omega_j)\ge P(\omega_i)\,p(\mathbf{x}\mid\omega_i),\quad\forall i}$$

> [!example] Esempio numerico
> $P(\omega_1)=0.7$, $P(\omega_2)=0.3$. In $\mathbf{x}$: $p(\mathbf{x}\mid\omega_1)=0.1$, $p(\mathbf{x}\mid\omega_2)=0.2$.
> $0.7\cdot0.1=0.07$ vs $0.3\cdot0.2=0.06$ → **MAP sceglie $\omega_1$**, anche se $\mathbf{x}$ è più verosimile sotto $\omega_2$.

## Perché MAP minimizza l'errore ([[Machine Learning-Chapter-4.pdf#page=12|slide 12]])
Sia $\Re_i$ la **regione di decisione** generata da un classificatore qualsiasi per la classe $\omega_i$. La **probabilità media d'errore** è:
$$P_e=\sum_{i=1}^C P(\text{err}\mid\omega_i)P(\omega_i)=\sum_{i=1}^C P(\mathbf{x}\notin\Re_i\mid\omega_i)\,P(\omega_i)$$
Si legge: "per ogni classe, la probabilità che un suo campione cada **fuori** dalla sua regione, pesata con quanto è frequente la classe".

**Dimostrazione** (completa il ragionamento della slide):
$$P_e=\sum_i P(\omega_i)\Big[1-\int_{\Re_i}p(\mathbf{x}\mid\omega_i)\,d\mathbf{x}\Big]=1-\sum_i\int_{\Re_i}P(\omega_i)\,p(\mathbf{x}\mid\omega_i)\,d\mathbf{x}$$
Minimizzare $P_e$ = **massimizzare** $\sum_i\int_{\Re_i}P(\omega_i)p(\mathbf{x}\mid\omega_i)\,d\mathbf{x}$. Ogni punto $\mathbf{x}$ va messo in **una sola** regione, e contribuisce con l'integrando di quella regione: conviene metterlo dove $P(\omega_i)p(\mathbf{x}\mid\omega_i)$ è **massimo**. È esattamente la regola MAP. ∎

L'errore minimo che si ottiene è l'**errore di Bayes** (→ [[00a Prerequisiti Chapter 3#2.2 L'errore di Bayes ⚠️|Chapter 3]]): nessun classificatore può fare meglio **se le pdf sono quelle vere**.

![[02 MAP - campane pesate e regioni.svg]]
*In alto (ML) si confrontano le campane "nude" $p(x\mid\omega_i)$. In basso (MAP) ogni campana è moltiplicata per la sua prior, e in ogni punto vince quella più alta. L'area tratteggiata sotto la campana perdente è $P_e$: spostando la frontiera in un punto diverso dall'incrocio si aggiungerebbe area tratteggiata. Nel punto $x_0$ ML sceglie $\omega_2$, MAP sceglie $\omega_1$ (come nell'esempio numerico sopra).*

---

## Criterio ML – Maximum Likelihood ([[Machine Learning-Chapter-4.pdf#page=13|slide 13]])
- **Ipotesi**: sono note **solo** le densità condizionate alle classi $p(\mathbf{x}\mid\omega_i)$ (le priori no).
- **Obiettivo**: minimizzare la probabilità media d'errore.
- **Regola di decisione**:
$$\mathbf{x}\in\omega_j\iff p(\mathbf{x}\mid\omega_j)\ge p(\mathbf{x}\mid\omega_i),\quad\forall i$$

> [!important] ML = MAP con priori uguali
> Se $P(\omega_i)=1/C$ per ogni $i$, le priori si semplificano nella regola MAP e resta ML. Quindi **ML è ottimo solo se le priori sono davvero uguali**; altrimenti è subottimo.

> [!note] Non confondere
> Qui "ML" è un **criterio di decisione** (scelgo la classe con likelihood più alta). Nel [[03 Maximum Likelihood Estimation|Chapter 2]] ML era un metodo di **stima dei parametri** (scelgo $\theta$ con likelihood più alta). Stessa idea, oggetti diversi: la classe al posto del parametro.

> [!quote] Detto dal prof: ML è un caso particolare di MAP
> È ML a essere un caso particolare di MAP, non il contrario. MAP usa prior × likelihood; se tutte le prior sono uguali, si semplificano e resta solo la likelihood, cioè ML. In pratica ML = MAP con classi ugualmente frequenti.
## Esempio MAP vs ML ([[Machine Learning-Chapter-4.pdf#page=14|slide 14–15]])
**Slide 14**: due densità condizionate 1-D $p(x\mid\omega_1)$ (nera, bimodale con picchi circa in $x\approx11$ e $x\approx13$) e $p(x\mid\omega_2)$ (rossa, picco circa in $x\approx11.5$). Con il criterio **ML** si confrontano direttamente le due curve: $\omega_2$ vince dove la rossa sta sopra (circa tra 10 e 12.5), $\omega_1$ altrove.

**Slide 15**: le **posterior** corrispondenti con priori $P(\omega_1)=2/3$, $P(\omega_2)=1/3$. Moltiplicare per le priori "alza" la curva di $\omega_1$ e "abbassa" quella di $\omega_2$:
- la zona in cui vince $\omega_2$ si **restringe** (resta solo attorno a $x\approx11$–$12$, dove $p(x\mid\omega_2)$ è molto più alta);
- vicino a $x\approx10.5$, dove con ML vinceva $\omega_2$, con **MAP vince $\omega_1$** (posterior ≈ 0.6 vs 0.4);
- le posterior **sommano a 1** in ogni punto (le due curve sono simmetriche rispetto a 0.5).

> [!tip] Da saper dire all'orale
> "MAP assegna $\mathbf{x}$ alla classe con posterior massima, cioè con $P(\omega_i)p(\mathbf{x}\mid\omega_i)$ massimo, e minimizza la probabilità media d'errore: in ogni punto sceglie la classe che contribuisce di più. ML ignora le priori e coincide con MAP solo se sono uguali. Nell'esempio, le priori 2/3 e 1/3 spostano le frontiere a favore di $\omega_1$."

## Autoverifica
> [!question]- Quali sono le ipotesi, l'obiettivo e la regola del criterio MAP?
> Posterior note; minimizzare la probabilità media d'errore; $\mathbf{x}\in\omega_j$ se $P(\omega_j\mid\mathbf{x})$ è massima, cioè se $P(\omega_j)p(\mathbf{x}\mid\omega_j)$ è massimo.

> [!question]- Scrivi la probabilità media d'errore e dimostra che MAP la minimizza.
> $P_e=\sum_iP(\mathbf{x}\notin\Re_i\mid\omega_i)P(\omega_i)=1-\sum_i\int_{\Re_i}P(\omega_i)p(\mathbf{x}\mid\omega_i)d\mathbf{x}$. Per minimizzarla metto ogni $\mathbf{x}$ nella regione con integrando massimo = regola MAP.

> [!question]- Quando ML è equivalente a MAP?
> Quando le priori sono tutte uguali.

> [!question]- Minimax e Neyman-Pearson: in che situazione si usano?
> Parametrizzazione incompleta: priori e/o costi non noti. Minimax minimizza il rischio massimo; Neyman-Pearson massimizza $P_D$ con $P_F$ vincolata.

> [!question]- Nell'esempio delle slide 14–15, cosa cambia passando da ML a MAP?
> Con $P(\omega_1)=2/3$ la regione di $\omega_2$ si restringe: dove le likelihood sono simili vince $\omega_1$.
