---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 06 – CART: quando fermarsi, pruning, etichette ed esempi
Slide: [[Machine Learning-Chapter-4.pdf#page=54|slide 54]] → [[Machine Learning-Chapter-4.pdf#page=62|slide 62]] · [[00 Indice Chapter 4|↑ Indice]]

## Quando fermare gli split ([[Machine Learning-Chapter-4.pdf#page=54|slide 54]])
Il dilemma:
- se faccio crescere l'albero **fino in fondo**, finché ogni foglia ha impurità minima, di solito i dati sono stati **overfittati** (l'albero impara il rumore);
- se fermo gli split **troppo presto**, l'errore sui dati di training non è abbastanza basso e le prestazioni ne **soffrono** (underfitting).

Come decidere quando fermarsi? Quattro strategie (le slide le elencano; la spiegazione è mia):

| Strategia | Idea |
|---|---|
| **Cross-validation** | provo alberi di diversa profondità e tengo quello con errore minore su un **validation set** (→ [[07 Errore di generalizzazione e cross-validation]]) |
| **Soglia sulla riduzione di impurità** | non splitto se il miglior $\Delta i(N)$ è **sotto una soglia** $\beta$ |
| **Compromesso complessità–accuratezza** | minimizzo un criterio globale tipo $\alpha\cdot\text{(numero di nodi)}+\sum_{\text{foglie}}i(N)$: premio la purezza ma penalizzo la dimensione |
| **Test d'ipotesi** | splitto solo se lo split è **statisticamente significativo** (es. test $\chi^2$: la distribuzione delle classi nei figli differisce da quella attesa per un taglio casuale?) |

## Stopped splitting vs pruning ([[Machine Learning-Chapter-4.pdf#page=55|slide 55–56]])
### Stopped splitting (pre-pruning)
Un nodo $N$ viene dichiarato **foglia** durante la costruzione. Problema: taglia via la possibilità di split **utili nei nodi successivi**. Una condizione di stop può scattare **troppo presto** per l'accuratezza ottima complessiva (effetto "orizzonte": uno split poco utile può abilitare split molto utili sotto).

### Pruning (post-pruning)
L'alternativa principale:
1. faccio crescere l'albero **completamente**, finché le foglie hanno impurità minima;
2. considero per l'eliminazione **tutte le coppie di foglie vicine** (figlie dello stesso nodo padre, un livello sopra);
3. ogni coppia la cui eliminazione causa un aumento di impurità **soddisfacente (piccolo)** viene eliminata e il padre diventa **foglia**.

- Questa fusione di due foglie è l'**inverso di uno split**.
- Dopo il pruning è normale che le foglie stiano a **livelli molto diversi**: l'albero diventa **sbilanciato**.
- **Vantaggio principale**: usa **direttamente tutta l'informazione** del training set (nessuna decisione "alla cieca" durante la crescita).
- **Svantaggio**: costo computazionale **maggiore** dello stopped splitting; con training set grandi può essere **proibitivo**.

| | Stopped splitting (pre-pruning) | Pruning (post-pruning) |
|---|---|---|
| Quando decide | durante la crescita | dopo aver cresciuto tutto l'albero |
| Rischio | fermarsi troppo presto (orizzonte) | – |
| Informazione usata | parziale | tutta |
| Costo | basso | alto (proibitivo con molti dati) |

## Etichette delle foglie ([[Machine Learning-Chapter-4.pdf#page=57|slide 57]])
È il passo **più semplice**:
- se ogni foglia è pura (impurità zero), le si assegna quell'unica etichetta. Attenzione: un'impurità **estremamente piccola** non è necessariamente desiderabile, può indicare **overfitting**;
- nel caso tipico (stopped splitting o pruning, foglie con impurità positiva) ogni foglia si etichetta con la **categoria più rappresentata** (voto di maggioranza).

---

## Esempio CART (slide 58–59)
Slide [[Machine Learning-Chapter-4.pdf#page=58|58]] e [[Machine Learning-Chapter-4.pdf#page=59|59]].

### Dati
16 campioni in 2-D, 8 per classe:

| $\omega_1$ (neri) $x_1$ | $x_2$ | | $\omega_2$ (rossi) $x_1$ | $x_2$ |
|---|---|---|---|---|
| .15 | .83 | | .10 | .29 |
| .09 | .55 | | .08 | .15 |
| .29 | .35 | | .23 | .16 |
| .38 | .70 | | .70 | .19 |
| .52 | .48 | | .62 | .47 |
| .57 | .73 | | .91 | .27 |
| .73 | .75 | | .65 | .90 |
| .47 | .06 | | .75 | .36* (.32†) |

### Albero ottenuto (slide 58), con impurità entropica di ogni nodo
```
                    x1 < 0.6   [1.0]
              sì /              \ no
      x2 < 0.32 [.88]            x2 < 0.61 [.65]
     sì /       \ no            sì /       \ no
 x1 < 0.35 [.81]  ω1           ω2       x1 < 0.69 [1.0]
  sì /  \ no                             sì /  \ no
   ω2    ω1                               ω2    ω1
```
Nello spazio $(x_1,x_2)$ le regioni sono **rettangoli** con lati **paralleli agli assi**: ogni test guarda una sola feature.

> [!example] Verifica delle impurità a mano
> - **Radice**: 8 vs 8 → $H=1.0$ ✓.
> - **$x_1<0.6$** (sì): $\omega_1$ con $x_1<0.6$ sono 7 (tutti tranne $(.73,.75)$); $\omega_2$ sono 3 ($.10,.08,.23$). $H(\frac7{10})=0.881\approx.88$ ✓.
> - **$x_1\ge0.6$** (no): 1 $\omega_1$ e 5 $\omega_2$ → $H(\frac16)=0.650$ ✓.
> - $\Delta i$ alla radice: $1-\frac{10}{16}\cdot0.881-\frac6{16}\cdot0.650=0.206$.
> - **$x_2<0.32$** dentro il ramo sinistro: arrivano 1 $\omega_1$ $(.47,.06)$ e 3 $\omega_2$ → $H(\frac14)=0.811\approx.81$ ✓; il ramo "no" ha 6 $\omega_1$ e 0 $\omega_2$: **puro** → foglia $\omega_1$.
> - **$x_2<0.61$** nel ramo destro: "sì" ha 4 $\omega_2$ (puro), "no" ha $(.73,.75)\in\omega_1$ e $(.65,.90)\in\omega_2$ → $H=1.0$ ✓, risolto da $x_1<0.69$.

### Instabilità (slide 59)
Si cambia **un solo campione**: il punto $\omega_2$ $(.75,.36)$ diventa $(.75,.32)$. L'albero appreso diventa **completamente diverso**:
```
                 x2 < 0.33  [1.0]
            sì /            \ no
    x2 < 0.09 [.59]       x1 < 0.6 [.76]
     /      \              /      \
   ω1       ω2           ω1     x1 < 0.69 [.92]
                                  /     \
                                ω2       ω1
```
Anche la partizione dello spazio cambia (fascia orizzontale per $\omega_2$ invece di blocchi).

> [!warning] Nota della slide
> I CART sono soggetti a **problemi di instabilità**: piccole variazioni nei dati di training possono cambiare drasticamente l'albero (la radice diversa si propaga a tutto il resto, perché la costruzione è greedy). È alta **varianza** nel senso bias–varianza (→ [[00a Prerequisiti Chapter 2#8.2 Bias e varianza: il bersaglio 🎯|Chapter 2]]).

## Decision Trees multivariati ([[Machine Learning-Chapter-4.pdf#page=60|slide 60–61]])
- Se gli split "naturali" dei dati reali **non sono paralleli agli assi** delle feature, o se il training set è molto diverso da distribuzioni semplici, il metodo visto può **generalizzare male**.
- Soluzione più semplice: permettere split **non paralleli agli assi**, cioè test del tipo $\mathbf{w}^t\mathbf{x}<w_0$ (un **classificatore lineare** nel nodo), addestrati ad esempio con **discesa del gradiente** su un criterio di classificazione o di errore quadratico.

**Slide 61**: stessa coppia di classi separate da una frontiera **obliqua**.
- **In alto**: albero con split paralleli agli assi → la frontiera obliqua è approssimata a **scalini**, serve un albero più profondo e le regioni sono complicate.
- **In basso**: albero **multivariato** con test del tipo $0.04x_1+0.16x_2<0.11$ → pochi nodi e frontiere oblique che seguono i dati.

## Altri metodi ad albero ([[Machine Learning-Chapter-4.pdf#page=62|slide 62]])
- Praticamente tutte le tecniche ad albero incorporano i concetti visti.
- La maggior parte usa l'**impurità entropica**; ci sono molte scelte per regole di stop, metodi di pruning e trattamento degli **attributi mancanti**.
- Altri due algoritmi popolari: **ID3** e **C4.5**.
- I problemi di **instabilità** hanno dato origine alle **random forest**, molto efficaci.

> [!note] In due righe (non nelle slide)
> - **ID3**: pensato per attributi **nominali**; ogni nodo fa uno split **a più vie** (un ramo per ogni valore dell'attributo), criterio = guadagno di informazione (riduzione di entropia).
> - **C4.5**: successore di ID3; gestisce feature **reali** (soglie), **attributi mancanti**, e fa **pruning**.
> - **Random forest**: molti alberi, ognuno addestrato su un campione **bootstrap** del training e scegliendo gli split tra un **sottoinsieme casuale di feature**; decisione a **voto di maggioranza**. Mediare tanti alberi instabili ma diversi riduce la varianza.

## Autoverifica
> [!question]- Perché non far crescere l'albero fino in fondo? E perché non fermarsi presto?
> Fino in fondo → overfitting sul training. Troppo presto → errore di training troppo alto (underfitting).

> [!question]- Quattro criteri per fermare gli split?
> Cross-validation, soglia sulla riduzione di impurità, compromesso complessità–accuratezza, test d'ipotesi.

> [!question]- Differenza tra stopped splitting e pruning? Pro e contro.
> Stopped (pre-pruning): dichiaro foglia durante la crescita; economico ma può fermarsi troppo presto. Pruning (post-pruning): cresco tutto e poi fondo coppie di foglie vicine se l'impurità cresce poco; usa tutta l'informazione ma costa di più, albero sbilanciato.

> [!question]- Come si etichettano le foglie?
> Con la classe presente (se pura) o con la classe maggioritaria. Impurità troppo bassa può indicare overfitting.

> [!question]- Cosa mostra l'esempio della slide 59?
> Spostando un solo campione l'albero cambia completamente: i CART sono instabili.

> [!question]- Cosa sono i Decision Trees multivariati e quando servono?
> Alberi con test lineari $\mathbf{w}^t\mathbf{x}<w_0$ nei nodi (split obliqui); servono quando le frontiere naturali non sono parallele agli assi.

> [!question]- Cosa sono ID3, C4.5, random forest?
> Altri algoritmi ad albero (ID3 per attributi nominali con split a più vie; C4.5 con feature reali, dati mancanti, pruning); random forest = insieme di alberi su bootstrap e sottoinsiemi di feature, nato per ridurre l'instabilità.
