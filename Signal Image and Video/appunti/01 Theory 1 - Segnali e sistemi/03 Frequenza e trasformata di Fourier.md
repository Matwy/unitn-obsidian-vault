---
date: 2026/09/22
tags:
  - SIV/theory1
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Il concetto di frequenza e la trasformata di Fourier
Slide: [[01-theory-1.pdf#page=16|slide 16]] → [[01-theory-1.pdf#page=26|slide 26]] · [[00 Indice Theory 1|↑ Indice]]

## Il concetto di frequenza nei segnali ([[01-theory-1.pdf#page=16|slide 16]])
In fisica la **frequenza** è legata a eventi **periodici** (es. le oscillazioni di un pendolo).

Nei segnali il concetto è **più ampio**. Le **alte frequenze** sono associate a segnali che:
- presentano **più variazioni per unità di dominio** → simile alla periodicità (intuitivo)
- presentano **transizioni più ripide** → meno intuitivo

Nella slide: a sinistra segnali "lenti" (curva morbida, campana smussata) = **bassa frequenza**; a destra un segnale che oscilla rapidamente e un **rettangolo** (fronti verticali) = **alta frequenza**. Anche un segnale non periodico come il rettangolo "contiene" alte frequenze a causa dei suoi spigoli.

## Come misurare il contenuto in frequenza ([[01-theory-1.pdf#page=17|slide 17]], [[01-theory-1.pdf#page=18|slide 18]])
La definizione precedente è **qualitativa**. Spesso serve **calcolare con precisione** il contenuto in frequenza di un segnale (es. la somma di due sinusoidi della slide 17: qual è il suo contenuto in frequenza?).

Idea: della **sinusoide** conosciamo esattamente la frequenza. Se potessimo rappresentare un segnale generico come **combinazione di sinusoidi**, il suo contenuto in frequenza diventerebbe immediato.

Questo è possibile grazie a **Jean-Baptiste Joseph Fourier** (1768–1830) e alla sua trasformata.

## La trasformata di Fourier (FT) ([[01-theory-1.pdf#page=19|slide 19]])
Fourier dimostrò che un segnale può essere **scomposto in una serie infinita di onde sinusoidali**, con **ampiezza, frequenza e fase** variabili.

Per ogni frequenza, la FT fornisce:
- l'**ampiezza** → *quanto* quella frequenza è presente nel segnale
- la **fase** → *qual è lo sfasamento* (offset) di quella frequenza nel segnale
- per rappresentare entrambe serve una **funzione complessa**

## Calcolo per una singola frequenza ([[01-theory-1.pdf#page=20|slide 20]])
Per calcolare quanto una frequenza $f_0$ è presente in $x(t)$ dobbiamo "**correlare**" il segnale con la sinusoide a $f_0$:
1. **moltiplicare** il segnale per una sinusoide complessa a frequenza $f_0$
2. **integrare** su tutto il dominio
$$
X(f_0)=\int_{-\infty}^{+\infty}x(t)\,e^{-j2\pi f_0 t}\,dt
$$
dove, per la **formula di Eulero**:
$$
e^{-j2\pi f_0 t}=\cos(2\pi f_0 t) - j\sin(2\pi f_0 t)
$$

$X(f_0)$ è un **numero complesso** con:
- $|X(f_0)|$ → **modulo**: intensità della frequenza $f_0$ in $x(t)$
- $\arg X(f_0)$ → **fase**: sfasamento della frequenza $f_0$ in $x(t)$

NB: se $x(t)$ **non contiene** la frequenza $f_0$, $X(f_0)$ sarà **zero**.

> [!info] Perché "correlare" funziona
> Moltiplicare per una sinusoide e integrare misura quanto il segnale "va d'accordo" con quella sinusoide. Se $x$ oscilla alla stessa frequenza, il prodotto è sistematicamente positivo (o sistematicamente sfasato) e l'integrale è grande. Se oscilla a un'altra frequenza, il prodotto cambia segno continuamente e l'integrale si annulla. Usare la sinusoide **complessa** (coseno + seno insieme) rende il risultato indipendente dallo sfasamento: lo sfasamento finisce nella fase di $X(f_0)$.

## Dal tempo alla frequenza e ritorno ([[01-theory-1.pdf#page=21|slide 21]])
Estendendo il calcolo a tutto il dominio delle frequenze otteniamo la **trasformata diretta**:
$$
\boxed{\;X(f)=\int_{-\infty}^{+\infty}x(t)\,e^{-j2\pi ft}\,dt\;}\qquad\text{FOURIER TRANSFORM}
$$
È una **funzione continua di $f$** che restituisce **tutte** le (possibilmente infinite) componenti in frequenza di $x(t)$.

È anche possibile **ricostruire** $x(t)$ dalla sua rappresentazione in frequenza (**trasformata inversa**): si **sommano tutte le componenti**, ognuna con ampiezza e fase date dal corrispondente valore della FT:
$$
\boxed{\;x(t)=\int_{-\infty}^{+\infty}X(f)\,e^{+j2\pi ft}\,df\;}\qquad\text{INVERSE TRANSFORM}
$$
(differenze: segno **+** all'esponente, si integra in $df$.)

> [!important] La FT è reversibile
> Passare da tempo a frequenza e viceversa **non perde informazione**: $x(t)$ e $X(f)$ sono due descrizioni equivalenti dello stesso segnale.

## Esempi tipici: sinusoidi ([[01-theory-1.pdf#page=22|slide 22]])
Applicando la definizione a una sinusoide, solo la frequenza corrispondente all'ingresso "correla", tutte le altre danno zero:
- la trasformata di una sinusoide a frequenza $f_0$ è un **impulso in $f_0$** e zero altrove
- la differenza tra coseno e seno è solo uno **sfasamento** (fase)
$$
\mathcal{F}\{\cos 2\pi f_0 t\}=\frac{1}{2}\big[\delta(f-f_0)+\delta(f+f_0)\big]
$$
$$
\mathcal{F}\{\sin 2\pi f_0 t\}=\frac{1}{2j}\big[\delta(f-f_0)-\delta(f+f_0)\big]
$$

> [!info] NB: frequenze negative (slide 22)
> Per il modello matematico della trasformata, la rappresentazione in frequenza dei **segnali reali è simmetrica**: c'è sempre una controparte a **"frequenza negativa"** $-f_0$, **senza significato fisico**. Per questo la FT del coseno ha due impulsi, in $\pm f_0$. (Formalmente: per $x(t)$ reale, $X(-f)=X(f)^*$.)

## Esempi tipici: impulsi e costanti ([[01-theory-1.pdf#page=23|slide 23]])
Per quanto strano, un **impulso** (delta di Dirac) **contiene tutte le frequenze** con la stessa ampiezza e fase → la sua trasformata è una **costante** in frequenza.

Viceversa, la trasformata di una **costante** è un **impulso in frequenza** (in $f=0$): più intuitivo se pensiamo a una costante come a una sinusoide a **frequenza zero**.
$$
\boxed{\;\mathcal{F}\{\delta(t)\}=1\qquad\qquad \mathcal{F}\{1\}=\delta(f)\;}
$$

- **Intuizione 1**: un impulso è la **variazione più ripida possibile**; come tale contiene **tutte** le frequenze possibili.
- **Intuizione 2**: questo spiega anche perché gli impulsi sono così **rappresentativi di un sistema** (teorema di convoluzione): **eccitano tutte le frequenze** della risposta, quindi $h(t)$ rivela come il sistema tratta *ogni* frequenza.

## Esempi tipici: rettangoli ([[01-theory-1.pdf#page=24|slide 24]])
Il rettangolo $R_T(t)$ (durata $T$, ampiezza unitaria, centrato in $t=0$) ha come trasformata una **sinc**:
$$
\boxed{\;\mathcal{F}\{R_T(t)\}=T\,\frac{\sin(\pi fT)}{\pi fT}\triangleq \mathrm{sinc}(fT)\;}
$$
- Anche qui le **transizioni ripide** (i fronti) producono **infinite componenti in frequenza**, ma con un **fattore di smorzamento** proporzionale a $1/T$ (i lobi della sinc decrescono).
- Grafico: lobo principale alto $T$ centrato in $f=0$, zeri in $f=\pm 1/T, \pm 2/T,\dots$, lobi laterali sempre più piccoli.

> [!tip] Dualità (utile in Theory 2)
> Rettangolo nel tempo ⇔ sinc in frequenza, e **viceversa**: un filtro passa-basso ideale (rettangolo in frequenza) ha risposta all'impulso a **sinc** nel tempo. Più stretto il rettangolo, più larga la sinc.

## Torniamo all'esempio ([[01-theory-1.pdf#page=25|slide 25]])
Calcolando la FT del segnale della slide 16/17 otteniamo semplicemente **2 impulsi di ampiezza unitaria**:
- il primo rappresenta un **coseno a frequenza $f_0$** con **fase 0**
- il secondo un **coseno a frequenza $3f_0$** con **fase $2\pi/3$**

Il segnale era la **somma di due onde sinusoidali**: il modulo $|X(f)|$ lo mostra immediatamente (due righe in $f_0$ e $3f_0$), la fase dice come sono allineate.

## Più in generale ([[01-theory-1.pdf#page=26|slide 26]])
La FT dà una **percezione immediata del contenuto in frequenza** di un segnale generico sconosciuto: nella figura (Siemens, 2019) un segnale complicato nel tempo diventa in frequenza un insieme di **picchi** ben distinti, ciascuno una componente sinusoidale.

## Autoverifica
> [!question]- In che senso "frequenza" nei segnali è un concetto più ampio che in fisica?
> Non solo periodicità: alte frequenze = molte variazioni per unità di dominio **oppure** transizioni ripide (anche in segnali non periodici, es. rettangolo).

> [!question]- Scrivi trasformata diretta e inversa e spiega cosa rappresentano modulo e fase.
> $X(f)=\int x(t)e^{-j2\pi ft}dt$, $x(t)=\int X(f)e^{j2\pi ft}df$. $|X(f)|$ = quanto la frequenza $f$ è presente; $\arg X(f)$ = con che sfasamento.

> [!question]- Perché la FT usa una sinusoide complessa?
> Per catturare insieme ampiezza e fase: $e^{-j2\pi f t}=\cos - j\sin$, correla con coseno e seno contemporaneamente; il risultato complesso contiene modulo e fase.

> [!question]- FT di coseno, seno, delta, costante, rettangolo?
> $\cos\to\frac12[\delta(f-f_0)+\delta(f+f_0)]$; $\sin\to\frac{1}{2j}[\delta(f-f_0)-\delta(f+f_0)]$; $\delta(t)\to 1$; $1\to\delta(f)$; $R_T(t)\to T\,\mathrm{sinc}(fT)$.

> [!question]- Perché compaiono frequenze negative?
> Per la simmetria matematica della trasformata dei segnali reali ($X(-f)=X(f)^*$); non hanno significato fisico.

> [!question]- Perché l'impulso è così rappresentativo di un sistema?
> Perché contiene tutte le frequenze con la stessa ampiezza: la risposta all'impulso mostra come il sistema reagisce a ogni frequenza.

> [!question]- Perché un rettangolo ha infinite componenti in frequenza?
> Per i fronti ripidi; la sinc decade come $1/f$, quindi le componenti alte pesano sempre meno.
