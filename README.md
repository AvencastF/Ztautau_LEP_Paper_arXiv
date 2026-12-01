# Tau-pair spin tomography at LEP

**Draft outline, 1 December 2026.** This is a fresh manuscript scaffold. Numerical
results, significance claims, author information and final analysis details are
intentionally pending. The existing Overleaf body and preliminary tables were
not imported. The live Overleaf project was left unchanged at the owner's request.

Start with [the writing plan](docs/WRITING_PLAN.md), then edit the TeX section
that it identifies. [The reading guide](docs/LITERATURE.md) explains which
papers inform the structure and how they differ from this measurement.
[The claim and input checklist](docs/CLAIMS_AND_INPUTS.md) lists what is needed
before turning each proposed result into a manuscript claim.

## Two presentations, one scientific source

| Entry point | Purpose | Structure |
|---|---|---|
| `main.tex` | Detailed arXiv manuscript | APS REVTeX 4.2, PRX-style two columns; methods before results; appendices |
| `nature.tex` | Nature Physics narrative preview | Simple one-column article; shared core prose; methods after main narrative |

`sections/introduction.tex`, `sections/results_*.tex` and
`sections/discussion.tex` are included verbatim in both. The abstract, strategy,
methods, bibliography and declarations are also shared for now. Keep scientific
values, uncertainty definitions and interpretation identical. The Nature wrapper
is **not an official Nature Physics production template** and includes planning
material that must be separated or removed at submission.

The APS class options reproduce the inspected Overleaf layout:
`reprint,superscriptaddress,nofootinbib,amsmath,amssymb,aps,floatfix,prx`.
The package list is deliberately small; `revtex4-2.cls` comes from TeX Live or
Overleaf. `prx` selects appearance and does not imply a submission to PRX.

## Build and transfer

Install/use TeX Live or MacTeX with REVTeX 4.2, BibTeX and latexmk, then run:

```sh
make all
make bundle
```

Outputs are `build/main.pdf`, `build/nature.pdf` and
`dist/ztautau-paper-source.zip`. The ZIP includes TeX source, bibliography and
both generated `.bbl` files. It is a writing-transfer bundle, **not a
submission-ready release**. No build command uploads anything.

For Overleaf, transfer the source bundle's contents and set the main document to
`main.tex` with pdfLaTeX. Switch to `nature.tex` to view the narrative alternative.
Do not sync `.git/`, `build/`, internal analysis folders or run outputs. The owner
will perform the transfer; no Overleaf credentials are required by this repo.

The PDFs and ZIP are generated artifacts and are not tracked in Git. Commit
manuscript source and small approved figures; keep raw data, caches and model
weights outside this public repository.
