#!/usr/bin/env python3
"""Exact finite near-miss table for Erdős #947 (distinct moduli <= K).
Modes: defect = min density covered !=1 time; coverage = max covered density;
excess = min total coverage density subject to covering everything (inf if
infeasible). ILP via SciPy/HiGHS; optimality is solver-trusted (declared).
Symmetry: translation fixes residue mod 2 to 0 (or unused) and mod 3 to 0
(or unused), valid since translating a system preserves all three objectives.
"""
import math, sys, time, json
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse

def solve(K, mode, tlim=300):
    L = 1
    for m in range(2, K+1): L = L*m//math.gcd(L, m)
    vars_ = [(m, a) for m in range(2, K+1) for a in range(m)]
    vi = {v: i for i, v in enumerate(vars_)}
    V = len(vars_); N = V + (L if mode in ('defect','coverage') else 0)
    c = np.zeros(N)
    if mode == 'defect': c[V:] = 1
    elif mode == 'coverage': c[V:] = -1
    else:
        for i,(m,a) in enumerate(vars_): c[i] = L//m
    rows=[]; cols=[]; vals=[]; lo=[]; hi=[]
    def add(entries, l, h):
        r=len(lo)
        for col,v in entries: rows.append(r); cols.append(col); vals.append(v)
        lo.append(l); hi.append(h)
    for m in range(2, K+1):
        add([(vi[(m,a)],1) for a in range(m)], -np.inf, 1)
    # symmetry fixing
    if K>=2: add([(vi[(2,1)],1)], -np.inf, 0)
    if K>=3:
        for a in (1,2): add([(vi[(3,a)],1)], -np.inf, 0)
    for res in range(L):
        cov=[(vi[(m,res % m)],1) for m in range(2,K+1)]
        if mode=='defect':
            add(cov+[(V+res,-1)], -np.inf, 1)
            add([(i,-v) for i,v in cov]+[(V+res,-1)], -np.inf, -1)
        elif mode=='coverage':
            add([(i,-v) for i,v in cov]+[(V+res,1)], -np.inf, 0)
        else:
            add(cov, 1, np.inf)
    A=sparse.csr_array((np.array(vals,dtype=float),(np.array(rows,dtype=np.int32),np.array(cols,dtype=np.int32))),shape=(len(lo),N))
    integ=np.zeros(N); integ[:V]=1
    ub=np.ones(N)
    if mode=='defect': ub[V:]=K
    t0=time.time()
    res=milp(c,integrality=integ,bounds=Bounds(0,ub),
             constraints=LinearConstraint(A,lo,hi),
             options={'time_limit':tlim,'mip_rel_gap':0})
    chosen=[vars_[i] for i in range(V) if res.x is not None and res.x[i]>0.5]
    return dict(K=K,mode=mode,L=L,obj=None if res.fun is None else float(res.fun),
                density=None if res.fun is None else float(res.fun)/L,
                status=int(res.status),seconds=round(time.time()-t0,2),system=chosen)

if __name__=='__main__':
    Kmax=int(sys.argv[1]) if len(sys.argv)>1 else 12
    out=open('results947.jsonl','a')
    for K in range(2,Kmax+1):
        for mode in ('defect','coverage','excess'):
            r=solve(K,mode)
            print(json.dumps(r),flush=True)
            out.write(json.dumps(r)+'\n'); out.flush()
