---
date: 2026/12/15
tags:
  - SIV/progetto
Materia: "[[Signal Image and Video/Signal Image and Video]]"
---
# Discorso di presentazione (~2 minuti)

← [[00 Indice Progetto]]

> [!note] Numeri usati
> Vengono dal [[99 Test di fattibilità - risultati]]. Se cambiano nel progetto finale, aggiornali anche qui.

## English version – v3 (short)

**[The problem]**
Our project looks for planets around other stars using only signal processing.

We can't see a distant planet because it's too small, and its star outshines it completely. Among the indirect methods to find it, we use the **transit method**: if the planet's orbit is lined up with us, every time it passes in front of the star the light we receive drops for a few hours. Then the dip comes back, always with the same rhythm.

**[The data]**
We use public data from NASA's Kepler space telescope, which for four years measured the brightness of about 150,000 stars, once every half hour. For each star this gives us a one-dimensional signal: the **light curve**.

**[Step 1]**
First, we clean the signal. The star and the instrument change the brightness slowly, over days, while a transit lasts only a few hours. So we remove the slow part with a **high-pass filter**, choosing one that doesn't erase the transit too.

**[Step 2]**
Second, we look for the rhythm, the orbital period. The Fourier transform works poorly here, because a transit is not a sine wave but a very short repeating box. So we use **BLS, Box Least Squares**: it tries thousands of periods and finds the one where a box fits the dips best.

**[Step 3]**
Third, we stack all the transits on top of each other. The noise averages out, the dip clearly emerges, and we can measure the period, the depth and the duration.

**[The result]**
On the star Kepler-10, without giving the system any hint, we recover both of its planets, with periods that match the NASA catalogue. And we can even find an Earth-sized planet, with a dip of just 48 parts per million.

**[Closing]**
Now let us show you how it works: you pick a star, and together we'll see if it hides a planet.

---

## English version – v2 (expanded, ~3 min)

**[The problem]**
Our project looks for planets around other stars using only signal processing.

We can't see a distant planet because it's too small, and its star outshines it completely. So astronomers use indirect methods: they watch the star and look for the effect the planet has on it. There are several of these methods, for example measuring the wobble of the star, or gravitational lensing. We use the one that is most natural from a signal processing point of view: **the transit method**.

If the planet's orbit is lined up with us, every time it passes in front of the star it covers a tiny part of it, and the light we receive drops for a few hours. Then the planet completes its orbit, and the dip comes back, always with the same rhythm.

**[The data]**
We use data from NASA's Kepler space telescope, which for four years measured the brightness of about 150,000 stars, once every half hour.

Kepler doesn't take pictures of planets. For each star it adds up the light of a few pixels and gets a single number: how bright the star is at that moment. Put all these numbers in a row and you get a **light curve**, a one-dimensional signal of about 65,000 samples per star.

This signal is not perfect: it has gaps when the telescope sends data back to Earth, and every three months it jumps, because the telescope rotates and the star falls on a different sensor. All the data are public, and we download them directly from the NASA archive.

**[Step 1 – cleaning the signal]**
First, we clean the signal. The light curve contains much more than the planet: the star itself changes brightness slowly, because of spots on its surface, the instrument drifts, and some samples are simply wrong, hit by cosmic rays.

The key observation is that these effects are **slow**, they last days, while a transit is **fast**, it lasts a few hours. So they live at different frequencies, and we can separate them with a **high-pass filter**: we estimate the slow trend with a sliding window and divide it out.

The tricky part is the window length. If it's too short, the filter thinks the transit is part of the trend and erases it. If it's too long, the slow variations stay. We compared several filters: moving average, moving median, Savitzky–Golay and a filter in the Fourier domain. The robust ones, based on the median, work best: some of the others removed up to half of the transit depth.

**[Step 2 – finding the rhythm]**
Second, we look for the rhythm, that is the orbital period of the planet. There is more than one way to do this.

The classic tool is the **Fourier transform**, which looks for sine waves. But a transit is not a sine wave: it's a very short box that repeats, maybe for a few hours every month. Its energy is spread over many harmonics, and the Fourier spectrum gets confused. In our tests, for one of the planets of Kepler-10, the Fourier-based method ranked the true period only forty-fourth.

So we use **BLS, Box Least Squares**. The idea is simple: for each trial period, we fold the light curve, slide a box along it and measure how much darker the star is inside the box than outside. The period where the box fits best is our planet. In signal processing terms, it's very close to a **matched filter** with a box-shaped template. On the same planet, BLS ranked the true period first.

**[Step 3 – stacking]**
Third, we stack all the transits on top of each other. The noise averages out, the dip clearly emerges, and we can measure the period, the depth and the duration.

**[The result]**
On the star Kepler-10, without giving the system any hint, we recover both of its planets, with periods that match the NASA catalogue. And we can even find an Earth-sized planet, with a dip of just 48 parts per million.

**[Closing]**
Now let us show you how it works: you pick a star, and together we'll see if it hides a planet.

---

## English version – v1

**[The problem]**
Our project looks for planets around other stars using only signal processing.

A distant planet can't be photographed: it's too small, and its star outshines it completely. But if its orbit is lined up with us, every time it passes in front of the star it covers a tiny part of it, and the light we receive drops for a few hours. Then the planet completes its orbit, and the dip comes back, always with the same rhythm.

The problem is that this dip is tiny. A planet like the Earth dims its star by less than one part in ten thousand, which is less than the noise of the measurement. A single transit is invisible.

**[The data]**
We use data from NASA's Kepler space telescope, which for four years measured the brightness of about 150,000 stars, once every half hour. For each star we have a signal of about 65,000 samples.

**[The method: three steps]**
First, **we clean the signal**. The star and the instrument make the brightness change slowly, while the planet's transit is fast. So we use a high-pass filter, and we compared several filters to find the one that removes the noise without erasing the planet.

Second, **we look for the rhythm**. The Fourier transform works poorly here, because the signal is made of very narrow pulses. Instead we use an algorithm called BLS, Box Least Squares, which tries thousands of periods and, for each one, checks whether the dips line up into a box shape.

Third, **we stack all the transits on top of each other**. The noise averages out, the dip clearly emerges, and we can measure the period, the depth and the duration.

**[The result]**
On the star Kepler-10, without giving the system any hint, we recover both of its planets, with periods that match the NASA catalogue. And we can even find an Earth-sized planet, with a dip of just 48 parts per million.

**[Closing]**
Now let us show you how it works: you pick a star, and together we'll see if it hides a planet.

---

## Versione italiana

**[Il problema]**
Il nostro progetto cerca pianeti attorno ad altre stelle usando solo l'elaborazione dei segnali.

Un pianeta lontano non si può fotografare: è troppo piccolo e la sua stella lo acceca. Però, se la sua orbita è allineata con noi, ogni volta che passa davanti alla stella ne copre un pezzettino, e la luce che ci arriva cala per qualche ora. Poi il pianeta completa il giro e il calo si ripete, sempre con lo stesso ritmo.

Il problema è che questo calo è minuscolo. Un pianeta come la Terra abbassa la luce della sua stella di meno di un decimillesimo, meno del rumore della misura. Un singolo passaggio è invisibile.

**[I dati]**
Usiamo i dati del telescopio spaziale Kepler della NASA, che per quattro anni ha misurato la luce di circa 150 000 stelle, una volta ogni mezz'ora. Per ogni stella abbiamo un segnale di circa 65 000 campioni.

**[Il metodo: tre passi]**
Primo, **puliamo il segnale**. La stella e lo strumento fanno variare la luce lentamente, mentre il passaggio del pianeta è rapido. Quindi usiamo un filtro passa-alto, e abbiamo confrontato diversi filtri per capire quale toglie il rumore senza cancellare il pianeta.

Secondo, **cerchiamo il ritmo**. La trasformata di Fourier qui funziona male, perché il segnale è fatto di impulsi strettissimi. Usiamo invece un algoritmo chiamato BLS, che prova migliaia di periodi e per ognuno controlla se i cali si allineano a forma di scatola.

Terzo, **sovrapponiamo tutti i passaggi**. Il rumore si media, il calo emerge chiaramente e possiamo misurare periodo, profondità e durata.

**[Il risultato]**
Sulla stella Kepler-10, senza dare nessun suggerimento al sistema, ritroviamo i suoi due pianeti con un periodo che coincide con il catalogo NASA. E riusciamo a trovare anche un pianeta grande come la Terra, con un calo di appena 48 parti per milione.

**[Chiusura]**
Ora vi mostriamo come funziona: scegliete voi una stella, e vediamo insieme se nasconde un pianeta.
