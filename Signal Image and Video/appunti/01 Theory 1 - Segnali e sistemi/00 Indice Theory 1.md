---
date: 2026/09/22
tags:
  - SIV/theory1
pdf: "[[01-theory-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Theory 1 – Signals and Systems

Slide: [[01-theory-1.pdf]] (32 slide)

## Percorso di studio
Gli appunti seguono l'ordine delle slide. Ogni file indica le slide che copre: con il link `slide N` apri direttamente quella pagina del PDF.

> [!tip] Cosa serve per seguire
> - **Integrali** e sommatorie (la convoluzione è un integrale, la trasformata di Fourier anche).
> - **Numeri complessi** e formula di Eulero: $e^{j\theta}=\cos\theta + j\sin\theta$ (in ingegneria $j$ = unità immaginaria). Servono solo per la trasformata di Fourier: modulo = "quanto", fase = "spostamento".
> - **Sinusoidi**: $\cos(2\pi f_0 t)$ ha frequenza $f_0$ (cicli al secondo) e periodo $1/f_0$.

| # | Argomento | Slide |
|---|---|---|
| 1 | [[01 Segnali e sistemi]] | 2–6 |
| 2 | [[02 Sistemi LTI, risposta all'impulso e convoluzione]] | 7–15 |
| 3 | [[03 Frequenza e trasformata di Fourier]] | 16–26 |
| 4 | [[04 Filtri lineari nel dominio della frequenza]] | 27–31 |
| ★ | [[99 Formulario e domande Theory 1]] | 32 + ripasso |

Prosegue con → [[00 Indice Theory 2|Theory 2: From analog to digital signals]]

## Mappa della sezione
```mermaid
graph TD
  S[Segnale x t<br/>porta informazione] --> SYS[Sistema<br/>y = ℑ x]
  SYS --> LTI[LTI: lineare + tempo-invariante]
  SYS --> NLTI[Non LTI]
  LTI --> H[Risposta all'impulso h t]
  H --> CONV[Convoluzione<br/>y = x * h]
  NLTI --> IO[Relazione ingresso/uscita<br/>solo in un punto]
  S --> FT[Trasformata di Fourier<br/>X f: ampiezza e fase per ogni frequenza]
  FT --> PROD[Nel dominio di Fourier<br/>Y f = X f · H f]
  CONV <--> PROD
  PROD --> FILT[Filtri: LPF, HPF, BPF, notch]
```

## Il filo logico in 6 righe
1. Un **segnale** è una funzione che porta informazione; un **sistema** è qualcosa che trasforma un segnale in un altro: $y(\cdot)=\Im(x(\cdot))$.
2. In generale non si può scrivere $\Im$ in forma analitica, **tranne** per i sistemi **LTI** (lineari e tempo-invarianti).
3. Per un sistema LTI basta conoscere la risposta all'**impulso** $h(t)$: l'uscita a qualsiasi ingresso è la **convoluzione** $y = x * h$ (teorema di convoluzione).
4. Per un sistema **non LTI** si può descrivere solo la **relazione ingresso/uscita** in un punto.
5. La **trasformata di Fourier** scompone qualsiasi segnale in sinusoidi e dice **quanto** (modulo) e **con che sfasamento** (fase) ogni frequenza è presente; è invertibile.
6. Nel dominio di Fourier la convoluzione diventa un **prodotto** $Y(f)=X(f)H(f)$: i **filtri** si progettano e si capiscono in frequenza (LPF, HPF, BPF, notch).
