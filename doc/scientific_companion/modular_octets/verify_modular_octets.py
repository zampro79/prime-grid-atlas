#!/usr/bin/env python3
"""OCTET-04: finite reproducibility checks, without generating primes.
Run from any directory; optional NumPy compares the archived Research III NPZ.
"""
from pathlib import Path
from math import gcd
import csv

ROOT = Path(__file__).resolve().parent
O = {(i-j, i+j) for i in range(4) for j in range(2)}
U = {1,7,11,13,17,19,23,29}

def motif(a,b): return {(a+x,b+y) for x,y in O}
def rectangle(p,h): return {(x,y) for x in range(p) for y in range(h)}
def origins(p,h,s):
    return [(a,b) for b in range(h-4) for a in range(1,p-3)
            if (s+a+11*b)%30 == 7]
def count_formula(p,h,s,excluded=False):
    c=(-s)%p; total=0
    for b in range(max(0,h-4)):
        r=(7-s-11*b)%30
        def count(lo,hi):
            return max(0,(hi-r)//30-((lo-1-r)//30)) if lo<=hi else 0
        total += count(1,p-4)
        if excluded: total -= count(max(1,c-3),min(p-4,c+1))
    return total

def components(S):
    S=set(S); out=[]
    while S:
        todo=[S.pop()]; part=set(todo)
        while todo:
            x,y=todo.pop()
            for dx in (-1,0,1):
                for dy in (-1,0,1):
                    q=(x+dx,y+dy)
                    if q in S: S.remove(q); part.add(q); todo.append(q)
        out.append(part)
    return out

def fragments(S):
    # Every tile meeting the finite window has origin in these bounds.
    tiles=[]
    for b in range(-4,30):
        for a in range(-3,72):
            if (1+a+11*b)%30==7:
                z=motif(a,b)&S
                if z: tiles.append(z)
    assert len(set().union(*tiles))==sum(map(len,tiles))==len(S)
    return [t for t in tiles if len(t)<8]

def main():
    assert len(O)==8 and len(components(O))==1
    assert all(abs(x-x2)+abs(y-y2)!=1 for x,y in O for x2,y2 in O)
    edges=sum(max(abs(x-x2),abs(y-y2))==1 for x,y in O for x2,y2 in O)//2
    assert edges==10
    expected_classes={(1,11):[7],(1,29):[1,13,19],(-1,19):[23],(-1,1):[11,17,29]}
    for orient in (1,-1):
        for p in (1,7,11,13,17,19,23,29):
            good=[t for t in range(30) if all(gcd(t+orient*(i-j)+p*(i+j),30)==1 for i in range(4) for j in range(2))]
            assert good==expected_classes.get((orient,p),[]),(orient,p,good)
    # Exact half-open F, expressed by its two linear inequalities.
    Fv={(x,y) for x in range(-5,10) for y in range(-5,10)
        if -2<=x-y<4 and 0<=x+y<10 and gcd(7+x+11*y,30)==1}
    assert Fv==O
    assert {((7+x+11*y)%30) for x,y in O}==U
    assert {(2-x,4-y) for x,y in O}==O
    # Verify disjoint product blocks and adjacency on one period and its neighbours.
    tiles=[motif(5*k-3*m,5*k+3*m) for k in range(-1,2) for m in range(-1,2)]
    assert sum(map(len,tiles))==len(set().union(*tiles))
    assert len(components(set().union(*tiles)))==9
    print('geometry, F, partition, adjacency, width classes and orientations: PASS')
    assert { (7+x+11*y)%30 for x,y in O}==U
    assert [(t) for t in range(30) if all(gcd(t+12*i+10*j,30)==1 for i in range(4) for j in range(2))]==[7]
    R=rectangle(71,30)
    masks=[{(x,y) for x,y in R if gcd(1+x+71*y,m)==1} for m in (30,2130)]
    with (ROOT/'evidence/hits.csv').open() as f:
        rows=list(csv.reader(f))
    assert len(rows)==30 and all(len(r)==71 for r in rows)
    hits={(x,y) for y,row in enumerate(rows) for x,v in enumerate(row) if int(v)>0}
    corrected=hits & masks[1]
    datasets=[masks[0],masks[1],corrected,hits]
    expected=[(568,59,59),(560,58,58),(560,58,58),(564,58,57)]
    os=origins(71,30,1)
    for S,want in zip(datasets,expected):
        full=[(a,b) for a,b in os if motif(a,b)<=S]
        cs=components(S)
        isolated=sum(motif(a,b) in cs for a,b in full)
        got=(len(S),len(full),isolated)
        assert got==want,(got,want)
        print('cells, full, isolated:',got)
    for S,want in zip(masks,[(25,96),(24,96)]):
        f=fragments(S); got=(len(f),sum(map(len,f)))
        assert got==want,(got,want)
        print('partial fragments, cells:',got)
    exceptions=hits-masks[1]
    assert len(exceptions)==4 and masks[1]-hits==set()
    print('exception coordinates:',sorted(exceptions))
    assert motif(6,0)<=hits and motif(6,0) not in components(hits)
    for p in (11,41,71,101,131,191):
        k=(p-11)//30
        assert len(origins(p,30,1))==count_formula(p,30,1)==26*k+7
        assert count_formula(p,30,1,True)==26*k+6
    print('six documented widths: formulas PASS')
    try:
        import numpy as np
    except ImportError:
        print('Research III NPZ comparison SKIPPED: NumPy unavailable')
    else:
        with np.load(ROOT/'evidence/observed_fields.npz',allow_pickle=False) as d:
            for key, S in [('alive_total',hits),('alive_corrected',corrected),('coprime_columns',masks[1])]:
                a=d[key]; assert a.shape==(30,71)
                mismatch=sum(bool(a[y,x])!=((x,y) in S) for x,y in R)
                assert mismatch==0,(key,mismatch)
                print(key,'2130 cell comparison: PASS')
            assert all(int(d['hits_total'][y,x])==int(rows[y][x]) for x,y in R)
            print('archived CSV vs Research III hit counts: 2130 PASS')
    print('PASS: checks above; historical OCTET-02V verifier not available; see independent 1560-case check')
if __name__=='__main__': main()
