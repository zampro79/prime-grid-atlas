# Prime Grid Atlas — Modular Octets

**Arithmetic and geometric characterization of a periodic eight-cell motif**

Author: zampro79 · OCTET-04E editorial text of 4 December 2026, included in the unpublished local software 1.2.1 candidate.

AI assistance: AI systems assisted the analysis and documentation recorded in previous reports and the present editorial revision, layout and document checks. Attributions and results retain their source provenance; the author authorized local integration of the selection; no new mathematical review is asserted. No external mathematical peer review is claimed.

## Abstract

We study an eight-cell geometric motif in the Prime Grid Atlas coprimality mask, distinct from prime distribution and hit multiplicity. For a linearly filled rectangular grid of prime width p > 5 with p ≡ 11 (mod 30), the main characterization concerns the initial layer; retaining the same mask across layers requires a height divisible by 30. Under the stated hypotheses, we prove a periodic partition, its translation lattice, correspondence with the ladder graph P₄ □ P₂ and counting formulas. In the 71 × 30 × 30 benchmark, masks modulo 30 and 2130, overlays and exceptions are distinguished. OCTET-04R documents 1,560 historical-verifier comparisons on the initial layer. The structure is classical with a distinct representation; no primality criterion, universal law of primes or mathematical priority is inferred.


## Contents

- 1. Scientific context
- 2. Origin and conventions
- 3. Geometry
- 4. Arithmetic map and residues
- 5. Lattice and fundamental domain
- 6. Product decomposition and components
- 7. Finite window and counting formulas
- 8. Benchmark 71 × 30 × 30
- 9. Widths and orientations
- 10. Verification and literature
- 11. Limits and conclusion
- 12. Reproducibility
- 13. References

## 1. Scientific context

This note concerns the modular geometry of masks and reuses preserved evidence. Hit multiplicity differs from binary support; finite Research III inferences concern the null and statistics specified in its reports. No octet result proves Research II-A/B or the 30p-A/B spectral conjectures. The SCI-DOC-02 Scientific Companion is a local complementary register, not a publication or separate DOI.

## 2. Origin and conventions

PAGES-10A records the author's identification in the cumulative XY projection of the historical 1.1.0 example, 71 × 30 × 30 cells, Start 1, with zero-based coordinates, x to the right and y down. The centers of the example are (14,2), (13,3), (15,3), (14,4), (16,4), (15,5), (17,5), (16,6). PAGES-10B and 10C record subsequent asset work; the image itself is not a proof. This note uses PGA 1.2.0 as software baseline. The visual source remains historical, not a new 1.2.0 acquisition.

**Definition 1 (motif).** Let ℤ² be the lattice of centers and define

<div class="equation" data-number="1">O₀ = {(i−j, i+j) : 0 ≤ i ≤ 3, 0 ≤ j ≤ 1, i,j integers}. <span>(1)</span></div>
![Normalized motif](figures/en/01_normalized.svg)

Figure 1. Normalized motif

## 3. Geometry

O₀ has 8 points, a 5 × 5 bounding box and two parallel four-point diagonal sequences; the apparent sign of the angle depends on the y-axis convention. Its center is (1,2). The point configuration is invariant under reflection in y−2 = x−1 and y−2 = −(x−1), and under 180° rotation about the center, but not under 90° rotation. Four-neighbour adjacency gives 8 singleton components; eight-neighbour adjacency gives one component with 10 edges.

The centers have a parallelogram convex hull with sides (3,3) and (−1,1), hence area 6. The union of the 8 unit squares has area 8; the convex hull of those squares has area 15: it is the Minkowski sum of the centers’ parallelogram and a unit square, hence 6 + 4 + 4 + 1. These areas differ from the area 30 of the fundamental parallelogram below. Squares are centered on the points; a uniform translation does not change their areas.

![Reduced residue classes](figures/en/02_residues.svg)

Figure 2. Reduced residue classes

![Convex hull of centers](figures/en/03_hull.svg)

Figure 3. Convex hull of centers

## 4. Arithmetic map and residues

For valid grid coordinates, n(x,y,z) = s + x + Xy + XYz. In the benchmark X=71, Y=30, Z=30, s=1:

<div class="equation" data-number="2">n = 1 + x + 71y + 2130z ≡ 1 + x + 11y (mod 30). <span>(2)</span></div>
**Proposition 1 (residues).** For O₀ translated by (a,b), put t ≡ 1+a+11b (mod 30). The eight residues are t+12i+10j. All are coprime to 30 if and only if t ≡ 7 (mod 30). Modulo 2, t must be odd; modulo 3, t and t+1 must both be nonzero, so t ≡ 1; modulo 5, the four values t+2i must avoid 0, so t ≡ 2. The Chinese remainder theorem yields t ≡ 7. The residues are exactly {1,7,11,13,17,19,23,29}, each once. Coprimality is not primality.

## 5. Lattice and fundamental domain

**Proposition 2 (lattice).** The difference lattice of admissible origins is

<div class="equation" data-number="3">L = {(a,b) ∈ ℤ² : a + 11b ≡ 0 (mod 30)}<br>  = ⟨(3,−3), (5,5)⟩. <span>(3)</span></div>
Both generators lie in the kernel, are perpendicular and have determinant of absolute value 30. The map (a,b) ↦ a+11b modulo 30 is surjective, so the kernel has index 30 and these vectors are a basis. For Start 1 the origins are the coset a+11b ≡ 6 (mod 30), for example (6,0)+L. The mask is periodic under L.

For the normalized origin use V₇ = {(x,y): gcd(7+x+11y,30)=1} and

<div class="equation" data-number="4">F = (−1,1) + [0,1)(3,−3) + [0,1)(5,5). <span>(4)</span></div>
F is a half-open fundamental domain of area 30 and F ∩ V₇ = O₀. Indeed, writing x=i−j and y=i+j, its inequalities are −2 ≤ −2j < 4 and 0 ≤ 2i < 10: i=0,…,4 and j=−1,0,1. The conditions modulo 3 and 5 exclude j=−1 and i=4 respectively. The original Start 1 mask V₁ is different: (x,y) ∈ V₇ if and only if (x+6,y) ∈ V₁. The expression F ∩ ℤ² ∩ V = O₀ in OCTET-02V §5 requires this change of origin: if V denotes V₁, it is false, since (2,2) ∈ O₀ but gcd(1+2+22,30)=5. The historical code checks that O₀ lies in F, not the equality with V₁.

![Fundamental domain](figures/en/04_fundamental.svg)

Figure 4. Fundamental domain

## 6. Product decomposition and components

**Proposition 3 (partition and graph).** The transformation x=i−j, y=i+j has determinant 2. It bijects ℤ² onto the parity sublattice x+y even; it is not unimodular on all of ℤ². Every point of V₇ has x+y even, and

<div class="equation" data-number="5">7+x+11y = 7+12i+10j.<br>i mod 5 ∈ {0,1,2,3},     j mod 3 ∈ {0,1}. <span>(5)</span></div>
Thus the support consists of discrete 4 × 2 blocks in (i,j), separated by the excluded classes i ≡ 4 (mod 5) and j ≡ 2 (mod 3):

<div class="equation" data-number="6">V₇ = ⊔ {O₀ + k(5,5) + m(−3,3) : k,m ∈ ℤ}. <span>(6)</span></div>
The union is disjoint and covers the discrete support; it is not a continuous plane tiling. For points of the appropriate parity, eight-neighbour adjacency in (x,y) corresponds exactly to four-neighbour adjacency in (i,j). The separated blocks are therefore connected components, each with the known ladder graph P₄ □ P₂. This graph equivalence does not assert that the original union of cells is congruent to a rectangle of edge-connected squares.

![Transformed coordinates](figures/en/05_coordinates.svg)

Figure 5. Transformed coordinates

![Ladder graph](figures/en/06_ladder.svg)

Figure 6. Ladder graph

## 7. Finite window and counting formulas

**Proposition 4 (counts).** Let X=p, where p is prime, p>5 and p ≡ 11 (mod 30), with integer height Y ≥ 1 and integer Start s. For a single layer z=0 the formula applies to any Y; using the same mask on every layer requires Y ≡ 0 (mod 30), making pYz a multiple of both 30 and 30p. A complete motif has integer origin a ∈ [1,p−4], b ∈ [0,Y−5], and s+a+11b ≡ 7 (mod 30). Let r_b be the representative in {0,…,29} of 7−s−11b and define

<div class="equation" data-number="7">C(r; A,B) = max(0, floor((B−r)/30) − floor((A−1−r)/30)).<br>N₃₀(p,Y,s) = Σ_{b=0}^{Y−5} C(r_b; 1,p−4). <span>(7)</span></div>
An empty sum is zero. For the mask modulo 30p remove column c=(−s) mod p: the motif occupies every integer x-coordinate from a−1 to a+3. Consequently

<div class="equation" data-number="8">N₃₀ₚ = N₃₀ − Σ_{b=0}^{Y−5} C(r_b; max(1,c−3), min(p−4,c+1)). <span>(8)</span></div>
The formulas count motifs fully contained in the window, not components in an arbitrary overlay. They do not imply actual prime occupancy at arbitrary depth. This form is equivalent to OCTET-02 §8: C(r;1,p−4) = floor((p−4−r)/30) − floor(−r/30). The column subtraction uses the same interval intersection. OCTET-02 assumes Y ≥ 5; for Y < 5 the sum is empty.

For p=30k+11, Y=30, s=1, N₃₀=26k+7 and N₃₀ₚ=26k+6. Each increment of p by 30 adds one solution for each of the 26 rows b=0,…,25; at k=0 there are 7. The excluded column c=p−1 removes exactly the origin a=p−4, b=19. The six checked widths are p=11,41,71,101,131,191. The primality assumption on p is needed for interpreting the 30p mask as removal of a single column.


## 8. Benchmark 71 × 30 × 30

| Support | Cells | Complete octets | Isolated octets |
|---|---:|---:|---:|
| Mask modulo 30 | 568 | 59 | 59 |
| Mask modulo 2130 | 560 | 58 | 58 |
| Corrected overlay | 560 | 58 | 58 |
| Total overlay | 564 | 58 | 57 |

An occurrence by inclusion contains all eight points; it is isolated if it equals an eight-neighbour component. A fragment is a nonempty incomplete intersection of an infinite partition element with the finite support. There are 25 fragments and 96 cells modulo 30, and 24 fragments and 96 cells modulo 2130. Column x=70 is excluded by coprimality with 71. The four additional total-overlay cells are (1,0), (2,0), (4,0), (70,0); they create no new complete octet but the motif at origin (6,0) ceases to be isolated.

In the archived dataset, corrected support coincides with the mask modulo 2130: saturation is observed for this benchmark, not proved universally. The hit field records multiplicities whereas a binary overlay records presence. Exceptional cells reflect the difference between the presence of some prime divisors and coprimality; the mask's structure does not predict primality.

![Complete octets](figures/en/07_full.svg)

Figure 7. Complete octets

![Partial fragments](figures/en/08_fragments.svg)

Figure 8. Partial fragments

![Excluded column](figures/en/09_column.svg)

Figure 9. Excluded column

![Exceptional cells](figures/en/10_exceptions.svg)

Figure 10. Four exceptions in blue on a red modulo 30 mask background. The background includes cells in column x=70 excluded modulo 2130: the drawing highlights exceptions and is not an exact rendering of the total 564-cell support.

## 9. Widths and orientations

For the original orientation (i−j,i+j), the mask modulo 30 admits complete motifs for X ≡ 11 or 29. For the reflection (−i+j,i+j), this holds for X ≡ 19 or 1. Among the classes coprime to 30, the others admit no complete motif in these two orientations. Admissible initial residues t are: original 11 → {7}, 29 → {1,13,19}; reflected 19 → {23}, 1 → {11,17,29}. Classes 11 and 19 give the corresponding isolated partitions; classes 29 and 1 can have overlaps and repeated residues. For example, with X ≡ 29 and t=1 the residues alternate only between 1 and 29; translating the motif by (1,1) preserves the initial residue and overlaps it. This classification concerns the masks, not every possible motif or orientation.

![Orientations](figures/en/11_orientations.svg)

Figure 11. Orientations

![Counting formulas](figures/en/12_counts.svg)

Figure 12. Counting formulas

## 10. Verification and literature

The accompanying independent verifier uses preserved definitions and data without regenerating primes; NumPy is needed for the NPZ comparison. OCTET-04R reports that the historical OCTET-02V §12 code, not distributed here, was recovered and run with only two data paths adapted: all 1,560 comparisons across six widths, ten heights, thirteen Start values and two masks passed. An independent check of the same matrix also passed. Comparisons concern the initial layer z=0; Y=0 is an empty test case, not a physical grid.

Pritchard [1] discusses the wheel sieve and residue classes; Bender and coauthors [2] a periodic two-dimensional sieve; Kreh and de Wiljes [3] the ladder graph Pₙ □ P₂; Kardos and Palágyi [4] digital adjacency; McManus and Kurlin [5] periodic graphs and sets; Beck and Sanyal [6] lattice-point counting; Stein, Ulam and Wells [7] visualization of primes. None of these attributions claims that the source states the particular PGA partition. See BIBLIOGRAPHY.md for access and locations.

## 11. Limits and conclusion

The tools are classical; the literature search is not exhaustive and does not establish priority. No external mathematical peer review has been performed. The formulas have the hypotheses and orientation stated above; the infinite partition must be distinguished from finite intersections. Coprimality, primality, support and hit intensity are distinct; the motif cannot determine primality. The conclusion is **KNOWN STRUCTURE WITH DISTINCT REPRESENTATION**: a specific PGA formulation and representation, with no claim of an unprecedented mathematical discovery.

## 12. Reproducibility

Proofs and conditions are in the text and MATHEMATICAL_STATEMENTS.md. The historical reproduction of 1,560 comparisons, distinct from the independent check, is documented in REPRODUCIBILITY.md. Historical code and its adapted copy are retained locally and are not distributed here. This revision did not rerun comparisons or regenerate primes. The editorial procedure and integrity checks are documented separately.

## 13. References

[1] P. Pritchard, *Explaining the Wheel Sieve* (1982), https://doi.org/10.1007/BF00264164.

[2] M. A. Bender et al., *The I/O Complexity of Computing Prime Tables* (2016), https://doi.org/10.1007/978-3-662-49529-2_15.

[3] M. Kreh, J.-H. de Wiljes, *Peg Solitaire on Cartesian Products of Graphs* (2021), https://doi.org/10.1007/s00373-021-02289-7.

[4] P. Kardos, K. Palágyi, *Topology-preserving hexagonal thinning* (2012), https://doi.org/10.1080/00207160.2012.724198.

[5] J. McManus, V. Kurlin, *Computing the bridge length* (2025), https://doi.org/10.1107/S2053273325008253.

[6] M. Beck, R. Sanyal, *Combinatorial Reciprocity Theorems* (2014), https://page.mi.fu-berlin.de/sanyal/teaching/crt/CRT-Book-Online.pdf.

[7] M. L. Stein, S. M. Ulam, M. B. Wells, *A Visual Display of Some Properties of the Distribution of Primes* (1964), https://doi.org/10.2307/2312588.

[8] Prime Grid Atlas, *OCTET-02 — Arithmetic and geometric formalization*, historical report retained locally and not distributed; identifier and hash in PROVENANCE.md.

[9] Prime Grid Atlas, *OCTET-02V — Independent mathematical and computational verification*, historical report retained locally and not distributed; identifier and hash in PROVENANCE.md.
