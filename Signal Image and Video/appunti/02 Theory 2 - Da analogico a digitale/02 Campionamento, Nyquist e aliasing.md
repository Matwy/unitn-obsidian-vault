---
date: 2026/09/22
tags:
  - SIV/theory2
pdf: "[[02-theory-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Campionamento, criterio di Nyquist e aliasing
Slide: [[02-theory-2.pdf#page=6|slide 6]] → [[02-theory-2.pdf#page=15|slide 15]] · [[00 Indice Theory 2|↑ Indice]]

## Campionamento ideale ([[02-theory-2.pdf#page=6|slide 6]])
Il **campionamento** è l'operazione di estrarre una serie di **valori istantanei** del segnale in punti specifici.

Idealmente si realizza **moltiplicando il segnale per una sequenza di impulsi unitari equispaziati** (treno di impulsi). Ogni impulso "cattura" l'ampiezza del segnale in quel punto e la associa all'**area** dell'impulso stesso:
$$
x_S(t) = x(t)\cdot\sum_{n=-\infty}^{+\infty}\delta(t-nT) = \sum_{n=-\infty}^{+\infty} x(nT)\,\delta(t-nT)
$$

- $x(t)$: segnale analogico originale
- $\sum_n \delta(t-nT)$: treno di impulsi a distanza $T$
- $x_S(t)$: segnale campionato = treno di impulsi la cui area è $x(nT)$

> [!info] Perché vale il passaggio
> È la proprietà di campionamento dell'impulso: $x(t)\,\delta(t-nT)=x(nT)\,\delta(t-nT)$, perché $\delta(t-nT)$ è diversa da zero solo in $t=nT$.

## Frequenza di campionamento ([[02-theory-2.pdf#page=7|slide 7]])
- La distanza $T$ tra due impulsi consecutivi si chiama **intervallo di campionamento** (*sampling interval*).
- Più spesso si usa il suo inverso, la **frequenza di campionamento**:
$$
f_S = \frac{1}{T}
$$

Intuitivamente $f_S$ **non può essere arbitraria** e indipendente dal segnale: se è troppo bassa rispetto alle fluttuazioni del segnale, non possiamo pretendere di seguire ogni sua variazione.

**Domanda**: come si determina la frequenza corretta? → serve il dominio di Fourier.

## Spettro del segnale campionato ([[02-theory-2.pdf#page=8|slide 8]], [[02-theory-2.pdf#page=9|slide 9]])
Per ricavare la frequenza minima di campionamento guardiamo il segnale nel **dominio di Fourier**.

**Trasformata di un treno di impulsi** (data senza dimostrazione): è ancora un treno di impulsi, ma in frequenza, a distanza $1/T$ e con ampiezza $1/T$:
$$
\mathcal{F}\left\{\sum_{n=-\infty}^{+\infty}\delta(t-nT)\right\} = \frac{1}{T}\sum_{k=-\infty}^{+\infty}\delta\!\left(f-\frac{k}{T}\right)
$$

Nel tempo abbiamo un **prodotto** → in frequenza diventa una **convoluzione**:
$$
X_S(f) = \mathcal{F}\left\{x(t)\cdot\sum_n\delta(t-nT)\right\} = \frac{1}{T}\,X(f) * \sum_{k=-\infty}^{+\infty}\delta\!\left(f-\frac{k}{T}\right) = \frac{1}{T}\sum_{k=-\infty}^{+\infty} X\!\left(f-\frac{k}{T}\right)
$$

> [!info] NB (slide 8)
> La **convoluzione di un segnale con un impulso** trasla semplicemente il segnale nella posizione dell'impulso: $X(f)*\delta(f-f_0)=X(f-f_0)$. Da qui l'ultimo passaggio.

**Risultato grafico** ([[02-theory-2.pdf#page=9|slide 9]]): lo spettro $X_S(f)$ del segnale campionato è una **serie di repliche** dello spettro originale $X(f)$, **centrate in $k/T = k f_S$**, cioè a distanza $1/T$ l'una dall'altra, scalate di $1/T$.

## Ricostruzione del segnale continuo ([[02-theory-2.pdf#page=10|slide 10]])
Se le repliche **non si sovrappongono**, possiamo recuperare il segnale originale dal campionato con un **filtro passa-basso** (LPF) che tiene solo la replica centrale ($k=0$):
$$
X_R(f) = X_S(f)\cdot H_{LPF}(f) \;\Rightarrow\; x_R(t) = x(t)
$$
Il segnale ricostruito $x_R(t)$ è **identico** all'originale $x(t)$: **il campionamento non ha perso informazione**.

## Aliasing ([[02-theory-2.pdf#page=11|slide 11]], [[02-theory-2.pdf#page=12|slide 12]])
Perché la ricostruzione funzioni, $f_S$ deve essere abbastanza alta da **impedire alle repliche di sovrapporsi**.

Se si sovrappongono, le repliche **si mescolano** e diventa **impossibile ricostruire** il segnale originale: $x_R(t)\neq x(t)$. Questo effetto si chiama **aliasing**.

**Paradosso** (slide 12): l'aliasing introduce nel segnale **alte frequenze indesiderate**. Le componenti *passa-basso* della replica adiacente si sovrappongono alle componenti *ad alta frequenza* dello spettro originale, e questo si riflette in **frequenze spurie** nel segnale ricostruito.

**Esempio** (slide 12): lo stesso segnale audio campionato a **48k campioni/s** (corretto) e a **4k campioni/s** (aliasing: suona distorto, con componenti che non c'erano).

> [!example] Intuizione numerica (non nelle slide)
> Una sinusoide a 3 kHz campionata a $f_S = 4$ kHz ha replica a $4-3 = 1$ kHz: dai campioni "sembra" una sinusoide a **1 kHz**. Un tono che non esisteva prende il posto di quello vero: è l'*alias*.
> Stesso fenomeno delle ruote che sembrano girare all'indietro nei film (la telecamera campiona a 24 fotogrammi/s).

## Evitare l'aliasing: criterio di Nyquist ([[02-theory-2.pdf#page=13|slide 13]])
Per evitare l'aliasing la frequenza di campionamento deve impedire la sovrapposizione delle repliche.

Se il segnale ha **banda $W$** (massima frequenza presente), la replica centrale occupa $[-W, W]$ e la seconda replica, centrata in $f_S = 1/T$, parte da $f_S - W$. Non si sovrappongono se $f_S - W \ge W$, cioè:
$$
\boxed{\,f_S = \frac{1}{T} \ge 2W\,}\qquad\text{criterio di Nyquist}
$$

Il caso **limite** (*borderline*) è $f_S = 2W$: le repliche si toccano esattamente (in figura: $0,\ W,\ f_S=2W,\ 3W$).

> [!warning] Nomenclatura
> - $2W$ è la **frequenza di Nyquist** (minima $f_S$ ammessa).
> - $f_S/2$ è la massima frequenza rappresentabile con una data $f_S$.
> - In pratica si campiona **un po' sopra** $2W$, perché un LPF reale non ha un taglio perfettamente verticale.

## Esempio: voce e musica ([[02-theory-2.pdf#page=14|slide 14]])
| Segnale | Spettro | $f_S$ minima (Nyquist) | $f_S$ usata in pratica |
|---|---|---|---|
| **Voce umana** (telefonia) | ~300 Hz – 3500 Hz → $W\approx 3.5$ kHz | $2\cdot 3.5 = 7$ kHz → **7000 campioni/s** | 8 kHz |
| **Audio / musica** | udibile fino a ~20 kHz → $W = 20$ kHz | 40 kHz | **48 kHz e oltre** |

- Spesso si applica **oversampling** (96 kHz o più) per ottenere maggiore risoluzione sonora, migliore qualità e **prevenire l'aliasing**.

## Campionamento reale: sample & hold ([[02-theory-2.pdf#page=15|slide 15]])
Il processo descritto finora è **ideale**: nel mondo reale è **impossibile generare impulsi** (durata zero, area finita).

- Il segnale campionante sarà una qualche **funzione rettangolare**.
- Il sistema prende il nome di **sample & hold**: prende l'ampiezza del segnale continuo all'istante di campionamento e la **mantiene** per tutto il periodo $T = 1/f_S$ (uscita "a gradini").
- Questo causa una **deformazione dello spettro** che richiede un'**equalizzazione** (dettagli matematici saltati).

> [!info] Perché si deforma (non nelle slide)
> Mantenere il valore per $T$ equivale a convolvere il treno di impulsi con un rettangolo di durata $T$: in frequenza lo spettro viene moltiplicato per una **sinc**, che attenua le alte frequenze. L'equalizzatore compensa questa attenuazione.

## Autoverifica
> [!question]- Scrivi l'espressione del segnale campionato idealmente e del suo spettro.
> $x_S(t)=\sum_n x(nT)\delta(t-nT)$; $X_S(f)=\frac{1}{T}\sum_k X(f-k/T)$: repliche di $X(f)$ a distanza $1/T=f_S$.

> [!question]- Perché si passa nel dominio di Fourier per trovare la frequenza minima di campionamento?
> Perché il prodotto per il treno di impulsi diventa una convoluzione con un treno di impulsi in frequenza, cioè repliche dello spettro: è lì che si vede se le repliche si sovrappongono o no.

> [!question]- Enuncia il criterio di Nyquist e cosa succede se non è rispettato.
> $f_S \ge 2W$. Se non è rispettato le repliche si sovrappongono (aliasing), il segnale non è più ricostruibile e compaiono frequenze spurie.

> [!question]- Come si ricostruisce il segnale analogico dai campioni?
> Con un filtro passa-basso che isola la replica centrale dello spettro; se non c'è aliasing $x_R(t)=x(t)$.

> [!question]- Perché la voce telefonica si campiona a 7–8 kHz e la musica a 48 kHz?
> Voce: banda fino a ~3.5 kHz → $2W = 7$ kHz. Musica: udito fino a 20 kHz → $2W = 40$ kHz, si usa 48 kHz (o 96 kHz in oversampling).

> [!question]- Cos'è il sample & hold e che problema introduce?
> Il campionatore reale: non usa impulsi ma mantiene il valore campionato per un periodo $T$. Deforma lo spettro, che va equalizzato.
