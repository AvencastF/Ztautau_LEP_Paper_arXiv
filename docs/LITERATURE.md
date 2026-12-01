# Literature and paper architecture

Targeted search and reading, 1 December 2026. This is a curated starting
bibliography, not an exhaustive systematic review or a certified priority search.
Bibliographic fields were checked using Crossref, INSPIRE and primary paper
records. `reference-verification.json` records the metadata sources. Failed
publisher/full-text access is distinguished below from actual reading.

## Search scope

Searches covered DELPHI/LEP tau polarization and transverse spin correlations;
tau-pair tomography at Belle II, FCC-ee and the LHC; collider entanglement,
discord, steering and Bell measurements; and current Nature Physics/APS guidance.
Representative queries included `DELPHI transverse spin correlation`,
`precise measurement tau polarisation LEP-1`, `tau LEP entanglement Bell`,
`quantum discord steering collider`, and exact arXiv identifiers.

Primary sources used were published articles, arXiv papers, CERN records and
publisher guidance. Search snippets were discovery aids. Academic-search MCP
tools were not available, so web search, public Crossref records and INSPIRE
exports supplied the evidence. Python HTTPS retrieval failed locally; curl
successfully retrieved metadata. A Crossref rate limit and an incorrect detector
DOI candidate were resolved through INSPIRE; the verified detector DOI is
10.1016/0168-9002(96)00463-9. Do not reuse the rejected candidate.

## Papers to read first

### 1. DELPHI: historical transverse spin measurement

P. Abreu et al. (DELPHI), *Measurement of the transverse spin correlation in
Z → tau+ tau− decays*, **Phys. Lett. B 404, 194–206 (1997)**.
[DOI](https://doi.org/10.1016/S0370-2693(97)00586-8),
[full text](https://research.dial.uclouvain.be/server/api/core/bitstreams/09ca05f4-d479-401b-a860-322e853bafb5/content).
BibTeX: `delphi_transverse`.

**Read:** paper structure and the selection, extraction, uncertainty and combined
result sections, especially Sections 4–7. It connects acoplanarity to a
transverse-spin parameter using simulated calibration, then discusses
systematics before combining categories.

**Use here:** an essential predecessor, and a model for making the observable,
detector response and background controls explicit. The new paper must explain
the extension to the full spin information rather than imply LEP never measured
transverse correlations. Do not identify its convention-dependent C_TT with a
modern C_rr merely because the letters look similar. Historical cuts and
generator assumptions are not the present analysis prescription.

### 2. DELPHI: precise tau polarization

P. Abreu et al. (DELPHI), *A precise measurement of the tau polarisation at LEP-1*,
**Eur. Phys. J. C 14, 585–611 (2000)**.
[DOI](https://doi.org/10.1007/s100520000363),
[INSPIRE](https://inspirehep.net/literature/511443).
BibTeX: `delphi_pol`.

**Verified:** metadata and abstract; it uses exclusive and inclusive decay
analyses and combines results across LEP periods. Full text could not be
retrieved from the attempted primary endpoints in this session. The project's
existing reference register identifies detector/PID and channel sections, but
that is not a fresh full-paper audit here.

**Use here:** the primary historical polarization reference and a reading task
before writing detailed PID/calibration comparisons. Extract the exact
channel estimators, data-driven response checks and combination treatment from
the paper when drafting those sections. Do not import its luminosity or cut
values into the current sample description.

### 3. CMS: simultaneous full spin measurement

A. Hayrapetyan et al. (CMS), *Measurements of polarization and spin correlation
and observation of entanglement in top quark pairs using lepton+jets events from
proton-proton collisions at sqrt(s) = 13 TeV*, **Phys. Rev. D 110, 112016 (2024)**.
[DOI](https://doi.org/10.1103/PhysRevD.110.112016),
[full text](https://arxiv.org/html/2409.11067v2).
BibTeX: `cms_full_spin`.

**Read:** section architecture, measurement strategy and coefficient extraction,
including the 15-component template expansion and differential binning.

**Use here:** the closest structural model for the detailed preprint: strategy,
detector/sample, reconstruction/backgrounds, joint extraction, systematics,
results. Report the full coefficient vector before interpreting entanglement.
Its likelihood and channel definitions are not those of this DELPHI analysis;
cite it as precedent, not as a substitute for explaining our objective.

### 4. ATLAS: a broad-audience quantum measurement

G. Aad et al. (ATLAS), *Observation of quantum entanglement with top quarks at
the ATLAS detector*, **Nature 633, 542–547 (2024)**.
[DOI and article](https://www.nature.com/articles/s41586-024-07824-z),
[arXiv](https://arxiv.org/abs/2311.07288).
BibTeX: `atlas_entanglement`.

**Read:** primary abstract and main-text excerpts; full publisher access was
intermittent. The central measurement uses an entanglement-sensitive observable
derived from decay angles. It is not a full 15-coefficient tau measurement.

**Use here:** lead with the physical question and decisive evidence, then explain
how the detector measurement supports the claim. This is a Nature article,
not a source of Nature Physics formatting rules. Use the latter journal's own
instructions for word limits and submission structure.

### 5. Tau quantum studies: distinct environments

K. Ehatäht, M. Fabbrichesi, L. Marzola and C. Veelken, *Probing entanglement and
testing Bell inequality violation with e+e− → tau+tau− at Belle II*,
**Phys. Rev. D 109, 032005 (2024)**.
[DOI](https://doi.org/10.1103/PhysRevD.109.032005),
[full text](https://arxiv.org/html/2311.17555v2).
BibTeX: `belle_feasibility`.

**Read:** abstract, section structure and measurement discussion. This is a
feasibility study with hadronic polarimeters and production-angle selection,
not an observation in Belle II data. Borrow its clear separation of spin
formalism, quantum criteria, reconstruction and simulation. Do not transfer
its projected sensitivity or lower-energy kinematic assumptions to the Z pole.

M. Fabbrichesi and L. Marzola, *Quantum tomography with tau leptons at the FCC-ee:
Entanglement, Bell inequality violation, sin(theta_W), and anomalous couplings*,
**Phys. Rev. D 110, 076004 (2024)**.
[DOI](https://doi.org/10.1103/PhysRevD.110.076004),
[full text](https://arxiv.org/html/2405.09201v2).
BibTeX: `fcc_tomography`.

**Read:** abstract, architecture and method/result organization. It separates
analytic results from simulated tomography and treats detector/ISR effects.
Use it to motivate Z-pole tomography and the need to keep polarization and
correlations together. It is a future-collider study, not evidence of a DELPHI
measurement or validation of archived detector response.

Y. Zhang et al., *Entanglement and Bell nonlocality in tau+tau− at the LHC using
machine learning for neutrino reconstruction*, **JHEP 04 (2026) 190**.
[DOI](https://doi.org/10.1007/JHEP04(2026)190),
[full text](https://arxiv.org/html/2504.01496v2).
BibTeX: `tau_ml`.

**Read:** version metadata, abstract, section architecture and the location of
the reconstruction and inference methods. The arXiv submission dates to 2025;
the verified journal publication is 2026. It is a simulation study, despite
observation-style wording in its abstract. Use it to explain why neutrino
reconstruction matters, with network details after the physical setup. The LEP
paper must demonstrate its own data calibration and response closure.

### 6. The hierarchy: a direct contemporary comparator

Y. Afik et al., *Experimental characterization of the hierarchy of quantum
correlations in top quark pairs*, **Phys. Rev. D 113, 096015 (2026)**.
[DOI](https://doi.org/10.1103/qqvz-87d2),
[latest checked text, v2](https://arxiv.org/html/2602.15115v2).
BibTeX: `top_hierarchy`.

**Read:** v1 framework excerpts, plus v2 metadata, abstract and updated text.
The study evaluates discord, steerability, Bell correlations and magic using
measured CMS spin matrices, with explicit attention to basis and phase-space
dependence. It reports discord and evidence for steerability, but no observed
Bell correlation in its studied regions.

**Use here:** mandatory context for claims about the hierarchy at colliders.
The tau-specific advance must be stated precisely. Do not claim the first
collider discord or steering result. Its approach to derived observables is
worth comparing, but state-class assumptions and uncertainty procedures must
be checked before reuse. Magic is outside the requested core scope here.

## Supporting references

| Key | Verified source | Role and reading status |
|---|---|---|
| `aleph_transverse` | R. Barate et al. (ALEPH), Phys. Lett. B 405, 191–201 (1997), [DOI](https://doi.org/10.1016/S0370-2693(97)00664-3) | Metadata and primary abstract checked; historical transverse-transverse and transverse-normal measurements; not full-text audited |
| `delphi_detector` | P. Abreu et al., Nucl. Instrum. Meth. A 378, 57–100 (1996), [DOI](https://doi.org/10.1016/0168-9002(96)00463-9) | Detector citation; metadata verified, detailed detector claims require page-level reading |
| `delphi_branching` | P. Abreu et al., Eur. Phys. J. C 10, 201–218 (1999), [DOI](https://doi.org/10.1007/s100529900110) | Leptonic selection/ID source; metadata verified, cuts not imported |
| `discord_steering` | Y. Afik and J. R. Muñoz de Nova, Phys. Rev. Lett. 130, 221801 (2023), [DOI](https://doi.org/10.1103/PhysRevLett.130.221801) | Collider discord/steering formalism; metadata and abstract checked |
| `discord_collider` | T. Han et al., JHEP 05 (2025) 081, [DOI](https://doi.org/10.1007/JHEP05(2025)081) | Discord definitions and reconstruction subtleties; metadata and abstract read; special-state analytic formulas require an applicability check |
| `wootters` | W. K. Wootters, Phys. Rev. Lett. 80, 2245–2248 (1998), [DOI](https://doi.org/10.1103/PhysRevLett.80.2245) | Standard two-qubit concurrence; metadata and primary abstract checked |
| `peres` | A. Peres, Phys. Rev. Lett. 77, 1413–1415 (1996), [DOI](https://doi.org/10.1103/PhysRevLett.77.1413) | Partial-transpose criterion; metadata checked |
| `horodecki_chsh` | R. Horodecki, P. Horodecki and M. Horodecki, Phys. Lett. A 200, 340–344 (1995), [DOI](https://doi.org/10.1016/0375-9601(95)00214-N) | Optimized two-qubit CHSH criterion; metadata checked |
| `ollivier_zurek` | H. Ollivier and W. H. Zurek, Phys. Rev. Lett. 88, 017901 (2001), [DOI](https://doi.org/10.1103/PhysRevLett.88.017901) | Foundational discord definition; Crossref publication date is 2001 (the volume is often cited as 2002) |
| `wiseman_steering` | H. M. Wiseman, S. J. Jones and A. C. Doherty, Phys. Rev. Lett. 98, 140402 (2007), [DOI](https://doi.org/10.1103/PhysRevLett.98.140402) | Steering/entanglement/nonlocality distinction; metadata checked |

The BibTeX is a starting library. Add the final generators, tau-decay packages,
ML method, selected steering criterion, data archive and inference references
once their actual use is frozen. A metadata match is not evidence that an
algorithm, cut or statistical claim has been verified from the full paper.

## Structural recommendation from the reading

Combine the detailed experimental sequence of the CMS full-spin paper with the
observable-to-response reasoning of the DELPHI transverse-spin paper. Keep the
shared opening broad and compact, and organize the results around the measured
matrix, quantum implications and angular dependence. Use the recent hierarchy
paper to define the novelty boundary. The Nature Physics narrative should
foreground these same results and move reproducibility detail to Methods and
supporting material, rather than tell a different scientific story.
