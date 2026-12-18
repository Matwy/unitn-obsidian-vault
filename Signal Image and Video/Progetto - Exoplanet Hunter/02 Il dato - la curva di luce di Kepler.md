---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 02 – Il dato: la curva di luce di Kepler

← [[01 L'idea - il metodo dei transiti]] · [[00 Indice Progetto]]

## Il telescopio
- Lanciato a marzo 2009, telescopio da 0.95 m di apertura con una camera di 42 CCD.
- Ha fissato **sempre lo stesso campo di cielo** (circa 115 gradi quadrati, tra il Cigno e la Lira) per circa 4 anni (2009–2013), misurando la luminosità di circa 150 000–200 000 stelle.
- Nel 2013 si rompe la seconda ruota di reazione e non riesce più a puntare in modo stabile. Riparte come missione **K2** (2014–2018) con campi diversi, ciascuno osservato per circa 80 giorni.
- Per il progetto usiamo la missione principale, quella da 4 anni.

## Cosa misura: la fotometria
Kepler non "vede" il pianeta. Per ogni stella scatta continuamente una piccola immagine di pochi pixel e **somma la luce dei pixel** che contengono la stella. Il risultato è un solo numero per ogni istante: il **flusso**, cioè quanta luce arriva.

La sequenza dei flussi nel tempo è la **curva di luce** (*light curve*): un segnale 1D a tempo discreto.

$$x[n] = F(t_n), \qquad n = 0, 1, \dots, N-1$$

| Prodotto | Contenuto | Uso |
| --- | --- | --- |
| **Target Pixel File (TPF)** | la sequenza di piccole immagini (un video di pochi pixel) | per rifare la fotometria da zero |
| **Light Curve file (LC)** | la curva di luce già estratta | quello che useremo |

## Il campionamento

| Modalità | Passo $T_s$ | Per chi |
| --- | --- | --- |
| **Long cadence** | 29.4 min | tutte le stelle → **useremo questa** |
| Short cadence | 58.85 s | poche migliaia di stelle selezionate |

Ogni campione long cadence è la **somma di 270 esposizioni da 6 s**: il valore è una media su 29.4 minuti. In termini del corso è una **convoluzione con un rettangolo**, quindi un filtro passa-basso: i bordi del transito (ingresso e uscita, che durano minuti) vengono un po' smussati.

Conti utili:
- frequenza di campionamento: $f_s = 1/T_s \approx 49$ campioni al giorno
- frequenza di Nyquist: $f_s/2 \approx 24.5$ cicli al giorno, cioè periodi fino a circa 1 ora. I transiti durano ore, quindi nessun problema di aliasing sul segnale (vedi [[02 Campionamento, Nyquist e aliasing]]).
- un transito di 3 ore occupa circa **6 campioni**, uno di 13 ore circa 26.
- 4 anni di dati sono circa **65 000 campioni** per stella.

## Perché il campionamento non è perfetto
- **Buchi**: circa una volta al mese il telescopio si gira verso la Terra per trasmettere i dati (circa 1 giorno di buco), più alcuni arresti di emergenza (*safe mode*).
- **Quarter**: ogni circa 93 giorni il telescopio ruota di 90° per tenere i pannelli solari verso il Sole. La stella finisce su un altro CCD, quindi il livello del flusso **salta** da un quarter all'altro (Q0–Q17).
- Conseguenza: il campionamento è **quasi uniforme ma con buchi**. La FFT classica presuppone campioni equispaziati e senza buchi: questo è uno dei motivi per cui si usano Lomb–Scargle e BLS, che lavorano direttamente sui tempi $t_n$.

## Cosa c'è nel file

| Colonna | Significato |
| --- | --- |
| `TIME` | istante del campione, in **BKJD** = giorni giuliani baricentrici $- 2454833$ |
| `SAP_FLUX` | flusso grezzo (*Simple Aperture Photometry*): somma dei pixel |
| `PDCSAP_FLUX` | flusso già ripulito dagli effetti strumentali principali (*Pre-search Data Conditioning*) |
| `FLUX_ERR` | incertezza stimata del singolo campione |
| `QUALITY` | flag: un valore diverso da 0 indica un problema (raggio cosmico, manovra…) |

> [!note] SAP o PDCSAP?
> Per la demo "dal grezzo al pianeta" conviene mostrare **SAP** (più rumoroso e scenografico) e usare **PDCSAP** come riferimento. Bisogna dichiarare che PDCSAP è già pre-elaborato dalla NASA.

## Quanto è preciso
La misura di riferimento di Kepler è il **CDPP** (*Combined Differential Photometric Precision*): il rumore medio su una finestra di 6.5 ore. Per le stelle simili al Sole più luminose è di circa **30 ppm**.

Confronto: il transito di una Terra è di circa 84 ppm. Un singolo transito ha quindi SNR intorno a 3 e da solo **non si vede**; servono più transiti sommati (vedi [[01 L'idea - il metodo dei transiti]]).

Altri limiti dovuti alla durata dell'osservazione:
- per stimare $P$ servono **almeno 2 transiti**, nella pratica 3. Con 4 anni di dati il periodo massimo trovabile è di circa 1–2 anni.
- risoluzione in frequenza: $\Delta f \approx 1/T_{\text{oss}}$. Più dati si hanno, più finemente si distinguono periodi vicini.

## Nomi delle stelle e "etichette"

| Nome | Cos'è | Esempio |
| --- | --- | --- |
| **KIC** | numero della stella nel catalogo di Kepler | KIC 11904151 |
| **KOI** | *Kepler Object of Interest*: stella con un segnale sospetto | KOI-72 |
| **Kepler-N** | sistema con pianeta confermato | Kepler-10 |

Sono tre nomi della **stessa stella**. Kepler-10 b è stato il primo pianeta roccioso confermato da Kepler ($P \approx 0.84$ giorni).

Le etichette per la *Discovery Challenge* si prendono dalla **tabella KOI del NASA Exoplanet Archive**: ogni segnale è classificato come `CONFIRMED`, `CANDIDATE` o `FALSE POSITIVE`.

## Come si scarica

```python
import lightkurve as lk

search = lk.search_lightcurve("Kepler-10", mission="Kepler", cadence="long")
lcs = search.download_all()      # un file per ogni quarter
lc = lcs.stitch()                # unisce i quarter (normalizza ognuno)
lc.plot()
```

## Il dato visto da chi fa Signal Processing
- Segnale 1D, tempo discreto, circa 65 000 campioni, $T_s = 29.4$ min, con buchi.
- Il campione è già filtrato passa-basso (media su 29.4 min).
- Il rumore ha più componenti (prossima tappa): rumore dei fotoni (bianco), variabilità della stella (bassa frequenza), effetti strumentali (salti e derive), outlier.
- Il segnale cercato è un treno di impulsi rettangolari larghi da 2 a 26 campioni, profondi da 30 a 10 000 ppm.
