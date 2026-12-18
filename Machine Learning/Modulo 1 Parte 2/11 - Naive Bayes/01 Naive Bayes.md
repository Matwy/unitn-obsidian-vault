---
date: 2026/10/13
tags:
  - ML/modulo1
  - ML/parte2
  - ML/naive-bayes
Materia: "[[Machine Learning/Machine Learning]]"
---
# 01 – Naive Bayes
Slide: [[11_naive_bayes.pdf]] (9 slide) · Prerequisiti: [[00a Prerequisiti Naive Bayes]] · Prima: [[01 Learning Bayesian Networks]]

> [!abstract] In una riga
> Il Naive Bayes è un classificatore **MAP** ($y^*=\arg\max_y P(x\mid y)P(y)$) che rende trattabile $P(x\mid y)$ con un'ipotesi forte: **gli attributi sono indipendenti tra loro data la classe**, quindi $P(a_1,\dots,a_m\mid y)=\prod_j P(a_j\mid y)$. L'apprendimento è puro **conteggio**: prior = frazione di esempi per classe, $P(\text{valore}\mid\text{classe})$ = frequenza del valore negli esempi di quella classe (con pseudo-conteggi di Dirichlet per evitare gli zeri). Esempio classico: classificazione di testi con bag-of-words.

**Indice**
1. [[#1. Il setting - classificazione MAP]] (slide 2)
2. [[#2. L'ipotesi naive]] (slide 3)
3. [[#3. Il classificatore e il caso a distribuzione unica]] (slide 4)
4. [[#4. Apprendimento dei parametri]] (slide 5)
5. [[#5. Esempio - classificazione di testi]] (slide 6–8)
6. [[#6. Attributi con distribuzioni diverse]] (slide 9)
7. [[#7. Naive Bayes come rete bayesiana]] (non nelle slide)
8. [[#8. Formulario e domande d'esame]]

---

## 1. Il setting - classificazione MAP
([[11_naive_bayes.pdf#page=2|slide 2]])

- Ogni istanza $x$ è descritta da una **congiunzione di valori di attributi** $\langle a_1,\dots,a_m\rangle$ (es. $\langle$cielo = sole, vento = forte$\rangle$).
- La funzione target prende valori in un insieme **finito** $Y$ (le classi) → è un problema di **classificazione**.
- Si vuole predire il valore target **MAP** data l'istanza:
$$
y^*=\arg\max_{y_i\in Y}P(y_i\mid x)=\arg\max_{y_i\in Y}\frac{P(a_1,\dots,a_m\mid y_i)\,P(y_i)}{P(a_1,\dots,a_m)}=\arg\max_{y_i\in Y}P(a_1,\dots,a_m\mid y_i)\,P(y_i)
$$

Passaggi:
1. **Bayes**: posterior = likelihood × prior / evidenza.
2. Il denominatore $P(a_1,\dots,a_m)$ **non dipende dalla classe** → si toglie dall'argmax ([[00a Prerequisiti Naive Bayes#Perché il denominatore sparisce|prerequisiti §1]]).

È lo stesso criterio MAP di Melgani ([[02 Classificazione Bayesiana - MAP e ML]]); lì le class-conditional erano Gaussiane, qui gli attributi sono **discreti**.

---

## 2. L'ipotesi naive
([[11_naive_bayes.pdf#page=3|slide 3]])

### Il problema
Le class-conditional $P(a_1,\dots,a_m\mid y_i)$ sono **difficili da imparare**: i termini da stimare sono

$$
\underbrace{\text{(numero di istanze possibili)}}_{\text{cresce esponenzialmente in }m}\times\text{(numero di classi)}
$$

Con $m$ attributi da $K$ valori le istanze possibili sono $K^m$: servirebbe vedere **ogni combinazione** di valori, in ogni classe, abbastanza volte da stimarne la frequenza. Impossibile ([[00a Prerequisiti Naive Bayes#4. Contare i parametri di una congiunta|prerequisiti §4]]).

### L'ipotesi semplificatrice
Gli attributi sono **indipendenti tra loro dato il valore target**:
$$
\boxed{\;P(a_1,\dots,a_m\mid y_i)=\prod_{j=1}^m P(a_j\mid y_i)\;}
$$
I parametri da imparare diventano

$$
\text{(numero di valori possibili degli attributi)}\times\text{(numero di classi)}
$$

cioè crescono **linearmente** in $m$, non esponenzialmente.

> [!example] Quanti parametri si risparmiano
> $m=30$ attributi binari, 2 classi.
> - Congiunta completa: $2\cdot(2^{30}-1)\approx2.1\cdot10^9$ parametri.
> - Naive Bayes: per ogni classe, 30 attributi × 1 parametro libero (binari) = 30 → in tutto $2\cdot30=60$ (+1 per il prior).
>
> Da miliardi a 60: si stimano bene anche con poche centinaia di esempi.

> [!warning] Perché "naive" (ingenuo)
> L'ipotesi è quasi sempre **falsa**. In un testo, "Hong" e "Kong" non sono certo indipendenti data la classe "notizie dall'Asia". Eppure il classificatore funziona bene in pratica:
> - per **decidere** basta che la classe giusta abbia il punteggio più alto, non serve che le probabilità siano esatte (le posterior del NB tendono ad essere troppo vicine a 0 o 1, ma l'argmax spesso è giusto);
> - con pochi parametri ha **varianza bassa** → poco overfitting anche con pochi dati.

---

## 3. Il classificatore e il caso a distribuzione unica
([[11_naive_bayes.pdf#page=4|slide 4]])

### Definizione
Sostituendo l'ipotesi naive nel criterio MAP:
$$
\boxed{\;y^*=\arg\max_{y_i\in Y}\;P(y_i)\prod_{j=1}^m P(a_j\mid y_i)\;}
$$
Ogni classe riceve un **punteggio** = prior × prodotto delle probabilità dei singoli attributi; vince il punteggio più alto.

> [!tip] In pratica si usano i log (non nelle slide)
> $y^*=\arg\max_{y_i}\big[\log P(y_i)+\sum_j\log P(a_j\mid y_i)\big]$. Stesso risultato (log crescente), ma niente underflow quando $m$ è grande, come nei testi ([[00a Prerequisiti Naive Bayes#2. Argmax e logaritmo|prerequisiti §2]]).

### Caso "single distribution"
Ipotesi in più: **tutti gli attributi vengono dalla stessa distribuzione**, cioè hanno gli stessi $K$ valori possibili $v_1,\dots,v_K$ e $P(a_j=v_k\mid y_i)$ **non dipende dalla posizione $j$**. (È il caso dei testi: ogni attributo è "una parola", e la probabilità di "gratis" non dipende da dove compare nel documento.)

Allora $P(a_j\mid y_i)$ è una **multinomiale** sui $K$ valori, con un parametro $\theta_{ky_i}$ per ogni coppia (valore, classe):
$$
P(a_j\mid y_i)=\prod_{k=1}^K\theta_{ky_i}^{\,z_k(a_j)}
$$
- $\theta_{ky_i}=P(a=v_k\mid y_i)$ = probabilità del valore $v_k$ nella classe $y_i$;
- $z_k(a_j)=1$ se $a_j=v_k$, 0 altrimenti → il prodotto "pesca" l'unico $\theta$ giusto ([[00a Prerequisiti Naive Bayes#5. Multinomiale e notazione one-hot|prerequisiti §5]]).

Per ogni classe c'è **un solo vettore** $(\theta_{1y_i},\dots,\theta_{Ky_i})$ condiviso da tutti gli attributi.

---

## 4. Apprendimento dei parametri
([[11_naive_bayes.pdf#page=5|slide 5]])

Notazione: $c$ = una classe; $N_c$ = numero totale di **valori di attributo** osservati negli esempi di classe $c$; $N_{kc}$ = quante volte, tra questi, compare il valore $v_k$.

### Prior delle classi
$P(y_i)$ = **frazione degli esempi del training set** con quella classe.

### Parametri degli attributi - ML
La stima di massima verosimiglianza di $\theta_{kc}$ (probabilità del valore $v_k$ data la classe $c$) è la **frazione di volte in cui il valore è stato osservato negli esempi della classe $c$**:
$$
\boxed{\;\theta_{kc}=\frac{N_{kc}}{N_c}\;}
$$
È la frequenza relativa della multinomiale, calcolata **separatamente per ogni classe** usando solo gli esempi di quella classe.

### Parametri degli attributi - con prior di Dirichlet
Prior di Dirichlet con parametri $\alpha_{1c},\dots,\alpha_{Kc}$ (uno per valore, per ogni classe), $\alpha_c=\sum_k\alpha_{kc}$:
$$
\boxed{\;\theta_{kc}=\frac{N_{kc}+\alpha_{kc}}{N_c+\alpha_c}\;}
$$
Gli $\alpha_{kc}$ sono pseudo-conteggi; con $\alpha_{kc}=1$ è il **Laplace smoothing**.

> [!warning] Imprecisione della slide
> La slide dice "the posterior distribution for attribute parameters is **again multinomial**". In realtà la posterior sui parametri è di nuovo una **Dirichlet** (è il prior a essere coniugato alla multinomiale): Dirichlet$(\alpha_{kc}+N_{kc})$. La formula scritta è la **media** di quella posterior, cioè la probabilità predittiva del valore $v_k$ (che è sì una multinomiale). Stessa precisazione "moda o media" di [[01 Learning Bayesian Networks#3. Aggiungere un prior - MAP con Dirichlet|Learning BN §3]]. All'esame usa la formula della slide.

> [!important] Perché il prior qui è fondamentale
> Nel Naive Bayes il punteggio è un **prodotto**: basta **un solo** $\theta_{kc}=0$ (un valore mai visto in quella classe) per azzerare il punteggio della classe, **qualunque** cosa dicano tutti gli altri attributi. Con tanti attributi (es. migliaia di parole) capita sempre. Lo smoothing lo evita. Vedi l'esempio in §5.

---

## 5. Esempio - classificazione di testi
### Il task ([[11_naive_bayes.pdf#page=6|slide 6]])
- Classificare documenti in una tra $C$ classi possibili.
- Ogni documento è rappresentato come **bag-of-words**: le parole che contiene, **senza informazione di posizione** ([[00a Prerequisiti Naive Bayes#7. Bag-of-words|prerequisiti §7]]).
- $V$ = vocabolario di tutte le parole possibili.
- Si ha un dataset $D$ di documenti etichettati.

Mappatura sul NB: ogni **posizione** $j$ del documento è un attributo, il suo valore è la parola $x[j]\in V$. Tutti gli attributi hanno la stessa distribuzione → caso **single distribution** di §3, con $K=\lvert V\rvert$.

### Apprendimento ([[11_naive_bayes.pdf#page=7|slide 7]])
**Prior** delle classi:
$$
P(y_i)=\frac{\lvert D_i\rvert}{\lvert D\rvert}
$$
con $D_i$ = sottoinsieme dei documenti di training con classe $y_i$.

**Attributi**: multinomiale con $K=\lvert V\rvert$ stati (le parole). La probabilità della parola $w_k$ data la classe $c$ è la **frazione di volte in cui la parola compare nei documenti di classe $c$, rispetto a tutte le parole dei documenti di classe $c$**:
$$
\boxed{\;\theta_{kc}=\frac{\sum_{x\in D_c}\sum_{j=1}^{\lvert x\rvert}z_k(x[j])}{\sum_{x\in D_c}\lvert x\rvert}\;}
$$
Lettura della formula:
- **numeratore**: per ogni documento $x$ della classe $c$, per ogni posizione $j$, conta 1 se la parola è $w_k$ → è $N_{kc}$, il numero di **occorrenze** di $w_k$ in tutti i documenti di classe $c$ (ripetizioni comprese);
- **denominatore**: somma delle lunghezze dei documenti di classe $c$ → è $N_c$, il numero totale di parole della classe.

Quindi è esattamente $N_{kc}/N_c$ della slide 5. (La versione con prior aggiunge $\alpha_{kc}$ sopra e $\alpha_c$ sotto.)

> [!warning] Due denominatori diversi
> - Prior: si contano **documenti** ($\lvert D_i\rvert/\lvert D\rvert$).
> - Parole: si contano **occorrenze di parole** ($N_{kc}/N_c$), non documenti. Un documento lungo pesa di più.

### Classificazione ([[11_naive_bayes.pdf#page=8|slide 8]])
$$
y^*=\arg\max_{y_i\in Y}\prod_{j=1}^{\lvert x\rvert}P(x[j]\mid y_i)\,P(y_i)
=\arg\max_{y_i\in Y}\prod_{j=1}^{\lvert x\rvert}\prod_{k=1}^K\theta_{ky_i}^{\,z_k(x[j])}\;\frac{\lvert D_i\rvert}{\lvert D\rvert}
$$
- Il prodotto su $j$ scorre **tutte le parole del documento**, comprese le ripetizioni: una parola che compare 3 volte moltiplica il suo $\theta$ 3 volte.
- Il prodotto su $k$ con l'esponente $z_k$ serve solo a selezionare il $\theta$ della parola $x[j]$.
- Raccogliendo gli esponenti: $\prod_k\theta_{ky_i}^{n_k(x)}$, con $n_k(x)$ = quante volte la parola $w_k$ compare in $x$ → conta solo il bag-of-words.

> [!example] Spam vs ham, passo passo (esempio mio, non nelle slide)
> **Dato**: vocabolario $V=\{$gratis, offerta, riunione, progetto$\}$ ($K=4$), 5 documenti etichettati:
>
> | doc | classe | testo | lunghezza |
> |---|---|---|---|
> | d1 | spam | gratis offerta gratis | 3 |
> | d2 | spam | offerta gratis progetto | 3 |
> | d3 | ham | riunione progetto | 2 |
> | d4 | ham | progetto riunione progetto | 3 |
> | d5 | ham | offerta riunione | 2 |
>
> **1. Prior** (si contano documenti): $P(\text{spam})=2/5=0.4$, $P(\text{ham})=3/5=0.6$.
>
> **2. Conteggi** $N_{kc}$ (si contano occorrenze):
>
> | | gratis | offerta | riunione | progetto | $N_c$ |
> |---|---|---|---|---|---|
> | spam | 3 | 2 | 0 | 1 | 6 |
> | ham | 0 | 1 | 3 | 3 | 7 |
>
> **3a. Stima ML** ($N_{kc}/N_c$):
>
> | | gratis | offerta | riunione | progetto |
> |---|---|---|---|---|
> | spam | 3/6 = 0.5 | 2/6 ≈ 0.333 | **0** | 1/6 ≈ 0.167 |
> | ham | **0** | 1/7 ≈ 0.143 | 3/7 ≈ 0.429 | 3/7 ≈ 0.429 |
>
> Nuovo documento: **"gratis riunione"**.
> - spam: $0.4\cdot0.5\cdot\mathbf 0=0$
> - ham: $0.6\cdot\mathbf 0\cdot0.429=0$
>
> Entrambe le classi a zero: il classificatore **non sa decidere**. "riunione" non compare mai nello spam e "gratis" mai nell'ham → ogni classe viene "uccisa" da una parola.
>
> **3b. Stima con Laplace** ($\alpha_{kc}=1$, quindi $\alpha_c=K=4$): $\theta_{kc}=\dfrac{N_{kc}+1}{N_c+4}$
>
> | | gratis | offerta | riunione | progetto |
> |---|---|---|---|---|
> | spam ($/10$) | 4/10 = 0.4 | 3/10 = 0.3 | 1/10 = 0.1 | 2/10 = 0.2 |
> | ham ($/11$) | 1/11 ≈ 0.091 | 2/11 ≈ 0.182 | 4/11 ≈ 0.364 | 4/11 ≈ 0.364 |
>
> Ogni riga somma a 1 ✓.
>
> **"gratis riunione"**:
> - spam: $0.4\cdot0.4\cdot0.1=0.0160$
> - ham: $0.6\cdot\frac1{11}\cdot\frac4{11}=\frac{2.4}{121}\approx0.0198$
> - → **ham** (di poco). Normalizzando: $P(\text{spam}\mid x)=\dfrac{0.0160}{0.0160+0.0198}\approx0.45$.
>
> **"gratis gratis offerta"** (nota la ripetizione: $\theta_\text{gratis}$ entra due volte):
> - spam: $0.4\cdot0.4\cdot0.4\cdot0.3=0.0192$
> - ham: $0.6\cdot\left(\frac1{11}\right)^2\cdot\frac2{11}=\frac{1.2}{1331}\approx0.0009$
> - → **spam**, nettamente ($P(\text{spam}\mid x)\approx0.96$).

---

## 6. Attributi con distribuzioni diverse
([[11_naive_bayes.pdf#page=9|slide 9]])

- Finora si è assunto che **tutti** gli attributi vengano dalla **stessa** distribuzione (un solo vettore $\theta$ per classe).
- Se non è così, gli attributi con distribuzioni diverse vanno trattati **separatamente** nella stima dei parametri.

**Caso generale** (quello "tabellare" classico):
- ogni istanza $x$ è un vettore di $\ell$ attributi;
- l'attributo $j$ ($j\in[1,\ell]$) ha i **suoi** valori possibili $\{v_{j1},\dots,v_{jK_j}\}$ (anche in numero diverso, $K_j$);
- il parametro $\theta_{jkc}$ = probabilità di osservare il valore $v_{jk}$ per l'attributo $j$ data la classe $c$ (ora c'è anche l'indice $j$!):
$$
\boxed{\;\theta_{jkc}=\frac{\sum_{x\in D_c}z_{jk}(x[j])}{\lvert D_c\rvert}\;}
$$
- **numeratore**: numero di esempi della classe $c$ in cui l'attributo $j$ vale $v_{jk}$;
- **denominatore**: numero di esempi della classe $c$ (ogni esempio ha **esattamente un** valore per l'attributo $j$, quindi qui contare valori = contare esempi).

Con prior di Dirichlet: $\theta_{jkc}=\dfrac{\sum_{x\in D_c}z_{jk}(x[j])+\alpha_{jkc}}{\lvert D_c\rvert+\alpha_{jc}}$ (non nella slide, stessa logica di §4).

| | Single distribution (§3–5) | Distribuzioni diverse (§6) |
|---|---|---|
| parametri | $\theta_{kc}$: un vettore per classe | $\theta_{jkc}$: un vettore per **attributo** e classe |
| valori | stessi $K$ per tutti gli attributi | $K_j$ valori per l'attributo $j$ |
| numero attributi | variabile (lunghezza del documento) | fisso ($\ell$) |
| denominatore | parole totali della classe $N_c$ | esempi della classe $\lvert D_c\rvert$ |
| esempio | testi (bag-of-words) | dati tabellari (meteo, diagnosi…) |

> [!example] Giocare a tennis? (esempio mio, non nelle slide)
> **Dato**: 2 attributi con valori diversi, Cielo $\in\{$sole, nuvoloso, pioggia$\}$ e Vento $\in\{$debole, forte$\}$; classe Gioca $\in\{$sì, no$\}$.
>
> | # | Cielo | Vento | Gioca |
> |---|---|---|---|
> | 1 | sole | debole | sì |
> | 2 | sole | debole | no |
> | 3 | nuvoloso | debole | sì |
> | 4 | pioggia | forte | no |
> | 5 | pioggia | forte | sì |
> | 6 | sole | debole | sì |
> | 7 | pioggia | forte | no |
>
> **Prior**: $P(\text{sì})=4/7$, $P(\text{no})=3/7$.
>
> **Parametri ML** (conteggio ÷ esempi della classe; $\lvert D_\text{sì}\rvert=4$, $\lvert D_\text{no}\rvert=3$):
>
> | | sole | nuvoloso | pioggia | debole | forte |
> |---|---|---|---|---|---|
> | sì (es. 1,3,5,6) | 2/4 | 1/4 | 1/4 | 3/4 | 1/4 |
> | no (es. 2,4,7) | 1/3 | 0/3 | 2/3 | 1/3 | 2/3 |
>
> Per ogni classe, **ogni attributo** ha la sua distribuzione che somma a 1 (Cielo: 2/4+1/4+1/4; Vento: 3/4+1/4).
>
> **Nuova istanza (sole, forte)**:
> - sì: $\frac47\cdot\frac24\cdot\frac14=\frac1{14}\approx0.071$
> - no: $\frac37\cdot\frac13\cdot\frac23=\frac2{21}\approx0.095$
> - → **no**. $P(\text{sì}\mid x)=\dfrac{1/14}{1/14+2/21}=\dfrac37\approx0.43$.
>
> **Conteggio dei parametri**: congiunta $P(\text{Cielo},\text{Vento}\mid y)$ = $3\cdot2-1=5$ per classe; NB = $(3-1)+(2-1)=3$ per classe. Pochi qui, ma la differenza esplode con tanti attributi.
>
> (Con (nuvoloso, forte) la classe "no" avrebbe punteggio 0 per colpa di $\theta_{\text{nuvoloso}|\text{no}}=0$: di nuovo serve lo smoothing.)

---

## 7. Naive Bayes come rete bayesiana
(non nelle slide, ma collega con le lezioni 08 e 10)

Il Naive Bayes **è** una rete bayesiana con struttura fissa: la classe $Y$ è l'unico genitore di tutti gli attributi.

```mermaid
graph TD
    Y((Y classe)) --> A1((A1))
    Y --> A2((A2))
    Y --> A3((...))
    Y --> Am((Am))
```

- **Fattorizzazione** della rete: $P(Y,A_1,\dots,A_m)=P(Y)\prod_j P(A_j\mid Y)$ → è proprio il punteggio del NB.
- **Indipendenze**: ogni coppia $A_i\leftarrow Y\to A_j$ è una **biforcazione**; osservando $Y$ il percorso è bloccato → $A_i\perp A_j\mid Y$. È l'ipotesi naive letta dal grafo ([[01 Bayesian Networks#5. Indipendenza condizionata - i tre pattern|lezione 08 §5]]).
- Ma **non** è $A_i\perp A_j$: se $Y$ non è osservata il percorso è aperto (gli attributi sono dipendenti marginalmente, attraverso la classe).
- **Apprendimento** = parameter learning con struttura data e dati completi ([[01 Learning Bayesian Networks#2. ML con dati completi|lezione 10 §2–3]]):
  - CPT di $Y$ (radice) = prior delle classi = frequenze delle classi;
  - CPT di $A_j\mid Y$ = una colonna per classe = frequenze del valore negli esempi di quella classe → è esattamente $\theta_{jkc}$ della slide 9;
  - con prior di Dirichlet → pseudo-conteggi.
- **Classificazione** = inferenza nella rete: $P(Y\mid a_1,\dots,a_m)\propto P(Y)\prod_jP(a_j\mid Y)$.
- Il caso **single distribution** (testi) corrisponde a CPT **condivise** (*parameter sharing*): tutti i nodi $A_j$ usano la stessa tabella $P(\cdot\mid Y)$.

---

## 8. Formulario e domande d'esame
### Formule
| Cosa | Formula |
|---|---|
| Regola MAP | $y^*=\arg\max_{y_i}P(a_1,\dots,a_m\mid y_i)P(y_i)$ |
| Ipotesi naive | $P(a_1,\dots,a_m\mid y_i)=\prod_{j=1}^m P(a_j\mid y_i)$ |
| Classificatore NB | $y^*=\arg\max_{y_i}P(y_i)\prod_{j=1}^m P(a_j\mid y_i)$ |
| Versione log | $y^*=\arg\max_{y_i}\big[\log P(y_i)+\sum_j\log P(a_j\mid y_i)\big]$ |
| Single distribution | $P(a_j\mid y_i)=\prod_{k=1}^K\theta_{ky_i}^{z_k(a_j)}$ |
| Prior classi | $P(y_i)=\lvert D_i\rvert/\lvert D\rvert$ |
| ML attributi | $\theta_{kc}=N_{kc}/N_c$ |
| Dirichlet attributi | $\theta_{kc}=(N_{kc}+\alpha_{kc})/(N_c+\alpha_c)$ |
| Testi, stima | $\theta_{kc}=\dfrac{\sum_{x\in D_c}\sum_{j=1}^{\lvert x\rvert}z_k(x[j])}{\sum_{x\in D_c}\lvert x\rvert}$ |
| Testi, classificazione | $y^*=\arg\max_{y_i}\prod_{j=1}^{\lvert x\rvert}\prod_{k=1}^K\theta_{ky_i}^{z_k(x[j])}\,\dfrac{\lvert D_i\rvert}{\lvert D\rvert}$ |
| Attributi diversi | $\theta_{jkc}=\dfrac{\sum_{x\in D_c}z_{jk}(x[j])}{\lvert D_c\rvert}$ |

### Domande tipiche
> [!question]- Qual è il setting del Naive Bayes e perché il denominatore $P(a_1,\dots,a_m)$ si può ignorare?
> Istanze descritte da valori di attributi, classi in un insieme finito, si predice la classe MAP $\arg\max_y P(y\mid x)$. Con Bayes diventa $P(x\mid y)P(y)/P(x)$; $P(x)$ non dipende da $y$, quindi non cambia l'argmax.

> [!question]- Qual è l'ipotesi naive e perché serve?
> Gli attributi sono condizionatamente indipendenti data la classe: $P(a_1,\dots,a_m\mid y)=\prod_jP(a_j\mid y)$. Senza, i parametri sono (istanze possibili) × (classi), esponenziali in $m$; con l'ipotesi diventano (valori degli attributi) × (classi), lineari in $m$.

> [!question]- L'ipotesi naive è realistica? Perché il classificatore funziona lo stesso?
> Quasi mai (es. parole correlate in un testo). Funziona perché per classificare basta che l'argmax sia giusto, anche se le probabilità sono mal calibrate, e perché avendo pochi parametri ha poca varianza e stima bene anche con pochi dati.

> [!question]- Come si stimano i parametri? Che problema ha l'ML?
> Prior = frazione degli esempi per classe; $\theta_{kc}$ = frazione di volte in cui il valore $v_k$ compare negli esempi di classe $c$ ($N_{kc}/N_c$). Problema: un valore mai visto in una classe dà $\theta=0$ e azzera il punteggio di quella classe indipendentemente dagli altri attributi. Soluzione: prior di Dirichlet → $(N_{kc}+\alpha_{kc})/(N_c+\alpha_c)$ (Laplace con $\alpha=1$).

> [!question]- Descrivi il Naive Bayes per la classificazione di testi.
> Documento = bag-of-words (posizione ignorata), ogni posizione è un attributo con valori nel vocabolario $V$, tutti con la stessa distribuzione (multinomiale con $K=\lvert V\rvert$). Prior = $\lvert D_i\rvert/\lvert D\rvert$. $\theta_{kc}$ = occorrenze di $w_k$ nei documenti di classe $c$ / parole totali dei documenti di classe $c$. Classificazione: prior × prodotto dei $\theta$ di tutte le parole del documento (ripetizioni comprese).

> [!question]- Cosa cambia se gli attributi hanno distribuzioni diverse?
> Si stima un vettore di parametri per ogni attributo e classe: $\theta_{jkc}$ = numero di esempi di classe $c$ con attributo $j$ uguale a $v_{jk}$, diviso $\lvert D_c\rvert$. Ogni attributo può avere un numero diverso di valori $K_j$.

> [!question]- Che rapporto c'è tra Naive Bayes e reti bayesiane?
> Il NB è una BN con la classe come unico genitore di tutti gli attributi. Le biforcazioni $A_i\leftarrow Y\to A_j$ danno $A_i\perp A_j\mid Y$ (l'ipotesi naive). Imparare il NB = stimare le CPT con dati completi (frequenze, eventualmente con pseudo-conteggi); classificare = inferenza su $Y$ dati gli attributi.
