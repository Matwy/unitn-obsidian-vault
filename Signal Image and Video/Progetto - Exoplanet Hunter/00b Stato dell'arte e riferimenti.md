---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Stato dell'arte e riferimenti

← [[00 Indice Progetto]]

> [!important] Risposta breve
> Sì, è tutto già noto e molto studiato. Il metodo dei transiti, BLS e l'analisi dei dati Kepler sono standard in astronomia da più di vent'anni. Il progetto **non è originale come metodo**: il valore sta in come lo si reimplementa, lo si analizza con gli strumenti del corso e lo si presenta.

## Da che base si parte

| Pezzo del progetto | Chi l'ha fatto per primo / riferimento |
| --- | --- |
| Primo transito di un esopianeta osservato (HD 209458 b, 1999) | Charbonneau et al. 2000, *ApJ* 529, L45; Henry et al. 2000, *ApJ* 529, L41 |
| Modello matematico della forma del transito | Mandel & Agol 2002, *ApJ* 580, L171 |
| Algoritmo **BLS** (Box Least Squares) | Kovács, Zucker & Mazeh 2002, *A&A* 391, 369 |
| Missione **Kepler** (dati usati) | Borucki et al. 2010, *Science* 327, 977 |
| Pipeline ufficiale di Kepler (detrending + ricerca transiti) | Jenkins et al. 2010, *ApJ* 713, L87 |
| Test di iniezione e recupero (aggiungere segnali/rumore finti e vedere se si ritrovano) | Christiansen et al. 2013, *ApJS* 207, 35 |
| Periodogramma per dati campionati in modo irregolare | Lomb 1976; Scargle 1982 |
| **TLS** (Transit Least Squares), evoluzione di BLS | Hippke & Heller 2019, *A&A* 623, A39 |
| Rete neurale che classifica i candidati Kepler (ha trovato Kepler-90i) | Shallue & Vanderburg 2018, *AJ* 155, 94 |
| Libreria Python **lightkurve** (scarica e pulisce i dati) | Lightkurve Collaboration 2018, ascl:1812.013 |
| BLS già implementato | `astropy.timeseries.BoxLeastSquares` |
| Tutorial che fa quasi esattamente la pipeline base | MAST Notebook *Identifying Transiting Planet Signals in a Kepler Light Curve* |

## Letture essenziali (con link)

### Da sapere per forza
1. **Kovács, Zucker & Mazeh 2002 – BLS**: [arXiv astro-ph/0206099](https://arxiv.org/abs/astro-ph/0206099)
   Leggi: sez. 1–2 (l'algoritmo), la definizione di SDE/SNR e i confronti con DFT. È il cuore del progetto.
2. **Winn 2010 – *Transits and Occultations***: [arXiv 1001.2010](https://arxiv.org/abs/1001.2010)
   Capitolo di un libro, molto chiaro. Leggi: geometria del transito, profondità $\delta$, durata $D$, probabilità di transito. Le parti su occultazioni e spettroscopia si possono saltare.
3. **Borucki et al. 2010 – missione Kepler**: [doi 10.1126/science.1185402](https://doi.org/10.1126/science.1185402)
   4 pagine. Leggi: com'è fatto il telescopio, quante stelle, cadenza, precisione. Serve per l'introduzione.
4. **Tutorial lightkurve – *Identifying transiting exoplanet signals***: [notebook](https://nbviewer.org/github/lightkurve/lightkurve/blob/gh-pages/tutorials/3-science-examples/exoplanets-identifying-transiting-planet-signals.ipynb)
   Non è un paper, ma è la pipeline da cui parti: va citato e superato.

### Consigliati
5. **Hippke & Heller 2019 – TLS**: [arXiv 1901.02015](https://arxiv.org/abs/1901.02015)
   L'introduzione riassume bene i limiti di BLS (transito a scatola contro forma reale). Guadagno di circa il 10% in efficienza di rilevamento.
6. **Shallue & Vanderburg 2018 – deep learning su Kepler**: [arXiv 1712.05044](https://arxiv.org/abs/1712.05044)
   Basta l'abstract e le figure: serve per rispondere a "e il machine learning?".
7. **Christiansen et al. 2013 – injection-recovery su Kepler**: [record IPAC](https://ipac.caltech.edu/publication/2013ApJS..207...35C) (ApJS 207, 35)
   Basta l'idea: si iniettano transiti finti e si misura quanti ne ritrova la pipeline. È la base scientifica dello slider di rumore.

8. **Hippke et al. 2019 – Wōtan, confronto dei metodi di detrending**: [arXiv 1906.00966](https://arxiv.org/abs/1906.00966)
   È il riferimento per la parte di filtraggio (tappa 03): risultato principale e figure di confronto.

Documentazione utile: [astropy BoxLeastSquares](https://docs.astropy.org/en/stable/timeseries/bls.html).

Anche l'idea dello slider di rumore ha un nome in letteratura: **injection-recovery test**. Conviene presentarlo così e citarlo.

## Cosa può essere "nostro"
La pipeline base è un tutorial, quindi da sola non basta. Il contributo personale va cercato nel legame con il corso:

1. **Detrending visto come filtraggio**: progettare e confrontare i filtri passa-alto (media mobile, mediana, Savitzky–Golay, filtro in frequenza) e mostrare la loro risposta in frequenza ([[04 Filtri lineari nel dominio della frequenza]]).
2. **BLS visto come matched filter**: BLS confronta il segnale con un "modello a scatola" scorrevole, cioè una correlazione con un template rettangolare. È la stessa idea della convoluzione/correlazione vista a lezione.
3. **Perché la FFT non basta**: il transito è un treno di rettangoli strettissimi (rapporto $D/P$ spesso < 1%). Il suo spettro è disperso su moltissime armoniche, quindi un periodogramma a sinusoidi (FFT, Lomb–Scargle) lo vede male. Confronto sperimentale FFT vs Lomb–Scargle vs BLS.
4. **Campionamento e buchi nei dati**: i dati Kepler hanno interruzioni e campionamento non perfettamente uniforme. Collegamento con [[02 Campionamento, Nyquist e aliasing]] e con gli alias del periodo ($P/2$, $2P$).
5. **Implementazione propria di BLS**, confrontata con quella di astropy (stessi risultati? quanto è più lenta?).
6. **Curva di rilevabilità**: SNR minimo per cui il pianeta viene ancora trovato, ottenuta con l'injection-recovery.
7. **Dashboard interattiva** e modalità *Discovery Challenge*.

## Come dirlo al professore
> "Il metodo dei transiti e l'algoritmo BLS (Kovács et al., 2002) sono lo standard per cercare pianeti nei dati Kepler. Siamo partiti dalla pipeline di riferimento (lightkurve + astropy) e l'abbiamo riletta con gli strumenti del corso: il detrending come progetto di filtri, BLS come matched filter, il confronto con l'analisi in frequenza e un test di rilevabilità in funzione del rumore."
