---
date: 2026/09/22
tags:
  - SIV/theory1
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – FT e sistemi LTI: filtri lineari nel dominio della frequenza
Slide: [[01-theory-1.pdf#page=27|slide 27]] → [[01-theory-1.pdf#page=31|slide 31]] · [[00 Indice Theory 1|↑ Indice]]

## FT e risposta dei sistemi LTI ([[01-theory-1.pdf#page=27|slide 27]])
Abbiamo visto che la risposta di un sistema LTI si calcola **conoscendo la risposta all'impulso**, ma la **convoluzione** può essere difficile da calcolare.

Si dimostra che **nel dominio di Fourier la convoluzione diventa un semplice prodotto**:
$$
\boxed{\;\mathcal{F}\{x(t)*h(t)\}=\mathcal{F}\{x(t)\}\cdot\mathcal{F}\{h(t)\}=X(f)\cdot H(f)=Y(f)\;}
$$

- La trasformata della risposta all'impulso $h(t)$ si chiama **risposta in frequenza** $H(f)$ del sistema LTI, e **determina completamente** il comportamento del sistema.
- $|H(f)|$ dice di quanto il sistema **amplifica/attenua** ogni frequenza, $\arg H(f)$ di quanto la **sfasa**.

> [!warning] NB (slide 27)
> Questo vale **solo per sistemi LTI**.

> [!info] Perché è così comodo
> Convoluzione = integrale per ogni istante $t$. Prodotto = una moltiplicazione per ogni frequenza. Inoltre in frequenza si **vede** cosa fa il filtro: dove $H(f)\approx 1$ lascia passare, dove $H(f)\approx 0$ taglia.

## Applichiamo quanto visto ([[01-theory-1.pdf#page=28|slide 28]])
Problema: hai un **suono immerso nel rumore** e vuoi progettare un sistema che **riduca il rumore preservando il suono**.
```
suono + rumore  ──►  [ sistema LTI ]  ──►  suono (quasi) pulito
```

## Filtri lineari: come ci siamo riusciti ([[01-theory-1.pdf#page=29|slide 29]])
- Tipicamente i segnali hanno **spettri di frequenza diversi**.
- I **filtri lineari modificano le componenti dello spettro**.
- Nell'esempio, **voce e rumore occupano frequenze diverse**: possiamo **attenuare il rumore dove la voce è meno rilevante**.

Notazione della slide:

| Simbolo | Significato |
|---|---|
| $S(f)$ | spettro del segnale (voce): concentrato a frequenze medio-basse |
| $N(f)$ | spettro del rumore: largo, copre tutte le frequenze |
| $X(f)=S(f)+N(f)$ | spettro di segnale + rumore (l'ingresso del filtro) |
| $H(f)$ | risposta in frequenza del filtro: ≈1 dove c'è la voce, ≈0 altrove |
| $Y(f)=X(f)\cdot H(f)$ | spettro del segnale filtrato: la voce è rimasta, il rumore fuori banda è sparito |

Il rumore che cade **dentro** la banda della voce non può essere rimosso da un filtro lineare: si elimina solo quello che sta a frequenze dove la voce non c'è.

## Filtro passa-banda ([[01-theory-1.pdf#page=30|slide 30]])
Il filtro della slide precedente si chiama **passa-banda** (*bandpass*, **BPF**):
- **taglia (attenua) le frequenze basse e alte** e lascia quasi inalterate quelle **intermedie**
- i tagli inferiore/superiore si posizionano in modo da **preservare il segnale voluto** (voce) e **rimuovere il più possibile** quello indesiderato (rumore)

Nel dominio della **frequenza** (Fourier) il comportamento è facile da capire:
$$
Y(f)=X(f)\cdot H(f)
$$
Nel dominio del **tempo** è molto più difficile:
$$
y(t)=x(t)*h(t)
$$
dove $h(t)$ è la trasformata inversa di $H(f)$, tipicamente **una specie di sinc** (perché $H(f)$ è più o meno un rettangolo in frequenza → [[03 Frequenza e trasformata di Fourier|dualità rettangolo/sinc]]).

## Tipi di filtri ([[01-theory-1.pdf#page=31|slide 31]])
Allo stesso modo si definiscono vari tipi di filtri, utili per applicazioni diverse:

| Filtro | Cosa fa | $H(f)$ |
|---|---|---|
| **Passa-basso** (LPF, *low-pass*) | taglia le **alte** frequenze, lascia le basse | ≈1 per $\lvert f\rvert<f_c$, 0 oltre |
| **Passa-alto** (HPF, *high-pass*) | taglia le **basse** frequenze, lascia le alte | 0 per $\lvert f\rvert<f_c$, ≈1 oltre |
| **Passa-banda** (BPF, *band-pass*) | lascia solo una **banda** intermedia | ≈1 in $[f_1,f_2]$ |
| **Passa-tutto** (*all-pass*) | lascia il segnale **inalterato** (in modulo; può cambiare la fase) | $\lvert H(f)\rvert=1$ |
| **Notch** | taglia **una parte specifica** dello spettro lasciando il resto | 0 in una banda stretta, 1 altrove |

**Uso tipico**:

| Applicazione                                         | Filtro     |
| ---------------------------------------------------- | ---------- |
| Rimozione del rumore                                 | LPF, BPF   |
| Rimozione di interferenze (es. il ronzio a 50 Hz)    | BPF, notch |
| Separazione di segnali                               | BPF        |
| Evidenziare le variazioni (es. bordi in un'immagine) | HPF        |

> [!tip] Collegamento con le immagini
> Le stesse idee valgono nel dominio spaziale: un LPF su un'immagine la **sfoca** (smoothing, riduce il rumore), un HPF **esalta i bordi** (le variazioni ripide sono alte frequenze).

## Autoverifica
> [!question]- Enuncia il teorema di convoluzione nel dominio di Fourier. Cos'è $H(f)$?
> $\mathcal{F}\{x*h\}=X(f)H(f)$. $H(f)=\mathcal{F}\{h(t)\}$ è la risposta in frequenza: determina completamente il sistema LTI.

> [!question]- Perché conviene lavorare in frequenza per i filtri?
> La convoluzione diventa un prodotto punto per punto e si vede subito quali frequenze passano ($H\approx1$) e quali sono tagliate ($H\approx0$).

> [!question]- Come si progetta un filtro per togliere il rumore dalla voce? Che limite ha?
> Si sceglie $H(f)$ ≈1 sulla banda della voce e ≈0 fuori (passa-banda). Il rumore dentro la banda della voce non si può togliere.

> [!question]- Elenca i tipi di filtro e un uso per ciascuno.
> LPF (rumore), HPF (evidenziare variazioni), BPF (separazione segnali, interferenze), all-pass (nessuna modifica), notch (rimuovere una frequenza specifica).

> [!question]- Perché la risposta all'impulso di un passa-banda è "una specie di sinc"?
> Perché $H(f)$ è approssimativamente un rettangolo in frequenza, e la trasformata inversa di un rettangolo è una sinc.

> [!question]- Il teorema di convoluzione vale per un amplificatore in saturazione?
> No: è non lineare, quindi non LTI. Si descrive solo con la relazione ingresso/uscita.
