> **Scope and rights / Perimetro e diritti:** original ICR exposition CC BY 4.0, author zampro79; existing PGA quotations retain MIT. See [provenance, scope and licensing](PROVENANCE_AND_SCOPE.md). Rectangular / Linear / Primes unless a statement says otherwise; no automatic extension to Triangular, PAL or other placements.

# Prime Grid Atlas — Mathematical Foundations and Scientific Limitations

## 1. Purpose and scientific context

Prime Grid Atlas explores representations of primes and arithmetic structures on grids. Images and differences from null models are observations or exploratory tools; they do not prove a new law. Classical mathematics, its PGA applications, and open questions are distinct. Modular octets are the author's observed inclined frames, not the eight admissible residues per column; their geometric definition remains open.

## 2. Definitions and conventions

Let X,Y,Z be positive integers, M=XY, start s∈Z, 0≤x<X, 0≤y<Y, 0≤z<Z. The linear placement is n_s(x,y,z)=s+x+Xy+Mz. The binary XY projection A_Z(x,y) is 1 if a column term is prime; the hit field is H_Z(x,y)=Σ_z1_{n_s(x,y,z) prime}. The coprime mask is C(x,y)=1_{gcd(s+x+Xy,M)=1}. A and H are not interchangeable. XZ and YZ projections have respective steps X and 1, not the same residue classes modulo M.

On G=Z/XZ×Z/YZ, f̂(u,v)=Σ_{x,y}f(x,y)e^{−2πi(ux/X+vy/Y)}. Let f°=f−mean(f), P_f=|f̂°|² and T_f=Σ_{(u,v)≠0}P_f. When T_f>0, P̄_f=P_f/T_f; otherwise this mathematical normalization is undefined. Row-major carry distinguishes 2D toroidal translations from translation of integers mod M. Historical common definitions D1–D6 are qualified as `DEF-D1`–`DEF-D6`; ICR-04 additional results D1/D2 as `ICR04-D1`/`ICR04-D2`, without renaming historical identifiers.

## 3. Modular geometry — S01, S02, A1–A4

For prime p>5, X=p, Y=30, M=30p, a=p mod30 and U₃₀={1,7,11,13,17,19,23,29}, CRT gives

C_{p,s}(x,y)=1_{p∤s+x}·1_{gcd(s+x+ay,30)=1}.

For each x the map y↦s+x+ay mod30 is a permutation; each nonexcluded column contains exactly eight admissible positions and exactly one column is excluded. Thus |C|=8(p−1), density 4(p−1)/(15p). The field V retaining only the mod30 condition differs from C at eight cells, hence (30p)⁻¹Σ|V−C|=8/(30p).

At the same width p and start s define auxiliary models F_a(x,y)=1_{p∤s+x}1_{gcd(s+x+ay,30)=1} for every a∈U₃₀. If a,b∈U₃₀ and c=b⁻¹a, then F_b(x,cy)=F_a(x,y). Power multisets agree after frequency permutation; c=−1 gives pairs {1,29}, {7,23}, {11,19}, {13,17} by vertical reflection. A general modular automorphism need not be a grid isometry and the equivalence does not identify masks for different primes.

For t∈Z, C_{p,s+pt}(x,y)=C_{p,s}(x,y+t mod30), while C_{p,1−s}(p−1−x,29−y)=C_{p,s}(x,y). Arithmetic classes p mod30 do not prove eight distinct geometric or spectral families. S08 and S09 remain parameterized proposal families.

## 4. Saturation — S03, S07, B1, B2

For each cell with r=s+x+Xy define E_s(x,y)=1 if gcd(r,M)>1 and r+Mz is a prime divisor of M for some z≥0. Dirichlet's theorem supplies infinitely many primes in each reduced class; in other cells a prime term can only be a prime divisor of M. There are finitely many cells, so some Z₀ satisfies A_Z=C∨E_s for every Z≥Z₀. Thus A_Z=C eventually if and only if E_s=0. For M=210,s=2 the initial cell containing 2 is exceptional.

If τ_i is the first z≥0 at which cell i contains a prime, the minimum saturation depth of the actual limiting field is Z_sat=max_{i:τ_i<∞}(τ_i+1). If E=0 and C is nonconstant, after saturation P_A=P_C and P̄_A=P̄_C; Pearson correlation is 1 only when the chosen vector has nonzero variance. Different masks do not by themselves imply different powers.

Linnik supplies absolute C₀,L such that every reduced class modulo M≥2 has a positive prime q≤C₀M^L. When s≤1, a sufficient depth is 1+ceil((max(C₀M^L,M)−s)/M), with C₀ sufficiently large: the positive prime is reachable, and exceptional prime divisors are ≤M. Linnik does not directly bound the first prime after arbitrarily large start. No uniformity or spectral monotonicity follows from Dirichlet.

## 5. Spectral foundations — S04–S06 and C1

For finite abelian G, character χ and C_f(h)=Σ_x f(x+h)conj(f(x)), the classical identity is |f̂(χ)|²=Σ_h C_f(h)conj(χ(h)). The h=0 term is Σ|f|²; for an indicator it is the count. For U_M(n)=1_{gcd(n,M)=1}, the DFT is the Ramanujan sum c_M and, for M=∏_{ℓ^a∥M}ℓ^a, the number of coprime pairs at shift h is ∏_{ℓ^a∥M}ℓ^{a−1}(ℓ−1 if ℓ|h; ℓ−2 otherwise).

For two fields on the same space, power difference and power of the difference differ: with d=f−g, |f̂|²−|ĝ|²=|d̂|²+2Re(d̂ conj(ĝ)). Expected power of the difference requires a joint coupling. A nonperiodic window has different boundary weights from the torus; a 2D placement can have carry. Expectation and random normalization do not automatically commute.

**Conditional 1D result, not a general 2D PGA formula.** Fix N≥2 and θ, t uniform in {T,…,2T−1}, I_j(t)=1_{t+j prime}, F_t=Σ_{j=0}^{N−1}I_j e^{−ijθ}, λ_{T,j}=E I_j. Assuming for each h=1,…,N−1 the pair asymptotic E[1_{t prime}1_{t+h prime}]=𝔖(h)/(log T)²+o((log T)⁻²),

E|F_t|²=Σ_jλ_{T,j}+2(log T)⁻²Σ_{h=1}^{N−1}(N−h)𝔖(h)cos(hθ)+o((log T)⁻²).

The diagonal is exact; 𝔖(h) is the pair singular series. The prediction is conditional; growing N requires uniformity and control of summed errors. Literature uses different regimes and normalizations; see [attributions](ATTRIBUTION_MATRIX.md).

## 6. Statistical limitations — S10, ICR04-D1/D2, S11

Fix N=XYZ, t uniform in {T,…,2T−1}, and a null Q_t with the same prime count K_t as field P_t. If K_t=0, both are empty. For any observable g on the fields, the coupling inequality gives d_TV(L(g(P_t)),L(g(Q_t)))≤P(K_t>0)≤Nπ(2T+N)/T→0. A common increasing affine transformation with σ_T>0 preserves Kolmogorov distance. This proof of S10 is **degenerate**: it does not show that the null reproduces prime geometry conditional on nonempty windows. When σ_T=0, standardization is undefined.

In the derived wheel model with bound B, admissible subsets of size K may be weighted by products of 1/log n and normalized over the finite family; primes equal to a wheel divisor must be retained. A wheel that already identifies the primes exactly makes the null tautological. For S11, uniformly bounded dimensions yield the same rarefaction of nonempty windows even for translated starts; this does not settle the growing regime. Distances to C and to the null mean differ; for singular covariance, the pseudoinverse ignores its kernel, which requires an explicit convention and scale. These observations do not change frozen protocols.

## 7. Negative results — S12, S13, E1

For the coprime field, s=0 and M=210, define R_axis as non-DC DFT power on the axes divided by total non-DC power. With K=48, row sums r_y and column sums c_x, Parseval gives

R_axis=[YΣ_y r_y²+XΣ_x c_x²−2K²]/(MK−K²), MK−K²=7776.

For 7×30, Σr²=84, Σc²=384 and the numerator is 600: R_axis=25/324. For 30×7, Σr²=330, Σc²=288 and the numerator is 6342: R_axis=1057/1296. Hence 25/324<1057/1296. The historical raw inequality R_axis(p,30)≥R_axis(X,Y) for all XY=30p is **refuted**, not an active law. This case does not refute every other aspect-corrected metric.

For every nonconstant field on a periodic grid, R_axis=1 if and only if f(x,y)=u(x)+v(y): all Fourier coefficients off the axes vanish. A constant field has zero denominator. See the [negative-result report](NEGATIVE_RESULTS.en.md) for the complete counts.

## 8. Open questions and modular octets

Open questions include meaningful S08/S09 and nondegenerate S11 instances, uniform saturation and variable start, prime correlations, 2D spectral extensions, and comparison of grids of different widths. None is claimed to be new. “Modular octets” remains reserved for the author's inclined frames; they are not identified with the eight positions per column. A reference representation and later authorization to formalize are needed. See [open questions](OPEN_QUESTIONS.en.md).

## 9. Attributions and provenance

CRT, Dirichlet, Linnik, Fourier/Parseval, Ramanujan and coupling identities are classical; PGA applies their consequences. ICR-05 is a partial literature search: actual reading levels and comparisons are in [attributions](ATTRIBUTION_MATRIX.md), [bibliography](BIBLIOGRAPHY.bib) and [traceability](PROVENANCE_AND_SCOPE.md). Historical limitations are preserved; the new local reconciliation and scoped compatibility assessment are documented in PROVENANCE_AND_SCOPE.md. Physical machine independence is not established.
