# Supplementary instrument and analysis documentation

[Appendix B](../thesis/chapters/appendix_b.md) records the settings and evidence used in the thesis. This file includes supporting forms, historical documentation and additional simulated results.

## Supporting completion forms

### Context fields and optional confidence

These field protocol categories were not used to infer causes in the simulation.

| Field | Controlled values |
|---|---|
| `WEATHER` | `CLEAR`, `CLOUDY`, `LIGHT_RAIN`, `HEAVY_RAIN`, `OTHER` |
| `ROAD_WETNESS` | `DRY`, `DAMP`, `WET`, `STANDING_WATER`, `UNKNOWN` |
| `ROUTE_DIVERSION` | `NO`, `YES` |
| `NON_TRAFFIC_STOP` | `NONE`, `PERSONAL`, `FUEL_OR_MAINTENANCE`, `RESEARCH_SETUP`, `POLICE_OR_ADMINISTRATIVE`, `OTHER` |

The specification retains an optional confidence vocabulary. The simulation did not supply human confidence ratings. `3` means clearly visible or strongly supported; `2`, probable with another explanation possible; `1`, ambiguous; and `0`, unsupported physical attribution. Missing confidence is not zero, does not exclude commands and does not create `UNKNOWN`. These forms organise existing evidence, not a new survey. Retain unmeasured fields explicitly. Never reconstruct a contemporaneous safety entry from recollection. Use `INCIDENT_OR_BREAKDOWN` to exclude the affected directional traversal when a crash, breakdown or emergency disrupts normal travel. Retain its audit record without assigning a cause label for the incident. Assess the reverse traversal independently.

```text
Segment: ID; direction; observation date; method; width/lanes;
footpaths/crossings; surface/drainage; frontage/parking/loading;
vehicle mix/public transport; source locator; uncertainty/not measured.

Junction: ID; actual incoming approach; direction; date/period/method;
width/lanes; control infrastructure/operation; crossings;
turning/merging; queue/public transport; source; uncertainty.

Validation: check (GPS continuity / recognition / timing / motion /
pilot audio / export); procedure/input; actual denominator;
configuration and clock/version; result; limitation; status.

Audit: criterion ID; stakeholder/risk; stage/control; evidence;
MET / DEVIATION / NOT_EVALUATED / NOT_APPLICABLE;
deviation reference; residual risk; reviewer; actual assessment date.
```

SAFE01, PRIV01, ATTR01 and REPORT01 are proposed identifiers, not proof of a prospectively fixed register. H2 requires a defined applicable register and affirmative evidence, not a successful template entry.

## Historical interface screenshots

These existing presentation assets accompany the submission within their approved release scope. Raw pilot audio, transcripts and precise trajectories have separate access restrictions.

[Trip context entry screen](../../media/others/andriod%20app%20trip%20context%20inputs%20before%20starting%20trip.jpeg)

*Trip context screen. Researcher supplied screenshot.*

[Trip details audio and speed profile](../../media/others/andriod%20app%20trip%20details%20page%20with%20audio%20and%20speed%20profile%20widget%20visible.jpeg)

*Pilot playback screen. Historical screenshot of the playback and speed interface.*

These pilot screenshots document interface capabilities, not completeness or achieved recording quality. Pilot audio was saved and remained under restricted access. An audio playback “segment” is a recording chunk, not a spatial functional segment. Screenshot labels mean SPD: speed. RGH: roughness. LAT: lateral acceleration. LNG: longitudinal acceleration, as supplied by the researcher. Their units and derivations are not established here. RGH is not evidence of calibrated International Roughness Index, independent road condition validity or an adopted primary outcome.

## Illustration provenance and editable sources

The photographs and historical interface screenshots document the supplied equipment and application views. The opening illustration was generated from the route definition, pilot checks and simulation summaries. Its street scene, map and speed trace are schematic. The traffic illustrations are schematics. The charts in Findings use the archived pilot audit and simulation analysis identified in their captions. The pilot GPS interval chart concerns two real pilot traversals. The charts in Findings concern simulated journeys. Figure 4.5 summarises the measurement and observation approaches compared in the literature review and the procedure proposed for [rider reports]{.rider-attribution}. The generation prompt accompanies the image. The word cloud counts selected terms in this edition’s main chapters.

## Processing implementation notes

Reference speed is the median of the fastest 20% of valid observations in each directional functional segment, excluding invalid fixes, deviations and recorded stops unrelated to traffic. At least 100 observations from five traversals are required. See [the detailed decision rules](../thesis/chapters/appendix_b.md#locating-reports-and-deriving-slowdown-episodes) for the primary thresholds and duration requirements. The simulation used start, core and recovery ratios of 70%, 50% and 80%; the stricter ratios were 65%, 45% and 85%, and the looser ratios were 75%, 55% and 75%. Separate reference speed alternatives used the fastest 10% or 30% with the primary thresholds. These settings were not calibrated against field observations.

Locate a command with the nearest eligible GPS fix within five seconds of acceptance, using the earlier fix for an exact tie. A command without such a fix remains eligible for label counts but not spatial summaries. This location rule is separate from the three second onset rule for episode linkage. First crossings define the boundaries after the sustained duration is confirmed. Previous speed is held between eligible fixes within the permitted continuity limit, an assumption rather than observation between samples. Threshold duration continues across segment boundaries only while each observation satisfies its own segment's reference threshold.

Select the latest preceding qualifying onset within three seconds of recognition acceptance. If none exists, allow a later onset within three seconds. Episode duration is not limited to this six second association interval. Any overlapping full windows are combined, while commands remain separate and shared delay is counted once. No qualifying episode leaves the command without episode measures, not zero delay. At an invalid reference or gap over five seconds the supported window stops. The analysis does not bridge it to declare recovery. At an unrecovered endpoint, only the available duration contributes and recovery is incomplete. Distance is split at segment boundaries and expected time accumulates only where a reference exists. Stopped time sums supported intervals for which the recorded speed at the start of the interval is at or below 1 km/h.

## Simulation archive and execution

The generator assigned speed factors of 1.00 off peak, 0.95 in the morning and 0.92 in the evening. The same session period applied to both legs. These are generation settings.

Download `roadlog-corridor-64-final.zip` from the [simulation dataset release, v1.0.0](https://github.com/sups23/kathmandu-motorcycle-slowdowns/releases/tag/simulation-v1.0.0) and place it in `main-study-data/`. Its SHA-256 is `d4ce32e216c15312a25be6e66c90ae66f4755dba37ee33e184279a9c28501a74`. Retain the adjacent `.report.json` and `.provenance.json` files and the fixed `trip_coords.json` route input. Use Python 3.11 or later and run the following commands from the repository root.

```sh
python3 main-study-data/analysis/simulation/run.py
python3 main-study-data/analysis/simulation/explore.py
python3 export/generate_evaluation_visuals.py
```

The first script verifies the checksum and stream totals and produces the primary command, episode, recurrence and sensitivity outputs. The second checks session pairing against provenance and produces the paired, period and supplementary summaries. These checks do not establish recording completeness, recognition accuracy or physical cause validity. The third script renders the evaluation graphics with Matplotlib. The pilot GPS interval chart uses `analysis/results/pilot_reconciled_quality.json`. Figures 6.1–6.5 and the supplementary simulation charts use simulation outputs and route metadata where applicable. The input paths and hashes are recorded in `media/graphics/evaluation-provenance.json`. Rebuilding the pilot GPS interval chart uses the aggregate JSON. Rerunning the underlying audit requires the restricted pilot export.

`marker_persistence.csv` reports recurrence for any marker. `marker_persistence_by_cause.csv` separates labels by functional segment, direction and period. Every eligible passage enters the denominator. For a given label, only eligible passages containing at least one located marker of that label enter its numerator, once per passage. Zero means no recorded marker of that label under adequate coverage, not that the physical cause was absent. A proportion is unavailable when no passage qualifies.

| I5 Gothatar Pahelo Pul, all periods | Label | Markers | Passages with label / eligible passages | Linked markers |
|---|---|---:|---:|---:|
| Towards Shiva Chowk | `QUEUE` | 32 | 32/32 | 0 |
| Towards Bojepokhari | `MERGING` | 10 | 10/32 | 0 |
| Towards Bojepokhari | `SLOW_LEAD_VEHICLE` | 1 | 1/32 | 0 |

`exploratory/period_results.csv` combines direction and period summaries. `exploratory/paired_sessions.csv` supplies the comparison within each session underlying the 11 of 32 result; the separate directional totals in `paired_summary.csv` cannot establish that disagreement count. The paired measure sums positive excess delay across linked episodes on each leg. A leg with no linked episode has an empty sum of zero, not an estimate of zero journey delay. `commands.csv` and `episodes.csv` retain the episode links and measures. In `link_diagnostics.csv`, the mutually exclusive timing classes contained 357 linked commands, 208 unlinked commands inside a qualifying window, 366 other commands within ten seconds of a qualifying onset, 588 within three seconds of a candidate start without a qualifying window and 1,102 in the remaining category. The timing classes did not change linkage.

## Historical spatial H1 procedure: coverage screen and proposed resampling test

This historical spatial procedure is distinct from the current H1 assessed in Findings. Its coverage screen was implemented and applied to the generated traversals. The proposed field resampling test was not run. Descriptive persistence remains primary. The researcher approved a day cluster bootstrap as exploratory supporting analysis, with one overall comparison per direction. It is not confirmatory evidence. The directional null is equal marker occurrence probability across the eleven predefined functional segments. Failure to reject does not establish equality. This compares the actual variable length units, not equal distance risk or physical source locations.

Resampling whole days is intended to preserve dependence among observations from the same day rather than treating markers or segments as independent replicates. @cameron2015 [sec. II.F] explains whole cluster resampling in a regression setting, while section VI.A describes the difficulty of inference with few clusters. This is methodological background, not a validation of the present binary vector range test, its centred tail probability or the 15 day project threshold. Independence between days and the procedure's calibration still require scrutiny. No regression model or replacement bootstrap is adopted from that source.

**Historical subset and recorded absence.** The proposed field test would have used eligible directional traversals from the planned evaluation, excluding pilot trips and traversals disrupted by incidents. All eleven segments would have used the same complete traversal subset. The screen requires route completion, GPS provider fixes with reported accuracy of 25 m or better, no interval longer than five seconds between eligible fixes and adequate coverage at both traversal boundaries. Network fixes do not bridge missing eligible GPS coverage. Every retained marker must be assignable to a segment under the nearest valid GPS match within five seconds of recognition acceptance. Failing the historical screen does not automatically exclude a traversal from other eligible command or episode summaries.

For each eligible traversal and segment, record one for at least one retained, adequately located marker and zero otherwise. Repeated markers do not increase this binary value. Intentional `UNKNOWN`, commands without episodes and missing optional confidence or review remain eligible. Exclude known false activations while preserving their records. Zero means no retained marker was recorded under adequate spatial coverage, not that no physical slowdown occurred. Missing coverage is not zero. The stricter H1 subset may be selective and does not establish complete marking.

**Statistic and resampling.** In the proposed historical test, $m_s$ counts H1 eligible traversals with a marker in segment $s$, and $N$ is the common denominator of eligible traversals in that direction. Each traversal has equal weight. The statistic $T$ is the range of the eleven segment persistence estimates.

$$
\hat{p}_s = \frac{m_s}{N}, \qquad T = \max_s \hat{p}_s - \min_s \hat{p}_s
$$

Group complete traversal vectors by local study date in Asia/Kathmandu. Within each direction, resample $G$ eligible study days with replacement, keeping all eligible traversals and eleven segment outcomes within each sampled day together, including duplicate clusters when a day is drawn repeatedly. Do not shuffle segment identities or resample markers independently. Use 10,000 resamples with fixed seed `20261106` and record the generator and software version on implementation. In resample $b$, recalculate the traversal weighted proportion $p_s^{(b)}$, subtract the original estimate $\hat{p}_s$ for each segment, and take the range of those centred differences as $T^{(b)}$. If $K$ resamples have $T^{(b)} \ge T$, the approximate upper tail probability is

$$
p = \frac{1 + K}{10{,}001}
$$

This newly specified day cluster procedure estimates the tail probability by bootstrap resampling rather than an exact randomisation test. The former source recurrence permutation analysis used a different procedure.

**Decision and non-evaluation.** Use $\alpha = 0.05$ and Holm correction across the two directional overall tests. Report raw and adjusted p-values. If only one direction is evaluable, retain the family of two and adjust its raw p-value $p$ to $\min(1, 2p)$. Report the other as not evaluated, not as evidence of equality. A significant overall result does not identify particular segment pairs. Keep cause and period breakdowns descriptive unless separately approved. Require at least 15 H1 eligible study days per direction. This is a conservative project rule, not a validated universal minimum or a power guarantee. Results remain exploratory even when met. Days must reasonably be independent and comparable sampling units. Resampling retains within day dependence but does not correct dependence between days or remove scheduling, period mix and coverage limitations. If there are fewer eligible days, assumptions cannot reasonably be justified or the bootstrap statistic has zero variation, do not report a p-value for that direction. Report descriptive persistence and the reason. Do not automatically add collection or select a replacement test to achieve significance.

For each direction report $G$, $N$, exclusions and reasons, all eleven numerators and denominators, $T$, the resampling settings, approximate raw and adjusted p-values where evaluable, and limitations. The detailed approved record is `docs/research_records/h1_specification.md`. The coverage screen supplied descriptive eligibility counts only; no resampling or inferential result is reported. A confirmatory design or change to this procedure requires separate justification and approval.

## Additional simulation results

### Concentration of positive delay

![Cumulative shares of positive delay as simulated episodes are added from highest to lowest delay. The highest tenth accounts for 25.8% outward and 33.9% on return. Complete recovery results are shown alongside.](../../media/graphics/evaluation-concentration.png){#fig-evaluation-concentration}

*Concentration of estimated delay. Cumulative positive delay by share of simulated episodes ranked from highest to lowest estimated excess delay. Markers identify the highest tenth of episodes, rounded up to a whole episode. The adjoining comparison shows this share for all episodes and for episodes with complete recovery. Sources: `exploratory/delay_rank.csv` and `exploratory/delay_concentration.csv`.*

### Journeys by period and direction

| Period | Direction | Traversals | `QUEUE` / all commands | Linked episodes | Median excess delay (s) | I5 passages with a marker |
|---|---|---:|---:|---:|---:|---:|
| Morning | Outward | 11 | 68/463 | 50 | 16.7 | 11/11 |
| Morning | Return | 11 | 44/439 | 48 | 14.6 | 7/11 |
| Off peak | Outward | 7 | 34/284 | 34 | 15.6 | 7/7 |
| Off peak | Return | 7 | 25/285 | 25 | 17.7 | 1/7 |
| Evening | Outward | 14 | 66/566 | 63 | 17.7 | 14/14 |
| Evening | Return | 14 | 50/584 | 61 | 15.5 | 3/14 |

*Source: `exploratory/period_results.csv`. Only the final column refers to I5; the command and delay measures cover the whole corridor.*
