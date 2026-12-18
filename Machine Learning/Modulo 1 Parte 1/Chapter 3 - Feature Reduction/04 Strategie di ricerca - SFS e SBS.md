---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
Materia: "[[Machine Learning/Machine Learning]]"
---
# 04 – Strategie di ricerca: esaustiva, SFS e SBS
Slide: [[Machine Learning-Chapter-3.pdf#page=28|slide 28]] → [[Machine Learning-Chapter-3.pdf#page=36|slide 36]] · [[00 Indice Chapter 3|↑ Indice]]

## Ricerca esaustiva ([[Machine Learning-Chapter-3.pdf#page=28|slide 28]])
Scelto il criterio di separabilità $J$, serve una **strategia di ricerca** per trovare il sottoinsieme di feature che lo ottimizza.

La strategia più intuitiva è la **ricerca esaustiva**: valuto $J$ su **tutti** i sottoinsiemi di $m$ feature e tengo il migliore.
- **Vantaggio**: trova la **soluzione ottima**.
- **Svantaggio**: costo computazionale spesso **proibitivo**. Con $n$ feature, i sottoinsiemi di $m$ feature da esplorare sono
$$
\binom{n}{m}=\frac{n!}{m!\,(n-m)!}
$$
(→ [[00a Prerequisiti Chapter 3#4.1 Coefficiente binomiale|prerequisiti]])

### Esempi ([[Machine Learning-Chapter-3.pdf#page=29|slide 29]])
| $n$ | $m$ | $\binom{n}{m}$ |
|---|---|---|
| 10 | 2 | $\frac{10!}{2!\,8!}=45$ |
| 10 | 4 | $\frac{10!}{4!\,6!}=210$ |
| 200 | 30 | $\frac{200!}{30!\,170!}\approx4.09\cdot10^{35}$ |

Con 200 feature (es. immagine iperspettrale) e 30 da scegliere, anche valutando $10^{9}$ sottoinsiemi al secondo servirebbero $10^{19}$ anni.

## Ottime vs subottime ([[Machine Learning-Chapter-3.pdf#page=30|slide 30]])
- **Strategie subottime**: per risparmiare tempo esplorano **solo una parte** dello spazio delle soluzioni → soluzioni **subottime**.
- **Strategie ottime**: garantiscono la convergenza alla soluzione ottima ma sono più costose (es. branch and bound, non trattato).

Le slide trattano un metodo subottimo popolare: la ricerca **sequenziale** (SFS/SBS).

### Esempio: 2 feature su 5 ([[Machine Learning-Chapter-3.pdf#page=31|slide 31]])
Problema binario; il grafico mostra la distanza $J$ per ognuna delle $\binom52=10$ coppie $(1,2),(1,3),\dots,(4,5)$.
- La **soluzione ottima** (esaustiva) è la coppia con il picco più alto, $(2,3)$.
- Una strategia subottima può fermarsi su un'altra coppia, $(3,5)$, con $J$ più basso: **non è la migliore, ma la trova senza valutare tutte le coppie**.

## SFS e SBS a colpo d'occhio
![[04 SFS e SBS - schema.svg]]
*Stessi esempi delle slide 33 e 35. A ogni iterazione si provano **tutti** i candidati possibili (una riga di riquadri) e si tiene solo il migliore (bordo giallo), che diventa il punto di partenza della riga dopo. SFS scende "riempiendo" il sottoinsieme, SBS lo "svuota". Ogni scelta è irreversibile (nesting effect).*

## Sequential Forward Selection (SFS) ([[Machine Learning-Chapter-3.pdf#page=32|slide 32]])
Strategia iterativa **bottom-up** (parte dall'insieme vuoto):
1. Trova la feature che **da sola** ottimizza la misura di separabilità. È la prima inserita nel sottoinsieme.
2. A ogni iterazione, aggiungi la feature che, **insieme a quelle già selezionate**, ottimizza il criterio.
3. Ripeti fino a raggiungere il numero desiderato $m$ di feature.

> [!warning] Nesting effect
> SFS è **subottima** a causa del **nesting effect**: una feature selezionata **non può più essere rimossa**. Se la feature migliore da sola non fa parte della coppia migliore, SFS non troverà mai quella coppia.

### Esempio SFS: $m=3$, $n=4$ ([[Machine Learning-Chapter-3.pdf#page=33|slide 33]])
```
Iterazione 1: valuto {1},{2},{3},{4}          → vince {2}
Iterazione 2: valuto {1,2},{2,3},{2,4}        → vince {2,3}
Iterazione 3: valuto {1,2,3},{2,3,4}          → vince {2,3,4}   ← soluzione finale
```
Valutazioni totali: $4+3+2=9$ invece di $\binom43=4$ sottoinsiemi finali… ma per $n$ grande il vantaggio è enorme (vedi sotto).

### Pseudocodice SFS
```
S ← ∅
ripeti m volte:
    f* ← argmax_{f ∈ F \ S} J(S ∪ {f})
    S ← S ∪ {f*}
restituisci S
```

## Sequential Backward Selection (SBS) ([[Machine Learning-Chapter-3.pdf#page=34|slide 34]])
Strategia **top-down**: lavora nella direzione opposta a SFS.
1. All'inizio **tutte** le feature sono nel sottoinsieme.
2. A ogni iterazione, **rimuovi** la feature la cui eliminazione provoca la **minor diminuzione** del criterio di separabilità.
3. Continua finché il sottoinsieme ha cardinalità $m$.

### Esempio SBS: $m=2$, $n=4$ ([[Machine Learning-Chapter-3.pdf#page=35|slide 35]])
```
Start:        {1,2,3,4}
Iterazione 1: valuto {1,2,3},{1,2,4},{1,3,4},{2,3,4}  → vince {1,3,4}  (tolto il 2)
Iterazione 2: valuto {1,3},{1,4},{3,4}                → vince {1,3}    ← soluzione finale
```

### Pseudocodice SBS
```
S ← F
ripeti (n − m) volte:
    f* ← argmax_{f ∈ S} J(S \ {f})
    S ← S \ {f*}
restituisci S
```

## Osservazioni ([[Machine Learning-Chapter-3.pdf#page=36|slide 36]])
- **Molto veloci** anche con $n\gg$.
- Il processo di inserimento/rimozione è **irreversibile** (nesting effect).

> [!important] SFS o SBS? Dipende da $n$ e $m$
> - $n=200$, $m=20$ → **SFS** (poche feature da aggiungere).
> - $n=200$, $m=160$ → **SBS** (poche feature da togliere).
> In generale: **SFS se $m\ll n$, SBS se $m$ è vicino a $n$**.

> [!example] Conteggio delle valutazioni di $J$
> SFS con $n$, $m$: all'iterazione $k$ ($k=0,\dots,m-1$) valuta $n-k$ candidati → $\sum_{k=0}^{m-1}(n-k)$.
> SBS: all'iterazione $k$ ($k=0,\dots,n-m-1$) valuta $n-k$ candidati → $\sum_{k=0}^{n-m-1}(n-k)$.
>
> | | SFS | SBS |
> |---|---|---|
> | $n=200,\;m=20$ | $3\,810$ | $19\,890$ |
> | $n=200,\;m=160$ | $19\,280$ | $7\,220$ |
>
> Entrambi sono **incomparabilmente** meno di $\binom{200}{30}\approx4\cdot10^{35}$. Inoltre in SBS ogni valutazione di $J$ è su sottoinsiemi **grandi** (più costosa, es. matrici $\Sigma$ più grandi da invertire), un motivo in più per preferire SFS quando $m\ll n$.

> [!tip] Oltre le slide
> Esistono varianti che attenuano il nesting effect: **SFFS/SBFS** (floating: dopo ogni inserimento si prova a rimuovere), **plus-l-minus-r**. Non sono nelle slide, ma citarle all'orale mostra che hai capito il limite di SFS/SBS.

## Autoverifica
> [!question]- Perché la ricerca esaustiva è impraticabile?
> Il numero di sottoinsiemi $\binom{n}{m}$ esplode: con $n=200$, $m=30$ è $\approx4\cdot10^{35}$.

> [!question]- Descrivi SFS. Perché è subottima?
> Parte da vuoto; a ogni passo aggiunge la feature che, con quelle già scelte, massimizza $J$; si ferma a $m$. Subottima per il nesting effect: una feature inserita non viene mai rimossa.

> [!question]- Descrivi SBS.
> Parte da tutte le feature; a ogni passo rimuove quella la cui eliminazione riduce meno $J$; si ferma a $m$.

> [!question]- Quando scegliere SFS e quando SBS?
> SFS se $m\ll n$ (es. 20 su 200), SBS se $m$ vicino a $n$ (es. 160 su 200): meno iterazioni.

> [!question]- Differenza tra strategia ottima e subottima?
> Ottima: garantisce la soluzione migliore (es. esaustiva), costosa. Subottima: esplora parte dello spazio, veloce, soluzione non garantita ottima.
