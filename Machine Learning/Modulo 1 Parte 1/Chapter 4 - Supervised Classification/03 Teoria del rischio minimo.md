---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 03 – Teoria del rischio minimo
Slide: [[Machine Learning-Chapter-4.pdf#page=16|slide 16]] → [[Machine Learning-Chapter-4.pdf#page=22|slide 22]] · [[00 Indice Chapter 4|↑ Indice]]

## Perché servono i costi ([[Machine Learning-Chapter-4.pdf#page=16|slide 16]])
- La **teoria del rischio minimo** è una teoria della decisione **generale** che include **come casi particolari** le regole MAP e ML.
- MAP e ML minimizzano la probabilità media d'errore **senza curarsi dei costi** dei diversi errori: sbagliare in un verso o nell'altro "pesa" uguale.
- In molte applicazioni ogni decisione è seguita da un'**azione** con un **costo predefinito**, quindi classificare giusto o sbagliato una certa osservazione può avere **costi diversi**.
- La teoria del rischio minimo permette di **integrare l'informazione sui costi** nel processo di decisione.

Sia $A=\{\alpha_1,\dots,\alpha_R\}$ l'insieme delle $R$ **azioni** possibili (in generale $R$ può essere diverso da $C$: es. un'azione "rifiuto di decidere").

## Matrice dei costi ([[Machine Learning-Chapter-4.pdf#page=17|slide 17]])
Il costo di un'azione dipende dalla **classe vera** dell'osservazione. Si definisce la **matrice dei costi** $R\times C$:
$$\Lambda=\begin{pmatrix}\lambda(\alpha_1\mid\omega_1)&\lambda(\alpha_1\mid\omega_2)&\cdots&\lambda(\alpha_1\mid\omega_C)\\\lambda(\alpha_2\mid\omega_1)&\lambda(\alpha_2\mid\omega_2)&\cdots&\lambda(\alpha_2\mid\omega_C)\\\vdots&&\ddots&\vdots\\\lambda(\alpha_R\mid\omega_1)&\lambda(\alpha_R\mid\omega_2)&\cdots&\lambda(\alpha_R\mid\omega_C)\end{pmatrix}$$
$\lambda_{ij}=\lambda(\alpha_i\mid\omega_j)\ge0$ è il **costo (loss)** di prendere l'azione $\alpha_i$ quando la classe vera è $\omega_j$.

> [!tip] Come leggere gli indici
> **Riga = cosa faccio** (azione $i$), **colonna = come stanno davvero le cose** (classe $j$). $\lambda_{12}$ = "faccio $\alpha_1$ ma era $\omega_2$".

### Esempio: incendio ([[Machine Learning-Chapter-4.pdf#page=18|slide 18]])
- $\Omega=\{\omega_1=\text{"fuoco"},\ \omega_2=\text{"niente fuoco"}\}$
- $A=\{\alpha_1=\text{"chiamo i pompieri"},\ \alpha_2=\text{"non chiamo i pompieri"}\}$
$$\Lambda=\begin{pmatrix}0&a_1\\a_2&0\end{pmatrix}$$
- $a_1=\lambda_{12}$: costo di chiamare i pompieri quando **non** c'è fuoco (es. $10^3$ €);
- $a_2=\lambda_{21}$: costo di **non** chiamarli quando c'è davvero un incendio (es. $10^6$ €);
- sulla diagonale 0: le azioni corrette non costano nulla.
## Rischio condizionato e rischio di Bayes ([[Machine Learning-Chapter-4.pdf#page=19|slide 19]])
**Rischio condizionato** (perdita attesa) dell'azione $\alpha_i$ per il pattern $\mathbf{x}$:
$$R(\alpha_i\mid\mathbf{x})=\sum_{j=1}^C\lambda(\alpha_i\mid\omega_j)\,P(\omega_j\mid\mathbf{x})$$
Si legge: "non so quale sia la classe vera; per ognuna, costo che pagherei × probabilità che sia quella" (→ [[00a Prerequisiti Chapter 4#6. Valore atteso di un costo|valore atteso]]).

**Regola di Bayes**: dato $\mathbf{x}$, scelgo l'azione con **rischio condizionato minimo**:
$$\mathbf{x}\to\alpha^*=\alpha_j\iff R(\alpha_j\mid\mathbf{x})\le R(\alpha_i\mid\mathbf{x}),\quad\forall i=1,\dots,R$$

Il **rischio complessivo** risultante
$$R^*=\int_{\mathbf{x}}R(\alpha^*\mid\mathbf{x})\,p(\mathbf{x})\,d\mathbf{x}$$
si chiama **rischio di Bayes** ed è la **migliore prestazione ottenibile**: siccome minimizzo l'integrando punto per punto, minimizzo anche l'integrale.

## Caso C = R = 2
Slide [[Machine Learning-Chapter-4.pdf#page=20|20–21]]. $\Lambda$ è $2\times2$. I due rischi condizionati:
$$\begin{cases}R(\alpha_1\mid\mathbf{x})=P(\omega_1\mid\mathbf{x})\lambda_{11}+P(\omega_2\mid\mathbf{x})\lambda_{12}\\R(\alpha_2\mid\mathbf{x})=P(\omega_1\mid\mathbf{x})\lambda_{21}+P(\omega_2\mid\mathbf{x})\lambda_{22}\end{cases}$$
Scelgo $\alpha_1$ sse $R(\alpha_1\mid\mathbf{x})\le R(\alpha_2\mid\mathbf{x})$.

**Passaggi** (da fare a mano):
$$P(\omega_1\mid\mathbf{x})(\lambda_{21}-\lambda_{11})\ge P(\omega_2\mid\mathbf{x})(\lambda_{12}-\lambda_{22})$$
Uso Bayes e cancello $p(\mathbf{x})$:
$$p(\mathbf{x}\mid\omega_1)P(\omega_1)(\lambda_{21}-\lambda_{11})\ge p(\mathbf{x}\mid\omega_2)P(\omega_2)(\lambda_{12}-\lambda_{22})$$
Divido (se $\lambda_{21}-\lambda_{11}>0$ il verso non cambia):
$$\boxed{L(\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\frac{P(\omega_2)}{P(\omega_1)}\cdot\frac{\lambda_{12}-\lambda_{22}}{\lambda_{21}-\lambda_{11}}\quad(\text{per }\lambda_{21}-\lambda_{11}>0)}$$
È un **test sul likelihood ratio** contro una **soglia** che dipende da priori e costi.

L'ipotesi $\lambda_{21}-\lambda_{11}>0$ è in genere verificata: quando $\Lambda$ è quadrata, le azioni con costo minore sono quelle sulla **diagonale**, interpretate come **azioni corrette** (sbagliare costa più che indovinare).

## Casi particolari ([[Machine Learning-Chapter-4.pdf#page=22|slide 22]])
**Rischio minimo con costo nullo per le azioni corrette** ($\lambda_{11}=\lambda_{22}=0$):
$$\mathbf{x}\to\alpha_1\iff\Lambda(\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\frac{P(\omega_2)}{P(\omega_1)}\cdot\frac{\lambda_{12}}{\lambda_{21}}$$
**Criterio MAP**:
$$\mathbf{x}\to\alpha_1\iff\Lambda(\mathbf{x})=\frac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\frac{P(\omega_2)}{P(\omega_1)}$$

> [!important] Equivalenza
> Se $\lambda_{21}=\lambda_{12}$ (errori con lo **stesso costo**), rischio minimo e MAP sono **equivalenti**. Se inoltre $P(\omega_1)=P(\omega_2)$ la soglia è 1 → **ML**.

**Caso generale: costo 0-1** (non nelle slide, ma è il modo standard di dirlo): con $\lambda_{ij}=0$ se $i=j$ e $1$ altrimenti,
$$R(\alpha_i\mid\mathbf{x})=\sum_{j\ne i}P(\omega_j\mid\mathbf{x})=1-P(\omega_i\mid\mathbf{x})$$
quindi minimizzare il rischio = **massimizzare la posterior** = MAP, per qualunque $C$.

## Esempio numerico: l'incendio
$\lambda_{12}=10^3$, $\lambda_{21}=10^6$, $\lambda_{11}=\lambda_{22}=0$. Chiamo i pompieri ($\alpha_1$) sse
$$\frac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\frac{P(\omega_2)}{P(\omega_1)}\cdot10^{-3}$$
In termini di posterior: $10^6\,P(\omega_1\mid\mathbf{x})\ge10^3\,P(\omega_2\mid\mathbf{x})$ ⇒ chiamo sse $P(\text{fuoco}\mid\mathbf{x})\ge\frac{1}{1001}\approx0.1\%$.

> [!example] Confronto con MAP
> Un sensore dà $P(\text{fuoco}\mid\mathbf{x})=0.01$.
> - **MAP**: $0.01<0.99$ → "niente fuoco" → **non chiamo**.
> - **Rischio minimo**: $R(\alpha_1\mid\mathbf{x})=0.99\cdot10^3=990$ €; $R(\alpha_2\mid\mathbf{x})=0.01\cdot10^6=10\,000$ € → **chiamo**.
> Il rischio minimo accetta molti **falsi allarmi** pur di non perdere un incendio vero: sposta la soglia verso la classe il cui errore costa di più.

> [!tip] Da saper dire all'orale
> "Il rischio condizionato è il costo atteso di un'azione, pesando i costi $\lambda_{ij}$ con le posterior. La regola di Bayes sceglie l'azione con rischio minimo e ottiene il rischio di Bayes, il minimo possibile. Con due classi diventa un test sul likelihood ratio con soglia $\frac{P(\omega_2)}{P(\omega_1)}\frac{\lambda_{12}-\lambda_{22}}{\lambda_{21}-\lambda_{11}}$; con costi simmetrici si torna a MAP, con priori uguali a ML."

## Autoverifica
> [!question]- Cosa rappresenta $\lambda_{ij}$? Riga o colonna per la classe vera?
> Il costo di fare l'azione $\alpha_i$ quando la classe vera è $\omega_j$. Colonna = classe vera, riga = azione.

> [!question]- Definisci rischio condizionato e rischio di Bayes.
> $R(\alpha_i\mid\mathbf{x})=\sum_j\lambda_{ij}P(\omega_j\mid\mathbf{x})$; $R^*=\int R(\alpha^*\mid\mathbf{x})p(\mathbf{x})d\mathbf{x}$ con $\alpha^*$ l'azione di rischio condizionato minimo. $R^*$ è la miglior prestazione ottenibile.

> [!question]- Ricava la regola a 2 classi come test sul likelihood ratio.
> $R(\alpha_1\mid\mathbf{x})\le R(\alpha_2\mid\mathbf{x})\Rightarrow P(\omega_1\mid\mathbf{x})(\lambda_{21}-\lambda_{11})\ge P(\omega_2\mid\mathbf{x})(\lambda_{12}-\lambda_{22})\Rightarrow\frac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\frac{P(\omega_2)(\lambda_{12}-\lambda_{22})}{P(\omega_1)(\lambda_{21}-\lambda_{11})}$.

> [!question]- Perché si assume $\lambda_{21}-\lambda_{11}>0$?
> Perché le azioni corrette (diagonale) costano meno di quelle sbagliate; serve anche per non invertire il verso della disuguaglianza dividendo.

> [!question]- Quando rischio minimo = MAP? E = ML?
> MAP se $\lambda_{11}=\lambda_{22}=0$ e $\lambda_{12}=\lambda_{21}$ (o in generale costo 0-1). ML se in più le priori sono uguali.

> [!question]- Nell'esempio dell'incendio, sopra quale posterior di "fuoco" chiamo i pompieri?
> $P(\text{fuoco}\mid\mathbf{x})\ge1/1001\approx0.1\%$.
