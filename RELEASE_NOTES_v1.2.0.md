# Prime Grid Atlas 1.2.0 — local release candidate

Unpublished MINOR candidate, author zampro79. No new DOI, release date, tag or publication is asserted. Published 1.1.0 remains DOI 10.5281/zenodo.24573039. Cite the actual version used; candidate CITATION.cff deliberately omits an unassigned DOI/date.

## Additions, corrections and preserved behavior

- New compact triangular CPU/Linear geometry: positive odd X, independent Y/Z, nearest-half-up odd widths, valid-cell mapping and N=sum(widths); XY layers, cumulative hits/frequencies and fixed-row XZ. No triangular YZ, alternate placement, scan, FFT, random/spatial metrics, 3D or CUDA. Contract 14GB-1 and triangular export/configuration namespace 1.0 stay unchanged.
- Two decimal CPU modes, Palindromic Numbers and Palindromic Primes: direct integer generation and the existing prime engine. Fifteen modes in three groups of five; all 14 rectangular placements, triangular Linear. GPU requests are explicitly unsupported for PAL; Auto remains CPU-backed.
- Existing rectangular NumPy/CuPy routing, projections, local entropy, FFT/metrics and visualization remain within their established contracts. CUDA was already present: the local-entropy correction and finite RTX 5060 Laptop qualification do not introduce universal GPU support. Four legacy classifiers use GPU; nine retain CPU classification with eligible GPU metrics. PAL GPU unsupported; triangular CUDA DEFER.
- GCR/PAL corrections cover invalid-result presentation, late result rejection, responsive sidebar, identified worker destruction/export ordering and FFT dependency diagnostics. R08-08 remains HIGH/OPEN, root cause unknown; no universal thread-safety claim.
- Scoped memory work uses on-demand tooltips, both mapping buffers, released scalar layers and progressive 64KiB export. General memory budget remains OPEN; cancellation may wait for a current sieve call.
- Separate triangular native CSV/configuration/metrics/provenance and optional illustrative PNG, preserving published rectangular formats. Version metadata changes to 1.2.0; scientific arrays and schema versions do not change. One existing provenance assertion is aligned by one ASCII byte under STEP 14L-R.
- Qualified bilingual Mathematical Foundations and Scientific Limitations corpus preserved byte-for-byte, not Research IV. No claim of external peer review, theoretical originality or completeness of bibliography. S13 remains refuted; S08/S09/nondegenerate S11 remain open. Research I/II and their provenance remain intact.

## Compatibility and operation

Use the official unchanged requirements.txt, and requirements-gpu-cuda12.txt only for optional NVIDIA CUDA. Typical installation: python -m venv .venv, activate it, pip install -r requirements.txt, python main.py. These are reader instructions, not installations performed during qualification. See README.md and doc/software_manual.md for shell commands and supported operations. Linux/offscreen CPU and finite CUDA qualification do not establish Windows/macOS or interactive OpenGL certification.

Historical reference suites: CPU 279 PASS/4 skip; CUDA 282 PASS/1 skip, 283 cases each; hardware 3/3. Fresh release results are separate external reports; overlapping campaigns are not summed. MainWindow Start maximum is 999,999. High-Start Research III windows use native APIs, not unsupported GUI claims.

## Science, risks and distribution

Research III v1.0.0 is separate, locally consolidated and unpublished; its exact computational reference remains CUDA-K e1d23572cacbb345db090a229246a22f4ed42615 (tree 6aabedf0d687668ce04da1d38f3c6efaa925a0e2). It is not embedded in this software archive. No new trials, inference or prime-distribution law are claimed. ICR references to runtime 1.1.0 identify the frozen documentary integration snapshot and are intentionally not rewritten for this release.

R08-08 HIGH/OPEN and general memory budget OPEN remain. T14-GUI-MEM-01, CUDA-ERRSTATE and PAL03-D01/D02 are CLOSED only within their documented scopes. J-UI-001 remains nonblocking. Feature freeze persists. HIST-06-B is deferred; the preexisting curated history/ prototype is retained, no new historical archive integrated.

Software and relevant legacy content retain MIT. New ICR exposition retains CC BY 4.0; quotations retain original rights. See LICENSE_SCOPE_v1.2.0.md and the ICR attribution/provenance matrix. Dependency licenses remain independent.

See DISTRIBUTION_v1.2.0.md for candidate manifest/checksum conventions. Verify the separately supplied software ZIP SHA-256, CRC and per-file manifest. Internal administrative evidence ZIPs are not release assets. Release parent is ICR-K-R 3a503ab129c93f0e1e427a4e40f1b302598b5b61; no future release commit is invented. Consolidation, publication and later verification require separate authorization.
