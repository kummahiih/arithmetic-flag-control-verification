# Supplementary proofreading controls

## Version 2

See the [revision notes](REVISION.md) and [replay instructions](README.md). The two original scripts are unchanged from [v1](https://github.com/kummahiih/arithmetic-flag-control-verification/tree/589f36d36252afd15ab5a7e6391fae0ac1ea00bc). The [third check](verify_cubic_v2.py) verifies minimum index 24 and 12 distinct minimizers for the rank-four coordinate flag. The [recorded output](verification-output.txt) covers all three checks.

## Historical v1 record

The review raised objections concerning slope normalization, inverse-compound coordinate bounds, planar short vectors and normalized squared covolume. These controls are independent of the primary script and are intended to make the numerical examples transparent, not to replace the mathematical proofs.

- For the compound inner product with matrix C, the j-th coordinate is represented by the vector C inverse times e_j. The squared norm of that representative is the j-th diagonal of C inverse. The script checks this identity on a rational nondiagonal positive-definite form, a diagonal counterexample to using C itself, and an actual grade-two compound form.
- For the plane with metric diag(1,4), the vectors (b minus an appropriate multiple of the first diagonal, 1) lie in the HNF lattice. The script checks explicit witnesses of squared length 4 or 5 at index three and at the excluded shears of index four. It independently checks the shortest squared length eight for the retained shear, using the lower bound for vectors outside a finite box.
- Squared covolume eight in rank three has normalized squared covolume two; the multiplicative slope is the positive square root of two. Exact powers avoid floating-point roots.
- In the square lattice, index one gives equality, not a split canonical flag. Index two permits strict increase and gives one realization of the horizontal target.

PDF extraction, missing glyphs, line breaks, accents and table placement are visual editorial questions, not conclusions of these scripts. The corrected paper will be inspected separately before publication.
