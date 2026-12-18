---
date: 2026/10/13
tags:
  - SIV/images2
pdf: "[[04-images-2.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 03 – Operatori sull'istogramma: stretching, clipping, thresholding, negativo, equalizzazione
Slide: [[04-images-2.pdf#page=18|slide 18]] → [[04-images-2.pdf#page=29|slide 29]] · [[00 Indice Images 2|↑ Indice]]

## Idea generale ([[04-images-2.pdf#page=18|slide 18]])
Si applica una **relazione ingresso-uscita** (in generale non lineare) $i_{out}=T(i_{in})$ a ogni pixel; l'effetto si legge sull'istogramma. Operatori:
1. **stretching**
2. **clipping**
3. **thresholding**
4. **equalizzazione**
5. **inversione** (negativo)

Convenzione: intensità **normalizzate** in $[0,1]$ (0 = nero, 1 = bianco).

> [!tip] La regola d'oro per leggere le curve
> La **pendenza** della curva $T$ in un intervallo dice cosa succede a quei livelli:
> - pendenza **> 1** → **espansione**: livelli vicini vengono allontanati, il contrasto **aumenta**;
> - pendenza **< 1** → **compressione**: livelli vengono avvicinati (o fusi), il contrasto **diminuisce**;
> - pendenza **= 0** → tutti i livelli collassano in uno solo.

## Histogram stretching ([[04-images-2.pdf#page=19|slide 19]] → [[04-images-2.pdf#page=20|slide 20]])
**Obiettivo**: aumentare il contrasto in un certo **intervallo di grigi** $[a,b]$.
Poiché il numero totale di livelli resta lo stesso, bisogna **comprimere** la dinamica fuori dall'intervallo scelto.

Si usa una curva **lineare a tratti** (3 segmenti):
$$
i_{out}=\begin{cases}
\alpha\, i_{in} & 0\le i_{in}<a\\
\beta\,(i_{in}-a)+v_a & a\le i_{in}<b\\
\gamma\,(i_{in}-b)+v_b & b\le i_{in}\le 1
\end{cases}
$$
- $\alpha,\gamma<1$ → **compressione** dei toni fuori da $[a,b]$
- $\beta>1$ → **espansione** dei toni in $[a,b]$
- $v_a=\alpha a$, $v_b=v_a+\beta(b-a)$ garantiscono la continuità.

**Effetto sull'istogramma** (slide 20): compare il **combing** (*pettine*).
- Nella zona espansa i livelli d'ingresso, che sono discreti, vengono mappati su livelli d'uscita **distanziati**: tra un bin pieno e l'altro restano **bin vuoti** → istogramma a denti di pettine.
- Non si creano nuove informazioni: si "allargano" solo i livelli esistenti.

## Histogram clipping ([[04-images-2.pdf#page=21|slide 21]] → [[04-images-2.pdf#page=22|slide 22]])
Caso particolare dello stretching con $\alpha=\gamma=0$:
$$
i_{out}=\begin{cases}
0 & 0\le i_{in}<a\\
\beta\,(i_{in}-a) & a\le i_{in}<b\\
1 & b\le i_{in}\le 1
\end{cases}
\qquad \beta=\frac{1}{b-a}>1
$$
- pixel con $i_{in}<a$ → **neri**;
- pixel con $i_{in}>b$ → **bianchi**;
- tutta la dinamica $[0,1]$ è dedicata ai livelli fra $a$ e $b$.

**Istogramma**: **combing** nella parte centrale + **impulsi in 0 e in 1** (tutti i pixel saturati si accumulano negli estremi).

> [!example] È l'auto-contrast degli editor
> Scegliendo $a$ e $b$ come il minimo e il massimo livello effettivamente presenti (o i percentili 1% e 99%), si ottiene il classico "contrasto automatico" per un'immagine con istogramma stretto.

## Histogram thresholding ([[04-images-2.pdf#page=23|slide 23]] → [[04-images-2.pdf#page=24|slide 24]])
Facendo collassare $a$ e $b$ in un unico punto, la curva diventa un **gradino** ($\beta\to\infty$, transizione):
$$
i_{out}=\begin{cases}
0 & 0\le i_{in}<a\\
1 & a\le i_{in}\le 1
\end{cases}
$$
- sotto la soglia $a$ → **nero**, sopra → **bianco**: l'immagine diventa **binaria** (1 bpp).
- **Istogramma**: solo **2 impulsi**, in 0 e in 1.
- Utile per separare oggetto e sfondo, specie con istogramma **bimodale** (soglia nella "valle" tra i due modi).

## Histogram inversion: negativo ([[04-images-2.pdf#page=25|slide 25]] → [[04-images-2.pdf#page=26|slide 26]])
Per ottenere il **negativo fotografico** si invertono tutte le intensità: retta con **pendenza negativa**
$$
i_{out}=1-i_{in}
$$
**Istogramma**: viene **ribaltato** (*flipping*) orizzontalmente; la pendenza ha modulo 1, quindi niente combing.

## Histogram equalization ([[04-images-2.pdf#page=27|slide 27]] → [[04-images-2.pdf#page=29|slide 29]])
**Obiettivo**: rimappare i livelli di grigio in modo che l'istogramma risulti **piatto** (*equalizzato*).

**Motivazione teorica** (teoria dell'informazione): una variabile aleatoria con distribuzione **uniforme** ha **massima entropia**, cioè massimo contenuto informativo → si sfruttano al meglio tutti i livelli disponibili.

**Teorema di statistica** usato:
> Sia $u$ una variabile aleatoria con PDF $f_u(u)$ e sia $F_u(\alpha)=\Pr\{u<\alpha\}$ la sua distribuzione (CDF). Allora $v=F_u(u)$ è **uniformemente distribuita** in $[0,1]$.

> [!info] Perché il teorema è vero (dimostrazione in una riga)
> $F_u$ è monotona crescente, quindi $\Pr\{v<t\}=\Pr\{F_u(u)<t\}=\Pr\{u<F_u^{-1}(t)\}=F_u(F_u^{-1}(t))=t$: la CDF di $v$ è la retta $t$, cioè $v$ è uniforme.

**Nel discreto** (slide 28):

| Continuo          | Discreto                                            |
| ----------------- | --------------------------------------------------- |
| PDF $f_u(u)$      | istogramma $h(p)$                                   |
| CDF $F_u(\alpha)$ | istogramma cumulativo $C_h(\alpha)$                 |
| $v=F_u(u)$        | $i_{out}=C_h(i_{in})$ (riscalato a $2^b-1$ livelli) |

**NB**: qui $F_u(\cdot)$ **non ha più il significato di distribuzione statistica**, ma diventa semplicemente la **curva di trasformazione** ingresso-uscita.

**Lettura della curva** (pendenza di $C_h$ = $h$):
- **picchi** dell'istogramma → pendenza **alta** → **espansione** (i livelli molto popolati vengono allargati);
- **valli** dell'istogramma → pendenza **bassa** → **compressione** (i livelli poco usati vengono accorpati).

**Risultato reale** (slide 29): l'istogramma **non è mai perfettamente piatto**, perché i livelli sono discreti:
- nelle zone di **espansione** i bin vengono separati (**pettine**), ma la loro altezza **non si può abbassare** (un bin non si può dividere: tutti i pixel con lo stesso valore vanno nello stesso valore d'uscita);
- nelle zone di **compressione** più bin si **sommano** ma raramente raggiungono esattamente l'altezza obiettivo.
Mediamente, però, su intervalli ampi la densità diventa circa uniforme.

> [!example] Mini-esempio a 3 bit (8 livelli, 0…7) — non nelle slide
> Immagine scura: $h=[0.30,\ 0.30,\ 0.20,\ 0.10,\ 0.05,\ 0.05,\ 0,\ 0]$
> $C_h=[0.30,\ 0.60,\ 0.80,\ 0.90,\ 0.95,\ 1,\ 1,\ 1]$
> Mappa $i_{out}=\text{round}(7\cdot C_h(i_{in}))$: $0\to2$, $1\to4$, $2\to6$, $3\to6$, $4\to7$, $5\to7$.
> - I livelli **popolati** 0, 1, 2 (picchi) vengono **allargati** su 2, 4, 6: passo 2 → espansione, pettine (bin 3 e 5 vuoti).
> - I livelli **rari** 3, 4, 5 (coda) vengono **compressi** in 6 e 7.
> - Istogramma risultante: $h_{out}(2)=0.30,\ h_{out}(4)=0.30,\ h_{out}(6)=0.30,\ h_{out}(7)=0.10$ → molto più distribuito su tutta la dinamica, ma non piatto (i bin da 0.30 non si possono dividere).

## Riepilogo degli operatori
| Operatore      | Curva                                                    | Effetto sull'istogramma                              |
| -------------- | -------------------------------------------------------- | ---------------------------------------------------- |
| Stretching     | lineare a tratti, $\beta>1$ al centro, $\alpha,\gamma<1$ | combing nella zona espansa                           |
| Clipping       | $\alpha=\gamma=0$                                        | combing + impulsi in 0 e 1                           |
| Thresholding   | gradino in $a$                                           | solo 2 impulsi (immagine binaria)                    |
| Negativo       | $1-i_{in}$                                               | ribaltamento                                         |
| Equalizzazione | $C_h(i_{in})$                                            | circa piatto (pettine nei picchi, somma nelle valli) |

## Autoverifica
> [!question]- Cosa significa che una curva ha pendenza maggiore o minore di 1?
> Pendenza > 1: espansione, i livelli in quell'intervallo vengono allontanati e il contrasto aumenta. Pendenza < 1: compressione, i livelli si avvicinano o si fondono e il contrasto cala.

> [!question]- Perché lo stretching produce il "combing" nell'istogramma?
> I livelli d'ingresso sono discreti; espandendoli vengono mappati su uscite distanziate e i bin intermedi restano vuoti. Non si crea nuova informazione.

> [!question]- Che relazione c'è tra stretching, clipping e thresholding?
> Il clipping è uno stretching con $\alpha=\gamma=0$ (saturazione sotto $a$ e sopra $b$); il thresholding è il clipping con $a=b$, cioè un gradino che rende l'immagine binaria.

> [!question]- Spiega l'equalizzazione dell'istogramma: obiettivo, teorema, implementazione.
> Obiettivo: istogramma piatto, massima entropia. Teorema: se $F_u$ è la CDF di $u$, $F_u(u)$ è uniforme. Nel discreto si usa l'istogramma cumulativo $C_h$ come curva di trasformazione: i picchi vengono espansi, le valli compresse.

> [!question]- Perché l'istogramma equalizzato non è perfettamente piatto?
> Per la discretizzazione: nell'espansione i bin si separano ma non si possono abbassare (non si divide un bin), nella compressione si sommano ma raramente danno esattamente il valore obiettivo.
