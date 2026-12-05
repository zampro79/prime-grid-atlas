# Prime Grid Atlas — Ottetti modulari

**Caratterizzazione aritmetica e geometrica di un motivo periodico a otto celle**

Autore: zampro79 · Testo editoriale OCTET-04E del 4 dicembre 2026, incluso nel candidato locale software 1.2.1 non pubblicato.

Assistenza AI: sistemi di intelligenza artificiale hanno assistito le attività di analisi e documentazione registrate nei rapporti precedenti e la presente revisione editoriale, impaginazione e controllo documentale. Le attribuzioni e i risultati conservano la provenienza delle fonti; l’autore ha autorizzato l’integrazione locale della selezione; non si attesta una nuova revisione matematica. Nessuna peer review matematica esterna è dichiarata.

## Abstract

Si studia un motivo geometrico di otto celle nella maschera di coprimalità di Prime Grid Atlas, distinto dalla distribuzione e dalla molteplicità dei numeri primi. Per una griglia rettangolare lineare di larghezza p primo maggiore di 5 con p ≡ 11 (mod 30), la caratterizzazione principale descrive il livello iniziale; la conservazione della maschera attraverso i livelli richiede altezza multipla di 30. Si dimostrano, nelle ipotesi indicate, una partizione periodica, il reticolo delle traslazioni, la corrispondenza con il grafo a scala P₄ □ P₂ e formule di conteggio. Nel benchmark 71 × 30 × 30 si distinguono maschere modulo 30 e 2130, overlay ed eccezioni. OCTET-04R documenta 1.560 confronti computazionali del verificatore storico al livello iniziale. La struttura è classica con rappresentazione distinta; non si deducono primalità, leggi universali dei primi o priorità matematica.


## Indice

- 1. Contesto scientifico
- 2. Origine e convenzioni
- 3. Geometria
- 4. Mappa aritmetica e residui
- 5. Reticolo e dominio fondamentale
- 6. Decomposizione prodotto e componenti
- 7. Finestra finita e formule
- 8. Benchmark 71 × 30 × 30
- 9. Larghezze e orientazioni
- 10. Verifica e letteratura
- 11. Limiti e conclusione
- 12. Riproducibilità
- 13. Bibliografia

## 1. Contesto scientifico

La nota riguarda la geometria modulare delle maschere e riutilizza le evidenze conservate. La molteplicità degli hit è distinta dal supporto binario; le inferenze finite di Research III riguardano il nullo e le statistiche specificate nei suoi rapporti. Nessun risultato sugli ottetti dimostra Research II-A/B o le congetture spettrali 30p-A/B. Il Scientific Companion SCI-DOC-02 è un registro locale complementare, non una pubblicazione o un DOI separato.

## 2. Origine e convenzioni

PAGES-10A documenta l'identificazione dell'autore nella proiezione XY cumulativa dell'esempio storico 1.1.0, con 71 × 30 × 30 celle, Start 1, e coordinate zero-based, x a destra, y in basso. I centri delle celle dell'esemplare sono (14,2), (13,3), (15,3), (14,4), (16,4), (15,5), (17,5), (16,6). PAGES-10B e 10C documentano i passaggi successivi relativi all'asset; non trasformano l'immagine in una dimostrazione. Baseline della presente nota: PGA 1.2.0. La fonte visuale resta storica, non una nuova acquisizione della versione 1.2.0.

**Definizione 1 (motivo).** Poniamo ℤ² come reticolo dei centri e definiamo

<div class="equation" data-number="1">O₀ = {(i−j, i+j) : 0 ≤ i ≤ 3, 0 ≤ j ≤ 1, i,j interi}. <span>(1)</span></div>
![Motivo normalizzato](figures/01_normalized.svg)

Figura 1. Motivo normalizzato

## 3. Geometria

O₀ ha 8 punti, ingombro 5 × 5 e due sequenze diagonali parallele di 4 punti; il segno apparente dell'inclinazione dipende dalla convenzione dell'asse y. Il centro è (1,2). La figura dei centri è invariata per riflessione rispetto alle rette y−2 = x−1 e y−2 = −(x−1), e per rotazione di 180° attorno al centro; non per una rotazione di 90°. L'adiacenza a quattro vicini dà 8 componenti singole; quella a otto vicini dà una componente con 10 archi.

L'inviluppo convesso dei centri è un parallelogramma con lati (3,3) e (−1,1), quindi area 6. L'unione degli 8 quadrati unitari ha area 8; l'inviluppo convesso dei quadrati ha area 15: è la somma di Minkowski del parallelogramma dei centri con un quadrato unitario, quindi 6 + 4 + 4 + 1. Queste aree sono distinte dall'area 30 del parallelogramma fondamentale successivo. Si considerano i quadrati centrati sui punti; traslare uniformemente tutte le celle non cambia le aree.

![Classi residue](figures/02_residues.svg)

Figura 2. Classi residue

![Inviluppo dei centri](figures/03_hull.svg)

Figura 3. Inviluppo dei centri

## 4. Mappa aritmetica e residui

Per interi di coordinata validi nella griglia, n(x,y,z) = s + x + Xy + XYz. Nel benchmark X = 71, Y = 30, Z = 30, s = 1:

<div class="equation" data-number="2">n = 1 + x + 71y + 2130z ≡ 1 + x + 11y (mod 30). <span>(2)</span></div>
**Proposizione 1 (residui).** Per O₀ traslato di (a,b), posto t ≡ 1+a+11b (mod 30), i residui sono t+12i+10j. Tutti sono coprimi a 30 se e solo se t ≡ 7 (mod 30). Infatti modulo 2 occorre t dispari; modulo 3 i due valori t e t+1 devono essere non nulli, dunque t ≡ 1; modulo 5 i quattro valori t+2i devono evitare 0, dunque t ≡ 2. Il teorema cinese dei resti dà t ≡ 7. Per tale t i valori sono esattamente {1,7,11,13,17,19,23,29}, ciascuno una volta. Si tratta di coprimalità, non di primalità.

## 5. Reticolo e dominio fondamentale

**Proposizione 2 (reticolo).** Il reticolo delle differenze fra origini ammissibili è

<div class="equation" data-number="3">L = {(a,b) ∈ ℤ² : a + 11b ≡ 0 (mod 30)}<br>  = ⟨(3,−3), (5,5)⟩. <span>(3)</span></div>
Entrambi i generatori appartengono al nucleo, sono perpendicolari e hanno determinante 30 in valore assoluto. La mappa (a,b) ↦ a+11b modulo 30 è suriettiva, quindi il nucleo ha indice 30: i generatori formano una base del nucleo. Per Start 1 le origini sono il coset a+11b ≡ 6 (mod 30), ad esempio (6,0)+L. La maschera ha periodicità rispetto a L.

Per l'origine normalizzata si usa V₇ = {(x,y): gcd(7+x+11y,30)=1} e

<div class="equation" data-number="4">F = (−1,1) + [0,1)(3,−3) + [0,1)(5,5). <span>(4)</span></div>
F è un dominio fondamentale semiaperto di area 30. Si ha F ∩ V₇ = O₀. Infatti, con x=i−j e y=i+j, le disuguaglianze di F sono −2 ≤ −2j < 4 e 0 ≤ 2i < 10: i = 0,…,4 e j = −1,0,1. Le condizioni modulo 3 e 5 escludono rispettivamente j=−1 e i=4. La maschera originale V₁ è diversa: (x,y) ∈ V₇ se e solo se (x+6,y) ∈ V₁. In OCTET-02V §5 la formula F ∩ ℤ² ∩ V = O₀ richiede questo cambio di origine: se V indica V₁, è falsa, poiché (2,2) ∈ O₀ ma gcd(1+2+22,30)=5. Il codice storico controlla l'appartenenza di O₀ a F, non l'identità con V₁.

![Regione fondamentale](figures/04_fundamental.svg)

Figura 4. Regione fondamentale

## 6. Decomposizione prodotto e componenti

**Proposizione 3 (partizione e grafo).** La trasformazione x=i−j, y=i+j ha determinante 2. È una biezione da ℤ² al sottoreticolo x+y pari, non una trasformazione unimodulare di tutto ℤ². Ogni punto di V₇ ha x+y pari e

<div class="equation" data-number="5">7+x+11y = 7+12i+10j.<br>i mod 5 ∈ {0,1,2,3},     j mod 3 ∈ {0,1}. <span>(5)</span></div>
Si ottengono blocchi rettangolari discreti 4 × 2 in (i,j), separati dalle classi i ≡ 4 (mod 5) e j ≡ 2 (mod 3). Perciò

<div class="equation" data-number="6">V₇ = ⊔ {O₀ + k(5,5) + m(−3,3) : k,m ∈ ℤ}. <span>(6)</span></div>
L'unione è disgiunta e copre il supporto discreto; non è una tassellazione continua del piano. Tra punti di parità appropriata, l'adiacenza a otto vicini in (x,y) corrisponde esattamente all'adiacenza a quattro vicini in (i,j). I blocchi separati sono quindi le componenti connesse: il loro grafo è il noto grafo a scala P₄ □ P₂. Tale equivalenza di grafi non afferma la congruenza fra l'unione delle celle originali e un rettangolo di quadrati uniti per i lati.

![Coordinate trasformate](figures/05_coordinates.svg)

Figura 5. Coordinate trasformate

![Grafo a scala](figures/06_ladder.svg)

Figura 6. Grafo a scala

## 7. Finestra finita e formule

**Proposizione 4 (conteggi).** Sia X=p, con p primo >5 e p ≡ 11 (mod 30), altezza intera Y ≥ 1 e Start intero s. Per un singolo layer z=0, la formula vale per ogni Y; per usare la stessa maschera su tutti i layer occorre Y ≡ 0 (mod 30), affinché pYz sia multiplo sia di 30 sia di 30p. Un motivo completo ha origine a ∈ [1,p−4], b ∈ [0,Y−5], coordinate intere, e s+a+11b ≡ 7 (mod 30). Definire r_b come il rappresentante in {0,…,29} di 7−s−11b e

<div class="equation" data-number="7">C(r; A,B) = max(0, floor((B−r)/30) − floor((A−1−r)/30)).<br>N₃₀(p,Y,s) = Σ_{b=0}^{Y−5} C(r_b; 1,p−4). <span>(7)</span></div>
Una somma su un insieme vuoto vale zero. Per la maschera modulo 30p si deve eliminare la colonna c = (−s) mod p: nel motivo le ascisse sono tutti gli interi da a−1 a a+3. Pertanto

<div class="equation" data-number="8">N₃₀ₚ = N₃₀ − Σ_{b=0}^{Y−5} C(r_b; max(1,c−3), min(p−4,c+1)). <span>(8)</span></div>
Le formule contano motivi interamente contenuti nella finestra, non componenti di un overlay arbitrario. Non implicano occupazione effettiva da primi a qualunque profondità. La formula è equivalente a OCTET-02 §8: C(r;1,p−4) = floor((p−4−r)/30) − floor(−r/30). La sottrazione della colonna usa la stessa intersezione di intervalli. OCTET-02 tratta Y ≥ 5; per Y < 5 la somma è vuota.

Per p=30k+11, Y=30, s=1 si ottiene N₃₀=26k+7 e N₃₀ₚ=26k+6. Ogni incremento di p di 30 aggiunge una soluzione per ciascuna delle 26 righe b=0,…,25; per k=0 se ne contano 7. La colonna esclusa c=p−1 elimina precisamente l’origine a=p−4, b=19. I sei casi verificati sono p=11,41,71,101,131,191. La condizione di primalità su p va mantenuta per l'interpretazione della maschera 30p come rimozione della singola colonna.


## 8. Benchmark 71 × 30 × 30

| Supporto | Celle | Ottetti completi | Ottetti isolati |
|---|---:|---:|---:|
| Maschera modulo 30 | 568 | 59 | 59 |
| Maschera modulo 2130 | 560 | 58 | 58 |
| Overlay corretto | 560 | 58 | 58 |
| Overlay totale | 564 | 58 | 57 |

Un'occorrenza per inclusione contiene tutti gli otto punti; è isolata se coincide con una componente a otto vicini. Un frammento è l'intersezione non vuota ma incompleta di un elemento della partizione infinita con il supporto finito. Si hanno 25 frammenti e 96 celle modulo 30; 24 frammenti e 96 celle modulo 2130. La colonna x=70 è esclusa dalla coprimalità con 71. Le quattro celle aggiuntive dell'overlay totale sono (1,0), (2,0), (4,0), (70,0); esse non creano un nuovo ottetto completo ma fanno perdere l'isolamento al motivo di origine (6,0).

Nel dataset archiviato, il supporto corretto coincide con la maschera modulo 2130: questa è saturazione osservata nel benchmark, non un teorema universale. Il campo degli hit registra molteplicità, mentre un overlay binario registra soltanto presenza. Le celle eccezionali riflettono la differenza tra presenza di alcuni primi divisori e coprimalità; la struttura della maschera non predice la primalità.

![Ottetti completi](figures/07_full.svg)

Figura 7. Ottetti completi

![Frammenti parziali](figures/08_fragments.svg)

Figura 8. Frammenti parziali

![Colonna esclusa](figures/09_column.svg)

Figura 9. Colonna esclusa

![Celle eccezionali](figures/10_exceptions.svg)

Figura 10. Quattro eccezioni in blu, su sfondo della maschera modulo 30 in rosso. Lo sfondo comprende celle della colonna x=70 escluse modulo 2130: il disegno evidenzia le eccezioni, non rappresenta esattamente il supporto totale di 564 celle.

## 9. Larghezze e orientazioni

Per l'orientazione originale (i−j,i+j), la maschera modulo 30 ammette motivi completi per X ≡ 11 o 29. Per la riflessione (−i+j,i+j), ciò avviene per X ≡ 19 o 1. Fra le classi coprime a 30, le altre non ammettono il motivo completo nelle due orientazioni studiate. I residui iniziali ammissibili t sono rispettivamente: originale 11 → {7}, 29 → {1,13,19}; riflessa 19 → {23}, 1 → {11,17,29}. Nelle classi 11 e 19 si hanno le corrispondenti partizioni isolate; nelle classi 29 e 1 si possono avere sovrapposizioni e residui ripetuti. Ad esempio, per X ≡ 29 e t=1 i residui alternano soltanto 1 e 29; il traslato del motivo di (1,1) ha la stessa origine residua e si sovrappone al primo. Questa classificazione riguarda le maschere, non tutti i possibili motivi o tutte le orientazioni.

![Orientazioni](figures/11_orientations.svg)

Figura 11. Orientazioni

![Formule di conteggio](figures/12_counts.svg)

Figura 12. Formule di conteggio

## 10. Verifica e letteratura

Il verificatore indipendente allegato usa definizioni e dati conservati, senza rigenerare primi; NumPy è necessario per il confronto NPZ. OCTET-04R riferisce che il codice storico di OCTET-02V §12, non distribuito qui, fu recuperato ed eseguito con i soli due percorsi dei dati adattati: tutti i 1.560 confronti, su sei larghezze, dieci altezze, tredici valori Start e due maschere, furono PASS. Anche la verifica indipendente sullo stesso piano fu PASS. I confronti riguardano il livello iniziale z=0; Y=0 è un caso vuoto del verificatore, non una griglia fisica.

Pritchard [1] tratta wheel sieve e classi residue; Bender e coautori [2] un crivello periodico bidimensionale; Kreh e de Wiljes [3] il grafo a scala Pₙ □ P₂; Kardos e Palágyi [4] definizioni di adiacenza digitale; McManus e Kurlin [5] grafi e insiemi periodici; Beck e Sanyal [6] conteggio di punti reticolari; Stein, Ulam e Wells [7] visualizzazione dei primi. Nessuna di queste attribuzioni sostiene che la fonte enunci la specifica partizione PGA. Si veda BIBLIOGRAPHY.md per accesso e localizzazione.

## 11. Limiti e conclusione

Gli strumenti sono classici; la ricerca bibliografica non è esaustiva e non dimostra priorità. Non è stata effettuata peer review matematica esterna. Le formule hanno le ipotesi e l'orientazione sopra indicate; la partizione infinita non va confusa con le sue intersezioni finite. Coprimalità, primalità, supporto e intensità degli hit sono distinti; il motivo non consente di dedurre la primalità. La conclusione è **KNOWN STRUCTURE WITH DISTINCT REPRESENTATION**: formulazione e rappresentazione specifiche di PGA, senza pretesa di scoperta matematica inedita.

## 12. Riproducibilità

Le dimostrazioni e condizioni sono nel testo e in MATHEMATICAL_STATEMENTS.md. La riproduzione storica dei 1.560 confronti, distinta dal controllo indipendente, è documentata in REPRODUCIBILITY.md. Codice storico e relativo adattamento restano conservati localmente e non sono distribuiti qui. La presente revisione non ha rieseguito i confronti né rigenerato numeri primi. La procedura editoriale e i controlli di integrità sono documentati separatamente.

## 13. Bibliografia

[1] P. Pritchard, *Explaining the Wheel Sieve* (1982), https://doi.org/10.1007/BF00264164.

[2] M. A. Bender et al., *The I/O Complexity of Computing Prime Tables* (2016), https://doi.org/10.1007/978-3-662-49529-2_15.

[3] M. Kreh, J.-H. de Wiljes, *Peg Solitaire on Cartesian Products of Graphs* (2021), https://doi.org/10.1007/s00373-021-02289-7.

[4] P. Kardos, K. Palágyi, *Topology-preserving hexagonal thinning* (2012), https://doi.org/10.1080/00207160.2012.724198.

[5] J. McManus, V. Kurlin, *Computing the bridge length* (2025), https://doi.org/10.1107/S2053273325008253.

[6] M. Beck, R. Sanyal, *Combinatorial Reciprocity Theorems* (2014), https://page.mi.fu-berlin.de/sanyal/teaching/crt/CRT-Book-Online.pdf.

[7] M. L. Stein, S. M. Ulam, M. B. Wells, *A Visual Display of Some Properties of the Distribution of Primes* (1964), https://doi.org/10.2307/2312588.

[8] Prime Grid Atlas, *OCTET-02 — Formalizzazione geometrica e aritmetica degli ottetti modulari*, rapporto storico locale non distribuito; identificativo e hash in PROVENANCE.md.

[9] Prime Grid Atlas, *OCTET-02V — Verifica matematica e computazionale indipendente*, rapporto storico locale non distribuito; identificativo e hash in PROVENANCE.md.
