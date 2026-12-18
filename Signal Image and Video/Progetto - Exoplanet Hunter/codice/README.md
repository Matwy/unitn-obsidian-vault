# Exoplanet Hunter – codice del test di fattibilità

Pipeline: curva di luce Kepler → pulizia → normalizzazione per quarter → detrending (passa-alto) → sigma clipping solo verso l'alto → BLS → curva ripiegata → $P$, $t_0$, $\delta$, $D$ → confronto con il catalogo NASA.

Risultati e commento: [[99 Test di fattibilità - risultati]].

## Dove stanno le cose
- `codice/` (nel vault): solo script, figure (`figure/`) e numeri (`risultati/*.json`, `risultati/*_log.txt`).
- **Dati e ambiente Python fuori dal vault**: `C:\Users\mattia\Documents\unitn\exoplanet-hunter-cache\`
  - `venv\` ambiente Python (numpy, scipy, matplotlib, astropy, lightkurve, wotan, numba)
  - `data\lightkurve\` file FITS scaricati da MAST (~6 MB per stella)
  - `data\catalog\` risposte CSV del NASA Exoplanet Archive (TAP)
  - `data\astropy_cache\` cache di astropy/astroquery

Ogni script accetta `--data <cartella>` (default: la cartella `data` qui sopra).

## Come si esegue
Da PowerShell, dentro `codice\`:

```powershell
$PY = "C:\Users\mattia\Documents\unitn\exoplanet-hunter-cache\venv\Scripts\python.exe"
& $PY -I -W ignore exp1_kepler10.py      # Kepler-10 b e c, ricerca cieca (~4 min)
& $PY -I -W ignore exp2_own_bls.py       # BLS numpy vs astropy (~6 min)
& $PY -I -W ignore exp3_detrending.py    # confronto dei filtri di detrending (~3 min)
& $PY -I -W ignore exp4_fft_vs_bls.py    # FFT / Lomb–Scargle vs BLS (~3 min)
& $PY -I -W ignore exp5_challenge.py     # Discovery Challenge su 17 stelle (~15 min la prima volta)
& $PY -I -W ignore exp6_injection.py     # injection-recovery, in parallelo (~11 min)
& $PY -I exp6_riassunto.py               # tabelle riassuntive dell'esp. 6
& $PY -I -W ignore exp6b_vincolo_durata.py  # rifà i casi persi con BLS a durata vincolata D <= 0.2 P (~6 min)
& $PY -I -W ignore exp7_timings.py       # tempi per la demo dal vivo
```

`-I` (modalità isolata) evita che Python carichi moduli dalla cartella corrente; gli script aggiungono da soli la propria cartella al path per importare `common.py`.

Per ricreare l'ambiente:

```powershell
python -m venv C:\Users\mattia\Documents\unitn\exoplanet-hunter-cache\venv
& $PY -m pip install numpy scipy matplotlib astropy lightkurve wotan numba
```

## File

| File | Contenuto |
| --- | --- |
| `common.py` | download (`download_lc`, `load_local` offline, `get_lc`), catalogo TAP, preprocessing, detrending (5 filtri), griglia di periodi (Ofir 2014), BLS astropy + SDE, BLS con vincolo di durata `run_bls_qmax`, folding, test pari/dispari e secondaria, iniezione |
| `bls_numpy.py` | BLS scritto da zero con numpy (matched filter a scatola) |
| `exp1_kepler10.py` … `exp7_timings.py` | un esperimento per file (`exp5` e `exp6` usano più processi in parallelo) |
| `risultati/` | numeri in JSON e log di ogni esperimento; `*_run1*` = primo giro, tenuto per trasparenza |

## Note pratiche
- `lightkurve.search_lightcurve` interroga sempre MAST, anche se i file sono già in cache (2–25 s). Per la demo usare `load_local` / `get_lc`, che legge i FITS locali senza rete (~0.1 s).
- `wotan` senza `numba` impiega ~20 s invece di ~0.02 s per stella: installare entrambi.
