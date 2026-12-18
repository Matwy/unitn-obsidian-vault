---
date: 2026/10/06
tags:
  - ML/modulo1
  - ML/parte2
  - ML/bayesian-networks
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Bayesian Networks
Slide: [[08_bayesian_networks.pdf]] (27 slide) · Prerequisiti: [[00a Prerequisiti Bayesian Networks]]

> [!abstract] In una riga
> Una **rete bayesiana** = un **DAG** + una **tabella di probabilità condizionata per ogni nodo dati i suoi genitori**. Il grafo dice quali variabili dipendono direttamente da quali; da qui si ricava una congiunta compatta, si leggono le indipendenze (d-separation) e si fanno inferenze.

**Indice**
1. [[#1. Perché le reti bayesiane]] (slide 2–4)
2. [[#2. Definizione - semantica grafica e probabilistica]] (slide 5–7)
3. [[#3. Fattorizzazione e risparmio di parametri]] (slide 8–10)
4. [[#4. Interpretazione generativa - ancestral sampling]] (slide 11)
5. [[#5. Indipendenza condizionata - i tre pattern]] (slide 12–16)
6. [[#6. Explaining away]] (slide 17)
7. [[#7. D-separation]] (slide 18–20)
8. [[#8. Inferenza - l'esempio del carburante]] (slide 21–25)
9. [[#9. Costruire una rete bayesiana]] (slide 26–27)
10. [[#10. Formulario e domande d'esame]]

---

## 1. Perché le reti bayesiane
### Il problema ([[08_bayesian_networks.pdf#page=2|slide 2]])
Molte applicazioni hanno **tante grandezze incerte che interagiscono**: malattie/sintomi/test, guasti/allarmi, meteo/irrigazione/erba bagnata, geni/proteine/fenotipi.

Vogliamo **un unico modello** che:
- codifichi le dipendenze tra le variabili;
- risponda a **molte domande** probabilistiche diverse (non solo una);
- **eviti una tabella congiunta esponenzialmente grande** ($2^m-1$ parametri per $m$ variabili binarie, vedi [[00a Prerequisiti Bayesian Networks#1. Distribuzione congiunta|prerequisiti §1]]).

> [!important] Sfida centrale
> Rappresentare una congiunta complessa tramite **relazioni locali** (ogni variabile parla solo con i suoi "vicini diretti").

### L'esempio che si usa sempre: diagnosi medica ([[08_bayesian_networks.pdf#page=3|slide 3]])
```
  Influenza (I)      Pneumonia (P)        ← cause latenti (non osservate)
     │    ╲          ╱    │     ╲
     │     ╲        ╱     │      ╲
     ▼      ▼      ▼      ▼       ▼
  Fever (F)    Cough (C)        Test (T)  ← evidenza osservabile
```
Archi: $I\to F,\ I\to C,\ P\to F,\ P\to C,\ P\to T$.

- **Cause latenti**: influenza, polmonite (non le vediamo direttamente).
- **Evidenza osservabile**: febbre, tosse, test di laboratorio (il test riguarda solo la polmonite).

Domande che vogliamo fare:
- quanto è probabile la polmonite dopo aver visto febbre e tosse?
- come cambia la diagnosi se il test è negativo?
- quale malattia **spiega meglio** l'evidenza?

> [!note] Un modello, molte domande
> La **stessa** congiunta serve per predizione, diagnosi e spiegazione. Non si addestra un modello per ogni domanda: si costruisce la congiunta una volta e poi si interroga.

### Tre direzioni di ragionamento ([[08_bayesian_networks.pdf#page=4|slide 4]])
| Tipo | Direzione | Esempio | Cosa si calcola |
|---|---|---|---|
| **Predittivo** | causa → effetto (segue le frecce) | ho l'influenza: avrò la febbre? | $p(F\mid I)$ |
| **Diagnostico** | effetto → causa (contro le frecce) | ho la febbre: ho l'influenza? | $p(I\mid F)$ — serve Bayes |
| **Intercausale** | causa → altra causa, passando per un effetto comune | ho la febbre **e** so di avere la polmonite: l'influenza diventa meno probabile | $p(I\mid F,P)$ vs $p(I\mid F)$ |

Il ragionamento intercausale è quello meno intuitivo: lo si capisce bene con l'[[#6. Explaining away|explaining away]].

---

## 2. Definizione - semantica grafica e probabilistica
### Semantica grafica ([[08_bayesian_networks.pdf#page=5|slide 5]])
Una rete bayesiana è formata da:
1. un **grafo orientato aciclico** (DAG) $G$;
2. **una variabile casuale $X_i$ per ogni nodo**;
3. **un modello locale** $p(X_i\mid Pa(X_i))$ per ogni variabile, dove $Pa(X_i)$ sono i genitori di $X_i$.

**Significato di una freccia** $X_j\to X_i$: $X_j$ è un **genitore probabilistico diretto** di $X_i$, cioè la distribuzione di $X_i$ è specificata condizionando direttamente su $X_j$.

> [!warning] Freccia ≠ causa (per forza)
> Leggere $X_j\to X_i$ come "$X_j$ causa $X_i$" richiede **ipotesi aggiuntive e conoscenza del dominio**. Matematicamente la freccia dice solo come è fattorizzata la congiunta. Ad esempio $A\to B$ e $B\to A$ possono rappresentare esattamente la stessa distribuzione su due variabili.

### Semantica probabilistica ([[08_bayesian_networks.pdf#page=6|slide 6]])
La rete rappresenta una congiunta che **si fattorizza secondo il grafo**:
$$
\boxed{\;p(X_1,\dots,X_n)=\prod_{i=1}^n p(X_i\mid Pa(X_i))\;}
$$
Ogni fattore descrive una variabile **condizionata solo sui suoi genitori**. Per le radici ($Pa=\emptyset$) il fattore è semplicemente la marginale $p(X_i)$.

Per la rete medica:
$$
p(I,P,F,C,T)=p(I)\,p(P)\,p(F\mid I,P)\,p(C\mid I,P)\,p(T\mid P)
$$
Ricetta per scriverla: **un fattore per nodo**, a sinistra della barra il nodo, a destra i suoi genitori (leggibili dalle frecce entranti).

> [!note] Due ingredienti distinti
> - Il **grafo** fissa la **struttura** della fattorizzazione (quali fattori ci sono).
> - I **modelli locali** fissano i **valori numerici**.

### Il modello completo ([[08_bayesian_networks.pdf#page=7|slide 7]])
Le CPT della rete medica (tutte le variabili binarie, 1 = presente / positivo):

| $p(I=1)$ | $p(P=1)$ |
|---|---|
| .08 | .06 |

| $I$ | $P$ | $p(F=1\mid I,P)$ | $p(C=1\mid I,P)$ |
|---|---|---|---|
| 0 | 0 | .05 | .04 |
| 1 | 0 | .82 | .58 |
| 0 | 1 | .73 | .76 |
| 1 | 1 | .97 | .88 |

| $P$ | $p(T=+\mid P)$ |
|---|---|
| 1 | .92 |
| 0 | .08 |

Come leggerle: senza malattie la febbre è rara (5%); con entrambe è quasi certa (97%). Il test ha il 92% di positivi se c'è polmonite (sensibilità) e l'8% di falsi positivi.

> [!example] Probabilità di una configurazione completa (non nelle slide)
> Paziente con influenza, senza polmonite, con febbre e tosse, test negativo: $I=1,P=0,F=1,C=1,T=0$.
> $$
> p=\underbrace{0.08}_{p(I=1)}\cdot\underbrace{0.94}_{p(P=0)}\cdot\underbrace{0.82}_{p(F=1\mid1,0)}\cdot\underbrace{0.58}_{p(C=1\mid1,0)}\cdot\underbrace{0.92}_{p(T=0\mid P=0)=1-0.08}\approx0.0329
> $$
> Basta **moltiplicare un numero per tabella**: è tutto ciò che significa "la rete definisce la congiunta". Attenzione ai complementi ($p(P=0)=1-0.06$, $p(T=0\mid P=0)=1-0.08$).

---

## 3. Fattorizzazione e risparmio di parametri
### Dalla tabella grande alle tabelle locali ([[08_bayesian_networks.pdf#page=8|slide 8]])
- **Congiunta completa**: $2^m-1$ parametri per $m$ variabili binarie.
- **Rete bayesiana**: le **assunzioni di indipendenza condizionata** del grafo sostituiscono una tabella enorme con tante **CPT piccole**, ognuna interpretabile come un "meccanismo locale".

### Il conto ([[08_bayesian_networks.pdf#page=9|slide 9]])
Regola (binario): un nodo con $k$ genitori costa $2^k$ parametri (uno per ogni configurazione dei genitori; vedi [[00a Prerequisiti Bayesian Networks#6. Tabelle di probabilità condizionata (CPT)|prerequisiti §6]]).

| Fattore | Genitori | Parametri |
|---|---|---|
| $p(I)$ | 0 | $2^0=1$ |
| $p(P)$ | 0 | $2^0=1$ |
| $p(F\mid I,P)$ | 2 | $2^2=4$ |
| $p(C\mid I,P)$ | 2 | $2^2=4$ |
| $p(T\mid P)$ | 1 | $2^1=2$ |
| **Totale rete** | | **12** |
| Congiunta libera | | $2^5-1=\mathbf{31}$ |

Con 5 variabili il guadagno è modesto, ma la congiunta cresce come $2^m$ mentre la rete cresce come $m\cdot2^{k}$ con $k$ = numero massimo di genitori. Con $m=30$ e al più 3 genitori: $\approx 10^9$ contro $\le 240$.

Meno parametri significa anche **meno dati necessari** per stimarli (collegamento con [[10_learning_bn.pdf]]).

### Come il grafo semplifica la chain rule ([[08_bayesian_networks.pdf#page=10|slide 10]])
Questa slide spiega **da dove viene** la fattorizzazione.

1. Ordiniamo le variabili in **ordine topologico** (genitori prima dei figli), es. $I,P,F,C,T$.
2. La chain rule (sempre vera, [[00a Prerequisiti Bayesian Networks#3. Chain rule (regola della catena)|prerequisiti §3]]) dice:
$$
p(x_1,\dots,x_m)=\prod_{i=1}^m p(x_i\mid x_1,\dots,x_{i-1})
$$
   cioè ogni variabile è condizionata su **tutti** i predecessori.
3. Il grafo afferma che **ogni variabile dipende dai predecessori solo attraverso i suoi genitori**:
$$
p(x_i\mid x_1,\dots,x_{i-1})=p(x_i\mid Pa(x_i))
$$

Sulla rete medica:
$$
\begin{aligned}
p(I,P,F,C,T)&=p(I)\;p(P\mid I)\;p(F\mid I,P)\;p(C\mid I,P,F)\;p(T\mid I,P,F,C) &&\text{(chain rule)}\\
&=p(I)\;p(P)\;p(F\mid I,P)\;p(C\mid I,P)\;p(T\mid P) &&\text{(grafo)}
\end{aligned}
$$

Ogni predecessore **cancellato** corrisponde a un'assunzione di indipendenza condizionata:

| Semplificazione | Assunzione |
|---|---|
| $p(P\mid I)\to p(P)$ | $P\perp I$ |
| $p(C\mid I,P,F)\to p(C\mid I,P)$ | $C\perp F\mid I,P$ |
| $p(T\mid I,P,F,C)\to p(T\mid P)$ | $T\perp\{I,F,C\}\mid P$ |

> [!tip] Perché serve l'ordine topologico
> Così i genitori di ogni nodo sono **già tra i predecessori** nella chain rule, e "tenere solo i genitori" è sempre possibile. Con un ordine non topologico, ad esempio $F$ prima di $I$, il fattore $p(F)$ non potrebbe diventare $p(F\mid I,P)$.

---

## 4. Interpretazione generativa - ancestral sampling
([[08_bayesian_networks.pdf#page=11|slide 11]])
La fattorizzazione è anche una **ricetta per generare dati** (esempi completi):
1. campiona le **radici** dalle loro marginali: $I\sim p(I)$, $P\sim p(P)$;
2. visita gli altri nodi in **ordine topologico**;
3. campiona ogni nodo **condizionato ai valori già estratti dei genitori**: $F\sim p(F\mid I,P)$, $C\sim p(C\mid I,P)$, $T\sim p(T\mid P)$.

I genitori sono sempre campionati prima dei figli, quindi quando arrivo a un nodo so già quale riga della sua CPT usare.

> [!example] Un campione (cosa vuol dire "campionare" un binario)
> Per estrarre $X$ con $p(X=1)=q$: genero $u$ uniforme in $[0,1]$ e pongo $X=1$ se $u<q$.
> - $I$: $u=0.50\ge0.08\Rightarrow I=0$. $P$: $u=0.03<0.06\Rightarrow P=1$.
> - $F$: riga $(I,P)=(0,1)$, $q=0.73$; $u=0.40\Rightarrow F=1$.
> - $C$: riga $(0,1)$, $q=0.76$; $u=0.90\Rightarrow C=0$.
> - $T$: riga $P=1$, $q=0.92$; $u=0.10\Rightarrow T=1$.
>
> Risultato: $(I,P,F,C,T)=(0,1,1,0,1)$.

Il prodotto delle probabilità usate lungo la procedura è **esattamente** $\prod_i p(x_i\mid Pa(x_i))$: quindi l'ancestral sampling genera campioni proprio dalla congiunta della rete. (Utile per simulare dati e per l'inferenza approssimata.)

---

## 5. Indipendenza condizionata - i tre pattern
### Cosa si legge dal grafo prima dei numeri ([[08_bayesian_networks.pdf#page=12|slide 12]])
Anche senza CPT, il grafo medico ci dice che:
- il test dipende **direttamente** solo dalla polmonite;
- **una volta nota la polmonite**, l'influenza non aggiunge informazione sul test: $T\perp\{I,F,C\}\mid P$;
- i sintomi possono **trasmettere informazione tra le cause** (vedi collider).

Domanda: come fanno **i percorsi** e **le variabili osservate** a determinare se l'informazione passa da un nodo a un altro?

### Definizione ([[08_bayesian_networks.pdf#page=13|slide 13]])
$X$ e $Y$ sono **condizionatamente indipendenti dato $Z$** se
$$
p(x\mid y,z)=p(x\mid z)\qquad\Longleftrightarrow\qquad p(x,y\mid z)=p(x\mid z)\,p(y\mid z)
$$
"Una volta noto $Z$, conoscere $Y$ non cambia le mie credenze su $X$." Esempio intuitivo nei [[00a Prerequisiti Bayesian Networks#4. Indipendenza e indipendenza condizionata|prerequisiti §4]].

Idea delle slide: l'informazione "viaggia" lungo i percorsi del grafo (ignorando il verso delle frecce). Un percorso o **lascia passare** l'informazione o è **bloccato** dall'evidenza.

### I tre pattern di base ([[08_bayesian_networks.pdf#page=14|slide 14]])
Ogni percorso è fatto di "terne" consecutive $X - Z - Y$, e ogni terna è di uno di tre tipi a seconda di **come sono orientate le frecce sul nodo centrale $Z$**:

| Pattern | Forma | Frecce su $Z$ | Esempio medico |
|---|---|---|---|
| **Catena** (chain, head-to-tail) | $X\to Z\to Y$ | una entra, una esce | (non c'è, es. Fumo → Cancro → Tosse) |
| **Biforcazione** (fork, tail-to-tail) | $X\leftarrow Z\to Y$ | escono entrambe | $F\leftarrow P\to T$ |
| **Collider** (head-to-head, a V) | $X\to Z\leftarrow Y$ | entrano entrambe | $I\to F\leftarrow P$ |

### Catene e biforcazioni: osservare il centro **blocca** ([[08_bayesian_networks.pdf#page=15|slide 15]])
- **$Z$ non osservato** → l'informazione passa: $X$ e $Y$ in generale **dipendenti**.
- **$Z$ osservato** → percorso bloccato: $X\perp Y\mid Z$.

**Perché, intuitivamente:**
- *Catena* $X\to Z\to Y$: $X$ influenza $Y$ **solo tramite** $Z$. Se conosco già $Z$, sapere anche $X$ non aggiunge niente. (Se so già che c'è il cancro, sapere che fuma non cambia la probabilità della tosse.)
- *Fork* $X\leftarrow Z\to Y$: $X$ e $Y$ sono correlati perché hanno una **causa comune**. Se $Z$ è ignota, vedere $X$ mi fa ipotizzare $Z$ e quindi cambia $Y$. Se $Z$ è nota, la correlazione sparisce. (Febbre e test positivo sono correlati perché entrambi segnalano la polmonite; se so già se c'è polmonite, la febbre non mi dice niente sul test.)

> [!note] Dimostrazione per la catena (non nelle slide)
> $p(x,y\mid z)=\dfrac{p(x)\,p(z\mid x)\,p(y\mid z)}{p(z)}=\underbrace{\dfrac{p(x)\,p(z\mid x)}{p(z)}}_{p(x\mid z)\text{ (Bayes)}}\;p(y\mid z)$ → si fattorizza, quindi $X\perp Y\mid Z$.
>
> Per il fork: $p(x,y\mid z)=\dfrac{p(z)\,p(x\mid z)\,p(y\mid z)}{p(z)}=p(x\mid z)\,p(y\mid z)$. Immediato.

### Collider: osservare il centro **apre** ([[08_bayesian_networks.pdf#page=16|slide 16]])
Comportamento **opposto**:
- **$Z$ non osservato** → percorso **bloccato**: $X\perp Y$ (marginalmente).
- **$Z$ osservato** (oppure **un suo discendente** osservato) → percorso **aperto**: $X$ e $Y$ possono diventare dipendenti.

> [!note] Dimostrazione per il collider (non nelle slide)
> $p(x,y)=\sum_z p(x)\,p(y)\,p(z\mid x,y)=p(x)\,p(y)\underbrace{\sum_z p(z\mid x,y)}_{=1}=p(x)\,p(y)$ → indipendenti.
>
> Ma $p(x,y\mid z)\propto p(x)\,p(y)\,p(z\mid x,y)$, e $p(z\mid x,y)$ in generale **non** si separa in un pezzo che dipende da $x$ per uno che dipende da $y$ → dipendenti.

> [!question] Perché conta anche un discendente?
> Osservare un discendente di $Z$ dà **informazione indiretta su $Z$** (es. se il collider è "febbre" e il discendente è "termometro segna 39°", vedere il termometro è quasi come vedere la febbre). Quindi apre il collider come se avessi osservato $Z$.

| Pattern | $Z$ non osservato | $Z$ osservato |
|---|---|---|
| Catena $X\to Z\to Y$ | aperto | **bloccato** |
| Fork $X\leftarrow Z\to Y$ | aperto | **bloccato** |
| Collider $X\to Z\leftarrow Y$ | **bloccato** | aperto (anche se è osservato un discendente) |

---

## 6. Explaining away
([[08_bayesian_networks.pdf#page=17|slide 17]])
È l'effetto del collider. Due **cause in competizione** per spiegare la stessa evidenza.

Collider: Influenza → **Febbre** ← Polmonite.
1. All'inizio influenza e polmonite sono (circa) indipendenti.
2. Osservo la **febbre** → entrambe le cause diventano **più probabili**.
3. Poi si **conferma la polmonite** → la febbre è già (in parte) spiegata.
4. La probabilità dell'influenza **scende** di nuovo.

> [!example] Con i numeri della rete medica (calcolo mio, non nelle slide)
> **Prior**: $p(I=1)=0.08$.
>
> **Dopo la febbre**. Sommo $p(I)\,p(P)\,p(F=1\mid I,P)$ sulle 4 combinazioni:
>
> | $I$ | $P$ | $p(I)p(P)p(F=1\mid I,P)$ |
> |---|---|---|
> | 0 | 0 | $0.92\cdot0.94\cdot0.05=0.04324$ |
> | 1 | 0 | $0.08\cdot0.94\cdot0.82=0.06166$ |
> | 0 | 1 | $0.92\cdot0.06\cdot0.73=0.04030$ |
> | 1 | 1 | $0.08\cdot0.06\cdot0.97=0.00466$ |
> | | | somma $=p(F=1)=0.14986$ |
>
> $$p(I=1\mid F=1)=\frac{0.06166+0.00466}{0.14986}\approx\mathbf{0.44}$$
>
> **Dopo febbre + polmonite confermata** (tengo solo le righe con $P=1$):
> $$p(I=1\mid F=1,P=1)=\frac{0.00466}{0.04030+0.00466}\approx\mathbf{0.10}$$
>
> $8\%\ \xrightarrow{\text{febbre}}\ 44\%\ \xrightarrow{\text{+ polmonite}}\ 10\%$. La polmonite "spiega via" la febbre, e l'influenza torna quasi al prior.

> [!important] Intuizione
> Spiegazioni alternative dello **stesso** fenomeno diventano **dipendenti** una volta osservato il fenomeno (anche se a priori erano indipendenti).

---

## 7. D-separation
### Il criterio ([[08_bayesian_networks.pdf#page=18|slide 18]])
Generalizza i tre pattern a **percorsi arbitrari** e a insiemi di variabili osservate $E$.

> [!important] Definizione
> Un percorso tra $X$ e $Y$ è **bloccato** da $E$ se contiene **almeno una** terna tale che:
> - è una **catena o fork** con il nodo centrale **osservato** ($\in E$), **oppure**
> - è un **collider** con il nodo centrale **non osservato** e **nessun discendente osservato**.
>
> Se **tutti** i percorsi da $X$ a $Y$ sono bloccati, $X$ e $Y$ sono **d-separati** da $E$, e allora
> $$X\perp Y\mid E$$

Basta **un** punto bloccato per bloccare un percorso; serve che **tutti** i percorsi siano bloccati per l'indipendenza. ("d" sta per *directed*.)

#### Procedura pratica
1. Elenca **tutti** i percorsi tra $X$ e $Y$ (ignorando il verso degli archi, senza ripassare per lo stesso nodo).
2. Per ogni percorso, guarda **ogni nodo intermedio** e classificalo (catena / fork / collider) guardando le frecce **su quel nodo lungo quel percorso**.
3. Applica la tabella del §5: se trovi un nodo che blocca, il percorso è bloccato.
4. Tutti bloccati → $X\perp Y\mid E$. Almeno uno aperto → **non** si può concludere l'indipendenza.

#### L'esempio della slide
```
        A ────► B(oss.)
       ▲          │
      ╱           ▼
     X            Y
      ╲           │
       ▼          ▼
        C ◄────── D
```
Archi: $X\to A\to B\to Y$ e $X\to C\leftarrow D\leftarrow Y$. Osservato: $E=\{B\}$.
- **Percorso alto** $X\to A\to B\to Y$: $B$ è centro di una catena ed è osservato → **bloccato**.
- **Percorso basso** $X\to C\leftarrow D\leftarrow Y$: $C$ è un collider, non osservato e senza discendenti → **bloccato**. ($D$ è una catena non osservata: lascerebbe passare, ma basta $C$.)
- Tutti bloccati ⇒ $X\perp Y\mid B$.

Variante: se osservassi anche $C$, il percorso basso si aprirebbe ⇒ $X\not\perp Y\mid\{B,C\}$.

#### Esercizi sulla rete medica (non nelle slide)
| Domanda | Percorsi | Risposta |
|---|---|---|
| $I\perp P$? | $I\to F\leftarrow P$, $I\to C\leftarrow P$: due collider non osservati | **sì** |
| $I\perp P\mid F$? | $F$ osservato apre il primo percorso | **no** (explaining away) |
| $I\perp T$? | $I\to F\leftarrow P\to T$: $F$ collider non osservato blocca (idem via $C$) | **sì** |
| $I\perp T\mid F$? | $F$ apre, $P$ (fork, non osservato) lascia passare | **no** |
| $I\perp T\mid F,P$? | $P$ fork osservato blocca tutti i percorsi | **sì** |
| $F\perp C$? | $F\leftarrow I\to C$ e $F\leftarrow P\to C$: fork non osservati | **no** |
| $F\perp C\mid I,P$? | entrambi i fork osservati | **sì** |

### Lettura nei due sensi ([[08_bayesian_networks.pdf#page=19|slide 19]])
La stessa rete supporta ragionamenti diversi a seconda di **cosa è osservato**:
- **Predizione**: malattia → sintomi (seguo le frecce);
- **Diagnosi**: sintomi → malattie (contro le frecce, con Bayes);
- **Spiegazione**: una causa può "spiegare via" un'altra (collider osservato).

### Indipendenze locali e globali ([[08_bayesian_networks.pdf#page=20|slide 20]])
Un grafo $G$ codifica due insiemi di indipendenze.

**Locali** (proprietà di Markov locale):
$$
I_\ell(G)=\{\,X_i\perp NonDesc(X_i)\mid Pa(X_i)\,\}
$$
"Ogni nodo, **dati i suoi genitori**, è indipendente da tutti i suoi **non-discendenti**." È esattamente l'assunzione usata per accorciare la chain rule al §3.

Sulla rete medica:

| Nodo | $Pa$ | $NonDesc$ (meno i genitori) | Indipendenza locale |
|---|---|---|---|
| $I$ | $\emptyset$ | $P,T$ | $I\perp\{P,T\}$ |
| $P$ | $\emptyset$ | $I$ | $P\perp I$ |
| $F$ | $I,P$ | $C,T$ | $F\perp\{C,T\}\mid I,P$ |
| $C$ | $I,P$ | $F,T$ | $C\perp\{F,T\}\mid I,P$ |
| $T$ | $P$ | $I,F,C$ | $T\perp\{I,F,C\}\mid P$ |

**Globali** (tramite d-separation):
$$
I(G)=\{\,A\perp B\mid C\;:\;\mathrm{dsep}_G(A;B\mid C)\,\}
$$
cioè **tutte** le indipendenze leggibili con la d-separation, per qualsiasi insieme di osservati.

> [!note] Collegamento
> Per ogni distribuzione che **si fattorizza secondo $G$**, sia le indipendenze locali sia quelle da d-separation sono **corrette** (*sound*): se il grafo dice $A\perp B\mid C$, la distribuzione lo rispetta davvero.
>
> Il contrario non è garantito: la distribuzione può avere **altre** indipendenze "per caso" (per valori particolari delle CPT) che il grafo non mostra. Se $X$ e $Y$ **non** sono d-separati, in generale sono dipendenti, ma non necessariamente.

---

## 8. Inferenza - l'esempio del carburante
### Che cosa vuol dire inferenza ([[08_bayesian_networks.pdf#page=21|slide 21]])
Costruita la rete, la interroghiamo. Domande tipiche: probabilità di polmonite? Come cambia vedendo la febbre? Quale malattia spiega meglio i sintomi? Quale test sarebbe più informativo?

| Compito | Formula | Significato |
|---|---|---|
| Marginale | $P(X)$ | probabilità di $X$ senza evidenza |
| Posterior | $P(X\mid E=e)$ | probabilità di $X$ dopo aver osservato $E=e$ |
| Most Probable Explanation (MPE) | $\arg\max_x P(x\mid E=e)$ | la configurazione che spiega meglio l'evidenza |

Ricetta di base (sempre valida, anche se esponenziale): **scrivi la congiunta con la fattorizzazione, somma via (marginalizza) le variabili che non ti interessano, dividi per la probabilità dell'evidenza.**

### Setting ([[08_bayesian_networks.pdf#page=22|slide 22]])
Impianto del carburante di un'auto:
- $B$ = batteria: carica ($B=1$) o scarica ($B=0$);
- $F$ = serbatoio: pieno ($F=1$) o vuoto ($F=0$);
- $G$ = indicatore elettrico del carburante (*gauge*): segna pieno ($G=1$) o vuoto ($G=0$).

Struttura: $B\to G\leftarrow F$ → un **collider** (head-to-head). L'indicatore è elettrico, quindi dipende sia dal carburante sia dalla batteria.

CPT:
$$
P(B=1)=0.9\qquad P(F=1)=0.9
$$

| $B$ | $F$ | $P(G=1\mid B,F)$ | $P(G=0\mid B,F)$ |
|---|---|---|---|
| 1 | 1 | 0.8 | 0.2 |
| 1 | 0 | 0.2 | 0.8 |
| 0 | 1 | 0.2 | 0.8 |
| 0 | 0 | 0.1 | 0.9 |

(La colonna $P(G=0\mid\cdot)$ l'ho aggiunta io: è $1-P(G=1\mid\cdot)$ ed è quella che serve nei conti.) L'indicatore è **inaffidabile**: anche con tutto a posto segna vuoto il 20% delle volte.

### Passo 1: prior e posterior dopo "indicatore vuoto" ([[08_bayesian_networks.pdf#page=23|slide 23]])
Prior: $P(F=0)=1-0.9=0.1$.

Posterior con Bayes:
$$
P(F=0\mid G=0)=\frac{P(G=0\mid F=0)\,P(F=0)}{P(G=0)}\approx0.257
$$
Servono i due pezzi $P(G=0\mid F=0)$ e $P(G=0)$, calcolati nella slide seguente.

### Passo 2: la derivazione ([[08_bayesian_networks.pdf#page=24|slide 24]])
**$P(G=0\mid F=0)$**: $G$ dipende anche da $B$, che non conosco → la introduco e la sommo via.
$$
\begin{aligned}
P(G=0\mid F=0)&=\sum_{B\in\{0,1\}}P(G=0,B\mid F=0) &&\text{marginalizzo su }B\\
&=\sum_{B}P(G=0\mid B,F=0)\,P(B\mid F=0) &&\text{regola del prodotto condizionata}\\
&=\sum_{B}P(G=0\mid B,F=0)\,P(B) &&B\perp F\text{ (collider non osservato!)}\\
&=\underbrace{0.8\cdot0.9}_{B=1}+\underbrace{0.9\cdot0.1}_{B=0}=0.72+0.09=\mathbf{0.81}
\end{aligned}
$$

> [!tip] Il passaggio $P(B\mid F=0)=P(B)$
> È il punto che la slide dà per scontato. Si può fare perché $B$ e $F$ sono **radici** collegate solo tramite il collider $G$, che qui **non** è nel condizionamento → percorso bloccato → $B\perp F$. Vedi §5.

**$P(G=0)$**: sommo la congiunta su tutte e due le variabili che non conosco.
$$
P(G=0)=\sum_{B}\sum_{F}P(G=0\mid B,F)\,P(B)\,P(F)
$$
| $B$ | $F$ | $P(G=0\mid B,F)\,P(B)\,P(F)$ |
|---|---|---|
| 1 | 1 | $0.2\cdot0.9\cdot0.9=0.162$ |
| 1 | 0 | $0.8\cdot0.9\cdot0.1=0.072$ |
| 0 | 1 | $0.8\cdot0.1\cdot0.9=0.072$ |
| 0 | 0 | $0.9\cdot0.1\cdot0.1=0.009$ |
| | | $P(G=0)=\mathbf{0.315}$ |

**Risultato**:
$$
P(F=0\mid G=0)=\frac{0.81\cdot0.1}{0.315}=\frac{0.081}{0.315}\approx\mathbf{0.257}
$$
La probabilità di serbatoio vuoto sale da 0.1 a 0.257: è aumentata, ma **meno di quanto ci si aspetterebbe**, perché il prior è forte (il serbatoio è quasi sempre pieno) e l'indicatore è inaffidabile.

### Passo 3: osservo anche la batteria scarica ([[08_bayesian_networks.pdf#page=25|slide 25]])
$$
P(F=0\mid G=0,B=0)=\frac{P(G=0\mid F=0,B=0)\,P(F=0\mid B=0)}{P(G=0\mid B=0)}\approx0.111
$$
È Bayes con $B=0$ aggiunto a destra della barra ovunque. I pezzi (i conti non sono nella slide):
- $P(G=0\mid F=0,B=0)=0.9$ → letto direttamente dalla CPT;
- $P(F=0\mid B=0)=P(F=0)=0.1$ → di nuovo perché $B\perp F$;
- $P(G=0\mid B=0)=\sum_F P(G=0\mid B=0,F)\,P(F)=0.8\cdot0.9+0.9\cdot0.1=0.81$.

$$
P(F=0\mid G=0,B=0)=\frac{0.9\cdot0.1}{0.81}=\frac{0.09}{0.81}\approx\mathbf{0.111}
$$

**Interpretazione**:

| Evidenza | $P(F=0\mid\cdot)$ |
|---|---|
| nessuna | 0.100 |
| $G=0$ | 0.257 |
| $G=0,\ B=0$ | 0.111 |

- La probabilità di serbatoio vuoto **scende** quando scopro che anche la batteria è scarica: la batteria **spiega via** (explaining away) il fatto che l'indicatore segni vuoto.
- Resta comunque **sopra il prior** (0.111 > 0.1), perché l'indicatore vuoto è ancora un piccolo indizio a favore del serbatoio vuoto.
- È il collider $B\to G\leftarrow F$ in azione: $B$ e $F$ erano indipendenti, ma **dato $G$** diventano dipendenti (sapere $B$ cambia $F$).

---

## 9. Costruire una rete bayesiana
([[08_bayesian_networks.pdf#page=26|slide 26]])
1. **Definire le variabili**: entità osservabili o che vogliamo predire (a volte servono anche variabili **latenti**, come le malattie).
2. Lavorare con **esperti di dominio** per individuare le **dipendenze dirette** plausibili.
3. Preferire strutture **sparse e interpretabili**; la conoscenza **causale** può guidare il verso delle frecce, quando giustificata. (Le reti costruite nel verso causa → effetto tendono ad avere meno archi e CPT più facili da stimare.)
4. **Evitare probabilità esattamente zero**, a meno che l'evento sia logicamente impossibile: con Bayes, un prior 0 resta 0 qualunque evidenza arrivi (il numeratore è moltiplicato per 0).
5. Usare i **dati** per stimare i parametri e, se il caso, per aiutare a imparare la struttura → [[10_learning_bn.pdf]] (collegamento con [[00 Indice Parameter Estimation|Parameter Estimation]]: le CPT si stimano con ML/MAP e prior di Dirichlet).

> [!check] Model checking
> Un grafo utile deve **supportare le domande** che vogliamo fare e fare **assunzioni di indipendenza difendibili**.

### Take-home messages ([[08_bayesian_networks.pdf#page=27|slide 27]])
1. Rete bayesiana = **DAG + modelli condizionati locali**.
2. La **fattorizzazione** sostituisce una tabella congiunta enorme con fattori locali piccoli.
3. La **d-separation** collega la struttura del grafo all'indipendenza condizionata.
4. L'evidenza supporta ragionamento **predittivo, diagnostico e intercausale**.

---

## 10. Formulario e domande d'esame
### Formule
| Cosa | Formula |
|---|---|
| Fattorizzazione | $p(X_1,\dots,X_n)=\prod_i p(X_i\mid Pa(X_i))$ |
| Chain rule | $p(x_1,\dots,x_m)=\prod_i p(x_i\mid x_1,\dots,x_{i-1})$ |
| Assunzione della BN | $p(x_i\mid x_1,\dots,x_{i-1})=p(x_i\mid Pa(x_i))$ (ordine topologico) |
| Indip. condizionata | $p(x\mid y,z)=p(x\mid z)\iff p(x,y\mid z)=p(x\mid z)p(y\mid z)$ |
| Markov locale | $X_i\perp NonDesc(X_i)\mid Pa(X_i)$ |
| Parametri (binario) | congiunta: $2^m-1$; BN: $\sum_i 2^{\lvert Pa(X_i)\rvert}$ |
| Parametri (generale) | BN: $\sum_i (r_i-1)\prod_{j\in Pa(X_i)}r_j$ |
| Posterior | $P(X\mid e)=\dfrac{P(X,e)}{P(e)}=\dfrac{\sum_{\text{altre}}\prod_i p(x_i\mid Pa)}{\sum_{X,\text{altre}}\prod_i p(x_i\mid Pa)}$ |

### Regole d-separation (da sapere a memoria)
| | centro non osservato | centro osservato |
|---|---|---|
| catena / fork | passa | **blocca** |
| collider | **blocca** | passa (anche se è osservato un discendente) |

### Domande tipiche
> [!question]- Cos'è una rete bayesiana e che cosa rappresenta?
> Un DAG con una variabile per nodo e una CPT $p(X_i\mid Pa(X_i))$ per nodo. Rappresenta la congiunta $\prod_i p(X_i\mid Pa(X_i))$ e le indipendenze condizionate leggibili dal grafo.

> [!question]- Perché si risparmiano parametri? Fai il conto sull'esempio medico.
> Le assunzioni di indipendenza condizionata accorciano i condizionamenti della chain rule. Nell'esempio medico: 1+1+4+4+2 = 12 parametri contro $2^5-1=31$.

> [!question]- Da dove viene la fattorizzazione?
> Chain rule in ordine topologico + assunzione che ogni variabile, dati i genitori, sia indipendente dagli altri predecessori (Markov locale).

> [!question]- Spiega i tre pattern e come si comportano con l'evidenza.
> Catena e fork: aperti se il centro non è osservato, bloccati se è osservato. Collider: bloccato se il centro (e i suoi discendenti) non è osservato, aperto se è osservato. Dare un esempio per ciascuno.

> [!question]- Cos'è l'explaining away? Esempio.
> Due cause indipendenti di un effetto comune diventano dipendenti quando si osserva l'effetto: la conferma di una abbassa la probabilità dell'altra. Esempio del carburante: $P(F=0)$ va da 0.1 a 0.257 con $G=0$, poi scende a 0.111 con $B=0$.

> [!question]- Definisci la d-separation e applicala a un esempio.
> Percorso bloccato da $E$ se ha una catena/fork con centro in $E$ o un collider con centro (e discendenti) fuori da $E$. Tutti i percorsi bloccati ⇒ $X\perp Y\mid E$. Esempio della slide 18: $X\perp Y\mid B$.

> [!question]- Indipendenze locali vs globali?
> Locali: $X_i\perp NonDesc(X_i)\mid Pa(X_i)$. Globali: tutte quelle date dalla d-separation. Entrambe sono corrette per ogni distribuzione che si fattorizza sul grafo.

> [!question]- Come si genera un campione da una BN?
> Ancestral sampling: radici dalle marginali, poi in ordine topologico ogni nodo dalla sua CPT dati i valori già estratti dei genitori.

> [!question]- Rifai i conti dell'esempio del carburante.
> $P(G=0\mid F=0)=0.81$, $P(G=0)=0.315$, $P(F=0\mid G=0)\approx0.257$; $P(G=0\mid B=0)=0.81$, $P(F=0\mid G=0,B=0)=0.09/0.81\approx0.111$. Ricordarsi che $P(B\mid F)=P(B)$ perché il collider $G$ non è nel condizionamento.
