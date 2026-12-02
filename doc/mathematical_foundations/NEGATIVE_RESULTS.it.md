> **Scope and rights / Perimetro e diritti:** original ICR exposition CC BY 4.0, author zampro79; existing PGA quotations retain MIT. See [provenance, scope and licensing](PROVENANCE_AND_SCOPE.md). Rectangular / Linear / Primes unless a statement says otherwise; no automatic extension to Triangular, PAL or other placements.

# Controesempio esatto e limite della confutazione

Sia f(x,y)=1_{gcd(x+Xy,210)=1}, con start 0 e XY=210. Il conteggio è K=48; il denominatore della potenza non-DC è 210·48−48²=7776. Per somme di riga r_y e di colonna c_x, R_axis=[YΣr_y²+XΣc_x²−2K²]/7776.

Per X=7,Y=30, colonne [0,8,8,8,8,8,8]; righe [1,2,2,1,2,2,2,1,2,1,2,2,1,1,2,2,1,1,2,2,1,2,1,2,2,2,1,2,2,1]. Le somme dei quadrati sono 384 e 84; R_axis=600/7776=25/324.

Per X=30,Y=7, righe [7,7,7,6,7,7,7], otto colonne con somma 6 e le altre con somma 0; le somme dei quadrati sono 330 e 288; R_axis=6342/7776=1057/1296. Quindi 25/324<1057/1296. La disuguaglianza storica universale S13 è falsa per questa metrica grezza; altre metriche, restrizioni e correzioni di aspetto non sono automaticamente confutate. Per il passaggio da somme a potenze e la caratterizzazione di R_axis=1, vedere [fondamenti](MATHEMATICAL_FOUNDATIONS.it.md) e [prova ICR-04](PROVENANCE_AND_SCOPE.md).

## Preserved ICR-04 proof — original Italian / Dimostrazione ICR-04 preservata

Per M=210,s=0, f=1_{gcd(x+Xy,210)=1}, K=48 e T=MK−K²=7776. Con somme di riga r_y e di colonna c_x, Parseval fornisce

R_axis=[YΣ_y r_y²+XΣ_x c_x²−2K²]/(MK−K²).

Per (X,Y)=(7,30), le colonne hanno somme [0,8,8,8,8,8,8], e le righe hanno 12 volte 1 e 18 volte 2; Σr²=84, Σc²=384. Per (30,7), le righe sono [7,7,7,6,7,7,7] e le otto colonne coprime a 30 hanno ciascuna somma 6, le altre 0; Σr²=330, Σc²=288. Si ottiene

R_axis(7,30)=600/7776=25/324; R_axis(30,7)=6342/7776=1057/1296.

I conteggi possono essere verificati direttamente nei 30 blocchi di lunghezza 7 e nei sette blocchi di lunghezza 30; il valore è esatto e indipendente dall'errore di arrotondamento del dataset. Pertanto 25/324<1057/1296 confuta S13 nella forma universale grezza e consolida S12. Non si inferisce nulla per altre definizioni di anisotropia o normalizzazioni.

**Conseguenza generale di Parseval.** Per ogni matrice non costante, R_axis=1 se e solo se tutta la potenza non-DC è sugli assi; equivalemente il campo ha la forma f(x,y)=u(x)+v(y), con costante assorbita, perché i coefficienti Fourier fuori dagli assi sono nulli. Per un lato unitario ogni frequenza è assiale e R_axis=1. Se le dimensioni sono almeno 2 e un rettangolo 2×2 ha differenza mista f(x,y)−f(x',y)−f(x,y')+f(x',y')≠0, tale decomposizione è impossibile e R_axis<1. Nel caso 7×30, a s=0 si ha f(0,0)=0, f(1,0)=1, f(0,1)=0, f(1,1)=0: differenza mista −1, quindi R_axis<1 anche senza contare tutte le celle. La fattorizzazione 1×210 ha R_axis=1 per il campo non costante, se i lati unitari sono ammessi. Ciò è una conseguenza analitica, non una nuova campagna o una congettura sostitutiva.


**Implementation qualification / Qualificazione implementativa:** a nonconstant one-dimensional field has axis ratio 1; other FFT metrics need not equal 1. Constant fields have zero mathematical denominator; the API returns zeros by convention. / Un campo monodimensionale non costante ha rapporto assiale 1, non tutte le metriche FFT pari a 1. Per campi costanti il denominatore matematico è nullo; l’API restituisce zero per convenzione.
