---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Agente attivo ed esplorazione
Slide: [[22_reinforcement_learning.pdf#page=23|23]]–[[22_reinforcement_learning.pdf#page=25|25]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[04 Agente passivo - ADP e TD]] · Dopo: [[06 SARSA e Q-learning]]

> [!abstract] In breve
> L'agente attivo deve imparare insieme l'ambiente e la policy ottima. L'idea più semplice è un ADP **greedy**: si sostituisce la policy evaluation con la Bellman completa (con il $\max$) sul modello stimato, e si fa sempre l'azione che oggi sembra migliore. Il risultato però è di solito una policy **subottima**. L'agente sfrutta la prima strada che funziona e non scopre mai che ne esisteva una migliore. Serve un compromesso tra **sfruttamento** (seguire ciò che sembra buono) ed **esplorazione** (provare l'ignoto). Due modi: **ε-greedy** (mossa casuale con probabilità $\epsilon$) oppure **ottimismo** verso le coppie stato-azione poco provate, tramite una funzione di esplorazione $f(u,n)$.

---

## 1. ADP greedy
([[22_reinforcement_learning.pdf#page=23|slide 23]])

- Imparare la policy richiede di **combinare** due cose: imparare l'ambiente e imparare la policy ottima **per quell'ambiente**.
- Opzione semplice: nell'ADP (nota 04) si sostituisce la policy evaluation con il calcolo della **policy ottima** secondo la conoscenza attuale dell'ambiente. Con il modello stimato $\hat p$ si risolve
$$
U(s)=R(s)+\gamma\max_{a\in A}\sum_{s'\in S}\hat p(s'\mid s,a)\,U(s')
$$
  (ad esempio con value iteration) e poi si fa l'azione $\arg\max_a\sum_{s'}\hat p(s'\mid s,a)U(s')$. È un **agente greedy**: fa sempre ciò che oggi sembra il meglio.

**Problema**: la conoscenza dell'ambiente è **incompleta**. Un agente greedy di solito impara una policy **subottima**, per **mancanza di esplorazione**.

---

## 2. L'esempio della policy subottima
([[22_reinforcement_learning.pdf#page=24|slide 24]])

Nella griglia 4×3:
- l'agente greedy trova una policy che arriva al $+1$ dalla **strada bassa**: (2,1), (3,1), (3,2), (3,3);
- non impara mai le utilità degli altri stati, perché non ci passa;
- non scopre la strada ottima, quella alta: (1,2), (1,3), (2,3).

Il meccanismo: nei primi episodi la strada bassa porta al $+1$ e riceve utilità alta. Le azioni mai provate non hanno un modello stimato, e le loro utilità restano basse o nulle. Il greedy non ha motivo di provarle, e così il modello di quelle zone non migliora mai. È un circolo vizioso: **non esploro perché sembra brutto, e sembra brutto perché non ho esplorato**.

---

## 3. Esplorazione contro sfruttamento
([[22_reinforcement_learning.pdf#page=25|slide 25]])

- **Sfruttamento** (*exploitation*): seguire le direzioni promettenti secondo la conoscenza attuale. Massimizza la ricompensa **adesso**.
- **Esplorazione** (*exploration*): provare direzioni nuove in cerca di alternative migliori, ancora sconosciute. Migliora il modello e quindi la ricompensa **futura**.
- Solo sfruttamento → si resta bloccati su una policy subottima. Solo esplorazione → si impara il modello ma non si usa mai bene. Serve un **compromesso** nello schema di ricerca.

### Strategia 1: ε-greedy
Con probabilità $\epsilon$ si sceglie una **mossa casuale**, altrimenti si è greedy.
- Con $|A|$ azioni e mossa casuale uniforme (che può anche ricadere sull'azione greedy), l'azione greedy ha probabilità $1-\epsilon+\epsilon/|A|$ e ognuna delle altre $\epsilon/|A|$. Esempio: $\epsilon=0.1$ e 2 azioni → greedy con $0.95$, l'altra con $0.05$.
- Pratica (non nelle slide): si fa **decrescere** $\epsilon$ nel tempo (ad esempio $\epsilon=1/t$). All'inizio si esplora molto, alla fine quasi solo sfruttamento. Se ogni coppia $(s,a)$ viene provata infinite volte e la policy diventa greedy al limite (*GLIE*, Greedy in the Limit with Infinite Exploration), l'agente converge alla policy ottima.
- Difetto: esplora "alla cieca", anche azioni già note come pessime.

### Strategia 2: ottimismo verso l'inesplorato
Si danno stime di utilità **più alte** alle coppie stato-azione **relativamente poco esplorate**:
$$
\boxed{\;U^+(s)=R(s)+\gamma\max_{a\in A}f\Big(\sum_{s'\in S}p(s'\mid s,a)\,U^+(s'),\ N_{sa}\Big)\;}
$$
con $f$ **crescente nel primo argomento** (preferisco le azioni che sembrano buone) e **decrescente nel secondo** (preferisco le azioni provate poche volte).

La scelta classica di Russell & Norvig (non nelle slide):
$$
f(u,n)=\begin{cases}R^+&\text{se }n<N_e\\ u&\text{altrimenti}\end{cases}
$$
dove $R^+$ è una stima **ottimistica** della miglior ricompensa possibile. Finché un'azione non è stata provata almeno $N_e$ volte, l'agente fa finta che porti al meglio possibile e quindi la prova.

Due dettagli:
- L'ottimismo è dentro $U^+$, quindi **si propaga**: anche uno stato che porta **verso** zone inesplorate sembra buono. L'agente cerca attivamente le zone ignote, non le incontra solo per caso.
- Dopo $N_e$ prove l'ottimismo sparisce e restano le stime vere: l'esplorazione è **mirata e finita**.

> [!example] Nel corridoio
> L'agente greedy in $A$ ha provato $\rightarrow$ 20 volte e stima $\sum p\,U=0.67$. Non ha mai provato $\leftarrow$: senza modello la stima è 0, e il greedy non la prova mai. Con $f$, $N_e=3$, $R^+=1$: $f(\cdot,0)=1>0.67$, quindi l'agente prova $\leftarrow$. Dopo 3 prove $f$ restituisce la stima vera ($\approx0.54$) e l'agente torna a $\rightarrow$, ora **sapendo** che è meglio.

---

> [!question] Autoverifica
> 1. Cosa fa un ADP greedy e perché sbaglia? → Calcola la policy ottima per il modello stimato e la segue. Non provando le azioni che sembrano peggiori non migliora il modello e resta su una policy subottima.
> 2. Definisci esplorazione e sfruttamento. → Sfruttamento: azione migliore secondo le stime attuali. Esplorazione: azioni nuove per migliorare le stime.
> 3. Cos'è ε-greedy? → Con probabilità $\epsilon$ mossa casuale, altrimenti greedy; in genere $\epsilon$ decresce nel tempo.
> 4. Che proprietà deve avere la funzione di esplorazione $f(u,n)$? → Crescente in $u$ (utilità stimata), decrescente in $n$ (numero di prove).
> 5. Vantaggio dell'ottimismo rispetto a ε-greedy? → Esplora in modo mirato: verso le coppie poco provate, e propaga l'ottimismo agli stati che portano lì.
