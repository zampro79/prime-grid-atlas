#!/usr/bin/env python3
"""Independent check of the user-specified 1560-case grid.
This is not the unavailable historical OCTET-02V code.
"""
from pathlib import Path
import sys
from math import gcd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verify_modular_octets import O, count_formula
P=(11,41,71,101,131,191)
Y=(0,1,4,5,6,9,29,30,31,34)
S=(-100,-31,-30,-12,-1,0,1,2,17,30,31,71,101)
checks=0
for p in P:
    for h in Y:
        for s in S:
            # Enumerate candidate origins and test all eight points directly.
            for m,exclude in ((30,False),(30*p,True)):
                observed=sum(all(gcd(s+a+x+p*(b+y),m)==1 for x,y in O)
                    for a in range(1,p-3) for b in range(max(0,h-4)))
                expected=count_formula(p,h,s,exclude)
                checks+=1
                if observed!=expected:
                    raise AssertionError((p,h,s,m,observed,expected))
assert checks==1560
print(f'PASS: {checks} independent comparisons over exact requested parameter grid')
print('This script is an independent reconstruction, not the historical verifier.')
print('Masks describe the initial layer z=0; prime populations are not generated.')
