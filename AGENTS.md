# AGENTS.md

## Scope and navigation

This vault holds the current MSc thesis, supporting documentation and selected research outputs. The repository root is the Obsidian vault root. `README.md` is the entry point and `docs/thesis/index.md` lists the manuscript chapters. Preserve clear relative links and use the core Obsidian features. Keep explanatory notes in `docs/supplementary/` outside the manuscript manifest.

The original research workspace retains the thesis plan, methodology plan, corridor baseline, literature library and restricted research records. Consult the thesis plan for scope and the methodology plan for the latest protocol before making substantive research changes. Resolve conflicts explicitly. A documented newer decision in the methodology plan can supersede earlier planning. The submitted manuscript is not an authority for unresolved methodological or ethical decisions.

## Study context and evidence

- The Kathmandu study corridor runs from Bojepokhari to Shiva Chowk/Green Bridge and measures 7,512 m. The ten stored boundary points define eleven functional segments, comprising six road links and five junction influence zones.
- The pilot supplies evidence about practical collection and recorded behaviour. The 64 simulated directional traversals demonstrate how to analyse recorded causes, recurrence and delay. These are descriptive simulation results with no basis for inferring traffic conditions across Kathmandu or effects of interventions.
- Treat `trip_coords.json` as authoritative for fixed route geometry, names and boundary chainages. Use chainage to derive analytical lengths. The rounded stored lengths sum to 7,513 m, one metre more than the route length. Retain the primary functional boundaries and use fixed 50 m and 100 m intervals for supplementary sensitivity checks only.
- Keep confirmed route facts, externally documented claims and field hypotheses separate. Verify external factual claims against the original source. Use the pilot audits for their stated scope and the simulation outputs for numerical findings from generated journeys.
- Use explicit placeholders for unresolved values. Avoid inventing citations, figures, measurements, validation results, fieldwork, approvals or findings. Review dates, scope and source references before changing any claim. Keep unverified interpretations and limitations visible.

## Method and interpretation

- Smartphone measurements show where and when movement changed, and support estimates of its duration and severity. Attribution represents the rider's intended spoken command. Preserve the original recognition output, evidenced corrections and known false activations in their proper records. Audio review and confidence are optional, and the physical source location is unobserved.
- Assign one primary cause per eligible intentional command. Overlapping reports may refer to one movement episode. Count its delay once, keep eligible unlinked reports in the applicable counts, and leave their associated delay unknown. Maintain separate eligibility for labels, spatial summaries and delay measures.
- Use these canonical values for the current codebook: `SIGNAL`, `QUEUE`, `BUS`, `PED`, `ROUGH`, `CONSTRUCTION`, `FRICTION`, `TURNING`, `MARKET`, `SLOW_LEAD_VEHICLE`, `MERGING`, `LEAD_TURN`, `CROSSING_TURN`, `PARKED_BIKE`, `PARKED_CAR`, `DELIVERY_STOP`, `SPEED_BREAKER` and `UNKNOWN`. Preserve historical pilot mappings and present discrepancies as such.
- Treat `UNKNOWN` as valid intentional uncertainty. Do not manufacture it from missing speech, missing confidence or false activation. Retain audit records for crashes, breakdowns and emergencies that invalidate a traversal without assigning a cause label. Assess the reverse passage independently.
- Keep directions separate in initial analysis. Preserve the distinction between report recurrence, episode counts and delay. Avoid unsupported blame of road users, businesses and operators. Treat possible interventions as proposals for further assessment. Avoid inferring roughness from braking related acceleration or vibration.
- RQ1 concerns technical feasibility and the analyses supported by the records. RQ2 concerns ethical risks, safeguards and the evidence for compliance. Rider attention takes priority over report collection. Scrutinise the scope of implementation evidence before drawing conclusions about safety or privacy.
- The thesis uses the objective types Learn & Understand, Design & Develop, and Feedback & Submit. The writing guidance in the original workspace informs organisation, while evidence for the study comes from the project records and verified sources.

## Data and publication

Use `data/README.md` for the evidence map. The pilot GPS summary is derived from two retained traversals. Simulation inputs and outputs remain separate from pilot evidence. Keep raw pilot audio, transcripts, precise trajectories, device exports, unpublished approvals and unauthorised identifiable media in the restricted working project. Existing screenshots and photographs are presentation assets. Check permission and third-party attribution before public release. Keep the synthetic ZIP as a separate download alongside its hash and preserve the report and provenance.

## Editing and presentation

- Use British English and preserve established terminology. Avoid hyphenated compounds in ordinary thesis prose and retain exact quotations, citation keys, filenames, official names and machine readable values.
- Use verified Pandoc citations from `references/bibliography.bib`. Keep citation keys, existing evidence qualifiers and unresolved placeholders intact. Link to original evidence where appropriate. A vault link to a note does not establish a factual claim.
- Keep colour and bold emphasis sparse. Use the established semantic classes for movement records, rider attribution, core thesis terms and RoadLog. Preserve the research question colours and the pale blue technical and pale red ethical callout fills. Use standard Obsidian callouts, with the evidence also stated in the main prose.
- Caption each numbered figure with a short title first, followed by its explanation and source. Keep figure links and numbering consistent. Preserve the declared image sizes where applicable.
- Before and after substantive edits, check alignment among the aim, objectives, research questions, hypotheses, methodology, findings and evidence. Report unresolved differences. Check nearby headings, cross-references, figures, tables and repeated summaries.

## Local Word export

The local `export/chapters.txt` is the authority for which Markdown files enter the Word document. The local export kit uses `references/bibliography.bib` and retains the thesis-specific cover, template and style configuration in `export/`. Run `./export/export.sh` from this vault only when the user explicitly requests a thesis DOCX. The pipeline writes `output/thesis.docx` and validates the final pagination, figure lists and internal links. Git ignores local exporter code, templates, machine settings and generated Office files.
