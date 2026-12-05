# Known Issues — 1.1.0 baseline and planned 1.2.0 candidate

This document is the author-approved risk reference for the local 1.2.1 release candidate; historical sections retain their original scope.

## Candidate risk register — SCI-DOC-06

| ID | Status and scope | Evidence / remaining limitation |
|---|---|---|
| LIF-01 | **CLOSED — FIX VERIFIED ON QUALIFIED CHECKPOINT**, not retroactively on published 1.2.0 | Generation-bound cleanup and cancellation qualified on `4a989113ff256a71256f00a2d700c80867a831b8`. Accepted limits include unobserved controlled CUDA cancellation, programmatic geometry reachability, partial-metadata export not specifically exercised, inferred wait return, incomplete C++ destruction observation, sampled monitoring and natural late callbacks not exhaustive. |
| R08-08 | **HIGH / OPEN — ROOT CAUSE NOT ESTABLISHED** | No causal link to LIF-01 has been established; no universal crash-freedom claim or certified workaround. |
| General memory budget | **OPEN** | Estimates and monitoring do not provide a universal process or GPU memory bound. |
| Triangular CUDA / PAL GPU | **DEFERRED / UNSUPPORTED** | No support inferred from rectangular GPU qualification. |

Accepted residual risks include CUDA cooperative cancellation not separately exercised in controlled D-04, close inside the active cleanup callback not isolated, and naturally late callbacks not exhaustive. Accepted observation limits include the programmatic geometry change, partial-metadata export not specifically exercised, inferred `wait()` return, incomplete C++ destruction observation, author-confirmed aggregate desktop checklist, sampled monitoring and host safeguards not equivalent to confinement. These are not claims of complete verification.

G07E PASS WITH GAPS: CPU 301 PASS / 4 SKIP; CUDA 304 PASS / 1 SKIP, three hardware tests PASS. CPU skips were three unavailable GPU tests and one Matplotlib-absent case; CUDA skipped only the Matplotlib-absent case because Matplotlib was installed. Scope: the qualified checkpoint, Linux, and the tested RTX 5060 Laptop GPU. The prior 1.2.0 historical sections below retain their original preparation context.

The following historical preparation text refers to the then-local 1.2.0 candidate, subsequently published. For that
candidate the author conditionally accepted R08-08 **HIGH/OPEN**, accepted the
general memory-budget risk as an **OPEN documented limitation**, and approved
documentary handling of J-UI-001. Acceptance does not close or downgrade risks,
certify universal stability or authorize publication.

## R08-08 — Intermittent native crash

**HIGH / OPEN / NOT REPRODUCED / ROOT CAUSE UNKNOWN.**

An intermittent native SIGSEGV occurred during an offscreen Qt test. Native analysis located the failure in Shiboken object destruction, but the root cause and operational scope remain unknown. Subsequent controlled runs did not reproduce it; this does not establish that it is resolved or confined to tests.

A crash may terminate the application without warning, lose unsaved results and interrupt an export. Keep copies of completed results and experiment settings. After exporting, verify that all expected files and manifests are present, inspect completion status and validate output hashes. Matching hashes establish file integrity, not scientific completeness.

The verified CPU regression runs reproduce the recorded CSV baselines byte-for-byte. This is not a guarantee against corruption in other executions or interrupted exports. No verified workaround is currently available.

## Validation and engineering limitations

- **CUDA:** the published 1.1.0 preparation did not validate real CUDA. The later
  planned-1.2.0 CUDA-04 campaign qualified existing rectangular routes on RTX
  5060 Laptop; CUDA-V author display acceptance is 8/8 PASS. This is scoped
  hardware evidence, not universal NVIDIA compatibility, new PAL GPU support
  or triangular CUDA. Mocked routing tests alone are not hardware validation.
- **Platforms:** candidate validation was performed on Linux. Simulated missing
  POSIX APIs do not establish validation on Windows, macOS or other platforms.
- **Concurrency:** thread safety is not certified. Global configuration, caches
  and backend state do not provide per-operation reservations or isolation.
- **Memory estimates:** preventive estimates include identified simultaneous
  buffers and configured margins. They are not universal upper bounds across
  libraries, allocators or concurrent memory pressure, and cannot guarantee
  avoidance of MemoryError or native failures.
- **Exports:** individual atomic file replacement and handled-failure guards do
  not provide a multi-file transaction or protection from every abrupt crash.
  Check expected files, manifests, completion state and hashes after exporting.
- **Research I provenance:** byte-identical diagnostic reconstruction of the
  historical CSVs does not identify the complete original source snapshot or
  recover the historical environment. Preserve the distinction between current
  fixed non-DC protocol reruns and exact historical numerical reproduction.

Visual patterns, rankings and heuristic scores are descriptive. They are not
proofs, automatic significance tests or evidence of new prime-distribution laws.

## Shared runtime and backend observations

Configuration, caches and backend state are shared. Run scans, placement
comparisons and profile changes sequentially; no global job isolation or memory
reservation is provided (PGA-ARCH-04 remains deferred). Requested GPU mode and
unknown cached-data backend attribution must not be promoted to observed GPU
execution. Handled-export consistency is improved but remains partial with
respect to abrupt crashes and concurrent writers (PROV-02).

## Editorial status and historical evidence

The STEP 10R.4 review classified R08-07 as **FIXED for the reviewed integrated
visual examples and historical prototype material only**. Distribution privacy
reviews apply to each concrete source snapshot separately. Original capture metadata and native manifests
remain unchanged. Preparatory bab02ccf/runtime 1.0.0 images are preserved outside
the public tree and are not 1.1.0 screenshots.
The diagnostic observation that `ModuleScanTab.thread` shadows `QObject.thread()`
is not a demonstrated cause of R08-08; that attribute has not been changed.

## Candidate memory and lifecycle qualifications

The identified ScanWorker destruction race in the later GCR cycle was corrected
by waiting for native thread cleanup before deferred thread/Python reference
release. There is no discriminating evidence that this was the original R08-08.
Twenty-four targeted STEP 14J processes completed without a crash; non-reproduction
is not resolution, a probability estimate or proof the original risk is test-only.

T14-GUI-MEM-01 is **CLOSED only for eager tooltip allocation**. On-demand tooltip
generation, mapping-temporary accounting and scalar-XZ layer-release fixes do not
close the general memory risk. Operation estimates are not a cap on process RSS;
metadata, cache/sieve, simultaneous phases, native GUI allocations and concurrency
are not universally reserved. A range-valid large configuration can still be
refused, slow down, fail or be terminated under pressure. No universal safe
dimensional limit is certified. Start and arithmetic mode also affect cost.

Use sequential operations, retain completed settings/results, monitor resources
and inspect every interrupted bundle. A `running`, `failed`, `cancelled` or partial
export is not a completed scientific result. A hash identifies bytes, not the
truth of arithmetic classification. Repeat and verify interrupted work before
drawing conclusions; no certified R08-08 workaround is available.

## J-UI-001 — Generic controls in Triangular

Gradient, Local entropy and FFT 2D remain offered in the generic view selector,
but selecting one for Triangular restores Classic with a status message. GPU
selection restores CPU with the CPU-only label. An incompatible preset leaves
the configuration unchanged with a message. Triangular 3D, scan, FFT export and
placement-comparison actions are disabled. This is a nonblocking clarity issue:
no unsupported triangular result was produced in the observed paths, but a user
can misunderstand the effective view after a rejected request. Read the actual
control values and provenance. The author approved this documentary treatment;
no further GUI correction is implied. See the
[supported capability matrix](doc/triangular_geometry.md#capability-matrix-and-validation-scope).

## PAL candidate resource and presentation limitations

See [PAL contracts](doc/palindromic_modes.md). A small interval at high Start
can require a large primality sieve for Palindromic Primes; preventive refusal
is an error, never a zero population. Palindromic Numbers has no primality cost.
Cancellation can wait for the current arithmetic/sieve call; GUI responsiveness
and total RSS are not universally bounded. PAL GPU is unsupported; Auto explicitly
uses CPU. Triangular CUDA remains DEFER.

PAL03-D01 dependency diagnosis and PAL03-D02 neutral/current-result guards were
technically verified; compliant CPU FFT qualification resolves the earlier
Pillow environment condition only for the tested scope. It does not close
R08-08, extend D01/D02/D03 pre-PAL risk acceptance, certify hardware CUDA, or
record final PAL author acceptance. T14-GUI-MEM-01 stays CLOSED only for the
eager-tooltip defect; general memory-budget risk stays OPEN.

## Candidate CUDA local-entropy correction

The tested CuPy API lacks `errstate`; the old shared entropy kernel raised and
fell back to CPU. CUDA-03's safe zero-probability logarithm handling preserves
Shannon definitions, denominators, quantization and padding. CUDA-04 observed
real GPU execution without fallback in 140 entropy configurations, old/new CPU
byte identity and a maximum 4.44×10^-16 CPU/GPU and GPU/oracle difference. The
author subsequently approved backend and correction in CUDA-V (8/8, no
observations). This records technical resolution and author acceptance; final
consolidation is reserved for CUDA-K. It does not close or downgrade R08-08 or
the OPEN general memory-budget risk. See the
[manual's qualified scope](doc/software_manual.md#cuda-qualification-for-the-planned-120-candidate).

The earlier mixed CUDA 12/13 library-resolution failure is an observed diagnostic
case, not a universal incompatibility or a reason to prescribe system driver
changes. Import success is not a full probe. CuPy pool reservation is not by
itself a leak; live cache, used/reserved pool and physical VRAM differ. No OOM in
bounded tests does not establish a universal memory bound. Current numerical
calls can defer cancellation or close until they return, including internal
sieve work. J-UI-001 stays nonblocking, T14-GUI-MEM-01 CLOSED for eager tooltips,
and PAL03-D01/D02 CLOSED in their existing scopes. No other risk is closed by
CUDA acceptance.
