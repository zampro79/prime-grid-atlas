# Prime Grid Atlas 1.2.1 — Maintenance & Scientific Documentation Release

Version DOI: 10.5281/zenodo.24875413. Runtime: 1.2.1. The published 1.2.0 release retains DOI 10.5281/zenodo.24764621.

## Software correction and qualification

- Generation-bound scan lifecycle prevents the observed premature replacement of worker/thread references and rejects stale or duplicate callbacks in the qualified cases. Cooperative indirect cancellation keeps partial results and request-based `cancelled` metadata consistent. LIF-01 is **CLOSED — FIX VERIFIED ON QUALIFIED CHECKPOINT** `4a989113ff256a71256f00a2d700c80867a831b8`; published 1.2.0 remains affected by the observed defect.
- G07E PASS WITH GAPS: CPU 301 PASS/4 SKIP; CUDA 304 PASS/1 SKIP, including three hardware tests on NVIDIA RTX 5060 Laptop. Real CPU/CUDA Qt lifecycle and an author-confirmed desktop checklist support the scoped conclusion. Accepted limits include unobserved controlled CUDA cancellation, programmatic geometry-change reachability, partial-metadata export not specifically exercised, inferred `wait()` return, incomplete C++ destruction observation, close within the active cleanup frame not isolated, aggregate author-confirmed desktop checklist, sampled monitoring and host safeguards not equivalent to confinement, and naturally late callbacks not exhaustive.
- The previously qualified 1.2.1 archive at `20ff3bc619a6fc326f7ab6bad8cca0a8fff7234e` recorded CPU 301 PASS/4 SKIP, CUDA 304 PASS/1 SKIP and three real GPU tests PASS. Clean installation and limited CPU/Qt smoke were favorable. The author confirmed the desktop checklist, but its export was not retained for independent verification. HTTP HEAD checks yielded 47 final 200 responses and seven non-conclusive responses among 54 URLs. These results precede this editorial revision; software identity is assessed separately.
- **R08-08 HIGH / OPEN — ROOT CAUSE NOT ESTABLISHED.** Its historical native crash has no proven causal equivalence to LIF-01; no universal thread-safety or crash-freedom claim is made. General memory-budget risk remains open; triangular CUDA is deferred and PAL GPU unsupported.

## Scientific documentation

The distribution includes the [Scientific Companion](doc/scientific_companion/SCIENTIFIC_COMPANION.en.md), modular octet notes and 24 original figures, scientific and conjecture registers, negative results, selected evidence and verifiers, and descriptive Research III cards. Existing Research I/II and ICR remain in their historical locations. C04-Q remains distinct from the original spectral conjecture; the fixed-λ limit attributed to Leung is conditional under its stated assumptions. No new mathematical result, priority claim, external peer review or independent Research III deposit is asserted.

See the [licence scope](LICENSE_SCOPE_v1.2.1.md) and [per-file licence matrix](LICENSES/FILE_LICENSES.csv). Research III PDFs and the full package, the historical OCTET-02V verifier and its adaptation/output remain excluded. Publication and archival actions remain subject to their own decisions.
