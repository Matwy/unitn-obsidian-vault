---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Il rumore e il preprocessing

← [[02 Il dato - la curva di luce di Kepler]] · [[00 Indice Progetto]]

## Modello del segnale
Il segnale misurato si può scrivere così:

$$x(t) = \underbrace{T(t)}_{\text{trend: stella + strumento}} \cdot \underbrace{\big(1 - s(t)\big)}_{\text{transiti}} + \underbrace{n(t)}_{\text{rumore}} + \underbrace{o(t)}_{\text{outlier}}$$

Obiettivo del preprocessing: togliere $T(t)$ e $o(t)$, lasciando solo $s(t)$ più un rumore il più possibile **bianco**.

Il trend **moltiplica** il segnale: se la stella diventa più luminosa del 2%, anche il calo del transito in valore assoluto cresce del 2%. Per questo il trend si **divide**, non si sottrae.

## Le sorgenti di rumore

| Sorgente | Com'è | Scala di tempo | Nel dominio della frequenza |
| --- | --- | --- | --- |
| **Rumore dei fotoni** (*shot noise*) | casuale, poissoniano: $\sigma/F = 1/\sqrt{N_{\text{fotoni}}}$ | ogni campione | **bianco** (spettro piatto): non si può togliere, solo mediare |
| **Macchie stellari + rotazione** | onde quasi periodiche, ampiezza fino all'1% e oltre | giorni – settimane | bassissime frequenze |
| **Granulazione** (convezione sulla superficie della stella) | fluttuazioni lente, decine di ppm | ore | **rumore rosso** (più potenza alle basse frequenze) |
| **Flare** | picchi improvvisi **verso l'alto** | minuti – ore | impulsi |
| **Salti tra quarter** | gradini nel livello | ogni ~93 giorni | basse frequenze |
| **Derive termiche** | rampe esponenziali dopo i buchi | ~1 giorno | basse frequenze |
| **Raggi cosmici, manovre** | campioni isolati sballati | 1 campione | outlier |

### Il problema del rumore rosso
Con rumore bianco, mediando $N$ campioni il rumore scende come $1/\sqrt{N}$. Con **rumore correlato** (rosso) i campioni vicini sbagliano insieme, quindi mediarli serve molto meno: l'SNR reale è più basso di quello calcolato. Un'onda lenta della stella può persino **imitare un transito**.
Riferimento: Pont, Zucker & Queloz 2006, [arXiv astro-ph/0608597](https://arxiv.org/abs/astro-ph/0608597).

## L'idea chiave: separare in frequenza
- Il **transito** è un evento breve (ore). Un rettangolo largo $D$ ha spettro $D\,\operatorname{sinc}(fD)$: la sua energia arriva fino a frequenze dell'ordine di $1/D$ (per $D = 3$ h, circa 8 cicli al giorno).
- La **variabilità stellare** e le **derive** sono lente (giorni): stanno a frequenze molto più basse.

Quindi: **filtro passa-alto**. In pratica si stima il trend con un passa-basso e lo si divide:

$$\hat{T}(t) = \text{passa-basso}\{x(t)\} \qquad\Rightarrow\qquad y(t) = \frac{x(t)}{\hat{T}(t)} - 1$$

Questo è il **detrending** (o *flattening*).

> [!warning] Il compromesso della finestra
> - Finestra **troppo corta** → il filtro "insegue" anche il transito, lo considera trend e lo **cancella** in parte (la profondità misurata cala).
> - Finestra **troppo lunga** → resta variabilità stellare non tolta.
> - Regola pratica (Hippke et al. 2019): finestra di circa **3 volte la durata del transito** più lungo che si vuole trovare.

## Pipeline di preprocessing

### 1. Pulizia
- Togliere i campioni con `QUALITY ≠ 0` e i `NaN`.

### 2. Normalizzazione per quarter
- Dividere ogni quarter per la sua mediana. Elimina i salti tra quarter. È quello che fa `stitch()` in lightkurve.
- Da qui il flusso è relativo: $1.0$ = livello medio, un transito di 100 ppm porta a $0.9999$.

### 3. Rimozione degli outlier (solo verso l'alto!)
- **Sigma clipping**: si tolgono i campioni oltre $k\sigma$ dalla mediana, di solito con $k = 3$–$5$.
- Si usa una stima **robusta** di $\sigma$, la MAD (*median absolute deviation*): $\sigma \approx 1.4826 \cdot \text{MAD}$. Una deviazione standard normale verrebbe gonfiata proprio dagli outlier.
- ⚠️ Si tagliano **solo gli outlier positivi** (flare, raggi cosmici). Tagliare quelli negativi vorrebbe dire **cancellare i transiti**.

### 4. Detrending: confronto tra filtri

| Filtro | Tipo | Pro | Contro |
| --- | --- | --- | --- |
| **Media mobile** (finestra di $L$ campioni) | lineare, LTI, FIR | semplice, ha una risposta in frequenza calcolabile | il transito entra nella media e abbassa il trend, quindi la profondità cala e compaiono "spalle" ai lati del transito |
| **Mediana mobile** | **non lineare** | robusta: se meno di metà della finestra è in transito ($L > 2D$), la mediana lo ignora | non ha una funzione di trasferimento; più lenta |
| **Savitzky–Golay** | lineare, FIR (fit polinomiale locale) | segue bene trend curvi, banda passante piatta | stessa sensibilità al transito della media. È il default di `lightkurve.flatten()` |
| **Biweight a finestra** (stimatore robusto di Tukey) | non lineare | il migliore nel benchmark di Hippke et al. 2019 | più complesso |
| **Filtro in frequenza** (FFT, si azzerano le basse frequenze) | lineare | collegamento diretto con la teoria | richiede campionamento uniforme (i buchi vanno riempiti); un taglio netto in frequenza produce ringing (fenomeno di Gibbs) |

Risposta in frequenza della media mobile su $L$ campioni (vedi [[04 Filtri lineari nel dominio della frequenza]]):

$$H_{\text{MA}}(f) = \frac{\sin(\pi f L T_s)}{L\,\sin(\pi f T_s)}, \qquad H_{\text{passa-alto}}(f) = 1 - H_{\text{MA}}(f)$$

Il primo zero è a $f = 1/(L T_s)$: è la "frequenza di taglio" approssimata del detrending.

### 5. Bordi e buchi
- Vicino ai buchi la finestra ha pochi punti, quindi il trend stimato è inaffidabile e può creare **finti cali**. Si possono scartare i campioni a meno di mezza finestra da un buco, oppure filtrare ogni segmento continuo separatamente.

### 6. (Opzionale) Detrending iterativo con maschera
- Dopo aver trovato un transito, si **mascherano** i suoi campioni e si ripete il detrending, così il filtro non li vede. Si recupera la profondità piena.

## Come si misura se il preprocessing funziona
Questi esperimenti possono andare nel progetto:

1. **Spettro prima e dopo** (periodogramma di Lomb–Scargle): le basse frequenze devono sparire e lo spettro deve diventare più piatto, quindi più bianco.
2. **CDPP prima e dopo**: il rumore su 6.5 h deve scendere.
3. **Conservazione della profondità**: si **inietta** un transito finto di profondità nota $\delta$, si fa il detrending e si misura quanta profondità resta. Grafico: *profondità recuperata / profondità vera* in funzione della lunghezza della finestra, per ogni filtro.
4. **Visivo**: curva grezza, trend stimato sovrapposto, curva piatta.

## Riferimenti
- Hippke, David, Mulders & Heller 2019 – *Wōtan: comprehensive time-series detrending in Python*: [arXiv 1906.00966](https://arxiv.org/abs/1906.00966). Confronta proprio i filtri di detrending sui dati Kepler/K2/TESS. **Utile da leggere** per questa tappa.
- Pont, Zucker & Queloz 2006 – rumore rosso: [arXiv astro-ph/0608597](https://arxiv.org/abs/astro-ph/0608597).
