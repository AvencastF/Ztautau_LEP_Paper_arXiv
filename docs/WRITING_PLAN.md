# Writing plan

Prepared 1 December 2026. This is an editorial proposal; the ongoing run does
not yet supply approved final numbers to this repository.

## One-sentence argument

Reconstruct the full tau-pair spin information in archived DELPHI collisions
near the Z pole, use it to test distinct forms of quantum correlation, and
resolve their production-angle dependence with a common uncertainty model.

The proposed headline is **full spin tomography with quantum interpretation**.
Entanglement, discord, steering and Bell results are linked consequences of
that measurement. Do not force all four into the title or present their
significances as statistically independent evidence.

Working title: **Spin tomography and quantum correlations in tau pairs at LEP**.
Possible later titles, conditional on final evidence:

- Quantum correlations in tau pairs at the Z pole.
- Observation of spin entanglement in tau pairs with DELPHI data.
- Spin tomography of tau pairs and evidence for Bell correlations at LEP.

Use the neutral working title until the author team approves the headline.

## arXiv and Nature Physics

arXiv is a preprint venue, not a competing scientific version. REVTeX is a
format choice. The same study can have a detailed preprint and a shorter
journal narrative, with the same results, definitions, uncertainties and
conclusions. Nature Physics permits preprints; disclose the posting and update
it with the publication link when appropriate. See the
[preprint policy](https://www.nature.com/nphys/editorial-policies/preprints-conference-proceedings).

The difference is more than section order: the journal version needs a compact
scientific argument and a deliberate division among main text, Methods,
Extended Data and Supplementary Information. Shared prose is practical if the
core is written compactly from the start. Put specialist expansions in separate
method/appendix files instead of lengthening the shared introduction.

The current [Nature Physics Article guidance](https://www.nature.com/nphys/content)
specifies up to 3,000 main-text words, a 200-word unreferenced abstract, six main
display items, ten Extended Data items, 3,000 Methods words and 50 references.
It asks for descriptive headings rather than generic Introduction/Results/
Discussion headings. Treat these as submission-time checks, not immutable
rules. Initial submission does not require special journal typesetting:
[initial formatting](https://www.nature.com/nphys/submission-guidelines/initial-formatting).

| Content | Detailed preprint | Nature Physics preview | Shared source |
|---|---|---|---|
| Opening argument | Introduction | Unheaded opening | `sections/introduction.tex` |
| Experimental idea | Measurement strategy | Reading the spins of tau pairs | `sections/strategy.tex` |
| Formalism, detector, selection, inference | Dedicated sections before results | Methods after narrative | `methods/*.tex` |
| 15 spin coefficients | Results subsection | The full spin structure | `sections/results_sdm.tex` |
| Quantum observables | Results subsection | Quantum correlations at the Z pole | `sections/results_quantum.tex` |
| Differential measurement | Results subsection | Angular structure | `sections/results_differential.tex` |
| Interpretation and limitations | Discussion | Implications for collider quantum measurements | `sections/discussion.tex` |
| Detailed validation and numerical tables | Appendices | Extended Data / separate supplement at submission | `appendices/*.tex` |

Suggested shared main-text budget: opening 450 words; strategy 350; spin
results 450; quantum results 650; angular results 450; discussion 450. Total
about 2,800, leaving room for essential transitions. This is our editorial
budget, not a journal prescription. A useful preprint target is roughly
10–14 two-column pages plus references and appendices; no arXiv page limit is
being asserted.

## Section briefs

| Section and file | Question for the reader | What to write | Required input |
|---|---|---|---|
| Introduction | Why revisit these data? | Quantum information context; prior collider measurements; LEP legacy; precise new question | Checked novelty and final main claim |
| Strategy | How do visible decays reveal spin? | One causal account of selection, reconstruction, response, joint fit and quantum tests | Frozen workflow, Fig. 1 |
| Framework | What exactly is measured? | Full 15-parameter matrix; axes, tensor order, phase-space averaging; each quantum criterion | Convention checks and criterion references |
| Data and simulation | Which collisions and response model? | Years/energies/luminosities; run quality; generators; DELSIM/reconstruction; weights | Approved manifests and certified normalization |
| Selection | How is the sample defined? | Cut table; decay labels; photon/pi0 definitions; classification and neutrinos | Frozen selection, cutflow and validation |
| Inference | How are coefficients and errors extracted? | Actual correlated objective; shared-event covariance; nuisance parameters; physicality and null tests | Final config, closure, coverage, tail validation |
| Systematics | What can imitate the result? | Detector, background, MC and model uncertainties, with correlations | Impact table and independent checks |
| Spin results | What spin information did the data determine? | Six polarization plus nine correlation coefficients; covariance; goodness of fit | Fig. 2 and full numeric table |
| Quantum results | Which properties are supported? | Primary entanglement result, then distinct discord/steering/Bell tests with assumptions | Fig. 3 and calibrated tests |
| Angular results | How does the state change across phase space? | Predeclared bins; response; bin-averaged theory; covariance | Fig. 4 and joint differential outputs |
| Discussion | What changes, and what remains limited? | Interpretation, comparison to prior work, limitations and reusable result release | Approved claims and release scope |

Each paragraph should do one job. Avoid a standalone catalogue of related work:
use references where they establish the question or justify a method. Explain
machine learning through the reconstruction problem it solves, then put the
architecture/training details in Methods or an appendix. This is a physics
measurement paper, unless the final evidence makes a different emphasis necessary.

## Figures and tables

Four planned main figures keep both versions aligned. The current TeX contains
labelled empty figure boxes, not simulated or experimental stand-ins.

| Item | Scientific purpose | Minimum content |
|---|---|---|
| Fig. 1: measurement concept | Make the inference understandable | Decay topology, spin axes, response and fit; show validation/control roles |
| Fig. 2: full spin result | Establish the actual measured object | All 15 coefficients; statistical/total errors; matched prediction; correlation matrix |
| Fig. 3: quantum tests | Show each conclusion and its boundary | Witness/discord/steering/Bell values; null boundaries; confidence intervals; exact definitions |
| Fig. 4: angular dependence | Establish the differential result | Bin-averaged coefficients/quantum observables; response-aware errors and prediction |
| Optional Fig. 5 | Support the weakest essential inference link | Independent closure or dominant detector/reconstruction validation |
| Optional main Table 1 | Make headline results auditable | Values, uncertainty, null, p-value/significance and phase-space domain |

Preprint tables: data by year/energy, selection and cutflow, sample composition,
systematic impacts, full spin coefficients and correlation matrices. Nature
Methods/Extended Data can hold the reproducibility essentials; lengthy
cross-checks and full numerical tables belong in the supplement or data release.
Do not displace a validation necessary to believe the main claim into obscure
supplementary material.

## Drafting sequence

1. **Now:** agree the argument, notation, section responsibilities and planned
   figures; write stable detector/background context and method descriptions
   with unresolved details marked. The scaffold provides that starting point.
2. **When the nominal run is frozen:** import only approved numeric summaries,
   configuration identifiers, uncertainty definitions and figures. Write the
   three results sections and figure captions first.
3. **Complete the inference:** resolve physical-state treatment, nonlinear
   observable errors, composite nulls, systematic effects, coverage and
   differential migration. Downgrade or omit claims that are not supported.
4. **Write the common narrative:** revise introduction and discussion around
   what the results actually demonstrate. Finalize the abstract and title last.
5. **Prepare the journal presentation:** keep the shared core; compress or move
   technical detail; split supplementary material; check counts and declarations.
6. **Pre-submission review:** check citations and novelty again, verify all
   figures/tables against one frozen result release, remove every planning prompt,
   obtain author approval, and compile the exact upload bundle.

No schedule or successful production milestone is implied by this sequence.
The owner will write the sections and perform the Overleaf synchronization.
