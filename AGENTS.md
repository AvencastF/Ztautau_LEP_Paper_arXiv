# Manuscript instructions

This repository contains a writing scaffold, not approved experimental results.
Keep `main.tex` (APS REVTeX 4.2) and `nature.tex` (Nature Physics narrative preview)
as thin wrappers around the same introduction, results and discussion files.

- Read `docs/WRITING_PLAN.md`, `docs/CLAIMS_AND_INPUTS.md` and `docs/LITERATURE.md`
  before substantive writing. Distinguish measured results, projections and plans.
- Do not import old Overleaf numbers, private correspondence, run logs, data,
  model weights or internal artifact paths. This GitHub repository is public.
- Keep all 15 spin coefficients in scope. Verify charge, axis and tensor-order
  conventions against the frozen analysis before inserting numbers or formulas.
- Do not describe an unconstrained coefficient estimator as a physical density
  matrix. Nonlinear quantum observables require a documented physical-state and
  uncertainty prescription. Do not silently clip eigenvalues.
- No discovery, observation, evidence or priority claim without its approved
  null test, full uncertainty treatment and current literature check.
- Preserve citation provenance. Never invent references, cuts or successful checks.
- Run `make all` after TeX changes. Inspect warnings and render changed pages.
  `make bundle` creates a transfer bundle; it does not submit to any service.
- The owner will synchronize Overleaf. Do not edit the live project implicitly.
