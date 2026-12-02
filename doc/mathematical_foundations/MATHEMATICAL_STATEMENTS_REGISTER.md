> **Scope and rights / Perimetro e diritti:** original ICR exposition CC BY 4.0, author zampro79; existing PGA quotations retain MIT. See [provenance, scope and licensing](PROVENANCE_AND_SCOPE.md). Rectangular / Linear / Primes unless a statement says otherwise; no automatic extension to Triangular, PAL or other placements.

# Mathematical statements register / Registro degli enunciati

The full historical ICR-03 statements S01–S13 are reproduced below, with the ICR-04 status update for S10. Definitions are in the bilingual foundations. The original source includes historical references “03A” and “03D”; byte-preserving copies are available under [evidence](PROVENANCE_AND_SCOPE.md). / Enunciati storici completi S01–S13, con aggiornamento ICR-04 di S10; definizioni nei fondamenti.

**Identifier qualification:** `DEF-D1`–`DEF-D6` = common definitions; `ICR04-D1`/`ICR04-D2` = additional rarefaction results. These labels qualify, rather than replace, historical identifiers.

## S01 — historical ICR-03 text

PROPOSIZIONE DIMOSTRATA (C03)
Per ogni p>5 primo, a=p mod30, s∈Z, 0≤x<p e y∈Z/30Z,
C_{p,s}(x,y)=1_{p∤s+x}·1_{gcd(s+x+ay,30)=1}.
Per ogni colonna ammissibile la seconda condizione seleziona esattamente 8 valori di y; esiste esattamente una colonna esclusa e |C|=8(p−1). Segue da riduzione modulo p e 30 e CRT.

## S02 — historical ICR-03 text

LEMMA (C03)
Fissati p>5 primo, s∈Z e a∈U₃₀, definire F_a(x,y)=1_{p∤s+x}1_{gcd(s+x+ay,30)=1} su 0≤x<p, y∈Z/30Z. Allora F_{−a}(x,−y)=F_a(x,y) per ogni cella. È un'uguaglianza fra modelli artificiali sulla stessa griglia, non fra p e q differenti.

## S03 — historical ICR-03 text

PROPOSIZIONE DIMOSTRATA (C04)
Per X,Y≥1, M=XY, s∈Z, porre E_s(x,y)=1 se gcd(s+x+Xy,M)>1 e per qualche z≥0 s+x+Xy+Mz è un divisore primo di M. Allora ∃Z₀∈N tale che ∀Z≥Z₀ e ∀celle, A_{Z,s}(x,y)=max(C_{M,s}(x,y),E_s(x,y)). Dimostrazione completa in 03B con Dirichlet. Questa è una proposizione puntuale, non un bound uniforme.

## S04 — historical ICR-03 text

IDENTITÀ CLASSICA (C02)
Per ogni gruppo abeliano finito G, ogni f:G→C e ogni carattere χ, con C_f(h)=Σ_x f(x+h)conjugato(f(x)) e f̂(χ)=Σ_x f(x)conjugato(χ(x)), vale |f̂(χ)|²=Σ_h C_f(h)conjugato(χ(h)). Per campi casuali quadrato-integrabili l'uguaglianza vale anche dopo aspettativa.

## S05 — historical ICR-03 text

PROPOSIZIONE DIMOSTRATA, nota (C02)
Per M≥1, U_M(n)=1_{gcd(n,M)=1} e C_M(h)=Σ_{n mod M}U_M(n+h)U_M(n), se M=∏_{ℓ^a||M}ℓ^a, allora C_M(h)=∏_{ℓ^a||M}ℓ^{a−1}(ℓ−1 se ℓ|h, ℓ−2 altrimenti), con prodotto vuoto 1. Si dimostra per conteggio locale e CRT.

## S06 — historical ICR-03 text

RISULTATO CONDIZIONALE (C02)
Per ogni T sia G_T un gruppo abeliano finito e f_T,g_T campi casuali quadrato-integrabili. Supponiamo che per ogni h∈G_T, E C_{f_T}(h)−E C_{g_T}(h)=D_T(h)+ε_T(h), dove D_T è una correzione dichiarata. Allora, per ogni carattere χ,
E|f̂_T(χ)|²−E|ĝ_T(χ)|²=Σ_h D_T(h)conjugato(χ(h))+R_T(χ), |R_T(χ)|≤Σ_h|ε_T(h)|.
Se D_T contiene fattori di serie singolare, ciò è una formula condizionale a tale ipotesi; non si assume automaticamente Hardy–Littlewood né che gli errori siano piccoli.

## S07 — historical ICR-03 text

COROLLARIO (C04)
Sotto S03, se E_s=0 e C_{M,s} è non costante, ∃Z₀ tale che per ogni Z≥Z₀, P_{A_Z}=P_C e P̄_{A_Z}=P̄_C. La correlazione Pearson dei vettori considerati vale 1 se, in aggiunta, essi hanno varianza non nulla. Segue da S03 e dalla definizione di DFT.

## S08 — historical ICR-03 text

CONGETTURA FORMALIZZATA DERIVATA (C03)
Fissare s≥2 e una partizione finita non vuota B del toro come in 03A. Per ogni p>5 primo sia b_p il vettore delle masse spettrali normalizzate dei bin. Per T>5, denotare P_a(T)={p≤T : p primo, p≡a mod30}, a∈U₃₀. Quando i denominatori sono positivi, definire W_T come media uniforme di ||b_p−b_q||₂ sulle coppie ordinate distinte p≠q appartenenti alla stessa classe, sommando su tutte le classi; definire B_T analogamente sulle coppie ordinate in classi diverse. La proposta è:

liminf_{T→∞}(B_T−W_T)>0.

La partizione e s sono parametri fissi della singola congettura. Il suo opposto o l'annullamento del margine la falsificano. Una partizione banale con un solo bin dà W_T=B_T=0 e quindi rende l'enunciato falso: questa proposta non è postulata per qualunque partizione. Non identifica necessariamente otto famiglie mutuamente separate; richiederlo è una questione più forte.

## S09 — historical ICR-03 text

CONGETTURA FORMALIZZATA DERIVATA (C05)
Fissare s≥2, d≥1, funzioni G_p dalle maschere p×30 a R^d e scale σ_i>0 predeterminate indipendentemente da T, i=1,…,d. Per coppie di primi porre d_G(p,q)=||diag(σ_i⁻¹)(G_p(C_{p,s})−G_q(C_{q,s}))||₂. Definire W^G_T e B^G_T con gli stessi insiemi di coppie e medie di S08, sostituendo d_G alla distanza spettrale. La proposta è liminf_{T→∞}(B^G_T−W^G_T)>0. Se G è costante la proposta è falsa; essa dipende interamente dalle feature e non segue da S08. Un training effettivo con scale variabili richiederebbe una diversa specificazione.

## S10 — historical ICR-03 text

**Current status / Stato attuale: PROVED BUT DEGENERATE at fixed window and positive scale / DIMOSTRATO MA DEGENERE a finestra fissa e scala positiva.** The historical proposal below is preserved; it is not a general validation of any null.

CONGETTURA FORMALIZZATA DERIVATA (C01)
Fissare X,Y,Z≥1, g definita su campi binari o di conteggio e B:N→N con B(T)≥2. Per ogni T≥3 usare l'ensemble e il campionamento pesato a conteggio esatto definiti in 03D; supporre σ_T²=Var[g(Q)]>0 per T sufficientemente grande. Siano L_T^P e L_T^Q le leggi, con start uniforme t∈{T,…,2T−1}, rispettivamente di (g(P_t)−μ_T)/σ_T e (g(Q_t)−μ_T)/σ_T. La proposta, per i parametri fissati, è

lim_{T→∞} sup_{u∈R}|L_T^P((−∞,u])−L_T^Q((−∞,u])|=0.

È falsificabile se il limite non è zero; un B eccessivo può renderla tautologica. Non è stato stabilito che valga per alcuna scelta non banale, né per tutti gli osservabili.

**Consolidated update:** ICR-04 proves this fixed-window statement under σ_T>0, but its convergence is degenerate from rarefaction; the historical sentence above saying it was unproved has been superseded, not erased. / **Aggiornamento:** ICR-04 la dimostra nel regime dato, ma la convergenza è degenere per rarefazione.

## S11 — historical ICR-03 text

CONGETTURA FORMALIZZATA DERIVATA (C07)
Fissare sequenze p_T>5 prime, s_T≥3, Z_T≥1 e B(T)≥2, e funzioni osservabili G_T dai campi binari p_T×30 a R^d. Sia t uniforme su {s_T,…,s_T+T−1}. Per ogni T,t sia Q_{T,t} la legge di 03D, con X=p_T, Y=30, profondità Z_T, ruota B(T), pesi 1/log n e conteggio condizionato K_t uguale al conteggio dei primi nella finestra. Sia μ_{0,T,t} la media di G_T(A^{Q_{T,t}}) e Σ_{0,T,t} la sua covarianza; scegliere Σ^+ come pseudoinversa. Porre v_{T,t}=G_T(A^P_{Z_T,t})−μ_{0,T,t} e D_{T,t}²=vᵀΣ^+v+||Proj_{ker Σ}v||². La proposta è:

per ogni ε>0, lim_{T→∞} T⁻¹#{t∈[s_T,s_T+T)∩Z : D_{T,t}>ε}=0.

Il termine sul nucleo impedisce alla pseudoinversa di nascondere una differenza; è una scelta derivata, con unità e scale fissate, non la formula originale. Per usare i conteggi si deve sostituire A con H e definire G su H. La variante con riferimento G(C) è un'altra proposizione. L'affermazione non è dimostrata e può fallire; tutte le sequenze e il null devono essere espliciti prima di attribuirle un valore di verità.

## S12 — historical ICR-03 text

CONTROESEMPIO (C06)
Per M=210,s=0, campo coprimo e R_axis definito in 03E, R_axis(7,30)=25/324 e R_axis(30,7)=1057/1296, provati con conteggi interi e Parseval in 03E.

## S13 — historical ICR-03 text

ENUNCIATO CONFUTATO (C06)
L'enunciato «per ogni primo p>5 e ogni fattorizzazione XY=30p, R_axis(p,30)≥R_axis(X,Y)» con start 0 e metrica grezza di 03E è falso: p=7, (X,Y)=(30,7) è S12. Non si attribuisce la confutazione ad altre metriche o restrizioni.

## Additional results / Risultati aggiuntivi

The complete statements, hypotheses and proof references for A1–A4, B1–B2, C1, ICR04-D1/D2 and E1 appear in the [consolidated source](PROVENANCE_AND_SCOPE.md) and in [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md) / [fondamenti IT](MATHEMATICAL_FOUNDATIONS.it.md). F1 is a missing geometric definition, not an asserted theorem. Historical ICR-05 labels D1/D2 correspond to `ICR04-D1`/`ICR04-D2`.

## Qualified common definitions — historical Italian text / Definizioni comuni qualificate

Queste sono definizioni derivate ai fini della revisione; non modificano il protocollo congelato. Tutti gli interi indicati sono esatti, i primi sono positivi e ≥2.

**DEF-D1 — griglia e disposizione.** Per X,Y,Z∈N positivi, M=XY, s∈Z, sia G=Z/XZ×Z/YZ rappresentato da 0≤x<X, 0≤y<Y. L'intero nella colonna è n_s(x,y,z)=s+x+Xy+Mz per 0≤z<Z. La riduzione (x,y)↦s+x+Xy mod M è una biiezione di insiemi, in generale non un isomorfismo di gruppi: il carry in x rende diversi gli shift ciclici del rettangolo e quelli della successione lineare.

**DEF-D2 — campi.** C_{M,s}(x,y)=1_{gcd(s+x+Xy,M)=1}; A_{Z,s}(x,y)=1_{∃0≤z<Z: n_s(x,y,z) primo}; H_{Z,s}(x,y)=Σ_{0≤z<Z}1_{n_s(x,y,z) primo}. Per Z=0, A e H sono nulli. A è binaria, H conta occorrenze: non si identificano i due oggetti.

**DEF-D3 — caso protocollo.** p primo >5, X=p, Y=30, M=30p. U₃₀={1,7,11,13,17,19,23,29}; a=p mod30∈U₃₀. CRT dà |C|=φ(30p)=8(p−1), densità 4(p−1)/(15p).

**DEF-D4 — DFT e potenza.** Per f:G→C, f̂(u,v)=Σ_{x,y} f(x,y)e^{-2πi(ux/X+vy/Y)}. Sia f°=f−mean(f), P_f=|f̂°|². Per f non costante, T_f=Σ_{(u,v)≠(0,0)}P_f>0 e P̄_f=P_f/T_f. Per f costante la potenza normalizzata è indefinita, salvo convenzione esplicita, distinta dal ritorno convenzionale 0 di un software. La trasformata inversa usa il fattore 1/M.

**DEF-D5 — simmetrie ed equivalenza.** Su G sono lecite traslazioni toroidali, riflessioni degli assi e rotazione di 180°. La trasposizione manda G_{X,Y} in G_{Y,X}; rotazioni di 90° cambiano forma per X≠Y. Si distinguono uguaglianza di campi, uguaglianza dopo una permutazione di celle, uguaglianza di spettri con frequenze permutate e uguaglianza di singole metriche. Una traslazione circolare del campo conserva esattamente ogni potenza senza permutazione di frequenze; una riflessione permuta le frequenze. Non tutte le permutazioni di celle conservano l'autocorrelazione o lo spettro.

**DEF-D6 — distanze.** Per vettori nello stesso spazio euclideo, d₂(v,w)=||v−w||₂. Una distanza quoziente rispetto a un gruppo finito H di trasformazioni isometriche è d_H(v,w)=min_{h∈H}||v−h·w||₂: è una pseudometrica sui vettori e una metrica sulle orbite se l'azione è ben definita. Con griglie di larghezza diverse una distanza richiede esplicitamente una mappa comune; non esiste un confronto canonico implicito.


## Complete additional results — preserved consolidated Italian statements

English scientific exposition is in [foundations EN](MATHEMATICAL_FOUNDATIONS.en.md). The Italian consolidated statements and qualifications below are preserved; DEF-D1–D6 are definitions, ICR04-D1/D2 are results.


### A1

**Enunciato completo e ipotesi:** Per p>5 primo, s∈Z, a,b∈U₃₀, F_a(x,y)=1_{p∤s+x}1_{gcd(s+x+ay,30)=1} su 0≤x<p e y mod30; posto c=b⁻¹a mod30, ∀x,y F_b(x,cy)=F_a(x,y). I multinsiemi delle potenze 2D coincidono dopo permutazione delle frequenze.

**Stato matematico:** Dimostrato; CRT e automorfismo ciclico. **Dipendenze e attribuzione / originalità:** Azione delle unità nota; [Morris](https://arxiv.org/abs/math/0411302) consultato solo abstract; formulazione specifica non attribuita. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Stessa griglia; permutazione non necessariamente isometria; non confronta primi diversi. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE CON IPOTESI ESPLICITE.

### A2

**Enunciato completo e ipotesi:** Sotto A1 con b=−a, F_{−a}(x,−y)=F_a(x,y). Le orbite dell’azione {±1} su U₃₀ sono {1,29}, {7,23}, {11,19}, {13,17}.

**Stato matematico:** Dimostrato, corollario di A1. **Dipendenze e attribuzione / originalità:** Conseguenza elementare; [Morris](https://arxiv.org/abs/math/0411302), abstract. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Quattro coppie garantite non costituiscono classificazione completa di altre trasformazioni. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE CON IPOTESI ESPLICITE.

### A3

**Enunciato completo e ipotesi:** Per p>5 primo, s∈Z e la griglia p×30, sia V(x,y)=1_{gcd(s+x+py,30)=1}. Allora la distanza L¹ normalizzata (30p)⁻¹Σ|V−C_{p,s}| vale 8/(30p).

**Stato matematico:** Dimostrato da S01. **Dipendenze e attribuzione / originalità:** Conseguenza elementare della ruota; [Crandall–Pomerance](PROVENANCE_AND_SCOPE.md), sezione consultata. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Non implica convergenza di spettri normalizzati. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE CON ATTRIBUZIONE CLASSICA.

### A4

**Enunciato completo e ipotesi:** Per p>5 primo, s,t∈Z, C_{p,s+pt}(x,y)=C_{p,s}(x,y+t mod30), e C_{p,1−s}(p−1−x,29−y)=C_{p,s}(x,y). Le potenze sono rispettivamente invariate e permutate per inversione di frequenze.

**Stato matematico:** Dimostrato per riduzione modulo 30p. **Dipendenze e attribuzione / originalità:** Conseguenza di periodicità e DFT; [Stanford](https://sep.stanford.edu/data/media/public/sep/prof/waves/dft/paper_html/node4.html), sezione. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** L’inversione cambia start; traslazione orizzontale può avere carry. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE CON IPOTESI ESPLICITE.

### B1

**Enunciato completo e ipotesi:** Per M=XY≥1, s∈Z e celle i con r_i=s+x+Xy, definire τ_i=min{z≥0:r_i+Mz primo} ove esista. Il minimo tempo dopo il quale il limite binario C∨E è raggiunto è Z_sat=max_{i:τ_i<∞}(τ_i+1).

**Stato matematico:** Dimostrato con Dirichlet e finitezza. **Dipendenze e attribuzione / originalità:** Riformulazione di un massimo di primi raggiungibili; [Li–Pratt–Shakan](https://arxiv.org/abs/1607.02543), abstract e introduzione. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Non è il massimo dei minimi positivi per start arbitrario; C non è il limite se E≠0. **Rilevanza PGA:** alta. **Destinazione proposta:** INTEGRAZIONE CON ATTRIBUZIONE CLASSICA.

### B2

**Enunciato completo e ipotesi:** Esistono costanti assolute C,L tali che, per M≥2 e s≤1, una profondità sufficiente è Z₀=1+ceil((max(CM^L,M)−s)/M), con C scelto sufficientemente grande; ogni cella raggiunge lo stato finale entro Z₀.

**Stato matematico:** Conseguenza dimostrata di Linnik e B1. **Dipendenze e attribuzione / originalità:** [Xylouris](https://doi.org/10.4064/aa150-1-4), introduzione sul primo positivo; non si rivendica novità. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Non trasferire il bound come prova per primo dopo start arbitrario. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE CON IPOTESI ESPLICITE.

### C1

**Enunciato completo e ipotesi:** Siano N≥2 e θ∈R fissati, t uniforme in {T,…,2T−1}, I_j(t)=1_{t+j primo}, F_t=Σ_{j=0}^{N−1}I_j(t)e^{−ijθ}, λ_{T,j}=E I_j(t). Se per ogni h=1,…,N−1 vale E[1_{t primo}1_{t+h primo}]=𝔖(h)/(log T)²+o((log T)⁻²), allora E|F_t|²=Σ_j λ_{T,j}+2(log T)⁻²Σ_{h=1}^{N−1}(N−h)𝔖(h)cos(hθ)+o((log T)⁻²).

**Stato matematico:** Risultato condizionale dimostrato, N e θ fissati. **Dipendenze e attribuzione / originalità:** [Torquato et al.](https://doi.org/10.1088/1751-8121/ab0588), abstract, precedente vicino in diverso regime; conseguenza standard non rivendicata nuova. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Non è formula 2D normalizzata né risultato incondizionato sui primi; diagonale esatta. **Rilevanza PGA:** media. **Destinazione proposta:** INTEGRAZIONE COME RISULTATO CONDIZIONALE.

### ICR04-D1

**Enunciato completo e ipotesi:** N=XYZ fisso, t uniforme in {T,…,2T−1}; P_t è il campo dei primi e Q_t un campo nullo con identico conteggio K_t. Per ogni osservabile g definito sui due campi, d_TV(L(g(P_t)),L(g(Q_t)))≤P(K_t>0)≤N π(2T+N)/T→0. Se σ_T>0, la stessa stima vale per la distanza di Kolmogorov dopo centratura e scala comuni.

**Stato matematico:** Dimostrato: accoppiamento e π(x)=o(x). **Dipendenze e attribuzione / originalità:** [Roch](https://people.math.wisc.edu/~roch/mdp/roch-mdp-chap4.pdf), lemma di accoppiamento; [Møller–Vihrs](https://doi.org/10.1111/insr.12501), contesto null. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Convergenza degenere, nessuna conclusione condizionale su K>0; σ=0 indefinita. **Rilevanza PGA:** alta. **Destinazione proposta:** INTEGRAZIONE COME AVVERTENZA METODOLOGICA.

### ICR04-D2

**Enunciato completo e ipotesi:** Nelle ipotesi di S11, se p_T e Z_T sono limitati e t è uniforme su intervalli di T start arbitrariamente traslati, P(K_t>0)→0 uniformemente nello start; quindi D_{T,t}→0 in probabilità, per ogni osservabile definito e il null a conteggio esatto specificato.

**Stato matematico:** Dimostrato nel regime limitato via crivello finito e D1. **Dipendenze e attribuzione / originalità:** [Roch](https://people.math.wisc.edu/~roch/mdp/roch-mdp-chap4.pdf), accoppiamento; applicazione specifica. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Non dimostra S11 per finestre crescenti né valida il null. **Rilevanza PGA:** alta. **Destinazione proposta:** INTEGRAZIONE COME AVVERTENZA METODOLOGICA.

### E1

**Enunciato completo e ipotesi:** Per f non costante su Z/X×Z/Y, con potenza DFT non-DC, R_axis=1 se e solo se esistono u,v tali che f(x,y)=u(x)+v(y) per ogni cella. In particolare, se X=1 o Y=1 allora R_axis=1.

**Stato matematico:** Dimostrato per supporto Fourier e inversione. **Dipendenze e attribuzione / originalità:** Conseguenza di DFT e additività; [NIST](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/twoway.htm), analogia del modello, non attestazione del teorema esatto. **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Campo costante: denominatore zero; metrica e periodicità dichiarate. **Rilevanza PGA:** alta. **Destinazione proposta:** INTEGRAZIONE CON ATTRIBUZIONE CLASSICA.

### F1

**Enunciato completo e ipotesi:** Gli «ottetti modulari» indicano gli otto riquadri inclinati osservati dall’autore; senza loro specifica geometrica non è formulabile un enunciato matematico di identificazione o equivalenza.

**Stato matematico:** QUESTIONE NON VALUTABILE. **Dipendenze e attribuzione / originalità:** Confronti soltanto generali; [ICR-05F](PROVENANCE_AND_SCOPE.md). **Dimostrazione:** [fonte ICR-04](PROVENANCE_AND_SCOPE.md). **Limitazioni:** Nessuna definizione aggiuntiva autorizzata; non sono le otto coordinate per colonna. **Rilevanza PGA:** non valutabile. **Destinazione proposta:** RINVIO PER INSUFFICIENTE FORMALIZZAZIONE.
