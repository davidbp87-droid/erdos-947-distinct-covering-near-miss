#!/usr/bin/env python3
"""Independent verification for #947 (stdlib only).
Recomputes every witness system in results947.jsonl by direct period
enumeration; brute-forces all systems for K<=7 and compares optima;
negative controls."""
import json, math, itertools
from fractions import Fraction
def stats(system):
    L=1
    for m,a in system: L=L*m//math.gcd(L,m)
    cov=[0]*L
    for m,a in system:
        for r in range(a,L,m): cov[r]+=1
    defect=Fraction(sum(1 for c in cov if c!=1),L)
    covered=Fraction(sum(1 for c in cov if c>=1),L)
    total=sum(Fraction(1,m) for m,a in system)
    return defect,covered,total
rows=[json.loads(l) for l in open('results947.jsonl')]
for r in rows:
    if r['system']:
        d,c,t=stats([tuple(x) for x in r['system']])
        if r['mode']=='defect': assert abs(float(d)-r['density'])<1e-9,(r,d)
        if r['mode']=='coverage': assert abs(float(c)+r['density'])<1e-9,(r,c)
        if r['mode']=='excess':
            assert c==1 and abs(float(t)-r['density'])<1e-9,(r,t)
    ms=[m for m,a in r['system']]
    assert len(ms)==len(set(ms)) and all(m<=r['K'] for m in ms)
print('witnesses recomputed:',len(rows))
# brute force K<=7: each modulus unused or one residue
for K in range(2,8):
    best={'defect':Fraction(2),'coverage':Fraction(-1)}
    feasible=False
    choices=[[None]+list(range(m)) for m in range(2,K+1)]
    for combo in itertools.product(*choices):
        system=[(m,a) for m,a in zip(range(2,K+1),combo) if a is not None]
        d,c,t=stats(system)
        best['defect']=min(best['defect'],d); best['coverage']=max(best['coverage'],c)
        if c==1: feasible=True
    for mode in ('defect','coverage'):
        r=[x for x in rows if x['K']==K and x['mode']==mode][0]
        assert abs(float(best[mode])-abs(r['density']))<1e-9,(K,mode,best[mode],r)
    r=[x for x in rows if x['K']==K and x['mode']=='excess'][0]
    assert feasible==(r['status']==0),(K,feasible,r)
    print('brute K',K,'defect',best['defect'],'coverage',best['coverage'],'cover feasible',feasible)
# negative controls: exact cover needs repeated modulus in this example;
# distinct-modulus system 2,3,4,6,12 covers but with defect>0 (overlap).
d,c,t=stats([(2,0),(4,1),(4,3)])
assert d==0 and c==1  # repeated modulus 4: exact, so distinctness is essential
d,c,t=stats([(2,0),(3,0),(4,1),(6,1),(12,11)])
assert c==1 and d>0 and t==Fraction(4,3)
print('controls ok; distinct cover 2,3,4,6,12 defect',d,'total',t)
print('PASS')
