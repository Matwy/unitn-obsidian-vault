---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 05 – Sistemi numerici e convoluzione discreta
Slide: [[02-theory-2.pdf#page=24|slide 24]] → [[02-theory-2.pdf#page=30|slide 30]] · [[00 Indice Theory 2|↑ Indice]]

## Sistemi numerici ([[02-theory-2.pdf#page=24|slide 24]])
Per trattare segnali numerici servono **sistemi numerici**: un sistema numerico accetta segnali numerici in ingresso e produce segnali numerici in uscita.

In linea di principio possiamo **convertire un sistema analogico in uno numerico** in due modi:
1. **campionando la risposta all'impulso** $h(t)$ → $h(n)$
2. nel dominio di Fourier, applicando la **trasformata discreta** (DFT, vedi [[06 DFT e filtraggio nel dominio digitale]])

Nel primo caso si ottiene tipicamente un **numero infinito di campioni** nella risposta all'impulso → filtro **IIR** (*Infinite Impulse Response*).
- È possibile **tagliare** la risposta con una **finestratura** (*windowing*) → questo però introduce **aliasing** (distorsione nello spettro).
- Ciò che si ottiene è il cosiddetto filtro **FIR** (*Finite Impulse Response*).

> [!info] NB (slide 24)
> Una trattazione rigorosa richiede matematica complessa (**trasformata z**), che non vediamo.

## Esempio: filtro passa-basso ([[02-theory-2.pdf#page=25|slide 25]], [[02-theory-2.pdf#page=26|slide 26]])
- Il **passa-basso ideale** ha una risposta in frequenza $H_{LPF}(f)$ **rettangolare** (1 fino alla frequenza di taglio $f_c$, 0 oltre).
- La corrispondente **risposta all'impulso è una sinc** (trasformata inversa del rettangolo).
- Campionando la sinc alla frequenza di Nyquist si ottiene:
$$
h_D(n) = 2f_s\,\frac{\sin(2\pi n f_c)}{2\pi n f_c}
$$
che ha **UN NUMERO INFINITO DI CAMPIONI** (la sinc non si annulla mai definitivamente, decade come $1/n$).

**Problema** (slide 26): questo filtro **non è implementabile** in pratica → infinite operazioni per ogni campione in ingresso.

**Soluzione**: **tagliare** (*clip*) la sinc a un punto $M$ "abbastanza grande". La risposta finestrata $h_{DW}(n)$ (*D* = discreta, *W* = windowed) introduce però un **errore**. La risposta in frequenza del filtro finestrato mostra:
- una **regione di transizione** (il taglio non è più verticale, ma ha una pendenza)
- delle **oscillazioni** (*ripples*) nella banda passante e in quella attenuata

> [!info] NB (slide 26)
> Tecniche più sofisticate (finestre non rettangolari, es. Hamming, Hann) possono limitare questi problemi.

## Risposta del sistema nel dominio numerico ([[02-theory-2.pdf#page=27|slide 27]])
Una volta calcolata la risposta all'impulso discreta $h_{DW}(n)$, l'**uscita** si calcola con la **convoluzione discreta**, versione discreta della convoluzione analogica (l'integrale diventa una sommatoria):
$$
y(n) = \sum_{k=-\infty}^{+\infty} x(k)\,h_{DW}(n-k)
$$

Se il numero di campioni del filtro è limitato a $M$:
$$
y(n) = \sum_{k=-M/2}^{M/2} x(k)\,h_{DW}(n-k)
$$
→ **$M$ operazioni prodotto-somma per ogni campione** di uscita.

> [!info] Come leggerla
> Per calcolare l'uscita in $n$: si **ribalta** il filtro ($h(-k)$), lo si **trasla** in $n$, si moltiplica campione per campione con l'ingresso e si **somma**. La convoluzione è commutativa, quindi si può anche scrivere $y(n)=\sum_k h_{DW}(k)\,x(n-k)$: è la forma usata nello pseudocodice.

## Esempio di convoluzione discreta ([[02-theory-2.pdf#page=28|slide 28]])
- Filtro: $h_{DW}(n) = [1\ 0\ 2]$ → ribaltato: $h_{DW}(-n) = [2\ 0\ 1]$
- Ingresso: $x(n) = [1\ 2\ 3\ 1\ 0\ 2]$

Si fa **scorrere** il filtro ribaltato $[2\ 0\ 1]$ lungo l'ingresso; a ogni posizione si moltiplicano i campioni sovrapposti e si sommano:

| Posizione | Campioni di $x$ sotto $[2\ 0\ 1]$ | Calcolo | $y(n)$ |
|---|---|---|---|
| nessuna sovrapposizione | – | – | **0** |
| 1 | $[\,\cdot\ \cdot\ 1]$ | $1\cdot 1$ | **1** |
| 2 | $[\,\cdot\ 1\ 2]$ | $0\cdot 1 + 1\cdot 2$ | **2** |
| 3 | $[1\ 2\ 3]$ | $2\cdot 1 + 0\cdot 2 + 1\cdot 3$ | **5** |
| 4 | $[2\ 3\ 1]$ | $2\cdot 2 + 0\cdot 3 + 1\cdot 1$ | **5** |
| 5 | $[3\ 1\ 0]$ | $2\cdot 3 + 0\cdot 1 + 1\cdot 0$ | **6** |
| 6 | $[1\ 0\ 2]$ | $2\cdot 1 + 0\cdot 0 + 1\cdot 2$ | **4** |
| 7 | $[0\ 2\ \cdot]$ | $2\cdot 0 + 0\cdot 2$ | **0** |
| 8 | $[2\ \cdot\ \cdot]$ | $2\cdot 2$ | **4** |
| nessuna sovrapposizione | – | – | **0** |

Risultato: $y(n) = [0\ 1\ 2\ 5\ 5\ 6\ 4\ 0\ 4\ 0]$.

> [!tip] Lunghezza dell'uscita
> Convolvendo una sequenza di $N$ campioni con un filtro di $M$ campioni, la parte non nulla dell'uscita è lunga $N+M-1$ (qui $6+3-1 = 8$: gli zeri agli estremi sono le posizioni senza sovrapposizione).

## Pseudocodice ([[02-theory-2.pdf#page=29|slide 29]])
```c
int input[N], output[N]      // vettori di ingresso e uscita
int imp_resp[M]              // risposta all'impulso (kernel)
int hl = floor(M/2)          // metà lunghezza del filtro

load(input), load(imp_resp)  // carica dati e kernel

for i in hl ... N-hl-1 {     // scorre l'ingresso SENZA i bordi
    tmp = 0                  // inizializza accumulatore
    for j in -hl ... hl {    // scorre il filtro
        tmp += (input[i+j] * imp_resp[j+hl])   // prodotto-somma
    }
    output[i] = tmp          // scrive il risultato
}
```

**Osservazioni**:
- Due cicli annidati: **$N$ campioni × $M$ tap** → complessità $O(N\cdot M)$.
- I **bordi** ($i < hl$ e $i \ge N-hl$) non vengono calcolati, perché il filtro "uscirebbe" dal vettore. Alternative comuni: zero-padding dell'ingresso, replica del bordo, uscita più corta.
- `imp_resp[j+hl]` è l'indice del kernel centrato: $j=-hl$ → indice 0, $j=hl$ → indice $M-1$.
- Lo pseudocodice non ribalta il kernel (calcola in realtà una *correlazione*): per un filtro **simmetrico**, come quasi tutti i filtri di smoothing, il risultato è identico alla convoluzione.

## Esempio: LPF di un'onda rumorosa ([[02-theory-2.pdf#page=30|slide 30]])
Un'onda sinusoidale con rumore ad alta frequenza viene filtrata con il kernel
$$
h = [\,1\ 2\ 4\ 8\ 4\ 2\ 1\,]
$$
(simmetrico, a campana: pesa di più il campione centrale e sempre meno i vicini). L'uscita è un'onda **liscia**: le fluttuazioni rapide (alte frequenze) vengono mediate via, la sinusoide (bassa frequenza) sopravvive.

> [!info] Normalizzazione
> La somma dei pesi è 22: per non amplificare il segnale l'uscita andrebbe divisa per 22 (infatti nel grafico della slide l'ampiezza passa da ±150 a ±100 circa, non a ±3300).

## Autoverifica
> [!question]- Come si ricava un sistema numerico da uno analogico? Che problema nasce?
> Campionando la risposta all'impulso (o passando per la DFT). La $h(n)$ ha in genere infiniti campioni (IIR); si finestra ottenendo un FIR, al prezzo di regione di transizione e ripple nella risposta in frequenza.

> [!question]- Qual è la risposta all'impulso del passa-basso ideale? Perché non è implementabile?
> Una sinc, $h_D(n)=2f_s\frac{\sin 2\pi nf_c}{2\pi nf_c}$: ha infiniti campioni → infinite operazioni per campione.

> [!question]- Scrivi la convoluzione discreta e il suo costo.
> $y(n)=\sum_{k=-M/2}^{M/2}x(k)h_{DW}(n-k)$; $M$ prodotti-somma per campione, $O(NM)$ totale.

> [!question]- Calcola $[1\ 0\ 2] * [1\ 2\ 3\ 1\ 0\ 2]$.
> Ribalto in $[2\ 0\ 1]$, faccio scorrere: $[1\ 2\ 5\ 5\ 6\ 4\ 0\ 4]$ (con zeri ai bordi: $[0\ 1\ 2\ 5\ 5\ 6\ 4\ 0\ 4\ 0]$).

> [!question]- Perché nel pseudocodice il ciclo va da hl a N-hl-1?
> Per non leggere fuori dal vettore: ai bordi il filtro centrato in $i$ avrebbe bisogno di campioni con indice negativo o $\ge N$.
