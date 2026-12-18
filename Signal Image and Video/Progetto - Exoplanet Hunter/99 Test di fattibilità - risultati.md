---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 99 – Test di fattibilità: risultati

← [[00 Indice Progetto]]

> [!success] Verdetto: **fattibile**, con due limiti da gestire
> La pipeline completa (download → preprocessing → BLS → curva ripiegata → parametri → confronto col catalogo) è stata costruita e fatta girare su **dati Kepler reali**. Funziona:
> - **Kepler-10 b** e **Kepler-10 c** vengono ritrovati **alla cieca** (nessun periodo suggerito), con errore sul periodo di $2\times10^{-5}\,\%$ e $2\times10^{-4}\,\%$ e istante del transito entro 1–2 minuti dal catalogo.
> - Un BLS scritto da zero in numpy dà **lo stesso picco** di astropy (5 volte più lento).
> - Discovery Challenge su 17 stelle: con le regole fissate *prima* di vedere i dati **8/11 + 3/6 corrette**; con regole corrette dopo il primo giro **11/11 + 6/6** (ma il secondo numero va preso con cautela, vedi sotto).
> - Injection-recovery su una stella quieta: tutto ritrovato sopra SNR atteso ≈ 15. Con un vincolo sulla durata dentro BLS il limite scende a SNR ≈ 9 (≈ 15–30 ppm). Lo "slider del rumore" su Kepler-10 b ha una soglia netta: perso tra +800 e +1600 ppm di rumore per campione.
>
> **Limiti:**
> 1. **Tempo di calcolo**: una ricerca BLS completa (0.5–100 giorni, ~183 000 periodi) richiede **~42–57 s** per stella. Per la demo dal vivo bisogna usare una griglia più rada (6–25 s, ritrova ancora entrambi i pianeti) oppure risultati pre-calcolati.
> 2. **Rete**: scaricare una stella la prima volta richiede **34–56 s**, e anche con i file già in cache `lightkurve` interroga il server per 17–20 s. **I dati vanno scaricati prima** e letti dal disco (0.1 s).
>
> Le profondità stimate con il modello a scatola sono **più basse del catalogo del 7–26%** (atteso: il transito vero non è un rettangolo). Va detto, non nascosto.

Tutto il codice è in `codice/` (vedi `codice/README.md`), le figure in `codice/figure/`, i numeri grezzi in `codice/risultati/*.json` e `*_log.txt`. **Ogni numero di questa nota viene da quei file**, tranne due tempi misurati in una prova preliminare e non salvati: biweight senza `numba` ≈ 20 s, e primo download di Kepler-10 = 19.0 s di ricerca + 21.4 s di download. Dati e ambiente Python sono fuori dal vault, in `C:\Users\mattia\Documents\unitn\exoplanet-hunter-cache\`.

## Impostazione comune
- **Dati**: Kepler long cadence ($T_s = 29.4$ min), tutti i quarter disponibili, colonna `PDCSAP_FLUX` (salvo dove indicato), scaricati con `lightkurve` da MAST.
- **Catalogo**: NASA Exoplanet Archive via TAP, tabella `cumulative` (KOI) e `pscomppars`.
- **Preprocessing**: maschera di qualità (bitmask "default" di Kepler) → divisione di ogni quarter per la sua mediana → detrending per **divisione** per un trend **biweight** (wotan) con finestra di **1 giorno** → sigma clipping **solo verso l'alto** a $4\sigma$ con $\sigma = 1.4826\cdot\text{MAD}$.
- **BLS**: `astropy.timeseries.BoxLeastSquares`, obiettivo *likelihood*, periodi da **0.5 a 100 giorni** con la griglia "ottimale" di Ofir (2014) (uniforme in $f^{1/3}$, sovracampionamento 3 → **182 764 periodi** per 4 anni di dati), **9 durate** da 1 a 10 ore.
- **SDE** (*Signal Detection Efficiency*): lo spettro BLS viene prima "appiattito" togliendo una mediana mobile, poi
$$\text{SDE} = \frac{P_{\max} - \langle P\rangle}{\sigma_P}$$
  Attenzione: con questa definizione l'SDE **satura intorno a 100–130** per i segnali forti; non è una probabilità.
- **SNR** di un candidato: $\text{SNR} = \delta\sqrt{N_{\text{in}}}/\sigma$, con $\sigma$ robusto (MAD) dei punti fuori transito, cioè l'ipotesi di rumore bianco.

---

## Esperimento 1 – Kepler-10 dall'inizio alla fine
Script: `exp1_kepler10.py` · risultati: `risultati/e1_kepler10.json`

### Il dato
Kepler-10 (KIC 11904151) ha **15 file** long cadence, non 18: nei quarter Q8, Q12 e Q16 la stella cadeva sul modulo CCD guasto (dal Q4 un modulo di Kepler è morto). Sono quindi buchi di circa 3 mesi **ogni anno**. Campioni: 53 029 → 51 973 dopo la maschera di qualità → 51 899 dopo il sigma clipping (74 outlier positivi tolti).

![[e1_kepler10_sap_vs_pdcsap.png]]

- In alto: **SAP grezzo**. Si vedono i **salti tra quarter** (fino a ~10%: la stella cade su un CCD diverso) e le derive dentro ogni quarter.
- In mezzo: SAP diviso per la mediana del quarter. I salti spariscono, ma restano derive lente fino a **~1.5%** (15 000 ppm), circa 100 volte più grandi del transito di Kepler-10 b.
- In basso: PDCSAP, già corretto dalla NASA: restano poche centinaia di ppm.

### Detrending

![[e1_kepler10_detrending.png]]

Rumore "tipo CDPP" (deviazione robusta della media mobile su 6.5 h): **110 ppm prima** del detrending → **28.9 ppm dopo**. Il valore dopo è coerente con i ~30 ppm attesi per una stella come Kepler-10 (vedi [[02 Il dato - la curva di luce di Kepler]]).

Nota onesta: nello zoom i transiti di Kepler-10 b (~190 ppm) **si intravedono a occhio** sopra un rumore di ~80 ppm per campione. Non è il caso "invisibile": è una stella brillante con un pianeta a periodo brevissimo. Il caso davvero invisibile a occhio è Kepler-1163 (esperimento 5).

### Ricerca 1 (cieca) → Kepler-10 b

![[e1_kepler10_b_bls.png]]

Il picco più alto dello spettro BLS è a $P = 0.83749$ d con **SDE = 107**. Gli altri picchi sono i "parenti" di b ($2P$, $3P$, …), più Kepler-10 c a 45 d, che si vede già (SDE ≈ 50).

### Ricerca 2 (b mascherato) → Kepler-10 c
Si tolgono i punti entro $\pm 1$ durata da ogni transito di b (sono 8 980 campioni) e si ripete la stessa ricerca cieca.

![[e1_kepler10_c_bls.png]]

### Confronto con il catalogo
Valori dopo un raffinamento locale (griglia fine di periodi e durate attorno al picco). Catalogo: tabella KOI `cumulative`.

| | $P$ trovato [d] | $P$ catalogo [d] | errore $P$ | $\Delta t_0$ | $\delta$ trovata | $\delta$ catalogo | errore $\delta$ | $D$ trovata | $D$ catalogo | errore $D$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **b** | 0.8374910 | 0.8374912 | $-2.2\times10^{-5}\,\%$ | 0.6 min | 164 ppm | 190.4 ppm | −13.8% | 1.74 h | 1.80 h | −3.1% |
| **c** | 45.29432 | 45.29422 | $+2.1\times10^{-4}\,\%$ | 1.2 min | 399 ppm | 477.1 ppm | −16.4% | 6.50 h | 6.83 h | −4.8% |
| b, detrending iterativo | = | | | | 167 ppm | | −12.2% | 1.67 h | | −7.0% |
| c, detrending iterativo | = | | | | 430 ppm | | **−9.8%** | 6.50 h | | −4.8% |

(Il catalogo `pscomppars` dà valori praticamente uguali: b 0.8374907 d, 192 ppm, 1.81 h; c 45.294301 d, 477 ppm, 6.87 h. Elenca anche Kepler-10 d a 151 d, che però è stato trovato con le velocità radiali e non transita: non è cercabile qui.)

**Perché la profondità è più bassa:**
1. **Il modello è una scatola**: il transito vero ha bordi inclinati (ingresso/uscita) e il fondo curvo (*limb darkening*). La scatola fa la media anche sui bordi, quindi viene meno profonda. Il catalogo invece usa un modello fisico (Mandel & Agol).
2. **Il detrending "mangia" un po' di transito**: per c (6.8 h) la finestra di 1 giorno è solo 3.5 volte la durata. Nella figura del detrending il trend arancione **si abbassa dentro il transito di c** (a $t \approx 546$). Con il **detrending iterativo** (si mascherano i transiti trovati, si ricalcola il trend e lo si interpola sotto i transiti) l'errore su c scende da −16.4% a −9.8%. È esattamente il passo 6 di [[03 Il rumore e il preprocessing]].

**Dal grezzo al pianeta:** la stessa pipeline applicata al **SAP** (non corretto dalla NASA) ritrova b allo stesso periodo (0.83749 d, SDE 112), con un rumore dopo il detrending di 27.3 ppm. Per Kepler-10 il nostro detrending basta a sostituire PDC. Per la demo "dal grezzo" si può quindi partire davvero dal SAP.

---

## Esperimento 2 – BLS scritto da noi vs astropy
Script: `bls_numpy.py`, `exp2_own_bls.py` · risultati: `risultati/e2_own_bls.json`

La nostra versione (circa 50 righe di numpy): per ogni periodo si ripiega la curva, la si divide in bin larghi 1/5 della durata minima e con le **somme cumulative** si valuta una scatola di ogni larghezza in ogni posizione. La potenza è
$$\tfrac12\Delta\chi^2 = \tfrac12\,\frac{S_{\text{in}}^2\,W}{W_{\text{in}}\,(W - W_{\text{in}})}$$
($S_{\text{in}}$ = somma pesata dei residui in transito, $W$ = somma dei pesi), cioè la stessa quantità che astropy chiama `likelihood`, quindi i due spettri sono **direttamente confrontabili**. È un **matched filter**: la correlazione della curva ripiegata con un template rettangolare.

![[e2_bls_numpy_vs_astropy.png]]

| | astropy | numpy (nostro) |
| --- | --- | --- |
| periodo migliore | 0.8374922 d | 0.8374922 d (identico) |
| $t_0$ | 120.68706 | 120.68840 (+1.9 min) |
| durata | 1.50 h | 1.59 h |
| profondità | 174 ppm | 170 ppm |
| SDE | 107.5 | 111.0 |
| 5 picchi più alti | 0.8375, 1.6750, 45.296, 2.5125, 22.648 | 0.8375, 1.6750, 45.293, 2.5125, 22.648 |
| tempo (182 764 periodi, 51 899 punti) | **57.7 s** | **284.2 s** (×4.9) |

Correlazione tra i due spettri: **0.989**; differenza relativa mediana della potenza: 10% (dipende da come sono costruiti i bin). **Funziona**: stessa risposta, solo più lento. Per il progetto si può mostrare la nostra versione come spiegazione e usare astropy per la velocità.

---

## Esperimento 3 – Il detrending visto come filtro passa-alto
Script: `exp3_detrending.py` · risultati: `risultati/e3_detrending.json`

Prova: Kepler-10 (PDCSAP) **senza i transiti veri** (tolti b e c), più un **transito finto** a scatola di profondità nota $\delta = 300$ ppm, $P = 7.3$ d, con durata $D = 2$ h oppure $D = 8$ h. Per ogni filtro e ogni finestra si misura:
- **conservazione della profondità** = profondità misurata / 300 ppm (fondo = mediana di tutti i punti fuori transito, come fa BLS);
- **rumore residuo** su 6.5 h (prima del detrending: 106 ppm).

![[e3_detrending_profondita_rumore.png]]

Profondità conservata, finestra di **1 giorno**:

| Filtro | $D$ = 2 h | $D$ = 8 h | rumore 6.5 h |
| --- | --- | --- | --- |
| media mobile | 0.93 | 0.73 | 18.2 ppm |
| mediana mobile | 0.97 | **0.87** | 17.7 ppm |
| Savitzky–Golay (ordine 2) | 0.83 | 0.42 | 12.0 ppm |
| biweight (wotan) | **0.99** | 0.75 | 16.1 ppm |
| passa-alto FFT ideale | 0.85 | 0.50 | 14.2 ppm |

Con finestra **1.5 d** (≈ 4.5 volte gli 8 h): biweight 0.94, mediana 0.93, media 0.83, FFT 0.65, Savitzky–Golay 0.60.

**Cosa si impara:**
- **Il compromesso della finestra si vede benissimo.** Finestra corta → poco rumore ma transito cancellato; finestra lunga → transito salvo ma più rumore. Il "rumore più basso" di Savitzky–Golay e FFT è un'illusione: tolgono anche il segnale.
- Per confrontare in modo onesto serve un SNR. Per **un singolo transito**: (profondità conservata) / (rumore mediato sulla durata del transito). I migliori sono:
  - $D$ = 2 h: biweight con finestra 0.25–0.5 d (SNR ≈ 11), mediana ≈ 10–11;
  - $D$ = 8 h: mediana con 0.75 d (17.7) e biweight con 1.0–1.5 d (16.2–16.6); Savitzky–Golay arriva al massimo a 14.2 e FFT a 12.7.
- **I filtri robusti (mediana, biweight) vincono**, come nel benchmark di Hippke et al. 2019. La regola "finestra ≈ 3 × durata" è un buon compromesso **per l'SNR**, ma non per la profondità: con $D$ = 8 h e finestra 1 d (= 3D) il biweight conserva solo il 75% della profondità. Per misurare $\delta$ serve una finestra ≥ 4–5 D, oppure il detrending iterativo con maschera.
- **Tempi**: tutti i filtri impiegano meno di 0.03 s su 4 anni di dati (biweight con `numba`). Senza `numba` il biweight impiega ~20 s: va installato.

### Perché la media crea le "spalle"

![[e3_detrending_spalle.png]]

Con una finestra di 0.75 d (≈ 2.25 D) il trend della **media** si abbassa già prima del transito: dividendo, la curva piatta ha due gobbe positive ai lati (+100 ppm) e un transito meno profondo. La **mediana** ignora il transito finché questo occupa meno di metà della finestra. Il **biweight**, con una finestra così corta, insegue anch'esso il transito.

### Risposta in frequenza dei filtri lineari

![[e3_risposta_in_frequenza.png]]

Le curve mostrano $|1 - H_{\text{LP}}(f)|$ (passa-alto equivalente) per una finestra di 49 campioni (1 giorno), insieme allo spettro normalizzato $|\text{sinc}(fD)|$ di un transito di 2 h e di 8 h.
- Il passa-alto da **media mobile** ha lobi che **superano 1** (fino a 1.22): alcune frequenze vengono amplificate. È la conseguenza dei lobi del $\text{sinc}$ di $H_{\text{MA}}$ (formula in [[03 Il rumore e il preprocessing]]).
- Il passa-alto **Savitzky–Golay** taglia più in alto (~1.5–2 cicli/giorno): per questo mangia di più i transiti lunghi.
- Lo spettro del transito da 8 h ha molta energia **sotto 1 ciclo/giorno**, cioè proprio dove il filtro taglia. Da qui la perdita di profondità.

### Spettro prima e dopo

![[e3_spettro_prima_dopo.png]]

Periodogramma di Lomb–Scargle (scala log-log): alle basse frequenze SAP ha circa **7 ordini di grandezza** di potenza in più della curva piatta. PDCSAP ne toglie gran parte, e il detrending (biweight 1 d) rende lo spettro **quasi piatto** (rumore circa bianco) sotto 1 ciclo/giorno.

---

## Esperimento 4 – FFT e Lomb–Scargle contro BLS
Script: `exp4_fft_vs_bls.py` · risultati: `risultati/e4_fft_vs_bls.json`

Teoria: un treno di rettangoli con *duty cycle* $q = D/P$ ha la potenza distribuita sulle armoniche $k/P$. La frazione che cade nella sola **fondamentale**, quella che vede una sinusoide, è
$$\eta(q) = \frac{2q\,\text{sinc}^2(q)}{1-q}$$

![[e4_teoria_armoniche.png]]

| | $q = D/P$ | potenza nella fondamentale | Lomb–Scargle: massimo a | rango del periodo vero in LS | BLS |
| --- | --- | --- | --- | --- | --- |
| Kepler-10 b | 0.089 | 19.1% | 0.837486 d (= $P_b$) | **1°** | 1° (SDE 108) |
| Kepler-10 c (b mascherato) | 0.0063 | **1.3%** | 1.3726 d = $P_c/33$ | **44°** | 1° (SDE 102) |

![[e4_fft_ls_vs_bls_b.png]]

![[e4_ls_vs_bls_c.png]]

**Risultato (più interessante del previsto):**
- Per **Kepler-10 b**, FFT e Lomb–Scargle **trovano il periodo**. b ha un duty cycle alto (9%) e un SNR enorme. La FFT (buchi riempiti con 0, cioè il 28% della griglia) mostra un **pettine di righe** a $k/P_b$ che decresce lentamente: è lo spettro del treno di rettangoli.
- Per **Kepler-10 c** Lomb–Scargle **fallisce**: lo spettro è un pettine di centinaia di picchi quasi uguali a $P_c/k$. Il più alto, per caso, è la **33ª armonica**, e il periodo vero è solo al 44° posto. BLS invece lo mette al primo posto con SDE 102.
- **Messaggio per la presentazione:** "la FFT non basta" è vero per i transiti con duty cycle piccolo, cioè i pianeti a periodo lungo, che sono la maggioranza. Kepler-10 b è il controesempio onesto.

---

## Esperimento 5 – Discovery Challenge
Script: `exp5_challenge.py` · risultati: `risultati/e5_challenge.json` (e `e5_challenge_run1_apriori.json` per il primo giro)

Stesse impostazioni per tutte le stelle. Le etichette vengono dalla tabella KOI (`koi_disposition`): *pianeta* = CONFIRMED/CANDIDATE, *falso positivo* = solo FALSE POSITIVE, *nessun segnale* = stella senza KOI e senza TCE (*Threshold Crossing Event*).

Due insiemi:
- **A (11 stelle)**: scelte prima del test e usate per capire cosa non funzionava.
- **B (6 stelle nuove)**: aggiunte dopo, per verificare le regole corrette **su dati mai visti**.

### Regole
**v1, fissate prima di vedere i risultati:**
- rilevazione: SDE ≥ 9 **e** SNR ≥ 7.1;
- binaria a eclisse se: profondità dei transiti pari ≠ dispari oltre $3\sigma$, **oppure** eclisse secondaria a fase 0.5 oltre $3\sigma$, **oppure** profondità > 3%.

**v2, corrette dopo il primo giro su A:**
- rilevazione: come v1, più:
  - $D/P \le 0.2$ (una "scatola" lunga mezzo periodo è variabilità della stella, non un transito);
  - mediana delle profondità dei singoli transiti ≥ 0.5 × la media (un solo evento anomalo non è un pianeta);
- binaria se: pari/dispari oltre $3\sigma$ **e** differenza > 10%, **oppure** secondaria oltre $3\sigma$ **e** > 1% del primario, **oppure** profondità > 3%.

### Risultati stella per stella

| Set | Stella | Etichetta NASA | v1 | v2 | $P$ trovato [d] | coincide con | SDE | SNR | $\delta$ trovata / catalogo [ppm] | motivo (v2) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Kepler-1 (TrES-2) | pianeta | ✗ FP | ✓ | 2.4706 | K00001.01 | 128 | 7159 | 10 524 / 14 231 | transito pulito |
| A | Kepler-10 | pianeta | ✓ | ✓ | 0.8375 | K00072.01 | 108 | 212 | 178 / 190 | transito pulito |
| A | Kepler-806 | pianeta | ✓ | ✓ | 8.0922 | K01283.01 | 80 | 31 | 49 / 65 | transito pulito |
| A | Kepler-1163 (taglia Terra) | pianeta | ✓ | ✓ | 6.1179 | K02260.01 | 70 | 24 | 48 / 61 | transito pulito |
| A | KOI-23 | falso positivo | ✓ | ✓ | 4.6932 | K00023.01 | 89 | 4577 | 13 430 / 14 523 | secondaria 2.3% del primario |
| A | KOI-1284 | falso positivo | ✓ | ✓ | 1.5585 | K01284.01 × ½ | 100 | 2519 | 7 517 / 12 152 | pari/dispari 9137 vs 5891 ppm |
| A | KOI-19 | falso positivo | ✓ | ✓ | 1.2032 | K00019.01 | 128 | 754 | 1 935 / 2 807 | secondaria 4.0% |
| A | KOI-88 | falso positivo | ✓ | ✓ | 2.5899 | K00088.01 × ½ | 95 | 73 | 77 / 122 | pari/dispari 70 vs 86 ppm (21%) |
| A | KIC 10972507 | nessun segnale | ✗ FP | ✓ | 0.6475 | – | 15 | 11 | – | $D/P$ = 0.64: variabilità |
| A | KIC 10592770 | nessun segnale | ✗ FP | ✓ | 93.12 | – | 13 | 14 | – | evento singolo (0.27) |
| A | KIC 10323195 (molto variabile) | nessun segnale | ✓ | ✓ | 0.5569 | – | 24 | 6.9 | – | sotto soglia |
| B | Kepler-8 | pianeta | ✗ FP | ✓ | 3.5225 | K00010.01 | 103 | 2025 | 7 448 / 9 146 | transito pulito |
| B | Kepler-1298 | pianeta | ✓ | ✓ | 7.1282 | K02632.01 | 45 | 20 | 35 / 46 | transito pulito |
| B | KOI-1247 | falso positivo | ✓ | ✓ | 2.7399 | K01247.01 | 89 | 1125 | 19 030 / 20 632 | secondaria 9.0% |
| B | KOI-290 | falso positivo | ✓ | ✓ | 2.6834 | K00290.01 | 60 | 55 | 180 / 235 | secondaria 11.7% |
| B | KIC 10002817 | nessun segnale | ✗ pianeta | ✓ | 0.6286 | – | 14 | 10 | – | $D/P$ = 0.53: variabilità |
| B | KIC 10130724 | nessun segnale | ✗ FP | ✓ | 93.16 | – | 20 | 15 | – | evento singolo (0.18) |

### Tabelle di confusione (righe = verità NASA, colonne = sistema)

**v1 (a priori), insieme A: 8/11 corrette**

| vero \ previsto | pianeta | falso positivo | nessun segnale |
| --- | --- | --- | --- |
| pianeta | 3 | 1 | 0 |
| falso positivo | 0 | 4 | 0 |
| nessun segnale | 0 | 2 | 1 |

**v1 (a priori), insieme B: 3/6 corrette**

| vero \ previsto | pianeta | falso positivo | nessun segnale |
| --- | --- | --- | --- |
| pianeta | 1 | 1 | 0 |
| falso positivo | 0 | 2 | 0 |
| nessun segnale | 1 | 1 | 0 |

**v2 (corretta): insieme A 11/11, insieme B 6/6**

| vero \ previsto | pianeta | falso positivo | nessun segnale |
| --- | --- | --- | --- |
| pianeta | 6 | 0 | 0 |
| falso positivo | 0 | 6 | 0 |
| nessun segnale | 0 | 0 | 5 |

> [!warning] Onestà sui numeri
> - Al **primissimo giro** v1 aveva fatto 9/11 su A. Una delle risposte giuste (KIC 10972507) era però giusta **per un bug**: l'SNR veniva `NaN` e quindi "sotto soglia". Corretto il bug, v1 fa 8/11. Il numero da citare è 8/11.
> - v2 è stata scritta **guardando gli errori di A**, quindi l'11/11 su A non dimostra nulla. Il 6/6 su B è una verifica vera, ma su **sole 6 stelle**: è incoraggiante, non è una statistica.

### Cosa ha funzionato
- **Tutti i 6 pianeti** sono stati ritrovati al periodo giusto, compresi quelli piccoli: Kepler-1163 (taglia Terra, 48 ppm, SNR 24) e Kepler-1298 (35 ppm, SNR 20). Sono transiti **del tutto invisibili a occhio** nella curva.
- **Tutte le binarie a eclisse** sono state riconosciute. Il caso più istruttivo è **KOI-1284**: BLS trova **metà del periodo vero** (1.5585 d invece di 3.117 d), perché eclisse primaria e secondaria sembrano due "transiti". Il test pari/dispari smaschera il trucco: 9137 ppm contro 5891 ppm. **KOI-1247** mostra anche la modulazione **ellissoidale** (stelle deformate dalla marea) nella curva ripiegata.
- **KOI-88 e KOI-290** sono falsi positivi per la NASA a causa dello **spostamento del centroide** (la sorgente è un'altra stella vicina). Noi non possiamo fare quel test, perché servono i pixel. Il nostro sistema li scarta per motivi fotometrici (pari/dispari diversi, secondaria all'11.7%), compatibili con una binaria di sfondo. Risposta giusta, ma per un motivo diverso da quello del catalogo.

### Cosa NON ha funzionato (v1)
1. **Test troppo sensibili sui segnali fortissimi.** Per TrES-2 (SNR 7159) i transiti pari e dispari differiscono dello **0.12%** (10 531 vs 10 518 ppm), eppure risultano a $4.5\sigma$. La "secondaria" di 10 ppm risulta a $6.8\sigma$ ed è probabilmente **vera**: l'eclisse secondaria di TrES-2 è stata misurata nei dati Kepler. Un pianeta caldo ha un'eclisse secondaria, ma piccolissima (qui lo 0.1% del primario). Morale: con SNR enorme **ogni differenza è significativa**. Serve una soglia anche sulla **grandezza relativa**, non solo sui $\sigma$. Stesso problema per Kepler-8.
2. **La soglia SDE ≥ 9 è troppo bassa** per la nostra definizione di SDE. Stelle senza pianeti arrivano a SDE 13–24. La soglia va calibrata con l'injection-recovery sulle stelle vuote, non presa dalla letteratura.
3. **Variabilità della stella scambiata per transito.** In 2 stelle quiete il picco BLS più alto ha $D$ = 8–10 h su $P \approx 0.63$ d: una scatola larga metà del periodo, cioè una sinusoide.
4. **Un artefatto strumentale a 93 giorni.** Due stelle quiete **diverse** (KIC 10592770 e KIC 10130724) danno lo stesso "pianeta": $P \approx 93.1$ d, durata 1 h, ~145 ppm. 93 giorni è **la durata di un quarter di Kepler**: è un difetto che si ripete a ogni rotazione del telescopio, non una stella. La profondità viene quasi tutta da pochi eventi (mediana/media dei singoli transiti 0.18–0.27). Bell'esempio da mostrare.
5. **Stelle molto variabili.** KIC 10323195 varia su ~0.56 d: il biweight con finestra di 1 d non riesce a seguirla, e il rumore residuo su 6.5 h resta **644 ppm** (contro ~15–30 delle stelle quiete). Un pianeta piccolo lì sarebbe invisibile. Servirebbe una finestra più corta o un modello della variabilità.
6. **Profondità sottostimata** rispetto al catalogo in tutti i pianeti: −7% (Kepler-10), −19% (Kepler-8), −20…−25% (Kepler-1163, Kepler-1298, Kepler-806), −26% (TrES-2, transito quasi radente, a "V"). È il limite del modello a scatola, aggravato dalla griglia di durate grossolana (1, 1.5, 2, 3, 4, 5, 6.5, 8, 10 h) e, nei pianeti piccoli, dal rumore. In questa tabella non c'è il raffinamento locale dell'esperimento 1.

![[e5_challenge_curve_ripiegate.png]]

---

## Esperimento 6 – Injection-recovery
Script: `exp6_injection.py`, `exp6_riassunto.py`, `exp6b_vincolo_durata.py` · risultati: `risultati/e6_injection.json`, `e6_riassunto.txt`, `e6b_vincolo_durata.json` (il primo giro, con una griglia troppo "facile", è in `e6_injection_run1.json`)

### (a) Transiti finti in una stella senza pianeti
Stella: **KIC 10972507** (simile al Sole, Kepler mag 11.6, nessun KOI e nessun TCE), rumore per campione dopo il detrending $\sigma = 52$ ppm. Si iniettano transiti a scatola nel flusso normalizzato, **prima** del detrending, e si fa girare **tutta** la pipeline cieca:
- profondità 10, 15, 20, 30, 50, 100, 300 ppm;
- periodi 3, 7, 15, 30, 60 d;
- durata fisica per una stella come il Sole, $D = 13\,\text{h}\,(P/365\,\text{d})^{1/3}$;
- 2 fasi a caso per ogni caso, in totale 70 ricerche.

"Recuperato" = SDE ≥ 9, SNR ≥ 7.1 **e** periodo entro lo 0.5% di quello iniettato. L'SNR atteso è $\text{SNR}_{\text{exp}} = \delta\sqrt{N_{\text{in}}}/\sigma$.

![[e6_injection_recovery.png]]

| SNR atteso | recuperati |
| --- | --- |
| < 7.1 | 0/14 |
| 7.1 – 10 | 1/7 |
| 10 – 12.5 | 0/5 |
| 12.5 – 15 | 4/6 |
| 15 – 20 | 6/6 |
| > 20 | 32/32 |

**Dove si rompe:** sopra SNR atteso ≈ 15 si ritrova tutto. Sotto ≈ 12 quasi niente. In termini fisici, su questa stella (4 anni di dati):
- a $P$ = 3 d si arriva a **15 ppm**;
- a $P$ = 7 d a **20 ppm**;
- a $P$ = 15 d a **30 ppm**;
- a $P$ = 30–60 d a **50 ppm**.

Una Terra attorno al Sole (84 ppm, 365 d) resterebbe fuori, perché i 4 anni contengono solo 3–4 transiti, ed è oltre la nostra griglia di 100 d.

**Perché si rompe, e non è il motivo atteso.** In **tutti i 27 casi persi** il picco più alto dello spettro BLS non era il transito, ma sempre lo stesso **picco finto della stella**: $P = 0.6475$ d, scatola di 10 h, SDE 15.5. È la variabilità della stella: lo stesso picco che nell'esperimento 5 aveva fatto sbagliare le regole v1 su questa stella. Il limite quindi non è la soglia SNR ≥ 7.1, ma **il segnale spurio più forte della stella**: un transito viene trovato solo se "batte" quel picco.

### (b) Il rimedio: vietare le scatole troppo lunghe dentro BLS
Nuova funzione `run_bls_qmax`: per ogni periodo di prova si usano solo durate $D \le 0.2\,P$, come fa TLS con i limiti fisici sulla durata. Rifatti **solo i 27 casi persi**, con gli stessi transiti iniettati:
- senza iniezione il picco più alto della stella diventa $P = 83.46$ d, 1 h, **SDE 8.8**: un altro difetto a lungo periodo, appena **sotto** la soglia 9;
- **11 dei 27 casi persi ora vengono recuperati.** Tutti i casi con SNR atteso ≥ 9.4 sono ritrovati; tra 8 e 9 metà sì e metà no; sotto 7.1 nessuno. Il limite scende quindi da SNR ≈ 13–15 a **SNR ≈ 9**, cioè **10 ppm a 3 d, 15 ppm a 7 d, 20 ppm a 15 d, 30 ppm a 30–60 d** (20 ppm a 30 d: 1 su 2).
- I casi già recuperati prima **non** sono stati rifatti con il vincolo. Il vincolo toglie solo concorrenti, quindi ci si aspetta che restino recuperati, ma non è verificato.

### (c) "Slider del rumore" su Kepler-10 reale
Rumore bianco gaussiano aggiunto **per campione** alla curva vera di Kepler-10, prima del detrending; 2 realizzazioni per livello.

![[e6_slider_rumore_kepler10.png]]

| rumore aggiunto [ppm] | 0 | 400 | 800 | 1200 | 1600 | 2400 | 3200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kepler-10 b ritrovato (BLS normale) | 2/2 | 2/2 | 2/2 | 1/2 | 0/2 | 0/2 | 0/2 |
| SDE | 108, 108 | 83, 90 | 47, 35 | 19, 24 | 19, 19 | 20, 19 | 18, 19 |
| Kepler-10 b ritrovato (con $D \le 0.2P$) | 2/2 | – | – | 2/2 | 1/2 | 0/2 | – |

Kepler-10 b resiste fino a un rumore per campione **~13–20 volte** quello originale (58 ppm → ~790–1170 ppm). Per lo slider della demo il passaggio "trovato → perso" avviene tra **800 e 1600 ppm**. Con il vincolo sulla durata si sposta verso 1600–2400 ppm; a 1600 ppm l'unico caso perso ha SNR 6.9, appena sotto 7.1. Quando BLS perde il pianeta, il picco più alto finisce a periodi brevissimi (0.51–0.56 d), cioè rumore.

---

## Esperimento 7 – Tempi: la demo può essere dal vivo?
Script: `exp7_timings.py` · risultati: `risultati/e7_timings.json` (più i tempi di primo download misurati in `exp5`)

| Passo | Tempo misurato | Note |
| --- | --- | --- |
| Primo download di una stella (ricerca MAST + 15–18 file FITS, ~6 MB) | **34–56 s** (media: ricerca 16.7 s + download 28.8 s, su 9 stelle) | dipende dalla rete e da MAST |
| `lightkurve` con file **già in cache** | **17–20 s** di ricerca + 0.8 s di lettura | la ricerca interroga **sempre** il server |
| Lettura diretta dei FITS locali (`load_local`) | **0.11–0.13 s** | nessuna rete |
| Preprocessing completo (biweight 1 d) | **0.02–0.03 s** (0.55 s alla prima chiamata: compilazione `numba`) | senza `numba`: ~20 s |
| BLS completo (0.5–100 d, 182 764 periodi, 9 durate) | **42–57 s** | singolo core (una misura a 84 s con la macchina carica) |
| BLS nostro (numpy), stessa griglia | 284 s | solo per spiegare |

**BLS con griglie più economiche** (Kepler-10; per c ricerca con b mascherato):

| Sovracampionamento | $P_{\max}$ | periodi | tempo ricerca b | trova b? | tempo ricerca c | trova c? |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 100 d | 182 764 | 46.5 s | ✓ SDE 108 | 43.6 s | ✓ 45.296 d, SDE 102 |
| 3 | 50 d | 172 965 | 42.3 s | ✓ | 36.6 s | ✓ 45.294 d |
| 1 | 100 d | 60 922 | 15.0 s | ✓ SDE 102 | 26.5 s | ✓ 45.299 d, SDE 87 |
| 1 | 50 d | 57 656 | 21.1 s | ✓ | 11.7 s | ✓ 45.297 d |
| 0.5 | 100 d | 30 462 | **7.5 s** | ✓ SDE 102 | **6.7 s** | ✓ 45.299 d, SDE 87 |
| 0.5 | 50 d | 28 829 | 6.6 s | ✓ | 5.7 s | ✓ 45.297 d |
| 1, solo 3 durate (1.5/3/6 h) | 100 d | 60 922 | 11.0 s | ✓ SDE 104 | – | – |

Osservazioni:
- Ridurre $P_{\max}$ da 100 a 50 d serve a poco: la griglia di Ofir è fittissima ai **periodi corti**, e il costo dipende soprattutto da $P_{\min}$.
- Con sovracampionamento 0.5 entrambi i pianeti di Kepler-10 vengono ancora trovati in **~7 s**. Il periodo è meno preciso (45.299 invece di 45.294) e va raffinato localmente (meno di 1 s). Per pianeti deboli una griglia rada **può perdere il picco**: non è stato verificato sui casi al limite.
- Le differenze di tempo tra righe simili (es. 15 s contro 26.5 s) sono dovute al carico della macchina durante la misura: considerarle con un margine di ±50%.

---

## Rischi per la demo dal vivo

| Rischio | Gravità | Rimedio |
| --- | --- | --- |
| Rete lenta o MAST non disponibile | alta | **pre-scaricare** tutte le stelle della demo (~6 MB l'una) e usare `load_local` |
| BLS completo da ~42–57 s | media | griglia con sovracampionamento 0.5–1 (7–25 s) + raffinamento locale; oppure spettri pre-calcolati, ricalcolati dal vivo solo per lo slider |
| Primo avvio lento (`numba`, import di astropy/lightkurve) | bassa | "riscaldare" la pipeline prima di iniziare |
| Profondità diversa dal catalogo (−7…−26%) | media (domanda del prof.) | spiegarlo: modello a scatola + detrending; mostrare che il detrending iterativo la migliora |
| Regole di classificazione tarate su poche stelle | media | presentarle come euristiche; mostrare anche gli errori di v1, sono istruttivi |
| Stelle molto variabili | media | evitarle nella demo, oppure mostrarle apposta come limite |

## Raccomandazioni concrete
**Stelle per la demo** (tutte già scaricate in `exoplanet-hunter-cache\data`):
1. **Kepler-10**: la storia completa. SAP grezzo → detrending → b (SDE 108) → si maschera b → c (SDE 102). Errori sul periodo ≤ $2\times10^{-4}\,\%$.
2. **Kepler-1163**: pianeta di taglia terrestre, 48 ppm, invisibile a occhio, trovato con SDE 70. È il "wow".
3. **TrES-2 (Kepler-1)**: Giove caldo, transito dell'1%, visibile anche a occhio. Buono come primo esempio facile.
4. **KOI-1284**: binaria a eclisse dove BLS trova $P/2$ e il test pari/dispari la smaschera. Ottima per la parte "falsi positivi".
5. **KOI-1247**: binaria con eclisse secondaria (9%) e modulazione ellissoidale.
6. **KIC 10592770**: stella senza pianeti dove BLS "trova" l'artefatto a 93 d. Insegna che un picco non basta.

**Parametri consigliati:**
- detrending **biweight** (o mediana mobile) con finestra **0.75–1 d**, poi un secondo passaggio con i transiti mascherati per misurare la profondità;
- BLS 0.5–100 d, durate 1–10 h; in demo sovracampionamento 0.5–1 più un raffinamento locale;
- soglie: SDE ≥ 9 e SNR ≥ 7.1 non bastano da sole: usare le regole v2 (duty cycle ≤ 0.2, mediana/media dei singoli eventi ≥ 0.5, test pari/dispari e secondaria con soglie relative), **e ricalibrare la soglia SDE** con le stelle vuote;
- **BLS con vincolo $D \le 0.2P$** (`run_bls_qmax`): elimina il falso picco dovuto alla variabilità della stella e abbassa il limite di rilevabilità (esperimento 6b). Va però ancora provato sulle 17 stelle della Challenge;
- per lo slider del rumore: rumore bianco aggiunto prima del detrending, scala da 0 a ~2000 ppm per campione su Kepler-10 (il pianeta sparisce tra 800 e 1600 ppm), 2 o più realizzazioni per livello, perché vicino alla soglia l'esito è casuale.

**Cosa NON è stato fatto in questo test:** la dashboard, TLS (Transit Least Squares), un modello di transito fisico (Mandel–Agol) per la profondità, il test del centroide (servono i *Target Pixel Files*), i dati short cadence e K2/TESS.

## Riferimenti
Vedi [[00b Stato dell'arte e riferimenti]]. In più: Ofir 2014, *A&A* 561, A138 (griglia ottimale di frequenze per BLS).
