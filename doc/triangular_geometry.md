# Triangular candidate guide: mathematics, use and reproducible export

This guide describes the validated functional candidate for the **planned 1.2.0
MINOR release**, derived from pre-PAL commit `c755c1095862cd23bea850275ae78b435c0773b0`
and the subsequent validated PAL candidate.
The application still identifies itself as **1.1.0**. These documentation changes
do not publish 1.2.0 or assign it a release date or DOI. The published 1.1.0
citation and DOI remain unchanged. [README](../README.md),
[manual](software_manual.md), [architecture](../ARCHITECTURE.md) and
[Known Issues](../KNOWN_ISSUES.md) provide the surrounding context.

The rectangular formulas and existing Research I/II artefacts remain separate.
No new prime-distribution result or Research III study is asserted here. A visual
pattern is an observation about a finite embedding, not a proof.

## Canonical valid domain

Indices are zero-based. `X` is a positive **odd** base width; `Y` is a positive
number of logical rows; `Z` is a positive number of layers. `Y` and `Z` are
independent of `X`. The discretization identifier is
`odd_half_width_nearest_half_up/2`; coordinates use `u2_centered/1`.

Let `b = (X-1)/2`. For `Y > 1` and `0 <= r < Y`, define

$$
q_r=\left\lfloor\frac{rb}{Y-1}+\frac12\right\rfloor,
\qquad w_r=2q_r+1.
$$

Rounding is exact **nearest, ties upward**, not Python's ties-to-even `round`.
For `Y=1`, use the separate rule `w_0=X`. Every row contains the contiguous local
columns `0 <= c < w_r`; there are no internal holes. Widths are odd and rows are
centred. With geometric horizontal coordinate `u`,

$$u_2=2c-w_r+1,\qquad u=u_2/2=c-q_r.$$

Thus `u2` is even for this canonical odd-width geometry. The vertical logical
coordinate is `r`; no alternative lattice, adjacency metric or spatial statistic
is implied. The dense display column is `C=(X-w_r)/2+c`. Its valid mask is true
only on those columns. The display has `Y` rows by `X` columns, but the mask's
false cells are **not numerical observations** and must not enter counts or
metric denominators. Ordinary XY display row 0 is at the top and columns increase
to the right; grey padding is a visual mask, not integer zero data.

Define offsets and capacities

$$o_0=0,\quad o_{r+1}=o_r+w_r,\quad N=o_Y=\sum_{r=0}^{Y-1}w_r,\quad T=ZN.$$

Use the actual `N`, not `X*Y`. For the **natural** triangle `X=2Y-1`, widths are
`1,3,...,2Y-1` and `N=Y^2`. Generalized independent `X,Y` can repeat or skip
widths according to the same discretization; they are not silently adjusted to
the natural case.

| Dimensions | Widths | N | T | Interpretation |
|---|---|---:|---:|---|
| X=5,Y=3,Z=1 | 1,3,5 | 9 | 9 | Natural, one layer |
| X=19,Y=10,Z=100 | 1,3,...,19 | 100 | 10000 | Natural, independent layer count |
| X=7,Y=8,Z=5 | 1,1,3,3,5,5,7,7 | 32 | 160 | Generalized |
| X=1,Y=5,Z=3 | 1,1,1,1,1 | 5 | 15 | One valid cell per row |
| X=7,Y=1,Z=2 | 7 | 7 | 14 | Single full-width row |
| X=1,Y=1,Z=5 | 1 | 1 | 5 | N=1, one progression |

`Z=1` means a single layer, not a different width rule. `N=1` occurs when `X=Y=1`;
then `T=Z`. All examples here are finite checks of the implemented convention.

## Linear mapping and sections

For layer `0 <= k < Z` and valid `(r,c)`, planar index `i`, global index `j` and
represented integer `n` are

$$i=o_r+c,\qquad j=kN+i,\qquad n=Start+j.$$

Rows and then columns are traversed in increasing order; layers are successive
blocks of `N` integers. The interval is inclusive
`[Start, Start+T-1]`, represented exactly in signed int64. Overflow is rejected.
To invert an integer in this interval: set `j=n-Start`, compute `(k,i)=divmod(j,N)`,
find the unique row with `o_r <= i < o_{r+1}`, then set `c=i-o_r`. The core exposes
both direct/inverse mappings; exporters use these services rather than another
geometric formula.

At one XY position, the volume is the progression

$$a_i+kN,\qquad a_i=Start+i,\qquad 0\leq k<Z.$$

An XY accumulation describes this **qualified progression**, not a single
integer. A fixed logical-row XZ section contains integers
`Start+k*N+o_r+c`, has shape `(Z,w_r)`, and orders rows by layer `k` and columns
by local column `c`. All its cells are valid. Layer 0 is at the top. It is not a
sum over logical rows. Triangular YZ and other undefined projections are not
implemented.

Native configuration `Start` accepts signed-int64 integers subject to the whole
interval and arithmetic partner checks. GUI `Start` and mode parameter controls
currently range from -999999 to 999999. Native mode parameters range from
`-9223372036854775807` to `9223372036854775807`. Boolean and lossy numeric inputs
are rejected by the application. Positive dimensions must also satisfy the
configured volume/index/memory guards. Range-valid is not a promise of affordable
primality sieving or factorization at arbitrarily large integers.

## The fifteen arithmetic modes

Both geometries use the existing arithmetic definitions. Let `m=max(1,abs(p))`
for parameter `p` in parameterized modes. The GUI enables **Parameter** only where
used. An unused parameter can remain in the configuration identity, but does not
alter that mode's predicate. “Selected” below is the Boolean mask used by hits
and compact metrics, including for scalar modes.

In mode names such as “Coprimes with N” or “Residues modulo N”, the named modulus
is the effective **parameter m**, not automatically the layer capacity **N** used
by mapping and compact coprime metrics. These two integers need not be equal.

| Exact mode name | Selected predicate | Scalar value, parameter and boundary convention |
|---|---|---|
| Primes | n is prime | False for n<2; no mode parameter |
| Palindromic Numbers | n>=0 and canonical base-10 digits read identically in reverse | Includes 0 only if in the admitted domain; no parameter; Boolean |
| Palindromic Primes | n is prime and a decimal palindrome | Includes 2,3,5,7,11; excludes 1; no parameter; Boolean |
| Twin primes | n and n+2 are prime | Selects the lower member; int64 partner overflow refused |
| Sophie Germain primes | n and 2n+1 are prime | Int64 partner overflow refused |
| Safe primes | n>2, n prime, (n-1)//2 prime | Guard on the lower int64 partner interval; no parameter |
| Semiprimes | n>=4 and total prime factors with multiplicity is 2 | Includes p squared; false for n<=1 |
| Prime powers | n>=2 and exactly one distinct prime factor | Includes primes (exponent 1) |
| Square-free numbers | n>=1 and no squared prime factor | Includes 1; false for nonpositive n |
| Multiples of k | n modulo m equals 0 | Parameter p; p=0 means effective m=1, negative p uses absolute value |
| Coprimes with N | gcd(abs(n),m)=1 | Parameter p; m=1 selects every integer, including 0 |
| Residues modulo N | Every valid cell selected | Scalar n modulo m, in [0,m-1]; parameter p, same normalization |
| Divisor count τ(n) | n>0 | Scalar number of positive divisors; τ(1)=1, scalar 0 for n<=0 |
| Möbius μ(n) | μ(n) is nonzero | μ(1)=1; zero for n<=0 or a squared factor; otherwise (-1) to number of distinct factors |
| GCD with N | Every valid cell selected | Scalar gcd(abs(n),m); parameter p, same normalization |

Primality, prime-family partners and factorization can cost more as `Start` or
volume increases. Integer identities are exact int64; scalar diagnostics are
binary64 and may round large integer-valued scalars. No arbitrary-precision
scalar-display guarantee is made.

In Classic, Boolean selection is red/white; accumulated Boolean strength uses
`clip(hits/L,0,1)^0.6`. Residues use the existing ten-colour cyclic palette after
modulus reduction. Möbius uses signed red/grey/blue; Classic divisor/GCD route to
the heatmap colourizer. Scalar colours use the **current layer**, even when the
CSV accumulation contains Boolean hits. They do not become accumulated divisor,
Möbius, residue or GCD sums.

## Approved compact scientific metrics

Let the analyzed nonempty layer interval be `[k0,k1)`, with `L=k1-k0` and Boolean
predicate `P`. For each of the `N` valid planar positions,

$$h_i=\sum_{k=k0}^{k1-1}1_{P(Start+kN+i)},\qquad f_i=h_i/L.$$

One XY layer uses `L=1` and its actual layer index. GUI accumulation at displayed
level `k` includes layers `0..k`, so `L=k+1`. The core supports nonzero layer
subranges; the native accumulation configuration/export contract currently uses
prefixes starting at 0. Selection-mode labels matter: these are occurrences of
the named predicate, not necessarily counts of primes.

| Field | Definition / denominator | Unit and validity |
|---|---|---|
| hits, frequencies | h_i in [0,L], f_i=h_i/L | Occurrences; dimensionless frequency over actual analyzed layers |
| total_selected | sum_i h_i | Occurrences, not distinct positions |
| active_positions, inactive_positions | A=count(h_i>0), N-A | Positions |
| alive_density | A/N | Dimensionless occupied-position fraction |
| global_density | sum_i h_i/(N L) | Dimensionless occurrence fraction |
| row_counts | R_r=sum over valid cells of row r of h_i | Occurrences in that logical row |
| row_densities | R_r/(w_r L) | Dimensionless occurrence fraction, not row active-position fraction |
| hit_histogram | H_t=count(h_i=t), including t=0 when present | Position count per exact hit value; sum H_t=N |
| global_entropy | -sum_t (H_t/N) log2(H_t/N), nonzero buckets only | Bits; histogram entropy, not spatial entropy |
| step | N | Integer progression increment |
| phi_ratio | φ(N)/N | Dimensionless; φ(1)/1=1 |
| omega | Number of distinct prime factors of N | Integer; ω(1)=0 |
| tau | Number of positive divisors of N | Integer; τ(1)=1; this N statistic is distinct from scalar τ(n) mode |

For coprimality define `C_i = [gcd(Start+k0*N+i,N)=1]`. Shifting by a multiple of
`N` preserves this condition. `coprime_count` and `noncoprime_count` are the sizes
of these two groups of valid positions. `coprime_alive_count` and
`noncoprime_alive_count` count **active** positions in each group.
`coprime_alive_ratio` divides the first active count by `coprime_count`;
`noncoprime_alive_ratio` analogously divides by `noncoprime_count`. These are
conditional occupancies, not occurrence densities. An empty group's calculated
ratio is the consolidated convention **0.0**, not a claim about an undefined
population. At `N=1` the noncoprime group is empty. Histograms with a single
occupied bucket have entropy 0, including `N=1` for any valid hit count.

The XY metrics API requires exactly `N` compact integer hits; a flattened padded
canvas of length `X*Y != N` is rejected. External cells never affect a numerator
or denominator. A fixed-row XZ native metric document calculates only
`total_selected` and `density=selected/(Z*w_r)`. Its `global_entropy` is
`unsupported`; XY global-hit statistics are not silently assigned to XZ.

Metric-export records distinguish `calculated` with a value from `undefined`,
`unsupported`, `deferred` and `not_applicable` with reasons and no invented zero.
Gradient, local entropy, edges, FFT, random baseline, beauty and structural
families are deferred for Triangular; autocovariance and residuals have no
triangular contract; placement distance is not applicable with Linear alone.
Public moments, extrema and quantiles are not authorized scientific metrics.
Colour-range endpoints are presentation metadata, not new scientific extrema.
Coprimality is not primality or a prediction of finite-depth prime counts;
patterns, entropy and density are not significance tests or distribution laws.

## GUI procedure and authentic figures

1. Begin in a small configuration and select an **odd X** explicitly, then choose
   **Geometry → Triangular** and CPU (Auto is CPU for Triangular). Enter independent
   Y and Z. Choosing Triangular while X is even is refused; changing X to even
   afterwards clears/invalidate the old result, leaves a neutral canvas and
   disables Draw/incompatible actions. Correct X to restore validity.
2. Select the mode and Parameter if applicable. **Plane XY**, Level and the
   **Accumulate 0..k on orthogonal axis** checkbox choose one layer or a prefix.
   The slider text is one-based for navigation; stored indices are zero-based.
3. For **Plane XZ**, Level selects a logical row, not a layer. Overlay is disabled;
   the vertical image dimension runs over all Z layers.
4. Classic, Heatmap and Normalized heatmap are the supported triangular views.
   Wheel zooms, drag pans, and Shift+wheel changes level. Numbers/Grid are display
   overlays; tooltip strings are produced on demand for valid cells only.
5. Draw the current valid configuration before exporting. Use **Export triangular
   bundle**, **Save triangular configuration** or **Load triangular configuration**.
   Keep each bundle's files together. The GUI refuses stale data or unsupported
   configuration ranges/strategies rather than silently clamping a loaded config.

**J-UI-001, accepted documentation treatment:** generic controls still offer
Gradient, Local entropy, FFT 2D and GPU. A triangular unsupported view is refused
and restored to Classic with a status message; GPU is restored to CPU with the
CPU-only label. An incompatible preset leaves the configuration unchanged with
a message. The 3D/scan/FFT/comparison action buttons are disabled. Read the
**effective control values and provenance**, not the initially requested choice.
No triangular spatial/FFT/GPU result is produced by those choices. The author
accepted this nonblocking UX observation with this note; no GUI fix is implied.

![Authentic triangular candidate XY layer with valid contiguous centred rows and the three export/configuration actions.](../screenshots/triangular-candidate-xy.png)

Figure: actual unretouched STEP14I-B Qt offscreen capture, runtime 1.1.0;
X=19,Y=10,Z=8,Start=1,Primes,unused parameter=2,Linear,XY layer0,overlay off,
Classic,Numbers/Grid on,effective CPU. N=100 and 25 primes in the displayed first
layer. This figure uses Z=8; the Z=100 numerical example below is a different
volume with the same first layer. Capture source and limitations are recorded
in the [screenshot index](../screenshots/README.md).

![Actual even-X invalid state: validation in settings and a neutral canvas.](../screenshots/triangular-candidate-invalid.png)

Figure: actual invalid X=18,Y=10,Z=8 state; there is no scientific result for
that invalid configuration. The error belongs to settings, not an oversized
canvas overlay. These offscreen images are not new real-display author tests.

Heatmap uses integer/current scalar values for a single layer and raw hits for a
Boolean accumulation. Normalized heatmap can begin with h/L for Boolean overlays
or source normalization for other fields; the colourizer then rescales the finite
valid displayed range. Its transfer uses
`clip((value-low)/max(1e-15,high-low),0,1)` and blue→white→red. Thus a normalized
frequency image does **not** promise an absolute fixed 0..1 colourbar. Padding is
RGB(190,190,190); the viewport has no drawn quantitative colourbar. PNG descriptors
record the effective field, transforms, presentation ranges and absent legend.
For the first normalization stage outside Boolean overlays, the implementation
uses `(source-source_min)/max(1,source_max-source_min)` on the valid source range;
Boolean overlays already supply h/L. The subsequent colour-range stretch above
is a separate stage, including for constant fields.

## Computational architecture and resource limits

`TriangularGeometry` owns widths/offsets/mapping identity; `TriangularLinearMapping`
provides exact integers; `TriangularLayers` provides classification, accumulations
and fixed-row sections; `triangular_metrics` uses compact hits and
`compact_metrics`. No SciPy or new spatial model is added. The two PAL predicates are documented
in the [PAL guide](palindromic_modes.md); canonical geometry is unchanged.
Triangular computation is CPU-only; CUDA is **DEFER**, while the existing
rectangular CUDA routing remains separate and not newly GPU-certified here.

| Strategy | Actual work | Limitation |
|---|---|---|
| integral | Classify the requested layer range together and reduce | May materialize T for the explicit computation |
| blocked | Classify bounded groups and add their counts | Block size controls workspace; not a universal performance promise |
| streaming | Classify one layer at a time and accumulate N hits | Default; GUI accumulation uses block_layers=1 |

XZ copies the requested row and releases each full classified scalar layer before
the next. Mapping admission counts the arange input and offset-result temporary.
The lazy tooltip provider retains successful display arrays, not global strings.
The numerical producer and the progressive export writer are separate: the
writer consumes an owned compact snapshot, uses a 64 KiB buffer and does not
materialize T to write N XY accumulation rows. XZ output is proportional to
`Z*w_r`. Histogram/metric verification still needs compact workspace. Completion
verification can run synchronously; cancellation is cooperative between bounded
steps, not hard real time.

The export GUI advances a generator via QTimer with modal progress and Cancel;
it creates no new QThread. Existing rectangular scans use ScanWorker/QThread.
The consolidated teardown waits for thread cleanup before deferred thread
release/Python reference release. Application close cancels exports, including
before their first timer tick, and existing workers retain their ownership
protections. This fixes identified lifecycle defects, not the unknown origin of
[R08-08](../KNOWN_ISSUES.md#r08-08--intermittent-native-crash).

The general memory-budget risk remains **OPEN**, accepted by the author as a
documented limitation. Admission is an estimate of **additional** operation
memory, not a cap on total RSS or a global reservation. Python metadata, retained
cache/sieve, simultaneous phases/old results, native GUI resources and allocator
pressure are not universally bounded. Large Start/mode parameters can matter as
much as dimensions. Requests can be refused, slow down, fail with MemoryError or
be terminated under pressure. Use sequential operations, begin moderately,
monitor resources, retain completed results and verify output after interruption.
No universal safe X/Y/Z limit, OOM-free claim or thread-safety certification is
made. T14-GUI-MEM-01 is **CLOSED only for the eager-tooltip defect**.

Measured STEP14J tooltip providers were 64 bytes at N=110,1395,15251; lookup p95
was approximately 1.95–2.12 microseconds in those diagnostic runs. For N=520,
Z=10 versus1000, the writer exported520rows for T=5200 versus520000 with about
1.35MB traced peak. These measurements exclude some native memory and do not
promise full GUI rendering speed or universal performance. Forty-window resource
observations and finite regression campaigns do not prove absence of leaks.

## Native bundles, schemas and integrity

Triangular contracts are separate from rectangular 1.1.0 CSV/sidecar formats.
The **schema namespace 1.0** is not the application release version. Four files
declare JSON Schema **Draft 2020-12**:

| Contract | Exact document namespace | Schema |
|---|---|---|
| Configuration | pga.triangular.configuration/1.0 | [configuration](../schemas/triangular_export/configuration.schema.json) |
| Metrics | pga.triangular.metrics-export/1.0 | [metrics](../schemas/triangular_export/metrics.schema.json) |
| Provenance | pga.triangular.provenance/1.0 | [provenance](../schemas/triangular_export/provenance.schema.json) |
| Visual | pga.triangular.visual/1.0 | [visual](../schemas/triangular_export/visual.schema.json) |

The fifth file, [csv_tables.schema.json](../schemas/triangular_export/csv_tables.schema.json),
is a **CSV descriptor**, `pga.triangular.csv-tables/1.0`, not a JSON Schema.
Original candidate labels in schema identifiers/annotations are preserved;
`schema_status=approved` in native documents records contract approval, not a
published application release. No schemas were changed for this documentation.

Required files inside a newly reserved bundle directory:

- `configuration.json`: geometry/revision, X/Y/Z/Start/Linear, mode/parameter,
  selection, requested CPU, strategy/block size where applicable, display options.
- `data.csv`: only valid observations in deterministic order.
- `metrics.json`: authorized calculated metrics and explicit unavailable states.
- `data.csv.manifest.json`: native provenance, observed files and execution state.

Configuration fields are `geometry` (`kind,x,y,z,start,placement,revision`),
`arithmetic` (`mode,parameter`), `selection`, `processing` and `visual`.
Selection is exactly one of `xy_layer` with zero-based `layer`,
`xy_accumulation` with `layer_start=0` and exclusive `layer_stop`, or `xz_section`
with fixed `logical_row`. Processing records `backend_requested=CPU` and an
explicit `strategy`/positive `block_layers` for accumulation; these two fields
are null for a layer or section. Visual configuration records `view`,
`show_numbers` and `show_grid`. Unsupported combinations are rejected.
Metrics and provenance retain definition identifier `pga.compact-metrics/14GB-1`.

The optional paired `preview.png` and `preview.visual.json` describe the actual
viewport, numeric source/configuration identity, orientation, mask, pixel size,
DPR, zoom/pan, field, colormap, normalization and legend. Numeric CSV governs
reconstruction; fonts, Qt/renderer, DPI and viewport prevent universal screenshot
byte identity. Do not treat this illustrative PNG as a numerical array.

CSV is UTF-8 without BOM, semicolon-delimited, LF, Boolean0/1, empty nullable
scalar token and finite binary64 `.17g`. Headers are exact:

```text
# XY layer and fixed-row XZ
compact_index;row;local_column;x;u2;layer;global_index;integer;selected;scalar_value;hits;frequency
# XY accumulation
compact_index;row;local_column;x;u2;base_integer;step;hits;frequency
```

The `#` lines above are explanatory, **not emitted CSV comments**. XY rows are
ordered by logical row then local column; XZ rows by layer then local column for
one fixed logical row. `scalar_value` is present only for the four scalar modes,
otherwise empty. In a layer/XZ row hits=selected and frequency=selected/1. In an
accumulation `base_integer` is the layer0 value, `step=N`, `hits=h_i` and
`frequency=h_i/L`. No unqualified integer column stands in for the progression.
CSV `row` is logical r even in XZ; `local_column` is c; CSV `x` is centred u and
`u2=2*x`. CSV `x` is not the geometry's input base width X, and local c is not the
dense display column C. XZ display row k and stored logical `row` r are distinct.

Native provenance has `software.prototype=false` and **no prototype_sha256**;
an experimental prototype has its own conditional identifier. Actual application
version, observed commit and dirty state are distinct. Source-file hashes observe
relative source/schema paths, not proof of loaded-code identity:
`loaded_code_identity=not_verified`. An archive without Git records unknown
commit/dirty as null, never invented. Uncommitted documentation can make Git dirty
while the functional source files remain identical. Configuration identity hashes
canonical geometry/arithmetic/selection/definition identity; it is not the hash
of the entire saved file or a cryptographic signature of scientific truth.

Manifest `domain` records revision, coordinate convention, widths/offsets,
N/T, inclusive `volume_integer_interval` and `expected_observations`.
`execution` separates requested/effective backend and evidence, strategy/block
size, and observed resource policy. `environment` records Python/NumPy, Qt when
available and platform; production timestamps are observed UTC. Artifact records
use relative `path`, `required`, actual `size`/`sha256` when known and individual
status, while `observations_written` records emitted rows. The manifest does not
hash itself. Native source identity includes the relevant source modules and all
five schema/descriptor files with relative paths, not private account paths.

State handling preserves the authorized provenance addendum: `running` may have
no artifacts yet or actual partial ones; `failed`/`cancelled` can record missing
files with unknown size/hash as null. A present invalid file can have a genuine
byte hash while being structurally/scientifically invalid. A completed required
artifact must be present, complete, have real size/SHA-256 and satisfy its
content/configuration contract. Missing/invalid/unverifiable required files
cannot complete. No fake hashes, sizes or placeholder zeros stand for unknowns.

The writer reserves a new root exclusively, refuses existing destinations and
symlinks, writes owned `.part` files progressively, closes/verifies outputs and
publishes the final manifest via atomic replacement/readback. Cancel/errors
preserve incomplete state and actual partial-byte identity where observable.
This is not a multi-file transaction, a hostile-writer lock or crash/power-loss
immunity; full/unwritable storage may prevent writing a failure manifest. Inspect
completion, required files, sizes and hashes after every interruption.

Four independent questions must stay distinct:

1. Is a schema valid against its declared meta-schema?
2. Does a document satisfy that schema?
3. Do the actual files exist with the recorded bytes and complete contract?
4. Are the numerical results scientifically correct for the requested experiment?

STEP14JG used already-available `jsonschema4.26.0` under Python3.10.13 in an
external isolated environment, with offline bundled Draft2020-12 meta-schemas:
all four effective schemas,5555actual documents,38inherited cases and60additional
probes passed. Separately1842CSV datasets/261893rows and8negative cases passed.
PGA's built-in stdlib validator is a targeted used-keyword subset, **not a claim
of full JSON Schema conformance**. Its exact-int parser rejects integral floats
that JSON Schema's integer semantics admits. This external validation did not
add jsonschema to PGA dependencies or replace independent scientific oracles.

## Small, reproducible examples

Each example uses CPU/Linear, explicitly declared Start and mode. No historical
published data is overwritten; output goes into a fresh temporary directory.

| Example | X/Y/Z, Start, mode | N/T and checked result |
|---|---|---|
| small | 5/3/1,1,Primes | N9/T9, interval1..9, selected2,3,5,7:4 |
| natural | 19/10/100,1,Primes | N100/T10000, interval1..10000,1229selected occurrences across all layers |
| generalized | 7/8/5,-5,Multiples of k,p=3 | N32/T160, interval-5..154,53selected occurrences across all layers |

For generalized position i=0 the progression is -5,27,59,91,123; two terms are
multiples of3, so hits=2 and frequency=2/5. For the natural example the XZ logical
row4 has width9 and900observations across100layers. A current first-layer scalar
colour, if selected instead, would not replace these Boolean accumulation counts.

The following is an executable API procedure from the repository root using the
existing application dependencies. It is not a new command-line interface.
`APP_VERSION` remains1.1.0 until a separately authorized version step. A standalone
headless caller may pass the actual version explicitly without importing Qt.
Paste it into a Python session started at the repository root, or execute it
with `python -c`. An externally saved script needs the checkout explicitly on
its Python module search path.

<!-- EXECUTABLE TRIANGULAR EXAMPLE -->
```python
from pathlib import Path
import tempfile
from atlas_engine import GridConfig
from qt_app import APP_VERSION
from triangular_export import (
    make_configuration, prepare_result, export_bundle, verify_bundle,
    save_configuration, load_configuration,
)

root = Path(tempfile.mkdtemp(prefix="pga-triangular-doc-"))
cases = [
    ("small", GridConfig(x=5, y=3, z=1, start=1, mode="Primes", param=2,
                         geometry="Triangular")),
    ("natural", GridConfig(x=19, y=10, z=100, start=1, mode="Primes", param=2,
                           geometry="Triangular")),
    ("generalized", GridConfig(x=7, y=8, z=5, start=-5,
                               mode="Multiples of k", param=3,
                               geometry="Triangular")),
]
for name, grid in cases:
    selections = [
        ("layer", "XY", 0, False),
        ("accumulation", "XY", grid.z - 1, True),
        ("section", "XZ", min(4, grid.y - 1), False),
    ]
    for kind, plane, depth, overlay in selections:
        config = make_configuration(grid, plane, depth, overlay)
        saved = root / f"{name}-{kind}.json"
        save_configuration(saved, config)  # refuses replacement
        loaded = load_configuration(saved)
        assert loaded == config
        first = root / f"{name}-{kind}"
        replay = root / f"{name}-{kind}-replay"
        export_bundle(first, prepare_result(loaded), application_version=APP_VERSION)
        export_bundle(replay, prepare_result(loaded), application_version=APP_VERSION)
        assert verify_bundle(first)["status"] == "completed"
        assert (first / "data.csv").read_bytes() == (replay / "data.csv").read_bytes()
print(root)
```

This produces nine configurations and nine replay pairs, not a large public
example archive. CSV equality is checked; manifests legitimately differ in UTC,
Git context or environment. Native bundle verification is a necessary integrity
check, not a substitute for the independent Fraction/trial-prime/modulo checks
used for the table. GUI loading can refuse otherwise-valid headless values outside
GUI ranges or accumulation strategies other than streaming/block_layers=1.

## Capability matrix and validation scope

| Capability | Rectangular | Triangular candidate |
|---|---|---|
| Arithmetic modes | Supported:15 | Supported:15, same predicates |
| Placement | Supported:14 | Supported:Linear; alternatives not supported |
| XY layer / accumulation | Supported | Supported, compact valid domain |
| XZ | Slice/row-axis accumulation supported | Fixed logical-row section only |
| YZ | Supported | Not supported |
| Global compact hit metrics | Existing rectangular metrics | Supported XY definitions above; XZ limited to counts/density |
| Gradient/local entropy/edges/FFT | Existing supported paths | Deferred/not supported |
| Random baseline / beauty / structural | Existing supported paths, methodological limits remain | Deferred/not supported |
| Placement distance | Descriptive comparison supported | Not applicable with Linear alone |
| CUDA | Existing optional routing; real hardware not certified by these audits | DEFER, not implemented |
| 3D / scans / placement comparison | Existing supported paths | Not supported |
| Configuration/export | Legacy1.1.0 preserved | Separate versioned triangular bundles |
| Viewport PNG | Illustrative supported capture | Illustrative paired capture with descriptor |
| Memory/stability guarantees | Preventive estimates and known risks | Same limitations; no universal guarantee |

Consolidated validation, not counts of unique nonoverlapping experiments:
254tests (253PASS,1expected CUDA skip); repeated474datasets/820209comparisons and
474roundtrips; new67geometric and130arithmetic configurations,390datasets and
1431684additional comparisons across geometry/mapping/arithmetics/strategies/
science/exports, not all export-only. Rectangular comparisons covered2184
projections and34metric sets. STEP14J's24fresh targeted Qt processes observed no
crash; these finite offscreen runs do not resolve R08-08 or certify all platforms.
The5555JSON and1842CSV standard-validation figures are separate, overlapping
contract checks; do not sum them into a unique scientific sample size.

The author conditionally accepted **R08-08 HIGH/OPEN**, the **OPEN** general memory
limitation, and the documentation treatment of J-UI-001 for planned1.2.0.
Acceptance does not close/declassify risks or authorize publication. Follow
[Known Issues](../KNOWN_ISSUES.md): save completed results/settings, use sequential
operations, verify completion/file integrity and repeat interrupted exports.
Research I/II reports/data/scripts/provenance remain their original studies;
triangular features are not retrospectively attributed to them. Research III is
separate and not completed by these application features. The previous-repository
archive is not integrated here; case-insensitive collisions, test/compile isolation,
packaging and integrity require a separately authorized HIST06 step.

## PAL extension scope

Both PAL modes preserve original integer positions, including unselected cells.
Triangular remains Linear-only, with integral/blocked/streaming accumulations,
XY counts/hits/frequencies and fixed-row XZ. Metric contract 14GB-1 and valid-cell
denominators are unchanged; phi(N)/N is descriptive, not predicted PAL density.
Namespace 1.0 configuration now admits 15 exact identifiers. Earlier readers
may reject the new identifiers; no forward-compatibility guarantee is made.
Rectangular FFT qualification adds no triangular FFT or CUDA capability.
The pre-PAL validation counts above are historical; the [PAL qualification](palindromic_modes.md#qualification-and-risks) reports the later campaign separately.
