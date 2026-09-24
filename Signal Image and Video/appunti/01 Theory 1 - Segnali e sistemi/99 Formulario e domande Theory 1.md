---
date: 2026/09/22
tags:
  - SIV/theory1
  - ripasso
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Formulario e domande Theory 1
[[00 Indice Theory 1|↑ Indice]] · Slide riassuntiva: [[01-theory-1.pdf#page=32|slide 32]]

## Cosa abbiamo imparato ([[01-theory-1.pdf#page=32|slide 32]])
- I **segnali** trasportano informazione, i **sistemi** servono a manipolarli.
- I sistemi **LTI** sono particolarmente facili da trattare: la loro risposta si calcola dalla **risposta all'impulso** con il **teorema di convoluzione**.
- I sistemi **non LTI** si possono studiare solo in termini di **relazione ingresso/uscita** (a un istante fissato).
- I segnali si possono **scomporre in sinusoidi** grazie alla **trasformata di Fourier**: questo permette di capirne il **contenuto in frequenza**.
- La trasformata di Fourier è **reversibile**: si passa da tempo a frequenza e viceversa **senza perdere informazione**.
- Nel dominio di Fourier è molto più facile capire il comportamento dei sistemi (**filtri**), ma questo vale **solo per sistemi LTI**.

## Formulario
| Concetto | Formula | Appunti |
|---|---|---|
| Sistema | $y(\cdot)=\Im\big(x(\cdot)\big)$ | [[01 Segnali e sistemi]] |
| Linearità | $\Im(\alpha x_i+\beta x_j)=\alpha y_i+\beta y_j$ | [[02 Sistemi LTI, risposta all'impulso e convoluzione]] |
| Tempo-invarianza | $\Im(x(t))=y(t)\Rightarrow\Im(x(t-T))=y(t-T)$ | |
| Approssimazione a rettangoli | $x_R(t)=\sum_k x(k\Delta T)\,R(t-k\Delta T)\,\Delta T$ | |
| Delta di Dirac | $\delta(t)=\lim_{\Delta T\to0}R(t)$: durata 0, ampiezza ∞, area 1 | |
| Proprietà di campionamento | $\int x(\tau)\delta(t-\tau)d\tau=x(t)$ | |
| **Convoluzione** | $y(t)=\int_{-\infty}^{+\infty}x(\tau)h(t-\tau)d\tau=x(t)*h(t)$ | |
| Relazione I/O (non LTI) | $v_{out}=g(v_{in})$, retta se LTI | |
| **Trasformata di Fourier** | $X(f)=\int_{-\infty}^{+\infty}x(t)e^{-j2\pi ft}dt$ | [[03 Frequenza e trasformata di Fourier]] |
| Trasformata inversa | $x(t)=\int_{-\infty}^{+\infty}X(f)e^{+j2\pi ft}df$ | |
| Eulero | $e^{-j2\pi ft}=\cos2\pi ft-j\sin2\pi ft$ | |
| Modulo / fase | $\lvert X(f)\rvert$ = quanto, $\arg X(f)$ = sfasamento | |
| FT coseno | $\frac12[\delta(f-f_0)+\delta(f+f_0)]$ | |
| FT seno | $\frac{1}{2j}[\delta(f-f_0)-\delta(f+f_0)]$ | |
| FT impulso / costante | $\mathcal{F}\{\delta(t)\}=1$, $\mathcal{F}\{1\}=\delta(f)$ | |
| FT rettangolo | $\mathcal{F}\{R_T(t)\}=T\frac{\sin\pi fT}{\pi fT}=\mathrm{sinc}(fT)$ | |
| **Convoluzione ⇔ prodotto** | $\mathcal{F}\{x*h\}=X(f)H(f)=Y(f)$ | [[04 Filtri lineari nel dominio della frequenza]] |
| Risposta in frequenza | $H(f)=\mathcal{F}\{h(t)\}$ | |

## Tabella dei filtri
| Filtro | Taglia | Lascia | Uso |
|---|---|---|---|
| LPF | alte | basse | rumore, smoothing |
| HPF | basse | alte | evidenziare variazioni |
| BPF | basse e alte | banda intermedia | separazione, interferenze, rumore |
| All-pass | niente | tutto | (solo fase) |
| Notch | una banda stretta | il resto | rimuovere una frequenza specifica |

## Domande da orale
> [!question]- Cosa sono segnale e sistema? Perché i sistemi LTI sono speciali?
> Segnale: funzione che porta informazione (variazione di una grandezza fisica in un dominio). Sistema: apparato hw/sw che modifica un segnale. Solo per i sistemi LTI si può scrivere analiticamente la risposta a qualsiasi ingresso (convoluzione con $h$).

> [!question]- Definisci sistema lineare e tempo-invariante.
> Lineare: vale la sovrapposizione, $\Im(\alpha x_i+\beta x_j)=\alpha y_i+\beta y_j$. Tempo-invariante: traslare l'ingresso trasla l'uscita della stessa quantità.

> [!question]- Ricava il teorema di convoluzione.
> Approssimo $x$ con rettangoli di area unitaria pesati; per linearità e tempo-invarianza la risposta è la somma pesata delle risposte al rettangolo traslate; per $\Delta T\to0$ rettangolo → $\delta$, $h_R\to h$, somma → integrale: $y=\int x(\tau)h(t-\tau)d\tau$.

> [!question]- Cos'è la delta di Dirac e perché è "rappresentativa" di un sistema?
> Limite del rettangolo unitario: durata 0, ampiezza ∞, area 1. La sua FT è costante: contiene tutte le frequenze, quindi $h(t)$ mostra come il sistema tratta ogni frequenza.

> [!question]- Come si studia un sistema non LTI?
> Con la relazione ingresso/uscita $v_{out}=g(v_{in})$, valida solo punto per punto (non nel tempo). La convoluzione non vale.

> [!question]- Cos'è la frequenza in un segnale non periodico?
> Alte frequenze = molte variazioni per unità di dominio o transizioni ripide (es. spigoli di un rettangolo).

> [!question]- Definisci la trasformata di Fourier e spiega cosa rappresentano modulo e fase. È reversibile?
> $X(f)=\int x(t)e^{-j2\pi ft}dt$: correlazione del segnale con la sinusoide complessa a frequenza $f$. Modulo = quanto la frequenza è presente, fase = sfasamento. Sì, $x(t)=\int X(f)e^{j2\pi ft}df$, senza perdita.

> [!question]- Trasformata di sinusoide, impulso, costante, rettangolo?
> Sinusoide: impulsi in $\pm f_0$ (coseno reale, seno immaginario). Impulso: costante 1. Costante: $\delta(f)$. Rettangolo di durata $T$: sinc con lobi che decadono $\propto 1/T$.

> [!question]- Perché nello spettro compaiono frequenze negative?
> Simmetria matematica della FT dei segnali reali; nessun significato fisico.

> [!question]- Cosa succede alla convoluzione nel dominio di Fourier? Cos'è $H(f)$?
> Diventa un prodotto: $Y(f)=X(f)H(f)$. $H(f)$ è la risposta in frequenza, FT di $h(t)$, e determina completamente il sistema LTI.

> [!question]- Come si progetta un filtro per ripulire una voce dal rumore?
> Voce e rumore hanno spettri diversi: si usa un passa-banda con $H(f)\approx1$ sulla banda della voce e $\approx0$ altrove. Nel tempo $h(t)$ è una sorta di sinc.

> [!question]- Elenca i tipi di filtri lineari e le applicazioni.
> LPF (rumore), HPF (variazioni/bordi), BPF (separazione, interferenze), all-pass (nessuna modifica), notch (taglio di una frequenza).
