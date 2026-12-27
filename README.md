# Erdős #309 — a denominator-184 witness for the integer 5

Repository: https://github.com/davidbp87-droid/erdos-309-unit-fraction-five-threshold

## Problem and convention

Erdős problem #309 asks how many integers are sums of distinct unit
fractions with denominators in {1,...,N}, and whether that count is
o(log N). Let a(N) count the *positive* representable integers (the OEIS
A217693 convention; the empty sum 0 is not counted).

## Finite result (partial advance only)

Let T_5 = min{N : 5 is a sum of distinct unit fractions with denominators
<= N}. We exhibit an explicit 106-element denominator set with maximum
184 whose reciprocals sum to exactly 5 (data/witnesses.json). Together
with the prior bound a(N) <= 4 for N <= 94 (Scheucher, OEIS A217693
comment; reproduced independently by code/compute.py, see below), this
gives

    95 <= T_5 <= 184,   and   a(184) >= 5

(the latter using explicit witnesses for 1, 2, 3, 4 with maxima
1, 6, 24, 65 respectively, also in data/witnesses.json; the sets for 3
and 4 are the OEIS examples of Schoenfield et al., not ours).

Correction (reviewer note, 2026-12-27): T_5 = 184 is already known:
OEIS A101877 lists 1, 6, 24, 65, 184, 469, ... for these thresholds.
Our witness is correct and attains the known value 184; it is a
confirmation, not a new threshold. We do not ourselves prove the
matching lower bound T_5 >= 184: a floating-point MILP search (HiGHS
via SciPy, with exact p-adic congruence constraints added) reported
infeasibility for N <= 183, but a solver infeasibility report is not
a proof and is not claimed as one. The equality T_5 = 184 is cited
from OEIS A101877.

## The reproduced lower bound a(94) <= 4

Call n <= N *forced out* if some prime power q = p^e exactly dividing n
has n as the unique integer <= N with p-adic valuation exactly e.
Claim: a forced-out n occurs in no subset of {1,...,N} summing to an
integer. Indeed, if n were in such a subset S and E is the maximum
p-adic valuation of a denominator in S, the maximum must be attained
at least twice (multiply by p^E: max-valuation terms contribute units
mod p, all others multiples of p, and the total is an integer). But
uniqueness at valuation e forces floor(N/p^e) <= 2, so at most one
denominator in {1,...,N} has valuation > e, and exactly one (n) has
valuation e; the maximum is attained once, contradiction.
code/compute.py evaluates the reciprocal sum of the non-forced-out
denominators <= 94 exactly and finds it < 5, hence every integer-sum
subset has sum <= 4, i.e. a(94) <= 4. This is Scheucher's argument
(OEIS A217693, 2015), reproduced as a check, not claimed as new.

## Prior work declared (checked 2026-12-26)

- The asymptotic question is settled: the count is ~ log N
  (Yokota 1997, 2002; Croot 1999; Erdős–Graham 1980). The
  erdosproblemaday board (2026-12-26) lists #309 as DISPROVED for the
  o(log N) formulation. This package does not address the asymptotics.
- OEIS A101877 (added 2026-12-27 after review): thresholds
  1, 6, 24, 65, 184, 469, ..., so T_5 = 184 was already known.
- OEIS A217693: terms through n = 83 (a(n) = 4 for 65 <= n <= 83),
  no b-file link and an empty LINKS section when checked 2026-12-26;
  Scheucher's bounds a(n) <= 4 (n <= 94), <= 5 (n <= 257), <= 6
  (n <= 689); Schoenfield's a(65) = 4 witness (2018).
- Zenodo/DataCite and December-2026 claim searches on 2026-12-26 found
  no specific #309 deposit or claim (nearby records concerned
  #307/#308). A search miss is not proof of absence or of novelty.

## Verification

./run.sh regenerates data, runs code/verify.py (independent second
implementation: integer arithmetic over lcm(1..184), trial-division
forced-out recomputation, negative controls that must be rejected),
and checks SHA256SUMS. Expected final line: PASS.

## Disclosure

Prepared with Muse (Meta) Spark 1.3. David Balsa authorized submission
but did not personally verify the mathematics. No peer review.
