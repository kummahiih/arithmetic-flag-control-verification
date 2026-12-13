# Provenance

## Version 2

The author supplied the [Zenodo v2 record](https://zenodo.org/records/25158318) and [DOI 10.5281/zenodo.25158318](https://doi.org/10.5281/zenodo.25158318). The [verification snapshot](https://github.com/kummahiih/arithmetic-flag-control-verification/tree/0bce6c846559224ba9ab107fb7efaadcad677882) predates the DOI assignment. Use that commit to compare the original files. The repository citation and README were updated after the archive was prepared.

See the [revision notes](REVISION.md) and [replay instructions](README.md). The two original scripts are unchanged from [v1](https://github.com/kummahiih/arithmetic-flag-control-verification/tree/589f36d36252afd15ab5a7e6391fae0ac1ea00bc). The [third check](verify_cubic_v2.py) verifies minimum index 24 and 12 distinct minimizers for the rank-four coordinate flag. The [recorded output](verification-output.txt) covers all three checks.

### External verification of v2

The [certXiv article](https://certxiv.org/abs/certxiv:2612.00067/arithmetic-control-of-canonical-filtrations-in-lattice-agreement-domains) records two TCB-2 replays on 13 December 2026 at [`ba35705b50e31ff6139069ee51ff5aaee38122d1`](https://github.com/kummahiih/arithmetic-flag-control-verification/commit/ba35705b50e31ff6139069ee51ff5aaee38122d1). This merge commit and the archive snapshot `0bce6c846559224ba9ab107fb7efaadcad677882` share Git tree `5a433a0f876e3c2786241d29f506c1c401848c64`.

The two [replay reports](README.md) cover 24 repository files with SHA-256 Merkle root `2d95b99d767ffd72b69b88fd05a81ee1eb92f308153348b8b819346cf3832d9d`. The PDF and ZIP each have their own file checksum. The certXiv bibliography audit resolved all 13 records, comprising the 11 cited works and two inline links to the earlier publication.

## Historical v1 record

The research repository is [kummahiih/python-lattice-filtration-equations](https://github.com/kummahiih/python-lattice-filtration-equations).

| Item | Identifier |
| --- | --- |
| Accepted manuscript/proof audit snapshot | `a497aac3b557363cc52b976ebc0c3658be7e4fcc` |
| Manuscript Markdown Git blob | `8add15058bf3f73f815b0af426c0e8b7e247b0f2` |
| Standalone verifier Git blob | `c160b60893334a4a6b00235d1e0ee6517ba396c1` |
| Standalone verifier SHA-256 | `c2219b1e730d4ad8f68b7e17eeda7c3e745e7367467ec6193a15d1ca421cbb9b` |
| Accepted verifier PR head | `b9bdd14888124af0e2df2f14378867d9087984ba` |
| Verifier merge | `26c741f51cb68f7a8c47b8dbef584e930edfe3e3` |

Upstream [PR #258](https://github.com/kummahiih/python-lattice-filtration-equations/pull/258) passed Python 3.10, Python 3.12 and Lean in [run 48664795741](https://github.com/kummahiih/python-lattice-filtration-equations/actions/runs/48664795741). The proof/reference audit [PR #259](https://github.com/kummahiih/python-lattice-filtration-equations/pull/259) passed all three jobs in [run 48666458620](https://github.com/kummahiih/python-lattice-filtration-equations/actions/runs/48666458620). The original verifier also passed the recorded local Python 3.13.5 execution on 11 December 2026.

The file verification-output.txt is the recorded upstream output, not a claim that a new run has already passed in this repository. Companion-specific CI results are available under Actions. The additional review regressions are new code and do not alter the accepted script.

This snapshot is a reproducibility anchor, not a claim that no newer research or formalization exists. At the time of this original snapshot no release, DOI or external submission had been created. See the later archive entry below.

## Editorial candidate, 13 December 2026

The corrected manuscript and LaTeX source are pinned to research commit `605ac16a22ec989e109cb3f214c3eb354cb14c8c` ([PR #263](https://github.com/kummahiih/python-lattice-filtration-equations/pull/263)). The companion carries the identical source blobs. The two verifier scripts and upstream recorded output are unchanged. GitHub Actions checks the source correspondence and replays both scripts. At that editorial stage no publication or DOI was asserted.

## certXiv reference correction, 13 December 2026

The submission checker selected the containing book title for reference 6 instead of the chapter title. The revised Markdown and LaTeX emphasize the chapter title, preserving its DOI and arXiv identifier. The matching manuscript and separate BibTeX source are pinned to research commit `9db54e65410e2de24e2784f7fa8f580432d3d600` ([PR #264](https://github.com/kummahiih/python-lattice-filtration-equations/pull/264)). The mathematical body, renderer and verification scripts are unchanged. The updated PDF is built separately from the corrected source. This does not assert journal acceptance or successful certXiv parsing.

## Zenodo archive, 13 December 2026

The author supplied the archive DOI [10.5281/zenodo.25157487](https://doi.org/10.5281/zenodo.25157487) ([record 25157487](https://zenodo.org/records/25157487)). The corrected manuscript sources are pinned by the [research merge](https://github.com/kummahiih/python-lattice-filtration-equations/commit/164d84bdbe77b1b7578608d7159b17b1a3485d12) and [companion merge](https://github.com/kummahiih/arithmetic-flag-control-verification/commit/fcdd1236024bb152c2c1e2cd69b313e18109c92e). All Lean and Python jobs on [research PR #264](https://github.com/kummahiih/python-lattice-filtration-equations/actions/runs/49122613609) and both Python jobs on [companion PR #2](https://github.com/kummahiih/arithmetic-flag-control-verification/actions/runs/49122693021) passed. This is an archive link, not an assertion of journal acceptance or external replay success.
