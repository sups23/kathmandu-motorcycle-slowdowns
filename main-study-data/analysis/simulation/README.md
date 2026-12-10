# RoadLog corridor analysis

Source: RoadLog corridor simulation, 64 traversals. This analysis demonstrates what the processing workflow can extract from the archive. It does not estimate actual corridor traffic, validate speech recognition, or establish how safeguards were implemented in the field. The source archive and its provenance are unchanged. The thesis draft has not been edited.

See the [exploratory findings](exploratory/README.md) for paired travel times, delay concentration, marker timing, label combinations, spatial density and episode stability.

## Results

| Measure | Bojepokhari → Shiva Chowk | Shiva Chowk → Bojepokhari |
|---|---:|---:|
| Generated traversals | 32 | 32 |
| Generated command markers | 1,313 | 1,308 |
| Markers matched to eligible GPS | 1,313 | 1,308 |
| Markers linked to an episode | 184 | 173 |
| Distinct linked episodes | 147 | 134 |
| Episodes with incomplete recovery | 19 | 1 |
| Median signed excess delay per episode | 16.5 s | 15.5 s |
| Cumulative positive delay burden | 48.8 min | 47.7 min |
| Functional segment persistence range | 29/32 to 32/32 | 11/32 to 32/32 |

- **Labels:** `LEAD_TURN` (453), `SLOW_LEAD_VEHICLE` (443) and `MERGING` (356) were the most frequent of 2,621 generated labels. The 40 `UNKNOWN` labels reflect the documented seeded revision and do not estimate driver uncertainty.
- **Linkage:** 357 markers (13.6%) linked to 281 episodes; 2,264 markers remained in the label counts without assigned delay. Of the 281 episodes, 57 had multiple commands and 49 had multiple distinct labels. Each episode contributes only once to delay totals.
- **Sensitivity:** The stricter and looser alternatives yielded 188 and 417 episodes, against 281 in the primary run. Using the fastest 10% or 30% of valid speeds for reference estimation yielded 315 or 267 episodes, respectively. These differences show how strongly episode yield in this archive depends on processing choices; they do not calibrate which settings are best for field data.
- **H1:** Both directions met the implemented coverage checks on 32 generated traversals across 15 generated dates. The persistence ranges are descriptive; no field hypothesis test or p-value is reported. The generated dates do not establish the assumptions needed for inference about observed rides.
- **RQ2/H2 and collection feasibility:** Not evaluated from this archive. Generated sensor records and command labels cannot verify driver safety, privacy controls, speech recognition performance or other field safeguards.

## Outputs and reproduction

Download `roadlog-corridor-64-final.zip` from the [simulation dataset release, v1.0.0](https://github.com/sups23/kathmandu-motorcycle-slowdowns/releases/tag/simulation-v1.0.0) and place it in `main-study-data/` alongside its report and provenance.

From the repository root, run `python main-study-data/analysis/simulation/run.py` with Python 3.11 or later. It streams the ZIP, verifies its SHA-256 against the report, reconciles stream totals and verifies command and episode linkage counts. No external dependencies are needed.

| Output | Contents |
|---|---|
| `traversal_quality.csv`, `reference_speeds.csv` | Fix counts, GPS gap and endpoint checks, stream totals and reference speed support |
| `commands.csv`, `episodes.csv`, `example_speed_trace.csv` | Derived command locations, unique episode links, episode measures and a worked trace dataset |
| `cause_frequency.csv`, `episode_summary.csv` | Direction and period summaries, denominators, label combinations and distributions |
| `marker_persistence.csv`, `h1_coverage.csv` | Functional and 50 m/100 m grid recurrence, and the coverage screen for H1 |
| `marker_persistence_by_cause.csv` | Functional segment recurrence by label, with distinct eligible passages, marker counts and linked marker counts |
| `episode_sensitivity.csv` | Episode yield, linkage, recovery and delay under each scenario |
| `cause_frequency.svg`, `marker_persistence.svg`, `episode_sensitivity.svg` | Figures generated from the corresponding tables |

## Implementation decisions for this simulation

- All 64 generated traversals are included as simulation inputs, not as reconciled pilot or main field records. Command labels are read from the archive with no new corrections or review. GPS quality is screened separately from simulated command retention. Sensor stream totals are reconciled; high frequency continuity and field recording feasibility are not assessed.
- Fixes use the GPS provider, reported accuracy of 25 m or better and a 50 m route projection tolerance. For the coverage screen, endpoints must have fixes within 50 m and five seconds. Persistence uses supported passage across each unit with no internal gap over five seconds. The 7,512 m route and stored boundary chainages define segment lengths rather than the rounded segment length sum. `segment_zero_based` in the command table is zero indexed; other segment tables start at one.
- Use the earlier fix for an exact timestamp tie, the latest qualifying preceding onset or otherwise the nearest later one, and hold the previous speed only across fix intervals up to five seconds. Use 1 km/h or less for stopped time. GPS chainage differences, split at segment boundaries, supply expected travel time; unsupported portions are not filled. These are implementation choices, not evidence of a historical protocol freeze.
- The stricter start, core and recovery ratios are 65%, 45% and 85%; the looser ratios are 75%, 55% and 75%. Duration rules and the absolute low speed criterion are held fixed. These are scenario checks chosen for the simulation, not field validated thresholds.
