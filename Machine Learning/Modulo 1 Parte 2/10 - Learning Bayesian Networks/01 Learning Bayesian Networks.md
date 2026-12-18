---
date: 2026/10/06
tags:
  - ML/modulo1
  - ML/parte2
  - ML/bayesian-networks
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Learning Bayesian Networks
Slide: [[10_learning_bn.pdf]] (23 slide, titolo "Learning in Graphical Models") · Prerequisiti: [[00a Prerequisiti Learning BN]] · Prima: [[01 Bayesian Networks]]

> [!abstract] In una riga
> Imparare una rete bayesiana dai dati vuol dire due cose: **stimare le CPT** con struttura data (si **conta**: ML = frequenze, MAP = frequenze + pseudo-conteggi; con dati mancanti si usa l'**EM** con conteggi attesi) e, se serve, **imparare la struttura** (si dà uno **score** ad ogni DAG, es. Bayesian-Dirichlet, e lo si massimizza con **ricerca locale**).

**Indice**
1. [[#1. Il problema dell'apprendimento]] (slide 2)
2. [[#2. ML con dati completi]] (slide 3–7)
3. [[#3. Aggiungere un prior - MAP con Dirichlet]] (slide 8–9)
4. [[#4. Dati incompleti - EM]] (slide 10–13)
5. [[#5. Imparare la struttura]] (slide 14–16)
6. [[#6. Score per le strutture]] (slide 17–18)
7. [[#7. Score Bayesian-Dirichlet]] (slide 19–22)
8. [[#8. Strategia di ricerca]] (slide 23)
9. [[#9. Formulario e domande d'esame]]

> [!example] Esempio che uso in tutti gli appunti (non nelle slide)
> Rete con due nodi binari $A\to B$ (es. $A$ = piove, $B$ = erba bagnata). Dataset di $N=10$ esempi completi:
>
> | # | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
> |---|---|---|---|---|---|---|---|---|---|---|
> | $A$ | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
> | $B$ | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
>
> Conteggi: $A=1$: 4 volte; $(A=1,B=1)$: 3; $(A=1,B=0)$: 1; $(A=0,B=1)$: 1; $(A=0,B=0)$: 5.

---

## 1. Il problema dell'apprendimento
([[10_learning_bn.pdf#page=2|slide 2]])

Due livelli:

| Cosa si impara         | Ipotesi            | Sezioni |
| ---------------------- | ------------------ | ------- |
| **Parametri** (le CPT) | struttura **data** | §2–4    |
| **Struttura** (il DAG) | niente             | §5–8    |

**Parameter estimation**:
- La struttura è nota.
- Dataset $D=\{x(1),\dots,x(N)\}$: ogni esempio $x(i)$ è una configurazione di valori
  - per **tutte** le variabili → **dati completi**;
  - per **alcune** variabili → **dati incompleti** (valori mancanti o variabili latenti).
- Bisogna stimare le distribuzioni condizionate (CPD) dai dati.

Approccio più semplice: **maximum likelihood**
$$
\theta^{max}=\arg\max_\theta p(D\mid\theta)=\arg\max_\theta L(D,\theta)
$$
Qui $\theta$ = l'insieme di **tutti** i numeri di **tutte** le CPT della rete.

---

## 2. ML con dati completi
### La figura: la rete "srotolata" sui dati ([[10_learning_bn.pdf#page=3|slide 3]])
La figura mostra una rete $X_1\to X_2$, $X_1\to X_3$ **copiata $N$ volte**, una per ogni esempio ($X_1(1),X_2(1),X_3(1)$, …, $X_1(N),\dots$). In basso/alto ci sono i nodi dei parametri:
- $\theta_1$ (CPT di $X_1$), collegato a **tutte** le copie $X_1(i)$;
- $\theta_{2|1}$ (CPT di $X_2$ dato $X_1$), collegato a tutte le copie $X_2(i)$;
- $\theta_{3|1}$, idem per $X_3$.

Cosa vuol dire:
- I **parametri sono condivisi**: tutte le copie usano le stesse CPT (gli esempi sono identicamente distribuiti).
- **Dato $\theta$, gli esempi sono indipendenti** tra loro (non ci sono archi tra copie diverse).

### La likelihood si fattorizza due volte ([[10_learning_bn.pdf#page=3|slide 3]]–[[10_learning_bn.pdf#page=4|4]])
**Prima** fattorizzazione — esempi indipendenti dato $\theta$:
$$
p(D\mid\theta)=\prod_{i=1}^N p(x(i)\mid\theta)
$$
**Seconda** — ogni esempio si fattorizza secondo la rete ($m$ = numero di nodi):
$$
p(D\mid\theta)=\prod_{i=1}^N\prod_{j=1}^m p(x_j(i)\mid pa_j(i),\theta)
$$
dove $x_j(i)$ è il valore del nodo $j$ nell'esempio $i$ e $pa_j(i)$ i valori dei suoi genitori nello stesso esempio.

### Ogni CPD si stima per conto suo ([[10_learning_bn.pdf#page=5|slide 5]])
Il passaggio chiave (sottinteso nella slide): **scambio l'ordine dei due prodotti** e noto che la CPD del nodo $j$ usa **solo** i suoi parametri $\theta_{X_j|Pa_j}$:
$$
p(D\mid\theta)=\prod_{j=1}^m\underbrace{\prod_{i=1}^N p(x_j(i)\mid pa_j(i),\theta_{X_j|Pa_j})}_{L(\theta_{X_j|Pa_j},D)}
$$
Un prodotto di fattori che dipendono da **parametri diversi** si massimizza massimizzando **ogni fattore separatamente**:
$$
\theta^{max}_{X_j|Pa_j}=\arg\max_{\theta_{X_j|Pa_j}}L(\theta_{X_j|Pa_j},D)
$$
> [!important] Decomposizione
> Con dati completi il problema "impara tutta la rete" si spezza in $m$ problemi indipendenti, uno per nodo (**local likelihood**). Per il nodo $j$ servono solo le colonne del dataset di $X_j$ e dei suoi genitori.

#### Come è fatta una CPD discreta (convenzione delle slide)
Per $P(X\mid U)$ con $U$ = genitori:
- **righe** = valori possibili di $X$ ($\lvert Val(X)\rvert$);
- **colonne** = configurazioni dei genitori ($\lvert Val(U)\rvert$);
- cella $\theta_{x|u}=P(X=x\mid U=u)$.

> [!warning] Righe e colonne
> Qui Passerini mette le configurazioni dei genitori **in colonna**, quindi è **ogni colonna** a sommare a 1. Nelle slide della lezione 08 le tabelle erano disposte al contrario. Conta il concetto: **una distribuzione per ogni configurazione dei genitori**.

### Likelihood locale come prodotto di conteggi ([[10_learning_bn.pdf#page=6|slide 6]])
Sostituisco $p(x(i)\mid pa(i))$ con la cella della tabella $\theta_{x(i)|u(i)}$:
$$
L(\theta_{X|Pa},D)=\prod_{i=1}^N\theta_{x(i)|u(i)}=\prod_{u\in Val(U)}\prod_{x\in Val(X)}\theta_{x|u}^{\,N_{u,x}}
$$
con $N_{u,x}$ = numero di esempi in cui $X=x$ **e** $U=u$.

Ultimo passaggio: nel prodotto su $i$ la cella $\theta_{x|u}$ compare **una volta per ogni esempio** con quella configurazione → la raccolgo con esponente $N_{u,x}$ (vedi [[00a Prerequisiti Learning BN#2. Likelihood, log-likelihood, iid|prerequisiti §2]]).

> [!example] Sull'esempio $A\to B$
> Local likelihood di $B$:
> $$L(\theta_{B|A})=\theta_{1|1}^{3}\,\theta_{0|1}^{1}\,\theta_{1|0}^{1}\,\theta_{0|0}^{5}$$
> (notazione $\theta_{b|a}$). I conteggi $N_{u,x}$ sono le **statistiche sufficienti**: per stimare i parametri non serve altro dei dati.

### La soluzione: frequenze relative ([[10_learning_bn.pdf#page=7|slide 7]])
- Ogni **colonna** (configurazione $u$ dei genitori) è una **multinomiale** su $X$ → vincolo $\sum_x\theta_{x|u}=1$.
- Colonne diverse non condividono parametri → si stimano **indipendentemente**.
- Per ogni colonna: annullo il gradiente della log-likelihood $\sum_x N_{u,x}\log\theta_{x|u}$ con il vincolo (moltiplicatori di Lagrange, [[00a Prerequisiti Learning BN#3. Massimizzare con un vincolo - moltiplicatori di Lagrange|prerequisiti §3]]):
$$
\boxed{\;\theta^{max}_{x|u}=\frac{N_{u,x}}{\sum_{x'}N_{u,x'}}\;}
$$
"La frazione di volte, **tra gli esempi in cui i genitori valgono $u$**, in cui $X$ vale $x$."

> [!warning] La slide 7 non ha numeri
> La slide dà **solo la formula**. Tutti i numeri qui sotto sono dell'esempio $A\to B$ inventato da me (inizio di questa nota), non di Passerini.

> [!example] Sull'esempio $A\to B$: cosa è dato e cosa si calcola
> **1. DATO: solo il dataset** (le 10 righe della tabella all'inizio della nota) e la struttura $A\to B$. Nessuna probabilità è data: le probabilità sono proprio quello che vogliamo imparare.
>
> **2. CONTATO dai dati** (i conteggi $N_{u,x}$):
>
> | | $B=1$ | $B=0$ | totale colonna |
> |---|---|---|---|
> | $A=1$ | $N_{A=1,B=1}=3$ (esempi 1, 2, 8) | $N_{A=1,B=0}=1$ (esempio 3) | $N_{A=1}=4$ |
> | $A=0$ | $N_{A=0,B=1}=1$ (esempio 7) | $N_{A=0,B=0}=5$ (es. 4, 5, 6, 9, 10) | $N_{A=0}=6$ |
>
> **3. CALCOLATO con la formula della slide 7** (conteggio ÷ totale della propria configurazione dei genitori):
>
> CPT di $A$ (radice, i "genitori" sono la configurazione vuota → il totale è $N=10$):
> - $P(A=1)=4/10=0.4$, $\quad P(A=0)=6/10=0.6$
>
> CPT di $B$, una colonna per ogni valore del genitore $A$:
>
> | | colonna $A=1$ | colonna $A=0$ |
> |---|---|---|
> | $P(B=1\mid A)$ | $3/4=0.75$ | $1/6\approx0.167$ |
> | $P(B=0\mid A)$ | $1/4=0.25$ | $5/6\approx0.833$ |
> | somma | 1 | 1 |
>
> Ogni colonna somma a 1 (è il vincolo della slide). Per questo nelle note scrivo solo $P(B=1\mid\cdot)$: l'altro valore è il complemento.
>
> Attenzione al denominatore: è il numero di esempi con **quella** configurazione dei genitori ($N_{A=0}=6$), non $N=10$.

---

## 3. Aggiungere un prior - MAP con Dirichlet
### Il problema dell'ML ([[10_learning_bn.pdf#page=8|slide 8]])
- L'ML tende a fare **overfitting** del training set.
- Una configurazione **mai vista** nei dati riceve probabilità **zero**. In una rete con tanti genitori le configurazioni sono tantissime, quindi capita spesso.

> [!example] Perché lo zero è grave
> Se nel dataset non ci fosse mai $(A=0,B=1)$, avremmo $\theta_{B=1|A=0}=0$. Un nuovo esempio con $A=0,B=1$ avrebbe probabilità congiunta $0$, e ogni inferenza che lo osserva darebbe $0/0$. Una sola configurazione rara manda in crisi tutto (cfr. "evitare zeri" nella [[01 Bayesian Networks#9. Costruire una rete bayesiana|lezione 08]]).

Soluzione: combinare la likelihood con un **prior** sui parametri → stima **MAP** (maximum a posteriori):
$$
\theta^{max}=\arg\max_\theta p(D\mid\theta)\,p(\theta)
$$

### Prior di Dirichlet ([[10_learning_bn.pdf#page=9|slide 9]])
- Il prior **coniugato** ("naturale") della multinomiale è la **Dirichlet**. Uno per colonna, con un parametro $\alpha_{x|u}$ per ogni valore $x$.
- Coniugato vuol dire che la posterior resta una Dirichlet, con iperparametri $\alpha_{x|u}+N_{u,x}$ ([[00a Prerequisiti Learning BN#4. Dirichlet e prior coniugato (riepilogo)|prerequisiti §4]]).
- Stima risultante:
$$
\boxed{\;\theta^{max}_{x|u}=\frac{N_{u,x}+\alpha_{x|u}}{\sum_{x'}\big(N_{u,x'}+\alpha_{x'|u}\big)}\;}
$$
- **Interpretazione**: è come aver osservato $\alpha_{x|u}$ esempi **immaginari** con configurazione $X=x,U=u$, prima dei dati veri.

> [!note] Precisazione: moda o media?
> A rigore la **moda** (il vero MAP) della posterior Dirichlet$(\alpha+N)$ è $\dfrac{N_{u,x}+\alpha_{x|u}-1}{\sum_{x'}(N_{u,x'}+\alpha_{x'|u})-r}$. La formula della slide è la **media** della posterior, cioè la predizione bayesiana (vedi [[04 Multinomiale e Dirichlet - il dado]]). Le due coincidono a meno di rinominare $\alpha\to\alpha+1$, e l'interpretazione "pseudo-conteggi" è la stessa. All'esame usa la formula della slide.

> [!example] Sull'esempio $A\to B$ con $\alpha=1$ ovunque (Laplace smoothing)
> - $\theta_{B=1|A=1}=\dfrac{3+1}{4+2}=\dfrac46\approx0.667$ (era 0.75)
> - $\theta_{B=1|A=0}=\dfrac{1+1}{6+2}=0.25$ (era 0.167)
>
> Le stime si avvicinano a 0.5 (il prior uniforme). E se un conteggio fosse 0, la stima sarebbe $\dfrac{0+1}{N_u+2}>0$: niente più zeri. Più dati ci sono, meno pesa il prior.

---

## 4. Dati incompleti - EM
### Perché è difficile ([[10_learning_bn.pdf#page=10|slide 10]])
- Alcuni esempi **non hanno il valore** di alcune variabili.
- Allora i **conteggi** $N_{u,x}$ **non si possono calcolare**: se in un esempio $A$ manca, non so se conta per $A=1$ o $A=0$.
- L'approccio bayesiano completo (integrare su tutti i valori possibili delle variabili mancanti) è di solito **intrattabile**: con $M$ valori binari mancanti ci sono $2^M$ completamenti, e la likelihood diventa una somma di prodotti che non si decompone più nodo per nodo.
- Servono **metodi approssimati** → EM.

### EM in breve ([[10_learning_bn.pdf#page=11|slide 11]])
1. I conteggi (statistiche sufficienti) non si possono calcolare.
2. **Riempi i dati mancanti** facendo **inferenza** con i parametri correnti → ottieni **conteggi attesi**.
3. Calcola i parametri che massimizzano likelihood (o posterior) **usando i conteggi attesi**.
4. **Ripeti** per migliorare i parametri.

È il circolo "se avessi i parametri saprei completare i dati; se avessi i dati completi saprei stimare i parametri": si alterna partendo da una stima iniziale. Stessa idea dell'EM di Melgani per le mixture ([[08 EM Algorithm]]).

### Notazione $N_{ijk}$
Da qui la slide cambia notazione:
| Indice | Va su | Significato |
|---|---|---|
| $i$ | $1,\dots,n$ | il **nodo** $X_i$ |
| $j$ | $1,\dots,q_i$ | la **configurazione dei genitori** $pa_j$ di $X_i$ ($q_i$ = numero di configurazioni) |
| $k$ | $1,\dots,r_i$ | lo **stato** $x_k$ di $X_i$ ($r_i$ = numero di valori) |

$N_{ijk}$ = numero di esempi con $X_i=x_k$ e $Pa_i=pa_j$ (era $N_{u,x}$); $\theta_{ijk}=P(X_i=x_k\mid Pa_i=pa_j)$ (era $\theta_{x|u}$). L'indice degli esempi diventa $l$.

### E-step ([[10_learning_bn.pdf#page=12|slide 12]])
Calcola le **statistiche sufficienti attese** sul dataset completo, con l'aspettazione presa rispetto alla distribuzione delle variabili mancanti, dati i dati osservati $D$ e i parametri correnti $\theta$:
$$
E_{p(X\mid D,\theta)}[N_{ijk}]=\sum_{l=1}^{n}p\big(X_i(l)=x_k,\ Pa_i(l)=pa_j\mid \boldsymbol X_l,\theta\big)
$$
($n$ qui = numero di esempi; $\boldsymbol X_l$ = la parte **osservata** dell'esempio $l$.)

Ogni esempio contribuisce con la **probabilità** che abbia quella configurazione (un conteggio è una somma di indicatori, e il valore atteso di un indicatore è una probabilità: [[00a Prerequisiti Learning BN#6. Valore atteso di un conteggio|prerequisiti §6]]):
- se $X_i(l)$ e $Pa_i(l)$ sono **osservati** → il contributo è **0 o 1** (conteggio normale);
- altrimenti → si fa **inferenza bayesiana** nella rete (con i $\theta$ correnti) per calcolare la probabilità a partire dalle variabili osservate dell'esempio.

### M-step ([[10_learning_bn.pdf#page=13|slide 13]])
Si calcolano i parametri che massimizzano la likelihood del **dataset completato** $D_c$ (con i conteggi attesi):
$$
\theta^{new}=\arg\max_\theta p(D_c\mid\theta)
\qquad\Rightarrow\qquad
\theta_{ijk}=\frac{E_{p(X\mid D,\theta)}[N_{ijk}]}{\sum_{k=1}^{r_i}E_{p(X\mid D,\theta)}[N_{ijk}]}
$$
È **la stessa formula dei dati completi**, con i conteggi attesi al posto di quelli veri.

Variante **MAP**: si aggiungono i pseudo-conteggi della Dirichlet:
$$
\theta_{ijk}=\frac{\alpha_{ijk}+E_{p(X\mid D,\theta,S)}[N_{ijk}]}{\sum_{k=1}^{r_i}\big(\alpha_{ijk}+E_{p(X\mid D,\theta,S)}[N_{ijk}]\big)}
$$
($S$ = la struttura, data.)

> [!example] Un'iterazione di EM su $A\to B$ (calcolo mio)
> Aggiungo ai 10 esempi due esempi **senza $A$**: $(A=?,B=1)$ e $(A=?,B=0)$. Totale $N=12$.
>
> **Inizializzazione**: uso le stime ML dei 10 esempi completi: $\theta_A=0.4$, $\theta_{B=1|A=1}=0.75$, $\theta_{B=1|A=0}=1/6$.
>
> **E-step**: inferenza su $A$ per i due esempi incompleti (Bayes):
> $$P(A=1\mid B=1)=\frac{0.4\cdot0.75}{0.4\cdot0.75+0.6\cdot\frac16}=\frac{0.3}{0.4}=0.75$$
> $$P(A=1\mid B=0)=\frac{0.4\cdot0.25}{0.4\cdot0.25+0.6\cdot\frac56}=\frac{0.1}{0.6}\approx0.167$$
> Conteggi attesi (completi + contributi frazionari):
>
> | Configurazione | completi | ex. 11 ($B=1$) | ex. 12 ($B=0$) | atteso |
> |---|---|---|---|---|
> | $A=1,B=1$ | 3 | 0.75 | 0 | 3.75 |
> | $A=1,B=0$ | 1 | 0 | 0.167 | 1.167 |
> | $A=0,B=1$ | 1 | 0.25 | 0 | 1.25 |
> | $A=0,B=0$ | 5 | 0 | 0.833 | 5.833 |
>
> Ogni esempio incompleto "si divide" tra $A=1$ e $A=0$ secondo la probabilità calcolata, e i pezzi sommano a 1.
>
> **M-step**:
> - $\theta_A=\dfrac{3.75+1.167}{12}\approx0.410$
> - $\theta_{B=1|A=1}=\dfrac{3.75}{4.917}\approx0.763$
> - $\theta_{B=1|A=0}=\dfrac{1.25}{7.083}\approx0.176$
>
> Poi si ripete l'E-step con i nuovi parametri, fino a convergenza (i parametri smettono di cambiare).

> [!note] Proprietà (come nell'EM di Melgani)
> Ogni iterazione **non diminuisce** la likelihood dei dati osservati; converge a un **massimo locale**, quindi dipende dall'inizializzazione.

---

## 5. Imparare la struttura
### Tre approcci ([[10_learning_bn.pdf#page=14|slide 14]])
| Approccio | Idea | Problema |
|---|---|---|
| **Constraint-based** | testa le indipendenze condizionate sui dati, costruisce un DAG che le rispetti | i test statistici sbagliano con pochi dati, e un errore si propaga |
| **Score-based** | dà uno **score** a ogni struttura, cerca quella con score massimo | lo spazio dei DAG è enorme → ricerca euristica |
| **Model averaging** | prior su ogni struttura, **media** le predizioni su tutte le strutture pesate per la loro probabilità | approccio bayesiano completo, **intrattabile** |

### L'approccio bayesiano completo ([[10_learning_bn.pdf#page=15|slide 15]])
$\mathcal S$ = spazio di tutti i DAG possibili sulle variabili $\boldsymbol X$. La predizione per un nuovo esempio $\boldsymbol X_{N+1}$ marginalizza **sia sulle strutture sia sui parametri**. Ogni passaggio della slide, spiegato:
$$
\begin{aligned}
p(\boldsymbol X_{N+1}\mid D)&=\sum_{S\in\mathcal S}\int_\theta P(\boldsymbol X_{N+1},S,\theta\mid D)\,d\theta &&\text{(1) marginalizzo su }S\text{ (somma) e }\theta\text{ (integrale)}\\
&=\sum_{S}\int_\theta P(\boldsymbol X_{N+1}\mid S,\theta,D)\,P(S,\theta\mid D)\,d\theta &&\text{(2) regola del prodotto}\\
&=\sum_{S}\int_\theta P(\boldsymbol X_{N+1}\mid S,\theta)\,P(\theta\mid S,D)\,P(S\mid D)\,d\theta &&\text{(3) due cose, vedi sotto}\\
&=\sum_{S}P(S\mid D)\int_\theta P(\boldsymbol X_{N+1}\mid S,\theta)\,P(\theta\mid S,D)\,d\theta &&\text{(4) }P(S\mid D)\text{ non dipende da }\theta
\end{aligned}
$$
Nel passo (3):
- $P(\boldsymbol X_{N+1}\mid S,\theta,D)=P(\boldsymbol X_{N+1}\mid S,\theta)$: **dati struttura e parametri**, il nuovo esempio è indipendente dai vecchi (gli esempi sono iid dato il modello);
- $P(S,\theta\mid D)=P(\theta\mid S,D)\,P(S\mid D)$: regola del prodotto.

**Lettura**: l'integrale interno è la predizione bayesiana con la struttura $S$ (media sui parametri); la somma esterna fa la **media sulle strutture**, pesata dalla posterior $P(S\mid D)$.

### Model selection ([[10_learning_bn.pdf#page=16|slide 16]])
- **Problema**: sommare su tutte le strutture costa troppo. Il numero di DAG cresce in modo super-esponenziale (con 10 nodi sono circa $4\cdot10^{18}$).
- **Soluzione**: scegliere **una** struttura migliore $S^*$ e fingere che $P(S^*\mid D)=1$. La somma si riduce a un solo termine.
- Come scegliere $S^*$:
  - **score-based**: score per ogni struttura, $S^*$ = quella che lo massimizza;
  - **constraint-based**: test di indipendenza condizionata sui dati, $S^*$ = una struttura che le soddisfa.

Il resto delle slide sviluppa lo **score-based**.

---

## 6. Score per le strutture
### Due score ([[10_learning_bn.pdf#page=17|slide 17]])
$$
\text{ML:}\quad S^*=\arg\max_{S\in\mathcal S}p(D\mid S)
\qquad\qquad
\text{MAP:}\quad S^*=\arg\max_{S\in\mathcal S}p(D\mid S)\,p(S)
$$
Il prior $p(S)$ può codificare conoscenza (es. "preferisco pochi archi" o "questo arco ci deve essere"). In entrambi i casi serve calcolare $p(D\mid S)$, la **marginal likelihood** ([[00a Prerequisiti Learning BN#7. Marginal likelihood (evidence)|prerequisiti §7]]).

### Approssimazione con l'ML sui parametri: non funziona ([[10_learning_bn.pdf#page=18|slide 18]])
Idea più semplice: al posto di integrare sui parametri, prendo i parametri migliori:
$$
P(D\mid S)\approx\max_\theta P(D\mid S,\theta)
$$
**Problema**: si dimostra (dimostrazione omessa) che questo equivale ad **aggiungere un arco tra due variabili ogni volta che la loro informazione mutua empirica è diversa da zero**. Per il rumore, l'informazione mutua empirica non è quasi mai esattamente zero ([[00a Prerequisiti Learning BN#8. Informazione mutua ed entropia (solo l'idea)|prerequisiti §8]]) → si ottiene una **rete completamente connessa**.

> [!tip] Intuizione del perché (non nelle slide)
> Una rete con un arco in più **contiene** quella senza arco come caso particolare: basta mettere CPT uguali per tutti i valori del nuovo genitore. Quindi il massimo della likelihood **non può diminuire** aggiungendo archi, e di solito aumenta un pochino per colpa del rumore. Lo score ML preferisce sempre il modello più complesso → **overfitting sulla struttura**.
>
> Per la cronaca, la formula omessa è $\max_\theta\log P(D\mid S,\theta)=N\sum_i \hat I(X_i;Pa_i)-N\sum_i\hat H(X_i)$: il secondo termine non dipende dalla struttura, quindi conta solo l'informazione mutua (empirica) tra ogni nodo e i suoi genitori.

Serve uno score che **penalizzi la complessità** → Bayesian-Dirichlet.

---

## 7. Score Bayesian-Dirichlet
Si calcola la marginal likelihood **esatta** $P_S(D)=P(D\mid S)$, integrando sui parametri con prior di Dirichlet. Grazie alla coniugazione l'integrale ha forma chiusa.

### Caso semplice: un dado ([[10_learning_bn.pdf#page=19|slide 19]])
- $X$ = una sola variabile con $r$ valori (un dado a $r$ facce); $S$ = un solo nodo.
- Distribuzione multinomiale con prior Dirichlet$(\alpha_1,\dots,\alpha_r)$, $\alpha=\sum_k\alpha_k$.
- $D$ = sequenza di $N$ lanci.

### Idea: la chain rule sui dati ([[10_learning_bn.pdf#page=20|slide 20]])
1. **Riordino** $D$ per risultato: prima tutti gli $x_1$, poi tutti gli $x_2$, …, infine tutti gli $x_r$. Si può fare perché la probabilità del dataset **non dipende dall'ordine** (gli esempi sono scambiabili; con i conteggi si vede alla fine che il risultato dipende solo da $N_1,\dots,N_r$).
2. Chain rule sugli esempi ($D(t-1)$ = i primi $t-1$ esempi):
$$
P_S(D)=\prod_{t=1}^N P_S\big(X(t)\mid \underbrace{X(t-1),\dots,X(1)}_{D(t-1)}\big)
$$
   cioè: probabilità del 1° lancio, × probabilità del 2° dato il 1°, × …
3. Ogni fattore è una **predizione bayesiana**: la media della posterior Dirichlet dopo $t$ esempi:
$$
P_S\big(X(t+1)=x_k\mid D(t)\big)=E_{p_S(\theta\mid D(t))}[\theta_k]=\frac{\alpha_k+N_k(t)}{\alpha+t}
$$
   con $N_k(t)$ = quante volte è uscito $x_k$ nei primi $t$ esempi.

> [!note] Perché i lanci non sono indipendenti qui
> Dato $\theta$ i lanci sono indipendenti. Ma $\theta$ è **ignoto** e integrato via: allora ogni lancio insegna qualcosa su $\theta$ e cambia la previsione del successivo. Per questo si usa la chain rule e non un semplice prodotto.

### Il prodotto esplicito ([[10_learning_bn.pdf#page=21|slide 21]])
Scrivo i fattori nell'ordine riordinato:
- primo blocco ($N_1$ volte $x_1$): numeratori $\alpha_1,\alpha_1+1,\dots,\alpha_1+N_1-1$ (ogni volta che esce $x_1$ il suo conteggio sale di 1); denominatori $\alpha,\alpha+1,\dots,\alpha+N_1-1$;
- secondo blocco ($N_2$ volte $x_2$): numeratori $\alpha_2,\dots,\alpha_2+N_2-1$; denominatori **continuano** da $\alpha+N_1$ fino a $\alpha+N_1+N_2-1$;
- … fino all'ultimo blocco, che finisce con denominatore $\alpha+N-1$.

$$
P_S(D)=\frac{\alpha_1}{\alpha}\cdot\frac{\alpha_1+1}{\alpha+1}\cdots\frac{\alpha_1+N_1-1}{\alpha+N_1-1}\cdot\frac{\alpha_2}{\alpha+N_1}\cdots\frac{\alpha_2+N_2-1}{\alpha+N_1+N_2-1}\cdots\frac{\alpha_r+N_r-1}{\alpha+N-1}
$$
Raggruppo:
- **denominatori**: tutti insieme fanno $\alpha(\alpha+1)\cdots(\alpha+N-1)=\dfrac{\Gamma(\alpha+N)}{\Gamma(\alpha)}$;
- **numeratori** del blocco $k$: $\alpha_k(\alpha_k+1)\cdots(\alpha_k+N_k-1)=\dfrac{\Gamma(\alpha_k+N_k)}{\Gamma(\alpha_k)}$.

(identità della Gamma: [[00a Prerequisiti Learning BN#5. Funzione Gamma e prodotti crescenti|prerequisiti §5]]). Risultato:
$$
\boxed{\;P_S(D)=\frac{\Gamma(\alpha)}{\Gamma(\alpha+N)}\prod_{k=1}^r\frac{\Gamma(\alpha_k+N_k)}{\Gamma(\alpha_k)}\;}
$$

> [!example] Moneta, $\alpha_1=\alpha_2=1$, $D=\{T,T,C\}$
> Prodotto passo passo: $\dfrac{1}{2}\cdot\dfrac{2}{3}\cdot\dfrac{1}{4}=\dfrac1{12}$
> - 1° lancio T: $\frac{1+0}{2+0}$; 2° lancio T: $\frac{1+1}{2+1}$; 3° lancio C: $\frac{1+0}{2+2}$.
>
> Con la formula: $\dfrac{\Gamma(2)}{\Gamma(5)}\cdot\dfrac{\Gamma(3)}{\Gamma(1)}\cdot\dfrac{\Gamma(2)}{\Gamma(1)}=\dfrac{1}{24}\cdot2\cdot1=\dfrac1{12}$ ✓

### Caso generale: una rete ([[10_learning_bn.pdf#page=22|slide 22]])
In una rete con dati completi ogni nodo $X_i$, per ogni configurazione $j$ dei genitori, è **un dado separato** (una multinomiale con la sua Dirichlet). Quindi lo score è il prodotto della formula del dado su tutti i nodi e tutte le configurazioni dei genitori:
$$
\boxed{\;P_S(D)=\prod_{i=1}^n\prod_{j=1}^{q_i}\frac{\Gamma(\alpha_{ij})}{\Gamma(\alpha_{ij}+N_{ij})}\prod_{k=1}^{r_i}\frac{\Gamma(\alpha_{ijk}+N_{ijk})}{\Gamma(\alpha_{ijk})}\;}
$$
- $i$: nodi; $j$: configurazioni dei genitori di $X_i$; $k$: stati di $X_i$ (stessa notazione dell'EM);
- $N_{ij}=\sum_k N_{ijk}$ (esempi con genitori in configurazione $j$), $\alpha_{ij}=\sum_k\alpha_{ijk}$.

> [!important] Lo score è decomponibile
> È un **prodotto di score indipendenti, uno per nodo** (ognuno dipende solo dal nodo e dai suoi genitori). In log diventa una somma. Questo sarà fondamentale per la ricerca (§8).

> [!example] BD score: $A\to B$ contro nessun arco (calcolo mio, $\alpha=1$ ovunque)
> Stessi 10 esempi. Per un "dado" binario con $\alpha_k=1$: $\dfrac{\Gamma(2)}{\Gamma(2+N)}\Gamma(1+N_1)\Gamma(1+N_0)=\dfrac{N_1!\,N_0!}{(N+1)!}$.
>
> **$S_0$: nessun arco** ($A$ e $B$ indipendenti)
> - nodo $A$, conteggi $(4,6)$: $\dfrac{4!\,6!}{11!}\approx4.33\cdot10^{-4}$
> - nodo $B$, conteggi $(4,6)$ ($B=1$ esce 4 volte): $\approx4.33\cdot10^{-4}$
> - $P_{S_0}(D)\approx1.87\cdot10^{-7}$
>
> **$S_1$: $A\to B$**
> - nodo $A$: $\approx4.33\cdot10^{-4}$ (uguale)
> - nodo $B$, colonna $A=1$, conteggi $(3,1)$: $\dfrac{3!\,1!}{5!}=0.05$
> - nodo $B$, colonna $A=0$, conteggi $(1,5)$: $\dfrac{1!\,5!}{7!}\approx0.0238$
> - $P_{S_1}(D)\approx4.33\cdot10^{-4}\cdot0.05\cdot0.0238\approx5.15\cdot10^{-7}$
>
> $S_1$ vince di un fattore $\approx2.75$: nei dati $B$ dipende davvero da $A$ (75% contro 17%). Se invece le due colonne avessero frequenze simili, vincerebbe $S_0$, perché $S_1$ "spende" il prior su più parametri.
>
> Nota anche la decomponibilità: il fattore del nodo $A$ è identico nelle due strutture (la sua famiglia non cambia), quindi per confrontarle basta il fattore di $B$.

> [!tip] Perché il BD non porta alla rete completa (Occam's razor bayesiano)
> La marginal likelihood **media** su tutti i parametri invece di prendere i migliori. Un modello con più parametri distribuisce la probabilità a priori su più configurazioni di dati possibili, quindi ne assegna meno a ciascuna. Vince solo se i dati giustificano davvero la complessità in più.

---

## 8. Strategia di ricerca
([[10_learning_bn.pdf#page=23|slide 23]])

- Trovare la struttura con score massimo è un **problema di ricerca discreto**, **NP-hard** già per reti in cui ogni nodo ha al più $k>1$ genitori.
- Si usano **strategie euristiche** (ricerca locale, [[00a Prerequisiti Learning BN#9. Ricerca locale (heuristic search)|prerequisiti §9]]):

| Elemento | Scelta |
|---|---|
| Spazio di ricerca | l'insieme dei DAG |
| Operatori (mosse) | **aggiungi**, **rimuovi**, **inverti** un arco (scartando le mosse che creano cicli) |
| Struttura iniziale | casuale, completamente disconnessa, … (o una proposta da un esperto) |
| Strategie | hill climbing, best first, simulated annealing |

> [!important] Decomponibilità = ricerca veloce
> Con uno score decomponibile, una mossa cambia solo i fattori dei nodi **i cui genitori cambiano**:
> - aggiungere/rimuovere $X\to Y$ cambia solo la famiglia di $Y$ → ricalcolo **1** score locale;
> - invertire $X\to Y$ in $Y\to X$ cambia le famiglie di $X$ e $Y$ → ricalcolo **2** score locali.
>
> Tutti gli altri fattori restano uguali. Così si possono valutare tantissime mosse a ogni passo.

---

## 9. Formulario e domande d'esame
### Formule
| Cosa | Formula |
|---|---|
| Likelihood BN (dati completi) | $p(D\mid\theta)=\prod_{i=1}^N\prod_{j=1}^m p(x_j(i)\mid pa_j(i),\theta)$ |
| Likelihood locale | $L(\theta_{X\mid Pa},D)=\prod_u\prod_x\theta_{x\mid u}^{N_{u,x}}$ |
| ML | $\theta_{x\mid u}=\dfrac{N_{u,x}}{\sum_{x'}N_{u,x'}}$ |
| MAP (Dirichlet) | $\theta_{x\mid u}=\dfrac{N_{u,x}+\alpha_{x\mid u}}{\sum_{x'}(N_{u,x'}+\alpha_{x'\mid u})}$ |
| E-step | $E[N_{ijk}]=\sum_l p(X_i(l)=x_k,Pa_i(l)=pa_j\mid\boldsymbol X_l,\theta)$ |
| M-step | $\theta_{ijk}=\dfrac{E[N_{ijk}]}{\sum_k E[N_{ijk}]}$ (MAP: $+\alpha_{ijk}$ sopra e sotto) |
| Model averaging | $p(\boldsymbol X_{N+1}\mid D)=\sum_S P(S\mid D)\int P(\boldsymbol X_{N+1}\mid S,\theta)P(\theta\mid S,D)\,d\theta$ |
| Score ML / MAP | $\arg\max_S p(D\mid S)$ / $\arg\max_S p(D\mid S)p(S)$ |
| Predizione sequenziale | $P(X(t+1)=x_k\mid D(t))=\dfrac{\alpha_k+N_k(t)}{\alpha+t}$ |
| BD, un nodo | $\dfrac{\Gamma(\alpha)}{\Gamma(\alpha+N)}\prod_k\dfrac{\Gamma(\alpha_k+N_k)}{\Gamma(\alpha_k)}$ |
| BD, rete | $\prod_i\prod_j\dfrac{\Gamma(\alpha_{ij})}{\Gamma(\alpha_{ij}+N_{ij})}\prod_k\dfrac{\Gamma(\alpha_{ijk}+N_{ijk})}{\Gamma(\alpha_{ijk})}$ |
| Gamma | $\alpha(\alpha+1)\cdots(\alpha+N-1)=\Gamma(\alpha+N)/\Gamma(\alpha)$ |

### Domande tipiche
> [!question]- Come si stimano i parametri di una BN con dati completi? Perché si può fare nodo per nodo?
> La likelihood è un doppio prodotto (esempi × nodi); scambiando i prodotti diventa un prodotto di likelihood locali, ognuna con parametri suoi → si massimizzano separatamente. Ogni colonna della CPT è una multinomiale → ML = frequenze relative $N_{u,x}/\sum_{x'}N_{u,x'}$.

> [!question]- Che problema ha l'ML e come lo risolve il prior?
> Overfitting e probabilità zero per configurazioni mai viste. Con un prior di Dirichlet (coniugato) si ottiene $(N_{u,x}+\alpha_{x|u})/\sum(N+\alpha)$: gli $\alpha$ sono pseudo-conteggi di esempi immaginari.

> [!question]- Perché con dati incompleti non si può contare? Descrivi l'EM per le BN.
> Non si sa in quale configurazione cade un esempio con valori mancanti. E-step: conteggi attesi, con inferenza nella rete per le variabili mancanti (contributi 0/1 se osservate, probabilità altrimenti). M-step: stima ML/MAP con i conteggi attesi. Si itera; converge a un massimo locale.

> [!question]- Quali sono gli approcci per imparare la struttura?
> Constraint-based (test di indipendenza), score-based (score + ricerca), model averaging (media bayesiana su tutte le strutture, intrattabile). In pratica si fa model selection assumendo $P(S^*\mid D)=1$.

> [!question]- Perché non si può usare la likelihood massimizzata sui parametri come score?
> Equivale ad aggiungere un arco quando l'informazione mutua empirica è non nulla, cioè quasi sempre (rumore) → rete completamente connessa. Aggiungere archi non diminuisce mai la likelihood massima.

> [!question]- Deriva lo score Bayesian-Dirichlet nel caso di un nodo.
> Chain rule sugli esempi riordinati per valore; ogni fattore è la predizione $(\alpha_k+N_k(t))/(\alpha+t)$; i denominatori danno $\Gamma(\alpha+N)/\Gamma(\alpha)$, i numeratori del blocco $k$ danno $\Gamma(\alpha_k+N_k)/\Gamma(\alpha_k)$.

> [!question]- Cosa vuol dire che lo score è decomponibile e perché è utile?
> È un prodotto di termini, uno per nodo, dipendenti solo dalla famiglia del nodo. Nella ricerca (add/remove/reverse arc) si ricalcolano solo 1 o 2 termini per mossa.

> [!question]- Come si cerca la struttura?
> Problema NP-hard; ricerca locale nello spazio dei DAG con operatori add/remove/reverse arc (evitando cicli), partendo da una struttura iniziale, con hill climbing, best first o simulated annealing.
