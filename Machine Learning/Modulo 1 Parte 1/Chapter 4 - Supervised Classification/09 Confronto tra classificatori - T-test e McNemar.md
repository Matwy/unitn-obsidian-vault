---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 09 – Confronto tra classificatori: T-test e test di McNemar
Slide: [[Machine Learning-Chapter-4.pdf#page=74|slide 74]] → [[Machine Learning-Chapter-4.pdf#page=79|slide 79]] · [[00 Indice Chapter 4|↑ Indice]]

## Il problema ([[Machine Learning-Chapter-4.pdf#page=74|slide 74]])
Ho due classificatori addestrati $C_1$ e $C_2$. Voglio sapere se la **differenza di accuratezza** tra i due è **statisticamente significativa** o se è dovuta al caso (quel particolare test set, quella particolare divisione in fold).

Due metodi di **test d'ipotesi**:
- **T-test** (test di Student);
- **test di McNemar**.

Schema comune: si testa un'ipotesi $H_0$, detta **ipotesi nulla**, contro un'altra ipotesi $H_1$, detta **alternativa**. L'obiettivo è capire se le differenze osservate sotto $H_0$ sono dovute alla **casualità** oppure no. (Ripasso → [[00a Prerequisiti Chapter 4#8. Test d'ipotesi in 5 minuti ⚠️|prerequisiti]].)

---

## T-test ([[Machine Learning-Chapter-4.pdf#page=75|slide 75–77]])
### Setup (slide 75)
Valuto l'accuratezza di $C_1$ e $C_2$ con **k-fold cross-validation** (→ [[07 Errore di generalizzazione e cross-validation]]), usando **gli stessi fold** per entrambi:

| Fold | $C_1$ | $C_2$ | $\Delta$ |
|---|---|---|---|
| Fold 1 | 92.4 | 92.0 | +0.4 |
| Fold 2 | 91.8 | 90.6 | +1.2 |
| … | … | … | … |
| Fold $i$ | $A_{1i}$ | $A_{2i}$ | $\Delta_i$ |
| … | … | … | … |
| Fold $K$ | 89.4 | 90.4 | −1.0 |

- $H_0$: la **differenza media è zero** (i due classificatori sono equivalenti).
- Test **appaiato** (paired: stessi fold) e **a due code** (two-tailed: mi interessa una differenza in qualunque verso).
- Si assume che le $\Delta_i$ siano distribuite **normalmente**.

### Statistica T (slide 76)
$$T=\frac{\text{segnale}}{\text{rumore}}=\frac{\text{differenza tra le medie dei gruppi}}{\text{variabilità dei gruppi}}$$
Nel nostro caso:
$$\bar\Delta=\frac1k\sum_{i=1}^k(A_{1i}-A_{2i})=\frac1k\sum_{i=1}^k\Delta_i\qquad\mathrm{Var}(\Delta)=\frac{1}{k-1}\sum_{i=1}^k(\Delta_i-\bar\Delta)^2$$
$$\boxed{T=\frac{\bar\Delta}{\sqrt{\mathrm{Var}(\Delta)/k}}}$$
Il denominatore è l'**errore standard** della media: la media di $k$ valori fluttua $\sqrt k$ volte meno dei singoli valori.

### Decisione (slide 77)
Per rifiutare o no $H_0$ confronto il valore $T$ con un **valore critico** $T_c$, che dipende da:
- il **livello di confidenza** / significatività desiderato $\alpha$ (es. 5%);
- i **gradi di libertà** $df=k-1$.

$T_c$ si legge dalla **tabella della distribuzione t di Student** (la slide ne riporta una: colonne per livello di confidenza a una e due code, righe per $df$).

```mermaid
graph LR
  A{"abs T ≤ Tc ?"} -- sì --> B["Accetto H0: la differenza di accuratezza tra C1 e C2 NON è statisticamente significativa"]
  A -- no --> C["Rifiuto H0: la differenza È significativa"]
```
(La slide scrive $T\le T_c$; essendo un test a due code si confronta il **valore assoluto** $\lvert T\rvert$, altrimenti una differenza molto negativa verrebbe sempre "accettata".)

> [!example] Esempio numerico completo
> $k=5$ fold, differenze $\Delta=(+0.4,\,+1.2,\,-1.0,\,+0.8,\,+0.6)$.
> 1. $\bar\Delta=\frac{0.4+1.2-1.0+0.8+0.6}{5}=\frac{2.0}{5}=0.4$
> 2. Scarti: $0,\ 0.8,\ -1.4,\ 0.4,\ 0.2$ → quadrati: $0,\ 0.64,\ 1.96,\ 0.16,\ 0.04$ → somma $2.8$ → $\mathrm{Var}=\frac{2.8}{4}=0.7$
> 3. $T=\frac{0.4}{\sqrt{0.7/5}}=\frac{0.4}{0.374}=1.07$
> 4. $df=4$, $\alpha=5\%$ due code → $T_c=2.776$.
> 5. $\lvert T\rvert=1.07\le2.776$ → **accetto $H_0$**: $C_1$ è in media 0.4 punti meglio, ma con questa variabilità tra i fold la differenza **non è significativa**.

> [!warning] Limiti (non nelle slide)
> I fold della k-fold **condividono gran parte del training set**, quindi le $\Delta_i$ non sono davvero indipendenti: il t-test tende a trovare differenze significative **troppo spesso**. Con pochi fold, inoltre, l'ipotesi di normalità è difficile da verificare.

---

## Test di McNemar ([[Machine Learning-Chapter-4.pdf#page=78|slide 78–79]])
### Setup (slide 78)
- Test **appaiato** e **non parametrico** (nessuna ipotesi di normalità) per confrontare due classificatori su **un** dataset dopo un processo **hold-out** (sullo **stesso test set**).
- Per ogni campione di test annoto se $C_1$ e $C_2$ sono corretti o no:

| Campione | $C_1$ | $C_2$ |
|---|---|---|
| #1 | corretto | corretto |
| #2 | corretto | sbagliato |
| … | … | … |
| #i | sbagliato | sbagliato |
| … | … | … |
| #N | sbagliato | corretto |

e li riassumo in una **tabella di contingenza**:

| | $C_2$ corretto | $C_2$ sbagliato |
|---|---|---|
| **$C_1$ corretto** | $N_{11}$ | $N_{10}$ |
| **$C_1$ sbagliato** | $N_{01}$ | $N_{00}$ |

- $H_0$: $C_1$ e $C_2$ **sbagliano allo stesso modo** (disaccordo simmetrico: $N_{01}\approx N_{10}$).

> [!tip] Chi conta davvero
> $N_{11}$ e $N_{00}$ (entrambi giusti o entrambi sbagliati) **non dicono nulla** su chi è migliore. Contano solo i **disaccordi**: $N_{10}$ = campioni in cui vince $C_1$, $N_{01}$ = campioni in cui vince $C_2$.

### Statistica (slide 79)
$$\boxed{Z^2=\frac{(N_{10}-N_{01})^2}{N_{10}+N_{01}}}$$
- Sotto $H_0$ ($N_{01}\approx N_{10}$), $Z^2$ segue una distribuzione **$\chi^2$ con 1 grado di libertà**.
- Per un test al **95% di confidenza**: $\chi^2_{1,0.95}=3.84$.
- Se $Z^2>3.84$, con il 95% di confidenza **rifiuto** l'ipotesi nulla che i due classificatori si comportino allo stesso modo.

**Perché $\chi^2_1$** (non nelle slide): sotto $H_0$ ogni disaccordo è "testa o croce" tra $C_1$ e $C_2$; su $n=N_{10}+N_{01}$ disaccordi, $N_{10}\sim\text{Binomiale}(n,\tfrac12)$ con media $n/2$ e varianza $n/4$. Standardizzando, $Z=\frac{N_{10}-n/2}{\sqrt{n/4}}=\frac{N_{10}-N_{01}}{\sqrt{N_{10}+N_{01}}}\approx\mathcal N(0,1)$, quindi $Z^2\sim\chi^2_1$.

> [!example] Esempio numerico
> Test set di 200 campioni: $N_{11}=150$, $N_{10}=25$, $N_{01}=10$, $N_{00}=15$.
> Accuratezze: $C_1=\frac{175}{200}=87.5\%$, $C_2=\frac{160}{200}=80\%$.
> $Z^2=\frac{(25-10)^2}{25+10}=\frac{225}{35}=6.43>3.84$ → **rifiuto $H_0$**: $C_1$ è significativamente migliore.
> Se invece fosse $N_{10}=20$, $N_{01}=12$: $Z^2=\frac{64}{32}=2<3.84$ → differenza non significativa.

> [!note] Correzione di continuità
> In molti testi si usa $Z^2=\frac{(\lvert N_{10}-N_{01}\rvert-1)^2}{N_{10}+N_{01}}$ (correzione di Edwards), più prudente quando i disaccordi sono pochi. Le slide usano la versione senza correzione.

## T-test vs McNemar
| | T-test | McNemar |
|---|---|---|
| Protocollo | k-fold CV (stessi fold) | hold-out (stesso test set) |
| Dati usati | accuratezze per fold $A_{1i},A_{2i}$ | esiti campione per campione (tabella di contingenza) |
| Ipotesi | $\Delta_i$ Gaussiane | nessuna (non parametrico) |
| $H_0$ | differenza media = 0 | disaccordi simmetrici $N_{01}=N_{10}$ |
| Statistica | $T=\bar\Delta/\sqrt{\mathrm{Var}(\Delta)/k}$ ~ t con $k-1$ df | $Z^2=\frac{(N_{10}-N_{01})^2}{N_{10}+N_{01}}$ ~ $\chi^2_1$ |
| Soglia (5%) | $T_c$ dalla tabella (es. 2.776 per $df=4$) | 3.84 |
| Costo | $k$ addestramenti per classificatore | 1 addestramento |

## Autoverifica
> [!question]- Perché serve un test statistico per confrontare due classificatori?
> Perché una differenza di accuratezza può essere dovuta al caso (test set, fold); il test dice se è significativa.

> [!question]- T-test: ipotesi nulla, ipotesi sui dati, statistica, gradi di libertà.
> $H_0$: differenza media nulla. Test appaiato a due code con $\Delta_i$ normali. $T=\bar\Delta/\sqrt{\mathrm{Var}(\Delta)/k}$, $\mathrm{Var}$ con $1/(k-1)$. $df=k-1$.

> [!question]- Come si decide nel T-test?
> Si confronta $\lvert T\rvert$ con $T_c$ (da tabella, dato $\alpha$ e $df$): se $\le T_c$ si accetta $H_0$ (differenza non significativa), altrimenti si rifiuta.

> [!question]- McNemar: in che protocollo si usa, cos'è la tabella di contingenza, qual è $H_0$?
> Hold-out, stesso test set. Tabella 2×2 di corretto/sbagliato per $C_1$ e $C_2$. $H_0$: i due classificatori sbagliano allo stesso modo ($N_{01}\approx N_{10}$).

> [!question]- Statistica di McNemar, distribuzione e soglia al 95%?
> $Z^2=\frac{(N_{10}-N_{01})^2}{N_{10}+N_{01}}\sim\chi^2_1$; soglia 3.84.

> [!question]- Perché $N_{11}$ e $N_{00}$ non compaiono nella statistica?
> Perché nei casi in cui i due classificatori concordano non c'è informazione su quale sia migliore.
