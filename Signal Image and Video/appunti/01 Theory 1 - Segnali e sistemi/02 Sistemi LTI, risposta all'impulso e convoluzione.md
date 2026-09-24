---
date: 2026/09/22
tags:
  - SIV/theory1
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Sistemi LTI, risposta all'impulso e convoluzione
Slide: [[01-theory-1.pdf#page=7|slide 7]] → [[01-theory-1.pdf#page=15|slide 15]] · [[00 Indice Theory 1|↑ Indice]]

## Sistemi lineari tempo-invarianti, LTI ([[01-theory-1.pdf#page=7|slide 7]])
Un sistema è **lineare** se soddisfa la **proprietà di sovrapposizione** (*superposition*):
$$
\forall x_i(t):\ \Im\big(x_i(t)\big)=y_i(t),\qquad \forall x_j(t):\ \Im\big(x_j(t)\big)=y_j(t)
$$
$$
\Im\big(\alpha x_i(t)+\beta x_j(t)\big) = \alpha y_i(t) + \beta y_j(t)\qquad \forall\alpha,\beta
$$
In parole: la risposta a una **combinazione lineare** di ingressi è la **stessa combinazione lineare** delle risposte.

Un sistema è **tempo-invariante** se soddisfa la **proprietà di traslazione temporale** (*time-shift*):
$$
\forall x(t):\ \Im\big(x(t)\big)=y(t)\;\Rightarrow\;\Im\big(x(t-T)\big)=y(t-T)
$$
In parole: se **ritardo l'ingresso** di $T$, l'uscita è la stessa di prima, **ritardata di $T$**. Il sistema si comporta allo stesso modo in ogni istante.

Un sistema che soddisfa **entrambe** le proprietà si chiama **LTI** (*Linear Time-Invariant*).

> [!example] Esempi (non nelle slide)
> - Amplificatore ideale $y=2x$: lineare e tempo-invariante → LTI.
> - $y = x^2$: non lineare ($ (x_1+x_2)^2 \ne x_1^2+x_2^2$).
> - $y(t)=x(t)\cos(t)$: lineare ma **non** tempo-invariante (il comportamento dipende dall'istante).
> - Un filtro RC, un cavo, una media mobile: LTI.

## Risposta dei sistemi LTI: l'idea ([[01-theory-1.pdf#page=8|slide 8]])
Dato un sistema LTI, possiamo calcolare la risposta a **qualsiasi** segnale d'ingresso se conosciamo la risposta a **una sola funzione speciale**: l'**impulso unitario** $\delta(t)$.

Ci si arriva in tre passi.

## Step 1: approssimare l'ingresso con rettangoli ([[01-theory-1.pdf#page=9|slide 9]])
Approssimiamo l'ingresso $x(t)$ con una serie di **onde rettangolari** $R(t)$ di **durata fissa $\Delta T$** e **area unitaria** (quindi altezza $1/\Delta T$):
$$
x_R(t)=\sum_k x(k\Delta T)\cdot R(t-k\Delta T)\cdot\Delta T\;\approx\;x(t)
$$
- $R(t-k\Delta T)$: rettangolo spostato nella posizione $k$-esima
- $x(k\Delta T)\cdot\Delta T$: peso = valore del segnale in quel punto × larghezza (così area del rettangolo pesato = $x(k\Delta T)\cdot\Delta T$, altezza = $x(k\Delta T)$)

Il risultato $x_R(t)$ è una versione "a gradini" di $x(t)$.

## Step 2: risposta ai rettangoli ([[01-theory-1.pdf#page=10|slide 10]])
Osserviamo la risposta del sistema a $R(t)$ e chiamiamola $h_R(t)$: basta **dare in ingresso $R(t)$ e misurare l'uscita**.

Poiché il sistema è **LTI**:
- **linearità** → la risposta a una **somma pesata** di ingressi $R(t)$ è la **somma pesata** (stessi pesi) delle uscite $h_R(t)$
- **tempo-invarianza** → una **traslazione** di $R(t)$ di un intervallo qualsiasi produce l'uscita $h_R(t)$ **traslata** dello stesso intervallo

Quindi:
$$
y_R(t)=\sum_k x(k\Delta T)\cdot h_R(t-k\Delta T)\cdot\Delta T\;\approx\;y(t)
$$
È la **stessa formula dello step 1** con $R$ sostituito da $h_R$: ogni rettangolo dell'ingresso è stato sostituito dalla risposta del sistema a quel rettangolo.

## Step 3: al limite, l'impulso ([[01-theory-1.pdf#page=11|slide 11]])
Miglioriamo l'approssimazione mandando $\Delta T\to 0$.

Al limite $R(t)$ diventa una funzione con **durata nulla** e **ampiezza infinita**, ma sempre **area unitaria**. È una funzione puramente teorica, detta **impulso unitario** o **delta di Dirac**, rappresentata con una **freccia verticale**:
$$
\lim_{\Delta T\to 0} R(t) = \delta(t)
$$
- Di conseguenza $h_R(t)$ diventa la risposta a un impulso unitario, detta **risposta all'impulso** $h(t)$ (*impulse response*).
- $x(t)$ diventa una serie infinita di impulsi consecutivi: la sommatoria diventa un **integrale** (e $\Delta T$ diventa $d\tau$). Lo stesso vale per $y_R(t)$:
$$
\lim_{\Delta T\to 0}x_R(t)=\int_{-\infty}^{+\infty}x(\tau)\,\delta(t-\tau)\,d\tau = x(t)
$$
$$
\boxed{\;\lim_{\Delta T\to 0}y_R(t)=\int_{-\infty}^{+\infty}x(\tau)\,h(t-\tau)\,d\tau = y(t)\;}
$$

> [!info] Proprietà di campionamento della delta
> La prima formula dice che $\int x(\tau)\delta(t-\tau)d\tau = x(t)$: convolvere con la delta **restituisce il segnale stesso** (la delta è l'elemento neutro della convoluzione). Verrà usata anche in [[02 Campionamento, Nyquist e aliasing|Theory 2]].

## Teorema di convoluzione ([[01-theory-1.pdf#page=12|slide 12]])
Dato un sistema LTI con risposta all'impulso $h(t)$, la risposta a un generico ingresso $x(t)$ è:
$$
\boxed{\;y(t)=\int_{-\infty}^{+\infty}x(\tau)\,h(t-\tau)\,d\tau = x(t)*h(t)\;}\qquad\text{INTEGRALE DI CONVOLUZIONE}
$$

- Per un sistema LTI **basta conoscere la risposta all'impulso** per calcolare analiticamente la risposta a **qualsiasi** ingresso.
- L'integrale però può essere **difficile da risolvere**: in generale è fattibile con funzioni semplici (metodi matematici o grafici) o con **calcolo numerico** (→ [[05 Sistemi numerici e convoluzione discreta|convoluzione discreta, Theory 2]]).

> [!info] Come si legge $x(\tau)h(t-\tau)$
> Si fissa l'istante di uscita $t$. Si prende $h$, la si **ribalta** ($h(-\tau)$) e la si **trasla** in $t$. Si moltiplica punto per punto con $x(\tau)$ e si integra (area del prodotto). Ripetendo per ogni $t$ si ottiene $y(t)$. La convoluzione è **commutativa**: $x*h = h*x$.

## Esempio di convoluzione ([[01-theory-1.pdf#page=13|slide 13]])
$x(t)$ = rettangolo, $h(t)$ = rettangolo più stretto.
1. Si disegna $x(\tau)$ e $h(t-\tau)$ (ribaltato e traslato) sull'asse $\tau$.
2. Si fa **scorrere** $h(t-\tau)$ da sinistra a destra; a ogni $t$ l'uscita $y(t)$ è l'**area della sovrapposizione** (in verde nella slide).
3. Risultato: un **trapezio** con larghezza uguale alla somma delle due larghezze dei due rettangoli. Zero finché non si toccano, cresce linearmente mentre $h$ entra in $x$, costante (plateau) quando $h$ è tutta dentro $x$, decresce linearmente mentre esce.

> [!tip] Caso particolare
> Se i due rettangoli hanno la **stessa** larghezza il plateau ha lunghezza zero e il risultato è un **triangolo**.

## E se il sistema non è LTI? ([[01-theory-1.pdf#page=14|slide 14]])
Se il sistema **non è LTI**, la risposta all'impulso **esiste**, ma **non descrive il comportamento** del sistema per un ingresso generico.
- Mancano le due proprietà fondamentali (sovrapposizione e tempo-invarianza) → il **teorema di convoluzione non vale**.
- Possiamo solo rappresentare il comportamento del sistema in un **punto specifico** del dominio: la **relazione ingresso/uscita**.

## Relazione ingresso/uscita ([[01-theory-1.pdf#page=15|slide 15]])
La **relazione ingresso/uscita** (*input/output relationship*) determina il **valore di uscita per un dato valore di ingresso**: $v_{out}=g(v_{in})$.
- **Non è una funzione del tempo o dello spazio**: esprime semplicemente il comportamento del sistema in un punto specifico del dominio d'ingresso.
- Nella slide: la curva $v_{out}$ vs $v_{in}$ di un sistema **non lineare** (a "S", tipica saturazione di un amplificatore).

> [!info] NB (slide 15)
> Per un sistema **LTI** la relazione ingresso/uscita esiste ed è semplicemente una **retta** (per l'origine): $v_{out}=k\,v_{in}$.

## Autoverifica
> [!question]- Definisci linearità e tempo-invarianza con le formule.
> Linearità: $\Im(\alpha x_i+\beta x_j)=\alpha y_i+\beta y_j$. Tempo-invarianza: se $\Im(x(t))=y(t)$ allora $\Im(x(t-T))=y(t-T)$.

> [!question]- Cos'è la delta di Dirac e come si ottiene dal rettangolo?
> Limite per $\Delta T\to 0$ di un rettangolo di durata $\Delta T$ e area unitaria: durata nulla, ampiezza infinita, area 1. Si disegna come una freccia.

> [!question]- Ricava il teorema di convoluzione nei tre step.
> (1) $x\approx\sum_k x(k\Delta T)R(t-k\Delta T)\Delta T$; (2) per linearità + tempo-invarianza $y\approx\sum_k x(k\Delta T)h_R(t-k\Delta T)\Delta T$; (3) $\Delta T\to 0$: $R\to\delta$, $h_R\to h$, la somma diventa $y(t)=\int x(\tau)h(t-\tau)d\tau$.

> [!question]- Perché la risposta all'impulso caratterizza completamente un sistema LTI?
> Perché ogni ingresso è una somma (integrale) di impulsi pesati e traslati; per linearità e tempo-invarianza l'uscita è la stessa somma di $h$ pesate e traslate, cioè la convoluzione.

> [!question]- Cosa succede se il sistema non è LTI?
> $h(t)$ esiste ma non basta: il teorema di convoluzione non vale. Si usa la relazione ingresso/uscita $v_{out}=g(v_{in})$, valida solo punto per punto. Per un LTI è una retta.

> [!question]- Convoluzione di due rettangoli: che forma ha?
> Trapezio (triangolo se hanno la stessa larghezza): area della sovrapposizione mentre uno scorre sull'altro.
