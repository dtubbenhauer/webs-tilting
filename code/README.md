# Webs and tilting modules
## Checking the arithmetic · 28 December 2026

The directory `verification/` contains the ten programs and recorded outputs from the companion archive dated 27 December. The separate `audit/` directory contains eleven additional checks for this revision. Keep the two directories together. The digit comparison in `tl_gram.py` imports the companion carry rule. The additional test of the six-ended calculation embeds the coefficients and columns from the TeX source used for the 28 December checks.

Run inside `code/` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5, or compatible versions. No network access is needed to run the checks after installing the dependencies.

~~~sh
python -m pip install -r requirements.txt
python run.py
~~~

The runner compares standard output with the saved output for every program. Scripts also use assertions. Run individual scripts without optimisation. A different library version may print an equivalent polynomial in a different order. Compare the actual expressions if that happens. Each calculation tests the indicated inputs and conventions. The scripts do not prove the structural theorems in the manuscript.

## The ten programs on page 203

| File | Lectures | What is computed | Saved result |
| --- | --- | --- | --- |
| [check_short_roots.py](verification/check_short_roots.py) | 5 and 17 | Short-root determinants, the cyclotomic factor for E8, and two- and three-legged tensors for G2 | [Output](verification/expected/check_short_roots.txt) |
| [check_rank_one.py](verification/check_rank_one.py) | 7–9 | Rank-one support, Hom dimensions, mixed tensor products, Dyck coordinates and five-string projectors | [Output](verification/expected/check_rank_one.txt) |
| [check_crossings.py](verification/check_crossings.py) | 11 | The full test matrices for 111, 222 and 2121 with independent symbolic coefficients at each switch. Keep verify_typea.py in the same directory | [Output](verification/expected/check_crossings.txt) |
| [check_exterior.py](verification/check_exterior.py) | 10, 11 and 16 | Three-strand reduction, five signed ladders on all 729 tensor words, orthogonal four-tensor pairing and the doubled negative crossing on (1,3) | [Output](verification/expected/check_exterior.txt) |
| [verify_typea.py](verification/verify_typea.py) | 13 | Degree-six Gram matrices and character examples from the two exterior vertices | [Output](verification/expected/verify_typea.txt) |
| [check_C2.py](verification/check_C2.py) | 14 | Symplectic forms, generators, crossings and moves on the six-dimensional letter | [Output](verification/expected/check_C2.txt) |
| [check_symplectic.py](verification/check_symplectic.py) | 15 | Column products, summand criteria and idempotents in small ranks and finite fields | [Output](verification/expected/check_symplectic.txt) |
| [check_sp_webs.py](verification/check_sp_webs.py) | 14 and 15 | Symplectic fork and cap reductions, projectors and three-ended tests in ranks three to eight. Keep check_C2.py in this directory | [Output](verification/expected/check_sp_webs.txt) |
| [check_orthogonal.py](verification/check_orthogonal.py) | 16 | Ordinary crossings and both divided-power commutators in dimensions three and four through exponent 2N. Mixed Serre relations in dimension three | [Output](verification/expected/check_orthogonal.txt) |
| [check_G2.py](verification/check_G2.py) | 17 | Integral actions, relations and pairings for the enlarged letters, sample specializations and the invariant tests through six ends | [Output](verification/expected/check_G2.txt) |

## Eleven further checks

| File | Lectures | What is computed | Saved result |
| --- | --- | --- | --- |
| [quantum_integers.py](audit/quantum_integers.py) | 2–6 | Symmetric Lucas rule, root determinants and idempotent lifting. | [Output](audit/expected/quantum_integers.txt) |
| [exterior_forks.py](audit/exterior_forks.py) | 5 | Test the exterior merge and split against the simple root operators. | [Output](audit/expected/exterior_forks.txt) |
| [tensor_words.py](audit/tensor_words.py) | 5 and 7 | Quantum dimensions and binary tensor words. | [Output](audit/expected/tensor_words.txt) |
| [tl_gram.py](audit/tl_gram.py) | 8–9 | Stack half diagrams, interpolate Gram determinants, and compare ranks to the digit rule. | [Output](audit/expected/tl_gram.txt) |
| [schur.py](audit/schur.py) | 10 | Compute the Schur expansion and the two inverse crossings on subsets of a five-element set. | [Output](audit/expected/schur.txt) |
| [signed_switches.py](audit/signed_switches.py) | 10–11 | Compare cabled crossings with divided powers, and test the signed transpose. | [Output](audit/expected/signed_switches.txt) |
| [ladder_grams.py](audit/ladder_grams.py) | 11–13 | Enumerate paths, reconstruct the 34 columns and compute the Gram reductions. | [Output](audit/expected/ladder_grams.txt) |
| [symplectic_two.py](audit/symplectic_two.py) | 14 | Verify the weighted adjoints, mixed slides and braid identities. | [Output](audit/expected/symplectic_two.txt) |
| [symplectic_products.py](audit/symplectic_products.py) | 15 | Compare the product formula with matrices on active sites. | [Output](audit/expected/symplectic_products.txt) |
| [orthogonal.py](audit/orthogonal.py) | 16 | Check the two straightening formulas and permutations on pairs of subsets. | [Output](audit/expected/orthogonal.txt) |
| [exceptional.py](audit/exceptional.py) | 17 | Reconstruct the six-ended test from the 31 trivalent coefficients and 35 printed tests. | [Output](audit/expected/exceptional.txt) |

## Trying a single example

From this directory run

~~~sh
python verification/check_crossings.py
~~~

The last case has boundary word `2121`. It gives a 48 by 48 matrix with 710 nonzero entries. The determinant is a Laurent monomial times the product of 102 leading coefficients. Compare the [output](verification/expected/check_crossings.txt) with the end of [Lecture 11](../ai/lectures/11.md).

For the example on four and five strings, run `python verification/check_rank_one.py`. In this program `h` denotes the quantum characteristic. The support and carry functions use the shifted label `m = n + 1`, whereas `tensor` takes ordinary highest weights.
