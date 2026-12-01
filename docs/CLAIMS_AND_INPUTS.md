# Claims, definitions and missing inputs

Status: 1 December 2026. Every analysis claim below is **needs final evidence**.
The user's desired results are the writing targets, not findings certified by
this scaffold. No diagnostic fit values are copied into this public repository.

## Claim–evidence map

| Proposed claim | Evidence needed | Wording before approval |
|---|---|---|
| Full spin tomography | Simultaneous sensitivity to 15 coefficients; full covariance; acceptance/response closure; stated domain and conventions | Measurement of the 15 spin coefficients is planned |
| Observation of entanglement | Valid witness with separable null; full uncertainties; calibrated tail and robustness | Test of entanglement |
| Observation of discord | Precisely defined discord; measured subsystem; valid physical-state evaluation; zero-discord null; bias/coverage and systematics | Determination of discord is planned |
| Observation of steering | Named sufficient/necessary criterion, direction, measurement class and applicability; local-hidden-state null; full uncertainty calibration | Test of a specified steering criterion |
| Evidence for Bell correlations | Fixed or optimized statistic; appropriate null, search treatment, nuisance profiling and tail validation | Test of Bell-sensitive spin observables |
| Differential measurement | Fixed bins/domain; adequate sensitivity; migration/acceptance correction; joint cross-bin covariance and closure | Angular study is planned |
| First measurement / discovery | A precisely scoped claim plus current tau, top and hyperon literature review | No priority claim |

## Important scientific decisions

1. **Physical-state inference.** The code inspected for this outline has an
   unconstrained simultaneous coefficient fit. This is not automatically a
   physical reconstructed density matrix. Decide how physical states and
   uncertainty are inferred before reporting concurrence or entropy-based
   discord. Clipping eigenvalues or discarding nonphysical toys changes the
   estimator and requires its own validation. A linear entanglement witness can
   remain useful with an unconstrained coefficient estimator.
2. **Full polarization.** Do not borrow formulas that assume vanishing single-spin
   polarizations, diagonal C or a Bell-diagonal state without establishing the
   approximation and its uncertainty. At the Z pole this is especially relevant.
3. **Quantum hierarchy.** Entanglement, discord, steering and Bell correlations
   are distinct. Nonzero discord does not establish entanglement. A sufficient
   steering witness below threshold does not demonstrate absence of steering.
   Entanglement implies nonclassicality, but a separate discord estimate is useful
   only with a clear quantitative purpose; it is not an independent replication.
4. **Bell interpretation.** State which fixed measurement axes or optimization
   define the statistic. Distinguish `S_max > 2`, `u1 + u2 > 1` and fixed-axis
   combinations with a square-root-of-two bound. Inferring these from decay
   distributions is not a freely chosen-setting, loophole-free Bell test.
5. **Null calibration.** Statistical-only, conditional, Asimov, diagnostic and
   final observed results need separate labels. A value divided by its Gaussian
   error is not automatically the significance of a nonlinear or composite-null
   test. Finite-toy bounds and model-extrapolated tails must be distinguished.
6. **Differential scope.** Choose signed cos(theta) or explicitly folded
   |cos(theta)|. Preserve forward/backward information when claimed. Define
   truth versus reconstructed binning, averaging, and migration. Do not equate
   f(average rho) with average f(rho) for nonlinear quantum quantities.
7. **Ensemble and conventions.** State event-by-event spin-axis alignment,
   beam direction, boosts and averaging domain. A change of phase-space
   averaging is not merely a relabeling of a quantum state.
8. **Independent validation.** Account for overlap of control/calibration and
   measurement samples, and for shared events among histogram projections.
   Keep tuning decisions separate from interpreting the target observables.

## Terminology ledger

| Term | Convention for this draft |
|---|---|
| Quantum entanglement | Spell out on first use; avoid an unexplained QE acronym |
| Spin density matrix | rho for tau+ tensor tau-; all 15 coefficients retained |
| A / B | Current code labels A = tau+, B = tau-; draft writes B+ and B- |
| C_ij | First index belongs to tau+, second to tau- |
| n, r, k | Axis names only until the frozen handedness/boost definition is verified |
| Analyser / polarimeter | Specify signed charge convention and decay information used |
| Quantum discord | Specify measured subsystem and projective/POVM domain |
| Steering | Name direction and criterion; do not equate all criteria |
| Bell observable | Name statistic, normalization, axes and null threshold |
| Differential | State the variable, bin boundaries, domain and response treatment |
| DELPHI data | Does not imply DELPHI Collaboration authorship or endorsement |

## Inputs to collect from the final analysis

- Accepted runs, energies, luminosities, data-quality masks and sample provenance.
- Nominal signal/background generation, spin transport, detector conditions,
  weights, stitching and normalization.
- Frozen selection, cutflow and classification definitions; fit/control/validation
  populations and their overlaps.
- Reconstruction/training configuration, independent splits, random sampling
  policy, model versions and closure studies.
- Coefficient vector, covariance, goodness of fit, nuisance results and full
  uncertainty breakdown; uncertainty and physicality prescription.
- Quantum-observable definitions, null fits, pseudo-experiments, tail calibration
  and approved claim wording.
- Differential binning, response/migration, bin-averaged predictions and cross-bin
  covariance, including links to the inclusive estimator where relevant.
- Author list, affiliations, acknowledgements, collaboration status, competing
  interests and data/code release scope.

## Local evidence inspected, without publishing run contents

The project guide's latest dated analysis entries and the local `joint_fit`
README, conventions and derived-observable implementation were inspected for
methodological consistency on 1 December 2026. They supersede older descriptions
of a positivity-constrained fit and opposite tensor ordering. The local checkout
was behind its remote, so this is orientation for writing, not certification of
the ongoing run or its exact software. Reconcile with the frozen final run before
replacing method prompts with factual prose. No analysis source was changed and
no NERSC job was submitted or modified.
