---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Agente passivo: ADP e TD
Slide: [[22_reinforcement_learning.pdf#page=17|17]]–[[22_reinforcement_learning.pdf#page=22|22]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[03 Bellman, value iteration e policy iteration]] · Dopo: [[05 Agente attivo ed esplorazione]]

> [!abstract] In breve
> Value e policy iteration richiedono di conoscere ambiente, transizioni e ricompense. Di solito non è così, e la policy si impara **esplorando**. Primo passo: l'**agente passivo**, che segue una policy **fissata** $\pi$ e vuole stimarne le utilità $U^\pi$. L'**ADP** (Adaptive Dynamic Programming) stima il modello $p(s'\mid s,a)$ **contando** le transizioni osservate (massima verosimiglianza). Dopo ogni passo rilancia la policy evaluation: è preciso ma costoso. Il **TD** (temporal difference) non stima nessun modello. A ogni transizione $s\to s'$ sposta $U(s)$ un po' verso $R(s)+\gamma U(s')$: $U(s)\leftarrow U(s)+\alpha\big(R(s)+\gamma U(s')-U(s)\big)$. Ogni passo è economico; nel lungo periodo il risultato è lo stesso dell'ADP, ma serve più tempo per convergere.

---

## 1. Conoscenza parziale
([[22_reinforcement_learning.pdf#page=17|slide 17]])

- Value iteration e policy iteration assumono **conoscenza perfetta** di ambiente, modello di transizione e ricompense.
- Nella maggior parte dei casi alcuni di questi elementi **non sono noti**.
- Il reinforcement learning impara le policy **esplorando** lo spazio degli stati.
- Due versioni del problema, che ricalcano i due passi della policy iteration:
  - **policy evaluation**: la policy è data, si impara l'ambiente → **agente passivo** (questa nota);
  - **policy improvement**: si imparano sia la policy sia l'ambiente → **agente attivo** (note 05 e 06).

L'agente passivo esegue **episodi** (*trial*): parte da uno stato, segue $\pi$, osserva stati e ricompense finché arriva in uno stato terminale, poi ricomincia.

---

## 2. Adaptive Dynamic Programming (ADP)
([[22_reinforcement_learning.pdf#page=18|slide 18]]–[[22_reinforcement_learning.pdf#page=19|19]])

**Algoritmo**:
1. Loop (un episodio per giro):
   1. inizializza $s$;
   2. ripeti:
      1. ricevi la ricompensa $r$ e poni $R(s)=r$;
      2. scegli l'azione $a\leftarrow\pi(s)$;
      3. esegui $a$ e arrivi in $s'$;
      4. aggiorna i contatori: $N_{sa}\leftarrow N_{sa}+1$ e $N_{s'|sa}\leftarrow N_{s'|sa}+1$;
      5. aggiorna il modello di transizione: $p(s''\mid s,a)\leftarrow N_{s''|sa}/N_{sa}$ per ogni $s''\in S$;
      6. aggiorna la stima delle utilità: $U\leftarrow\text{POLICYEVALUATION}(\pi,U,p,R,\gamma)$;
      7. $s\leftarrow s'$ (implicito nelle slide);
   3. finché $s$ è terminale.

$N_{sa}$ conta quante volte ho fatto $a$ in $s$; $N_{s'|sa}$ quante volte, facendolo, sono finito in $s'$.

**Caratteristiche**:
- Fa una **stima di massima verosimiglianza** delle probabilità di transizione: è la frequenza relativa ([[00a Prerequisiti Reinforcement Learning#6. Stima per conteggio (massima verosimiglianza)|prerequisiti §6]]).
- Dopo ogni aggiornamento del modello chiama la **policy evaluation** standard (nota 03, §6) per aggiornare $U$. All'inizio $U$ è vuota.
- **Ogni passo è costoso**, perché risolve un intero sistema di equazioni (o fa molte iterazioni). Con tanti stati diventa impraticabile.

In pratica: ADP = "impara il modello, poi fai programmazione dinamica come se il modello stimato fosse vero". Usa al meglio i dati, perché i vincoli di Bellman legano tra loro tutte le utilità.

---

## 3. Esempio - ADP
Corridoio, $\pi=(\rightarrow,\rightarrow)$, $\gamma=0.9$. L'agente osserva tre episodi:

| Episodio | Storia |
|---|---|
| 1 | $A\to B\to T$ |
| 2 | $A\to A\to B\to T$ |
| 3 | $A\to B\to A\to B\to T$ |

**Ricompense** viste: $R(A)=R(B)=-0.1$, $R(T)=1$.

**Conteggi**:
- $(A,\rightarrow)$: 5 volte, di cui 4 verso $B$ e 1 rimasto in $A$ → $\hat p(B\mid A,\rightarrow)=0.8$, $\hat p(A\mid A,\rightarrow)=0.2$ (per caso, proprio i valori veri).
- $(B,\rightarrow)$: 4 volte, di cui 3 verso $T$ e 1 verso $A$ → $\hat p(T\mid B,\rightarrow)=0.75$, $\hat p(A\mid B,\rightarrow)=0.25$ (veri: $0.8$ e $0.2$).

**Policy evaluation** con il modello stimato:
$$
\begin{cases}U(A)=-0.1+0.9\big(0.8\,U(B)+0.2\,U(A)\big)\\ U(B)=-0.1+0.9\big(0.75\cdot1+0.25\,U(A)\big)\end{cases}
$$
Dalla seconda $U(B)=0.575+0.225\,U(A)$; sostituendo, $0.658\,U(A)=0.314$. Quindi $U(A)\approx0.477$ e $U(B)\approx0.682$, contro i valori veri $0.502$ e $0.710$. Con più episodi le frequenze si avvicinano a $0.8/0.2$ e le utilità a quelle vere.

> [!note] La policy non viene messa in discussione
> L'agente passivo stima solo le transizioni delle azioni che la policy usa: di $(A,\leftarrow)$ e $(B,\leftarrow)$ non sa nulla. Gli basta, perché deve solo valutare $\pi$.

---

## 4. Temporal difference: l'idea
([[22_reinforcement_learning.pdf#page=20|slide 20]])

- Si vuole **evitare** di rilanciare la policy evaluation a ogni passo.
- Si aggiorna l'utilità **localmente**, solo per lo stato appena lasciato.
- Si osserva la transizione da $s$ a $s'$. **Se** $s'$ fosse sempre il successore di $s$, l'utilità di $s$ dovrebbe essere
$$
U(s)=R(s)+\gamma U(s')
$$
- La regola TD sposta l'utilità un po' verso quella situazione:
$$
\boxed{\;U(s)\leftarrow U(s)+\alpha\big(\underbrace{R(s)+\gamma U(s')}_{\text{bersaglio TD}}-U(s)\big)\;}
$$
  dove $\alpha$ è un **learning rate** (eventualmente decrescente nel tempo).

La quantità $\delta=R(s)+\gamma U(s')-U(s)$ si chiama **errore TD**: è la differenza tra le stime dell'utilità in due istanti successivi (da qui *temporal difference*).
- $\delta>0$: la transizione è andata **meglio** del previsto → $U(s)$ sale.
- $\delta<0$: è andata **peggio** → $U(s)$ scende.

### Perché funziona (non nelle slide)
Il bersaglio $R(s)+\gamma U(s')$ è un **campione** dell'equazione di Bellman per la policy fissata. Il successore $s'$ arriva con probabilità $p(s'\mid s,\pi(s))$, quindi in media il bersaglio vale
$$
R(s)+\gamma\sum_{s'}p(s'\mid s,\pi(s))\,U(s')
$$
che è proprio il lato destro della policy evaluation. Il TD fa una **media incrementale** dei bersagli ([[00a Prerequisiti Reinforcement Learning#7. Media incrementale|prerequisiti §7]]). Le transizioni rare pesano poco perché capitano poco: non serve conoscere $p$. Il TD usa nel bersaglio la sua stessa stima $U(s')$: si dice che fa **bootstrapping**.

Sul learning rate: se $\alpha$ decresce in modo opportuno (ad esempio $\alpha=1/N(s)$, il numero di visite di $s$), $U$ converge a $U^\pi$. Con $\alpha$ costante $U$ oscilla attorno al valore vero, ma si adatta se l'ambiente cambia.

---

## 5. TD: algoritmo e caratteristiche
([[22_reinforcement_learning.pdf#page=21|slide 21]]–[[22_reinforcement_learning.pdf#page=22|22]])

1. Loop:
   1. inizializza $s$;
   2. ripeti:
      1. ricevi la ricompensa $r$;
      2. scegli l'azione $a\leftarrow\pi(s)$;
      3. esegui $a$ e arrivi in $s'$;
      4. aggiorna la stima locale: $U(s)\leftarrow U(s)+\alpha\big(r+\gamma U(s')-U(s)\big)$;
      5. $s\leftarrow s'$;
   3. finché $s$ è terminale.

```
td_policy_evaluation(pi, alpha, gamma):
    U = {s: 0 for s in S}
    loop over episodes:
        s = start state
        repeat
            r = R(s)                     # ricompensa ricevuta in s
            s_next = env.step(s, pi[s])
            U[s] += alpha * (r + gamma * U[s_next] - U[s])
            s = s_next
        until s is terminal              # per un terminale U[s] = R(s)
```

**Caratteristiche**:
- **Non serve un modello di transizione** per aggiornare le utilità (*model-free*).
- Ogni passo è **molto più veloce** dell'ADP: un solo aggiornamento invece di un sistema intero.
- Nel lungo periodo dà **lo stesso risultato** dell'ADP.
- Ci mette **più tempo a convergere**: ogni osservazione aggiorna un solo stato, mentre l'ADP propaga subito l'informazione a tutti gli stati.
- Si può vedere come un'**approssimazione grezza ma efficiente** dell'ADP.

---

## 6. Esempio - TD
Corridoio, $\pi=(\rightarrow,\rightarrow)$, $\alpha=0.5$, $\gamma=0.9$. Utilità iniziali $U(A)=U(B)=0$. Per il terminale uso $U(T)=R(T)=1$.

**Episodio 1**: $A\to B\to T$.
- $A\to B$: $\delta=-0.1+0.9\cdot0-0=-0.1$ → $U(A)=0+0.5(-0.1)=-0.05$.
- $B\to T$: $\delta=-0.1+0.9\cdot1-0=0.8$ → $U(B)=0+0.5\cdot0.8=0.4$.

**Episodio 2**: $A\to A\to B\to T$.
- $A\to A$ (scivolato): $\delta=-0.1+0.9(-0.05)-(-0.05)=-0.095$ → $U(A)=-0.05-0.0475=-0.0975$.
- $A\to B$: $\delta=-0.1+0.9\cdot0.4-(-0.0975)=0.3575$ → $U(A)=-0.0975+0.179=0.081$.
- $B\to T$: $\delta=-0.1+0.9-0.4=0.4$ → $U(B)=0.4+0.2=0.6$.

| Dopo | $U(A)$ | $U(B)$ |
|---|---|---|
| inizio | 0 | 0 |
| episodio 1 | $-0.05$ | $0.4$ |
| episodio 2 | $0.081$ | $0.6$ |
| valore vero | $0.502$ | $0.710$ |

Si vede la lentezza di propagazione: nel primo episodio $U(A)$ viene aggiornata **prima** che $U(B)$ abbia imparato qualcosa, quindi non riceve nulla del $+1$. L'informazione risale di uno stato per episodio. L'ADP, con gli stessi dati, era già vicino ai valori veri.

---

## 7. Riassunto e confronto
Esiste anche un terzo approccio passivo, la stima diretta (**Monte Carlo**, non nelle slide). Si fa la media delle utilità effettivamente osservate da ogni stato fino alla fine dell'episodio, senza bootstrapping e senza modello. Non sfrutta la struttura di Bellman, quindi converge ancora più lentamente.

| | ADP | TD | Monte Carlo |
|---|---|---|---|
| Modello $p(s'\mid s,a)$ | stimato con i conteggi | non serve | non serve |
| Aggiornamento | policy evaluation completa | un solo stato, verso $R+\gamma U(s')$ | a fine episodio, verso la somma osservata |
| Costo per passo | alto | bassissimo | basso |
| Dati necessari | pochi | di più | molti |
| Bootstrapping | sì (tramite il sistema) | sì | no |

---

> [!question] Autoverifica
> 1. Differenza tra agente passivo e attivo? → Il passivo ha una policy fissata e ne stima le utilità; l'attivo deve anche scegliere/imparare la policy.
> 2. Come stima il modello l'ADP? → Con le frequenze relative, $p(s'\mid s,a)=N_{s'|sa}/N_{sa}$: massima verosimiglianza.
> 3. Scrivi la regola TD e spiega il bersaglio. → $U(s)\leftarrow U(s)+\alpha(R(s)+\gamma U(s')-U(s))$; il bersaglio è l'utilità che $s$ avrebbe se $s'$ fosse sempre il suo successore.
> 4. Perché il TD non ha bisogno del modello? → Le transizioni arrivano con la loro frequenza vera: in media il bersaglio è il lato destro della Bellman per $\pi$.
> 5. Vantaggi e svantaggi di TD rispetto ad ADP? → Passi molto più economici e nessun modello; ma convergenza più lenta, stessa soluzione nel lungo periodo.
