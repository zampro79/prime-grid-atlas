# Prime Grid Atlas — Software manual

**Status:** unpublished local 1.2.1 documentation candidate; the qualified checkpoint reports 1.2.0; this mechanically aligned local runtime reports 1.2.1. LIF-01 is closed only for the qualified checkpoint; R08-08 remains HIGH / OPEN with unknown cause. Historical sections retain their original evidence context.

Published baseline: **1.2.0**. Authorized local candidate runtime: **1.2.1 PATCH**,
not a published release. This manual documents the qualified functional scope. Read the [triangular guide](triangular_geometry.md) for its complete
mathematics, fifteen modes, compact metrics, GUI procedure, bundle formats,
examples and capability matrix. The historical Italian original remains unchanged.

[Italian original](software_manual.it.md)

This English translation includes owner-approved clarifications following the scientific audit; the Italian original is preserved unchanged. For subsequently identified implementation limitations, consult the [scientific audit](../SCIENTIFIC_AUDIT.md).

## 1. Purpose

Prime Grid Atlas is an interactive environment for exploring modular embeddings, primality masks and coprime structures. Published `1.2.0` remains the baseline; the local candidate reports `1.2.1`. `1.0.0` remains the first official release. It uses:

- PySide6 for the tabbed interface;
- NumPy as the required numerical backend;
- CuPy/CUDA as an optional GPU backend;
- PyQtGraph/OpenGL for the 3D view;
- Matplotlib for scientific exports.

The program is an experimental mathematics tool using existing prime masks and
arithmetic predicates. It does not establish a new prime-generating formula or
prove laws of prime distribution.

## 2. Installation

Main requirements:

```bash
python -m pip install -r requirements.txt
```

Optional NVIDIA CUDA 12 backend:

```bash
python -m pip install --upgrade -r requirements-gpu-cuda12.txt
```

Launch:

```bash
python -B main.py
```

Check CuPy:

```bash
python -c "import cupy as cp; a=cp.arange(1000); print(cp.sqrt(a).sum()); print(cp.fft.fft(a).shape)"
```

The existing rectangular backend can continue with NumPy if CUDA is unavailable.
Triangular is CPU-only; triangular CUDA is deferred, not a GPU fallback result.

## 3. Interface structure

The application uses a single window with permanent tabs or tabs created when needed:

- **Grid**: main configuration and visualization;
- **Module scan**: asynchronous atlas scan;
- **FFT / Heatmap**: heatmaps produced by Module scan; the current FFT is integrated into Grid;
- **3D**: OpenGL visualization;
- **Configuration**: persistent application and scientific parameters.

## 4. Grid configuration

### Dimensions

Choose **Geometry** explicitly. The formula below and `Lock aspect ratio` apply
to **Rectangular**. In **Triangular**, X must be positive odd, Y/Z are independent,
and the ratio lock is disabled. Choose odd X before switching geometry. An even X
entered afterwards invalidates/clears the old result, leaves a neutral canvas
and disables Draw; correcting X restores validity. Do not round even X yourself
and assume the configuration is unchanged.

The `X`, `Y` and `Z` controls define the discrete volume. With `Linear` placement:

\[
n(x,y,z)=s+zXY+yX+x,
\]

where `Start` corresponds to \(s\).

`Lock aspect ratio` preserves the current proportions when a dimension changes.

### Presets

Quick configurations are available:

- `71×30×30`;
- `37×32×30`;
- Prime overlay;
- Entropy;
- Twin primes;
- Residues mod N.

### Modes

The `Mode group` control divides the functions into three methodological groups.

#### Prime research

- `Primes`, `Twin primes`, `Sophie Germain primes`, `Safe primes` and `Palindromic Primes`.

#### Scientific controls

- `Coprimes with N`, `Square-free numbers`, `Semiprimes`, `Prime powers` and `Palindromic Numbers`.

#### Modular diagnostics

- `Multiples of k`, `Residues modulo N`, `Divisor count τ(n)`, `Möbius μ(n)` and `GCD with N`.

`Parameter` represents \(k\) or the modulus N and is enabled only for modes that require it.

Implementation conventions:

- `Semiprimes` requires two prime factors counted with multiplicity, so it includes \(p^2\);
- `Prime powers` also includes primes, corresponding to exponent 1;
- `Twin primes` selects the lower member \(p\) when \(p+2\) is also prime;
- `Sophie Germain primes` requires both \(p\) and \(2p+1\) to be prime;
- `Safe primes` requires both \(p\) and \((p-1)/2\) to be prime.

Arithmetic fields are not reduced to binary masks:

- `Residues modulo N` computes the scalar field \(n \bmod N\) for each cell;
- `Divisor count τ(n)` colors the total number of positive divisors;
- `Möbius μ(n)` uses red for −1, gray for 0 and blue for +1;
- `GCD with N` colors the value of \(\gcd(n,N)\);
- `Coprimes with N` selects only cells with \(\gcd(n,N)=1\).

The FFT of residues, τ, μ and GCD operates on the centered scalar field. Other modes continue to use the binary presence/absence spectrum, preserving the historical v160 definition.

That FFT capability is **Rectangular only**. All fifteen predicates also work
on the triangular valid domain, with their parameters, signed-input conventions
and scalar/Boolean distinction specified in the
[mode table](triangular_geometry.md#the-fifteen-arithmetic-modes).

Modes requiring factorization are more expensive than the prime mask. For interactive exploration, begin with moderate volumes and increase dimensions after checking execution times.

### Placement

The following alternatives are Rectangular capabilities. Triangular offers only
Linear; unavailable placements are not alternative triangular embeddings.

- `Linear`: preserves modular arithmetic progressions and the interpretation of columns modulo \(XY\).
- `Spiral inward`: on each XY plane, starts at the upper-left corner, follows the boundary clockwise and proceeds toward the center. The next Z plane restarts at the boundary and continues the numbering.
- `Spiral outward (Ulam)`: starts at the center and expands in a spiral; for even dimensions, the upper-left central cell is the conventional origin.
- `Boustrophedon`: alternates left-to-right and right-to-left rows.
- `Hilbert curve`: uses a Hilbert curve on a virtual square whose side is a power of two and clips coordinates outside the grid.
- `Morton Z-order`: recursively visits blocks using interleaved coordinate bits.
- `Diagonal zigzag`: traverses diagonals in alternating directions.
- `Corner expanding rings`: starts at the upper left and adds successive rectangular shells.
- `Concentric rings`: traverses boundaries from outside to center, alternating direction between consecutive rings.
- `Radial spokes`: groups cells by angular ray and proceeds outward from the center along each ray.
- `Prime modulus weave`: groups integers by `n mod N`, using `Placement parameter / seed` as N.
- `Seeded random`: applies a reproducible pseudorandom permutation; the seed is set through `Placement parameter / seed` and combined with X and Y.
- `Bit reversal`: orders indices by reversing their bits.
- `3D helix`: uses the inward spiral and rotates its orientation between Z levels; rectangular grids use corresponding reflections that preserve their shape.

Nonlinear placements are distinct geometric experiments. Orthogonal accumulation remains available on XY, XZ and YZ and geometrically sums cells along the chosen axis. Fixed planar placements preserve the XY step along Z, but generally not the steps along X/Y; 3D helix also changes orientation between layers. Quick modular metrics are not shown for these placements, and Module scan continues to use `Linear` exclusively.

### Placement comparison

This comparison is Rectangular only; the triangular action is disabled.

`Compare placements` opens a tab that recalculates the current configuration with every placement. `Linear` is labeled `Protocol-valid`; the others are labeled `Exploratory`. The comparison uses geometric quantities compatible across embeddings: density, local and global entropy, edge density and four FFT metrics. `distance_from_linear` is the unstandardized Euclidean distance across these eight metrics and should be read as a descriptive indicator, not statistical significance.

Calculation proceeds one placement at a time, displays progress and can be cancelled. `Export CSV` saves the table and a `.config.json` sidecar containing version, dimensions, mode, parameters, Start, plane, level, accumulation and scientific configuration.

## 5. Projections and navigation

The legacy table below describes Rectangular. Triangular supports XY layer or
prefix accumulation, and XZ at a fixed logical row only. For XZ, Level chooses
that logical row and the image rows run over Z; it is not an accumulation over Y.
Triangular YZ is unavailable. See the [mapping and sections](triangular_geometry.md#linear-mapping-and-sections).

- `XY`: depth along Z and modular step \(XY\);
- `XZ`: depth along Y and step X;
- `YZ`: depth along X and step 1.

Matrices always follow the `(rows, columns)` convention: XY=`(Y,X)`, XZ=`(Z,X)` and YZ=`(Z,Y)`.

Controls:

- mouse wheel: zoom;
- `Shift+mouse wheel`: change level;
- drag: pan the grid;
- arrows beside the level: previous/next level;
- `Reset view`: fit the grid to the tab again.

`Accumulate 0..k` overlays every level from the origin through the selected depth.

## 6. 2D views

For Triangular, only Classic, Heatmap and Normalized heatmap are supported.
Generic unsupported view choices return to Classic with a status message; GPU
returns to CPU with its label (J-UI-001). An incompatible preset leaves the
configuration unchanged. Read effective control values and exported provenance.
Scalar colour is the current layer, not a sum of scalar values; accumulated CSV
contains Boolean hits/frequencies. The richer legacy views below are Rectangular.

- `Classic`;
- `Heatmap`;
- `Normalized heatmap`;
- `Gradient`;
- `Local entropy`;
- `Entropy edges only`;
- `FFT 2D`.

`Numbers` and `Grid` control vector overlays. Numeric labels are created up to `Maximum text labels` (12,000 by default) to avoid an excessive number of graphics objects.

## 7. CPU/GPU backend

Auto/GPU routing below concerns the established Rectangular path. Triangular
always computes on CPU; its GPU selector is rejected/restored, not evidence of
triangular GPU execution. The later CUDA-04 campaign qualified the existing
rectangular routes on the hardware and within the scope recorded below.
PAL CPU/Auto and explicit GPU refusal remain separate contracts.

### Auto

Uses the GPU at or above `Auto GPU threshold` (65,536 elements by default) and the CPU for smaller matrices. This is the recommended mode for normal use: it avoids transfer and CUDA kernel overhead when the workload is too small to compensate for it.

### CPU

Forces NumPy. Useful for performance comparisons, reproducibility, diagnostics and working while other processes occupy GPU memory.

### GPU

Forces CuPy when CUDA is operational. Accelerated operations include:

- the main sieve and prime-mask lookup;
- 2D FFT;
- gradients;
- local entropy;
- the coprime control mask computed through `compute_backend.coprime_mask`;
- matrix components of the atlas scan.

Scalar `GCD with N`, direct `Coprimes with N` selection and the GCD/count calculations inside `prime_grid_metrics` use NumPy on the CPU. GPU selection does not move every arithmetic operation to CUDA.

The short list of base primes up to \(\sqrt N\), the GUI, CSV operations and table construction remain on the CPU.

GPU selection is an override, not a promise of greater speed. In Module scan, planes may be small and continuously change shape: CPU/GPU transfers, kernel launches and cuFFT plan creation can make forced GPU execution slower than CPU execution. The scan periodically releases unused FFT plans and CuPy blocks and clears caches at completion, preventing different FFT shapes from retaining several GiB without useful work.

`GPU diagnostics / setup` shows the complete backend status. `CUDA runtime incomplete` means the application's CuPy probe failed to complete at least one allocation, reduction, padding, FFT or sieve operation. It does not necessarily mean the driver is broken. Run detailed diagnostics from the project directory in the same virtual environment:

```bash
python -c "import cupy; cupy.show_config()"
python -c "from compute_backend import configure_backend,backend_error; print(configure_backend('GPU')); print(backend_error())"
```

A CUDA 12.x runtime supplied by `cupy-cuda12x` can work with a driver exposing a later CUDA version. `CUDA Root: None` and the absence of `nvcc` are not errors if CuPy finds the runtime, headers, NVRTC and cuFFT in the virtual environment.

### CUDA qualification for the planned 1.2.0 candidate

This is qualification of the existing rectangular backend, not the introduction
of CUDA into PGA. Fifteen arithmetic modes, 14 rectangular placements and
triangular Linear retain their existing contracts. Select `GPU` to request
eligible CuPy operations; this does not move the whole pipeline or every
classifier to the device. Engine outputs remain NumPy arrays. `CPU` forces
NumPy. `Auto` keeps the existing per-operation element threshold (default
65,536); small arrays can legitimately use CPU while CUDA is available.

#### Arithmetic capability matrix

| Mode | Rectangular classifier | Subsequent rectangular metrics | Triangular |
|---|---|---|---|
| Primes | GPU prime mask when eligible; CPU otherwise | Existing eligible CuPy routes | CPU, Linear |
| Twin primes | GPU prime mask when eligible; CPU otherwise | Existing eligible CuPy routes | CPU, Linear |
| Sophie Germain primes | GPU prime mask when eligible; CPU otherwise | Existing eligible CuPy routes | CPU, Linear |
| Safe primes | GPU prime mask when eligible; CPU otherwise | Existing eligible CuPy routes | CPU, Linear |
| Coprimes with N | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Square-free numbers | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Semiprimes | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Prime powers | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Multiples of k | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Residues modulo N | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Divisor count τ(n) | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Möbius μ(n) | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| GCD with N | CPU by contract | Existing eligible CuPy routes | CPU, Linear |
| Palindromic Numbers | CPU only; Auto explicitly CPU; GPU refused | Existing PAL restrictions, no GPU extension | CPU, Linear |
| Palindromic Primes | CPU only; Auto explicitly CPU; GPU refused | Existing PAL restrictions, no GPU extension | CPU, Linear |

Four legacy families have GPU classifiers; nine legacy modes retain CPU
classification with applicable existing GPU metrics. Gradient, local entropy,
entropy edges, FFT and coprime-control masks can use their established CuPy
routes; count/GCD/histogram work inside `prime_grid_metrics` stays CPU. This is
not end-to-end GPU acceleration. CPU work required by a mode or by Auto is not
an error fallback. Unavailability or a handled CUDA failure can disable GPU and
retry supported rectangular operations on CPU; inspect diagnostics. Unsupported
PAL GPU is explicitly refused, not silently retried. CUDA triangular remains
**DEFER**; triangular local entropy/FFT are not implemented. For generic
triangular controls and their refusal order, see [Known Issues](../KNOWN_ISSUES.md#j-ui-001--generic-controls-in-triangular).

Backend requested, backend available and backend actually observed are distinct.
Existing provenance may retain `effective_backend: null` and
`not_observed_per_operation`; do not infer device execution for every operation
from the selector, a cached result or successful CuPy import. CUDA-04 used
external traces, hardware checks and synchronized numeric comparisons as
separate evidence, without changing provenance formats.

#### Qualified environment and installation diagnosis

The following versions describe one tested isolated Linux environment, **not new
universal minimum requirements**. Continue to use the official requirements
profiles; none was changed by this qualification.

| Component | Observed qualified value |
|---|---|
| Device | NVIDIA GeForce RTX 5060 Laptop GPU, compute capability 12.0 |
| NVIDIA driver | 620.73.04; Driver API 13.5 |
| Python / NumPy | 3.14.10 / 2.5.3 |
| CuPy distribution | cupy-cuda12x / CuPy 14.1.1 |
| cuda-toolkit distribution | 12.9.2.0 |
| CUDA runtime | 12.9.79; runtime API 12090 |
| NVRTC | 12.9.86; API 12.9 |
| Runtime headers | CUDA 12.9; CUDART_VERSION 12090 |
| cuFFT | 11.4.1.4; API 11401 |
| Dependency consistency | pip check PASS |

The driver API version is not the runtime toolkit version. The qualified process
loaded toolkit libraries and headers from its isolated environment, with system
driver libraries and no CUDA 13 toolkit or personal-environment libraries in
the checked maps. An earlier mixed CUDA 12/13 stack imported CuPy but did not
complete the application's probe. This is an observed library-resolution case,
not proof that every mixed installation fails or that the system driver must
be replaced. Match runtime, NVRTC, headers and cuFFT; use an isolated environment
and the diagnostics above. Successful `import cupy` alone is insufficient:
the probe must complete allocation/reduction, padding, FFT and sieve operations.
No permanent `LD_LIBRARY_PATH` adjustment, new launcher, system toolkit change
or driver change is prescribed. The qualified CUDA 12 profile was sufficient;
no substantive requirements/procedure discrepancy requiring a dependency change
was found. Any future such discrepancy needs a separate decision.

#### Local-entropy compatibility correction

The previous shared entropy kernel used `xp.errstate`, which is not provided by
the tested CuPy API. The resulting exception disabled CUDA and invoked the
existing CPU retry, even after a successful initial GPU probe. The correction
uses a safe positive argument of 1 only where p=0 before evaluating `log2`, then
multiplies by the original probability. Thus the zero term remains zero;
`where` is not relied on to short-circuit an unsafe logarithm. The shared
NumPy/CuPy implementation keeps the same bin quantization, clipping, 3×3
edge-replicated window, p=count/9, base-2 Shannon sum and output normalization
(no new [0,1] normalization). This rectangular local entropy is distinct from
the compact triangular global hit-histogram entropy; metric contract 14GB-1
is unchanged.

CUDA-04 repeated 98 cases and added 42, for 140 configurations. The former and
corrected CPU outputs were byte-identical in both tested environments. Maximum
observed CPU/GPU and GPU/independent-oracle differences were 4.44×10^-16;
requested GPU cases had no fallback. These are observed finite-case errors,
not a universal precision guarantee. Technical correction and CUDA-V author
approval are recorded; final Git consolidation is reserved for CUDA-K.

#### Representative pipeline benchmark

On the qualified RTX 5060 Laptop environment, Rectangular Primes, parameter 2,
Start=1, Linear, XY, accumulation through the last of eight layers was measured
with explicit CPU or GPU selection. Each size/backend had three iterations:
iteration 0 was the first invocation for that size and was excluded from the
**arithmetic mean** of the two warm iterations below. It is not a median or a
claim that every first-size invocation starts a fresh process/context.

| X×Y×Z | Cells | CPU warm mean ms | GPU warm mean ms |
|---|---:|---:|---:|
| 32×32×8 | 8,192 | 3.245 | 5.647 |
| 128×128×8 | 131,072 | 5.761 | 7.235 |
| 256×256×8 | 524,288 | 12.140 | 10.406 |

The full measured pipeline is `projection` plus all `prime_grid_metrics`,
including its entropy/FFT work; device phases are synchronized, and projection
includes mapping and required transfers. Separately timed entropy, FFT and CPU
accumulation phases are not added again. Raw H2D/D2H primitive timings are
separate microbenchmarks, not the PGA pipeline. Process RSS is a cumulative
high-water mark, not a phase allocation increment. Launch/transfer costs can
make GPU slower; these three configurations do not define a universal crossover
or justify changing Auto policy.

#### Memory, regressions and author acceptance

CUDA reported 8,145,141,760 bytes (about 7,768 MiB) of device memory to the process;
available free memory varied with driver/context and other processes. Two
4 MiB diagnostic arrays occupied 8 MiB: deleting them reduced pool used bytes
to zero while reserved blocks remained until explicitly freed. In the small
pipeline tests the final 98,816-byte pool allocation included an intentional
live 98,305-byte prime sieve. Array bytes, pool used bytes, reserved blocks and
global free VRAM are different measurements. Unused-cache release need not free
live cached arrays. No OOM occurred in these controlled cases; the general
memory budget remains **OPEN**, without a global RSS/VRAM or leak-free guarantee.

CUDA-04's CUDA suite ran 283 tests: 282 PASS and one skip for a test requiring
Matplotlib to be absent in an environment where it was installed. Its CPU suite
ran 283: 279 PASS and four skips, namely three hardware tests because CuPy was
absent plus that same absent-Matplotlib test. The original hardware group ran
3 PASS, 0 FAIL, 0 SKIP. There were 290 application CPU/GPU equivalence cases
(134 repeated + 156 new), 14 placements and 13 legacy modes; the 140 entropy
cases are a separate campaign, not additional unique application cases.
Compileall, Research I/II verifiers, relevant PAL oracles, schema validation
with standard jsonschema 4.26.0, export/replay and Save FFT GUI passed.

Sixteen fresh lifecycle processes exercised eight controlled scenarios twice,
including real GPU ScanWorker cancellation/close, controlled late-result discard,
CPU triangular export after GPU use, and return to CPU/cache release. Offscreen
GUI and Save FFT tests are not interactive OpenGL certification. Synchronous
numeric rendering can defer a queued close until it returns, and cancellation
can wait for the current sieve call; no immediate internal-sieve cancellation
is guaranteed. These finite checks do not resolve R08-08 **HIGH/OPEN**.

Separately, the author declared CUDA-V **8/8 PASS on a real display**, approving
the CUDA backend and local-entropy correction with no observations. This is
reported author acceptance, not extra automated tests or invented manual logs.
At the time of this historical validation, the release-preparation candidate reported 1.2.0, unpublished. The preceding
validation records retain their original runtime labels and CUDA-K identity.

## 8. FFT

Rectangular only. Triangular FFT, FFT export and spatial/spectral metrics are not
implemented; no triangular spectrum is generated by selecting a generic FFT view.

`FFT 2D` is available directly in `View type` and uses the grid area. The button with the same name is a shortcut for selecting this view. Numbers and grid lines are hidden in this mode because pixels represent frequencies rather than integer cells. The program:

1. converts masks and overlays to presence/absence; residues, τ, μ and GCD retain their scalar values;
2. subtracts the mean;
3. computes the two-dimensional FFT;
4. uses the power spectrum;
5. removes the DC component.

Metrics:

- peak power ratio;
- axis power ratio;
- low-frequency power ratio;
- normalized spectral entropy.

The main metrics appear in the status bar. `Save FFT` exports the spectrum as PNG. The transform uses CuPy when the selected GPU backend is active and the configured threshold is exceeded, with NumPy fallback.

## 9. 3D view

Rectangular only. Cartesian/spherical transforms below do not implement a
triangular 3D domain, and the triangular 3D action is disabled.

The 3D tab uses OpenGL. Options and controls:

- `3D selected only`: show only selected points;
- `3D geometry`: choose `Cartesian grid`, `Spherical shells` or `Rotating spherical shells`;
- `Inner shell radius`: radius of level Z=0;
- `Shell spacing`: radial increment between consecutive Z levels;
- `Shell rotation`: longitudinal rotation added at each level in the rotating spherical geometry;
- left drag: rotate;
- middle/right drag: pan;
- mouse wheel: zoom;
- `Reset`, `Top`, `Front`, `Side`: camera;
- `Observer 0,0,0`: place the camera at the origin inside the shells, looking toward the outer sphere;
- arrows and `Z±`: navigation;
- `Zoom ±`: precise control.

The graphics window persists: subsequent generations update the same OpenGL context.

The internal view shows the prime sky from the atlas center. `Reset` and orthogonal views return the camera to the outside. Pressing `Observer 0,0,0` again restores the central viewpoint exactly.

In spherical geometries, X represents longitude, Y uses equal-area sampling between the poles and Z identifies increasingly distant concentric shells. The transformation changes rendering only: integers, primality, placement and 2D projections remain unchanged. Three great circles mark the outer shell boundary. For nonrotating spherical shells with `Linear 71×30×30`, each radial direction contains 30 values separated by 2130 and therefore preserves the same residue class modulo 30. With nonzero shell rotation, the longitude of a fixed grid column changes between layers, so its values no longer share one radial direction.

The current FFT still refers to the unwrapped rectangular map; it is not yet a spherical-harmonic analysis.

For safety, visualization is subsampled to `Maximum 3D points` (two million by default). Point size is also configurable.

## 10. Module scan

**Qualified lifecycle:** each scan binds worker, QThread and callbacks to a generation. Run stays disabled until matching cleanup; Cancel is cooperative and can wait for the current numerical step. Partial rows retain `cancelled` status; a late request before delivery preserves historical request-based semantics. Close can be deferred until cleanup. 07D covers real Qt CPU and CUDA lifecycle on RTX 5060 Laptop, not universal stability. Geometry change during scan was exercised programmatically, not established as a normally available GUI action.

Rectangular only. Triangular parameter scans and random-baseline/spatial score
pipelines are not implemented or implied by the triangle's compact metrics.

The Module scan tab explores X and Y ranges at fixed Z. The scan runs in a worker separate from the GUI. Progress updates are delivered through queued Qt slots in the main thread; the grid is temporarily frozen to prevent repainting or backend changes concurrent with the worker. Closing the application during a scan requests a stop; the window remains open if the current numerical step has not finished, avoiding destruction of a running thread.

Controls:

- X/Y ranges;
- fixed Z;
- number of baselines;
- Auto/CPU/GPU backend;
- progress and cancellation.

`Trials` specifies how many randomized control arrangements are generated for each X/Y combination. Each trial preserves the number of alive cells and samples the observed positive values while randomizing their positions. Saved random metrics are trial means. Deltas are observed metrics minus random means; a nonzero delta is an exploratory signal, not proof of statistical significance.

The approximate number of full passes is:

```text
X/Y combinations × (Trials + 2)
```

The two additional passes are the observed grid and the coprime mask. The GUI shows this cost before starting. Values of 1–2 trials suit initial exploration; 10–20 suit a preliminary comparison; larger values should be used on a restricted candidate set. Execution time grows approximately linearly with Trials.

Requested X/Y ranges are subject to configured and available-memory preflight; large requests can be rejected before starting. Very large scans may require substantial time and memory; `Cancel` remains available between successive numerical steps.

The scan produces 58 fields, including:

- modulus properties;
- prime metrics;
- random baselines;
- deltas from the baseline;
- coprime-mask metrics;
- prime/coprime deltas;
- L1/L2 residuals;
- class counts.

Available actions:

- CSV export, accompanied by a `.config.json` file containing all scan parameters and settings;
- one `Heatmap metric` selector for all viewable metrics;
- `Show heatmap` to open the selected metric;
- `Save screenshot` to export the selected metric as PNG;
- `Save all metric screenshots` to export all 22 PNGs listed in the selector after choosing a directory once.

The selector includes structural scores, density, coprime ratios, entropies, FFT metrics, baseline deltas and coprime residuals. There are no longer separate save buttons for each heatmap type.

The full export uses numbered filenames from `01_structural_score.png` through `22_delta_coprime_fft_axis_ratio.png` and writes `metric_screenshots.json`. This JSON file records the application version, each metric's name and key, scan ranges, Z, Trials, plane and scientific configuration. It does not rerun the scan or export a grid for every X/Y pair: it captures the 22 result matrices already calculated.

Interactive and exported heatmaps use the same `viridis` palette, the same linear min/max normalization as the FFT display and a lower Y origin. Missing combinations, for example after a cancelled scan, are gray and excluded from normalization.

## 11. Configuration

The global Configuration profile below is distinct from a triangular experiment
configuration. On Grid, the new **Save triangular configuration** and **Load
triangular configuration** Actions use the separate `pga.triangular.configuration/1.0`
contract. GUI range violations and headless-only accumulation strategies are
explicitly refused; GUI accumulation uses streaming/block_layers=1.

Use **Export triangular bundle** for numeric CSV, configuration, approved metrics,
manifest and optional associated viewport PNG. It creates a new unique directory
under the chosen parent; Cancel or application close preserves incomplete status.
The existing **Save PNG** remains an illustrative viewport path, not a substitute
for a numeric triangular bundle. See the
[bundle contract and replay procedure](triangular_geometry.md#native-bundles-schemas-and-integrity).

This tab applies parameters without restarting the program. `Reset defaults` restores the numerical values validated in v170; `Load JSON` and `Save JSON` load and save profiles. If `prime_atlas_config.json` exists in the application directory, it is loaded automatically at startup.

Parameters are logically divided into:

- computation: Auto GPU threshold, maximum volume, default baselines and seed (`-1` uses the deterministic seed derived from the experiment);
- metrics: entropy bins, edge threshold, low-frequency FFT radius and beauty-score coefficients;
- rendering: label limit, 3D point count and size, redraw delay and the exposed maximum batch PNG side setting.

The maximum batch PNG side setting (`export_max_side`) is currently not enforced. Batch heatmaps use a fixed 10×8-inch figure at 180 dpi; changing this setting does not resize them.

Changing a scientific parameter legitimately changes analytical images and scores. Use the same JSON profile when comparing two scans. The tab is disabled by a scan, but scan and placement-comparison tabs share process-wide configuration, backend and caches without a global job lock. Completion of one can re-enable controls while another is active. Run these analyses sequentially and keep the configuration fixed until completion; disabling the tab is not a guarantee of isolated execution.

## 12. Implemented metric definitions

The legacy spatial/score definitions below concern Rectangular. Triangular
supports the [compact XY counts, hit histogram entropy, row densities and gcd
conditional occupancies](triangular_geometry.md#approved-compact-scientific-metrics)
with denominator N and analyzed layer count L, plus phi(N)/N, omega(N), tau(N).
Outside-mask cells never enter statistics. XZ exports only selected count/density;
unsupported/deferred/undefined/not-applicable metrics are labelled without fake
zero values. No triangular local/spatial/FFT/random score is introduced.

### Local entropy

- 3×3 window;
- edge-replicating padding;
- configurable bin count (8 by default);
- quantization relative to the field minimum/maximum;
- base-2 logarithm.

### Edge density

The threshold is:

\[
T=H_{min}+r(H_{max}-H_{min}),
\]

with `r=0.72` by default.

### Global entropy

This is the entropy of the hit-value distribution, not a direct measure of its spatial arrangement.

### Beauty score

An internal heuristic score; the following formula shows the defaults, while the coefficients can be changed in Configuration:

\[
B=\max(0,R_c-R_n)
(1+0.35H_{loc}+0.65E)
e^{-18(\rho-0.27)^2}.
\]

It is neither a mathematical invariant nor a statistical significance measure.

### Structural score

\[
S=B_{obs}-\overline{B}_{random}.
\]

## 13. Limitations

For planned 1.2.0, the author conditionally accepted R08-08 HIGH/OPEN and the OPEN
general memory-budget limitation, and approved the J-UI-001 documentation note.
The specific eager-tooltip defect is CLOSED, not the general memory risk. Save
settings/results, run operations sequentially and verify completion/files/hashes
after interruption. There is no universal safe dimension, RSS cap, crash-free or
OOM-free guarantee. Acceptance does not authorize publication; read
[Known Issues](../KNOWN_ISSUES.md) and the [candidate guide](triangular_geometry.md).

- Current baselines are exploratory and default to 12 trials.
- Confidence intervals and p-values are not yet produced automatically.
- L1/L2 residuals combine unstandardized metrics.
- Coprime analysis on YZ is degenerate because the step is 1.
- The Linear formula is fixed; Start, dimensions and placement are configurable.
- GPU 3D rendering and CUDA computation use distinct backends.

See [research_protocol.md](research_protocol.md) for the scientific protocol and planned changes.

## 14. Main modules

```text
main.py             entry point
qt_app.py           PySide6 interface, scan iteration and interactive exports
app_config.py       validated configuration and JSON serialization
atlas_engine.py     headless volume, placements and per-configuration metrics
compute_backend.py  NumPy/CuPy selection and GPU sieve
metrics.py          geometric and spectral metrics
mode_catalog.py     Prime/Controls/Diagnostics groups
grid_model.py       slices, cumulative hits and spherical coordinates
number_theory.py    CPU arithmetic functions
memory_policy.py    preventive operation-local memory estimates and admission
provenance.py       observed source/configuration metadata and export integrity
```

The v1.0.0 distribution contains only modules belonging to the active pipeline. Earlier theoretical material has been preserved in [`archive/`](archive/README.md) and indexed in [`README.md`](README.md). Read the historical papers with the limitations stated in the archive index.

## Historical 1.1.0 integrity and reliability preparation

The following preparation record is historical; the current published baseline
is 1.1.0. For the PAL candidate, use the current-result protections below.

**1.1.0 — Integrity, Reproducibility & Reliability Update is not yet published.**
Read [Known Issues](../KNOWN_ISSUES.md): R08-08 remains HIGH/open with unknown
root cause; a native crash can lose unsaved results and interrupt exports.
Neither technical validation nor a successful rerun establishes resolution.

Public arrays are defensive copies of cached numerical data. Scientific
provenance sidecars on supported exports record observed source identity,
configuration and output integrity, distinguishing completeness from hashes.
Rendering preserves the last successful result after handled calculation
failures; later comparison-profile edits do not relabel the completed run.

Preventive memory checks use the existing 1024 MiB additional-allocation cap by
default, compose retained buffers and actual entropy bins, and consult available
resource observations where possible. Do not silently reduce scientific
parameters to bypass a refusal. See [architecture](../ARCHITECTURE.md) for the
policy and its limits. Run analyses/profile changes sequentially; shared state
and concurrent writers do not provide global isolation or crash transactions.

Final 1.1.0 screenshots are pending the [capture plan](../screenshots/CAPTURE_PLAN_v1.1.0.md).
Existing historical references and illustrations retain their original identity.

## PAL candidate usage and current-result presentation

See the [PAL guide](palindromic_modes.md) for definitions, counts and backend/metric
limits. Choose the exact mode in its five-entry group. `Parameter` (N/k) remains
stored but is disabled and irrelevant in either PAL mode; returning to a mode
that uses it restores the control. CPU works; Auto explicitly reports effective
CPU; an explicit GPU request is refused, without silent fallback.

PAL-03-C supersedes the historical 1.1.0 result-preservation description above:
invalid/failed/currently pending configurations clear stale canvas, tooltips,
metrics and export identity. A successful current draw restores the display.
A neutral canvas means no valid result, not a measured zero population. Missing
Matplotlib is reported explicitly; unrelated missing dependencies retain their
own diagnosis. Rectangular FFT calculation, view and Save FFT are distinct
operations; the GUI export was qualified for Primes and both PAL modes.
