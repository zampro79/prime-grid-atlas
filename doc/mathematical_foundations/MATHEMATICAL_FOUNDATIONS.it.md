> **Scope and rights / Perimetro e diritti:** original ICR exposition CC BY 4.0, author zampro79; existing PGA quotations retain MIT. See [provenance, scope and licensing](PROVENANCE_AND_SCOPE.md). Rectangular / Linear / Primes unless a statement says otherwise; no automatic extension to Triangular, PAL or other placements.

# Prime Grid Atlas — Fondamenti matematici e limiti scientifici

## 1. Scopo e contesto

Prime Grid Atlas esplora rappresentazioni di primi e strutture aritmetiche su griglie. Le immagini e le differenze rispetto a modelli nulli sono osservazioni o strumenti esplorativi; non dimostrano una nuova legge. Si distinguono matematica classica, applicazioni alla disposizione PGA e questioni aperte. Gli ottetti modulari sono i riquadri inclinati osservati dall'autore, non gli otto residui ammissibili per colonna; la loro definizione geometrica resta aperta.

## 2. Definizioni e convenzioni

Siano X,Y,Z interi positivi, M=XY, start s∈Z, 0≤x<X, 0≤y<Y, 0≤z<Z. La disposizione lineare è n_s(x,y,z)=s+x+Xy+Mz. Una proiezione XY binaria è A_Z(x,y)=1 se un termine della colonna è primo; il campo conteggi H_Z(x,y)=Σ_z1_{n_s(x,y,z) primo}. La maschera coprima è C(x,y)=1_{gcd(s+x+Xy,M)=1}. A e H non sono intercambiabili. Le proiezioni XZ e YZ hanno passi rispettivi X e 1, non la stessa famiglia di classi modulo M.

Su G=Z/XZ×Z/YZ, f̂(u,v)=Σ_{x,y}f(x,y)e^{−2πi(ux/X+vy/Y)}. Sia f°=f−mean(f), P_f=|f̂°|² e T_f=Σ_{(u,v)≠0}P_f. Se T_f>0, P̄_f=P_f/T_f; altrimenti questa normalizzazione matematica è indefinita. Il carry row-major distingue traslazioni toroidali 2D e traslazioni degli interi mod M. Le definizioni storiche D1–D6 sono qualificate come `DEF-D1`–`DEF-D6`; i risultati aggiuntivi ICR-04 D1/D2 come `ICR04-D1`/`ICR04-D2`, senza rinominare gli originali.

## 3. Geometria modulare — S01, S02, A1–A4

Per p>5 primo, X=p, Y=30, M=30p, a=p mod30 e U₃₀={1,7,11,13,17,19,23,29}, CRT dà

C_{p,s}(x,y)=1_{p∤s+x}·1_{gcd(s+x+ay,30)=1}.

Per ogni x la mappa y↦s+x+ay mod30 è una permutazione; ogni colonna non esclusa contiene esattamente otto posizioni ammissibili e una sola colonna è esclusa. Pertanto |C|=8(p−1), densità 4(p−1)/(15p). Il campo V che conserva solo la condizione mod30 differisce da C in otto celle, cioè (30p)⁻¹Σ|V−C|=8/(30p).

Per la stessa larghezza p e lo stesso s definire modelli ausiliari F_a(x,y)=1_{p∤s+x}1_{gcd(s+x+ay,30)=1} per ogni a∈U₃₀. Se a,b∈U₃₀ e c=b⁻¹a, allora F_b(x,cy)=F_a(x,y). I multinsiemi di potenze sono identici dopo permutazione delle frequenze; c=−1 dà le coppie {1,29}, {7,23}, {11,19}, {13,17} mediante riflessione verticale. Un automorfismo modulare generale non è necessariamente un'isometria della griglia e l'equivalenza non identifica maschere di primi diversi.

Per t∈Z, C_{p,s+pt}(x,y)=C_{p,s}(x,y+t mod30), mentre C_{p,1−s}(p−1−x,29−y)=C_{p,s}(x,y). Le classi aritmetiche di p mod30 non dimostrano otto famiglie geometriche o spettrali distinte. S08 e S09 rimangono famiglie di proposte parametrizzate.

## 4. Saturazione — S03, S07, B1, B2

Per ogni cella con r=s+x+Xy, definire E_s(x,y)=1 se gcd(r,M)>1 e r+Mz è un divisore primo di M per qualche z≥0. Per il teorema di Dirichlet ogni classe coprima contiene infiniti primi; nelle altre celle un termine primo può essere solo un divisore primo di M. Essendoci un numero finito di celle, esiste Z₀ tale che per ogni Z≥Z₀, A_Z=C∨E_s. Quindi A_Z=C definitivamente se e solo se E_s=0. Per M=210,s=2 la cella iniziale contenente 2 è eccezionale.

Se τ_i è il primo indice z≥0 per cui la cella i contiene un primo, il minimo tempo di saturazione del limite effettivo è Z_sat=max_{i:τ_i<∞}(τ_i+1). Se E=0 e C non è costante, dopo saturazione P_A=P_C e P̄_A=P̄_C; la correlazione Pearson è 1 solo quando il vettore considerato ha varianza non nulla. Una differenza tra maschere non prova da sola una differenza delle potenze.

Linnik garantisce costanti assolute C₀,L per cui ogni classe ridotta modulo M≥2 ha un primo positivo q≤C₀M^L. Quando s≤1, una profondità sufficiente è 1+ceil((max(C₀M^L,M)−s)/M), per C₀ sufficientemente grande: il primo positivo è raggiungibile, e gli eventuali divisori primi sono ≤M. Linnik non fornisce direttamente il primo primo successivo a uno start arbitrariamente grande. Nessuna uniformità o monotonicità spettrale discende da Dirichlet.

## 5. Fondamenti spettrali — S04–S06 e C1

Per gruppo abeliano finito G, carattere χ e C_f(h)=Σ_x f(x+h)conj(f(x)), l'identità classica è |f̂(χ)|²=Σ_h C_f(h)conj(χ(h)). Il termine h=0 è Σ|f|²; per un indicatore è il conteggio. Per U_M(n)=1_{gcd(n,M)=1}, la DFT è la somma di Ramanujan c_M e, se M=∏_{ℓ^a∥M}ℓ^a, il numero di coppie coprime a distanza h è ∏_{ℓ^a∥M}ℓ^{a−1}(ℓ−1 se ℓ|h; ℓ−2 altrimenti).

Per due campi nello stesso spazio, la differenza di potenze e la potenza della differenza non coincidono: se d=f−g, |f̂|²−|ĝ|²=|d̂|²+2Re(d̂ conj(ĝ)). Le aspettative della potenza della differenza richiedono un accoppiamento congiunto. Una finestra non periodica ha pesi di bordo diversi dal toro; una disposizione 2D può avere carry. Aspettativa e normalizzazione casuale non si scambiano automaticamente.

**Risultato condizionale 1D, non formula generale PGA 2D.** Fissati N≥2 e θ, t uniforme in {T,…,2T−1}, I_j(t)=1_{t+j primo}, F_t=Σ_{j=0}^{N−1}I_j e^{−ijθ}, λ_{T,j}=E I_j. Supponendo per ogni h=1,…,N−1 l'asintotica di coppia E[1_{t primo}1_{t+h primo}]=𝔖(h)/(log T)²+o((log T)⁻²), vale

E|F_t|²=Σ_jλ_{T,j}+2(log T)⁻²Σ_{h=1}^{N−1}(N−h)𝔖(h)cos(hθ)+o((log T)⁻²).

Il termine diagonale è esatto; 𝔖(h) è la serie singolare di coppia. La previsione è condizionale; N crescente richiede uniformità e controllo della somma degli errori. La letteratura distingue regimi e normalizzazioni; si vedano [attribuzioni](ATTRIBUTION_MATRIX.md).

## 6. Limiti statistici — S10, ICR04-D1/D2, S11

Fissare N=XYZ, t uniforme in {T,…,2T−1}, e un null Q_t con lo stesso numero K_t di primi del campo P_t. Se K_t=0, entrambi sono vuoti. Per ogni osservabile g definito sui campi, la disuguaglianza di accoppiamento dà d_TV(L(g(P_t)),L(g(Q_t)))≤P(K_t>0)≤Nπ(2T+N)/T→0. La stessa trasformazione affine crescente con σ_T>0 conserva la distanza di Kolmogorov. Questa dimostrazione di S10 è **degenere**: non prova che il null riproduca correlazioni geometriche condizionatamente a finestre non vuote. Per σ_T=0 la standardizzazione è indefinita.

Nel modello derivato a ruota B, i sottoinsiemi ammissibili di cardinalità K possono essere pesati con prodotto dei fattori 1/log n, normalizzando sulla famiglia finita; i primi uguali a un divisore della ruota vanno conservati. Una ruota che identifica già esattamente i primi rende il null tautologico. Per S11, con dimensioni uniformemente limitate la stessa rarefazione fa tendere a zero la probabilità di finestra non vuota anche per start traslati; ciò non risolve il regime crescente. Le distanze rispetto a C e alla media del null sono diverse; per covarianza singolare la pseudoinversa ignora il nucleo, che richiede una convenzione e una scala esplicite. Queste osservazioni non modificano i protocolli congelati.

## 7. Risultati negativi — S12, S13, E1

Per il campo coprimo, s=0 e M=210, definire R_axis come potenza non-DC sugli assi della DFT divisa per la potenza non-DC totale. Con K=48, somme di riga r_y e di colonna c_x, Parseval dà

R_axis=[YΣ_y r_y²+XΣ_x c_x²−2K²]/(MK−K²), MK−K²=7776.

Per 7×30, Σr²=84, Σc²=384 e il numeratore è 600: R_axis=25/324. Per 30×7, Σr²=330, Σc²=288 e il numeratore è 6342: R_axis=1057/1296. Dunque 25/324<1057/1296. La disuguaglianza storica grezza R_axis(p,30)≥R_axis(X,Y) per tutte le fattorizzazioni XY=30p è **confutata**, non una legge attiva. Il caso non confuta ogni altra metrica corretta per rapporto d'aspetto.

Per ogni campo non costante su una griglia periodica, R_axis=1 se e solo se f(x,y)=u(x)+v(y): sono nulli tutti i coefficienti Fourier fuori dagli assi. Il campo costante ha denominatore nullo. Per la tabella completa dei conteggi si veda [risultato negativo](NEGATIVE_RESULTS.it.md).

## 8. Questioni aperte e ottetti modulari

Restano aperte istanze significative di S08/S09 e S11 non degenere, saturazione uniforme e start variabile, correlazioni di primi, estensioni spettrali 2D e confronti fra griglie di larghezza diversa. Nessuna di queste questioni è dichiarata nuova. Il termine «ottetti modulari» rimane riservato ai riquadri inclinati dell'autore; non sono identificati con le otto coordinate per colonna. Occorrono una rappresentazione di riferimento e una successiva autorizzazione alla formalizzazione. Si vedano [questioni aperte](OPEN_QUESTIONS.it.md).

## 9. Attribuzioni e provenienza

Le identità CRT, Dirichlet, Linnik, Fourier/Parseval, Ramanujan e accoppiamento sono classiche; il caso PGA ne applica le conseguenze. ICR-05 è una ricerca bibliografica parziale: livelli di lettura e confronti effettivi sono in [attribuzioni](ATTRIBUTION_MATRIX.md), [bibliografia](BIBLIOGRAPHY.bib) e [tracciabilità](PROVENANCE_AND_SCOPE.md). Gli archivi ufficiali pubblici e l'indipendenza fisica non sono stati autenticati; nessuna compatibilità 1.2.0 è attestata.
