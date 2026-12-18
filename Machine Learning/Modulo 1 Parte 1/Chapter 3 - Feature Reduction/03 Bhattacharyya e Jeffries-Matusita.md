---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Distanza di Bhattacharyya e di Jeffries-Matusita
Slide: [[Machine Learning-Chapter-3.pdf#page=22|slide 22]] → [[Machine Learning-Chapter-3.pdf#page=27|slide 27]] · [[00 Indice Chapter 3|↑ Indice]]

## Obiettivo ([[Machine Learning-Chapter-3.pdf#page=22|slide 22]])
Definire una misura di distanza che **dipenda analiticamente dalla probabilità di errore del classificatore di Bayes** (la divergenza non lo fa: è solo "ispirata" alla sovrapposizione).

La distanza di Bhattacharyya è definita a partire da un **upper bound** (limite superiore) di tale probabilità di errore. Per definirla si introduce il **Chernoff bound**.

**Probabilità di errore $P_e$ del classificatore di Bayes** (→ [[00a Prerequisiti Chapter 3#2.2 L'errore di Bayes ⚠️|prerequisiti]]):
$$
P_e=\int_{\mathbf{x}}\min\Big[P(\omega_i)\,p(\mathbf{x}\mid\omega_i),\;P(\omega_j)\,p(\mathbf{x}\mid\omega_j)\Big]d\mathbf{x}
$$
Il calcolo diretto **non è banale** (integrale di un minimo in $n$ dimensioni) → servono **approssimazioni**.

![[03 Errore di Bayes - aree.svg]]
*Bayes sceglie la classe con la curva più alta, quindi la soglia $x^*$ è dove le curve si incrociano. Sbaglia in due modi: ① punti di $\omega_i$ che cadono in $R_j$ e ② punti di $\omega_j$ che cadono in $R_i$. $P_e$ è la somma delle due aree, cioè l'area sotto il **minimo** delle due curve.*

- La somma dell'area arancione e di quella blu è la **total probability of error**

## Chernoff bound ([[Machine Learning-Chapter-3.pdf#page=23|slide 23]])
- Lo usiamo perché non riusciamo a computare l'integrale qua sopra quindi usiamo questo come upper bound

Si usa la disuguaglianza
$$
\min[a,b]\le a^s\,b^{1-s}\qquad 0\le s\le1
$$

> [!example] Perché è vera
> Se $a\le b$: $a^sb^{1-s}\ge a^sa^{1-s}=a=\min$. Simmetrico se $b\le a$. Con $s=1/2$: $\min[a,b]\le\sqrt{ab}$ (il minimo è ≤ della media geometrica). Es. $a=1,b=4$: $\min=1\le\sqrt4=2$ ✓.

Applicandola dentro l'integrale si ottiene un **upper bound $\varepsilon_u$ dell'errore di Bayes**, detto **Chernoff bound**:
$$
\varepsilon_u=P(\omega_i)^s\,P(\omega_j)^{1-s}\int_{\mathbf{x}}p(\mathbf{x}\mid\omega_i)^s\,p(\mathbf{x}\mid\omega_j)^{1-s}\,d\mathbf{x}
=P(\omega_i)^s\,P(\omega_j)^{1-s}\exp[-\mu_{ij}(s)]
$$
- **Più piccolo è $\varepsilon_u$, migliore è la separabilità** tra $\omega_i$ e $\omega_j$.
- La quantità $\mu_{ij}(s)$ si chiama **distanza di Chernoff**: $\mu_{ij}(s)=-\ln\int p(\mathbf{x}\mid\omega_i)^s\,p(\mathbf{x}\mid\omega_j)^{1-s}\,d\mathbf{x}$.

> [!tip] Lettura
> $\varepsilon_u\propto e^{-\mu}$: **distanza grande ⇔ bound sull'errore piccolo**. La distanza di Chernoff trasforma "quanto sbaglierebbe al massimo Bayes" in una distanza.

## Caso Gaussiano e scelta di $s$ ([[Machine Learning-Chapter-3.pdf#page=24|slide 24]])
Per classi Gaussiane:
$$
\mu_{ij}(s)=\frac{s(1-s)}{2}(\mathbf{m}_i-\mathbf{m}_j)^t\big[s\Sigma_i+(1-s)\Sigma_j\big]^{-1}(\mathbf{m}_i-\mathbf{m}_j)+\frac12\ln\frac{\big|s\Sigma_i+(1-s)\Sigma_j\big|}{|\Sigma_i|^s\,|\Sigma_j|^{1-s}}
$$
- La distanza di Chernoff pone il problema di stimare il **miglior valore di $s$**.
- Si può fare **empiricamente**, scegliendo $s$ che **massimizza** $\mu_{ij}(s)$ (bound più stretto).
- Alternativa: **fissare arbitrariamente** $s$.
- Caso particolare $s=1/2$ → **Bhattacharyya bound**:
$$
\varepsilon_u=\sqrt{P(\omega_i)P(\omega_j)}\int_{\mathbf{x}}\sqrt{p(\mathbf{x}\mid\omega_i)\,p(\mathbf{x}\mid\omega_j)}\,d\mathbf{x}=\sqrt{P(\omega_i)P(\omega_j)}\,\exp[-\mu_{ij}(1/2)]
$$

## Distanza di Bhattacharyya ([[Machine Learning-Chapter-3.pdf#page=25|slide 25]])
Si ottiene dalla distanza di Chernoff ponendo $s=1/2$. Per classi Gaussiane:
$$
B_{ij}=\mu_{ij}(1/2)=\frac18(\mathbf{m}_i-\mathbf{m}_j)^t\left[\frac{\Sigma_i+\Sigma_j}{2}\right]^{-1}(\mathbf{m}_i-\mathbf{m}_j)+\frac12\ln\frac{\left|\frac{\Sigma_i+\Sigma_j}{2}\right|}{|\Sigma_i|^{1/2}\,|\Sigma_j|^{1/2}}
$$

**Lettura dei due termini** (come per la divergenza):
- il **primo** è una distanza di Mahalanobis tra le medie, con la covarianza **media** delle due classi; è zero se le medie coincidono;
- il **secondo** misura quanto le covarianze sono **diverse**: è zero se $\Sigma_i=\Sigma_j$ (numeratore = denominatore → $\ln1=0$).

> [!example] Caso 1-D (fallo a mano)
> $\sigma_i=\sigma_j=\sigma$: secondo termine $=\frac12\ln\frac{\sigma^2}{\sigma\cdot\sigma}=0$. Primo termine $=\frac18\frac{(m_i-m_j)^2}{\sigma^2}$.
> Con $m_i-m_j=2$, $\sigma=1$: $B=0.5$; bound sull'errore con prior uguali: $\varepsilon_u=\frac12e^{-0.5}\approx0.30$. (Errore di Bayes vero: $\approx0.16$; il bound è più largo ma dello stesso ordine.)
> Con $m_i-m_j=4$: $B=2$, $\varepsilon_u=\frac12e^{-2}\approx0.07$.
> Confronta con la divergenza dello stesso caso ([[02 Feature Selection e Divergenza#Caso Gaussiano (slide 18)|file 02]]): $D=(m_i-m_j)^2/\sigma^2=8B$. Con covarianze uguali le due misure sono **proporzionali**.

## Proprietà ([[Machine Learning-Chapter-3.pdf#page=26|slide 26]])
Le stesse della divergenza:
1. $\omega_i=\omega_j\Rightarrow B_{ij}=0$
2. $\omega_i\ne\omega_j\Rightarrow B_{ij}>0$
3. $B_{ij}=B_{ji}$
4. $B_{ij}(f_1,\dots,f_k)\le B_{ij}(f_1,\dots,f_k,f_{k+1})$ (monotona)
5. Feature indipendenti → additiva: $B_{ij}(f_1,\dots,f_k)=\sum_{q=1}^kB_{ij}(f_q)$
6. **Non satura** (stesso difetto della divergenza).
7. L'espressione **multiclasse** si ottiene come per la divergenza ($B_{ave}$ con media pesata dai prior, oppure $B_{\min}$).

## Jeffries-Matusita distance ([[Machine Learning-Chapter-3.pdf#page=27|slide 27]])
**Obiettivo**: una misura di distanza con **comportamento saturante**.

La distanza di Jeffries-Matusita è una distanza media tra due funzioni densità:
$$
JM_{ij}=\left\{\int_{\mathbf{x}}\Big[\sqrt{p(\mathbf{x}\mid\omega_i)}-\sqrt{p(\mathbf{x}\mid\omega_j)}\Big]^2d\mathbf{x}\right\}^{1/2}
$$
(è la distanza euclidea tra le **radici** delle due pdf: distanza di Hellinger, a meno di costanti).

> [!note] Cosa stiamo facendo, in parole
> È la stessa ricetta della **distanza euclidea tra due vettori**, $\|\mathbf{a}-\mathbf{b}\|=\sqrt{\sum_k(a_k-b_k)^2}$, applicata a due **funzioni**:
> - ogni punto $\mathbf{x}$ fa da "componente" (al posto dell'indice $k$);
> - al posto della somma $\sum_k$ c'è l'integrale $\int d\mathbf{x}$;
> - invece delle pdf si confrontano le loro **radici** $\sqrt{p}$.
>
> Quindi: in ogni $\mathbf{x}$ faccio la differenza tra $\sqrt{p_i}$ e $\sqrt{p_j}$, la elevo al quadrato, sommo su tutti gli $\mathbf{x}$ e alla fine prendo la radice. "Distanza media tra due densità" vuol dire proprio questo: le differenze punto per punto vengono accumulate su tutto lo spazio.
>
> **Perché le radici?** Perché così ogni pdf diventa un "vettore di lunghezza 1": $\int(\sqrt{p})^2d\mathbf{x}=\int p\,d\mathbf{x}=1$. Due vettori di lunghezza 1 con componenti $\ge0$ distano al massimo $\sqrt2$, e questo succede quando non si sovrappongono per niente. **La saturazione viene da qui.**

- Non ho proprio capito un cazzo di cosa stiamo calcolando, ho solo capito cosa otteniamo

![[03 Jeffries-Matusita - radici.svg]]
*① L'area verde sotto $(\sqrt{p_i}-\sqrt{p_j})^2$ è $JM^2$: è quasi nulla dove le curve si sovrappongono. ② Da classi identiche a classi del tutto separate, JM va da 0 a $\sqrt2$ e non va oltre. ③ Allontanando le classi, $B$ continua a crescere mentre JM si appiattisce a $\sqrt2$.*

Si dimostra che si esprime in funzione della distanza di Bhattacharyya:
$$
JM_{ij}=\sqrt{2\big(1-\exp(-B_{ij})\big)}
$$

> [!example] Derivazione (3 righe)
> Sviluppa il quadrato: $\int(\sqrt{p_i}-\sqrt{p_j})^2=\int p_i+\int p_j-2\int\sqrt{p_ip_j}=1+1-2e^{-B_{ij}}$, perché $\int\sqrt{p_ip_j}\,d\mathbf{x}=e^{-\mu_{ij}(1/2)}=e^{-B_{ij}}$ (slide 24). Quindi $JM^2=2(1-e^{-B})$.

**Comportamento**:
- $B_{ij}=0$ (classi identiche) → $JM_{ij}=0$.
- $B_{ij}\to\infty$ (classi lontanissime) → $JM_{ij}\to\sqrt2$: **satura**.
- Il grafico della slide mostra JM in funzione della distanza tra le classi: sale ripidamente e poi si appiattisce a $\sqrt2$, **con la stessa forma della probabilità di corretta classificazione** (slide 20). È proprio quello che volevamo.

> [!example] Valori
> $B=0.5\Rightarrow JM=\sqrt{2(1-0.607)}=0.89$; $B=2\Rightarrow JM=\sqrt{2(1-0.135)}=1.32$; $B=5\Rightarrow JM=1.41\approx\sqrt2$. Oltre $B\approx5$ la JM non distingue più: le classi sono "già separate", esattamente come l'accuratezza.

> [!tip] Da saper dire all'orale
> "Divergenza e Bhattacharyya crescono senza limite con la distanza tra le classi, mentre l'accuratezza satura a 1. La JM, essendo una funzione saturante di $B$ (limite $\sqrt2$), rispecchia meglio l'accuratezza ed è più affidabile nelle medie multiclasse, perché una coppia di classi molto separata non domina la somma."

## Riassunto delle tre misure
| Misura | Definizione | Legame con errore di Bayes | Satura? |
|---|---|---|---|
| Divergenza $D_{ij}$ | $E_i\{\ln L_{ij}\}+E_j\{\ln L_{ji}\}$ | solo intuitivo (sovrapposizione) | no |
| Bhattacharyya $B_{ij}$ | $\mu_{ij}(1/2)=-\ln\int\sqrt{p_ip_j}$ | $\varepsilon_u=\sqrt{P_iP_j}\,e^{-B}$ è un upper bound | no |
| Jeffries-Matusita $JM_{ij}$ | $\sqrt{2(1-e^{-B_{ij}})}$ | tramite $B$ | sì, a $\sqrt2$ |

## Autoverifica
> [!question]- Cos'è il Chernoff bound e da quale disuguaglianza deriva?
> Un upper bound dell'errore di Bayes: $\varepsilon_u=P_i^sP_j^{1-s}\int p_i^sp_j^{1-s}=P_i^sP_j^{1-s}e^{-\mu_{ij}(s)}$, da $\min[a,b]\le a^sb^{1-s}$.

> [!question]- Come si ottiene la distanza di Bhattacharyya dalla distanza di Chernoff?
> Ponendo $s=1/2$: $B_{ij}=\mu_{ij}(1/2)$.

> [!question]- Scrivi $B_{ij}$ per classi Gaussiane e interpreta i due termini.
> Termine di Mahalanobis con covarianza media (differenza tra medie) + termine logaritmico (differenza tra covarianze).

> [!question]- Perché serve la distanza di Jeffries-Matusita?
> Perché divergenza e Bhattacharyya non saturano; JM $=\sqrt{2(1-e^{-B})}$ satura a $\sqrt2$ come l'accuratezza.

> [!question]- Quale delle tre misure ha un legame diretto con l'errore di Bayes?
> Bhattacharyya (upper bound tramite Chernoff); JM la eredita perché è funzione di $B$.
