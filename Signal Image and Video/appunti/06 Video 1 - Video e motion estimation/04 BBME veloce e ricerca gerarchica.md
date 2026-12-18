---
date: 2026/10/27
tags:
  - SIV/video1
pdf: "[[06-video-1.pdf]]"
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# 04 – BBME veloce e ricerca gerarchica
Slide: [[06-video-1.pdf#page=39|slide 39]] → [[06-video-1.pdf#page=50|slide 50]] · [[00 Indice Video 1|↑ Indice]]

## Metodi veloci ([[06-video-1.pdf#page=39|slide 39]])
- Idea: **ridurre il numero di candidati** da confrontare.
- **Principio di località**: match molto buoni si trovano probabilmente **vicino** a match ragionevolmente buoni.
- Le strategie sono più o meno legate alla **ricerca basata sul gradiente**: si va nella direzione in cui l'errore **diminuisce di più**.
- La soluzione è **sub-ottima** (un **minimo locale**).
- Due esempi: **three-step search** e **2D-log search**.

## Three-step search ([[06-video-1.pdf#page=40|slide 40]] → [[06-video-1.pdf#page=42|slide 42]])
Si basa sulla località; il **numero di passi** (e di calcoli di DFD) è **fissato a priori**.
1. Si valuta un sottoinsieme di soluzioni equispaziate con **passo 4** in ogni direzione: **9 posizioni** (centro compreso).
2. Il miglior match diventa il nuovo centro; il passo si **dimezza** (2): **+8 posizioni**.
3. Dal nuovo miglior match si fa una ricerca locale sugli **8-connessi** (passo 1): **+8 posizioni**.

```mermaid
graph LR
  A["Passo 4<br/>9 posizioni"] --> B["Passo 2<br/>+8 attorno al migliore"]
  B --> C["Passo 1 (8-connessi)<br/>+8 attorno al migliore"]
  C --> D[Motion vector]
```

> [!example] Risparmio ([[06-video-1.pdf#page=41|slide 41]])
> - three-step: $9+8\cdot2=$ **25** match
> - esaustiva con raggio $R=7$: $(2R+1)^2=$ **225** match
> - **speed-up = 9**
>
> La slide indica come area "virtualmente" coperta $13\times13=169$ posizioni; con passi 4+2+1 lo spostamento massimo è $\pm7$, cioè $15\times15=225$, coerente con il confronto con l'esaustiva.

Risultato su una sequenza di test: [[06-video-1.pdf#page=42|slide 42]].

## 2D-log search ([[06-video-1.pdf#page=43|slide 43]] → [[06-video-1.pdf#page=45|slide 45]])
Simile al three-step, ma il **numero di posizioni ispezionate non è fisso**.
1. Si inizializza il passo a $S$.
2. Si valuta la posizione corrente (centro della finestra) e le posizioni a distanza $S$ nelle **4 direzioni** N, S, W, E.
3. **Se** il migliore è il **centro**, si **dimezza** il passo ($S=S/2$); **altrimenti** si **sposta il centro** sul migliore, **mantenendo** il passo. (Qui serve un **controllo dei bordi**, per non uscire dalla finestra.)
4. **Se** $S>2$ torna al passo 2; **altrimenti** si sceglie il migliore fra il centro corrente e i suoi **8-connessi** ed **esce**.

```mermaid
graph TD
  A[S = passo iniziale] --> B[Valuta centro + 4 vicini<br/>N, S, W, E a distanza S]
  B --> C{Migliore = centro?}
  C -- sì --> D[S = S/2]
  C -- no --> E[Sposta il centro<br/>sul migliore]
  D --> F{S > 2?}
  E --> F
  F -- sì --> B
  F -- no --> G[Migliore fra centro<br/>e 8-connessi → fine]
```

- Il numero di posizioni è **variabile** e si stima solo **statisticamente**; i valori tipici mostrano che va **meglio** del three-step.
- Nell'esempio della [[06-video-1.pdf#page=44|slide 44]] servono **21 match** in totale (passi 2 e poi 1).

## Ricerca gerarchica ([[06-video-1.pdf#page=46|slide 46]] → [[06-video-1.pdf#page=48|slide 48]])
- Si analizzano i frame a **risoluzione crescente**.
- A **bassa risoluzione** la ricerca è **molto veloce** (ma grossolana) su **aree grandi**.
- Trovata una buona soluzione, si **aumenta la risoluzione** per **raffinare** il MV.
- Si basa ancora sulla **località**.

**Piramide di immagini** ([[06-video-1.pdf#page=47|slide 47]]):
- i frame vengono filtrati **passa-basso** e **sottocampionati** per ottenere versioni scalate;
- un **piccolo** spostamento a bassa risoluzione corrisponde a un **grande** spostamento nell'originale.

**Procedura** ([[06-video-1.pdf#page=48|slide 48]]):
1. Si stima il moto partendo dalla **cima** della piramide (risoluzione **minima**), con un qualunque metodo (esaustivo o veloce).
2. Il campo di moto trovato si **proietta** sul livello sotto, **riscalando** i vettori (×2).
3. Per località il vero MV è **nelle vicinanze** → si cerca su una **finestra più piccola**.
4. Si ripete per ogni livello fino alla **base** (piena risoluzione).

Al livello $l$: $\tilde d_l=2\,d_{l-1}$ (predizione), $d_l=\tilde d_l+q_l$ (correzione $q_l$ trovata con la ricerca locale).

```mermaid
graph TD
  L1["Livello 1 (risoluzione minima)<br/>ricerca → d₁"] --> L2["Livello 2<br/>d̃₂ = 2d₁, ricerca locale → q₂<br/>d₂ = d̃₂ + q₂"]
  L2 --> L3["Livello 3 (piena risoluzione)<br/>d̃₃ = 2d₂, ricerca locale → q₃<br/>d₃ = d̃₃ + q₃"]
```

> [!example] Esempio ([[06-video-1.pdf#page=49|slide 49]])
> - Livello 1: $d_1=(3,3)$
> - Livello 2: $\tilde d_2=2d_1=(6,6)$, $q_2=(1,-1)$ → $d_2=(7,5)$
> - Livello 3: $\tilde d_3=2d_2=(14,10)$, $q_3=(-1,1)$ → $d_3=(13,11)$

**Sequenza di test** ([[06-video-1.pdf#page=50|slide 50]]): 3 livelli, blocchi $16\times16$, raggio di ricerca 4. Il campo di moto è **molto più regolare** che con i metodi precedenti: a bassa risoluzione il problema è **meno mal condizionato**, quindi la stima grossolana è affidabile.

## Confronto dei metodi di ricerca

| | Esaustiva | Three-step | 2D-log | Gerarchica |
|---|---|---|---|---|
| Ipotesi | nessuna | località | località | auto-consistenza fra scale + località |
| Ottimo | **globale** | locale | locale | locale (ma robusto) |
| Posizioni (es. $\pm7$) | 225 | 25 (fisse) | variabili (~21) | piccole finestre a ogni livello |
| Campo di moto | rumoroso su aree uniformi | meno regolare | meno regolare | **molto più regolare** (slide 50) |
| Costo | altissimo | basso | basso | basso |

## Autoverifica
> [!question]- Su quale principio si basano i metodi veloci? Che prezzo si paga?
> Località: buoni match stanno vicino a match ragionevoli. Si ispezionano poche posizioni seguendo la discesa dell'errore, ma si ottiene un minimo locale (sub-ottimo).

> [!question]- Descrivi la three-step search e calcola lo speed-up.
> Passo 4 (9 posizioni), passo 2 (+8), passo 1 sugli 8-connessi (+8): 25 match contro $(2\cdot7+1)^2=225$ dell'esaustiva, speed-up 9.

> [!question]- Differenze fra 2D-log e three-step?
> Il 2D-log valuta centro + 4 vicini (N, S, W, E); dimezza il passo solo se il migliore è il centro, altrimenti sposta il centro. Il numero di passi non è fisso (stimato statisticamente) e in media va meglio del three-step. Serve un controllo dei bordi.

> [!question]- Come funziona la ricerca gerarchica? Perché dà campi più regolari?
> Piramide (LPF + sottocampionamento); si stima a bassa risoluzione, si raddoppiano i vettori al livello successivo e si raffina con una ricerca locale: $d_l=2d_{l-1}+q_l$. A bassa risoluzione il problema è meno mal condizionato, quindi la stima iniziale è affidabile.

> [!question]- Calcola il MV finale: $d_1=(3,3)$, $q_2=(1,-1)$, $q_3=(-1,1)$.
> $d_2=(6,6)+(1,-1)=(7,5)$; $d_3=(14,10)+(-1,1)=(13,11)$.
