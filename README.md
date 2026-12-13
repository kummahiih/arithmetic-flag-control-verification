# Arithmetic control of canonical filtrations — verification companion

**Pauli Rikula — independent researcher**

Dependency-free computational companion to *[Arithmetic Control of Canonical Filtrations in Lattice Agreement Domains](https://doi.org/10.5281/zenodo.25157487)*.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25157487.svg)](https://doi.org/10.5281/zenodo.25157487)

[Zenodo manuscript and reproducibility archive](https://zenodo.org/records/25157487). The archive DOI does not establish journal acceptance, priority, or independent referee endorsement.

## Reproduce the checks

Python 3.10 or later; no installation of the research library, category-equations package, Lean, or third-party Python packages is required.

```sh
git clone https://github.com/kummahiih/arithmetic-flag-control-verification.git
cd arithmetic-flag-control-verification
python -B verify_arithmetic_flag_control.py
python -B verify_review_regressions.py
```

On systems with sha256sum, first run `sha256sum -c SHA256SUMS`. GitHub Actions checks source integrity, runs both scripts, and compares the primary verifier's output with the recorded output on Python 3.10 and 3.12. See [Actions](https://github.com/kummahiih/arithmetic-flag-control-verification/actions) for this repository's actual run status.

## What is checked

| Target | Finite control |
| --- | --- |
| Planar directions | 36 exact divisor-count comparisons |
| Complete and partial flags | Cubic complete-flag minimum and oblique line-plane minimum |
| Semistability | All 56 rank-three HNFs at indices 1–4; direct exterior and dual-line comparisons |
| Agreement domains | 1606 kernel and 12615 ambient HNFs at the listed indices; individual lift families |
| Congruence witness | All 32 parity classes; equality on actual generators |
| Strict stability | Root lattices A2, A3, A4; explicit index-189 witness; cube ties |
| Middle-rank instability | All proper grades of a rank-four example |
| Review regressions | Dual coordinate inequality, explicit planar short vectors, rank normalization and strict equality boundary |

The primary script is copied **without modification** from the accepted research implementation. The supplementary review script is separate so that the original evidence and its hash remain intact.

The main theorem concerns lattice theory independently of category equations. Its agreement-domain application uses the same arithmetic optimization to restrict the common domain of exact transformations.

## Manuscript and provenance

- [Manuscript status and pinned source](paper/README.md)
- [Provenance and accepted CI](PROVENANCE.md)
- [Recorded upstream verifier output](verification-output.txt)
- [Original finite verification record](VERIFICATION.md)
- [Proofreading regression scope](REVIEW.md)
- [Research library](https://github.com/kummahiih/python-lattice-filtration-equations)

The scripts check fixed finite examples. They do not prove the unbounded theorem, establish priority, verify the entire research implementation, or provide an end-to-end Lean proof. The public companion includes the corrected Markdown, exact LaTeX source, renderer and editorial revision log. The PDF and publication ZIP are archived on Zenodo; see [paper build instructions](paper/README.md). The top-level `certxiv.json` declares both dependency-free Python replays for certXiv.

The copied verifier retains its upstream MIT license. AI assistance in mathematical exploration, writing and programming is acknowledged.
