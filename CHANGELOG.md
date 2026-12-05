# Changelog

## 1.2.1 — Maintenance & Scientific Documentation Release

Version DOI: 10.5281/zenodo.24875413. Runtime version: 1.2.1.

### Fixed

- Bind scan worker/thread callbacks and cleanup to an explicit generation, guard restarts, and keep cooperative cancellation metadata consistent; LIF-01 closed only on the qualified checkpoint. R08-08 remains HIGH/OPEN with unknown cause.

### Validation and limitations

- G07E PASS WITH GAPS on `4a989113ff256a71256f00a2d700c80867a831b8`; the previously qualified 1.2.1 archive at `20ff3bc619a6fc326f7ab6bad8cca0a8fff7234e` recorded CPU 301 PASS/4 SKIP, CUDA 304 PASS/1 SKIP, three real hardware tests PASS, and favorable clean-install and limited CPU/Qt smoke checks. The author confirmed the desktop checklist; its export was not retained for independent verification. HTTP HEAD checks yielded 47 final 200 responses and seven non-conclusive responses. These observations preceded this editorial revision; finite, scoped results do not prove universal stability.

### Documentation

- Include the authorized Scientific Companion, modular-octet notes and figures, scientific registers, selected evidence and independent verifiers, and Research III descriptive cards. Per-file licensing, historical provenance, conditional results and exclusions remain explicit; Research III is not independently published. See [licence scope](LICENSE_SCOPE_v1.2.1.md).

## 1.2.0 — Published release (historical preparation record)

Published software 1.2.0 is identified by DOI 10.5281/zenodo.24764621. The following text preserves the historical preparation scope; its earlier candidate status did not itself authorize publication. Historical outputs
retain their producer versions. STEP 14L-R aligns one export-version assertion
by one byte, without changing test logic or computational behavior.

### Added

- Palindromic Numbers and Palindromic Primes: direct decimal generation, exact
  integer construction, existing CPU primality and preventive resource checks;
  catalog organized into three groups of five, legacy names unchanged.

- Canonical compact triangular geometry with positive odd X, independent Y/Z,
  nearest-half-up row widths, exact Linear mapping and valid-cell masks.
- All fifteen arithmetic modes on CPU, XY layers/accumulated hits
  and frequencies, fixed-logical-row XZ sections, and approved compact metrics.
- Separate namespace-1.0 configuration, CSV, metrics and provenance bundles;
  optional associated illustrative PNG/visual descriptor; configuration replay.
- GUI geometry controls, centralized invalid-state handling, compact scientific
  metric presentation, and triangular export/configuration Actions.

### Fixed

- Restore existing rectangular CUDA local entropy without `cupy.errstate`;
  safe zero-probability logarithms preserve Shannon definitions, p=count/9,
  replicated 3×3 boundaries and the unchanged scientific contracts. This is
  a compatibility correction, not the introduction of CUDA into PGA.
- Qualify the isolated CUDA 12.9/CuPy 14.1.1 environment on RTX 5060 Laptop:
  CUDA-04's 140 entropy cases and 290 application equivalence cases; suite CUDA
  282 PASS/1 skip and CPU 279 PASS/4 skips out of 283 each; original hardware
  group 3 PASS/0 skip, Save FFT GUI and 16 lifecycle processes. CUDA-V author
  display review reported 8/8 PASS with no observations. Overlapping campaigns
  are not summed as unique checks; no universal GPU or thread-safety claim.
  Four legacy classifiers use GPU, nine remain CPU with eligible GPU metrics;
  PAL GPU unsupported, triangular CUDA DEFER. R08-08 HIGH/OPEN and general
  memory-budget OPEN remain. CUDA-K consolidated the frozen functional checkpoint
  e1d23572cacbb345db090a229246a22f4ed42615; release consolidation requires separate authorization.
  See the [qualified environment, benchmark and limits](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate).

### Improvements and identified corrections

- PAL-03-C: precise FFT dependency diagnostics; neutral invalid canvas, stale
  tooltip/metric/export invalidation, late-result discard and valid-draw recovery.

- On-demand tooltips; accounting of both mapping buffers; release of full scalar
  layers during XZ section construction; progressive 64 KiB export writer.
- Corrected identified ScanWorker destruction ordering, safe export cancellation
  and close handling including before the first timer tick, and stale-result
  protection. These corrections do not establish resolution of R08-08.
- Responsive sidebar/neutral invalid canvas and explicit completed versus
  running/failed/cancelled artifact contracts and byte-integrity verification.

### Compatibility and limitations

- PAL supports all 14 rectangular placements and triangular Linear; CPU and
  explicitly CPU-backed Auto only. No PAL GPU or triangular FFT. High Start
  sieve cost, non-immediate cancellation and general memory limits remain.
- Namespace 1.0 adds two mode identifiers; old readers may reject them. No
  changed published formats or new prime-specific statistical interpretation.
- PAL-04-E qualification:277 tests/275 PASS/2 justified skips,390 byte-identical
  legacy comparisons,32 fresh Qt processes,Save FFT GUI3/3 and233/233 candidate
  files identical. Overlapping campaigns are not summed as unique checks.

- Rectangular 1.1.0 formats, placements, backend routing and Research I/II artefacts
  are preserved. Existing demonstrations retain their original source identity.
- R08-08 remains HIGH/OPEN; the author conditionally accepted its residual risk.
  The general memory budget remains OPEN as an accepted documented limitation,
  not a universal RSS/OOM-free guarantee. T14-GUI-MEM-01 is CLOSED only for tooltips.
- J-UI-001 is handled by the approved documentation note; generic incompatible
  choices are refused/restored, with no GUI correction implied by these notes.
- Triangular CUDA is DEFER; YZ, alternate placement, scan, FFT, random/spatial
  metrics and 3D are not implemented. No availability date is promised.
- Finite Linux CPU/offscreen validation is not a mathematical theorem or a
  guarantee across platforms, native rendering or concurrent jobs.

See the [candidate guide](doc/triangular_geometry.md) for full contracts, examples
and non-overlapping interpretation of validation campaigns, and
[Known Issues](KNOWN_ISSUES.md) for precautions. No new Research III result or
previous-repository integration is part of this candidate documentation.

### Documentation and distribution

- Preserve the 15 qualified Mathematical Foundations and Scientific Limitations
  documents; they are not Research IV, peer review or certification of originality.
- Prepare bilingual release notes, explicit licensing boundaries and reproducible
  local source packaging; Research III v1.0.0 remains separate and unpublished.
- Preserve namespace 1.0, metric contract 14GB-1 and historical release identities.

## v1.1.0 — Integrity, Reproducibility & Reliability Update

Version DOI: **10.5281/zenodo.24573039**. Author-authorized citation date:
**2026-11-27**.

### Added

- Standard-library scientific provenance manifests with observed source identity,
  configuration, environment, backend evidence, output hashes and completeness.
- Persistent Research I reproducibility evidence, A/B/C/D manifests, source
  hashes, isolated legacy-normalization procedure and CSV comparison tooling.
- Configurable preventive memory budgets with host/device estimates and
  operation-local admission before heavy allocations.
- Regression tests for cache isolation, export provenance, memory composition,
  scalar LRU tracking, cgroup detection and simulated portability limitations.

### Fixed

- Isolate public arrays from internal caches through defensive copies, including
  the CPU sieve, volumes, scalar fields and projections.
- Keep the last successful data, viewport, metrics and provenance together after
  handled render failures; prevent completed exports before any valid result.
- Preserve placement-comparison scientific configuration across later UI edits;
  include memory_policy.py in observed source identity.
- Compose cold/warm cache allocations, retained buffers and entropy-bin-dependent
  NumPy temporaries; preserve scalar LRU tracking including cached None entries.
- Resolve applicable cgroup v1/v2 mounts and hierarchical limits; retain zero
  headroom at exhausted limits and make resource/RLIMIT_AS detection optional.
- Improve handled-export consistency while preserving existing output formats.

### Known limitations

- R08-08 remains HIGH / OPEN / NOT REPRODUCED / ROOT CAUSE UNKNOWN. A native
  SIGSEGV was observed during Qt object destruction; no causal component has
  been established. See [KNOWN_ISSUES.md](KNOWN_ISSUES.md).
- Real CUDA, non-Linux platforms and thread safety are not validated. Memory
  estimates and multi-file crash atomicity have limits; historical Research I
  source provenance remains incomplete.
- Source-S 1.1.0 screenshots and examples are integrated in commit D. STEP
  10R.6 completed full-distribution privacy/CFF validation and fresh 11/11
  Research I plus 4/4 Research II CSV baseline comparisons in both CPU
  environments. Original v1.0.0 datasets, manifests, tag, DOI and release notes
  remain preserved. Metadata finalization does not change scientific formulas,
  schemas or dependencies.

## v1.0.0 — first official release

No public release date or earlier release history is asserted here.

### Existing capabilities included

- PySide6 tabs for 13 numerical modes, XY/XZ/YZ slices and accumulated overlays.
- Fourteen placements and geometric comparisons against Linear.
- Entropy, gradient and FFT views; observed/coprime/random module scans.
- NumPy CPU operation and optional CuPy CUDA computation with fallback.
- Cartesian and fixed/rotating spherical OpenGL views with an internal observer.
- Runtime configuration and CSV/JSON/PNG exports, including 22 scan heatmaps.

### Release preparation

- Public README, implemented-methodology reference, contribution guide, citation metadata, portable configuration, ignore rules and publication checklist.
- Established `1.0.0` as the first official application version; historical exports remain unchanged.
- Captured scan and placement-comparison configuration at run start to prevent later UI edits from changing export provenance; scan metadata now includes version, Start and run status.
- Removed one unused engine import; numerical formulas and algorithms preserved.
- Marked draft-only research proposals and historical evidence explicitly; repaired links to unavailable sibling datasets.

### Added

- Persistent agent instructions, project context, architecture and versioning policy.

### Fixed

- Prevent scalar FFT display from modifying cached arithmetic fields (scientific audit C1; implemented before the documentation bootstrap).
- Reject int64 interval and prime-family partner overflow before array arithmetic.
- Recheck the configured volume safety limit even when a cached volume exists.
- Normalize spectral entropy by the fixed non-DC support size, restoring reflection invariance; earlier audit CSV values use the former definition.
- Reject nonpositive randomized-baseline trial counts and unsupported projection planes.
- Evaluate nonconstant one-dimensional FFT fields instead of returning degenerate zero metrics.
- Reject non-finite scientific configuration weights and thresholds.
- Record requested and runtime backend policy separately in scan/comparison provenance.

Public author and copyright holder set to `zampro79`; MIT license and verified
repository URL added for the v1.0.0 public release candidate.

### Documentation maintenance

- Added the verified Zenodo v1.0.0 DOI, concept DOI, citation, archive integrity
  record and a non-duplicating procedure for future Zenodo versions.
