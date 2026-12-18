---
date: 2026/10/22
tags:
  - ML/modulo1
  - ML/parte2
  - ML/rl
Materia: "[[Machine Learning/Machine Learning]]"
---
# 02 – Utilità e policy ottima
Slide: [[22_reinforcement_learning.pdf#page=8|8]]–[[22_reinforcement_learning.pdf#page=13|13]] · Indice: [[00 Indice Reinforcement Learning]] · Prima: [[01 Setting e Markov Decision Process]] · Dopo: [[03 Bellman, value iteration e policy iteration]]

> [!abstract] In breve
> L'utilità si definisce su una **storia** di stati. Con orizzonte infinito e preferenze stazionarie restano due scelte: somma delle ricompense (**additive**) o somma **scontata** con $\gamma\in[0,1]$. Una **policy** $\pi$ dice cosa fare in ogni stato. La sua qualità è l'**utilità attesa** sulle storie che genera. La **policy ottima** $\pi^*$ massimizza l'utilità attesa e, con orizzonte infinito, è **stazionaria** (dipende solo dallo stato). L'**utilità di uno stato** $U^\pi(s)$ è l'utilità attesa partendo da $s$ e seguendo $\pi$. L'utilità vera è $U(s)=U^{\pi^*}(s)$, e da essa si ricava $\pi^*$ con un argmax a un passo. La forma di $\pi^*$ dipende molto dalla ricompensa $r$ degli stati non terminali.

---

## 1. Utilità sulle storie
([[22_reinforcement_learning.pdf#page=8|slide 8]])

- Una **storia** dell'ambiente è una sequenza di stati $[s_0,s_1,s_2,\dots]$.
- Le utilità si definiscono **sulle storie**, non sui singoli stati.
- **Orizzonte infinito**: nessun limite sul numero di passi. Con orizzonte finito $N$ la scelta migliore dipenderebbe anche da quanti passi mancano (con 2 passi rimasti conviene rischiare, con 100 no): la policy ottima sarebbe **non stazionaria**.
- **Preferenze stazionarie**: se preferisco una storia a un'altra al tempo $t$, la preferisco anche al tempo $t'$, purché partano dallo stesso stato. In pratica, il mio gusto per il futuro non cambia con il passare del tempo.

---

## 2. Additive e scontata
([[22_reinforcement_learning.pdf#page=9|slide 9]])

Sotto queste ipotesi ci sono due modi ragionevoli di definire l'utilità:

**Ricompense additive**
$$
U([s_0,s_1,s_2,\dots])=R(s_0)+R(s_1)+R(s_2)+\cdots
$$

**Ricompense scontate**
$$
U([s_0,s_1,s_2,\dots])=R(s_0)+\gamma R(s_1)+\gamma^2R(s_2)+\cdots=\sum_{t=0}^\infty\gamma^tR(s_t),\qquad\gamma\in[0,1]
$$

- $\gamma$ è il **fattore di sconto**: una ricompensa che arriva fra $t$ passi vale $\gamma^t$ volte una ricompensa immediata.
- $\gamma=1$ dà le ricompense additive. $\gamma$ vicino a 0 dà un agente **miope**, che guarda quasi solo la ricompensa immediata.
- Con $\gamma<1$ e ricompense limitate l'utilità è **sempre finita**: al massimo $R_{\max}/(1-\gamma)$ ([[00a Prerequisiti Reinforcement Learning#2. Serie geometrica|prerequisiti §2]]). Con $\gamma=1$ e una storia che non finisce mai l'utilità può essere infinita, e allora non si possono confrontare due policy che valgono entrambe $+\infty$.

Nota delle slide: si usano ricompense che dipendono solo dallo stato (di arrivo). Nel caso generale ogni termine sarebbe $R(s_t,a_t,s_{t+1})$.

Esempio: storia $[A,B,T]$ nel corridoio, $\gamma=0.9$: $U=-0.1+0.9(-0.1)+0.81\cdot1=-0.1-0.09+0.81=0.62$. Con la storia più lunga $[A,A,B,T]$: $-0.1-0.09-0.081+0.729=0.458$. Ogni passo in più costa sia la ricompensa $r$ sia lo sconto sul $+1$ finale.

---

## 3. Policy e policy ottima
([[22_reinforcement_learning.pdf#page=10|slide 10]])

- Una **policy** $\pi$ specifica completamente quale azione fare in ogni stato: $\pi:S\to A$.
- L'**utilità attesa** di una policy è l'utilità della storia, presa in **valore atteso** su tutte le storie possibili che la policy genera (le storie sono casuali per via delle transizioni stocastiche).
- Una **policy ottima** $\pi^*$ massimizza l'utilità attesa.
- Con **orizzonte infinito** le policy ottime sono **stazionarie**: dipendono solo dallo stato corrente, non dal tempo. Il motivo: da uno stato $s$ il futuro "sembra" sempre uguale, qualunque sia l'istante.

---

## 4. Come cambia la policy ottima al variare di r
([[22_reinforcement_learning.pdf#page=11|slide 11]]–[[22_reinforcement_learning.pdf#page=12|12]], figura di Russell & Norvig)

Nella griglia 4×3 con ricompense **additive**, si varia la ricompensa $r$ degli stati non terminali. Frecce = azione migliore.

| $r$ | Comportamento ottimo |
|---|---|
| $r<-1.6284$ | Muoversi costa così tanto che conviene uscire **il prima possibile**, anche dal $-1$: vivere è peggio che morire. |
| $-0.4278<r<-0.0850$ | Strada **più breve** verso il $+1$, anche passando vicino al $-1$ e accettando il rischio. |
| $r=-0.04$ (figura principale) | Via lunga e sicura dal basso a sinistra; da (3,1) si va a sinistra per stare lontani dal $-1$. |
| $-0.0221<r<0$ | Muoversi costa pochissimo: si evita il $-1$ **a ogni costo**, anche "sbattendo" contro il muro (azione che non muove ma non rischia di scivolare nel $-1$). |
| $r>0$ | Ogni passo **guadagna**: la policy ottima è **non uscire mai**, stare lontano da entrambi gli stati terminali. |

Policy ottima per $r=-0.04$ (verificata con value iteration, $\gamma=1$):

```
 3 |  →  |  →  |  →  | +1  |
 2 |  ↑  |#####|  ↑  | -1  |
 1 |  ↑  |  ←  |  ←  |  ←  |
      1     2     3     4
```

> [!tip] La lezione del caso $r>0$
> Con ricompense additive e $r>0$ l'utilità di "girare per sempre" è $+\infty$, e tutte le policy che non escono valgono uguale. È proprio il caso in cui servono le **ricompense scontate**: con $\gamma<1$ i valori sono finiti e confrontabili (lo vedremo nel corridoio in [[03 Bellman, value iteration e policy iteration#8. Esempio - ricompensa positiva|03 §8]]).

Le soglie esatte non vanno ricordate: basta saper spiegare **perché** la policy cambia. È un equilibrio tra il costo $r$ di ogni passo in più e il rischio di finire nel $-1$.

---

## 5. Utilità di uno stato
([[22_reinforcement_learning.pdf#page=13|slide 13]])

L'**utilità di uno stato** sotto la policy $\pi$ è l'utilità scontata attesa partendo da $s$ e seguendo $\pi$:
$$
\boxed{\;U^\pi(s)=E_\pi\Big[\sum_{t=0}^\infty\gamma^tR(S_t)\ \Big|\ S_0=s\Big]\;}
$$
dove $S_t$ è lo stato (casuale) raggiunto dopo $t$ passi seguendo $\pi$ da $S_0=s$.

L'**utilità vera** di uno stato è quella sotto una policy ottima:
$$
U(s)=U^{\pi^*}(s)
$$
Nota: $U(s)$ e $R(s)$ sono cose diverse. $R(s)$ è la ricompensa **a breve termine** di essere in $s$, $U(s)$ è quella **a lungo termine** da $s$ in poi.

**Dall'utilità alla policy.** Se conosco $U$, la policy ottima sceglie l'azione che porta nello stato successivo con utilità attesa massima:
$$
\boxed{\;\pi^*(s)=\arg\max_{a\in A}\sum_{s'\in S}p(s'\mid s,a)\,U(s')\;}
$$
Basta guardare **un passo avanti**: tutto il futuro è già riassunto in $U(s')$. $R(s)$ e $\gamma$ non compaiono perché sono uguali per tutte le azioni e non cambiano l'argmax.

### Esempio - utilità del corridoio
Le utilità vere (calcolate in [[03 Bellman, value iteration e policy iteration|03]]) sono $U(A)=0.5017$, $U(B)=0.7103$, $U(T)=1$. Verifico che diano $\pi^*=\rightarrow$:

| Stato | $\sum p\,U$ con $\rightarrow$ | $\sum p\,U$ con $\leftarrow$ | $\pi^*$ |
|---|---|---|---|
| $A$ | $0.8\cdot0.7103+0.2\cdot0.5017=0.669$ | $0.8\cdot0.5017+0.2\cdot0.7103=0.543$ | $\rightarrow$ |
| $B$ | $0.8\cdot1+0.2\cdot0.5017=0.900$ | $0.8\cdot0.5017+0.2\cdot1=0.601$ | $\rightarrow$ |

E i numeri tornano: $U(B)=R(B)+\gamma\cdot0.900=-0.1+0.81=0.710$. ✓

Utilità vere della griglia 4×3 con $r=-0.04$, $\gamma=1$ (Russell & Norvig, ricalcolate):

```
 3 | 0.812 | 0.868 | 0.918 |  +1   |
 2 | 0.762 | ##### | 0.660 |  -1   |
 1 | 0.705 | 0.655 | 0.611 | 0.388 |
       1       2       3       4
```

Le utilità salgono man mano che ci si avvicina al $+1$ e scendono vicino al $-1$. Da (3,1): UP vale $0.8\cdot0.660+0.1\cdot0.655+0.1\cdot0.388=0.632$ (su, oppure di lato verso (2,1) o (4,1)); LEFT vale $0.8\cdot0.655+0.1\cdot0.660+0.1\cdot0.611=0.651$ (a sinistra, oppure su, oppure giù contro il bordo restando in (3,1)). Vince LEFT, come nella figura.

---

> [!question] Autoverifica
> 1. Perché con orizzonte infinito si usa lo sconto? → Con $\gamma<1$ l'utilità è finita ($\le R_{\max}/(1-\gamma)$), quindi le policy sono confrontabili anche se non terminano mai.
> 2. Cosa vuol dire che la policy ottima è stazionaria? → Dipende solo dallo stato, non dal tempo; vale con orizzonte infinito.
> 3. Differenza tra $R(s)$ e $U(s)$? → $R$ è la ricompensa immediata nello stato, $U$ è l'utilità scontata attesa da $s$ in poi seguendo la policy ottima.
> 4. Come si ricava $\pi^*$ da $U$? → $\pi^*(s)=\arg\max_a\sum_{s'}p(s'\mid s,a)U(s')$.
> 5. Con $r>0$ nella griglia, cosa fa l'agente ottimo? → Evita gli stati terminali per continuare a raccogliere ricompense.
