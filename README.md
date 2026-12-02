# Prime Grid Atlas

**Local release candidate: 1.2.0 MINOR — unpublished. Published baseline: 1.1.0.**

The functional candidate adds a compact triangular geometry alongside the
rectangular laboratory. Its authorized candidate application version is **1.2.0**;
**1.2.0 is not published**. The
[triangular guide](doc/triangular_geometry.md) specifies its mathematics, modes,
metrics, controls, export contracts, examples and capability matrix.

Original author: **zampro79**.

Prime Grid Atlas is a desktop laboratory for experimental number theory. It maps
integers into finite grids, displays arithmetic subsets and compares measured
patterns with modular and randomized controls.

> **Known native crash risk:** R08-08 remains **HIGH / OPEN / NOT REPRODUCED /
> ROOT CAUSE UNKNOWN**. A crash can lose unsaved results or interrupt an export.
> Read [Known Issues](KNOWN_ISSUES.md) before relying on a run.

## Scientific scope

Visual patterns, rankings and heuristic scores are not proofs, discoveries or
automatic significance tests. Technical validation is not academic certification.
The [implemented research framework](RESEARCH.md) defines fields, metrics and
controls; [research findings](RESEARCH_FINDINGS.md) separate mathematical results
from finite experimental observations.

[Mathematical Foundations and Scientific Limitations](doc/mathematical_foundations/README.md): Classical mathematical foundations, scoped applications and scientific limitations; not Research IV.

## Screenshots and gallery

These authentic desktop captures were generated from application source
**S = eaf6c433722521c5f0dd6a6b07e112e643b5d05b**, runtime **1.1.0**.
They are demonstrations, not evidence of a new mathematical discovery.

![Prime-hit occupancy projected from a Linear 71 × 30 × 30 volume, Start = 1, across all 30 layers.](examples/release-1.1.0/01-prime-occupancy/interface.png)

![Actual OpenGL view of 6406 selected prime cells in the Cartesian volume; no subsampling.](examples/release-1.1.0/03-cartesian-3d/interface.png)

![Mean-centered binary occupancy FFT power, DC removed, displayed as log1p power; qualitative application view.](examples/release-1.1.0/04-fft/interface.png)

![Fourteen placements of one integer interval; descriptive geometric metrics relative to Linear, not a significance test.](examples/release-1.1.0/05-placement-comparison/interface.png)

See the [complete gallery](examples/release-1.1.0/GALLERY.md),
[local HTML gallery](examples/release-1.1.0/gallery.html),
[seven reproducible examples](examples/release-1.1.0/README.md),
[validation](examples/release-1.1.0/VALIDATION.md),
[actual provenance export](examples/release-1.1.0/07-provenance-export/README.md)
and [Known Issues](KNOWN_ISSUES.md). Coprimality, scan, viewports and the
OpenGL framebuffer are included in the separate gallery. FFT viewport images
are qualitative; the numerical matrix and native Matplotlib export are supplied.
A later documentation commit D does not replace S in the original manifests.

## Project Origins

Prime Grid Atlas originated from a discussion at my local chess club on a Friday evening in October 2025.

Observing several stacked vinyl tournament chessboards led to a discussion about playing chess across multiple levels and identifying each square through three-dimensional coordinates.

This inspired the idea of arranging integers across successive numerical grids and cumulatively projecting prime-number occurrences along the Z-axis.

The first implementation was Celle Primi — livelli Z (V0.10), a small Python/Tkinter application whose original source is preserved in this repository.

[Read about the project's origins](history/README.md).

![Contemporary capture of Celle Primi V0.10: original Italian interface and cumulative prime-hit overlay.](history/celle_primi_v0.10/screenshots/02-cumulative-overlay.png)

## Features

- **Rectangular:** the existing XY/XZ/YZ, fourteen placements, scan, FFT,
  randomized controls and 3D paths remain available under their known limits.
- **Triangular candidate:** odd positive X, independent Y/Z, compact valid cells,
  CPU/Linear, fifteen arithmetic modes, XY layers/accumulated hits/frequencies
  and fixed logical-row XZ sections. No triangular YZ, CUDA, alternate placement,
  scan, FFT, random/spatial metrics or 3D is implemented.
- Separate triangular CSV/configuration/metrics/provenance bundles and paired
  illustrative viewport PNGs; namespace 1.0 is distinct from application SemVer.

The following established rectangular features are preserved:

- Prime families, coprime and arithmetic controls, residues, divisor counts,
  Möbius values and GCD diagnostics.
- XY/XZ/YZ slices, accumulated hit maps, gradients, entropy and 2D FFT.
- Fourteen placements, descriptive parameter scans and Cartesian/spherical 3D.
- Native CSV/configuration/PNG exports and provenance sidecars on supported paths.
- Defensive cache copies and preventive operation-local memory budgets.
- NumPy CPU computation and optional CuPy routing; the planned 1.2.0 candidate
  has scoped real-hardware CUDA qualification on RTX 5060 Laptop. See the
  [backend matrix and qualified environment](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate);
  PAL GPU is unsupported and triangular CUDA remains DEFER.

## Mathematical framework

For **Rectangular** zero-based coordinates, Linear placement uses
`n(x,y,z) = Start + x + X*y + X*Y*z`, with arrays shaped `(Z,Y,X)`.

| Plane | Step along the accumulated axis | Matrix shape |
|---|---:|---|
| XY | X*Y | (Y,X) |
| XZ | X | (Z,X) |
| YZ | 1 | (Z,Y) |

`gcd(base, step) = 1` defines modular admissibility, not primality; exceptional
primes dividing the step require separate treatment. The application random
control fixes occupancy, randomizes positions over the full plane and resamples
positive hits with replacement. It is not coprime-conditioned or exact-histogram.
See [RESEARCH.md](RESEARCH.md) and [ARCHITECTURE.md](ARCHITECTURE.md) for details.

For **Triangular**, nearest-half-up odd row widths define capacity `N=sum(widths)`;
the total is `T=Z*N`. Linear mapping is `Start + k*N + row_offset[r] + c` over
valid cells only. Canvas padding is excluded from all scientific denominators.
Natural `X=2*Y-1` has `N=Y*Y`; generalized X and Y remain independent. See the
[canonical formula and degenerate cases](doc/triangular_geometry.md#canonical-valid-domain).

## Installation

Use a compatible existing Python environment or create a local environment for
a new installation. Commands below use relative paths; dependency installation
is a reader action.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Use the appropriate relative activation command for another shell. Recorded
validation uses Linux/Python 3.14.10; other platforms are not validated by API
simulations. A desktop is required for interactive use and OpenGL for 3D.
The optional CUDA profile is [requirements-gpu-cuda12.txt](requirements-gpu-cuda12.txt).
Requested GPU mode is not proof of actual GPU execution; inspect backend status.

## Quick start

Begin with a small grid and select **CPU**. Record dimensions, Start, mode and
parameter, placement and parameter, plane, depth, overlay and the complete
configuration. Keep native exports and sidecars together in a new output directory.
The [software manual](doc/software_manual.md) describes the interface.

For the triangular candidate, enter an odd X, choose Geometry → Triangular,
then independent Y/Z and CPU. Supported views are Classic, Heatmap and Normalized
heatmap. Generic unsupported view/GPU choices are refused/restored with a status
message or CPU-only label (J-UI-001); read the effective controls and provenance.
Use the three triangular export/configuration Actions after drawing a valid
current result. The [worked examples](doc/triangular_geometry.md#small-reproducible-examples)
write only to fresh temporary directories.

## Reproducible examples

The [seven demonstrations](examples/release-1.1.0/README.md) cover prime
occupancy, coprimality, Cartesian 3D, FFT, placement comparison, scan and
[scientific provenance](examples/release-1.1.0/07-provenance-export/README.md).
They include full configurations, seed policy, observed environment/backend,
source S, numerical results, authentic images, native sidecars and checksums.
They are separate from Research I/II. Reproduction uses a clean checkout of S
and separate diagnostic output; original evidence is not overwritten. See
[the integration/provenance record](examples/release-1.1.0/INTEGRATION.md).

## Research I and Research II

- [Research I audit](SCIENTIFIC_AUDIT.md) and
  [historical reproduction evidence](docs/reproducibility/research_i/README.md).
- [Research II theory and experiments](research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md).

Current fixed non-DC Research I reruns are distinct from exact historical
reproduction; the complete original source provenance remains unresolved.
Use new, separate output directories, never the preserved datasets:

```bash
python tools/scientific_audit_experiments.py --output results/repeat-research-i --trials 500 --replicates 50 --seed 20260910
python research_ii/verify_theorems.py
python research_ii/research_ii_experiments.py --output results/repeat-research-ii --trials 240 --seed 20261126
```

Choose new directory names if those already exist. Research II is independently
implemented. Numerical agreement does not establish statistical significance.

## Scientific provenance

Supported exporters record observed source identity, effective configuration,
environment, backend evidence and output hashes. Unknown provenance remains
unknown. A documentation summary is not a native manifest; preserve emitted
sidecars unchanged. Hashes establish byte integrity, not scientific completeness.
See [the architecture](ARCHITECTURE.md#scientific-provenance-sidecars).

## Resource management

The default cap is **1024 MiB of estimated additional memory per operation**.
Checks compose persistent buffers and mutually exclusive work, including
bin-dependent entropy temporaries. Available memory, mapped cgroup headroom and
optional POSIX limits constrain admission where observable. This is not a
reservation or universal upper bound; see [memory policy](ARCHITECTURE.md#preventive-memory-policy).

The author accepted the general memory risk as an **OPEN documented limitation**
for planned 1.2.0, without universal RSS/OOM-free/thread-safety guarantees. The
specific eager-tooltip defect is CLOSED; it does not close the general risk.
Run operations sequentially, increase requests cautiously and verify interrupted
exports. Large Start/mode values can matter as much as grid size.

## Validation

The later CUDA-04 campaign validated the existing rectangular CUDA routes and
local-entropy compatibility correction: 140 independent entropy cases, 290
application CPU/GPU equivalence cases across 14 placements and 13 legacy modes,
and 16 targeted lifecycle processes. The CUDA environment ran 283 tests
(282 PASS, one justified skip); the CPU environment ran 283 (279 PASS, four
justified skips). The author separately reported CUDA-V **8/8 PASS** on a real
display, approving the backend and entropy correction with no observations.
These finite, overlapping campaigns are not summed as unique observations or
certification of every NVIDIA GPU. Final consolidation is reserved for CUDA-K;
1.2.0 is not published. See the [qualified scope and limits](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate).


For the functional triangular candidate, STEP 14J recorded 254 tests (253 passed,
one expected CUDA skip); repeated 474 datasets/820,209 comparisons/474 roundtrips;
and new 67 geometric plus 130 arithmetic configurations, 390 datasets and
1,431,684 additional comparisons across the stated categories. Rectangular
comparisons covered 2,184 projections and 34 metric sets. Twenty-four targeted
fresh Qt processes observed no crash; this is not universal stability evidence.
STEP 14J-G standard-validated four Draft 2020-12 schemas and 5,555 JSON documents;
the separate CSV descriptor checks covered 1,842 datasets/261,893 rows. These
campaigns overlap and must not be added as unique scientific observations.
Details and limits are in the [candidate guide](doc/triangular_geometry.md#capability-matrix-and-validation-scope).

The records below describe the preserved **1.1.0 release preparation**, not a
new claim that those historical studies used triangular functionality.

```bash
python -X faulthandler -m unittest discover -s tests -v
```

The STEP 10R preparation working tree completed 169 tests in each existing Linux CPU
environment: 168 passed and one real-CUDA test skipped. Fresh Research I fixed
non-DC and Research II reruns matched 11/11 and 4/4 relevant baseline CSVs in each
environment; compileall and the Research II verifier also passed. These checks
apply to the observed source hashes and environments; source and artifact acceptance checks are documented in the
[1.1.0 checklist](RELEASE_CHECKLIST_v1.1.0.md).
The integrated desktop evidence identifies S and its actual Linux Wayland/driver
environment; see [visual validation](examples/release-1.1.0/VALIDATION.md). No CUDA
or general thread-safety certification is claimed. The historical prototype is
not imported by current application tests and is outside this scientific validation.
STEP 10R.4 repeated both full suites and the Research II verifier, recalculated
only the demonstration examples on a clean S checkout, and checked the preserved
Research I/II outputs without regenerating those studies. The
[integration checksum index](EDITORIAL_SHA256SUMS) covers the integrated assets
and updated documents, excluding the index itself; it is not a complete-distribution checksum.

That editorial index belongs to the preserved 1.1.0 integration snapshot. It is
not a checksum of the new uncommitted candidate documentation. Candidate
distribution/checksum metadata must be prepared in the separately authorized
release phase; the historical index is not silently rewritten here.

STEP 10R.6 validated the complete 205-file distribution from documentation
commit D = 5335d72191458021145c5a6553dd81efc9d3fc67, including full-distribution
privacy, local links and the current CFF schema. Both existing Linux CPU
environments passed 169 tests (168 passed, one CUDA skip), compileall and the
Research II verifier; fresh Research I/II reruns matched 11/11 and 4/4 baseline
CSVs respectively. This validation does not resolve R08-08. The author
explicitly accepted that residual risk for publication in STEP 10R.9; that
step did not authorize publication.

## Known issues

For planned 1.2.0 the author conditionally accepted **R08-08 HIGH/OPEN**, the
general **OPEN** memory limitation and a documentation note for **J-UI-001**.
The risks are not closed or downgraded; publication remains unauthorized.

Read [KNOWN_ISSUES.md](KNOWN_ISSUES.md), including R08-08, platform/CUDA limits,
shared runtime state, export atomicity, memory estimates and incomplete historical
Research I provenance. See also [release notes](RELEASE_NOTES_v1.1.0.md).

## Citation

[CITATION.cff](CITATION.cff) identifies the **unpublished 1.2.0 candidate**, author
**zampro79**, without an unassigned DOI or publication date. Cite the version
actually used and retain its file manifest. The published **1.1.0** retains DOI
**10.5281/zenodo.24573039** and citation date **2026-11-27**.

The original publication remains:

> zampro79. (2026). *Prime Grid Atlas* (Version 1.0.0) [Computer software].
> Zenodo. https://doi.org/10.5281/zenodo.24546973

That version DOI identifies **1.0.0 only**. Concept DOI
[10.5281/zenodo.24546972](https://doi.org/10.5281/zenodo.24546972) identifies the
version family; it is distinct from both version-specific DOIs. The
1.1.0 DOI does not replace the 1.0.0 DOI. See [ZENODO.md](ZENODO.md).

## License and authorship

Copyright (c) 2026 **zampro79**, original author of Prime Grid Atlas.
[MIT License](LICENSE) applies to software and relevant legacy materials.
New ICR exposition is CC BY 4.0 with legacy quotations retaining MIT; see
[license scope](LICENSE_SCOPE_v1.2.0.md). Dependencies retain their own licenses, including Qt/PySide6 terms. See [CONTRIBUTING.md](CONTRIBUTING.md). Publication requires a separate
explicit author decision.

## Palindromic modes in the unpublished candidate

The [palindromic guide](doc/palindromic_modes.md) documents the two decimal
populations, fifteen-mode catalog (5/5/5), CPU/Auto policy, resource limits,
rectangular FFT qualification and current-result export protections. These
additions do not change the published 1.1.0 release or Research I/II.

## Local 1.2.0 release preparation

See [English release notes](RELEASE_NOTES_v1.2.0.md),
[note italiane](RELEASE_NOTES_v1.2.0.it.md),
[release gates](RELEASE_CHECKLIST_v1.2.0.md),
[distribution identity](DISTRIBUTION_v1.2.0.md) and
[complementary license scopes](LICENSE_SCOPE_v1.2.0.md).
ICR corpus runtime-1.1.0 statements identify the frozen documentary snapshot;
the corpus remains byte-identical. Research III v1.0.0 is locally consolidated,
unpublished, separate from the software ZIP, with exact computational reference
CUDA-K e1d23572cacbb345db090a229246a22f4ed42615.
