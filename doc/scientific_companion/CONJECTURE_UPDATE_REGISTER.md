# Registro complementare C01–C07 / Complementary conjecture register

Stato: consolidamento documentale, 2026-12-04, soggetto a revisione dell’autore. Fonte primaria per i blocchi storici: [crosswalk ICR pubblicato](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/CONJECTURE_CROSSWALK.md), citazioni originali MIT con avviso e attribuzione del progetto; esposizione ICR CC BY 4.0. I testi di seguito sono estratti letterali dei blocchi del crosswalk, incluse anomalie storiche. Le qualificazioni successive non sostituiscono le fonti pubblicate. I quattro rapporti acquisiti sono fonti storiche integrali, non istruzioni operative.

## C01 — Calibrated Residual Convergence

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
### Conjecture A — calibrated residual convergence

For fixed shape and depth, after conditioning on local admissibility through a
wheel bound \(B\), exact count, and \(1/\log n\), standardised low-order atlas
statistics for primes approach the null as both interval location and \(B\)
increase suitably.  This is deliberately broad and may fail on statistics
sensitive to Hardy–Littlewood correlations.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale**, [Research II, §8](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md):

> **Conjecture A — calibrated residual convergence**
>
> For fixed shape and depth, after conditioning on local admissibility through a wheel bound \(B\), exact count, and \(1/\log n\), standardised low-order atlas statistics for primes approach the null as both interval location and \(B\) increase suitably. This is deliberately broad and may fail on statistics sensitive to Hardy–Littlewood correlations.

**Aggiornamento CONJ-02 — RECLASSIFY:** C01 conserva la proposta generale; CONJ-02 non propone una nuova congettura: S10 è dimostrata ma degenere.

**English:** The broad original remains a historical programme; S10 is proved in a degenerate regime.

**Risultati dimostrati o condizionali:** S10: dimostrata nella finestra fissa per rarefazione con scala positiva; non dimostra convergenza geometrica non degenere.

**Controesempi, limiti e stato corrente:** Nessun controesempio universale qui; B eccessivo può rendere tautologica la formulazione.

**Formulazione derivata e direttrice:** Specificare un regime non degenere e osservabili. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C02 — Spectral Residual from Singular Series

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
### Conjecture B — spectral residual from singular series

The expected residual power at frequency \(k\), after subtracting the exact
Ramanujan-support contribution, can be expressed as a Fourier transform of
two-point singular-series corrections.  A rigorous finite formula can be
written for a specified finite wheel; passage to all primes is conjectural.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale**, [Research II, §8](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md):

> **Conjecture B — spectral residual from singular series**
>
> The expected residual power at frequency \(k\), after subtracting the exact Ramanujan-support contribution, can be expressed as a Fourier transform of two-point singular-series corrections. A rigorous finite formula can be written for a specified finite wheel; passage to all primes is conjectural.

**Aggiornamento CONJ-02 — SPLIT:** CONJ-02 distingue identità finita dimostrata e domanda aperta sul passaggio uniforme ai primi; differenza di potenze non è potenza della differenza.

**English:** CONJ-02 separates the proved finite identity from the open uniform prime limit; difference of powers is not power of a difference.

**Risultati dimostrati o condizionali:** S04–S05 identità finite classiche; S06/C1 condizionali a correzioni di coppia ed errori dichiarati.

**Controesempi, limiti e stato corrente:** Passaggio ai primi e FFT 2D generale aperto; nessuna deduzione automatica da Hardy–Littlewood.

**Formulazione derivata e direttrice:** Definire campo, bordo e ipotesi sulle correlazioni. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C03 — Eight Spectral Families

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
## 5. Conjecture A — Eight spectral families

### Qualitative statement

After normalization of the X axis, coprime \(p\times30\) geometries form eight spectral families determined by the class

\[
p\bmod30.
\]

### Preliminary quantitative form

Let \(p\) and \(q\) be primes greater than 5 with

\[
p\equiv q\pmod{30}.
\]

Let \(\mathcal R\) be a specified operator for resampling the spectrum onto a common grid. The conjecture is that

\[
d_{\mathrm{spec}}(p,q)
=
\left\|
\mathcal R(\widehat P_{C_{p,s}})
-
\mathcal R(\widehat P_{C_{q,s}})
\right\|_2
\]

is, on average, smaller than the distance between primes belonging to different classes modulo 30.

A stronger asymptotic version would be

\[
d_{\mathrm{spec}}(p,q)\to0
\]

as \(p,q\to\infty\) within the same class, but this formulation requires a rigorous geometric normalization operator.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale del protocollo**, [§5](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/research_protocol.it.md):

> **Congettura A — Otto famiglie spettrali**
>
> **Enunciato qualitativo.** Le geometrie coprime \(p\times30\), dopo normalizzazione dell’asse X, si organizzano in otto famiglie spettrali determinate dalla classe \(p\bmod30\).
>
> **Forma quantitativa preliminare.** Siano \(p\) e \(q\) primi maggiori di 5 con \(p\equiv q\pmod{30}\). Sia \(\mathcal R\) un operatore dichiarato di ricampionamento dello spettro su una griglia comune. Si congettura che
>
> \[
> d_{\mathrm{spec}}(p,q)=
> \left\|
> \mathcal R(\widehat P_{C_{p,s}})
> -
> \mathcal R(\widehat P_{C_{q,s}})
> \right\|_2
> \]
>
> sia, in media, minore della distanza tra primi appartenenti a classi differenti modulo 30.
>
> Una versione asintotica più forte sarebbe \(d_{\mathrm{spec}}(p,q)\to0\) per \(p,q\to\infty\) nella stessa classe, ma questa formulazione richiede un operatore di normalizzazione geometrica rigoroso.
>
> **Predizione per 71.** Poiché \(71\equiv11\pmod{30}\), la configurazione \(71\times30\) dovrebbe risultare più simile a \(41\times30,\ 101\times30,\ 131\times30,\ 191\times30\) che a configurazioni di dimensione confrontabile appartenenti ad altre classi modulo 30.
>
> **Criterio di falsificazione.** La congettura viene indebolita o respinta se un classificatore addestrato esclusivamente sugli spettri delle maschere coprime non distingue le otto classi meglio del caso su un insieme di test separato.

**Aggiornamento CONJ-02 — REFINE:** CONJ-02 propone C03-S su start, maschere, DFT centrata, partizione di frequenze e coppie fissati; liminf(B_T−W_T)>0. È distinta dalla forma forte e dal criterio del classificatore.

**English:** CONJ-02 proposes C03-S with fixed start, masks, centered DFT, frequency bins and pair averages, requiring liminf(B_T−W_T)>0; this is distinct from the stronger limit and classifier criterion.

**Risultati dimostrati o condizionali:** S01: CRT, 8(p−1) celle; S02 simmetria fra modelli sulla stessa griglia.

**Controesempi, limiti e stato corrente:** S08 è falsa per partizione a un solo bin; otto classi residue non implicano otto famiglie spettrali distinte.

**Formulazione derivata e direttrice:** S08 è candidata parametrica, non equivalente alla forma storica; precisare normalizzazione e bin. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C04 — Spectral Inheritance of Prime Overlays

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
## 6. Conjecture B — Spectral inheritance of prime overlays

### Statement

The main spectral structures of the binary prime overlay converge to those of the corresponding coprime mask as \(Z\) increases.

Define

\[
\rho(p,s,Z)=
\operatorname{corr}
\left(
\widehat P_{A_{p,s,Z}},
\widehat P_{C_{p,s}}
\right).
\]

The proposed test asks whether

\[
\rho(p,s,Z)\to1
\]

and at what rate.

### Nontrivial component

For fixed \(p\), eventual binary convergence follows from Dirichlet's theorem. The interesting object is a uniform scaling law, for example in the regime

\[
p\to\infty,
\qquad
Z=Z(p)\to\infty.
\]

No form such as \(1/\log Z\) is assumed in advance. Candidate laws must be compared through out-of-sample validation.

### Falsification criterion

The strong spectral conjecture is rejected if, even after almost all coprime classes have been activated, spectral correlation does not increase or exhibits irregular dependencies incompatible with the density of cells not yet activated.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale del protocollo**, [§6](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/research_protocol.it.md):

> **Congettura B — Ereditarietà spettrale degli overlay primi**
>
> **Enunciato.** Le principali strutture spettrali dell’overlay binario dei primi convergono alle strutture della corrispondente maschera coprima all’aumentare di \(Z\).
>
> Definiamo
>
> \[
> \rho(p,s,Z)=
> \operatorname{corr}
> \left(
> \widehat P_{A_{p,s,Z}},
> \widehat P_{C_{p,s}}
> \right).
> \]
>
> Si propone di verificare se \(\rho(p,s,Z)\to1\) e con quale velocità.
>
> **Parte non banale.** Per \(p\) fissato, la convergenza binaria finale segue da Dirichlet. L’oggetto interessante è una legge di scala uniforme, per esempio nel regime \(p\to\infty,\ Z=Z(p)\to\infty\). Non si assume in anticipo una forma come \(1/\log Z\). Le leggi candidate devono essere confrontate tramite validazione fuori campione.
>
> **Criterio di falsificazione.** La congettura spettrale forte viene respinta se, anche dopo l’attivazione di quasi tutte le classi coprime, la correlazione spettrale non cresce o mostra dipendenze irregolari incompatibili con la densità delle celle non ancora attivate.

**Aggiornamento CONJ-02 — SPLIT:** CONJ-02 separa saturazione fissa e C04-Q; CONJ-03A identifica per C04-Q una conseguenza condizionale di Leung. L’occupazione non determina automaticamente la correlazione spettrale.

**English:** CONJ-02 separates fixed-modulus saturation from C04-Q; CONJ-03A identifies a conditional consequence of Leung. Occupancy does not automatically determine spectral correlation.

**Risultati dimostrati o condizionali:** S03: saturazione a modulo fisso A=C∨E; S07 dà uguaglianza spettrale se E=0 e correlazione 1 solo quando definita.

**Controesempi, limiti e stato corrente:** Le celle eccezionali E impediscono in generale A=C; velocità uniformi e limite congiunto p,Z aperti.

**Formulazione derivata e direttrice:** Fissare regime e ipotesi; C04-Q: questione collegata, con risultato condizionale di Leung; vedere la sezione dedicata. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C05 — Geometric Equivalence within Same Class

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
## 7. Conjecture C — Geometric equivalence within the same class

### Statement

Let \(G\) be a vector of standardized observables including at least:

- FFT peak ratio;
- FFT axis ratio;
- low-frequency ratio;
- spectral entropy;
- autocorrelation along X and Y;
- orientation of spectral maxima;
- mean local entropy;
- edge density.

For primes \(p,q\) in the same class modulo 30, the conjecture is that

\[
d_G(p,q)
=
\left\|
\widetilde G(C_{p,s})-
\widetilde G(C_{q,s})
\right\|_2
\]

is systematically smaller than the distance between different classes.

Components must be standardized on a training set:

\[
\widetilde G_i=
\frac{G_i-\mu_i}{\sigma_i}.
\]
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale del protocollo**, [§7](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/research_protocol.it.md):

> **Congettura C — Equivalenza geometrica entro la stessa classe**
>
> Sia \(G\) un vettore di osservabili standardizzate, comprendente almeno: FFT peak ratio; FFT axis ratio; low-frequency ratio; spectral entropy; autocorrelazione lungo X e Y; orientazione dei massimi spettrali; entropia locale media; edge density.
>
> Per primi \(p,q\) nella stessa classe modulo 30, si congettura che
>
> \[
> d_G(p,q)=
> \left\|\widetilde G(C_{p,s})-\widetilde G(C_{q,s})\right\|_2
> \]
>
> sia sistematicamente minore della distanza tra classi differenti. Le componenti devono essere standardizzate su un insieme di addestramento:
>
> \[
> \widetilde G_i=\frac{G_i-\mu_i}{\sigma_i}.
> \]
>
> **Test consigliato.** Usare classificazione a otto classi con split train/test per intervalli disgiunti di \(p\); nearest centroid come modello interpretabile; matrice di confusione; accuratezza bilanciata; test di permutazione delle etichette.

**Aggiornamento CONJ-02 — DEFER:** CONJ-02 mantiene S09 parametrica e rinvia una specifica istanza finché feature e scale siano motivate; non è logicamente equivalente a C03.

**English:** CONJ-02 retains parameterized S09 and defers choosing an instance until features and scales are justified; it is not logically equivalent to C03.

**Risultati dimostrati o condizionali:** S09 è una proposta derivata per feature e scale fissate.

**Controesempi, limiti e stato corrente:** Feature costanti danno istanze false; confronti e scale richiedono specificazione, possibili casi tautologici.

**Formulazione derivata e direttrice:** Definire feature, popolazione e standardizzazione. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C06 — Extremality of Orientation

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
## 8. Conjecture D — Extremality of orientation

### Question

For a fixed modulus

\[
M=30p,
\]

the geometry depends on the rectangular factorization

\[
M=XY.
\]

### Preliminary statement

The orientations

\[
(X,Y)=(p,30)
\qquad\text{and}\qquad
(30,p)
\]

are candidates for extremizing anisotropy measures relative to other factorizations of \(30p\), but along different directions.

One testable form is

\[
R_{\mathrm{axis}}(p,30)
\ge
R_{\mathrm{axis}}(X,Y)
\]

for the other pairs \((X,Y)\) with \(XY=30p\), or a variant based on the leading eigenvalue of the spectral tensor.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale del protocollo**, [§8](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/research_protocol.it.md):

> **Congettura D — Estremalità dell’orientamento**
>
> **Domanda.** A modulo fissato \(M=30p\), la geometria dipende dalla fattorizzazione rettangolare \(M=XY\).
>
> **Enunciato preliminare.** Le orientazioni \((X,Y)=(p,30)\) e \((30,p)\) sono candidate a estremizzare misure di anisotropia rispetto alle altre fattorizzazioni di \(30p\), ma lungo direzioni differenti.
>
> Una forma testabile è
>
> \[
> R_{\mathrm{axis}}(p,30)\ge R_{\mathrm{axis}}(X,Y)
> \]
>
> per le altre coppie \((X,Y)\) con \(XY=30p\), oppure una variante basata sull’autovalore principale del tensore spettrale.
>
> **Controllo essenziale.** Il confronto non deve confondere anisotropia aritmetica e rapporto d’aspetto. Tutte le matrici devono essere ricampionate su una griglia comune; confrontate anche con maschere casuali dello stesso rapporto d’aspetto; analizzate tramite metriche corrette per la forma rettangolare.

**Aggiornamento CONJ-02 — REJECT:** CONJ-02 respinge S13 grezza e conserva S12; nessuna variante corretta per forma viene introdotta ad hoc.

**English:** CONJ-02 rejects raw S13 and preserves S12; no aspect-corrected replacement is introduced ad hoc.

**Risultati dimostrati o condizionali:** S12 è un controesempio esatto; S13 nella forma universale grezza è falsa.

**Controesempi, limiti e stato corrente:** Per p=7 e M=210: R_axis(7,30)=25/324 < R_axis(30,7)=1057/1296. Non confuta altre metriche.

**Formulazione derivata e direttrice:** Qualsiasi variante deve fissare metrica e fattorizzazioni. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C07 — Absence/Persistence of Prime-Specific Residual

**Fonte e stato originario:** proposta / domanda storica, non teorema; crosswalk ICR e origine testuale nelle fonti ivi indicate.

### Enunciato storico invariato

```text
## 9. Conjecture E — Absence or persistence of a prime-specific residual

This is the project's central question.

### Null hypothesis

After controlling for:

- the coprime mask;
- alive-cell density;
- the exact hit distribution;
- matrix dimensions;
- depth \(Z\);

the prime-specific geometric residual tends to zero:

\[
D(p,s,Z)	o0.
\]

### Proposed definition

Let \(G\) be the metric vector, and let \(\mu_0,\Sigma_0\) be the mean and covariance estimated from a null ensemble. Define the Mahalanobis distance

\[
D^2=
(G_{\mathrm{prime}}-G_{\mathrm{coprime}})^T
\Sigma_0^{-1}
(G_{\mathrm{prime}}-G_{\mathrm{coprime}}).
\]

This is a proposed replacement for the L1/L2 sum of unnormalized metrics, not an implemented change.

**Open methodological decision:** the draft defines a null mean μ0 but centers the displayed difference on the deterministic coprime metric vector. These are distinct reference choices. Before implementation, specify whether the statistic measures departure from that deterministic control or from the null mean, and define its null calibration accordingly. The equation is retained pending that decision; no significance interpretation is established by this proposal.
```

### Ulteriore trascrizione storica, inclusi criteri e test

Fonte: CONJ-02, §3 (rapporto storico locale non distribuito / historical report not distributed), trascrizione storica italiana ivi riprodotta; consultare le fonti originali per il contesto.

**PRIMA — enunciato originale integrale del protocollo**, [§9](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/research_protocol.it.md):

> **Congettura E — Assenza o persistenza del residuo primo-specifico**
>
> Questa è la domanda centrale del progetto.
>
> **Ipotesi nulla.** Dopo aver controllato maschera coprima, densità delle celle vive, distribuzione esatta degli hit, dimensioni della matrice e profondità \(Z\), il residuo geometrico specifico dei primi tende a zero: \(D(p,s,Z)\to0\).
>
> **Definizione proposta.** Sia \(G\) il vettore delle metriche e siano \(\mu_0,\Sigma_0\) media e covarianza stimate da un ensemble nullo. Si definisce la distanza di Mahalanobis
>
> \[
> D^2=
> (G_{\mathrm{prime}}-G_{\mathrm{coprime}})^T
> \Sigma_0^{-1}
> (G_{\mathrm{prime}}-G_{\mathrm{coprime}}).
> \]
>
> Questa formulazione sostituisce la somma L1/L2 di metriche non normalizzate.
>
> **Due esiti scientificamente validi.** Residuo compatibile con il nullo: la geometria osservata è spiegata quasi interamente dalle classi coprime e dagli effetti di occupazione. Residuo persistente: alcune componenti prime-specifiche rimangono fuori dall’ensemble nullo e richiedono un modello più preciso. Nessuno dei due esiti deve essere considerato un fallimento.

**Aggiornamento CONJ-02 — REFINE:** CONJ-02 distingue distanza dalla maschera e distanza dalla media del nullo; S11 usa pseudoinversa e proiezione sul nucleo. Research III testa M4 finito, non S11.

**English:** CONJ-02 distinguishes distance from the mask and distance from the null mean; S11 uses a pseudoinverse and kernel projection. Research III tests finite M4, not S11.

**Risultati dimostrati o condizionali:** S11 è una formulazione derivata aperta; non è il test globale Research III.

**Controesempi, limiti e stato corrente:** Raréfazione a dimensione limitata e null tautologici non risolvono il caso non degenere. Il centro G(C) differisce dalla media μ0.

**Formulazione derivata e direttrice:** Definire centro, covarianza, nucleo, scale e regime. Le ipotesi e formulazioni integrali sono nel [registro S01–S13](https://github.com/zampro79/prime-grid-atlas/blob/v1.2.0/doc/mathematical_foundations/MATHEMATICAL_STATEMENTS_REGISTER.md).

## C04-Q — questione di occupazione, distinta da C04

Fonte: CONJ-02 §3 (rapporto storico locale non distribuito / historical report not distributed) e aggiornamento CONJ-03A §§2–6 (rapporto storico locale non distribuito / historical report not distributed). Per p>5 primo, q=30p, start 1, Z_p(λ)=⌊λ log p⌋ con λ>0 e logaritmo naturale, siano

\[
C_{p,1}(x,y)=\mathbf1_{\gcd(1+x+py,30p)=1},\quad
A_{p,1,Z}(x,y)=\mathbf1_{\exists 0\le z<Z:\ 1+x+py+30pz\ \text{primo}},
\]
\[
U_p(\lambda)=\frac1{\varphi(30p)}\sum_{0\le x<p,\ 0\le y<30} C_{p,1}(x,y)\left(1-A_{p,1,Z_p(\lambda)}(x,y)\right).
\]

C04-Q domanda se, per ogni λ fissato, U_p(λ) abbia un limite lungo i primi p e quale sia. Se Z=0, U=1. Con N_p=q Z_p(λ), CONJ-03A identifica esattamente U_p con la frazione di classi ridotte a modulo q il cui minimo primo P(q,a) supera N_p. Non misura direttamente la correlazione spettrale ρ: C04-Q è collegata a C04, non equivalente.

CONJ-03A riferisce che il Corollario 1.3 di **Sun-Kai Leung**, *Moments of Primes in Progressions to a Large Modulus*, Forum Mathematicum 38(2), 555–574 (2026), [DOI 10.1515/forum-2024-0292](https://doi.org/10.1515/forum-2024-0292), implica, sotto la sua ipotesi uniforme 1.1 sulle k-uple di Hardy–Littlewood,

\[
U_p(\lambda)\longrightarrow e^{-15\lambda/4}\quad (p\to\infty\ \text{primo}),\quad \lambda>0\ \text{fissato}.
\]

L'applicazione usa N_p/[φ(q)log q]→15λ/4, il sottosequenziamento q=30p e monotonia per soglie fisse vicine. Non si afferma uniformità in λ. La formula è una conseguenza **condizionale del risultato di Leung**, non un risultato originale PGA, né una soluzione incondizionata o della congettura spettrale originaria. CONJ-03A non identifica una prova incondizionata del limite completo; segnala come riferimento indiretto un risultato di Erdős sulla proporzione positiva di classi attive. Il modello di Poisson elementare è euristico: la sola media non dimostra l'indipendenza. Il rapporto dichiara letti gli enunciati e passaggi pertinenti, non l'intera dimostrazione di Leung; non è stata svolta una nuova ricerca in SCI-DOC-02. Non emerge un ruolo dimostrato degli ottetti in C04-Q.

**English:** C04-Q asks for the limiting fraction of reduced classes modulo 30p still empty at depth ⌊λ log p⌋ and is exactly a least-prime tail. Under Leung’s uniform k-tuple hypothesis, CONJ-03A applies his Corollary 1.3 to obtain exp(−15λ/4) for each fixed λ. This is Leung’s conditional literature result, not a PGA theorem, an unconditional solution, or a proof of the original spectral conjecture. The full unconditional limit was not found in that review; the report did not check Leung’s complete proof. No uniformity in λ or proved role of octets is claimed.
