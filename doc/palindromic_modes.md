# Palindromic arithmetic modes — unpublished 1.2.0 candidate

The published baseline remains **1.1.0**; the unpublished release candidate
reports **1.2.0**. This guide describes
PAL-02/PAL-03-C on documentation base
`5abf339316fb404cbb4e9189d72d283ed39a583b`, not a published 1.2.0 release.
The [manual](software_manual.md), [triangular guide](triangular_geometry.md),
[architecture](../ARCHITECTURE.md) and [Known Issues](../KNOWN_ISSUES.md) retain
respectively operational, geometric, implementation and risk details. Research
I/II and their historical evidence are unchanged; no Research III result is claimed.

## Exact catalog and sidebar groups

The mode identifier is its exact displayed string. Existing identifiers are
unchanged: no renumbering, alias replacement or parameterized-base mode.

| Prime research | Scientific controls | Modular diagnostics |
|---|---|---|
| Primes | Coprimes with N | Multiples of k |
| Twin primes | Square-free numbers | Residues modulo N |
| Sophie Germain primes | Semiprimes | Divisor count τ(n) |
| Safe primes | Prime powers | Möbius μ(n) |
| Palindromic Primes | Palindromic Numbers | GCD with N |

These are three groups of five, **15 modes**. Definitions of the 13 established
modes remain in the [full predicate table](triangular_geometry.md#the-fifteen-arithmetic-modes).
Choose `Mode group`, then `Mode` in the sidebar. The control labelled `Parameter`
(N/k) stays stored, but is disabled in both PAL modes and does not influence
classification. Returning to a parameterized mode makes it available again.
An unused retained parameter can still distinguish configuration/cache identities.

## Mathematical contract

**Palindromic Numbers** selects nonnegative integers whose canonical base-10
representation equals its reversal, with no leading zeroes. All one-digit
nonnegative integers are palindromes. Zero is selected only when the admitted
PGA interval actually includes it; negative integers are not selected.
**Palindromic Primes** selects the intersection with primes. One is not prime;
2, 3, 5, 7 and 11 are selected. Both modes return Boolean selections, not new
scalar fields, and introduce no extra parameter or alternative numeral base.

For an even-digit palindrome with digits a_i=a_(2m-1-i),

$$n=\sum_{i=0}^{2m-1}a_i10^i\equiv\sum_{i=0}^{2m-1}a_i(-1)^i\pmod {11}.$$

Paired indices have opposite parity, so each equal-digit pair cancels. Thus
11 divides every even-digit decimal palindrome. A positive prime divisible by
11 must equal 11: **11 is the only even-digit palindromic prime**. This is a
standard elementary property, not a discovery by PGA.

The following are cumulative counts in **inclusive intervals starting at 1**,
not counts of numbers with exactly the final number of digits. Zero is excluded.
They were verified with canonical decimal reversal and independent trial division.

| Interval | Palindromic Numbers | Palindromic Primes |
|---|---:|---:|
| 1–9 | 9 | 4 |
| 1–99 | 18 | 5 |
| 1–999 | 108 | 20 |
| 1–9999 | 198 | 20 |
| 1–99999 | 1098 | 113 |
| 1–999999 | 1998 | 113 |

## Computation, mapping and resources

The implemented generator mirrors relevant half-prefixes directly within the
requested interval; it does not scan every integer using string reversal.
Digit construction and powers of ten use exact Python integer arithmetic before
checked int64 conversion. The scalar predicate uses half-reversal. No floating
point identity test or new primality algorithm is introduced.

Prime candidates skip even digit counts except 11 and eliminate impossible
terminal digits; accepted candidates use the existing CPU sieve in batches of
at most 4096. Preventive admission includes interval masks, mapped/gather output,
workspace, retained sieve and estimated sieve growth. Classification still
requires full-domain Boolean results: sparse candidates do not imply negligible
memory. Existing configuration-keyed caches and shared backend state remain;
run numerical work sequentially. Ordinary volume/cache/accumulation guards apply.

Rectangular supports all **14 existing placements**. Triangular supports only
**Linear**, on its canonical valid domain, with integral/blocked/streaming
accumulations and fixed-row sections as already defined. Selected integers keep
their original numeric positions; the program never packs palindromes into a new
consecutive numbering. Nonselected positions remain part of the domain.

Start/end and the entire interval must fit PGA's checked signed-int64 domain,
with existing dimension/cell/resource guards. GUI Start is limited to
−999999..999999; native configurations can represent a wider checked interval.
No arbitrary new numeric cap is introduced. **Palindromic Numbers** has no
primality work; **Palindromic Primes** can need a large value-dependent sieve
even for a small interval with high Start. A resource refusal is explicit and
must not be interpreted as no selected numbers. PAL-01 benchmark exclusions
were experimental resource decisions, not a general application limit.

Cancellation is cooperative at prefix/batch/result checkpoints; it may wait for
the current sieve/arithmetic call. Synchronous GUI work can delay processing of
close/cancel events. Additional-allocation estimates do not cap total RSS or
ensure immediate cancellation, thread safety or OOM freedom. Generator timings,
classification timings, rendering and export timings are distinct; no universal
performance guarantee follows from small benchmarks.

## Backend and capability matrix

The following applies identically to both new modes; legacy rectangular CUDA
routing is preserved separately and is not certified by this CPU qualification.

| Capability / request | Rectangular PAL | Triangular PAL |
|---|---|---|
| CPU | Supported | Supported |
| Auto | Effective CPU explicitly declared | Effective CPU explicitly declared |
| Explicit GPU | Unsupported; explicit refusal, no silent fallback | Unsupported; explicit refusal, no silent fallback |
| CUDA implementation | Not supported for PAL | DEFER; no triangular CUDA |
| Placement | All 14 existing placements | Linear only |
| Layers, hits, accumulation, frequencies | Existing contracts | Valid-domain compact contracts |
| Sections | XY/XZ/YZ existing routes | XY and fixed-row XZ; no YZ |
| Generic counts/density/entropy/histograms | Descriptive supported routes | XY 14GB-1; XZ counts/density only |
| Prime-specific scans/fast metrics/random baselines | Not extended to PAL | Not supported |
| FFT numerical / view / Save FFT PNG | Supported, qualified GUI path | Excluded |
| Ordinary viewport PNG | Supported with current result/provenance | Supported with visual descriptor/native contract |
| Native configuration and replay bundle | Existing rectangular contracts only | Namespace 1.0, 15 mode identifiers |

An invalid explicit request can be corrected by the GUI's existing guards;
inspect the resulting controls and effective backend, rather than treating the
original request as evidence of GPU computation.

## Scientific interpretation

Counts and hits measure occurrences of the selected population, not necessarily
primes. Frequencies divide hits by the actual analyzed layer count. Density uses
the **whole valid domain**, never just the generated candidate count. In
Triangular XY, with N valid planar cells and L analyzed layers,
`global_density=sum(hits)/(N*L)` and `alive_density=count(hits>0)/N`.
The hit histogram includes zero-hit positions; its Shannon entropy and existing
summaries retain their definitions. Padding is not data. Contract **14GB-1** is
unchanged; XZ exports expose their supported counts/density, not invented XY
entropy. Descriptive modular/coprime partitions retain their denominators.

`phi(N)/N` is a modular diagnostic, **not a prediction of palindrome or
palindromic-prime density**. PAL-D05 restricts use to implemented generic
quantities. Prime-specific statistical models, scan protocols, fast metrics,
random baselines and significance scores are not automatically applicable.
No new score, null model, distribution law or significance claim is introduced.
A visually striking FFT is descriptive and is not a significance test.

## Rectangular FFT and current-result protections

FFT numerical calculation, the `FFT 2D` view and `Save FFT` PNG are distinct
steps. The GUI workflow additionally needs compatible Matplotlib and its
graphic/transitive dependencies. PAL-04-E executed the actual MainWindow controls,
rendering and Save FFT for **Primes, Palindromic Numbers and Palindromic Primes**,
verified PNG integrity, manifest/configuration identity and orientation, then
returned to Classic and continued drawing. Only file-destination selection was
automated; plotting/PNG production was not replaced by a mock. Triangular FFT
remains excluded. Offscreen qualification is not final author display acceptance.

PAL03-D01 diagnoses missing Matplotlib explicitly and does not mislabel a
transitive missing module as Matplotlib absence. PAL03-D02 clears stale canvas,
tooltip, metrics and export provenance when no current valid result exists;
late results for another identity are discarded. Draw/export recover after a
successful valid render. **No valid result** is distinct from a scientifically
computed population with zero occurrences. This supersedes historical 1.1.0
last-successful-viewport behavior for the candidate, without rewriting that release.

## Configurations, export and compatibility

Exact new identifiers are `Palindromic Numbers` and `Palindromic Primes`.
Round-trip preserves mode, retained parameter, geometry and selection settings.
The triangular **namespace 1.0** configuration enum admits all 15 identifiers;
it is not an application version. No other format redesign or schema revision
is implied. Existing 13 identifiers remain valid. Earlier readers may reject
the new values: forward compatibility is not promised and published historical
formats are not modified.

Triangular bundles preserve compact integer positions, selected flags, hits,
frequencies, supported metrics, CSV descriptors, provenance, SHA-256 manifests
and replay contracts. PAL modes introduce no scalar column or invented metric.
Native configuration records CPU; GUI Auto resolves explicitly to that native
CPU contract. Rectangular sidecars retain requested/effective backend distinctions.
Ordinary viewport PNG and FFT PNG remain illustrative exports with effective
source configuration; scan/ranking CSV is not a general current-grid population
export newly enabled for PAL. Verify completion separately from matching hashes.
A matching hash proves byte integrity, not scientific completeness or authenticity.

## Small reproducible comparison

Use the same interval for all three populations: Triangular X=19,Y=10,Z=1,
Start=1,Linear,XY layer0,overlay off,Classic,CPU,retained parameter2. There are
100 valid cells representing 1..100, including unselected positions. Counts are
25 primes,18 palindromes,5 palindromic primes. No figure is needed to establish
these counts; existing authentic triangular illustrations remain historical
Primes captures, not relabelled PAL screenshots. No new PNG assets are added.

Run this from the repository root in an external writable output directory;
it creates only a small set of configuration/bundle files in a temporary directory.

```python
import tempfile
from pathlib import Path
from atlas_engine import GridConfig
from triangular_export import (
    make_configuration, save_configuration, load_configuration,
    prepare_result, export_bundle, verify_bundle,
)
from qt_app import APP_VERSION

root = Path(tempfile.mkdtemp(prefix="pga-pal-example-"))
for mode in ("Primes", "Palindromic Numbers", "Palindromic Primes"):
    grid = GridConfig(19, 10, 1, mode, 2, start=1, geometry="Triangular")
    config = make_configuration(grid, "XY", 0, False)
    name = mode.replace(" ", "_")
    saved = root / (name + ".json")
    save_configuration(saved, config)
    loaded = load_configuration(saved)
    assert loaded == config
    for suffix in ("first", "replay"):
        target = root / (name + "-" + suffix)
        export_bundle(target, prepare_result(loaded), application_version=APP_VERSION)
        assert verify_bundle(target)["status"] == "completed"
    assert (root / (name + "-first") / "data.csv").read_bytes() == (
        root / (name + "-replay") / "data.csv").read_bytes()
print(root)
```

CSV replay bytes agree; manifest timestamps/context need not be identical.
These are finite examples, not a new Research III campaign.

## Qualification and risks

The CPU/FFT environment qualified in PAL-04-E was Python3.10.13,NumPy1.26.2,
Matplotlib3.10.9,Pillow12.3.0,PySide6 6.11.1,pyqtgraph0.14.0,PyOpenGL3.1.10;
`pip check` PASS, no CUDA components installed. These are **observed qualified
versions, not new minimum requirements**; official requirements are unchanged.
Supplemental standard JSON Schema checks used the existing external
jsonschema4.26.0 validator, not a new mandatory runtime dependency.

PAL-04-E recorded277 tests:275 PASS and2 justified skips (hardware CUDA absent;
actual-Matplotlib-absence test inapplicable because Matplotlib present). The
positive permanent Save FFT test ran. There were390 byte-identical legacy
comparisons,32 fresh Qt lifecycle processes,Save FFT GUI3/3,and233/233 candidate
files identical. These overlapping validations are not additive unique samples,
a stability proof or hardware CUDA certification.

R08-08 remains **HIGH/OPEN**; general memory-budget risk remains **OPEN**.
T14-GUI-MEM-01 is **CLOSED only for the eager-tooltip defect**. Triangular CUDA
is DEFER; PAL CUDA unsupported. Prior D01/D02/D03 acceptance remains within its
original scope and is not automatically acceptance of new PAL limitations.
Final author display testing and review remain pending. PAL documentation is
not a Git checkpoint, version update or authorization to publish.
