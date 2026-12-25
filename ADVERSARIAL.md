# Adversarial self-audit (no independent reviewer available; same agent)

- Solver trust: optimality/infeasibility for K≥8 (defect, coverage),
  K=11 covering infeasibility, and K=12 min total density 4/3 rest on
  HiGHS branch-and-bound (SciPy milp, mip_rel_gap=0, status 0 = optimal,
  status 2 = infeasible). No independently checkable optimality certificate
  is shipped. Witnesses themselves are verified exactly by verify.py.
  K≤7 optima are additionally brute-force verified over all systems.
- Formulation: defect aux d_r ≥ c_r−1 and d_r ≥ 1−c_r, minimised, gives
  d_r=|c_r−1| at optimum (d_r continuous ≥0). Coverage aux u_r≤c_r, u_r≤1,
  maximised. Excess: c_r≥1 all r, minimise Σ(L/m)x. Period L=lcm(2..K)
  makes densities exact rationals obj/L.
- Symmetry fixing: translating a system by t preserves defect/coverage/
  total density and distinctness. If modulus 2 is used, translate to make
  its residue 0; then translate by multiples of 2 to make the mod-3 residue
  0 if used. If a modulus is unused the fixing constraint is vacuous for it.
  Hence an optimum survives the fixing. (verify.py brute force K≤7 does not
  use the fixing and agrees.)
- K=11 coverage row is status 1 (600 s timeout): 76/77 is a witness lower
  bound on max coverage, NOT exact. Defect at K=11,12 is only bounded above
  by the dyadic witness 1/8; annealing non-discovery is not a proof.
- Floating point: objective values are integers (counts over one period)
  returned within 1e-9; densities recomputed exactly from witnesses.
- Claim scope: moduli restricted to 2..K each at most once. Nothing here
  reproves Mirsky–Newman/Davenport–Rado (exact cover with distinct moduli
  of any size), and no novelty beyond dated searches is claimed.
