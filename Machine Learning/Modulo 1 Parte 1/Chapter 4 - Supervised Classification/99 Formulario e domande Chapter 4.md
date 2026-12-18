---
date: 2026/09/28
tags:
  - ML/modulo1
  - ML/chapter4
  - ripasso
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame (Chapter 4)
[[00 Indice Chapter 4|↑ Indice]]

## Formulario

### Classificatori semplici
| | Formula |
|---|---|
| MDM | $\mathbf{x}\in\omega_j\iff\lVert\mathbf{x}-\mathbf{m}_j\rVert\le\lVert\mathbf{x}-\mathbf{m}_i\rVert\ \forall i$; equivalente a $g_i=\mathbf{m}_i^t\mathbf{x}-\frac12\mathbf{m}_i^t\mathbf{m}_i$ (lineare) |
| Box | $\Re_i=\{\mathbf{x}:\lvert x_k-m_{ik}\rvert\le\alpha\,\sigma_{ik}\ \forall k\}$ (pdf uniforme, lati ∝ deviazione standard) |

### Decisione Bayesiana
| | Formula |
|---|---|
| MAP | $\mathbf{x}\in\omega_j\iff P(\omega_j)p(\mathbf{x}\mid\omega_j)\ge P(\omega_i)p(\mathbf{x}\mid\omega_i)\ \forall i$ |
| ML | $\mathbf{x}\in\omega_j\iff p(\mathbf{x}\mid\omega_j)\ge p(\mathbf{x}\mid\omega_i)\ \forall i$ (= MAP con priori uguali) |
| Probabilità d'errore | $P_e=\sum_iP(\mathbf{x}\notin\Re_i\mid\omega_i)P(\omega_i)=1-\sum_i\int_{\Re_i}P(\omega_i)p(\mathbf{x}\mid\omega_i)d\mathbf{x}$ |
| Matrice dei costi | $\Lambda$ $R\times C$, $\lambda_{ij}=\lambda(\alpha_i\mid\omega_j)\ge0$ (riga = azione, colonna = classe vera) |
| Rischio condizionato | $R(\alpha_i\mid\mathbf{x})=\sum_{j=1}^C\lambda(\alpha_i\mid\omega_j)P(\omega_j\mid\mathbf{x})$ |
| Regola di Bayes | $\alpha^*=\arg\min_iR(\alpha_i\mid\mathbf{x})$ |
| Rischio di Bayes | $R^*=\int R(\alpha^*\mid\mathbf{x})p(\mathbf{x})d\mathbf{x}$ (minimo ottenibile) |
| 2 classi, rischio minimo | $\alpha_1\iff\dfrac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\dfrac{P(\omega_2)}{P(\omega_1)}\cdot\dfrac{\lambda_{12}-\lambda_{22}}{\lambda_{21}-\lambda_{11}}$ ($\lambda_{21}>\lambda_{11}$) |
| 2 classi, MAP | $\alpha_1\iff\dfrac{p(\mathbf{x}\mid\omega_1)}{p(\mathbf{x}\mid\omega_2)}\ge\dfrac{P(\omega_2)}{P(\omega_1)}$ (rischio min. con $\lambda_{12}=\lambda_{21}$, diagonale 0) |
| Costo 0-1 | $R(\alpha_i\mid\mathbf{x})=1-P(\omega_i\mid\mathbf{x})$ → MAP |

### Funzioni discriminanti
| | Formula |
|---|---|
| Regola | $\mathbf{x}\in\omega_i\iff g_i(\mathbf{x})>g_j(\mathbf{x})\ \forall j\ne i$; invariante per $f$ monotona crescente |
| Rischio / errore | $g_i=-R(\alpha_i\mid\mathbf{x})$ / $g_i=P(\omega_i\mid\mathbf{x})$ |
| Gaussiane | $g_i=-\frac12(\mathbf{x}-\mathbf{m}_i)^t\Sigma_i^{-1}(\mathbf{x}-\mathbf{m}_i)-\frac n2\ln2\pi-\frac12\ln\lvert\Sigma_i\rvert+\ln P(\omega_i)$ |
| Caso 1 $\Sigma_i=\sigma^2I$ | $\mathbf{w}_i=\frac{\mathbf{m}_i}{\sigma^2}$, $w_{i0}=-\frac{\mathbf{m}_i^t\mathbf{m}_i}{2\sigma^2}+\ln P(\omega_i)$ |
| Caso 1 frontiera | $\mathbf{w}^t(\mathbf{x}-\mathbf{x}_0)=0$, $\mathbf{w}=\mathbf{m}_i-\mathbf{m}_j$, $\mathbf{x}_0=\frac12(\mathbf{m}_i+\mathbf{m}_j)-\frac{\sigma^2}{\lVert\mathbf{m}_i-\mathbf{m}_j\rVert^2}\ln\frac{P(\omega_i)}{P(\omega_j)}(\mathbf{m}_i-\mathbf{m}_j)$ |
| Caso 2 $\Sigma_i=\Sigma$ | $\mathbf{w}_i=\Sigma^{-1}\mathbf{m}_i$, $w_{i0}=-\frac12\mathbf{m}_i^t\Sigma^{-1}\mathbf{m}_i+\ln P(\omega_i)$ |
| Caso 2 frontiera | $\mathbf{w}=\Sigma^{-1}(\mathbf{m}_i-\mathbf{m}_j)$, $\mathbf{x}_0=\frac12(\mathbf{m}_i+\mathbf{m}_j)-\frac{\ln[P(\omega_i)/P(\omega_j)]}{(\mathbf{m}_i-\mathbf{m}_j)^t\Sigma^{-1}(\mathbf{m}_i-\mathbf{m}_j)}(\mathbf{m}_i-\mathbf{m}_j)$ |
| Caso 3 $\Sigma_i$ arbitrarie | $g_i=\mathbf{x}^t\mathbf{W}_i\mathbf{x}+\mathbf{w}_i^t\mathbf{x}+w_{i0}$, $\mathbf{W}_i=-\frac12\Sigma_i^{-1}$, $\mathbf{w}_i=\Sigma_i^{-1}\mathbf{m}_i$, $w_{i0}=-\frac12\mathbf{m}_i^t\Sigma_i^{-1}\mathbf{m}_i-\frac12\ln\lvert\Sigma_i\rvert+\ln P(\omega_i)$ → iperquadriche |

### Decision Trees
| | Formula |
|---|---|
| Entropia | $i(N)=-\sum_jP(\omega_j)\log_2P(\omega_j)$ |
| Varianza | $i(N)=P(\omega_1)P(\omega_2)$ |
| Gini | $i(N)=\sum_{i\ne j}P(\omega_i)P(\omega_j)=1-\sum_jP^2(\omega_j)$ |
| Misclassificazione | $i(N)=1-\max_jP(\omega_j)$ |
| Riduzione di impurità | $\Delta i(N)=i(N)-P_L\,i(N_L)-(1-P_L)\,i(N_R)$, massimizzata (greedy, locale) |
| Stop | cross-validation, soglia su $\Delta i$, complessità–accuratezza, test d'ipotesi |
| Pruning | cresco tutto, fondo coppie di foglie sorelle se l'impurità cresce poco |
| Foglie | classe maggioritaria |

### Valutazione
| | Formula |
|---|---|
| Rischio atteso | $R(\alpha)=\int L(y,f(\mathbf{x},\alpha))\,p(\mathbf{x},y)\,d\mathbf{x}\,dy$, es. $L=\frac12\lvert y-f(\mathbf{x},\alpha)\rvert$ |
| Rischio empirico | $R_{emp}(\alpha)=\frac1N\sum_{i=1}^NL(y_i,f(\mathbf{x}_i,\alpha))$ |
| Errore di generalizzazione | = errore di approssimazione + errore di stima |
| Probabilità binarie | $P_D+P_M=1$, $P_C+P_F=1$; TPR + FNR = 1, TNR + FPR = 1 |
| Accuracy | $\frac{TN+TP}{TN+TP+FN+FP}$ |
| Precision / Recall | $\frac{TP}{TP+FP}$ / $\frac{TP}{TP+FN}$ |
| Specificity | $\frac{TN}{TN+FP}$ |
| $F_\beta$ / $F_1$ | $\frac{(1+\beta^2)PR}{\beta^2P+R}$ / $\frac{2PR}{P+R}$ |
| ROC | TPR vs FPR al variare della soglia; dipende solo da $p(\mathbf{x}\mid H_0)$, $p(\mathbf{x}\mid H_1)$; AUC |
| ROC Gaussiana | $H_0\sim\mathcal N(0,\sigma^2)$, $H_1\sim\mathcal N(m,\sigma^2)$, parametro $h=m/\sigma$ ($AUC=\Phi(h/\sqrt2)$) |
| Multiclasse | $OA=\frac{\sum_iN_{ii}}{\sum_{ij}N_{ij}}$, $\text{Acc}(\omega_i)=\frac{N_{ii}}{\sum_jN_{ij}}$, $AA=\frac1C\sum_i\text{Acc}(\omega_i)$ |
| T-test | $\bar\Delta=\frac1k\sum\Delta_i$, $\mathrm{Var}(\Delta)=\frac1{k-1}\sum(\Delta_i-\bar\Delta)^2$, $T=\frac{\bar\Delta}{\sqrt{\mathrm{Var}(\Delta)/k}}$, $df=k-1$, rifiuto se $\lvert T\rvert>T_c$ |
| McNemar | $Z^2=\frac{(N_{10}-N_{01})^2}{N_{10}+N_{01}}\sim\chi^2_1$, rifiuto se $Z^2>3.84$ (95%) |

## Possibili domande orali
Prova a rispondere ad alta voce, poi controlla nel file indicato.

1. Da cosa dipende il progetto di un classificatore supervisionato? Tassonomia degli approcci. → [[01 Introduzione, MDM e Box classifier]]
2. MDM: ipotesi, regola, forma delle frontiere. Perché sono lineari? → [[01 Introduzione, MDM e Box classifier]]
3. Box classifier: cosa aggiunge a MDM e che limiti ha. → [[01 Introduzione, MDM e Box classifier]]
4. Mappa dei criteri di decisione Bayesiani: parametrizzazione completa vs incompleta. → [[02 Classificazione Bayesiana - MAP e ML]]
5. Criterio MAP: ipotesi, obiettivo, regola; dimostra che minimizza la probabilità d'errore. → [[02 Classificazione Bayesiana - MAP e ML]]
6. Criterio ML e relazione con MAP; commenta l'esempio delle slide 14–15. → [[02 Classificazione Bayesiana - MAP e ML]]
7. Perché servono i costi? Matrice dei costi, esempio dell'incendio. → [[03 Teoria del rischio minimo]]
8. Rischio condizionato, regola di Bayes, rischio di Bayes. → [[03 Teoria del rischio minimo]]
9. Ricava la regola a 2 classi come likelihood ratio test; quando si riduce a MAP e ML? → [[03 Teoria del rischio minimo]]
10. Funzioni discriminanti: definizione, versioni per rischio ed errore, invarianza per trasformazioni monotone. → [[04 Funzioni discriminanti Gaussiane]]
11. Discriminante per classi Gaussiane: scrivilo e commenta i termini. → [[04 Funzioni discriminanti Gaussiane]]
12. Caso 1 ($\sigma^2I$): $\mathbf{w}_i$, $w_{i0}$, frontiera, effetto delle priori, legame con MDM. → [[04 Funzioni discriminanti Gaussiane]]
13. Caso 2 ($\Sigma$ comune): cosa cambia rispetto al caso 1, legame con Mahalanobis e LDA. → [[04 Funzioni discriminanti Gaussiane]]
14. Caso 3 (arbitrarie): discriminante quadratico, forme delle frontiere, regioni sconnesse. → [[04 Funzioni discriminanti Gaussiane]]
15. Svolgi l'esempio numerico delle slide 41–42. → [[04 Funzioni discriminanti Gaussiane]]
16. Dati nominali e Decision Trees: struttura, proprietà. → [[05 Decision Trees e impurità]]
17. CART: le cinque questioni. Misure di impurità e loro proprietà. → [[05 Decision Trees e impurità]]
18. Come si sceglie lo split? È ottimo? Cos'è il twoing criterion? → [[05 Decision Trees e impurità]]
19. Quando fermarsi? Stopped splitting vs pruning. Etichette delle foglie. → [[06 CART - stop, pruning ed esempi]]
20. Commenta l'esempio CART e l'instabilità (slide 58–59). Decision Trees multivariati, ID3, C4.5, random forest. → [[06 CART - stop, pruning ed esempi]]
21. Errore di generalizzazione: approssimazione vs stima. Rischio atteso vs empirico. → [[07 Errore di generalizzazione e cross-validation]]
22. Procedure di valutazione: hold-out, k-fold, Monte-Carlo, leave-one-out, nested. → [[07 Errore di generalizzazione e cross-validation]]
23. $P_D$, $P_F$, $P_M$, $P_C$ e confusion matrix binaria; precision, recall, specificity, $F_1$. → [[08 Metriche - confusion matrix e ROC]]
24. Curva ROC: definizione, da cosa dipende, caso Gaussiano, AUC. → [[08 Metriche - confusion matrix e ROC]]
25. Confusion matrix multiclasse: OA, accuratezza per classe, AA. → [[08 Metriche - confusion matrix e ROC]]
26. T-test per confrontare classificatori: ipotesi, statistica, decisione. → [[09 Confronto tra classificatori - T-test e McNemar]]
27. Test di McNemar: tabella di contingenza, statistica, soglia. Differenze col T-test. → [[09 Confronto tra classificatori - T-test e McNemar]]
