---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – SARSA e Q-learning
Slide: [[22_reinforcement_learning.pdf#page=26|26]]–[[22_reinforcement_learning.pdf#page=31|31]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[05 Agente attivo ed esplorazione]] · Dopo: [[07 Function approximation]]

> [!abstract] In breve
> Per scegliere un'azione a partire da $U(s)$ serve il modello $p(s'\mid s,a)$. Se invece si impara l'**utilità delle azioni** $Q(s,a)$, la policy è semplicemente $\pi^*(s)=\arg\max_aQ(s,a)$, senza nessun modello. Il TD si applica a $Q$ in due modi. **SARSA** (on-policy) aggiorna verso $r+\gamma Q(s',a')$, dove $a'$ è l'azione che la policy esplorativa farà davvero. **Q-learning** (off-policy) aggiorna verso $r+\gamma\max_{a'}Q(s',a')$, cioè verso l'azione greedy, anche se poi l'agente ne fa un'altra. Q-learning impara la policy ottima ed è più flessibile (può imparare da dati raccolti da chiunque). SARSA impara una policy più **prudente**, che tiene conto dei propri errori di esplorazione, e ha un addestramento più stabile. Esempio classico: il **cliff walking**.

---

## 1. Utilità delle azioni: la funzione Q
([[22_reinforcement_learning.pdf#page=26|slide 26]])

- La TD policy evaluation (nota 04) si può adattare per imparare una policy **ottima**.
- Se il TD impara un'utilità di **stato** $U(s)$, serve comunque un modello di transizione per ricavare la policy: $\pi(s)=\arg\max_a\sum_{s'}p(s'\mid s,a)U(s')$.
- Il TD si può invece applicare a una funzione di utilità delle **azioni** $Q(s,a)$: l'utilità di fare $a$ in $s$ e poi comportarsi in modo ottimo.
- La policy ottima è allora
$$
\boxed{\;\pi^*(s)=\arg\max_{a\in A}Q(s,a)\;}
$$
  e il modello non serve più.

### Relazioni tra $Q$ e $U$ (non nelle slide)
Con le ricompense sugli stati come nelle slide:
$$
Q(s,a)=R(s)+\gamma\sum_{s'}p(s'\mid s,a)\,U(s'),\qquad U(s)=\max_aQ(s,a)
$$
Sostituendo la seconda nella prima si ottiene la **Bellman per $Q$**:
$$
Q(s,a)=R(s)+\gamma\sum_{s'}p(s'\mid s,a)\max_{a'}Q(s',a')
$$
Q-learning è il TD costruito su questa equazione.

$Q^*$ del corridoio ($r=-0.1$, $\gamma=0.9$):

| $s$ | $Q(s,\rightarrow)$ | $Q(s,\leftarrow)$ | $\max=U(s)$ |
|---|---|---|---|
| $A$ | $-0.1+0.9\cdot0.669=0.502$ | $-0.1+0.9\cdot0.543=0.389$ | $0.502$ |
| $B$ | $-0.1+0.9\cdot0.900=0.710$ | $-0.1+0.9\cdot0.601=0.441$ | $0.710$ |

Con la tabella $Q$ in mano, la policy si legge riga per riga: il massimo è sempre in colonna $\rightarrow$.

Prezzo da pagare: la tabella ha $|S|\cdot|A|$ celle invece di $|S|$.

---

## 2. SARSA: TD on-policy
([[22_reinforcement_learning.pdf#page=27|slide 27]])

1. Loop:
   1. inizializza $s$;
   2. ripeti:
      1. ricevi la ricompensa $r$;
      2. scegli l'azione $a\leftarrow\pi_\epsilon(s)$;
      3. esegui $a$ e arrivi in $s'$;
      4. scegli l'azione successiva $a'\leftarrow\pi_\epsilon(s')$;
      5. aggiorna:
$$
\boxed{\;Q(s,a)\leftarrow Q(s,a)+\alpha\big(r+\gamma Q(s',a')-Q(s,a)\big)\;}
$$
   3. finché $s$ è terminale.

$\pi_\epsilon$ è una policy **ε-greedy** (o comunque non greedy) basata su $Q$ (nota 05).

Il nome viene dalla quintupla usata nell'aggiornamento: $(s,a,r,s',a')$, cioè **S**tate, **A**ction, **R**eward, **S**tate, **A**ction.

---

## 3. Q-learning: TD off-policy
([[22_reinforcement_learning.pdf#page=28|slide 28]])

Stessi passi di SARSA. Cambia solo l'aggiornamento:
$$
\boxed{\;Q(s,a)\leftarrow Q(s,a)+\alpha\big(r+\gamma\max_{a'\in A}Q(s',a')-Q(s,a)\big)\;}
$$
L'agente sceglie comunque $a'\leftarrow\pi_\epsilon(s')$ come prossima mossa da fare **davvero**, ma nel bersaglio usa il **massimo** su $a'$, cioè l'azione della policy greedy.

```
q_learning(alpha, gamma, eps):
    Q = {(s, a): 0 for s in S for a in A}
    loop over episodes:
        s = start state
        a = eps_greedy(Q, s, eps)
        repeat
            r = R(s)
            s_next = env.step(s, a)
            a_next = eps_greedy(Q, s_next, eps)          # azione che farò davvero
            target = r + gamma * max_b Q[s_next, b]       # Q-learning
            # target = r + gamma * Q[s_next, a_next]      # SARSA
            Q[s, a] += alpha * (target - Q[s, a])
            s, a = s_next, a_next
        until s is terminal
```

Una sola riga separa i due algoritmi.

---

## 4. SARSA contro Q-learning
([[22_reinforcement_learning.pdf#page=29|slide 29]])

- **SARSA è on-policy**: aggiorna $Q$ usando l'azione della **policy corrente** (quella esplorativa che sta seguendo).
- **Q-learning è off-policy**: aggiorna $Q$ usando l'azione della **policy greedy**, che **non** è la policy usata per esplorare.
- I metodi **off-policy** sono più **flessibili**: possono imparare perfino da tracce generate con una policy **sconosciuta** (ad esempio registrazioni di un esperto umano o di un altro agente).
- I metodi **on-policy** tendono ad avere un addestramento più **stabile** e a imparare una policy più **conservativa**.

### Cosa imparano davvero (non nelle slide)
- **Q-learning** stima $Q^*$, l'utilità della policy **ottima**, qualunque sia la policy esplorativa (purché provi tutte le coppie $(s,a)$ abbastanza spesso).
- **SARSA** stima $Q^{\pi_\epsilon}$, l'utilità della policy che **sta davvero eseguendo**, errori di esplorazione compresi. Se $\epsilon\to0$ nel tempo, converge anche lei a $Q^*$.

---

## 5. Esempio - lo stesso passo con i due metodi
Corridoio, $\alpha=0.5$, $\gamma=0.9$, $\epsilon$-greedy. Tabella corrente:

| | $\rightarrow$ | $\leftarrow$ |
|---|---|---|
| $A$ | $0.3$ | $0.1$ |
| $B$ | $0.6$ | $0.2$ |

L'agente è in $A$, riceve $r=-0.1$, fa $a=\rightarrow$ e arriva in $B$. Per **esplorazione** l'ε-greedy sceglie come prossima azione $a'=\leftarrow$.

- **SARSA**: bersaglio $r+\gamma Q(B,\leftarrow)=-0.1+0.9\cdot0.2=0.08$. Quindi $Q(A,\rightarrow)\leftarrow0.3+0.5(0.08-0.3)=0.19$.
- **Q-learning**: bersaglio $r+\gamma\max_{a'}Q(B,a')=-0.1+0.9\cdot0.6=0.44$. Quindi $Q(A,\rightarrow)\leftarrow0.3+0.5(0.44-0.3)=0.37$.

SARSA "punisce" $(A,\rightarrow)$ perché da $B$ l'agente farà davvero una mossa cattiva. Q-learning ignora la mossa esplorativa e valuta $B$ come se poi si giocasse in modo ottimo. Se $a'$ fosse stata l'azione greedy $\rightarrow$, i due aggiornamenti sarebbero **identici**.

---

## 6. Cliff walking
([[22_reinforcement_learning.pdf#page=30|slide 30]], esempio di Sutton & Barto)

```
 .  .  .  .  .  .  .  .  .  .  .  .     ← SARSA: strada sicura, lontana dal bordo
 .  .  .  .  .  .  .  .  .  .  .  .
 .  .  .  .  .  .  .  .  .  .  .  .     ← Q-learning: strada ottima, lungo il bordo
 S  C  C  C  C  C  C  C  C  C  C  G
```

- Griglia 4×12: partenza $S$ e obiettivo $G$ agli estremi della riga in basso. In mezzo c'è il **burrone** $C$.
- Ogni passo vale $-1$. Cadere nel burrone vale $-100$ e riporta alla partenza.
- Esplorazione ε-greedy con $\epsilon=0.1$ fisso.

Risultato:
- **Q-learning** impara la strada **ottima**, quella che costeggia il burrone (la più corta). Ma durante l'addestramento l'esplorazione ogni tanto lo fa **cadere**: la sua ricompensa online è **peggiore**.
- **SARSA** impara la strada **sicura**, più lunga e lontana dal bordo. Sa che con probabilità $\epsilon$ farà una mossa casuale, e vicino al burrone una mossa casuale può costare $-100$. La sua ricompensa online è **migliore**.

È il passo dell'esempio §5 in grande: SARSA include nel bersaglio il rischio delle proprie mosse esplorative, Q-learning no.

---

## 7. Quando usare quale
([[22_reinforcement_learning.pdf#page=31|slide 31]])

| SARSA è meglio quando | Q-learning è meglio quando |
|---|---|
| l'esplorazione può essere **pericolosa** (robot reale, burroni) | conta solo la performance di **puro sfruttamento** dopo l'addestramento |
| si preferisce imparare una policy **più sicura** | il **rischio durante l'addestramento** non è un problema (es. simulatore) |
| l'ambiente è molto **rumoroso** o avversario | l'ambiente è **deterministico** e prevedibile |

---

> [!question] Autoverifica
> 1. Perché imparare $Q(s,a)$ invece di $U(s)$? → Con $Q$ la policy è $\arg\max_aQ(s,a)$, senza bisogno del modello di transizione.
> 2. Scrivi le regole di aggiornamento di SARSA e Q-learning. → SARSA: $Q(s,a)\mathrel{+}=\alpha(r+\gamma Q(s',a')-Q(s,a))$; Q-learning: $Q(s,a)\mathrel{+}=\alpha(r+\gamma\max_{a'}Q(s',a')-Q(s,a))$.
> 3. Cosa significa on-policy/off-policy? → On-policy: il bersaglio usa l'azione della policy che si sta eseguendo. Off-policy: il bersaglio usa un'altra policy (la greedy).
> 4. Perché Q-learning può imparare da tracce di una policy sconosciuta? → Il suo bersaglio non dipende dall'azione davvero scelta dopo, solo dal $\max$ su $Q(s',\cdot)$.
> 5. Nel cliff walking chi prende la strada sicura e perché? → SARSA: valuta la policy ε-greedy, per cui vicino al burrone il rischio di una mossa casuale abbassa $Q$.
