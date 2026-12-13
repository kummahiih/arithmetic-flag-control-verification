# Manuscript and reproducibility — 13 December 2026

**Author:** Pauli Rikula, independent researcher. Archived manuscript: [DOI 10.5281/zenodo.25157487](https://doi.org/10.5281/zenodo.25157487) · [Zenodo record and downloadable bundle](https://zenodo.org/records/25157487). No journal acceptance or independent referee endorsement is asserted.

- [Corrected Markdown](arithmetic-flag-control-draft.md)
- [LaTeX source](arithmetic-flag-control.tex)
- [BibTeX references](arithmetic-flag-control-references.bib)
- [Deterministic Markdown-to-LaTeX renderer](render_manuscript.py)
- [Editorial revision log](arithmetic-flag-control-editorial-review.md)
- [Matching research repository source at 9db54e65410e2de24e2784f7fa8f580432d3d600](https://github.com/kummahiih/python-lattice-filtration-equations/tree/9db54e65410e2de24e2784f7fa8f580432d3d600/paper)
- [Original proof and reference audit](https://github.com/kummahiih/python-lattice-filtration-equations/blob/a497aac3b557363cc52b976ebc0c3658be7e4fcc/paper/arithmetic-flag-control-proof-audit.md)
- [Literature audit](https://github.com/kummahiih/python-lattice-filtration-equations/blob/a497aac3b557363cc52b976ebc0c3658be7e4fcc/paper/arithmetic-flag-control-literature.md)

## Rebuild the paper

From the repository root, with Python 3.10+ and a LaTeX distribution providing pdfLaTeX, Latin Modern, AMS math, geometry, microtype, booktabs, caption, needspace, fancyhdr, and hyperref:

```sh
python -B paper/render_manuscript.py paper/arithmetic-flag-control-draft.md /tmp/arithmetic-flag-control.tex
cmp /tmp/arithmetic-flag-control.tex paper/arithmetic-flag-control.tex
cd paper
pdflatex -interaction=nonstopmode -halt-on-error arithmetic-flag-control.tex
pdflatex -interaction=nonstopmode -halt-on-error arithmetic-flag-control.tex
```

The LaTeX source is the exact source used for the submission candidate. PDF bytes may vary with the TeX distribution and build timestamps. The downloadable publication bundle is archived on Zenodo. Journal publication is not asserted here.

The original verifier and supplementary regressions remain unchanged. The top-level `certxiv.json` explicitly declares the two dependency-free Python replays and their time limits. It does not declare Lean verification for the complete manuscript.
