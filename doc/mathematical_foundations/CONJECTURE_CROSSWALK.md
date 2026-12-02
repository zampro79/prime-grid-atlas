# Conjecture crosswalk / Corrispondenza delle congetture

> **Scope and rights / Perimetro e diritti:** original ICR exposition CC BY 4.0, author zampro79; existing PGA quotations retain MIT. See [provenance, scope and licensing](PROVENANCE_AND_SCOPE.md). Rectangular / Linear / Primes unless a statement says otherwise; no automatic extension to Triangular, PAL or other placements.

The original statements below are quoted verbatim from the ICR-01R source blocks corresponding to the published PGA 1.1.0 Research II and 30p protocol. They retain their MIT source terms; the original copyright/license notice is in [PGA LICENSE](../../LICENSE). ICR exposition and qualifications are CC BY 4.0. Formatting anomalies in the historical source are preserved, not repaired silently.

## Distinct mathematical identities

ICR-C01/C02 are the original Research II-A/B proposals; ICR-C03/C04 correspond by textual origin to 30p-A/B retained in Research III, not to the identically lettered Research II proposals. S08/S09/S10/S11 are derived parameterized formulations, not automatically logically equivalent to every reading of the originals. DEF-D1–D6 are common definitions; ICR04-D1/D2 are additional results. Classical mathematics and elementary consequences are not originality claims.

| Original | Subject | Derived and additional IDs | Research II relation | 30p relation | Hypotheses, scope and non-equivalence |
|---|---|---|---|---|---|
| ICR-C01 | Calibrated Residual Convergence | S10; ICR04-D1/D2 | ResearchII-A | Nessuna identità con30p-A/B | Start casuale crescente,Nfisso,countmatching,σ>0; convergenza degenere derivata, non formalizzazione completa di ogni lettura della propostaA. |
| ICR-C02 | Spectral Residual from Singular Series | S04–S06; C1 | ResearchII-B | Non30p-B | DFT/aspettative/correzioni di coppia; formula condizionale1D non teorema su primioFFT2D. |
| ICR-C03 | Eight Spectral Families | S01,S02,S08; A1–A4 | Nessuna equivalenza conResearchII-A/B | Origine testuale30p-A | S08 fissa bin/parametri e confronta medie; non equivale aottofamiglie separate né al limite forte p,q→∞ della bozza. |
| ICR-C04 | Spectral Inheritance of Prime Overlays | S03,S07; B1/B2 | NonResearchII-B | Origine testuale30p-B | p/Mfisso,E=0 per limiteC; conE il limiteC∨E. Tasso uniforme/correlazione e limiti congiunti restano distinti/aperti. |
| ICR-C05 | Geometric Equivalence within Same Class | S09 | NonResearchII-A/B | Tema affine a30p-A,non identità | FeatureG e scale fisse non sono resampler spettrale; trainingscale variabili richiedono specifica diversa. |
| ICR-C06 | Extremality of Orientation | S12,S13; E1 | Nessuna omonimia pertinente | Non compresa nelle due30p-A/B | Solo disuguaglianzaaxisgrezza universale start0 confutata; non tutte le metriche di orientazione. |
| ICR-C07 | Absence/Persistence of Prime-Specific Residual | S11; ICR04-D1/D2 | Tema collegato,non equivalente aResearchII-A | Non30p-A/B | CentroC vsμ0,Σ/nucleo,scaling e regime specifici; RIIItestglobale non stimaMahalanobis né decide questa famiglia. |

## ICR-C01 — Calibrated Residual Convergence

### Original historical statement — unchanged / Enunciato storico invariato

```text
### Conjecture A — calibrated residual convergence

For fixed shape and depth, after conditioning on local admissibility through a
wheel bound \(B\), exact count, and \(1/\log n\), standardised low-order atlas
statistics for primes approach the null as both interval location and \(B\)
increase suitably.  This is deliberately broad and may fail on statistics
sensitive to Hardy–Littlewood correlations.
```

**Hypotheses and regime / Ipotesi e regime:** Fixed X,Y,Z; increasing randomized start and wheel as declared; count-matched field and positive common scale.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Binary or hit-field observable g; standardized law distance. S10 is proved only in its degenerate fixed-window sense, not a validation of conditional geometry.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C02 — Spectral Residual from Singular Series

### Original historical statement — unchanged / Enunciato storico invariato

```text
### Conjecture B — spectral residual from singular series

The expected residual power at frequency \(k\), after subtracting the exact
Ramanujan-support contribution, can be expressed as a Fourier transform of
two-point singular-series corrections.  A rigorous finite formula can be
written for a specified finite wheel; passage to all primes is conjectural.
```

**Hypotheses and regime / Ipotesi e regime:** Same finite group, defined fields/expectations/corrections and boundary rules; pair asymptotics explicitly conditional.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Residual power, not power of a difference. S04/S05 are classical; S06/C1 are conditional. General passage to primes and normalized 2D fields remains open.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C03 — Eight Spectral Families

### Original historical statement — unchanged / Enunciato storico invariato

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

**Hypotheses and regime / Ipotesi e regime:** p,q>5; common start and declared normalization/resampling; S08 instead fixes spectral bins and pair averages.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Coprime masks and normalized spectra. Eight residue classes do not prove eight distinct spectral families; trivial bins can falsify an instance. S08 remains open in meaningful settings.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C04 — Spectral Inheritance of Prime Overlays

### Original historical statement — unchanged / Enunciato storico invariato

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

**Hypotheses and regime / Ipotesi e regime:** Fixed modulus saturation versus joint growth in p,Z; require no exceptional cells for a limit equal to C.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Binary A and C, normalized power and Pearson only when defined. S03/S07 prove qualified eventual identities; B1/B2 keep reachability/start restrictions. Uniform rates remain open.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C05 — Geometric Equivalence within Same Class

### Original historical statement — unchanged / Enunciato storico invariato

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

**Hypotheses and regime / Ipotesi e regime:** Specified features, comparison population and scales; S09 fixes feature scales independently of T.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Geometric feature distance, not raw application L1/L2. Constant features give false instances; no canonical comparison between widths. Meaningful cases remain open.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C06 — Extremality of Orientation

### Original historical statement — unchanged / Enunciato storico invariato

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

**Hypotheses and regime / Ipotesi e regime:** M=30p, start0 and raw non-DC axis metric for the refuted instance.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** Coprime field; S12 gives25/324<1057/1296 atM210 and refutes universalS13. Does not refute every orientation metric or aspect correction.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## ICR-C07 — Absence/Persistence of Prime-Specific Residual

### Original historical statement — unchanged / Enunciato storico invariato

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

**Hypotheses and regime / Ipotesi e regime:** Explicit window growth/start/null/observables and covariance conventions.

**Field, metric, status and qualification / Campo, metrica, stato e qualificazione:** The original formula centers on G(C), while the null mean is a different reference. S11 specifies a derived center/kernel treatment, not an implemented application change. Nondegenerate case open; bounded-size rarefaction and tautological nulls do not solve it.

**Evidence / Evidenza:** [complete statements and definitions](MATHEMATICAL_STATEMENTS_REGISTER.md), [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md), [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md), [original Research II](../../research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md) and [historical 30p protocol](../research_protocol.md).

## Separate Research III reconciliation

The GUI null preserves projected alive count and resamples positive hits; it is not the ICR exact-count ensemble or Research III M4. M4 uses a fixed observed residual count on an admissible support of integers n≥2 with product weights 1/log n, keeping prime-divisor exceptions deterministic. The volume support A is not the coprime planar mask C. At fixed window and randomized increasing starts S10 can converge by empty-window rarefaction, whereas Research III tests fixed finite nonempty observed windows conditional on their counts. Neither assertion settles the other.

Research III v1.0.0 remains locally consolidated and unpublished: 77,673 simulated populations (73,577 M4 and 4,096 controls), seven configurations, 93,420 integers and 20 figures. Exploratory rejection p=0.0001 is T1-dominated; global confirmatory rejection p=0.0436 is C03–T2-dominated. Affine T1–variance equivalence, C06 reconciliation and the descriptive seven TEST/six CAL variance comparisons are preserved; T1 is not independent evidence from variance, and a specific inferential T1 replication is not established. No local significance, combined p-value, theoretical originality or solved 30p conjecture is asserted. Residual FFT and CRT controls remain DEFER. No Research III artifact is rewritten or embedded here.

Section 11 of the definitive manuscripts retains the author's descriptive name but does not prove that residue facts identify inclined frames or eight spectral families. Here “Ottetti modulari / Modular octets” is reserved exclusively for the eight originally observed inclined frames. Their geometric formalization remains open; F1 is not assessable. No new definition is authorized.
