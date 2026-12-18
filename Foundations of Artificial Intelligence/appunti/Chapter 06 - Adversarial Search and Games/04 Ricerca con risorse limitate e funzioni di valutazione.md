---
date: 2026/10/20
tags:
  - FAI
  - FAI/chapter06
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 04 – Ricerca con risorse limitate e funzioni di valutazione
Slide: [[HANDOUTS-06-AdversarialSearch.pdf#page=40|slide 31]] → [[HANDOUTS-06-AdversarialSearch.pdf#page=46|slide 37]] · [[00 Indice Chapter 06|↑ Indice]]

## Il problema ([[HANDOUTS-06-AdversarialSearch.pdf#page=40|slide 31]])
Nei giochi reali la **ricerca completa è impraticabile**: complessità $b^d$ (scacchi $\approx35^{100}$).

> [!info] Idea di Shannon (1949): depth-limited search
> - **tagliare** la ricerca Min-Max **dopo una profondità limitata**;
> - sostituire l'**utilità terminale** con una **valutazione** per i nodi **non terminali**.

Esempio (scacchi): profondità $d=8$ (decente) ⟹ con alpha-beta $35^{8/2}=35^4$ nodi, circa $1.5\cdot10^6$ (la slide riporta un ordine di grandezza di circa $10^5$): **fattibile**.

## Modifiche a Minimax/Alpha-Beta ([[HANDOUTS-06-AdversarialSearch.pdf#page=41|slide 32]])
Si **tagliano** i rami a profondità limitata e si applica una **funzione di valutazione euristica** agli stati ⟹ i nodi non terminali diventano **foglie terminali**.

Due modifiche:
1. sostituire $\text{Utility}(s)$ con una **funzione di valutazione euristica** $\text{Eval}(s)$, che **stima l'utilità** della posizione;
2. sostituire $\text{TerminalTest}(s)$ con un **cutoff test** $\text{CutOffTest}(s,d)$, che decide **quando applicare $\text{Eval}()$**;
3. (più un po' di bookkeeping per **incrementare la profondità** $d$ a ogni chiamata ricorsiva).

$$
\text{H-Minimax}(s,d)=
\begin{cases}
\text{Eval}(s) & \text{se } \text{CutOffTest}(s,d)\\
\max_{a\in\text{Actions}(s)}\text{H-Minimax}(\text{Result}(s,a),d+1) & \text{se } \text{Player}(s)=\text{MAX}\\
\min_{a\in\text{Actions}(s)}\text{H-Minimax}(\text{Result}(s,a),d+1) & \text{se } \text{Player}(s)=\text{MIN}
\end{cases}
$$

**Variante euristica di alpha-beta**: si sostituisce il test terminale con `if CutOffTest(state) then return Eval(state)`.

## Funzioni di valutazione ([[HANDOUTS-06-AdversarialSearch.pdf#page=42|slide 33]])
$\text{Eval}(s)$:
- deve essere **relativamente economica** da calcolare;
- restituisce una **stima dell'utilità attesa** dalla posizione.
	- Funzione **ideale**: restituisce il **vero valore minimax** della posizione.
- Deve **ordinare gli stati terminali nello stesso modo** della funzione di utilità (es. vittorie > patte > sconfitte);
- per gli stati non terminali deve essere **fortemente correlata con le reali probabilità di vittoria**;
- definisce **classi di equivalenza** di posizioni (stesso valore $\text{Eval}(s)$), ad es. restituendo un valore che riflette la **% di stati con ciascun esito**;
- tipicamente **somma lineare pesata di feature**:
$$
\text{Eval}(s)=w_1f_1(s)+w_2f_2(s)+\dots+w_nf_n(s)
$$
	- es. scacchi: $f_{pawns}(s)=\#\text{pedoni bianchi}-\#\text{pedoni neri}$, con pesi $w_{pawns}=1$, $w_{bishops}=w_{knights}=3$, $w_{rooks}=5$, $w_{queens}=9$;
- può **dipendere dalla profondità** (es. i cavalli valgono di più a profondità basse, le torri di più a profondità alte);
- può essere **molto inaccurata** per certe posizioni.

> [!example] Valutazione scacchi
> Posizione con 2 torri bianche (+10) contro 1 torre e un alfiere neri (+8): $\text{Eval}=+2$ per il Bianco. Il materiale somma i pesi di ogni pezzo.

### Esempio di inaccuratezza ([[HANDOUTS-06-AdversarialSearch.pdf#page=43|slide 34]])
Due posizioni con lo **stesso punteggio** (Bianco: $-8$, Nero: $-3$, tocca al Bianco):
- **(a)** il Nero ha un vantaggio di un cavallo e due pedoni ⟹ dovrebbe bastare per vincere;
- **(b)** il Bianco sta per **catturare la regina** ⟹ un vantaggio che dovrebbe bastare per vincere.

La stessa valutazione "materiale" non distingue (a) da (b): in (b) la situazione è **instabile** (la cattura imminente cambierà il punteggio). (Nota personale della slide: solo un giocatore nero molto stupido finirebbe nella situazione (b).)

## Cutting off the search ([[HANDOUTS-06-AdversarialSearch.pdf#page=44|slide 35]])
$\text{CutOffTest}(state,depth)$:

| Approccio | Note |
|---|---|
| **Limite di profondità fisso** | $d$ scelto in modo che una mossa venga scelta **entro il tempo allocato**; a volte dà risultati molto inaccurati (esempio sopra) |
| **Iterative deepening** | più robusto: si ripete con profondità crescente e si usa il risultato dell'ultima profondità completata quando il tempo scade |
| **Stati quiescenti** | più sofisticato: applica $\text{Eval}()$ **solo a stati quiescenti** |

> [!important] Quiescenza
> Uno stato è **quiescente** se è **improbabile** che mostri **grandi oscillazioni di valore** nel prossimo futuro. Es.: posizioni con **catture favorevoli immediate** **non** sono quiescenti (caso (b) sopra).
> ⟹ si **continua a espandere gli stati non quiescenti** finché non si raggiunge la quiescenza.

## Giochi deterministici nella pratica ([[HANDOUTS-06-AdversarialSearch.pdf#page=45|slide 36]]–[[HANDOUTS-06-AdversarialSearch.pdf#page=46|37]])

| Gioco | Fatto |
|---|---|
| **Dama** (1994) | **Chinook** pose fine a 40 anni di regno del campione Marion Tinsley. Usava un **database di finali** con il gioco perfetto per tutte le posizioni con $\le8$ pezzi: $443{,}748{,}401{,}247$ posizioni |
| **Scacchi** (1997) | **Deep Blue** sconfisse Garry Kasparov in 6 partite. Cercava **200 milioni di posizioni al secondo**, valutazione molto sofisticata e metodi non divulgati |
| **Othello** | i campioni umani **rifiutano** di giocare contro i computer, troppo forti |
| **Go** (2016) | **AlphaGo** batte il campione del mondo **Lee Sedol**. Il numero di posizioni possibili supera il numero di atomi dell'universo |

## Autoverifica
> [!question]- Come si adatta Minimax a risorse limitate?
> Si sostituisce $\text{Utility}$ con $\text{Eval}$ e $\text{TerminalTest}$ con $\text{CutOffTest}(s,d)$, incrementando $d$ a ogni chiamata.

> [!question]- Che proprietà deve avere una buona $\text{Eval}$?
> Economica, ordina gli stati terminali come l'utilità, correlata alle reali probabilità di vittoria per i non terminali.

> [!question]- Com'è fatta tipicamente $\text{Eval}$?
> Somma lineare pesata di feature: $w_1f_1+\dots+w_nf_n$ (es. materiale degli scacchi: 1, 3, 3, 5, 9).

> [!question]- Cos'è uno stato quiescente e perché serve?
> Uno stato senza imminenti grandi oscillazioni di valore. Si applica $\text{Eval}$ solo a quelli, espandendo i non quiescenti (es. con catture pendenti).

> [!question]- Perché l'iterative deepening aiuta con i limiti di tempo?
> Si ha sempre una mossa valida dall'ultima profondità completata e non si deve indovinare $d$ in anticipo.
