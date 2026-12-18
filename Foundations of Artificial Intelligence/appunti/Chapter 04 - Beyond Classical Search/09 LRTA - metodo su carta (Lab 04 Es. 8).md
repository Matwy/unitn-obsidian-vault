---
date: 2026/11/02
tags:
  - FAI
  - FAI/chapter04
  - FAI/lab
Materia: "[[Foundations of Artificial Intelligence]]"
---
# 09 – LRTA\* su carta: metodo minimo (Lab 04, Esercizio 8)
Slide: [[04-slides-online-lrta-step-by-step.pdf#page=2|testo esercizio]] · [[04-slides-online-lrta-step-by-step.pdf#page=32|soluzione ufficiale]] · teoria: [[08 Online Search - Online DFS e LRTA]] · [[00 Indice Chapter 04|↑ Indice]]

> [!abstract] Idea
> Il grafo ce l'hai davanti: **non va ricopiato**. Sul foglio servono solo **due cose**:
> 1. **Tabella degli stati** → la "memoria" dell'agente: `h`, `H` corrente, azioni già provate.
> 2. **Una riga per passo** → stime, scelta, aggiornamento e la riga di traccia (che è la **soluzione** da consegnare).
>
> Destinazione e costo di un'azione li leggi sempre dal grafo.

---

## 1. Il foglio

### Tabella degli stati
Si aggiunge una riga **la prima volta** che si visita uno stato.

| stato | h | H | provate |
|---|---|---|---|
| … | h dal grafo | valori successivi, **barrando** i vecchi | frecce delle azioni già eseguite da qui |

- `H` valido = **ultimo non barrato**.
- `provate` è l'unica informazione che il grafo **non** ti dà: va segnata.

### Riga di lavoro (una per passo)

```
n  stato: stime ↑ → ↓ ←  ⇒scelta | s' [H(s')] | aggiornamento H(s) | riga di traccia
```

- Le stime si scrivono **sempre nell'ordine dato** (qui `[up, right, down, left]`), con `·` se l'azione non esiste.

---

## 2. Procedura di un passo

> [!tip] I 5 micro-passi
> 1. **Stime** di ogni azione dello stato corrente `s`:
>    - **provata** → `H(destinazione) + c` (H dalla tabella, c dal grafo);
>    - **non provata** → `h(s)`, cioè la h **originale dello stato in cui sei**.
> 2. **Scegli** il minimo; a parità vince la prima nell'ordine.
> 3. **Muovi** in `s'`. Se è nuovo → riga in tabella con `H = h`. Se è il **goal** → scrivi la riga di traccia e **stop** (nessun aggiornamento).
> 4. **Aggiorna**: nella riga di stime **cambia solo** quella dell'azione scelta → `H(s') + c`. Nuovo `H(s)` = minimo della riga corretta. Scrivilo in tabella; segna l'azione come provata.
> 5. **Traccia**: `freccia⟨s[H(s) nuovo], s'[H(s')]⟩`.

Il trucco del punto 4: le stime si calcolano **una volta sola**; con la mossa cambia solo la stima dell'azione appena fatta.

---

## 3. Dati dell'esercizio 8

Start **(1,0)**, goal **(0,1)**, ordine `[up, right, down, left]`, h = distanza di Manhattan.

Archi (letti dal grafo, qui solo per riferimento):

| stato | h | ↑ | → | ↓ | ← |
|---|---|---|---|---|---|
| (1,0) | 2 | (1,1) c=3 | (2,0) c=1 | · | (0,0) c=2 |
| (1,1) | 1 | (1,2) c=2 | (2,1) c=2 | (1,0) c=3 | (0,1) goal |
| (1,2) | 2 | · | · | (1,1) c=2 | · |
| (2,1) | 2 | (2,2) c=2 | · | · | (1,1) c=2 |
| (2,2) | 3 | · | · | (2,1) c=2 | · |
| (2,0) | 3 | · | · | · | (1,0) c=1 |
| (0,0) | 1 | · | (1,0) c=2 | · | · |

---

## 4. I primi tre passi spiegati

### Inizio
- `(1,0)` è nuovo → in tabella: `(1,0) | h=2 | H=2 | –`.
- Prima riga di traccia: `⟨null[ ], (1,0)[2]⟩`.

### Passo 1: in (1,0)
1. **Stime** (ordine ↑ → ↓ ←). Nessuna azione è ancora provata, quindi tutte valgono `h(1,0) = 2`; ↓ non esiste.
   → `2 2 · 2`
2. **Scelta**: pareggio a 2 tra ↑, →, ← → vince **↑** (prima nell'ordine).
3. **Muovi**: ↑ porta in `(1,1)` (costo 3). È nuovo → tabella: `(1,1) | h=1 | H=1`.
4. **Aggiorna** H(1,0): la stima di ↑ diventa `H(1,1) + 3 = 1 + 3 = 4`. Riga corretta `4 2 · 2` → min = **2** (invariato). Segno ↑ come provata per (1,0).
5. **Traccia**: `↑⟨(1,0)[2], (1,1)[1]⟩`

> [!note] Perché H(1,0) non cambia?
> Le azioni → e ← non sono ancora provate e l'agente le stima ottimisticamente con h(1,0) = 2. Finché esiste un'azione "ottimista" a 2, H(1,0) non può salire sopra 2.

### Passo 2: in (1,1)
1. **Stime**: nessuna azione provata da (1,1) → tutte `h(1,1) = 1`.
   → `1 1 1 1`
   *(Attenzione: ↓ porterebbe in (1,0) che conosciamo già, ma l'azione ↓ **da (1,1)** non è mai stata eseguita → vale comunque h(1,1).)*
2. **Scelta**: pareggio a 1 → vince **↑**.
3. **Muovi**: ↑ porta in `(1,2)` (costo 2). Nuovo → tabella: `(1,2) | h=2 | H=2`.
4. **Aggiorna** H(1,1): ↑ diventa `H(1,2) + 2 = 2 + 2 = 4`. Riga `4 1 1 1` → min = **1** (invariato). Segno ↑ provata per (1,1).
5. **Traccia**: `↑⟨(1,1)[1], (1,2)[2]⟩`

### Passo 3: in (1,2), vicolo cieco
1. **Stime**: l'unica azione è ↓, non provata → `h(1,2) = 2`.
   → `· · 2 ·`
2. **Scelta**: **↓** (unica).
3. **Muovi**: ↓ porta in `(1,1)` (costo 2). **Già visitato** → uso il suo H attuale dalla tabella: `H(1,1) = 1`.
4. **Aggiorna** H(1,2): ↓ diventa `H(1,1) + 2 = 1 + 2 = 3`. Riga `· · 3 ·` → min = **3**. In tabella: `H = 2̶ 3`. **Primo aumento**: l'agente ha "imparato" che da (1,2) il goal è più lontano di quanto stimato.
5. **Traccia**: `↓⟨(1,2)[3], (1,1)[1]⟩` ← nota: si scrive l'H **già aggiornato** di (1,2).

Tabella dopo i primi 3 passi:

| stato | h | H | provate |
|---|---|---|---|
| (1,0) | 2 | 2 | ↑ |
| (1,1) | 1 | 1 | ↑ |
| (1,2) | 2 | ~~2~~ 3 | ↓ |

Al **passo 4** si torna in (1,1) e qui si vede il primo effetto della memoria: ↑ è ora **provata** → stima `H(1,2) + 2 = 3 + 2 = 5`, quindi l'agente evita (1,2) e sceglie → (stima 1).

---

## 5. Svolgimento completo (come appare sul foglio)

Tra parentesi sotto la riga: da dove vengono le stime di azioni **già provate** (H(dest) + c).

```
start                                                                    ⟨null[ ],(1,0)[2]⟩
 1 (1,0): 2 2 · 2  ⇒↑ | (1,1)[1] nuovo | ↑=1+3=4 → min(4,2,2)=2       ↑⟨(1,0)[2],(1,1)[1]⟩
 2 (1,1): 1 1 1 1  ⇒↑ | (1,2)[2] nuovo | ↑=2+2=4 → min(4,1,1,1)=1     ↑⟨(1,1)[1],(1,2)[2]⟩
 3 (1,2): · · 2 ·  ⇒↓ | (1,1)[1]       | ↓=1+2=3 → 3                  ↓⟨(1,2)[3],(1,1)[1]⟩
 4 (1,1): 5 1 1 1  ⇒→ | (2,1)[2] nuovo | →=2+2=4 → min(5,4,1,1)=1     →⟨(1,1)[1],(2,1)[2]⟩
   (↑ = H(1,2)+2 = 3+2)
 5 (2,1): 2 · · 2  ⇒↑ | (2,2)[3] nuovo | ↑=3+2=5 → min(5,2)=2         ↑⟨(2,1)[2],(2,2)[3]⟩
 6 (2,2): · · 3 ·  ⇒↓ | (2,1)[2]       | ↓=2+2=4 → 4                  ↓⟨(2,2)[4],(2,1)[2]⟩
 7 (2,1): 6 · · 2  ⇒← | (1,1)[1]       | ←=1+2=3 → min(6,3)=3         ←⟨(2,1)[3],(1,1)[1]⟩
   (↑ = H(2,2)+2 = 4+2)
 8 (1,1): 5 5 1 1  ⇒↓ | (1,0)[2]       | ↓=2+3=5 → min(5,5,5,1)=1     ↓⟨(1,1)[1],(1,0)[2]⟩
   (↑ = 3+2,  → = H(2,1)+2 = 3+2)
 9 (1,0): 4 2 · 2  ⇒→ | (2,0)[3] nuovo | →=3+1=4 → min(4,4,2)=2       →⟨(1,0)[2],(2,0)[3]⟩
   (↑ = H(1,1)+3 = 1+3)
10 (2,0): · · · 3  ⇒← | (1,0)[2]       | ←=2+1=3 → 3                  ←⟨(2,0)[3],(1,0)[2]⟩
11 (1,0): 4 4 · 2  ⇒← | (0,0)[1] nuovo | ←=1+2=3 → min(4,4,3)=3       ←⟨(1,0)[3],(0,0)[1]⟩
   (→ = H(2,0)+1 = 3+1)
12 (0,0): · 1 · ·  ⇒→ | (1,0)[3]       | →=3+2=5 → 5                  →⟨(0,0)[5],(1,0)[3]⟩
13 (1,0): 4 4 · 7  ⇒↑ | (1,1)[1]       | ↑=1+3=4 → min(4,4,7)=4       ↑⟨(1,0)[4],(1,1)[1]⟩
   (← = H(0,0)+2 = 5+2)
14 (1,1): 5 5 7 1  ⇒← | (0,1) GOAL → stop, nessun aggiornamento     ←⟨(1,1)[1],(0,1)[0]⟩
   (↓ = H(1,0)+3 = 4+3)
```

### Tabella finale

| stato | h | H | provate |
|---|---|---|---|
| (1,0) | 2 | ~~2~~ ~~3~~ 4 | ↑ → ← |
| (1,1) | 1 | 1 | ↑ → ↓ |
| (1,2) | 2 | ~~2~~ 3 | ↓ |
| (2,1) | 2 | ~~2~~ 3 | ↑ ← |
| (2,2) | 3 | ~~3~~ 4 | ↓ |
| (2,0) | 3 | 3 | ← |
| (0,0) | 1 | ~~1~~ 5 | → |

### Soluzione da consegnare
La **traccia completa** (colonna di destra), più gli stati visitati:

(1,0) → (1,1) → (1,2) → (1,1) → (2,1) → (2,2) → (2,1) → (1,1) → (1,0) → (2,0) → (1,0) → (0,0) → (1,0) → (1,1) → (0,1) (14 mosse)

---

## 6. Trappole

> [!warning] Errori tipici
> - **Azione non provata** → `h(s)` dello stato **corrente**, non h della destinazione e non H(s). Vale anche se la destinazione la conosci già (passo 2: ↓ verso (1,0)).
> - **Azione provata** → H **attuale** della destinazione (ultimo non barrato), non h.
> - **Traccia**: H(s) è quello **dopo** l'aggiornamento; H(s') è quello corrente (h se nuovo).
> - **Goal**: nessun aggiornamento, si scrive solo l'ultima riga.
> - **Pareggi**: rispettare l'ordine dato dal testo (può cambiare tra esercizi).

> [!tip] Dove si può risparmiare
> Se lo stato ha ancora azioni **non provate** e nessuna stima più bassa di h(s), H(s) resta uguale (passi 1, 2, 4, 5, 9): il min si fa a occhio.
> Scrivere il min **per esteso** solo quando le azioni ancora non provate sono finite o nei vicoli ciechi: è lì che H cresce (passi 3, 6, 7, 11, 12, 13).
