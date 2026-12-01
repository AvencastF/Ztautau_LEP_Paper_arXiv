# Scaffold validation

Checked 1 December 2026 with local TeX Live 2025 / REVTeX 4.2.

- `make all` and `make bundle` completed successfully.
- APS preview: 5 pages. Nature narrative preview: 9 pages.
- Both PDFs were rendered and visually inspected. Each contains four labelled
  figure-planning boxes. No measurement plots or numerical results were inserted.
- All 18 cited BibTeX keys resolve, are unique, and have a metadata-verification
  record. There are no undefined citations or references, overfull boxes, stuck
  floats or LaTeX errors in the final builds.
- REVTeX emits the nonfatal nameref warning that the definition of `label` has
  changed, plus a few underfull-box spacing diagnostics. The rendered output was
  inspected; this is not a claim of a warning-free production manuscript.
- The transfer ZIP passed its archive integrity check and includes both entry
  points, their inputs, the bibliography and generated `.bbl` files.
- The APS document compiled successfully from the ZIP extracted into a separate
  temporary directory, without access to the manuscript's working-directory
  inputs. Standard TeX Live packages are still required.

This validates the writing scaffold and transfer mechanics only. It does not
validate any physics result, analysis software, significance or journal submission.
