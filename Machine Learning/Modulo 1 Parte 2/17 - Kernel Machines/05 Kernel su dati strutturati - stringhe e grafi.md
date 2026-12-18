---
date: 2026/10/15
tags:
  - ML/modulo1
  - ML/parte2
  - ML/kernel
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Kernel su dati strutturati: stringhe e grafi
Slide: [[17_kernel_machines.pdf#page=17|17]]–[[17_kernel_machines.pdf#page=24|24]] · Indice: [[00 Indice Kernel Machines]] · Prima: [[04 Kernel di base - lineare, polinomiale, Gaussiano]] · Dopo: [[06 Appendice - Gaussian Process regression]] · Ripasso: [[99 Formulario e domande Kernel Machines]]

> [!abstract] In breve
> Un kernel è solo una funzione di similarità p.d.: gli oggetti **non devono essere vettori**. Si possono confrontare sequenze, alberi, grafi, purché la similarità sia un prodotto scalare in qualche spazio. Il modo più semplice per garantirlo è definire una $\Phi$ esplicita che **conta sottostrutture** e calcolare il prodotto scalare in modo efficiente. **Spectrum kernel**: conta i $k$-grammi in comune tra due stringhe. **Weisfeiler–Lehman**: rietichetta iterativamente i nodi di un grafo con l'etichetta del nodo più quelle dei vicini, poi confronta gli istogrammi delle etichette.

---

## 1. Kernel su strutture
([[17_kernel_machines.pdf#page=17|slide 17]])

- I kernel sono **generalizzazioni del prodotto scalare a domini arbitrari**.
- Si possono progettare kernel su **oggetti strutturati**: sequenze, alberi, grafi.
- L'idea: una funzione su coppie che misuri la **similarità** tra due oggetti.
- Per essere un kernel valido deve soddisfare le **condizioni p.d.** ([[03 Kernel validi - Gram e positive definiteness#4. Kernel definiti positivi|nota 03 §4]]).

### Match (delta) kernel
$$
k_\delta(x,x')=\delta(x,x')=\begin{cases}1&\text{se }x=x'\\0&\text{altrimenti}\end{cases}
$$
- il kernel più semplice sulle strutture;
- $x$ **non è in grassetto**: non deve essere un vettore;
- è valido: $\Phi(x)$ è il vettore indicatore (one-hot) dell'oggetto $x$ nell'insieme di tutti gli oggetti possibili, e $\Phi(x)^T\Phi(x')=1$ solo se coincidono.

È troppo rigido da solo (due sequenze che differiscono di una lettera hanno similarità 0), ma è il **mattone** dei kernel che seguono: si applica alle **parti** degli oggetti e si somma.

---

## 2. Kernel su sequenze - spectrum kernel
([[17_kernel_machines.pdf#page=18|slide 18]])

- Lo **spazio delle feature** è quello di **tutti i possibili $k$-grammi**: una coordinata per ogni stringa di lunghezza $k$ sull'alfabeto $\Sigma$, cioè $\lvert\Sigma\rvert^k$ coordinate.
- $\Phi_u(s)$ = numero di occorrenze del $k$-gramma $u$ in $s$. Il kernel:
$$
k(s,t)=\sum_{u\in\Sigma^k}\Phi_u(s)\,\Phi_u(t)
$$
- Esiste una procedura efficiente basata sui **suffix tree** che calcola il kernel **senza costruire esplicitamente** le feature map, in tempo lineare nella lunghezza delle stringhe.

> [!note] "Subsequences"
> La slide dice "subsequences", ma i $k$-grammi sono sottostringhe **contigue**. (Esistono anche kernel su sottosequenze non contigue, con penalità per i buchi: fuori programma.)

### Esempi
**$k=2$, $s=\text{ABAB}$, $t=\text{BABA}$.**

| 2-gramma | in ABAB | in BABA | prodotto |
|---|---|---|---|
| AB | 2 | 1 | 2 |
| BA | 1 | 2 | 2 |
| AA, BB | 0 | 0 | 0 |

$k(s,t)=4$. Per confronto $k(s,s)=2^2+1^2=5$.

**$k=3$, $s=\text{GATTACA}$, $t=\text{TACAT}$.** 3-grammi di $s$: GAT, ATT, TTA, TAC, ACA; di $t$: TAC, ACA, CAT. In comune TAC e ACA, una volta ciascuno: $k(s,t)=2$.

Anche senza suffix tree il calcolo è facile: si contano i $k$-grammi di ciascuna stringa in una tabella hash e si sommano i prodotti sulle chiavi comuni, $O(k(\lvert s\rvert+\lvert t\rvert))$. Le $\lvert\Sigma\rvert^k$ coordinate ($20^5=3.2$ milioni per le proteine con $k=5$) non vengono mai toccate: quelle a zero non contribuiscono.

---

## 3. Kernel su grafi - Weisfeiler–Lehman
([[17_kernel_machines.pdf#page=19|slide 19]])

- kernel efficiente per **grafi grandi**;
- si basa su (un'approssimazione del) **test di isomorfismo di Weisfeiler–Lehman**;
- definisce una **famiglia** di kernel su grafi.

### Il test di isomorfismo WL
([[17_kernel_machines.pdf#page=20|slide 20]])

Input: $G=(V,E)$ e $G'=(V',E')$ con $n=\lvert V\rvert=\lvert V'\rvert$ nodi, etichette $l(v)$. Sia $L(G)=\{l(v)\mid v\in V\}$ il multiinsieme delle etichette, e supponiamo $L(G)=L(G')$ (altrimenti sono già diversi). $\text{label}(s)$ è una funzione che assegna un'**etichetta nuova e unica** a ogni stringa (un dizionario **condiviso** tra i due grafi).

1. $l_0(v)=l(v)$ per ogni $v$.
2. Per $i=1,\dots,n-1$:
   1. per ogni nodo $v$ di $G$ e $G'$:
   2. $M_i(v)=\{l_{i-1}(u)\mid u\in\mathcal N(v)\}$ — il multiinsieme delle etichette dei **vicini**;
   3. **ordina** le etichette di $M_i(v)$ e concatenale in una stringa $s_i(v)$;
   4. $l_i(v)=\text{label}\big(l_{i-1}(v)\circ s_i(v)\big)$ ($\circ$ = concatenazione): nuova etichetta = **compressione** di "etichetta mia + etichette dei vicini";
   5. se $L_i(G)\ne L_i(G')$: **Fail** (sicuramente non isomorfi).
3. **Pass**.

Note (non nelle slide):
- l'**ordinamento** serve perché i vicini non hanno un ordine: due nodi con gli stessi vicini in ordine diverso devono avere la stessa stringa;
- dopo $i$ iterazioni l'etichetta $l_i(v)$ riassume il **sottoalbero di altezza $i$** radicato in $v$ (tutto ciò che si vede da $v$ in $i$ passi);
- **Fail è certo, Pass no**: esistono grafi non isomorfi che il test non distingue (per esempio due grafi regolari con lo stesso grado e etichette uguali: tutti i nodi ricevono sempre la stessa etichetta). Per questo è un'**approssimazione** del test di isomorfismo.

### Esempio della slide
([[17_kernel_machines.pdf#page=21|slide 21]]–[[17_kernel_machines.pdf#page=22|22]])

Due grafi con 6 nodi etichettati 1–6 ($L_0$ uguale):
- $G$: archi 6–2, 6–3, 6–1, 3–1, 1–4, 1–5;
- $G'$: archi 6–5, 6–3, 6–1, 3–1, 1–4, 1–2, 4–2, 5–2.

**Passo 1 – stringhe** $l_0(v),\ s_1(v)$ (etichetta, poi vicini ordinati):

| nodo | in $G$ | in $G'$ |
|---|---|---|
| 1 | 1,3456 | 1,2346 |
| 2 | 2,6 | 2,14 (*) |
| 3 | 3,16 | 3,16 |
| 4 | 4,1 | 4,12 |
| 5 | 5,1 | 5,26 |
| 6 | 6,123 | 6,135 |

(*) Nella slide 21 c'è "2,14", ma dal disegno il nodo 2 di $G'$ è collegato anche a 5, quindi la stringa corretta sarebbe "2,145". Non cambia nulla: resta un'etichetta presente solo in $G'$.

**Passo 2 – rietichettatura** (dizionario comune, nuove etichette da 7 in poi):

| stringa | → | stringa | → |
|---|---|---|---|
| 2,6 | 7 | 5,26 | 13 |
| 4,1 | 8 | 6,123 | 14 |
| 5,1 | 9 | 6,135 | 15 |
| 2,14 | 10 | 1,2346 | 16 |
| 4,12 | 11 | 1,3456 | 17 |
| 3,16 | 12 | | |

$L_1(G)=\{7,8,9,12,14,17\}$, $L_1(G')=\{10,11,12,13,15,16\}$: diversi → **Fail**, i grafi non sono isomorfi. (Si vedeva già: $G$ ha 6 archi, $G'$ 8.)

---

## 4. Il kernel di Weisfeiler–Lehman
([[17_kernel_machines.pdf#page=23|slide 23]])

Sia $\{G_0,G_1,\dots,G_h\}=\{(V,E,l_0),(V,E,l_1),\dots,(V,E,l_h)\}$ la sequenza di grafi ottenuta da $G$: **stessa struttura**, cambiano solo le etichette (quelle della $i$-esima iterazione WL). Sia $k$ un qualsiasi kernel su grafi (il **kernel base**). Il kernel WL è
$$
\boxed{\;k_{WL}^h(G,G')=\sum_{i=0}^hk(G_i,G'_i)\;}
$$
- $h$ = numero di iterazioni = profondità dei sottoalberi considerati;
- è valido perché somma di kernel validi ([[03 Kernel validi - Gram e positive definiteness#6. Proprietà di chiusura|nota 03 §6]]);
- qui **non** si cerca di decidere l'isomorfismo: si usano le etichette prodotte dal test come **feature**. Il numero di nodi dei due grafi può essere diverso.

---

## 5. WL subtree kernel - esempio
([[17_kernel_machines.pdf#page=24|slide 24]])

Kernel base più semplice: **contare le etichette in comune**. Per ogni grafo si costruisce il vettore $\Phi(G)$ dei **conteggi di ogni etichetta**, su tutte le iterazioni $0,\dots,h$; il kernel è il prodotto scalare. Equivale a usare come base $k(G_i,G'_i)=\sum_{v\in V}\sum_{v'\in V'}\delta\big(l_i(v),l_i(v')\big)$ (delta kernel sulle coppie di nodi).

Esempio con $h=1$ (etichette 1–17):
$$
\begin{aligned}
\Phi(G)&=(1,1,1,1,1,1,\ \ 1,1,1,0,0,1,0,1,0,0,1)\\
\Phi(G')&=(1,1,1,1,1,1,\ \ 0,0,0,1,1,1,1,0,1,1,0)
\end{aligned}
$$
(le prime 6 componenti sono le etichette originali, le altre 11 quelle dell'iterazione 1.)
$$
k_{WL}^1(G,G')=\underbrace{6}_{i=0:\ \text{etichette }1\ldots6}+\underbrace{1}_{i=1:\ \text{etichetta }12}=7
$$
L'unico "sottoalbero di altezza 1" in comune è $12=$ "nodo 3 con vicini 1 e 6". Per confronto $k_{WL}^1(G,G)=6+6=12$: con la normalizzazione $k/\sqrt{k(G,G)k(G',G')}=7/12\approx0.58$.

### Perché è efficiente (non nelle slide)
Ogni iterazione costa $O(\lvert E\rvert)$ (ogni nodo legge i vicini) più l'ordinamento; $h$ iterazioni: $O(h\,\lvert E\rvert)$ per grafo, **lineare** nella dimensione. I vettori $\Phi$ sono sparsi: il prodotto scalare costa quanto il numero di etichette diverse. Per $N$ grafi si calcolano tutte le $\Phi$ una volta e poi la Gram.

> [!question] Autoverifica
> 1. Il delta kernel è valido? Che feature map ha? → Sì, one-hot dell'oggetto.
> 2. Calcola lo spectrum kernel con $k=1$ tra "ABAB" e "BABA". → conteggi (A:2,B:2) per entrambe: $2\cdot2+2\cdot2=8$.
> 3. Se il test WL restituisce Pass, i grafi sono isomorfi? → Non necessariamente.
> 4. Che cosa rappresenta l'etichetta $l_2(v)$? → il sottoalbero di altezza 2 radicato in $v$ (i vicini e i vicini dei vicini, con etichette).
> 5. Perché il dizionario $\text{label}(\cdot)$ deve essere condiviso tra i grafi? → altrimenti la stessa struttura locale avrebbe etichette diverse nei due grafi e i conteggi non sarebbero confrontabili.
