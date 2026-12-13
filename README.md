# Arithmetic Control of Canonical Filtrations in Lattice Agreement Domains

Pauli Rikula · Independent researcher · Version 2 · 13 December 2026

[Zenodo v2 · DOI 10.5281/zenodo.25158318](https://doi.org/10.5281/zenodo.25158318) · [certXiv v2](https://certxiv.org/abs/certxiv:2612.00067) · [Version 2 record](https://zenodo.org/records/25158318)

This archive contains the manuscript, its LaTeX source, a single BibTeX database and three finite verification scripts. The first release is archived on [Zenodo](https://doi.org/10.5281/zenodo.25157487) and [certXiv](https://certxiv.org/abs/certxiv:2612.00067v1). These identifiers refer to v1.

The certXiv publication notice lists TCB-2 as the declared tier for version 2. See the [public article](https://certxiv.org/abs/certxiv:2612.00067) for the tier supported by sandbox replay and the latest review.

## Reproduce the checks

Extract all files together. Use Python 3.10 or later in this directory. The scripts use the standard library and require no network access. The third script imports the first one.

```sh
python -B verify_arithmetic_flag_control.py
python -B verify_review_regressions.py
python -B verify_cubic_v2.py
```

Compare their output in that order with verification-output.txt. The file certxiv.json lists the three checks. For an automated comparison, integrity check and citation audit run

```sh
python -B check_bundle.py
```

The manuscript maps each example to a function in Section 9.2. The checks cover finite instances. The separate rank-eight research optimizer and Lean project are outside this archive.

## Rebuild the paper

The source is arithmetic-flag-control-v2.tex. Use a TeX Live installation with pdfLaTeX, BibTeX, Latin Modern and the packages in the preamble. Keep references-v2.bib in the same directory.

```sh
pdflatex -halt-on-error arithmetic-flag-control-v2.tex
bibtex arithmetic-flag-control-v2
pdflatex -halt-on-error arithmetic-flag-control-v2.tex
pdflatex -halt-on-error arithmetic-flag-control-v2.tex
```

The generated bibliography is a build product. The source database contains 11 works and all are cited. SHA256SUMS covers the supplied files except itself. Check the original files before rebuilding because timestamps, fonts and TeX versions can change the PDF bytes.

## Origin

The v2 source revises the corrected research manuscript at [ece176724542](https://github.com/kummahiih/python-lattice-filtration-equations/commit/ece176724542d523101a3f6b6551234ebc4e93b7). The LaTeX in this bundle is the version 2 source. The earlier Markdown renderer generates an earlier edition.

The original verifier and supplementary checks are unchanged from [companion commit 589f36d36252](https://github.com/kummahiih/arithmetic-flag-control-verification/tree/589f36d36252afd15ab5a7e6391fae0ac1ea00bc). The cubic check and bundle checker are additions in this archive. The included LICENSE is the companion software license. See REVISION.md for the changes and evidence limits.
