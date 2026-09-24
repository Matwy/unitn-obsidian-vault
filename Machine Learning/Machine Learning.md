---
date: 2026/09/10
tags:
Materia: "[[Machine Learning/Machine Learning]]"
---
# Machine Learning
## Esame
- **Orale**
### Modulo 1
- modulo uno parte uno 7.5 punti
- modulo uno parte due 7.5 punti
### Modulo 2
- modulo due con ricci 15 punti

## Slide
### Modulo 1
- [[Machine Learning I - Part 1.pdf]]
- [[Machine Learning I - Part 2.pdf]]
- [[Machine Learning-Chapter-1.pdf]]
- [[Machine Learning-Chapter-2.pdf]] → appunti: [[00 Indice Chapter 2]]
- [[Machine Learning-Chapter-3.pdf]] → appunti: [[00 Indice Chapter 3]]
- [[Machine Learning-Chapter-4.pdf]]
- [[DeepLearning.pdf]]
### Modulo 2
- https://disi.unitn.it/~passerini/teaching/2026-2027/MachineLearning_AIS/index.html


## Mono Multidimensional Signals
- **Signal**: a varying quantity that carries information  about a physical process

- **Monodimensional** **signal**: function $f(\xi)$ representing the information evolution with respect to a variable $\xi$ which translates a **physical reality** such as time, frequency...  

- **Multidimensional signal** : information evolution simultaneously related to multiple correlated or uncorrelated pysical realities => $g(\xi, \gamma, \delta, \dots)$ 

## Signal Acquisition

- the sampling frequency sould be high if the maximum frequency of the signal is high
![[Pasted image 20260910104610.png]]


## Learning

- **machine learning**
- **supervised learning**
- **unsupervised learning**
- **semi-supervised learning**
- **active learning**
- **reinforcement learning**



# Lezione 3
## Statistical Estimation Theory
### Introduction
- In the estimation theory, stochastic signals can be subdivided into three categories
#### Noisy deterministic signals
- The information source is **completely know**. The noise interference intervenes during the transimission and/or the acquisition phases.

#### Noisy parametric signals
- The information source is only **partially known**. The observations allow estimating the random parameters controlling the signal.

#### Noisy random signals
- The signal is **completely unknown**. In this case, the estimation should rely completely on the available observations.

### PDF Estimation
- We have a vector $x=(x_1,...,x_n)$ of $n$ features with **unknown pdf $p(x)$**
- Let $X=\{x_{1}, ..., x_{N}\}$  be a finite set of $N$ **independent and identically distributed** (**iid**) samples drawn from the considered pdf.

- We can see density as $density=\frac{mass}{volume}$ 
#### KNN
- This method fix mass and compute volume

#### Parzen Windows
- This method fix volume and compute mass

#### Orthogonal Function Approximation
- Try to Approximate the function using harmonies, like Fourier series



### Parametric Estimation
- **Likelihood function**
$$
p(x_{1}, ..., x_{N}) = p(X|\theta)
$$

QUI è STATA FATTA MOLTA ALTRA ROBA MA NON HO SEGUITO BENE FINO ALLA SLIDE 18 TIPO


# Lezione 4
## Maximum likelihood Estimation

![[Pasted image 20260917094605.png|491]]

## Statistical Model Selection
- In the selection of a statistical model for $p(x)$, three main aspects should be considered
	- The **intrinsic statistical nature** of the physical phenomenon under analysis
	- The **noise** introduced during the signal trasmission and acquisition phases by the propagation medium and the sensor, respectively.
	- The **pre-processing** and **feature** **extraction** steps adopted before feeding the recognition system
- among the popular statistical models, one can find, gaussian model, generalized gaussian model, gamma model, ...
## Gaussian Model MK Estimation
- aiut
- STEP 1 **COMPUTATION OF THE LIKELIHOOD FUNCTION**
- STEP 2 **MAXIMIZATION STEP**
## Bayesian Estimatioin
- 






















