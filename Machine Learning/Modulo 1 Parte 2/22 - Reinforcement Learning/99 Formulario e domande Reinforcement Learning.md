---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
  - formulario
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame: Reinforcement Learning
Indice: [[00 Indice Reinforcement Learning]] · Slide: [[22_reinforcement_learning.pdf]]

## Formule
### MDP e utilità

| Cosa | Formula | Nota |
|---|---|---|
| MDP | $S$, $S_G\subset S$, $A$, $P(s'\mid s,a)$, $R(s,a,s')$ (slide: $R(s)$) | [[01 Setting e Markov Decision Process\|01]] |
| Additive | $U([s_0,s_1,\dots])=R(s_0)+R(s_1)+\cdots$ | [[02 Utilità e policy ottima\|02]] |
| Scontata | $U([s_0,s_1,\dots])=\sum_t\gamma^tR(s_t)$, $\gamma\in[0,1]$ | 02 |
| Limite | $\lvert U\rvert\le R_{\max}/(1-\gamma)$ | 02 |
| Utilità di uno stato | $U^\pi(s)=E_\pi\big[\sum_t\gamma^tR(S_t)\mid S_0=s\big]$, $U(s)=U^{\pi^*}(s)$ | 02 |
| Policy da $U$ | $\pi^*(s)=\arg\max_a\sum_{s'}p(s'\mid s,a)U(s')$ | 02 |

### Pianificazione (modello noto)

| Cosa | Formula | Nota |
|---|---|---|
| Bellman | $U(s)=R(s)+\gamma\max_a\sum_{s'}p(s'\mid s,a)U(s')$ | [[03 Bellman, value iteration e policy iteration\|03]] |
| Value iteration | $U_{i+1}(s)\leftarrow R(s)+\gamma\max_a\sum_{s'}p(s'\mid s,a)U_i(s')$, da $U_0=0$ | 03 |
| Contrazione | $\lVert BU-BU'\rVert_\infty\le\gamma\lVert U-U'\rVert_\infty$ | 03 §5 |
| Policy evaluation | $U_i(s)=R(s)+\gamma\sum_{s'}p(s'\mid s,\pi_i(s))U_i(s')$ (lineare); $U=(I-\gamma P_\pi)^{-1}R$ | 03 |
| Policy improvement | $\pi_{i+1}(s)\leftarrow\arg\max_a\sum_{s'}p(s'\mid s,a)U_i(s')$ | 03 |

### Apprendimento (modello ignoto)

| Cosa | Formula | Nota |
|---|---|---|
| ADP, modello | $p(s'\mid s,a)\leftarrow N_{s'\mid sa}/N_{sa}$ | [[04 Agente passivo - ADP e TD\|04]] |
| TD | $U(s)\leftarrow U(s)+\alpha\big(R(s)+\gamma U(s')-U(s)\big)$ | 04 |
| Errore TD | $\delta=R(s)+\gamma U(s')-U(s)$ | 04 |
| ADP greedy | $U(s)=R(s)+\gamma\max_a\sum_{s'}\hat p(s'\mid s,a)U(s')$ | [[05 Agente attivo ed esplorazione\|05]] |
| ε-greedy | casuale con prob. $\epsilon$, altrimenti $\arg\max$ | 05 |
| Esplorazione ottimista | $U^+(s)=R(s)+\gamma\max_af\big(\sum_{s'}p(s'\mid s,a)U^+(s'),N_{sa}\big)$; $f$ ↑ in $u$, ↓ in $n$ | 05 |
| $f$ di R&N | $f(u,n)=R^+$ se $n<N_e$, altrimenti $u$ | 05 |
| Policy da $Q$ | $\pi^*(s)=\arg\max_aQ(s,a)$ | [[06 SARSA e Q-learning\|06]] |
| $Q$ e $U$ | $Q(s,a)=R(s)+\gamma\sum_{s'}p(s'\mid s,a)U(s')$, $U(s)=\max_aQ(s,a)$ | 06 |
| SARSA | $Q(s,a)\leftarrow Q(s,a)+\alpha\big(r+\gamma Q(s',a')-Q(s,a)\big)$, $a'\sim\pi_\epsilon(s')$ | 06 |
| Q-learning | $Q(s,a)\leftarrow Q(s,a)+\alpha\big(r+\gamma\max_{a'}Q(s',a')-Q(s,a)\big)$ | 06 |

### Function approximation

| Cosa | Formula | Nota |
|---|---|---|
| Errore (stato) | $E(s,s')=\frac12\big(R(s)+\gamma U_\theta(s')-U_\theta(s)\big)^2$ | [[07 Function approximation\|07]] |
| Update (stato) | $\theta\leftarrow\theta+\alpha\big(R(s)+\gamma U_\theta(s')-U_\theta(s)\big)\nabla_\theta U_\theta(s)$ | 07 |
| Errore (azione) | $E((s,a),s')=\frac12\big(R(s)+\gamma\max_{a'}Q_\theta(s',a')-Q_\theta(s,a)\big)^2$ | 07 |
| Update (azione) | $\theta\leftarrow\theta+\alpha\big(R(s)+\gamma\max_{a'}Q_\theta(s',a')-Q_\theta(s,a)\big)\nabla_\theta Q_\theta(s,a)$ | 07 |
| Lineare | $U_\theta(s)=\theta^T\phi(s)$, $\nabla_\theta U_\theta(s)=\phi(s)$ | 07 |

### Mappa dei metodi

| Metodo | Modello? | Impara | Costo per passo |
|---|---|---|---|
| Value iteration | sì | $U^*$ | $O(\lvert S\rvert^2\lvert A\rvert)$ per sweep |
| Policy iteration | sì | $\pi^*$ | $O(\lvert S\rvert^3)$ per valutazione |
| ADP | lo stima | $U^\pi$ (o $U^*$ se greedy) | alto |
| TD | no | $U^\pi$ | $O(1)$ |
| SARSA | no | $Q^{\pi_\epsilon}$ (on-policy) | $O(1)$ |
| Q-learning | no | $Q^*$ (off-policy) | $O(\lvert A\rvert)$ per il max |

---

## Domande d'esame (orale)

> [!question]- Definisci un Markov Decision Process.
> Stati $S$, stati terminali $S_G\subset S$, azioni $A$, modello di transizione $P(s'\mid s,a)$, ricompensa $R(s,a,s')$ (nelle slide $R(s)$). "Markov": il prossimo stato dipende solo da stato e azione correnti. → [[01 Setting e Markov Decision Process#3. Markov Decision Process|01 §3]]

> [!question]- Quali sono le difficoltà specifiche del RL rispetto al supervised learning?
> Nessuna etichetta, solo una ricompensa scalare; ricompensa **ritardata** (credit assignment); compromesso **esplorazione/sfruttamento**; i dati dipendono dalle azioni dell'agente. → [[01 Setting e Markov Decision Process#1. Il setting|01 §1]]

> [!question]- Additive o scontate: perché lo sconto?
> Con orizzonte infinito la somma semplice può divergere, e due policy da $+\infty$ non si confrontano. Con $\gamma<1$ l'utilità è al massimo $R_{\max}/(1-\gamma)$. Esempio: con $r>0$ l'agente ottimo evita i terminali, e senza sconto ogni policy che non esce vale $\infty$. → [[02 Utilità e policy ottima#2. Additive e scontata|02 §2]]

> [!question]- Come cambia la policy ottima della griglia 4×3 al variare di r?
> $r$ molto negativo: uscire subito, anche dal $-1$. $r$ moderatamente negativo: strada più breve, accettando il rischio. $r$ appena negativo: evitare il $-1$ a ogni costo. $r>0$: non uscire mai. → [[02 Utilità e policy ottima#4. Come cambia la policy ottima al variare di r|02 §4]]

> [!question]- Scrivi l'equazione di Bellman. Perché non si risolve direttamente?
> $U(s)=R(s)+\gamma\max_a\sum_{s'}p(s'\mid s,a)U(s')$, una per stato. La soluzione è unica, ma il $\max$ rende il sistema non lineare. → [[03 Bellman, value iteration e policy iteration#1. L'equazione di Bellman|03 §1]]

> [!question]- Descrivi value iteration e spiega perché converge.
> $U_0=0$, poi Bellman update su tutti gli stati finché la variazione massima è sotto soglia; infine $\pi^*$ con l'argmax. Converge perché l'update è una contrazione di fattore $\gamma$: punto fisso unico, raggiunto da ogni inizializzazione. → [[03 Bellman, value iteration e policy iteration#2. Value iteration|03 §2]], [[03 Bellman, value iteration e policy iteration#5. Perché converge (non nelle slide)|§5]]

> [!question]- Descrivi policy iteration. Differenze con value iteration?
> Policy casuale; poi alterna valutazione (sistema lineare, perché l'azione è fissata e il $\max$ sparisce) e miglioramento (argmax a un passo), finché la policy non cambia. Pochi passi costosi contro molti passi economici; si ferma in un numero finito di passi con risultato esatto. → [[03 Bellman, value iteration e policy iteration#6. Policy iteration|03 §6]]

> [!question]- Agente passivo e attivo: che differenza c'è?
> Passivo: policy fissata, impara $U^\pi$ (policy evaluation con ambiente ignoto). Attivo: impara sia l'ambiente sia la policy ottima. → [[04 Agente passivo - ADP e TD#1. Conoscenza parziale|04 §1]]

> [!question]- Descrivi l'ADP.
> Segue $\pi$, conta $N_{sa}$ e $N_{s'|sa}$, stima $p(s'\mid s,a)=N_{s'|sa}/N_{sa}$ (massima verosimiglianza) e dopo ogni passo rilancia la policy evaluation. Accurato ma costoso. → [[04 Agente passivo - ADP e TD#2. Adaptive Dynamic Programming (ADP)|04 §2]]

> [!question]- Scrivi e spiega la regola TD. Confrontala con ADP.
> $U(s)\leftarrow U(s)+\alpha(R(s)+\gamma U(s')-U(s))$: se $s'$ fosse sempre il successore, $U(s)$ dovrebbe valere $R(s)+\gamma U(s')$, e ci si avvicina un po'. Niente modello, passi molto più economici, stesso risultato nel lungo periodo, convergenza più lenta. → [[04 Agente passivo - ADP e TD#4. Temporal difference: l'idea|04 §4]]

> [!question]- Perché un agente greedy impara una policy subottima? Come si rimedia?
> Non prova le azioni che oggi sembrano peggiori, quindi non ne migliora le stime (griglia: strada bassa invece della alta). Rimedi: ε-greedy, oppure ottimismo verso le coppie poco esplorate con $f(u,n)$ crescente in $u$ e decrescente in $n$. → [[05 Agente attivo ed esplorazione|05]]

> [!question]- Perché si impara Q(s,a) invece di U(s)?
> Con $U$ servirebbe il modello per scegliere l'azione; con $Q$ basta $\arg\max_aQ(s,a)$. → [[06 SARSA e Q-learning#1. Utilità delle azioni: la funzione Q|06 §1]]

> [!question]- SARSA contro Q-learning: algoritmi, differenze, quando usarli.
> SARSA: bersaglio $r+\gamma Q(s',a')$ con $a'$ ε-greedy, on-policy, policy prudente, addestramento stabile. Q-learning: bersaglio $r+\gamma\max_{a'}Q(s',a')$, off-policy, impara $Q^*$, può usare tracce di altre policy. Cliff walking: SARSA prende la strada sicura, Q-learning quella ottima lungo il burrone (ma ci cade durante l'addestramento). SARSA se l'esplorazione è pericolosa o l'ambiente è rumoroso; Q-learning se conta solo la policy finale e il rischio in training non importa. → [[06 SARSA e Q-learning#4. SARSA contro Q-learning|06 §4]]

> [!question]- Perché e come si usa la function approximation?
> Le tabelle non scalano ($10^{20}$ stati in Backgammon) e non generalizzano. Si usa $U_\theta(s)$ o $Q_\theta(s,a)$ su feature dello stato, addestrata con gradiente stocastico sull'errore TD al quadrato: $\theta\leftarrow\theta+\alpha\delta\nabla_\theta U_\theta(s)$. → [[07 Function approximation|07]]

---

## Esercizi veloci
1. Utilità scontata della storia $[A,B,B,T]$ con $R(A)=R(B)=-0.1$, $R(T)=1$, $\gamma=0.9$. → $-0.1-0.09-0.081+0.729=0.458$.
2. Ricompensa $-0.04$ per sempre con $\gamma=0.96$: quanto vale? → $-0.04/0.04=-1$.
3. Un Bellman update: $R(s)=-0.1$, $\gamma=0.9$; azione 1 porta in $s_1$ ($U=0.5$) con 0.8 e in $s_2$ ($U=0$) con 0.2; azione 2 porta in $s_2$ con certezza. $U(s)$? → $\max(0.4,\ 0)=0.4$, $U=-0.1+0.36=0.26$, azione 1.
4. TD: $U(s)=0.2$, $U(s')=0.5$, $R(s)=0$, $\gamma=1$, $\alpha=0.1$. → $\delta=0.3$, $U(s)=0.23$.
5. Q-learning e SARSA: $Q(s,a)=0$, $r=1$, $\gamma=0.5$, $\alpha=1$, $Q(s',\cdot)=(2,\ 4)$, l'ε-greedy sceglie $a'$ con $Q=2$. → SARSA: $1+0.5\cdot2=2$; Q-learning: $1+0.5\cdot4=3$.
6. ADP: $(s,a)$ provata 10 volte, 7 volte in $s_1$ e 3 in $s_2$. → $\hat p(s_1\mid s,a)=0.7$, $\hat p(s_2\mid s,a)=0.3$.
7. ε-greedy, $\epsilon=0.2$, 4 azioni, mossa casuale uniforme. Probabilità dell'azione greedy? → $0.8+0.2/4=0.85$; ognuna delle altre $0.05$.
8. TD lineare: $U_\theta(s)=\theta^T\phi(s)$, $\phi(s)=(1,3)$, $\theta=(0,0)$, $\delta=0.5$, $\alpha=0.1$. → $\theta=(0.05,\ 0.15)$.
