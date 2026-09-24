---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 06 – DFT e filtraggio nel dominio della frequenza digitale
Slide: [[02-theory-2.pdf#page=31|slide 31]] → [[02-theory-2.pdf#page=36|slide 36]] · [[00 Indice Theory 2|↑ Indice]]

## Frequenze nel dominio numerico: la DFT ([[02-theory-2.pdf#page=31|slide 31]])
La rappresentazione in frequenza di Fourier ha una **controparte discreta**, la **Discrete Fourier Transform (DFT)**:
- data una **sequenza finita** di campioni, la DFT la converte in una sequenza finita di **coefficienti nel dominio della frequenza**, della **stessa lunghezza**
- ogni coefficiente della DFT è associato a una **sinusoide complessa**

Dato un segnale discreto $\{x_n\}$ di lunghezza $N$:
$$
\{x_n\} = x_0, x_1, \dots, x_{N-1}
$$
la sua DFT è la sequenza discreta $\{X_k\}$ di lunghezza $N$:
$$
\boxed{\;X_k = \sum_{n=0}^{N-1} x_n\cdot e^{-j\frac{2\pi}{N}kn}\;}\qquad k = 0,1,\dots,N-1 \qquad\text{(DFT)}
$$

> [!info] Confronto con la trasformata continua
> $X(f)=\int x(t)e^{-j2\pi ft}dt$ → l'integrale diventa una **somma** sui campioni, il tempo continuo $t$ diventa l'indice $n$, la frequenza continua $f$ diventa l'indice $k$ (frequenza $k/N$ cicli per campione).

## Funzioni base della DFT ([[02-theory-2.pdf#page=32|slide 32]], [[02-theory-2.pdf#page=33|slide 33]])
I termini esponenziali $e^{-j\frac{2\pi}{N}kn}$ rappresentano **sinusoidi complesse** (formula di **Eulero**: $e^{j\theta}=\cos\theta + j\sin\theta$) a **multipli $k$ della frequenza fondamentale**:

| $k$ | Significato |
|---|---|
| $k = 0$ | frequenza **zero** (**termine DC**, la media del segnale) |
| $k = 1$ | **frequenza fondamentale**: 1 ciclo su $N$ campioni |
| $k = K$ | **$K$-esima armonica**: $K$ cicli su $N$ campioni |
| $k = N-1$ | frequenza più alta: $N-1$ cicli su $N$ campioni |

Ogni sinusoide è **campionata in $N$ punti equispaziati** → alle armoniche più alte si verifica **aliasing**: una sinusoide con $k > N/2$ cicli su $N$ campioni, vista attraverso i campioni, è indistinguibile da una a $N-k$ cicli (frequenza "negativa").

**Grafico** (slide 33, con $N=8$): le funzioni base sono le **coseno** (parte reale) e le **seno** (parte immaginaria) a $k = 0,1,\dots,7$ cicli. La **frequenza più alta rappresentabile con 8 campioni** è $k = N/2 = 4$ cicli (un campione su, uno giù: $+1,-1,+1,-1,\dots$) — è il criterio di Nyquist nel discreto.

> [!info] Perché la DFT ha proprio N coefficienti
> Servono $N$ numeri per descrivere $N$ campioni. I coefficienti $X_k$ per $k>N/2$ sono le "frequenze negative": per un segnale reale $X_{N-k}=X_k^*$ (coniugato), quindi l'informazione utile sta in $k=0,\dots,N/2$.

## DFT inversa e trasformata veloce ([[02-theory-2.pdf#page=34|slide 34]])
Dati i coefficienti della DFT è possibile **ricostruire** la sequenza originale come **somma pesata delle funzioni base**:
$$
\boxed{\;x_n = \frac{1}{N}\sum_{k=0}^{N-1} X_k\cdot e^{+j\frac{2\pi}{N}kn}\;}\qquad\text{(IDFT)}
$$
(differenze rispetto alla DFT: segno **+** all'esponente e fattore $1/N$).

**Complessità**:
- DFT e IDFT dirette richiedono $N$ operazioni prodotto-somma **per ogni campione** → complessità totale $O(N^2)$.
- Esiste un algoritmo veloce, la **Fast Fourier Transform (FFT)**, che dà **lo stesso risultato** con complessità $O(N\log N)$.
- La FFT è diffusissima e implementata in quasi tutte le librerie di signal processing e matematica (es. `numpy.fft`).

> [!example] Quanto conta (non nelle slide)
> Con $N = 1024$: DFT diretta $\approx 10^6$ operazioni, FFT $\approx 10^4$. Con $N=10^6$ il rapporto è $\sim 50\,000\times$.

## Filtri discreti nel dominio DFT ([[02-theory-2.pdf#page=35|slide 35]])
Esattamente come lavoriamo nel dominio di Fourier con i segnali continui, possiamo farlo con quelli discreti:
- la **convoluzione** nel tempo discreto diventa un **prodotto** nel dominio DFT
- nel dominio discreto basta **moltiplicare campione per campione** i coefficienti
- per farlo le due sequenze devono avere la **stessa lunghezza**: si applica **zero-padding** (si aggiungono zeri) alla sequenza più corta (di solito il filtro)

```mermaid
graph LR
  S[segnale<br/>TEMPO] -- DFT --> SS[spettro del segnale]
  F[filtro + padding<br/>TEMPO] -- DFT --> FS[spettro del filtro]
  SS --> P((×))
  FS --> P
  P --> YS[spettro del<br/>segnale filtrato]
  YS -- IDFT --> Y[segnale filtrato<br/>TEMPO]
```

**Procedura**:
1. DFT del segnale → spettro del segnale
2. zero-padding del filtro alla lunghezza del segnale, poi DFT → spettro del filtro
3. prodotto elemento per elemento → spettro del segnale filtrato
4. IDFT → segnale filtrato nel tempo

> [!tip] Perché conviene
> Convoluzione diretta: $O(N\cdot M)$. Via FFT: $O(N\log N)$ indipendentemente da $M$. Per filtri lunghi la via in frequenza vince.

> [!warning] Approfondimento (non nelle slide)
> Il prodotto di DFT corrisponde a una convoluzione **circolare** (la sequenza è trattata come periodica). Per ottenere la convoluzione lineare "vera" si fa zero-padding di **entrambe** le sequenze a lunghezza $\ge N+M-1$.

## Esempi in Python ([[02-theory-2.pdf#page=36|slide 36]])
- FMP notebooks (audiolabs Erlangen): https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html
- Raccolta di librerie audio Python: https://github.com/andreimatveyeu/awesome-python-audio

## Autoverifica
> [!question]- Scrivi DFT e IDFT e indica le differenze tra le due.
> $X_k=\sum_{n=0}^{N-1}x_ne^{-j\frac{2\pi}{N}kn}$, $x_n=\frac{1}{N}\sum_{k=0}^{N-1}X_ke^{+j\frac{2\pi}{N}kn}$. Cambia il segno dell'esponente e c'è il fattore $1/N$ nell'inversa.

> [!question]- Cosa rappresenta il coefficiente $X_k$? E $X_0$?
> Il peso della sinusoide complessa con $k$ cicli su $N$ campioni. $X_0$ è il termine DC (somma/media dei campioni).

> [!question]- Qual è la frequenza massima rappresentabile con $N$ campioni e perché?
> $k=N/2$ cicli su $N$ campioni (2 campioni per periodo): oltre c'è aliasing, le armoniche $k>N/2$ coincidono con quelle a $N-k$ cicli. È Nyquist nel discreto.

> [!question]- Complessità di DFT e FFT?
> DFT: $O(N^2)$ ($N$ prodotti-somma per ciascuno degli $N$ coefficienti). FFT: $O(N\log N)$, stesso risultato.

> [!question]- Come si filtra un segnale discreto nel dominio DFT?
> Zero-padding del filtro alla lunghezza del segnale, DFT di entrambi, prodotto elemento per elemento, IDFT. La convoluzione nel tempo è diventata un prodotto in frequenza.
