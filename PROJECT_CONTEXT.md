# Prime Grid Atlas — project context

## Current decision — local 1.2.1 candidate

G07E PASS WITH GAPS was accepted on checkpoint `4a989113ff256a71256f00a2d700c80867a831b8`. LIF-01 is CLOSED only for that qualified correction, with accepted limitations; R08-08 remains HIGH / OPEN, ROOT CAUSE NOT ESTABLISHED. The published software baseline is 1.2.0 (DOI 10.5281/zenodo.24764621); this 1.2.1 integration is local and unpublished, its version DOI 10.5281/zenodo.24875413 is reserved pending publication, and runtime reports 1.2.1 after authorized mechanical alignment. SCI-DOC-05 selected 59 files; SCI-DOC-06 integrates them locally and its READY WITH LIMITATIONS result was accepted. SCI-DOC-01, SCI-DOC-02 and SCI-DOC-03 were PASS WITH LIMITATIONS; OCTET-04R and OCTET-04E were PASS WITH LIMITATIONS; SCI-DOC-04 prepared a candidate and SCI-DOC-05 is READY WITH LIMITATIONS. SCI-DOC-06 is an accepted local integration, not distribution qualification or publication. Research III remains suspended and independently unpublished; the full package and PDFs remain excluded. Feature freeze remains. The historical sections below retain their original decision context and are not current publication status.

## Purpose and scope

Prime Grid Atlas is a desktop environment for experimental mathematics: it places consecutive integers in finite volumes, selects arithmetic subsets, visualizes slices and accumulated occupancy, and compares descriptive metrics against explicit controls. The current local runtime is `1.2.1`; this candidate is not yet published. The first official release was `1.0.0` and `1.2.0` is published. See [VERSIONING.md](VERSIONING.md) for the project's version convention.

The central research question is:

> How much of the apparent geometry of prime numbers under a chosen spatial embedding is explained by modular admissibility, coprime residue classes, embedding geometry, and finite sampling, and what measurable residual structure remains after controlled baselines are considered?

This is a question, not an established result. The program computes prime masks with sieves; it does not establish a new prime-generating formula, distribution law or proof that visual patterns represent new arithmetic structure.

## Reading route and evidence

- [Mathematical foundations and scientific limitations](doc/mathematical_foundations/README.md): qualified classical results, negative results, conjecture statuses and source scope; not Research IV.

- [AGENTS.md](AGENTS.md): operating rules, approval boundaries and impact checklist.
- [ARCHITECTURE.md](ARCHITECTURE.md): actual data flow, module contracts, metric inputs, export dependencies and test routes.
- [RESEARCH.md](RESEARCH.md): existing description of the implemented methodology.
- [SCIENTIFIC_AUDIT.md](SCIENTIFIC_AUDIT.md): Phase I exact cases, experiments and findings at the audited snapshot.
- [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md): concise public synthesis of Phase I and Phase II.
- [research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md](research_ii/PRIME_GRID_ATLAS_RESEARCH_II.md): Phase II analytical theory and experiments.
- [VERSIONING.md](VERSIONING.md): project compatibility policy and version approval procedure.
- [ZENODO.md](ZENODO.md): verified v1.0.0 archive, DOI distinction, integrity evidence and future-version procedure.
- [BOOTSTRAP_REPORT.md](BOOTSTRAP_REPORT.md): file-by-file review, discrepancies, version inventory and bootstrap validation.

**Documentation describes intent. Code and tests establish current behavior.** Read the relevant implementation rather than inferring behavior from names such as “projection”, “structural” or “Protocol-valid”. Record disagreements before proposing changes.

The [manual](doc/software_manual.md) describes interaction but has known qualifications listed in the bootstrap report. The [30p protocol](doc/research_protocol.md) includes proposed experiments, not only available features. Files in `doc/archive/` are historical papers; `doc/evidence/` contains historical illustrations. `docs/scientific_audit/` contains recorded audit experiments, not an automatically refreshed benchmark. English is the current documentation language; `.it.md` files preserve Italian originals. Preserve historical evidence and its provenance.

## Core concepts

The functional candidate `c755c1095862cd23bea850275ae78b435c0773b0` adds the
[compact triangular domain](doc/triangular_geometry.md) without changing the
published 1.1.0 baseline. STEP 14L authorized the then-unpublished 1.2.0 MINOR candidate, subsequently published. Its odd-X,
independent Y/Z, CPU/Linear scope has separate metrics/export contracts and no
triangular random/spatial/FFT/3D/scan features. The table and rectangular formulas
below describe the established rectangular path; do not apply `XYZ`, `XY` steps
or its random baselines to the triangular valid domain `N=sum(row widths)`.

The author accepted R08-08 HIGH/OPEN conditionally, the OPEN general memory
limitation and documentary handling of J-UI-001 for planned 1.2.0. Those decisions
do not close risks or authorize publication. Research I/II and historical evidence
remain immutable; Research III is separate and not completed by these features.

| Concept | Current meaning |
|---|---|
| Volume | Consecutive int64 integers in an array of shape `(Z,Y,X)`, plus a Boolean selection of the same shape |
| Numerical modes | 15 modes: five Prime research, five Scientific controls, five Modular diagnostics; four diagnostics also produce scalar fields |
| Slice | One selected depth in XY, XZ or YZ |
| Multilayer overlay | Inclusive count of selected entries from depth 0 to k along the orthogonal axis; alive means count > 0 |
| Coprime structure | The mask `gcd(base, step)==1`; modular admissibility, including explicit exceptional prime divisors outside the mask |
| Random control | Fixed alive-cell count, uniform distinct positions, positive hits sampled with replacement; not a coprime-conditioned or exact-histogram null |
| Placement | One of 14 arrangements of the same volume interval; geometric comparison changes arrangement while fixing experiment parameters |
| Metrics | Occupancy, entropy, entropy-threshold edges, FFT fractions/entropy and heuristic scores; no automatic statistical significance |
| Module scan | Primes/Linear over all requested X/Y pairs at fixed Z and full orthogonal depth, sorted by structural score |
| 3D | Cartesian points or fixed/rotating equal-area spherical cells; a rendering transform, not a different arithmetic or spectral model |

## Core mathematical model

Verified in `atlas_engine.build_volume` and `tests/test_linear_embedding.py`: for Linear placement and zero-based indices,

$$n(x,y,z)=Start+x+Xy+XYz,$$

$$\Delta_x=1,\qquad\Delta_y=X,\qquad\Delta_z=XY.$$

For a fixed XY position,

$$n_z=a+zM,\qquad a=Start+x+Xy,\qquad M=XY.$$

This describes the supported integer range, not arbitrary int64 overflow. Negative values are permitted but never classified as prime. The complete volume interval is `[Start, Start+XYZ-1]` when representable.

| Plane | Rows, columns | Accumulated axis | Linear step |
|---|---|---|---|
| XY | Y, X | z | XY |
| XZ | Z, X | y | X |
| YZ | Z, Y | x | 1 |

The base is the first term along that axis. The identity `gcd(a+j·step,step)=gcd(a,step)` explains the control. If the common divisor is greater than one, a prime term can only be that divisor itself, if it is prime. Coprimality is not a finite-depth prediction. YZ has an all-true control because its step is 1.

Fixed planar placements retain the vertical step XY but alter planar progressions; 3D helix can also change the vertical progression. `overlay_metrics` explicitly requires Linear. A complete-volume permutation need not preserve the subset seen in a slice or the counts aggregated in another plane.

## Field identity matters

Keep integers, Boolean selections, hit counts, normalized hits and arithmetic scalar slices separate. `projection` returns both a slice and cumulative hits even when overlay is off. Non-overlay analytical views of selection modes can analyze integer values. Scalar diagnostics keep current-slice values even when overlay is on. FFT selection views and scan FFT binarize occupancy; placement comparisons use selection/hits even for scalar modes.

Consequently, the same mode, palette or image title does not establish that two views measure the same field. See the field-routing table in [ARCHITECTURE.md](ARCHITECTURE.md).

## Scientific caution and current limits

Use **IMPLEMENTED**, **OBSERVED**, **HYPOTHESIZED** and **PROVEN** explicitly. A large difference from one baseline does not establish a new prime property or statistical significance. Structural score is beauty minus the uniform-null mean, and can retain modular effects. Residual norms mix unstandardized quantities. Finite depth, density, aspect ratio, boundary handling and selection of scan maxima affect interpretation.

The Phase I audit records a fixed scalar-FFT cache corruption bug and three then-open expectations. Release preparation resolved spectral-entropy reflection invariance, int64 interval rejection and cached safety-limit enforcement with ordinary regression tests. The later CUDA-04 campaign supplies scoped actual-hardware equivalence for the
existing rectangular routes on RTX 5060 Laptop; CUDA-V separately records
author display acceptance (8/8). Offscreen Qt does not validate interactive
OpenGL, and this campaign is not universal hardware certification. See the
[qualified backend scope](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate).
CUDA-03 application changes remain metrics.py and its local-entropy test,
not yet committed; CUDA-D changes documentation only. Final consolidation is
reserved for CUDA-K, not publication. PAL GPU is unsupported; triangular CUDA
DEFER; R08-08 HIGH/OPEN and the general memory budget OPEN are preserved.

## Working and publication context

Run commands from this project directory. It is a source application with flat local imports, not an installable package: no `pyproject.toml`, setup metadata or dedicated test-configuration file exists in the inspected project tree. The repository includes `.github/workflows/cpu-tests.yml`, which runs the CPU test suite and the Phase II identity verifier on Python 3.11 and 3.12. This workflow does not validate CUDA, interactive OpenGL or unlisted environments. The application starts with `python main.py`; NumPy suffices for numerical headless use, while desktop/plotting dependencies are declared in `requirements.txt`.

Use the repository root reported by `git rev-parse --show-toplevel`; do not rely on machine-specific paths. Local `results/` are ignored/untracked. Earlier audit statements about tracked results describe a former parent repository, not the current index. Preserve those outputs and inspect Git status before staging. The public author and copyright holder are `zampro79`; the project is licensed under MIT.

## 1.1.0 source and publication identity

The author-approved title is **Integrity, Reproducibility & Reliability Update**.
Source S is eaf6c433722521c5f0dd6a6b07e112e643b5d05b. The approved
[visual examples](examples/release-1.1.0/README.md) and
[historical prototype archive](history/README.md) are preserved in documentation
commit D = 5335d72191458021145c5a6553dd81efc9d3fc67. Original source-S metadata and
capture timestamps are preserved. The historical source is MIT by explicit
author approval, unsupported, and outside the current engine and scientific
validation. Preparatory bab02ccf/runtime 1.0.0 files remain preserved outside
the public tree. Version 1.1.0 is identified by DOI 10.5281/zenodo.24573039
and author-authorized citation date 2026-11-27 in the existing Zenodo series.
STEP 10R.9 recorded the author’s publication-risk acceptance for R08-08; that
step did not authorize publication. R08-08 stays HIGH/open with unknown cause;
consult [Known Issues](KNOWN_ISSUES.md), the
[release notes](RELEASE_NOTES_v1.1.0.md) and
[version checklist](RELEASE_CHECKLIST_v1.1.0.md). Do not relabel the original
publication or the preparatory bab02ccf/runtime 1.0.0 artifacts.

## PAL candidate extension

The pre-PAL functional checkpoint above remains historical. The current candidate
is documentation base `5abf339316fb404cbb4e9189d72d283ed39a583b` plus the uncommitted
PAL-02/PAL-03-C implementation. [PAL contracts](doc/palindromic_modes.md) cover
the two Boolean populations and their scope. No scientific definitions, runtime
version or published Research I/II results are changed.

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
