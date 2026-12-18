---
date: 2026/09/23
tags:
  - ML/modulo1
  - ML/chapter3
  - ripasso
Materia: "[[Machine Learning/Machine Learning]]"
---
# 99 – Formulario e domande d'esame (Chapter 3)
[[00 Indice Chapter 3|↑ Indice]]

## Formulario

### Hughes effect
| | Formula |
|---|---|
| Volume ipersfera | $V_s(r)=\dfrac{2r^n}{n}\dfrac{\pi^{n/2}}{\Gamma(n/2)}$ |
| Volume ipercubo $[-r,r]^n$ | $V_c(r)=(2r)^n$ |
| Frazione | $f_n=\dfrac{1}{n\,2^{n-1}}\dfrac{\pi^{n/2}}{\Gamma(n/2)}\to0$ per $n\to\infty$ |
| Parametri di una Gaussiana in $n$-D | $n$ medie + $\frac{n(n+1)}2$ covarianze |

### Feature selection
|  | Formula |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Problema | $F^*=\arg\max_{F'\subset F,\;\operatorname{card}(F')=m}J(F')$ |
| Likelihood ratio | $L_{ij}(\mathbf{x})=\dfrac{p(\mathbf{x}\mid\omega_i)}{p(\mathbf{x}\mid\omega_j)}$ |
| Divergenza | $D_{ij}=E_i\{\ln L_{ij}\}+E_j\{\ln L_{ji}\}=\displaystyle\int(p_i-p_j)\ln\frac{p_i}{p_j}\,d\mathbf{x}$ |
| Divergenza Gaussiana | $\frac12\operatorname{Tr}\{(\Sigma_i-\Sigma_j)(\Sigma_j^{-1}-\Sigma_i^{-1})\}+\frac12\operatorname{Tr}\{(\Sigma_i^{-1}+\Sigma_j^{-1})(\mathbf{m}_i-\mathbf{m}_j)(\mathbf{m}_i-\mathbf{m}_j)^t\}$ |
| Proprietà ($D$ e $B$) | $=0$ sse $\omega_i=\omega_j$; simmetrica; monotona in $k$; additiva se feature indipendenti; **non satura** |
| Multiclasse | $D_{ave}=\sum_i\sum_{j>i}P(\omega_i)P(\omega_j)D_{ij}$; $D_{\min}=\min_{i<j}D_{ij}$ |
| Errore di Bayes | $P_e=\int\min[P_ip(\mathbf{x}\mid\omega_i),P_jp(\mathbf{x}\mid\omega_j)]\,d\mathbf{x}$ |
| Chernoff bound | $\varepsilon_u=P_i^sP_j^{1-s}\int p_i^sp_j^{1-s}\,d\mathbf{x}=P_i^sP_j^{1-s}e^{-\mu_{ij}(s)}$, da $\min[a,b]\le a^sb^{1-s}$ |
| Chernoff Gaussiana | $\mu_{ij}(s)=\frac{s(1-s)}2(\mathbf{m}_i-\mathbf{m}_j)^t[s\Sigma_i+(1-s)\Sigma_j]^{-1}(\mathbf{m}_i-\mathbf{m}_j)+\frac12\ln\dfrac{\lvert s\Sigma_i+(1-s)\Sigma_j\rvert}{\lvert\Sigma_i\rvert^s\lvert\Sigma_j\rvert^{1-s}}$ |
| Bhattacharyya bound | $\varepsilon_u=\sqrt{P_iP_j}\int\sqrt{p_ip_j}\,d\mathbf{x}=\sqrt{P_iP_j}\,e^{-B_{ij}}$ |
| Bhattacharyya Gaussiana | $B_{ij}=\mu_{ij}(\tfrac12)=\frac18(\mathbf{m}_i-\mathbf{m}_j)^t\left[\frac{\Sigma_i+\Sigma_j}2\right]^{-1}(\mathbf{m}_i-\mathbf{m}_j)+\frac12\ln\dfrac{\left\lvert\frac{\Sigma_i+\Sigma_j}2\right\rvert}{\lvert\Sigma_i\rvert^{1/2}\lvert\Sigma_j\rvert^{1/2}}$ |
| Jeffries-Matusita | $JM_{ij}=\left\{\int[\sqrt{p_i}-\sqrt{p_j}]^2d\mathbf{x}\right\}^{1/2}=\sqrt{2(1-e^{-B_{ij}})}\in[0,\sqrt2]$ **satura** |
| Ricerca esaustiva | $\binom nm=\dfrac{n!}{m!(n-m)!}$ sottoinsiemi |
| SFS / SBS | bottom-up (aggiungi) / top-down (togli); subottime per **nesting effect**; SFS se $m\ll n$, SBS se $m\approx n$ |

### Feature extraction
| | Formula |
|---|---|
| Trasformazione lineare | $\mathbf{y}=\Phi^t\mathbf{x}\in\mathbb{R}^m$, $\Phi$ $n\times m$ |
| PCA – criterio | $J_m=\sum_{i=1}^N\left\lVert\sum_{k=1}^my_{ik}\phi_k-\mathbf{x}_i\right\rVert^2$ |
| PCA – scatter matrix | $S=\sum_{i=1}^N(\mathbf{x}_i-\mathbf{m})(\mathbf{x}_i-\mathbf{m})^t$ |
| PCA – soluzione | $\phi_1,\dots,\phi_m$ = autovettori di $S$ con autovalori maggiori; $J_m=\sum_{k>m}\lambda_k$ |
| LDA – criterio di Fisher | $J(\mathbf{w})=\dfrac{(\tilde m_1-\tilde m_2)^2}{\tilde s_1^2+\tilde s_2^2}=\dfrac{\mathbf{w}^tS_B\mathbf{w}}{\mathbf{w}^tS_W\mathbf{w}}$ |
| LDA – scatter | $S_i=\sum_{X_i}(\mathbf{x}-\mathbf{m}_i)(\mathbf{x}-\mathbf{m}_i)^t$, $S_W=S_1+S_2$, $S_B=(\mathbf{m}_1-\mathbf{m}_2)(\mathbf{m}_1-\mathbf{m}_2)^t$ |
| LDA – soluzione 2 classi | $\mathbf{w}=S_W^{-1}(\mathbf{m}_1-\mathbf{m}_2)$ |
| LDA – $C$ classi | $S_W=\sum_iS_i$; $S_B=\sum_i\#(X_i)(\mathbf{m}_i-\mathbf{m})(\mathbf{m}_i-\mathbf{m})^t$; $J(W)=\dfrac{\lvert W^tS_BW\rvert}{\lvert W^tS_WW\rvert}$ |
| LDA – soluzione $C$ classi | colonne di $W$ = autovettori di $S_W^{-1}S_B$; al più $C-1$ (rango di $S_B$) |

## Possibili domande orali
Prova a rispondere ad alta voce, poi controlla nel file indicato.

1. Cos'è l'Hughes effect? Perché avviene? Cosa cambia con $N$? → [[01 Introduzione e Hughes Effect]]
2. Spiega con l'ipersfera nell'ipercubo perché gli spazi ad alta dimensione sono "vuoti". → [[01 Introduzione e Hughes Effect]]
3. Obiettivi della feature reduction; selection vs extraction. → [[01 Introduzione e Hughes Effect]], [[05 Feature Extraction]]
4. Formula il problema della feature selection; quali sono i due ingredienti? → [[02 Feature Selection e Divergenza]]
5. Definisci la divergenza (dal likelihood ratio) e dai la forma Gaussiana. → [[02 Feature Selection e Divergenza]]
6. Proprietà della divergenza; qual è il suo difetto? → [[02 Feature Selection e Divergenza]]
7. Come si estende una misura binaria al caso multiclasse? → [[02 Feature Selection e Divergenza]]
8. Errore di Bayes, Chernoff bound, distanza di Chernoff. → [[03 Bhattacharyya e Jeffries-Matusita]]
9. Distanza di Bhattacharyya: definizione, forma Gaussiana, legame con l'errore. → [[03 Bhattacharyya e Jeffries-Matusita]]
10. Distanza di Jeffries-Matusita: perché e come satura. → [[03 Bhattacharyya e Jeffries-Matusita]]
11. Perché la ricerca esaustiva è impraticabile? Esempi numerici. → [[04 Strategie di ricerca - SFS e SBS]]
12. SFS e SBS: descrizione, esempio, nesting effect, quale scegliere. → [[04 Strategie di ricerca - SFS e SBS]]
13. Perché la feature extraction può perdere meno informazione? Esempio delle coordinate polari. → [[05 Feature Extraction]]
14. Forma generale della feature extraction lineare; vantaggi. → [[05 Feature Extraction]]
15. PCA: criterio, soluzione, componenti principali, interpretazione degli autovalori. → [[06 PCA - Principal Component Analysis]]
16. Ripercorri l'esempio numerico della PCA (6 punti in 3-D). → [[06 PCA - Principal Component Analysis]]
17. LDA: criterio di Fisher, scatter matrices, $\mathbf{w}$ ottimo. → [[07 LDA - Linear Discriminant Analysis]]
18. LDA multiclasse: $S_W$, $S_B$, criterio con i determinanti, perché al più $C-1$ direzioni. → [[07 LDA - Linear Discriminant Analysis]]
19. PCA vs LDA: differenze e un esempio in cui PCA fallisce. → [[08 PCA vs LDA]]
20. Che legame c'è tra Hughes effect e l'invertibilità di $S_W$? → [[07 LDA - Linear Discriminant Analysis]], [[08 PCA vs LDA]]
