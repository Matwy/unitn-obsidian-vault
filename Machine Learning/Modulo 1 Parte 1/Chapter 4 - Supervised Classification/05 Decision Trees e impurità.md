---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
Materia: "[[Machine Learning/Machine Learning]]"
---
# 05 – Decision Trees e impurità dei nodi
Slide: [[Machine Learning-Chapter-4.pdf#page=43|slide 43]] → [[Machine Learning-Chapter-4.pdf#page=53|slide 53]] · [[00 Indice Chapter 4|↑ Indice]]

## Dati nominali ([[Machine Learning-Chapter-4.pdf#page=43|slide 43]])
- La maggior parte dei metodi pratici tratta problemi con feature **a valori reali** e con una qualche nozione di **metrica** (distanza).
- Ma un problema può coinvolgere **dati nominali**: descrizioni **discrete**, senza alcuna nozione naturale di **somiglianza** né di **ordine** (che distanza c'è tra "rosso" e "verde"?).
- Si abbandona allora la descrizione dei pattern come vettori di numeri reali e si passa a **liste di attributi**.
- Approccio comune: specificare i valori di un numero fisso di proprietà con una **$d$-upla di proprietà**.

> [!example] Esempio (slide 43)
> Una mela → (color = red, texture = shiny, taste = sweet, size = small): una 4-upla.

## Classificare con domande ([[Machine Learning-Chapter-4.pdf#page=44|slide 44]])
- Come usare al meglio dati nominali per classificare? E soprattutto come **imparare** le categorie in modo efficiente da dati **non metrici**?
- Si va oltre le distribuzioni di probabilità continue e le metriche, verso problemi **discreti** affrontati con metodi **basati su regole** (rule-based) o di **pattern recognition sintattico**.
- È naturale e intuitivo classificare un pattern con una **sequenza di domande**, in cui la domanda successiva **dipende dalla risposta** a quella corrente.

## Struttura dell'albero ([[Machine Learning-Chapter-4.pdf#page=45|slide 45]])
La sequenza di domande si rappresenta con un **albero di decisione** orientato:
- il primo nodo, la **radice** (root), sta in alto per convenzione;
- è collegato con **rami** (links/branches) orientati ad altri nodi, che a loro volta sono collegati ad altri…
- …fino ai **nodi terminali** o **foglie** (leaf nodes), che non hanno altri rami.

> [!important] Due regole
> - I rami che escono da un nodo devono essere **mutuamente distinti ed esaustivi**: ogni pattern prende **uno e un solo** ramo.
> - Le **foglie portano l'etichetta** di una categoria.

**Esempio della slide (frutta)**:
```
livello 0                  Color?
                 green /   yellow |      \ red
livello 1        Size?         Shape?        Size?
            big/ med| \small  round/ \thin  medium/ \small
livello 2  Watermelon Apple Grape  Size?  Banana  Apple   Taste?
                                big/ \small            sweet/ \sour
livello 3                  Grapefruit Lemon           Cherry  Grape
```
Nota: la stessa classe (Apple, Grape) può comparire in **più foglie**. Classificare = scendere dalla radice rispondendo alle domande.

## Proprietà ([[Machine Learning-Chapter-4.pdf#page=46|slide 46]])
I Decision Trees hanno proprietà interessanti:
- **Interpretabilità**: ogni foglia corrisponde a una regola leggibile ("se colore = giallo e forma = sottile allora banana").
- **Classificazione veloce**: poche domande, una per livello.
- **Facile incorporazione di conoscenza a priori** da parte di esperti umani.

"Ottimo! Ma come costruisco un albero?" → CART.

---

## CART: il framework ([[Machine Learning-Chapter-4.pdf#page=47|slide 47]])
**CART** (Classification And Regression Trees) è un **framework generale** che si può istanziare in modi diversi per produrre alberi diversi. Pone cinque questioni:
1. **Numero di split** per nodo;
2. **Scelta del test** e **impurità del nodo**;
3. **Quando fermare** gli split;
4. **Pruning** (potatura);
5. **Assegnazione delle etichette** alle foglie.

(3–5 → [[06 CART - stop, pruning ed esempi]].)

## Numero di split ([[Machine Learning-Chapter-4.pdf#page=48|slide 48]])
- Ogni esito di decisione in un nodo si chiama **split**, perché corrisponde a **dividere** un sottoinsieme dei dati di training.
- La radice divide **tutto** il training set; ogni decisione successiva divide un **sottoinsieme proprio** dei dati.
- La slide mostra lo stesso albero della frutta trasformato in **albero binario** (domande sì/no: "color = green?", "size = big?", …): ogni albero con split multipli si può riscrivere come albero **binario**, più profondo. CART usa di solito split **binari**.

## Scelta del test ([[Machine Learning-Chapter-4.pdf#page=49|slide 49]])
- Gran parte del lavoro di progetto consiste nel decidere **quale test** (domanda) fare in ogni nodo.
- È importante perché definisce le **frontiere di decisione** prodotte dall'albero.
- Principio fondamentale: **semplicità** (rasoio di Occam). Preferiamo decisioni che portano a un albero **semplice e compatto**, con **pochi nodi**.

## Impurità di un nodo ([[Machine Learning-Chapter-4.pdf#page=50|slide 50]])
- In ogni nodo $N$ cerchiamo il test $T$ che rende i dati che arrivano ai **figli** i più **puri** possibile.
- È più comodo definire l'**impurità** invece della purezza. Sono state proposte diverse misure, tutte con **lo stesso comportamento** di base.
- $i(N)$ = impurità del nodo $N$. In tutti i casi vogliamo:
  - $i(N)=0$ se **tutti** i pattern che arrivano al nodo hanno la **stessa etichetta**;
  - $i(N)$ **grande** se le categorie sono **ugualmente rappresentate**.

## Misure di impurità ([[Machine Learning-Chapter-4.pdf#page=51|slide 51]])
$P(\omega_j)$ = **frazione dei pattern al nodo $N$ che appartengono a $\omega_j$**.

| Misura | Formula | Max (2 classi) |
|---|---|---|
| **Entropia** | $i(N)=-\displaystyle\sum_jP(\omega_j)\log_2P(\omega_j)$ | 1 |
| **Varianza** (solo 2 classi) | $i(N)=P(\omega_1)P(\omega_2)$ | 0.25 |
| **Gini** (generalizza la varianza a $C$ classi) | $i(N)=\displaystyle\sum_{i\ne j}P(\omega_i)P(\omega_j)=1-\sum_jP^2(\omega_j)$ | 0.5 |
| **Misclassificazione** | $i(N)=1-\max_jP(\omega_j)$ | 0.5 |

![[05 Impurità - confronto.svg]]

**Interpretazioni** (non nelle slide):
- **Entropia**: incertezza in bit sulla classe di un pattern che arriva al nodo (→ [[00a Prerequisiti Chapter 4#7. Entropia (per i Decision Trees)|prerequisiti]]).
- **Gini**: probabilità di sbagliare se etichetto un pattern **a caso** secondo le frequenze del nodo (estraggo la classe vera con prob. $P_j$ e la mia etichetta con prob. $P_i$; sbaglio se $i\ne j$). L'identità $\sum_{i\ne j}P_iP_j=1-\sum_jP_j^2$ viene da $\left(\sum_jP_j\right)^2=1$.
- **Misclassificazione**: errore che faccio etichettando il nodo con la classe **maggioritaria**. È lineare a tratti: poco sensibile a split che migliorano la purezza senza cambiare la maggioranza, per questo si usa poco per **crescere** l'albero.

> [!example] Esempio numerico
> Nodo con 6 campioni di $\omega_1$ e 2 di $\omega_2$: $P=(0.75,0.25)$.
> - Entropia: $-0.75\log_20.75-0.25\log_20.25=0.311+0.5=0.811$
> - Varianza: $0.75\cdot0.25=0.1875$
> - Gini: $1-(0.5625+0.0625)=0.375$ (= $2\times$ varianza, per 2 classi)
> - Misclassificazione: $1-0.75=0.25$

## Scegliere lo split: riduzione di impurità ([[Machine Learning-Chapter-4.pdf#page=52|slide 52]])
Domanda chiave: dato un albero parziale fino al nodo $N$, che valore $s$ scegliere per il test $T$?

Euristica ovvia: il test che **diminuisce di più l'impurità**. La **riduzione di impurità** è
$$\boxed{\Delta i(N)=i(N)-P_L\,i(N_L)-(1-P_L)\,i(N_R)}$$
- $N_L$, $N_R$: figli **sinistro** e **destro**;
- $P_L$: frazione dei pattern di $N$ che vanno a sinistra.

Si legge: "impurità prima − impurità media **pesata** dei figli dopo".

- Il miglior valore $s$ è quello che **massimizza** $\Delta i(T)$.
- L'ottimizzazione è **locale** (fatta in un singolo nodo): è un algoritmo **greedy** (→ [[00a Prerequisiti Chapter 4#9.4 Algoritmo greedy|prerequisiti]]).
- **Non c'è garanzia** che una sequenza di decisioni localmente ottime porti all'**ottimo globale**.

> [!example] Esempio numerico
> Nodo: 8 di $\omega_1$, 8 di $\omega_2$ → entropia $i(N)=1$.
> - **Split A**: sinistra (7 $\omega_1$, 1 $\omega_2$), destra (1 $\omega_1$, 7 $\omega_2$). $i(N_L)=i(N_R)=H(\frac78)=0.544$. $\Delta i=1-0.5\cdot0.544-0.5\cdot0.544=0.456$.
> - **Split B**: sinistra (4, 0), destra (4, 8). $i(N_L)=0$, $i(N_R)=H(\frac13)=0.918$. $P_L=\frac4{16}$. $\Delta i=1-0-\frac{12}{16}\cdot0.918=0.311$.
> Scelgo **A**.

> [!note] Split su feature reali
> Con feature numeriche il test è del tipo $x_k<s$. Basta provare come soglie $s$ i **punti medi** tra valori consecutivi (ordinati) dei campioni: in mezzo, $\Delta i$ non cambia. È così che nascono gli split "$x_1<0.6$" dell'esempio CART ([[06 CART - stop, pruning ed esempi#Esempio CART (slide 58–59)|file 06]]).

## Criterio twoing ([[Machine Learning-Chapter-4.pdf#page=53|slide 53]])
Utile per costruire alberi **binari** in problemi **multiclasse**.
- Obiettivo: trovare lo split che separa meglio **gruppi** delle $C$ categorie: una **super-categoria** candidata $C_1$ (tutti i pattern di un sottoinsieme delle categorie) e una super-categoria $C_2$ (tutti gli altri).
- Per ogni split candidato $s$ calcolo la variazione di impurità $\Delta i(s;C_1)$ **come se fosse un problema a 2 classi**.
- Trovo lo split $\hat s(C_1)$ che massimizza la variazione di impurità.
- Infine trovo la super-categoria $\hat C_1$ che massimizza $\Delta i(\hat s(C_1);C_1)$.

> [!example] Intuizione
> Classi {mela, ciliegia, banana, limone}. Invece di cercare subito lo split che separa tutte e quattro, provo raggruppamenti come {mela, ciliegia} vs {banana, limone} (rossi vs gialli): il miglior split per questo problema a due "super-classi" è "color = red?".

## Autoverifica
> [!question]- Cosa sono i dati nominali e perché servono i Decision Trees?
> Attributi discreti senza metrica né ordine (colore, sapore…). Metodi basati su distanze o pdf continue non si applicano; un albero di domande sì.

> [!question]- Due regole sui rami e sulle foglie?
> I rami uscenti da un nodo sono mutuamente distinti ed esaustivi; le foglie portano un'etichetta di classe.

> [!question]- Tre proprietà dei Decision Trees?
> Interpretabilità, classificazione veloce, facile incorporazione di conoscenza esperta.

> [!question]- Le cinque questioni di CART?
> Numero di split, scelta del test/impurità, quando fermarsi, pruning, etichette delle foglie.

> [!question]- Scrivi le quattro misure di impurità. Che proprietà comuni hanno?
> Entropia $-\sum P_j\log_2P_j$; varianza $P_1P_2$; Gini $1-\sum P_j^2$; misclassificazione $1-\max P_j$. Tutte 0 se il nodo è puro, massime con classi ugualmente rappresentate.

> [!question]- Come si sceglie lo split? È ottimo?
> Massimizzando $\Delta i(N)=i(N)-P_Li(N_L)-(1-P_L)i(N_R)$. È una scelta greedy locale: nessuna garanzia di ottimo globale.

> [!question]- Cos'è il twoing criterion?
> Per alberi binari multiclasse: raggruppo le classi in due super-categorie, trovo lo split migliore per quel problema a 2 classi e scelgo il raggruppamento con la maggiore riduzione di impurità.
