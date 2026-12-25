# Submission — Erdős problem #947

Finite computational partial result for Erdős problem #947 (no exact covering
system with distinct moduli; proved by Mirsky–Newman and Davenport–Rado).
This package does **not** solve the problem (already solved) and claims no
prize; it quantifies how close distinct-modulus systems with bounded moduli
can come.

## Setup

A system chooses, for each modulus 2≤m≤K, at most one residue class mod m
(or none). Densities are over ℤ (period lcm(2,…,K)). Three quantities:
**defect** = density covered ≠1 time; **coverage** = density covered ≥1
time; **excess** = minimum total density Σ1/m subject to covering
everything (∞/infeasible if no system with moduli ≤K covers).

## Results (exact, ILP-optimal; solver-trusted, see ADVERSARIAL.md)

| K | min defect | max coverage | covering possible? |
|---|---|---|---|
| 2 | 1/2 | 1/2 | no |
| 3 | 1/2 | 2/3 | no |
| 4 | 1/4 | 5/6 | no |
| 5 | 1/4 | 13/15 | no |
| 6 | 1/4 | 14/15 | no |
| 7 | 1/4 | 33/35 | no |
| 8 | 1/8 | 34/35 | no |
| 9 | 1/8 | 103/105 | no |
| 10 | 1/8 | 69/70 | no |
| 11 | ≤1/8 (witness; exact not determined) | ≥76/77 (witness, solver timeout) | **no (exact)** |
| 12 | ≤1/8 (witness) | 1 (witness below) | **yes; min total density exactly 4/3** |

Headlines:
- Distinct-modulus covering systems need a modulus ≥12, and 12 suffices:
  0 mod 2, 0 mod 3, 1 mod 4, 5 mod 6, 7 mod 12 covers ℤ with total density
  1/2+1/3+1/4+1/6+1/12=4/3, and no system with moduli ≤12 covers with
  smaller total density (exact ILP).
- Min defect is 2^{−⌊log2 K⌋} for K≤10 (dyadic systems 2,4,8,… are
  optimal); whether defect <1/8 is achievable with moduli ≤12 (or ≤15) was
  not determined exactly — a 300,000-move simulated-annealing search at
  K=12 found nothing below 1/8, reported as a heuristic observation only.
- Witness systems for every table entry are in results947.jsonl.

Novelty: no such finite table was located in searches on 2026-12-25 (OEIS
searched, no defect/coverage sequence for distinct-modulus systems located;
erdosproblemaday page for #947 stated no submission received; no
December-2026 Zenodo/DataCite claim located in dated searches that day — a
dated search, not a priority proof). The problem is not untouched: it is
proved and Lean-formalised. The modulus-12 covering example is classical;
the exact optimality/infeasibility statements are the computational content.

## Method

Integer linear programming (SciPy/HiGHS): binary variable per (modulus,
residue), one coverage constraint per residue class modulo L=lcm(2,…,K),
auxiliary defect/coverage variables. Translation symmetry fixes the mod-2
residue to 0 and mod-3 residue to 0 (or unused). `solve947.py K` recomputes
K=2..K (slow at K=10: defect took ~198 s under load).

## Verification

`python3 verify.py` (stdlib) recomputes every witness by direct period
enumeration in exact rational arithmetic, brute-forces **all** systems for
K≤7 and compares defect/coverage optima and covering infeasibility, and
negative-controls: 0 mod 2, 1 mod 4, 3 mod 4 is exact but repeats modulus
4 (distinctness is essential), and the classical 2,3,4,6,12 system covers
with defect>0. See ADVERSARIAL.md for solver-trust caveats.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository: https://github.com/davidbp87-droid/erdos-947-distinct-covering-near-miss
