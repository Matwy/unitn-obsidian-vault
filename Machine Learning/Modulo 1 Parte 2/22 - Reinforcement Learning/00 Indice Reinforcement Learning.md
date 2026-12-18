---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 22 – Reinforcement Learning

Slide: [[22_reinforcement_learning.pdf]] (37 slide) · Lezione precedente: [[00 Indice Clustering]] · Riferimenti: Russell & Norvig cap. 17 e 21, Sutton & Barto

> [!abstract] In una riga
> Un **agente** si muove tra gli **stati** di un ambiente facendo **azioni**. Ogni azione ha un esito incerto e porta una **ricompensa**. L'agente deve imparare una **policy** (quale azione fare in ogni stato) che massimizzi la ricompensa **totale scontata**, futuro compreso. Il modello formale è il **Markov Decision Process** (MDP). Se l'MDP è noto, la policy ottima si calcola risolvendo le **equazioni di Bellman** con **value iteration** o **policy iteration**. Se l'ambiente è ignoto, si impara esplorando. Nel caso passivo (policy data) si usano **ADP** e **TD**. Nel caso attivo l'agente deve bilanciare **esplorazione** e **sfruttamento** (ε-greedy) e impara la funzione $Q(s,a)$ con **SARSA** (on-policy) o **Q-learning** (off-policy). Quando gli stati sono troppi, $U$ e $Q$ si approssimano con una funzione parametrica addestrata per **discesa del gradiente** sull'errore TD.

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: il link `slide N` apre quella pagina del PDF.

> [!tip] Parti da qui
> Il cuore della lezione è **03** (Bellman, value iteration, policy iteration) e **06** (SARSA contro Q-learning). All'orale le domande più probabili sono: scrivi l'equazione di Bellman e spiega perché non si risolve direttamente; differenza tra value e policy iteration; regola di aggiornamento TD; differenza on-policy/off-policy con l'esempio del cliff walking. Le slide 3, 4, 33 e 34 sono solo figure.

| # | Argomento | Slide |
|---|---|---|
| 0 | [[00a Prerequisiti Reinforcement Learning]] | – |
| 1 | [[01 Setting e Markov Decision Process]] | 2–7 |
| 2 | [[02 Utilità e policy ottima]] | 8–13 |
| 3 | [[03 Bellman, value iteration e policy iteration]] | 14–16 |
| 4 | [[04 Agente passivo - ADP e TD]] | 17–22 |
| 5 | [[05 Agente attivo ed esplorazione]] | 23–25 |
| 6 | [[06 SARSA e Q-learning]] | 26–31 |
| 7 | [[07 Function approximation]] | 32–36 |
| ★ | [[99 Formulario e domande Reinforcement Learning]] | ripasso |

## Mappa della lezione
```mermaid
graph TD
  MDP[MDP: S, A, P, R<br/>01] --> UT[Utilità scontata<br/>policy ottima 02]
  UT --> BE[Equazione di Bellman<br/>03]
  BE -->|modello noto| VI[Value iteration<br/>03]
  BE -->|modello noto| PI[Policy iteration<br/>03]
  BE -->|modello ignoto,<br/>policy data| PAS[Agente passivo:<br/>ADP, TD 04]
  PAS -->|policy da imparare| ACT[Agente attivo:<br/>esplorazione 05]
  ACT --> Q[Q-function:<br/>SARSA, Q-learning 06]
  Q -->|troppi stati| FA[Function approximation<br/>07]
  PAS --> FA
```

## Lo schema in una tabella

| | Conosco $P$ e $R$? | Cosa imparo | Metodo |
|---|---|---|---|
| Pianificazione | sì | $U^*$ e $\pi^*$ | value iteration, policy iteration (03) |
| Agente passivo | no | $U^\pi$ di una policy fissata | ADP (stima $P$), TD (no modello) (04) |
| Agente attivo | no | $\pi^*$ | ADP greedy + esplorazione (05), SARSA, Q-learning (06) |
| Stati enormi | no | $U_\theta$, $Q_\theta$ | TD / Q-learning con gradiente (07) |

## Esempio che uso in tutti gli appunti (non nelle slide)
La griglia 4×3 delle slide è troppo grande per fare i conti a mano. Uso un **corridoio scivoloso** di tre celle:

```
 [ A ] [ B ] [ T ]
              +1
```

- Stati: $A$, $B$ e $T$, con $T$ **terminale**.
- Ricompense: $R(T)=+1$ e $R(A)=R(B)=r=-0.1$ (ogni passo costa un po').
- Azioni: $\rightarrow$ (destra) e $\leftarrow$ (sinistra).
- Transizioni: con probabilità $0.8$ ci si muove nella direzione voluta, con $0.2$ si **scivola** nella direzione opposta. Un passo contro il muro (sinistra da $A$) lascia in $A$.
- Sconto $\gamma=0.9$.

| $(s,a)$ | esiti |
|---|---|
| $(A,\rightarrow)$ | $B$ con $0.8$, $A$ con $0.2$ |
| $(A,\leftarrow)$ | $A$ con $0.8$, $B$ con $0.2$ |
| $(B,\rightarrow)$ | $T$ con $0.8$, $A$ con $0.2$ |
| $(B,\leftarrow)$ | $A$ con $0.8$, $T$ con $0.2$ |

Risultati (ricavati nei vari file):

| Cosa | Risultato | Dove |
|---|---|---|
| Utilità vere | $U(A)=0.5017$, $U(B)=0.7103$, $U(T)=1$; $\pi^*=(\rightarrow,\rightarrow)$ | [[02 Utilità e policy ottima#Esempio - utilità del corridoio\|02 §5]] |
| Value iteration | $U_1=(-0.1,-0.1)$, $U_2=(-0.19,\ 0.602)$, $U_3=(0.299,\ 0.586)$, ... | [[03 Bellman, value iteration e policy iteration#4. Esempio - value iteration\|03 §4]] |
| Policy iteration da $(\leftarrow,\leftarrow)$ | $U=(-0.569,-0.330)$ → migliora a $(\rightarrow,\rightarrow)$ → stabile in 2 iterazioni | [[03 Bellman, value iteration e policy iteration#7. Esempio - policy iteration\|03 §7]] |
| Con $r=+0.5$ | $\pi^*=(\leftarrow,\leftarrow)$: l'agente **evita** l'uscita | [[03 Bellman, value iteration e policy iteration#8. Esempio - ricompensa positiva\|03 §8]] |
| ADP su 3 episodi | $\hat p(T\mid B,\rightarrow)=0.75$, $U\approx(0.477,\ 0.682)$ | [[04 Agente passivo - ADP e TD#3. Esempio - ADP\|04 §3]] |
| TD, $\alpha=0.5$, 2 episodi | $U(A)$: $0\to-0.05\to0.081$; $U(B)$: $0\to0.4\to0.6$ | [[04 Agente passivo - ADP e TD#6. Esempio - TD\|04 §6]] |
| Un passo SARSA contro Q-learning | stesso dato, $Q(A,\rightarrow)$: $0.3\to0.19$ (SARSA) e $0.3\to0.37$ (Q-learning) | [[06 SARSA e Q-learning#5. Esempio - lo stesso passo con i due metodi\|06 §5]] |
| TD con $U_\theta(s)=\theta_0+\theta_1x(s)$ | dopo 2 passi $\theta=(0.073,\ 0.156)$ | [[07 Function approximation#5. Esempio - TD lineare\|07 §5]] |
