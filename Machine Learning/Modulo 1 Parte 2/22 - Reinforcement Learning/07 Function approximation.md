---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 07 – Function approximation
Slide: [[22_reinforcement_learning.pdf#page=32|32]]–[[22_reinforcement_learning.pdf#page=36|36]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[06 SARSA e Q-learning]] · Ripasso: [[99 Formulario e domande Reinforcement Learning]]

> [!abstract] In breve
> Tutti i metodi visti finora usano **tabelle**, con una cella per ogni stato o per ogni coppia stato-azione. Le tabelle non scalano: Backgammon ha circa $10^{20}$ stati. La soluzione è approssimare $U(s)$ o $Q(s,a)$ con una **funzione parametrica** $U_\theta$ o $Q_\theta$, che riceve in ingresso una **rappresentazione** dello stato (ad esempio le coordinate $x,y$ nel labirinto) e **generalizza** agli stati mai visti. I parametri si imparano con la **discesa del gradiente stocastica** sull'errore TD al quadrato. Si ottiene la regola $\theta\leftarrow\theta+\alpha\,\delta\,\nabla_\theta U_\theta(s)$ (o la versione con $Q$ e il $\max$ per Q-learning).

---

## 1. Il problema delle tabelle
([[22_reinforcement_learning.pdf#page=32|slide 32]])

- Tutte le tecniche viste assumono una rappresentazione **tabellare** delle funzioni di utilità (di stati o di azioni).
- Le tabelle **non scalano** a spazi di stati grandi: Backgammon ha dell'ordine di $10^{20}$ stati, gli scacchi circa $10^{40}$, e uno stato fatto di pixel non si può nemmeno enumerare.
- Due problemi distinti:
  - **memoria**: la tabella non ci sta;
  - **generalizzazione**: ogni cella si impara solo visitando quello stato, e quasi tutti gli stati non verranno mai visitati.
- Soluzione: **function approximation**. Si approssima $U(s)$ o $Q(s,a)$ con una funzione **parametrizzata** $U_\theta(s)$ o $Q_\theta(s,a)$:
  - prende in ingresso una **rappresentazione dello stato** (feature), ad esempio le coordinate $x,y$ nel labirinto;
  - permette di **generalizzare** a stati mai visti: stati con feature simili ricevono utilità simili.

È lo stesso passaggio della parte supervisionata del corso: invece di memorizzare gli esempi si impara una funzione da un numero di parametri molto minore.

---

## 2. Due architetture
([[22_reinforcement_learning.pdf#page=33|slide 33]]–[[22_reinforcement_learning.pdf#page=34|34]], solo figure)

**Utilità di stato**: stato $s$ → feature $\phi(s)$ → modello → un numero, $U_\theta(s)$.

**Utilità delle azioni**, due varianti:
- $(s,a)$ in ingresso → un numero, $Q_\theta(s,a)$;
- $s$ in ingresso → **un'uscita per ogni azione**, $Q_\theta(s,a_1),\dots,Q_\theta(s,a_k)$. Così il $\max_a$ costa una sola valutazione del modello. È la scelta del DQN di DeepMind sui giochi Atari (non nelle slide).

Il modello può essere **lineare**, $U_\theta(s)=\theta^T\phi(s)$, oppure una **rete neurale** (deep reinforcement learning, vedi il modulo 2).

---

## 3. TD con approssimazione: utilità di stato
([[22_reinforcement_learning.pdf#page=35|slide 35]])

Si tratta il bersaglio TD come se fosse un'etichetta e si minimizza l'errore quadratico.

**Errore TD** per la transizione $s\to s'$:
$$
E(s,s')=\frac12\big(R(s)+\gamma U_\theta(s')-U_\theta(s)\big)^2
$$

**Gradiente** rispetto ai parametri (regola della catena, [[00a Prerequisiti Reinforcement Learning#8. Discesa del gradiente stocastica|prerequisiti §8]]):
$$
\nabla_\theta E(s,s')=\big(R(s)+\gamma U_\theta(s')-U_\theta(s)\big)\big(-\nabla_\theta U_\theta(s)\big)
$$

**Aggiornamento** con gradiente stocastico:
$$
\boxed{\;\theta\leftarrow\theta-\alpha\nabla_\theta E(s,s')=\theta+\alpha\big(R(s)+\gamma U_\theta(s')-U_\theta(s)\big)\nabla_\theta U_\theta(s)\;}
$$

**Lettura**: errore TD $\delta$ × direzione in cui $\theta$ fa crescere $U_\theta(s)$. Se $\delta>0$ (meglio del previsto) i parametri si spostano in modo da alzare $U_\theta(s)$, altrimenti da abbassarla. È la regola TD della nota 04 con $\nabla_\theta U_\theta(s)$ al posto dell'aggiornamento di una cella.

> [!note] Semi-gradiente (non nelle slide)
> Nel gradiente della slide si deriva solo $U_\theta(s)$: il bersaglio $R(s)+\gamma U_\theta(s')$ è trattato come una costante, anche se dipende da $\theta$. Il gradiente "vero" avrebbe un termine in più, $\gamma\nabla_\theta U_\theta(s')$. Questa scorciatoia si chiama **semi-gradient TD** ed è quella usata in pratica: funziona meglio, e nel caso **tabellare** coincide esattamente con la regola TD della nota 04.

**Caso tabellare come caso particolare**: se $\phi(s)$ è un vettore one-hot (un 1 nella posizione dello stato) e $U_\theta(s)=\theta^T\phi(s)$, allora $U_\theta(s)=\theta_s$ e $\nabla_\theta U_\theta(s)=\phi(s)$. L'aggiornamento tocca solo $\theta_s$ ed è identico a $U(s)\leftarrow U(s)+\alpha\delta$.

---

## 4. TD con approssimazione: Q-learning
([[22_reinforcement_learning.pdf#page=36|slide 36]])

Stessa costruzione con $Q_\theta$ e il bersaglio di Q-learning.

**Errore TD**:
$$
E((s,a),s')=\frac12\big(R(s)+\gamma\max_{a'\in A}Q_\theta(s',a')-Q_\theta(s,a)\big)^2
$$

**Gradiente**:
$$
\nabla_\theta E((s,a),s')=\big(R(s)+\gamma\max_{a'\in A}Q_\theta(s',a')-Q_\theta(s,a)\big)\big(-\nabla_\theta Q_\theta(s,a)\big)
$$

**Aggiornamento**:
$$
\boxed{\;\theta\leftarrow\theta+\alpha\big(R(s)+\gamma\max_{a'\in A}Q_\theta(s',a')-Q_\theta(s,a)\big)\nabla_\theta Q_\theta(s,a)\;}
$$

Per SARSA basta sostituire $\max_{a'}Q_\theta(s',a')$ con $Q_\theta(s',a')$, dove $a'$ è l'azione davvero scelta.

> [!warning] Convergenza (non nelle slide)
> Con le tabelle TD e Q-learning convergono. Con l'approssimazione **non sempre**. La combinazione di approssimazione, bootstrapping e apprendimento off-policy (la *deadly triad* di Sutton & Barto) può far divergere i parametri. Due trucchi del DQN per stabilizzare: l'**experience replay** (si salvano le transizioni e se ne riusano mini-batch casuali, così gli esempi sono meno correlati) e la **target network** (il bersaglio usa una copia di $\theta$ aggiornata di rado). Esempio storico di successo: **TD-Gammon** (Tesauro, anni '90), una rete neurale addestrata con TD che giocava a Backgammon a livello dei campioni.

---

## 5. Esempio - TD lineare
Corridoio, policy $(\rightarrow,\rightarrow)$, $\gamma=0.9$, $\alpha=0.1$. Feature: la posizione, $x(A)=1$ e $x(B)=2$. Modello:
$$
U_\theta(s)=\theta_0+\theta_1\,x(s),\qquad\nabla_\theta U_\theta(s)=\big(1,\ x(s)\big)
$$
Parto da $\theta=(0,0)$. Il terminale non è approssimato: $U(T)=R(T)=1$.

**Transizione $A\to B$**, $R(A)=-0.1$:
- $U_\theta(A)=0$, $U_\theta(B)=0$ → $\delta=-0.1+0.9\cdot0-0=-0.1$.
- $\theta\leftarrow(0,0)+0.1\cdot(-0.1)\cdot(1,1)=(-0.01,\ -0.01)$.

**Transizione $B\to T$**, $R(B)=-0.1$:
- $U_\theta(B)=-0.01-0.02=-0.03$ → $\delta=-0.1+0.9\cdot1-(-0.03)=0.83$.
- $\theta\leftarrow(-0.01,-0.01)+0.1\cdot0.83\cdot(1,2)=(0.073,\ 0.156)$.

Ora $U_\theta(A)=0.229$ e $U_\theta(B)=0.385$.

**Generalizzazione in azione**: l'ultimo aggiornamento riguardava solo $B$, eppure anche $U_\theta(A)$ è salita (da $-0.02$ a $0.229$), perché $A$ e $B$ condividono i parametri. Nel TD tabellare (nota 04 §6) $U(A)$ restava ferma finché non si ripassava da $A$. Le utilità vere $0.502$ e $0.710$ stanno su una retta ($\theta_0=0.293$, $\theta_1=0.209$), quindi qui il modello lineare può rappresentarle esattamente. In generale non è così, e l'approssimazione introduce un errore.

---

> [!question] Autoverifica
> 1. Perché servono approssimatori di funzione? → Le tabelle non scalano (memoria) e non generalizzano a stati mai visti.
> 2. Cosa prende in ingresso $U_\theta$? → Una rappresentazione (feature) dello stato, ad esempio le coordinate.
> 3. Scrivi la regola di aggiornamento TD con approssimazione. → $\theta\leftarrow\theta+\alpha(R(s)+\gamma U_\theta(s')-U_\theta(s))\nabla_\theta U_\theta(s)$.
> 4. E per Q-learning? → $\theta\leftarrow\theta+\alpha(R(s)+\gamma\max_{a'}Q_\theta(s',a')-Q_\theta(s,a))\nabla_\theta Q_\theta(s,a)$.
> 5. In che senso il caso tabellare è un caso particolare? → Con feature one-hot e modello lineare, $\nabla_\theta U_\theta(s)$ seleziona solo il parametro di $s$: è la regola TD classica.
