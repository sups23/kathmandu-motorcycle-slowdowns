# Appendix B: Instrument Configuration and Processing Specifications

## Evidence status and configuration history

Retained pilot exports, manifests and checks document a historical configuration. The separate simulation used generated labels and [movement records]{.movement-record}, without running Vosk or supplying reference speech. Its executed settings are documented in the analysis scripts. Historical application checks used [RoadLog]{.roadlog-app} 1.1/schema 8/export 2 and a later 1.2/schema 9 manifest with export 4 versus trip text export 3. The Vosk version, model identifier and language could not be verified. Generated commands bypass recognition.

## Sensor and time configuration

Android location uses GPS and network providers, requesting 1,000 ms and minimum distance 0 m. Analytical speed is the recorded GPS speed field, not speed reconstructed from coordinate differences. Motion streams use `SENSOR_DELAY_GAME`, nominally 20,000 microseconds: accelerometer, gyroscope and game rotation vector with rotation vector fallback. These are requested settings, not achieved rates. Database schema version is distinct from the Room library version. The instrument specification retains original epoch milliseconds and monotonic nanoseconds and provides a trip anchor for conversion. The simulation analysis used exported GPS `timestamp_ms` and command `marker_time_ms` directly, without performing anchor conversion. Residual pilot offsets remain unmeasured. Network fixes cannot bridge missing eligible GPS coverage in the historical spatial coverage screen.

## Historical interface screenshot

![Trip details map view](../../../media/others/andriod%20app%20trip%20details%20map%20view.png){height=20cm}

*Figure B.1. Pilot trip map. Historical screenshot of the mapped trip path. It documents the interface, with GPS accuracy and calibrated roughness outside the scope of this evidence.*

The [supplementary instrument and analysis documentation](../../supplementary/instrument-and-analysis.md) in `docs/supplementary/instrument-and-analysis.md` indexes the other screenshots, supporting forms and illustration provenance.

## Pilot check register

For the November revision, `analysis/gps_quality.py --export pilot-data --route trip_coords.json --output analysis/results/pilot_reconciled_quality.json` reproduced the retained GPS report exactly. The utility deliberately assesses historical identifiers 12 and 13 only. These identifiers establish provenance, not ordinal pilot stages. All 69 entries in `pilot-data/checksums.sha256` matched the retained files. The manifest lists ten trip records, 70 event records and 37 audio index entries. These counts do not establish validated observations, continuous audio or a complete pilot history.

| Check | Available evidence and scope |
|---|---|
| Background procedure, 2 September 2026 | Researcher reported three trips with normal connectivity, locked screen, recorded streams/audio and a successful ZIP export. This does not establish offline performance, achieved rates or completeness. |
| Controlled archival failure | Restricted export inspection verified one visible frame processing failure in audio inventory, trip quality and audit records while other streams continued. Only that path was tested. |
| Preparation timeout, 7 September 2026 | Physical device check at 120,042 ms against a 120,000 ms bound preserved a `RECOVERABLE` trip, recorded the timeout, produced no unintended collection records and passed export checksum verification. Other failure paths remain untested. |
| GPS audit, trips 12 and 13 | In the assessed corridor portions, fixes from the GPS provider with reported accuracy at most 25 m were within 50 m of the route. The longest eligible fix intervals were one and four seconds, respectively. No implied speed jumps above 100 km/h were detected. The script sorted timestamps before checking chronology, so the audit does not establish original record order. |
| Historical command mapping | `analysis/results/pilot_analysis.md`, line 109, records `log speed breaker` mapped to `ROUGH`, rather than the later intended `SPEED_BREAKER`. This does not establish a recognition error or verify the physical attribution. No retained evidence establishes a correction. The original label remains unchanged. |

## Full cause codebook

| Cause          | Operational meaning                                                                                                                                                                                              | Justification                                                                      |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `SIGNAL`       | A signal or formal traffic control directly initiates or sustains the movement interruption, proximity alone is insufficient. | Separates controlled delay from general queues. |
| `QUEUE`        | Dense or stationary downstream traffic affects movement and no more specific initiating mechanism is supported. A single constrained vehicle ahead is not automatically a queue. | Records observable accumulation without speculating about an unseen source. |
| `BUS`          | A bus, microbus, tempo or other agreed public transport vehicle stops, boards or alights passengers, blocks usable space or re enters traffic and directly affects movement. | Separates public transport interference from general roadside activity. |
| `PED`          | Pedestrian movement directly requires yielding, stopping or path alteration. | Captures a direct interaction without assigning unsupported blame. |
| `ROUGH`        | A visible surface defect directly causes avoidance or a movement interruption reported by the driver, vibration alone is insufficient. A raised speed breaker is separate. | Preserves surface defect attribution without treating sensor vibration as proof. |
| `CONSTRUCTION` | Active roadworks or adjacent construction directly constrains movement through equipment, materials, excavation, control or closure. | Separates temporary work constraints from ordinary roughness or roadside activity. |
| `FRICTION`     | Directly observed curbside interference not related to market activity reduces usable road space and is not more specifically described by `PARKED_BIKE`, `PARKED_CAR`, `DELIVERY_STOP`, `BUS`, `PED` or `CONSTRUCTION`. | Retains a bounded residual category for supported interference not covered by a specific cause. |
| `TURNING`      | Another vehicle's turning, U turn or access road movement directly interrupts the rider's movement and is not more specifically described by `LEAD_TURN`, `CROSSING_TURN` or `MERGING`. The rider's own planned turn is not a traffic cause. | Retains a bounded category for other directly observed vehicle turning conflicts. |
| `MARKET`       | Collective market, vendor or commercial activity directly constrains usable road space or movement. | Retains a potentially recurrent local mechanism while requiring direct evidence. |
| `SLOW_LEAD_VEHICLE` | One identifiable vehicle ahead directly constrains the rider's movement and cannot be passed, its own reason for moving slowly is not inferred. | Distinguishes a single immediate lead vehicle constraint from a downstream queue. |
| `MERGING` | Another vehicle moves from an adjacent lane, road or access into the rider's travel path and directly causes the rider to slow or yield. | Identifies a direct path entry conflict without splitting it by vehicle type. |
| `LEAD_TURN` | A vehicle ahead turns out of the rider's lane into a side road and directly constrains the rider's movement. | Distinguishes a lead vehicle leaving the lane from merging into the rider's path or an oncoming crossing turn. |
| `CROSSING_TURN` | An oncoming vehicle turns across the rider's path into a road or access on the rider's side and directly causes slowing or yielding. | Identifies the specific crossing conflict described in the pilot review. |
| `PARKED_BIKE` | A parked motorcycle or scooter directly reduces usable road space and causes the rider to slow or alter course. | Separates parked two wheelers from parked cars as observed obstruction types, the distinction does not itself establish different measured effects. |
| `PARKED_CAR` | A parked car directly reduces usable road space and causes the rider to slow or alter course. | Separates parked cars from parked two wheelers as observed obstruction types, the distinction does not itself establish different measured effects. |
| `DELIVERY_STOP` | A vehicle is observed stopped for delivery, collection, loading or unloading and directly obstructs the rider's movement. A vehicle merely traveling to supply a shop is insufficient. | Captures an observed servicing stop without inferring purpose from vehicle type or presence. |
| `SPEED_BREAKER` | The driver reports a movement interruption when crossing a small raised speed breaker in the road. Logging and review do not require a sustained GPS speed reduction, GPS supports movement measurement only. | Distinguishes the raised traffic calming feature from a surface defect classified as `ROUGH`. |
| `UNKNOWN`      | An intentional driver attribution where none of the 17 physical causes is adequately supported. | Retains uncertainty without inventing a cause, not a false activation or unrecorded event. |

> [!note] Valid use of `UNKNOWN`
> `UNKNOWN` is an attribution outcome, not a physical mechanism or miscellaneous category. It can be intentionally recorded when no listed physical cause is supported. No GPS episode is required. Where supplied, `unknown_reason` uses `SOURCE_NOT_VISIBLE`, `CONFLICTING_EVIDENCE`, `INSUFFICIENT_CONTEXT` or `RECOGNITION_UNCERTAIN`. Do not infer a replacement from location or sensors. Known false activations stay in the audit, not in `UNKNOWN`. Unrecorded slowdowns remain unrecorded. Missing optional confidence does not create an `UNKNOWN` event.

Primary cause assignment prefers a supported specific mechanism over a symptom or residual category. `SIGNAL` takes precedence over `QUEUE` when supported. `SLOW_LEAD_VEHICLE` distinguishes one constrained lead vehicle from a queue. `MERGING`, `LEAD_TURN` and `CROSSING_TURN` take precedence over residual `TURNING` when their specific movement is observed. `PARKED_BIKE`, `PARKED_CAR` and `DELIVERY_STOP` take precedence over `FRICTION` when the specific mechanism is supported. `SPEED_BREAKER` is not `ROUGH`. Attribution confidence and `UNKNOWN` resolve uncertainty within an individual command event. No secondary cause is added. Persistent context, such as a narrow carriageway or road condition, remains separate from the primary cause. Known crashes, breakdowns, emergencies and incidents outside the study scope invalidate the affected directional traversal under the exclusion rules rather than receiving a primary cause.

Attribution is the intended live [spoken cause]{.rider-attribution}. Original recognition output and evidenced corrections remain separate. Traffic context and optional confidence may be supplied where available. Physical source points are not collected. Audio checking is optional. GPS, motion sensors and recognition output do not independently prove physical cause. Several commands linked to one episode may have different causes. Describe their combination at episode level without adding a secondary cause to any command. An event without an episode remains in cause counts without assigned delay.

## Simulation archive and execution

The archive is `main-study-data/roadlog-corridor-64-final.zip` (SHA-256: `d4ce32e216c15312a25be6e66c90ae66f4755dba37ee33e184279a9c28501a74`). The ZIP, report and provenance files are available from the [simulation dataset release, v1.0.0](https://github.com/sups23/kathmandu-motorcycle-slowdowns/releases/tag/simulation-v1.0.0). Both legs of each simulated session used the same period, with speed factors of 1.00 off peak, 0.95 in the morning and 0.92 in the evening. The [supplementary instrument and analysis documentation](../../supplementary/instrument-and-analysis.md#simulation-archive-and-execution) gives reproduction commands, file references and additional scenario diagnostics.

The analysis scripts, fixed route definition and derived results are available in the [project repository on GitHub](https://github.com/sups23/kathmandu-motorcycle-slowdowns).

## Historical spatial H1 procedure: coverage screen and proposed resampling test

This historical spatial procedure is distinct from the current H1 assessed in Findings. Its coverage screen was implemented and applied to the generated traversals. The proposed field resampling test was not run. The screen retained only complete directional traversals with eligible GPS coverage in all segments and locations for every retained report. Descriptive recurrence remains the basis of the spatial findings. The [supplementary instrument and analysis documentation](../../supplementary/instrument-and-analysis.md#historical-spatial-h1-procedure-coverage-screen-and-proposed-resampling-test) retains the full historical specification.

## Detailed rules for reports, episodes and delay

### From a rider report to a movement episode

The [rider attributed command event]{.rider-attribution} represents one retained report. A [slowdown episode]{.thesis-term} is a separate period of reduced movement derived from GPS. Keeping these units separate allows the analysis to count what was reported without assuming that each report represents a distinct period of delay. Suppose the rider reports a queue and then reports a vehicle merging while the motorcycle is still moving slowly. The two commands preserve two attributions. If the GPS record supports one continuous slowdown associated with both commands, its duration and delay are counted once. If no qualifying episode can be linked, the reports still contribute to the cause counts. [Figure B.2](#fig-command-episode-relationships) shows these relationships using hypothetical records.

![One queue report linked to one episode, separate queue and merging reports sharing one episode, and a retained queue report without delay measures because movement coverage is incomplete](../../../media/graphics/methodology-commands-and-episodes-v4-corrected.png){#fig-command-episode-relationships}

*Figure B.2. Reports and slowdown episodes. Reports may share one episode, whose delay is counted once; a report without a supported episode has no delay estimate. Source: AI assisted schematic prepared for this thesis.*

The spoken order does not establish which interaction began first, which caused the slowdown or how much each contributed to delay. Overlapping supported movement windows share one `slowdown_episode_id`, while the commands remain separate. Three locations must also be distinguished. An [attribution marker point]{.niche-term} locates the command near its recognition acceptance time, where a suitable GPS match exists. The [derived experienced slowdown onset]{.niche-term} locates the beginning of a qualifying movement episode under the processing rules. The physical source of an interruption, such as the restriction beyond a queue, is not separately collected. [Figure B.3](#fig-onset-marker-restriction) shows why these locations need not coincide.

![Upward motorcycle travel showing a derived slowdown onset behind the rider, a command acceptance marker beside the rider, and a possible restriction beyond the queue whose location is unknown](../../../media/graphics/methodology-onset-marker-restriction-v4.png){#fig-onset-marker-restriction}

*Figure B.3. Slowdown onset and report location. The derived slowdown onset and command marker can occupy different locations; the physical source beyond the queue is unknown. Source: AI assisted conceptual illustration.*

As in the [[05_integration#Assigning rider reports and comparing passages|Khahare assignment example]], the marker determines the report's segment assignment, not the episode's full extent. A command without a suitable location remains in cause counts but not spatial summaries. An episode can cross a segment boundary, while each associated command keeps its own cause and marker assignment.

### Locating reports and deriving slowdown episodes

In the field workflow, the activation word `log` followed by a mapped cause phrase supplied an intentional command. The stored marker time was recognition acceptance, with original timestamps preserved for alignment. The activation word was intended to reduce unintended matching of ordinary speech, but its effectiveness was not measured. The synthetic dataset supplied generated times and labels directly; speech recognition was not run to create them. Acceptance time could follow the experienced interaction. The researcher recalls delayed and omitted commands, including occasions when the current situation was reported instead of an earlier one. No measured latency or omission frequency is available. When attention was required for riding, reporting could be delayed or omitted. These limits mean that the retained reports cannot establish complete coverage of interruptions.

Spatial assignment used the nearest valid GPS reading within 5 seconds of acceptance, with reported accuracy of 25 m or better. An exact tie used the earlier fix. This locates the report, not the preceding interaction. Neither a marker nor its matching window is shifted to compensate for an assumed delay, and an onset is not invented to restore a missing association. A failed match removes only the affected spatial measures, not an otherwise eligible command from cause counts. Deriving an episode required a separate examination of movement. A brief speed dip and a sustained interruption were not treated as equivalent. Reference speeds were calculated separately for each direction and functional segment so that reduced movement was assessed against a local baseline rather than one speed for the entire corridor. This baseline was an analytical reference, not an independently measured free flow condition. The processing rules were:

| Rule | Definition |
|---|---|
| [Reference speed]{.thesis-term} | Median of the fastest 20% of valid GPS speed observations for the same directional functional segment, excluding invalid fixes, route deviations and recorded stops unrelated to traffic. At least 100 valid observations from at least 5 traversals are required; otherwise episode delay for that segment is unavailable |
| Episode start | First crossing below 70% of reference speed, confirmed when speed remains below that level for at least 5 seconds |
| Core slowdown | Speed below 50% of reference speed for at least 10 seconds, or below 5 km/h for at least 20 seconds |
| Episode end | First crossing above 80% of reference speed, confirmed when speed remains above that level for at least 10 seconds |
| Recovery | Period from the final core slowdown sample to the episode end; flagged as incomplete when sustained recovery is not supported before the available window ends |

![Schematic speed profile with start and end threshold crossings, five and ten second confirmation intervals on the same time scale, and a qualifying core below fifty percent of reference speed](../../../media/graphics/methodology-episode-thresholds-v4-exact.png){#fig-illustrated-slowdown-speed-profile}

*Figure B.4. Slowdown detection thresholds. A threshold crossing sets the episode boundary once the required duration confirms it. Source: authored vector schematic informed by an AI assisted draft.*

Within the permitted GPS gap, the analysis holds the previous speed until the next eligible fix. When a slowdown crosses a segment boundary, each speed observation is assessed against its own segment’s reference speed. The first threshold crossing supplies the boundary timestamp only after the required duration confirms it. For example, the episode start is placed at the initial crossing below 70%, not five seconds later when persistence is confirmed. Figure B.4 separates these moments. Recorded GPS speed supplies the movement observations, and each sample uses the reference for its own segment. The numerical choices were informed by researcher judgement and informal pilot inspection rather than formal validation against independently observed episodes. Their individual derivations and a documented comparison of alternatives are unavailable. The researcher identifies 3 October 2026 as consolidation of procedures refined during pilot use, but separate adoption dates and a contemporaneous versioned freeze record have not been supplied. This does not establish prospective specification of the later revised hypotheses. The stricter and looser analyses in the Findings chapter examine dependence on the selected rules, not which thresholds most accurately identify real interruptions. Delay also remains relative to the selected reference condition.

Linking a command to an episode used another timing rule. The specified procedure selects the latest preceding qualifying onset within three seconds of recognition acceptance. If none precedes it, a later qualifying onset within three seconds is allowed. This six second search interval limits onset proximity, not the duration of the episode. It is distinct from the five second tolerance used to find a GPS position. [Figure B.5](#fig-onset-and-gps-matching) places the operations on aligned time axes without treating either window as measured reporting latency.

![Aligned timelines showing a qualifying onset before the command, a separate later onset fallback, and the nearest eligible GPS reading](../../../media/graphics/methodology-timing-matches-v4-exact.png){#fig-onset-and-gps-matching}

*Figure B.5. Onset and GPS matching. The same command time is used to select a slowdown onset and, separately, the nearest eligible GPS fix. Source: authored vector schematic with illustrative timings, informed by an AI assisted draft.*

A report can have a suitable GPS position but no qualifying onset close enough in time. It then contributes to cause and location summaries without an episode delay estimate. Only episodes associated with a command contribute to the reported delay analysis; the processing does not estimate the total number of unmarked slowdowns. Where a linked episode can be followed only to a supported boundary, available partial duration and delay are retained and flagged. A missing reference or GPS gap above five seconds interrupts continuity rather than establishing recovery. An unrecovered endpoint leaves recovery incomplete. This differs from having no qualifying episode, for which episode measures are unavailable rather than zero. Appendix B specifies sample holding, gaps and calculations across segment boundaries.

### Errors, corrections and retained records

The intended live [spoken cause]{.rider-attribution} remained the attribution. An intentional `UNKNOWN` was a valid report of uncertainty and remained in command counts, even without suitable GPS or a derivable episode. A known false activation instead remained in the audit trail and was excluded from analytical command counts. It was not converted into `UNKNOWN`. These treatments distinguish uncertainty about an experienced interruption from a record that was not an intentional report. The procedure allowed demonstrable recognition errors to be corrected after stopping safely, while retaining the original output, corrected value, supporting evidence, reason, researcher and date. A missed intentional command could be reconstructed only with retained evidence of its content and timing under a documented correction rule. A GPS speed dip alone supplied neither. Missing optional confidence remained missing, not zero confidence or grounds for excluding a command. Historical mappings and stored statuses remain as exported.

These provisions did not require retrospective reassessment of every cause. Pilot audio was saved, but its availability does not show that every pilot command was reviewed. Where checks or corrections are documented, their coverage must accompany the results rather than treating unchecked records as individually validated. A comparison between a recognised phrase and evidence of the intended words assesses command recognition, not whether the reported mechanism physically caused the slowdown. Review by the same researcher is not independent rater agreement. The simulation contains generated labels and no reference speech, so it cannot measure recognition accuracy, reporting omissions or how often speaking was safe. Cause counts, spatial summaries and episode delay therefore use different eligible records, as specified in the following analysis section.

## Outcome Measures and Analysis

### Core event measures

The primary measures use three units. Commands count what the rider reported, episodes quantify supported movement changes and eligible passages provide the denominator for spatial recurrence.

| Measure | Purpose |
|---|---|
| Recorded driver attributed command event count and rate | Describe eligible recorded driver reports and primary causes, whether or not an episode is derived |
| GPS derived slowdown episode count and rate | Describe distinct periods of measured reduced movement without counting overlapping commands repeatedly |
| Episode excess delay | Measure delay once for each slowdown episode relative to expected travel |
| Cumulative episode delay | Measure total delay burden without duplicating overlapping command event delay |
| Marker segment persistence | Measure how often adequately located eligible markers recur in a segment |
| Intentional `UNKNOWN` attribution | Retain it as a label. Simulated `UNKNOWN` counts describe generated labels, not measured rider uncertainty |

Secondary measures included episode duration, stopped time and recovery. Stopped time summed supported intervals with recorded speed at or below 1 km/h. None of these measures independently identifies cause. Command totals include eligible reports without episodes and intentional `UNKNOWN`. The eligibility table below distinguishes the denominators and treatment of missing evidence for command, spatial and episode measures.

### Excess delay and delay burden

For each slowdown episode $e$, [excess delay]{.thesis-term} is the difference, in seconds, between its observed travel time $t_{e,\mathrm{obs}}$ and its expected travel time $t_{e,\mathrm{ref}}$.

$$
D_e = t_{e,\mathrm{obs}} - t_{e,\mathrm{ref}}
$$

Expected travel time uses the [specified reference speed](#locating-reports-and-deriving-slowdown-episodes). When an episode crosses a segment boundary, expected time is calculated for the distance travelled within each segment using that segment's reference speed, then summed. In the illustrative example in [Figure B.6](#fig-observed-reference-time), the expected portions of 8 and 12 seconds total 20 seconds. Compared with 30 seconds of observed travel, this gives 10 seconds of estimated excess delay for one episode. These values explain the calculation rather than report corridor measurements. Command causes retain their marker assignments.

For the segment comparison in Figure 6.3, each interval between consecutive eligible GPS readings within a linked episode contributed time to the road actually traversed. If the interval crossed a boundary, elapsed time was split in proportion to the route distance on each side, assuming constant progress between the two readings. An interval with no change in chainage contributed all its elapsed time to the segment containing the position. Expected time was calculated for each portion using its directional reference speed. Observed time less expected time was summed within each segment, retaining any negative contributions. The portions must recover the observed duration and signed delay of each episode. All primary episodes had positive total delay, so the segment sums also recover the positive directional totals in Table 6.1. The output file `segment_delay.csv` records the observed, expected and excess seconds for all eleven segments in both directions. A zero total for a segment with no linked episode gives no estimate for unlinked reports there.

![One slowdown crossing two road segments, with observed travel time of 30 seconds compared with expected portions of 8 and 12 seconds, leaving 10 seconds of estimated excess delay](../../../media/graphics/observed-and-reference-travel-time.png){#fig-observed-reference-time}

*Figure B.6. Observed and reference travel time. Over the same road stretch, 30 seconds observed versus 20 seconds expected gives 10 seconds of estimated excess delay. Times are illustrative. Source: AI assisted illustration prepared for this thesis.*

The signed travel time difference was retained for audit. A zero or negative value contributes zero to cumulative excess delay burden. The primary episodes all had positive signed delay. For a cause $c$, let $E_c$ contain the episodes whose retained commands all have that cause. Their cumulative positive delay burden $B_c$ counts each episode once.

$$
B_c = \sum_{e \in E_c} \max(D_e, 0)
$$

When an episode contains command events with different causes, its delay was counted once under the observed cause combination. Delay summaries distinguish episodes with one recorded driver [attributed cause]{.rider-attribution} from those with several. An event without an associated measurable episode remains in event and cause counts but is not assigned zero delay or included in episode delay summaries. Command frequency, episode frequency, median episode delay and cumulative episode delay are separate measures. ==A frequent command cause will not automatically be treated as the cause producing the greatest overall delay.==

### Marker recurrence

For segment $s$, $N_s$ counts eligible traversals and $M_s$ counts those with at least one adequately located marker from a retained command. Each traversal counts once. When $N_s > 0$, [marker segment persistence]{.niche-term} is

$$
P_s = \frac{M_s}{N_s}
$$

No physical source point persistence is estimated. Cause specific persistence also uses command marker locations. Repeated commands do not increase a traversal numerator beyond one for a segment and cause. Report events without adequate marker GPS separately. Exclude them only from spatial measures. Estimate persistence separately by direction and period where exposure permits. Report the numerator and denominator, not arbitrary stable or incidental labels. Repeated markers do not establish a local obstruction or physical source.

### Quality control rules

The protocol specified checks at several levels because different faults affected different uses of the records. Provider availability showed that a location source supplied records, not that every fix was suitable. Trip assessment therefore considered duration, sample counts, achieved intervals, coverage and failures alongside manifests and eligibility decisions. An export alone could not establish complete capture. These were assessment requirements, not a claim that every listed check had been completed for every retained trip. Never reconstruct a contemporaneous safety entry from recollection. The [[05_integration#What did the instrument checks establish?|instrument checks in Integration]] give the results supported by the pilot evidence. The [supplementary instrument documentation](../../supplementary/instrument-and-analysis.md#supporting-completion-forms) contains the detailed forms.

| Record | What the protocol checks | Why it matters |
|---|---|---|
| GPS and time | Provider, reported accuracy, fix age, gaps, route position, implausible jumps and duplicate or backward timestamps | Determines whether position and movement can support spatial assignment or a continuous episode window |
| Motion and device | Observed intervals, missing readings, clipping, mount movement, resets and handling | Identifies limitations in the retained platform context without treating motion as proof of cause |
| Trip and commands | Route completion, diversions, interruptions, configuration, stops, flags, corrections and derived links | Supports traversal eligibility and separates intentional reports from known recording errors |
| Corridor inventory | Segment or approach identity, date, direction, method, source and unresolved fields | Keeps descriptions tied to their observation scope rather than assuming stable conditions |

### Inclusion, exclusion and audit records

| Measure | Eligibility and treatment of missing evidence |
|---|---|
| Command/cause summaries | Eligible directional traversal in the relevant dataset and retained intentional command; exclude known false activations while preserving source and audit records |
| Marker spatial summaries | Additionally require the nearest valid GPS record within 5 seconds of acceptance and reported accuracy of 25 m or better |
| Episode measures | Eligible complete traversal and a supported movement window associated with a command; a gap over 5 seconds stops continuity, while reference availability governs delay estimation. Supported partial measures remain flagged rather than being treated as complete recovery |

Missing optional confidence, checking or audio did not by itself exclude a command. An unavailable location affected spatial measures, while an unavailable episode affected movement measures rather than cause totals. No qualifying episode meant unavailable delay, not zero delay. Intentional `UNKNOWN` remained valid and was not manufactured from missing data. Commands sharing an episode did not multiply its duration or delay. Historical pending pilot statuses were not retrospectively certified. Under the protocol, route completion failures invalidated the affected traversal. Crashes, breakdowns and emergencies disrupting normal travel required exclusion under `INCIDENT_OR_BREAKDOWN`, with audit records retained rather than a forced cause label. The reverse traversal was assessed independently. Other interruptions or recoverable application states required assessment rather than automatic exclusion.

For a segment to enter a spatial denominator, eligible fixes had to support passage through it without an internal gap exceeding five seconds. No retained marker on an adequately covered passage counted as recorded absence, not evidence that no physical interruption occurred. The historical spatial H1 procedure required a stricter common subset: complete eligible coverage across all eleven segments and a location for every retained marker. Only its coverage screen was applied to the simulation, not the proposed resampling test. This historical procedure was distinct from the current H1 concerning practical collection and record usability.

### Validation and sensitivity

Different claims required different references. The reproduced GPS audit examined continuity in two retained pilot traversals. It did not establish absolute location or moving speed accuracy against an independent reference, nor uniform quality across the pilot archive. Assessing recognition required trustworthy evidence of the intended words and timing; stored labels alone were insufficient. Even correct recognition would establish what was said, not whether the reported explanation was physically correct. Checking by the same researcher was not independent rater agreement. Voice recognition accuracy was not established, and the simulation supplied no human confidence ratings. Sensitivity analysis addressed a different question: how strongly the simulated summaries depended on the processing choices. Stricter and looser episode thresholds changed which movement windows qualified. Alternative reference speeds changed the baseline against which slowing and delay were assessed. Supplementary 50 m and 100 m intervals regrouped located reports without moving the primary functional boundaries. These comparisons examined dependence on analytical choices, not which settings most accurately identified real interruptions. Their outcomes are reported in the Findings chapter.

## Supporting results for Findings

### Pilot GPS intervals

![Median and 95th percentile eligible GPS fix intervals were one second in both assessed pilot traversals. The maxima were one and four seconds, below the five second limit.](../../../media/graphics/evaluation-pilot-gps.png){#fig-evaluation-pilot-gps}

*Figure B.7. Pilot GPS fix intervals. Intervals between eligible GPS fixes in two real pilot traversals. Source: `analysis/results/pilot_reconciled_quality.json`.*

### Directional episode results

| Measure | Towards Shiva Chowk | Towards Bojepokhari |
|---|---:|---:|
| Traversals / exported distance (km) | 32 / 241.273 | 32 / 241.275 |
| Generated commands | 1,313 | 1,308 |
| Commands with a known cause label | 1,297 | 1,284 |
| Commands per exported kilometre | 5.44 | 5.42 |
| Commands linked to an episode | 184 | 173 |
| Distinct linked episodes | 147 | 134 |
| Distinct linked episodes per exported kilometre | 0.61 | 0.56 |
| Episodes with incomplete recovery | 19 | 1 |
| Median signed excess delay per episode (s) | 16.5 | 15.5 |
| Cumulative positive excess delay across linked episodes (min) | 48.8 | 47.7 |
| Median supported episode duration (s) | 28.0 | 24.5 |
| Median stopped time in the supported window (s) | 0 | 0 |
| Median recovery time among complete recoveries (s) | 3.0 (n = 128) | 3.0 (n = 133) |

*Sources: `cause_frequency.csv` and `episode_summary.csv`, all periods. Cumulative delay covers supported episode windows, not entire journeys.*

### Full distribution of simulated labels

![Paired directional counts for all eighteen simulated command labels. Lead turn, slow lead vehicle and merging have the highest combined counts.](../../../media/graphics/evaluation-causes.png){#fig-evaluation-causes}

*Figure B.8. Simulated cause frequencies. Command labels from 64 simulated traversals ranked by combined count and shown separately by direction. Source: `cause_frequency.csv`, all periods.*

### Additional simulation outputs

The [supplementary instrument and analysis documentation](../../supplementary/instrument-and-analysis.md#additional-simulation-results) provides the estimated delay concentration chart and the table of simulated journeys by period and direction.

### Sensitivity results

The standard rule linked 281 episodes, compared with 188 under stricter thresholds and 417 under looser thresholds. The stricter start, core and recovery thresholds were 65%, 45% and 85% of reference speed. The looser thresholds were 75%, 55% and 75%. The looser rule gained 182 command links and lost 12 from the standard set. With the main episode thresholds held fixed, the fastest 10% and 30% reference speed settings produced 315 and 267 episodes respectively. Source: `episode_sensitivity.csv` and `exploratory/scenario_stability.csv`.

![Distinct linked episode counts by direction under the primary rules, stricter and looser thresholds, and reference speeds using the fastest 10% and 30% of eligible GPS speeds.](../../../media/graphics/evaluation-sensitivity.png){#fig-evaluation-sensitivity}

*Figure B.9. Episode sensitivity by direction. Distinct linked episodes under alternative thresholds and reference speed rules, by travel direction in the simulation. Source: `episode_sensitivity.csv`.*
