# Prime Grid Atlas

**Prime Grid Atlas 1.2.1 — Maintenance & Scientific Documentation Release** provides runtime version 1.2.1. **Version DOI:** [10.5281/zenodo.24875413](https://doi.org/10.5281/zenodo.24875413). See the [release notes](RELEASE_NOTES_v1.2.1.md) and [licence scope](LICENSE_SCOPE_v1.2.1.md).

Included reading routes: [Research I](docs/reproducibility/research_i/README.md), [Research II](research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md), [Research III cards](doc/scientific_companion/research_iii/RESEARCH_III.en.md) and [ICR mathematical foundations](doc/mathematical_foundations/README.md). The Research III full package and PDFs are not included.

LIF-01 is **CLOSED — FIX VERIFIED ON QUALIFIED CHECKPOINT**, with accepted scoped limitations. R08-08 remains **HIGH / OPEN**, ROOT CAUSE NOT ESTABLISHED; no causal equivalence to the historical crash is established.

Prime Grid Atlas is a desktop environment for experimental mathematics. It
arranges consecutive integers in finite grids and provides arithmetic subsets,
layer projections, accumulated hits and analytical views.

Original author: **zampro79**.

## Official release and DOI

**Version 1.2.1** — Maintenance & Scientific Documentation Release. Version 1.2.0 was published on 3 December 2026.

[GitHub release 1.2.1](https://github.com/zampro79/prime-grid-atlas/releases/tag/v1.2.1) ·
[Version 1.2.1 DOI](https://doi.org/10.5281/zenodo.24875413) ·
[Historical 1.2.0 DOI](https://doi.org/10.5281/zenodo.24764621) ·
[Concept DOI](https://doi.org/10.5281/zenodo.24546972) ·
[MIT software licence](LICENSE) · [Python requirements](requirements.txt)

[Project website](https://zampro79.github.io/prime-grid-atlas/) ·
[Software manual](doc/software_manual.md) ·
[Reproducible examples](examples/release-1.1.0/README.md) ·
[Known issues](KNOWN_ISSUES.md)

> **R08-08 remains HIGH / OPEN:** a native crash may lose unsaved results or
> interrupt an export; it is not reproduced and its root cause is unknown.
> The general memory limitation remains **OPEN**.
> [Resources and known limitations](#resources-and-known-limitations).

## 71 × 30 × 30 — Accumulated prime projection

[![PGA interface accumulating prime hits through all thirty layers of a 71 by 30 rectangular grid, with CPU and Linear placement selected.](examples/release-1.1.0/01-prime-occupancy/interface.png)](examples/release-1.1.0/01-prime-occupancy/interface.png)

*Accumulated prime hits in a rectangular volume. Authentic desktop capture,
PGA **1.1.0**: X=71, Y=30, Z=30, Start=1, Primes, CPU/Linear,
XY accumulated through all 30 layers.*

Source S is `eaf6c433722521c5f0dd6a6b07e112e643b5d05b`.
This is not an original 2025 image or a capture of runtime 1.2.0.
[Configuration, results and reproduction](examples/release-1.1.0/01-prime-occupancy/README.md) ·
[Full-size image](examples/release-1.1.0/01-prime-occupancy/interface.png)

Each cell keeps its numerical position, including numbers outside the selected
population. Accumulation counts selected occurrences across layers. Shapes and
colours can reflect geometry, mapping and arithmetic constraints: **a visual
pattern is not a proof, a discovery or an automatic significance test**.

## Project origins and objectives

The idea for Prime Grid Atlas arose during a conversation at my local chess club on a Friday evening in October 2025.

A stack of vinyl tournament chessboards prompted a discussion about multiple levels and three-dimensional coordinates. This gave me the idea of arranging consecutive integers in successive grids and cumulatively projecting the occurrences of prime numbers along the Z-axis.

I am neither a mathematician nor a software developer. The project began with a simple curiosity about the patterns that might emerge from such a representation.

My first implementation was **Celle Primi — livelli Z (V0.10)**, a small Python/Tkinter application whose original source is preserved in this repository.

The project gradually evolved into an experimental mathematics environment. My objective is to explore arithmetic structures through numerical and spatial representations, using documented methods and reproducible experiments.

[![Contemporary capture of the preserved Celle Primi V0.10 Italian interface and its cumulative overlay.](history/celle_primi_v0.10/screenshots/02-cumulative-overlay.png)](history/celle_primi_v0.10/screenshots/02-cumulative-overlay.png)

*Contemporary capture of the historical prototype, not an original 2025
screenshot. The illustrated 10 × 10 × 10 overlay has 42 occupied projected
cells and 168 cumulative prime occurrences: these counts are different quantities.*
[Project origins](history/README.md) ·
[Original source, configuration and capture provenance](history/celle_primi_v0.10/README.md)

## What's new in v1.2.1

The maintenance release addresses the experimentally identified scan lifecycle defect: LIF-01 is **CLOSED — FIX VERIFIED ON QUALIFIED CHECKPOINT**, with the accepted limits in [Known Issues](KNOWN_ISSUES.md). The historical R08-08 crash remains **HIGH / OPEN**, with its root cause not established; no causal equivalence or universal crash-free behaviour is claimed.

The scientific documentation now includes the [Scientific Companion EN](doc/scientific_companion/SCIENTIFIC_COMPANION.en.md) and [IT](doc/scientific_companion/SCIENTIFIC_COMPANION.it.md), [modular octets EN](doc/scientific_companion/modular_octets/MODULAR_OCTETS.en.md) and [IT](doc/scientific_companion/modular_octets/MODULAR_OCTETS.it.md), and their [English PDF](doc/scientific_companion/modular_octets/MODULAR_OCTETS.en.pdf) and [Italian PDF](doc/scientific_companion/modular_octets/MODULAR_OCTETS.it.pdf). The octets describe a **known structure with a distinct representation**; theoretical originality or mathematical priority is not claimed.

The [C01–C07 conjecture register](doc/scientific_companion/CONJECTURE_UPDATE_REGISTER.md) retains the historical statements and authorized derived formulations; the [S01–S13 results register](doc/scientific_companion/SCIENTIFIC_RESULTS_REGISTER.md) distinguishes proved, conditional, open and refuted claims, and the [negative results index](doc/scientific_companion/NEGATIVE_RESULTS_INDEX.md) records counterexamples. Selected numerical evidence and verifiers accompany the notes. Research III is represented only by descriptive [EN](doc/scientific_companion/research_iii/RESEARCH_III.en.md) and [IT](doc/scientific_companion/research_iii/RESEARCH_III.it.md) cards; its full package and PDFs remain excluded.

The documented test inventory grew from 283 to 305 methods. The following features were introduced in the published 1.2.0 release and remain available:

## What's new in v1.2.0

### Triangular geometry

[![Triangular grid of the numbers 1 to 100, with 25 primes highlighted and grey padding outside the valid numerical domain.](screenshots/triangular-candidate-xy.png)](screenshots/triangular-candidate-xy.png)

*Triangular first layer: X=19, Y=10, Z=8, Start=1, Primes, CPU/Linear,
XY layer 0, accumulation off. The valid domain has 100 cells and 25 primes;
grey padding is outside it.*

Actual, unretouched Qt offscreen capture from development of the triangular
feature, recorded runtime **1.1.0**. It is not a capture of published runtime
1.2.0 or a new real-display test.
[Mathematics, capture provenance and controls](doc/triangular_geometry.md) ·
[Screenshot provenance](screenshots/README.md)

Triangular grids use positive odd X, independent Y and Z, and compact valid cells.
They support CPU/Linear placement, XY layers, accumulated hits and frequencies,
fixed logical-row XZ sections, metrics and separate export/configuration bundles.
Unsupported combinations are refused explicitly. Triangular YZ, CUDA, alternate
placements, scan, FFT, random/spatial metrics and 3D are **not implemented**.

The guide's Z=100 numerical example is a different volume from the Z=8 capture.
Its first layer is comparable, but the complete configurations are not identical.

### Palindromic Numbers

[![PGA 1.2.0 with Palindromic Numbers selected and a rectangular CPU FFT power view displayed.](examples/release-1.2.0/palindromic-fft/Palindromic_Numbers_GUI.png)](examples/release-1.2.0/palindromic-fft/Palindromic_Numbers_GUI.png)

*Rectangular FFT view with Palindromic Numbers selected: 19 × 10 × 3,
Start=1, CPU/Linear, XY depth 2, accumulation on.*

Authentic **runtime 1.2.0** Qt offscreen capture from the release-equivalent
isolated package, before publication. Colours represent FFT power, **not**
palindrome membership.
[Native FFT image](examples/release-1.2.0/palindromic-fft/Palindromic_Numbers.png) ·
[Unchanged native manifest](examples/release-1.2.0/palindromic-fft/Palindromic_Numbers.png.manifest.json) ·
[Mathematical contract and small example](doc/palindromic_modes.md#small-reproducible-comparison)

Palindromic Numbers selects integers whose canonical decimal digits read the
same forwards and backwards. Palindromic Primes adds primality. Both modes keep
the original numerical placement and require no extra parameter.

### Palindromic Primes

[![PGA 1.2.0 with Palindromic Primes selected in the same rectangular CPU FFT configuration.](examples/release-1.2.0/palindromic-fft/Palindromic_Primes_GUI.png)](examples/release-1.2.0/palindromic-fft/Palindromic_Primes_GUI.png)

*Rectangular FFT view with Palindromic Primes selected: 19 × 10 × 3,
Start=1, CPU/Linear, XY depth 2, accumulation on.*

Same authentic **runtime 1.2.0** Qt offscreen capture procedure. This is the
rectangular FFT path; it does not imply PAL GPU or triangular FFT support.
[Native FFT image](examples/release-1.2.0/palindromic-fft/Palindromic_Primes.png) ·
[Unchanged native manifest](examples/release-1.2.0/palindromic-fft/Palindromic_Primes.png.manifest.json) ·
[PAL definitions and limits](doc/palindromic_modes.md)

The linked small reproducible comparison uses **Triangular 19 × 10 × 1,
Start=1**, giving 100 valid cells: 25 primes, 18 palindromes and 5 palindromic
primes. It is a different example from these rectangular FFT captures. The GUI
captures and the native Matplotlib figures have different layouts/orientations;
the native manifests describe the native exports, not the GUI screenshot bytes.

## Visual gallery

The rectangular demonstrations and the historical prototype shown in this README
retain their original identities. They are genuine images, not newly generated illustrations
or evidence of a new mathematical discovery. Open images at full size for
readable controls, axes and tables.

### XY projections, hits and frequencies

The opening 71 × 30 × 30 image shows accumulated prime hits. For a Boolean
population, frequency is hits divided by the number of included layers; a
frequency is not a different set of occupied cells. The opening image is a
classic hit display, **not a newly captured normalized-frequency heatmap**.
[Prime-hit example](examples/release-1.1.0/01-prime-occupancy/README.md) ·
[Coprime support and viewport](examples/release-1.1.0/02-coprime-support/README.md) ·
[Triangular heatmap and normalization contracts](doc/triangular_geometry.md)

### Spectral analysis

[![Historical PGA 1.1.0 rectangular FFT view of mean-centred binary prime occupancy, with DC removed and log1p power.](examples/release-1.1.0/04-fft/interface.png)](examples/release-1.1.0/04-fft/interface.png)

*Historical runtime 1.1.0, source S. Mean-centred binary occupancy FFT power,
DC removed, shown with log1p power. This application view is qualitative;
it is not a normalized frequency-axis plot or a significance test.*
[Configuration, numerical matrix and native FFT export](examples/release-1.1.0/04-fft/README.md)

### Three-dimensional visualization

[![Actual historical OpenGL view containing 6406 selected prime points in a rectangular Cartesian volume.](examples/release-1.1.0/03-cartesian-3d/interface.png)](examples/release-1.1.0/03-cartesian-3d/interface.png)

*Historical runtime 1.1.0, source S: 6,406 selected Cartesian prime points,
without subsampling. Perspective and occlusion affect individual point
visibility. This is rectangular 3D, not triangular 3D or a new GPU qualification.*
[Configuration and independent coordinate checks](examples/release-1.1.0/03-cartesian-3d/README.md)

### Comparing placements

[![Historical application table comparing fourteen rectangular placements against a Linear reference.](examples/release-1.1.0/05-placement-comparison/interface.png)](examples/release-1.1.0/05-placement-comparison/interface.png)

*Historical runtime 1.1.0, source S: fourteen placements of a 30 × 30 × 2
interval, Start=1. The metrics are descriptive and relative to Linear;
this is not a ranking of statistical significance.*
[Reproducible comparison and CSV](examples/release-1.1.0/05-placement-comparison/README.md)

[Complete historical gallery](examples/release-1.1.0/GALLERY.md) ·
[HTML gallery](examples/release-1.1.0/gallery.html) ·
[Seven reproducible examples](examples/release-1.1.0/README.md) ·
[Visual validation](examples/release-1.1.0/VALIDATION.md) ·
[Native provenance example](examples/release-1.1.0/07-provenance-export/README.md)

Coprimality, the descriptive scan, viewports and the OpenGL framebuffer remain
available in that gallery. A later documentation commit does not replace source
S in any original manifest. Original timestamps, UUIDs, seeds, source hashes and
unknown backend fields remain unchanged.

## Features and supported backends

- **Fifteen arithmetic modes**, organized into three groups of five, including
  prime families, coprime/arithmetic controls, residues, divisor counts, Möbius
  values, GCD diagnostics and the two decimal palindromic populations.
- **Rectangular:** XY/XZ/YZ slices, accumulated hit maps, gradients, entropy,
  2D FFT, fourteen placements, descriptive scans and Cartesian/spherical 3D,
  within the documented contracts.
- **Triangular:** compact valid domain, CPU/Linear, all fifteen modes, XY layers
  and accumulated hits/frequencies, fixed-row XZ and separate
  CSV/configuration/metrics/provenance bundles with illustrative viewport PNGs.
- **CPU and optional CUDA:** NumPy computation and explicit CuPy routing.
  The existing rectangular CUDA backend has finite real-hardware qualification
  on an RTX 5060 Laptop GPU. Four legacy classifiers use GPU; nine retain CPU
  classification with eligible GPU metrics. Requested GPU is not evidence of
  actual GPU execution. **PAL GPU is unsupported; triangular CUDA remains DEFER.**
- Supported paths provide native CSV/configuration/PNG exports and provenance
  sidecars. Triangular namespace **1.0** is independent of application SemVer.
- Defensive cache copies and preventive operation-local memory checks; no
  universal memory, crash-free or thread-safety guarantee.

[Capability matrix and software manual](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate) ·
[Triangular contract](doc/triangular_geometry.md) ·
[Palindromic contract](doc/palindromic_modes.md)

Some linked documents intentionally retain their qualified preparation-snapshot
wording. The published software identity is the release and DOI stated above;
historical capture labels and scientific source references must not be rewritten.

## Installation and first use

Use a compatible existing Python environment, or create a new local environment.
Install the unchanged official requirements; these commands are instructions
for the reader, not operations performed to create the images on this page.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Use the appropriate activation command for another shell. Consult
[requirements.txt](requirements.txt) and the [manual](doc/software_manual.md)
for supported versions. The optional NVIDIA CUDA profile is
[requirements-gpu-cuda12.txt](requirements-gpu-cuda12.txt).
Recorded qualification includes Linux/Python 3.14.10 and the specifically
qualified CPU/CUDA environments; this does not establish support on every
platform. A desktop is required for interactive use and working OpenGL for 3D.

1. Begin with a small grid and select **CPU**.
2. Record dimensions, Start, mode/parameters, placement/parameters and complete
   configuration, plane, depth and accumulation state.
3. Draw, inspect the effective controls/backend, and keep native exports and
   their sidecars together in a fresh output directory.
4. For Triangular choose Geometry → Triangular, an odd X, independent Y/Z and
   CPU/Linear. Supported views are Classic, Heatmap and Normalized heatmap.
5. Export only a valid current result. The triangular bundle and configuration
   actions preserve their own namespace and completion checks.

**J-UI-001:** generic controls may offer an unsupported triangular view or GPU
choice. Such selections are refused/restored with a status message or CPU-only
label. Read effective controls and provenance; no unsupported computation is
silently validated. Incompatible presets leave the configuration unchanged.
[Worked triangular examples](doc/triangular_geometry.md#small-reproducible-examples)
write to fresh temporary directories.

## Mathematical foundations and research

The framework distinguishes mathematical results, experimental observations,
conditional and negative results, heuristics and open conjectures.
[Mathematical Foundations and Scientific Limitations](doc/mathematical_foundations/README.md)
documents classical foundations, scoped applications and limitations. The corpus
is not Research IV, peer review or a claim of theoretical originality.

For Rectangular zero-based coordinates, Linear placement uses
`n(x,y,z) = Start + x + X*y + X*Y*z`, with arrays shaped `(Z,Y,X)`.

| Plane | Step along the accumulated axis | Matrix shape |
|---|---:|---|
| XY | X*Y | (Y,X) |
| XZ | X | (Z,X) |
| YZ | 1 | (Z,Y) |

`gcd(base, step) = 1` is modular admissibility, not primality; exceptional
primes dividing the step need separate treatment. The application random control
fixes occupancy, randomizes positions over the full plane and resamples positive
hits with replacement. It is not coprime-conditioned or exact-histogram.

Triangular nearest-half-up odd row widths give `N = sum(widths)` and `T = Z*N`.
Linear mapping is `Start + k*N + row_offset[r] + c` over valid cells only;
canvas padding is excluded from all scientific denominators. Natural
`X = 2*Y - 1` gives `N = Y*Y`; generalized X and Y remain independent.
[Canonical formula and degenerate cases](doc/triangular_geometry.md#canonical-valid-domain)

Technical validation is not academic certification.
[Implemented research framework](RESEARCH.md) ·
[Findings and mathematical scope](RESEARCH_FINDINGS.md) ·
[Architecture and controls](ARCHITECTURE.md)

- **Research I:** [audit](SCIENTIFIC_AUDIT.md) and
  [historical reproduction evidence](docs/reproducibility/research_i/README.md).
  Current fixed non-DC reruns are distinct from exact historical reproduction;
  the complete original source provenance remains unresolved.
- **Research II:** [theory and experiments](research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md),
  independently implemented. Numerical agreement is not statistical significance.
- **Research III v1.0.0:** consolidated locally; publication pending;
  separate from this software ZIP. Its exact computational reference remains
  CUDA-K `e1d23572cacbb345db090a229246a22f4ed42615`, not a later documentary commit.
  No scientific DOI or new research campaign is implied by software publication.

<details>
<summary>Preserved Research I/II reproduction commands</summary>

Use new, separate output directories and never overwrite preserved datasets.
These are optional reader instructions, not new executions or authorization to
run a scientific campaign during an editorial revision.

```bash
python tools/scientific_audit_experiments.py --output results/repeat-research-i --trials 500 --replicates 50 --seed 20260910
python research_ii/verify_theorems.py
python research_ii/research_ii_experiments.py --output results/repeat-research-ii --trials 240 --seed 20261126
```

Choose different directory names if those already exist.

</details>

## Validation and reproducibility

On the G07E-qualified checkpoint `4a989113ff256a71256f00a2d700c80867a831b8` (runtime 1.2.0), G07E was accepted **PASS WITH GAPS**: CPU **301 PASS / 4 SKIP** and CUDA **304 PASS / 1 SKIP**, including three real CUDA hardware tests. The previously qualified 1.2.1 archive and checkpoint `20ff3bc619a6fc326f7ab6bad8cca0a8fff7234e` achieved CPU **301 PASS / 4 SKIP**, CUDA **304 PASS / 1 SKIP**, and three real CUDA hardware tests passed. A clean installation and limited CPU/Qt smoke test were favorable. The author confirmed the desktop checklist; its exported file was not retained for independent verification. HTTP HEAD checks returned 47 final 200 responses and seven non-conclusive responses among 54 URLs. These results precede this editorial revision; software identity is assessed separately. The accepted observation and residual risk limits are recorded in [Known Issues](KNOWN_ISSUES.md).

The earlier 1.2.0 release-preparation suites comprised **283 cases each**:
**CPU 279 PASS / 4 SKIP / 0 FAIL**, **CUDA 282 PASS / 1 SKIP / 0 FAIL**.
The three hardware tests are included, not additional unique tests.
Release qualification preserved 256 CPU and 257 CUDA-environment deterministic
comparisons. Distribution verification established byte-identical GitHub,
Zenodo and qualified original assets, CRC and 255/255 manifest checks per copy,
and reconciliation of all 255 software files with the public Git tree.
These are recorded results, not newly executed tests or a certification of every
GPU, operating system, interactive OpenGL setup or future run.

Supported exporters record observed source identity, effective configuration,
environment/backend evidence and output hashes. Unknown provenance stays unknown.
An editorial description is not a native manifest. Keep emitted sidecars
unchanged: matching hashes establish byte integrity, not scientific completeness.
[Scientific provenance](ARCHITECTURE.md#scientific-provenance-sidecars)

<details>
<summary>Historical validation campaigns and their limits</summary>

The existing rectangular CUDA/local-entropy campaign included 140 independent
entropy cases, 290 CPU/GPU equivalence cases across 14 placements and 13 legacy
modes, and 16 targeted lifecycle processes. The author separately reported
CUDA-V 8/8 PASS on a real display. These finite, overlapping campaigns are not
summed as independent observations. CUDA-K consolidated that scope; it did not
introduce triangular CUDA or PAL GPU.

Before PAL, the triangular campaign recorded 254 tests (253 PASS, one expected
CUDA skip); 474 datasets, 820,209 comparisons and 474 roundtrips; another 67
geometric and 130 arithmetic configurations, 390 datasets and 1,431,684
comparisons in their stated categories. Rectangular comparisons covered 2,184
projections and 34 metric sets. Twenty-four fresh Qt processes observed no
crash, which is not universal stability evidence. Standard validation covered
four Draft 2020-12 schemas and 5,555 JSON documents; separate CSV descriptor
checks covered 1,842 datasets and 261,893 rows. These campaigns overlap.
[Preserved scope and limits](doc/triangular_geometry.md#capability-matrix-and-validation-scope)

The preserved 1.1.0 preparation ran 169 unittest cases in each of two existing
Linux CPU environments: 168 PASS and one actual-CUDA skip. Compileall and the
Research II verifier passed. Fixed non-DC Research I and Research II reruns
matched 11/11 and 4/4 relevant baseline CSVs per environment. These are not
historical studies using triangular or PAL features. Source-S desktop captures
provide separate observed Wayland/OpenGL evidence; offscreen tests alone do not.
[1.1.0 checklist](RELEASE_CHECKLIST_v1.1.0.md) ·
[Visual qualification](examples/release-1.1.0/VALIDATION.md)

The 1.1.0 documentation snapshot
`5335d72191458021145c5a6553dd81efc9d3fc67` supported the 205-file distribution,
privacy/link/CFF checks and repeated historical preservation. Subsequent 1.1.0
publication retained unresolved R08-08 with explicit author acceptance.
The prototype is outside current application scientific validation and is not
imported by its tests.

To run the established suite when independently required, rather than to
regenerate screenshots or claim new evidence here:

```bash
python -X faulthandler -m unittest discover -s tests -v
```

</details>

## Resources and known limitations

The default admission cap is **1024 MiB of estimated additional memory per
operation**. Checks compose persistent buffers and mutually exclusive work,
including bin-dependent entropy temporaries. Available memory, mapped cgroup
headroom and optional POSIX limits constrain admission where observable.
This is not a reservation or a universal RSS/OOM-free upper bound.
[Preventive memory policy](ARCHITECTURE.md#preventive-memory-policy)

Run operations sequentially, increase requests cautiously and verify interrupted
exports. Large Start/mode values can matter as much as grid size.

- **R08-08 HIGH/OPEN:** native crash not reproduced; root cause unknown.
- **General memory limitation OPEN:** accepted as a documented limitation,
  without universal memory, thread-safety or crash-freedom guarantees.
- The eager-tooltip defect and CUDA-ERRSTATE are CLOSED only in their documented
  scopes; PAL03-D01/D02 are CLOSED. These do not close the general risks.
- **Triangular CUDA DEFER; PAL GPU unsupported.**
- **J-UI-001** remains nonblocking with the effective-control guidance above.
- MainWindow Start is limited to **999,999**.
- No new Windows/macOS or interactive OpenGL qualification is claimed.
- Shared runtime state, export atomicity, memory estimates and incomplete
  historical Research I provenance retain their documented limitations.

[Known issues](KNOWN_ISSUES.md) ·
[Release scope](RELEASE_NOTES_v1.2.0.md) ·
[Triangular guide](doc/triangular_geometry.md) · [PAL guide](doc/palindromic_modes.md)

## Official release, immutable archives and citation

The official **1.2.0** release is
[Prime Grid Atlas v1.2.0 on GitHub](https://github.com/zampro79/prime-grid-atlas/releases/tag/v1.2.0),
with [Zenodo version DOI 10.5281/zenodo.24764621](https://doi.org/10.5281/zenodo.24764621).
The [concept DOI 10.5281/zenodo.24546972](https://doi.org/10.5281/zenodo.24546972)
identifies the official software family. The separate historical automated
GitHub archive is not the reference distribution for this release.

> zampro79. (2026). *Prime Grid Atlas* (Version 1.2.0) [Computer software].
> Zenodo. https://doi.org/10.5281/zenodo.24764621

Cite the version actually used. Published 1.1.0 retains DOI
[10.5281/zenodo.24573039](https://doi.org/10.5281/zenodo.24573039), date
27 November 2026; 1.0.0 retains
[10.5281/zenodo.24546973](https://doi.org/10.5281/zenodo.24546973).
No version DOI replaces another.

The immutable release source is commit
`84ddba25084b130ddfc9206d19c994316aa1c08a`, tag **v1.2.0**.
Its tree is `726d1b43bf6914f93927fe8bd4c3547aada25c01`.
The ZIP has 3,384,076 bytes and 255 files, SHA-256:

```text
146f4f60dc45fa76f7fa8d522dbb0cd52faa1a533bc2f1e37f31759c32e8b858
```

Post-release editorial changes on main must not be mistaken for changes to that
tag, its qualified ZIP or the scientific computation checkpoint. The current
[CITATION.cff](CITATION.cff) describes version 1.2.1;
[1.2.0 release-preparation documents](DISTRIBUTION_v1.2.0.md) and some manuals
retain their historical context.

The [historical editorial checksum index](EDITORIAL_SHA256SUMS) describes the
preserved 1.1.0 integration snapshot, not current main or the complete 1.2.0
release. It remains unchanged; do not silently regenerate it for a new README.
[Integration and provenance](examples/release-1.1.0/INTEGRATION.md)

## Licensing and authorship

Copyright (c) 2026 **zampro79**, original author of Prime Grid Atlas.

- [MIT](LICENSE): software and relevant preexisting documentation, examples,
  research and historical materials under their approved existing terms.
- [1.2.1 per-file licence scope](LICENSE_SCOPE_v1.2.1.md): authorized original scientific exposition and figures use CC BY 4.0, while software and eligible tools use MIT; third-party terms remain applicable.
- [Historical 1.2.0 CC BY 4.0 scope](LICENSE_SCOPE_v1.2.0.md): new original exposition in
  `doc/mathematical_foundations/`. Existing quoted PGA material retains MIT;
  third-party rights and attribution remain intact. These are complementary
  scopes, not alternative licences for the whole archive.
- Dependencies retain their own licences, including Qt/PySide6 terms.

[Contribution guidance](CONTRIBUTING.md) ·
[Attribution matrix](doc/mathematical_foundations/ATTRIBUTION_MATRIX.md) ·
[Italian release notes](RELEASE_NOTES_v1.2.0.it.md)
