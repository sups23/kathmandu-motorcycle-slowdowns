# Integration of Tools and Technologies

Mapping a report such as “log queue” requires a timed record of the command, a usable position and a route on which to place it. Estimating delay requires a fourth thing, a usable stretch of movement readings. The pilot examined how the phone stored commands and whether there were gaps between GPS readings. The corridor definition supplied the geography. The simulation allowed all four parts to be used together and their limits to be examined.

## Study Corridor and Road Segmentation

### Corridor definition and field context

The route definition places each recorded journey on the same 7,512 m corridor from Bojepokhari to Shiva Chowk/Green Bridge through Jadibuti, Pepsicola, Khahare Chowk, Mahantar and Gothatar Pahelo Pul [@route_definition]. Outward travel (`A_TO_B`) runs from Bojepokhari to Shiva Chowk. Return travel (`B_TO_A`) follows the corridor in reverse. Figure 5.1 shows the areas defined for the comparisons described in [[03_methodology#Choice of corridor and units of comparison|Methodology]].

![Full Bojepokhari to Shiva Chowk/Green Bridge study corridor](../../../media/routes/entire_trip.png){width=4.38in}

*Figure 5.1. Study corridor and segments. Study corridor coloured by functional segment. Chainage increases from Bojepokhari (0 m) to Shiva Chowk/Green Bridge (7,512 m). Source: researcher supplied route screenshot prepared as described in Appendix A, using an OpenStreetMap basemap [@openstreetmap; @leaflet].*

During reconnaissance on 6 September 2026, the researcher reported mixed traffic with a strong motorcycle presence and repeated changes in gradient between Khahare Chowk and Gothatar Pahelo Pul. On 12 September, the researcher reported congestion and constrained or absent footway provision along the photographed Khahare approach. These accounts describe the setting on particular visits. They do not establish traffic shares, usual congestion levels or the cause of an individual slowdown. Appendix A gives the confirmed route geometry. The [supplementary corridor profiles](../../supplementary/corridor.md#supporting-context-profiles-not-route-data) do not establish measured road widths, traffic shares or public transport service frequencies.

### Junction zones and connecting roads

A set of ten internal boundaries divides the route into five junction influence zones (`I`) and six connecting road links (`S`) [@route_definition]. The junction zones cover selected approaches and departures at Jadibuti, Pepsicola, Khahare Chowk, Mahantar and Gothatar Pahelo Pul.

During reconnaissance on 6 September the researcher checked whether the stored boundaries covered the intended junction areas. The check established which area a report would enter. The cause of an interruption still depended on the [rider’s account]{.rider-attribution}.

### Locating a record along the route

[Chainage from Bojepokhari]{.niche-term} means distance measured along the route from its origin. It provides the common distance reference for locating records and segment boundaries. The Khahare Chowk zone, for example, begins at 4,119 m and ends at 4,289 m, giving a length of 170 m [@route_definition]. A returning rider enters this zone at the higher chainage and leaves at the lower one. The boundaries identify the same road area in both directions, while separate analytical records preserve differences in the approaches experienced. Analytical segment lengths are calculated by subtracting each start chainage from its end chainage. This gives a total of 7,512 m, whereas the individually stored segment lengths sum to 7,513 m after rounding. Appendix A provides the complete register and rounding explanation [@route_definition].

### Assigning rider reports and comparing passages

Suppose a rider begins slowing before Khahare and reports a queue after entering the junction zone. A suitable GPS reading places the report in Khahare. It cannot locate the head of the queue. Two such reports during one visit count twice in a list of reports and once in a count of visits with a report. Keeping both counts applies the Oakland sampling lesson to a different question. The microbus study gives a second reason to retain direction, since outward and return journeys can involve different encounters [@messier2018; @baral2015].

## Assembling the recording equipment

The New Baneshwor study used fixed cameras to observe turning movements at one junction [@dhungana2023, secs. 3.2–3.4]. To follow the rider beyond a single junction, [RoadLog]{.roadlog-app} retained the trip identity and time for both the [spoken report]{.rider-attribution} and the movement readings. GPS supplied speed and position, and the microphone captured the [rider’s account]{.rider-attribution}. The [[appendix_b#Pilot check register|pilot check register]] records which aspects of this arrangement were checked.

The researcher used a 2020 Benelli TNT 150i motorcycle and the equipment listed below. The phone recorded one rider’s progress through traffic. Its motion sensors also recorded how the mounted device moved. An acceleration reading can change as the rider brakes, turns or passes over a surface irregularity. For that reason the application retained the motion streams as context and kept the [spoken cause]{.rider-attribution} separate.

| Item | Reported arrangement |
|---|---|
| Device | `DEVICE_01`, OnePlus 6T, Android 11 |
| Mount | Handlebar phone holder, portrait orientation, secured before departure |
| Microphone | `TX F112`, attached to the vest near the chest in the adopted field arrangement |
| Application | RoadLog, with offline Vosk recognition in the field design |
| Location | Position, provider, reported accuracy and recorded GPS speed |
| Motion | Acceleration, gyroscope and orientation for platform context |

![Motorcycle phone mount](../../../media/graphics/bike_front_showing_mobile_holder.jpg){width=3in}

*Figure 5.2. Motorcycle phone mount. Researcher supplied photograph of the mounting arrangement.*

![Microphone and connector](../../../media/others/export/mic_and_connector.jpg){width=2.5in}

*Figure 5.3. Microphone and connector. Researcher supplied photograph of the equipment used for spoken commands.*

### Spoken commands and offline recording

In the adopted voice workflow, the rider spoke a short `log [CAUSE]` command when attention permitted. Each intentional command expressed one [spoken cause]{.rider-attribution}, which was the rider’s final attribution for that report. When the phone accepted the command, it stored the corresponding code, the time of acceptance and the trip identifier.

The simulation supplied generated labels, not reference speech, human confidence or reasons for `UNKNOWN`. Vosk was not run to generate those labels. The Vosk model language and library version remain undocumented for the pilot configuration. Offline operation was intended to allow essential recording without dependence on mobile connectivity. Historical procedural checks and interface screenshots document particular capabilities, but do not establish general offline reliability or completeness of all records. Their procedures and limits are described in the pilot check register in Appendix B.

![Collection arrangement showing separate movement and spoken command records linked by trip identity and time](../../../media/graphics/methodology-collection-record-flow-v2.png){#fig-collection-record-flow}

*Figure 5.4. Movement and command records. [Movement]{.movement-record} and [command records]{.rider-attribution} share a trip and time reference, but command acceptance may follow the start of slowing. Source: AI assisted schematic prepared for this thesis.*

### Trip records and time alignment

Trip and session identifiers connected movement readings and command markers with direction and observation period. Context records provided fields for weather, wetness, diversions, stops and recording interruptions that the sensor streams could not fully describe. These fields supported interpretation and eligibility decisions but did not automatically create a slowdown cause. The analysis used the time the phone accepted a command for two separate checks. The nearest eligible GPS reading within five seconds located the report on the corridor. To link the report to a slowdown, the analysis looked for the start of a qualifying slowdown within three seconds of command acceptance, first looking before the command and then, if necessary, after it. A report could therefore have a known location even when no slowdown could be linked to it and no delay could be estimated. Appendix B gives the full timing rules.

The protocol required stopping or aborting when unsafe conditions arose, once safe to do so. Crashes, breakdowns and emergencies disrupting normal travel excluded the affected directional traversal under `INCIDENT_OR_BREAKDOWN`, while retaining its audit record. The reverse traversal was assessed independently. Ordinary weather, wetness, diversions and stops did not automatically trigger this exclusion. Controlled context values are retained in Appendix B.

## Implementation and Pilot Refinement

### Choosing what to record

The early prototype collected sensor data without live [voice attribution]{.rider-attribution}. Acceleration could reflect braking, turning, vibration, orientation, mounting or speed. Similar responses could therefore accompany different traffic situations without identifying which one the rider encountered. Independent acceleration based detection was retired, while motion streams were retained as platform context. The [rider's report]{.rider-attribution} supplied an attributed explanation that the [movement record]{.movement-record} alone could not provide.

### Marking an intentional report

During the pilot, the recogniser could pick up a cause word in ordinary speech. The researcher introduced the prefix `log` so the rider could mark a report intentionally. The pilot did not measure how often the prefix prevented a false activation. Known accidental activations were flagged separately. If the rider encountered several problems, each could be reported through a separate command. The order of the commands alone could not establish which interaction began first.

### Placing the microphone and phone

The reported microphone trials progressed from unsatisfactory earbud capture to a `TX F112` microphone inside the helmet, then to the microphone clipped to the vest near the chest. Helmet capture was reported as excessively sharp or loud and unclear. These experiences explained the adopted chest placement without establishing a measured improvement in recognition or safety. The phone separately moved from pocket carriage to a handlebar holder that maintained portrait orientation. This provided a defined mounting arrangement rather than evidence of improved sensor accuracy. Wind and road noise still affected speech capture, and the rider recalled delaying or omitting commands. The frequency of these difficulties was not measured. Figure 5.5 shows both equipment changes, although their relative timing was undocumented.

![Voice reporting progressed from earbud trials to a TX F112 inside the helmet and then on the vest. A separate row shows the phone moving from a pocket to a portrait handlebar mount. The relative timing was undocumented.](../../../media/graphics/pilot-equipment-development-tracks-v3.png){#fig-protocol-development-sequence}

*Figure 5.5. Changes to pilot equipment. The researcher reported trials of earbuds and a helmet microphone before adopting the vest microphone. The phone moved from pocket carriage to a portrait handlebar mount. The timing of that change relative to the microphone trials was undocumented. Source: AI assisted illustration based on the researcher’s account.*

## What did the instrument checks establish?

The retained pilot analysis recorded `log speed breaker` mapped to `ROUGH`, whereas the later intended code was `SPEED_BREAKER`. Successful storage and export did not establish that a command carried the intended mapping. The discrepancy does not show that the recogniser misheard the rider or that the [attributed cause]{.rider-attribution} was physically correct. The pilot record retains its original code. The generated archive used the final codebook directly and could not verify its implementation in [RoadLog]{.roadlog-app}. Other checks addressed different aspects of recording:

| Check | Evidence and scope |
|---|---|
| Background recording procedure | On three trips under normal connectivity, the researcher reported a locked screen, recording in the background and a successful export. This was a procedural account, not an independent demonstration of offline reliability or complete capture |
| GPS continuity | The reproduced audit found no gaps longer than five seconds between eligible GPS fixes in two retained traversals. This supported continuity within those records, not absolute positional accuracy or uniform quality across all ten trip records |
| Archive integrity | Files matched their recorded hashes. This established consistency with the checksum register, not whether every intended command had been recorded |
| Controlled audio failure | A deliberately induced audio processing failure appeared in the inventory, trip quality and audit records while other streams continued. This demonstrated handling of that failure path, not its frequency during ordinary travel |
| Preparation timeout | A separate controlled timeout left a recoverable trip and an exported audit record. This supported that particular recovery behaviour rather than every possible interruption |

[[appendix_b#Pilot check register|Appendix B]] gives the original identifiers, procedures and limits for each check. The Findings chapter interprets the archive integrity and GPS results.

## When was the working protocol consolidated?

The latest retained pilot trip was recorded on 27 September 2026. The researcher identified 3 October 2026 as the point when accumulated revisions were consolidated into the working protocol. Individual adoption dates and a contemporaneous versioned freeze record were not supplied. The reported consolidation date therefore did not establish that all pilot trips used the final arrangement or processing rules. The executable simulation established which rules were run, not when each field rule was first chosen. Nor did the reported consolidation retrospectively date the revised research hypotheses. The retained configuration discrepancy remained a specific unresolved issue rather than grounds to assume either full deployment of the final mappings or failure of every earlier check.

## Ethical Reflection During Development

The researcher discontinued event photographs because they could identify other road users and did not consistently show what prompted the rider to slow. A second decision concerned when to speak. The rider could delay or omit a command when traffic demanded attention. This gave riding priority, but it also meant that the encounters requiring the most attention could be missing from the reports. The study did not measure how often this happened.

## From pilot records to a separate simulation

The retained real pilot export contains ten trip records, including short tests as well as corridor journeys. They are not assumed to represent every pilot journey undertaken. Original identifiers and historical configurations remain in the audit trail, without retrospectively applying final command mappings to earlier records. Pilot records supported examination of recording behaviour and informed synthesis of the analytical demonstration dataset. The reproduced GPS audit is scoped to two retained traversals, as documented in Appendix B. An earlier exploratory description examined seven selected corridor passages using a different procedure. It is not the same check or evidence of uniform quality across all ten records. Pilot records are not pooled with the generated traversal roster.

### Construction of the synthetic dataset

The researcher describes the synthetic dataset as a synthesis informed by pilot GPS trips and corresponding data streams, together with corridor knowledge. The supplied generation provenance records use of clean pilot GPS and bounded successive differences in motion readings to inform movement and noise characteristics. It states that original sensor blocks were not reused. Generated GPS, motion and command records therefore form a constructed demonstration dataset, rather than additional field observations or copied pilot journeys. The retained route definition supplies the thesis distance and segmentation reference. The generation provenance also identifies annotated route and junction inputs used to place synthetic interactions. Researcher familiarity informed the scenarios, while generator rules controlled their locations, labels and movement profiles. Exact correspondence between individual generated events and specific researcher observations is not documented.

| Component | Basis and synthesis role |
|---|---|
| GPS and movement characteristics | Clean pilot GPS informed movement characteristics; route geometry and generator speed rules shaped the constructed trajectories |
| Motion streams | Pilot motion differences informed synthetic noise and response characteristics; original sensor blocks were not reused |
| Corridor interactions and cause labels | Researcher informed scenarios and route based allocation rules, not measured event frequencies |
| Time period variation | The generator assigned different speeds by period. Appendix B gives the factors |
| `UNKNOWN` labels | A seeded revision introduced labels, not a measured rate of rider uncertainty |

![Pilot recording characteristics, corridor geometry and scenario rules feeding synthesis of journey records for analytical demonstration](../../../media/graphics/methodology-pilot-to-synthetic-journeys-v2.png){#fig-pilot-to-synthetic-journeys}

*Figure 5.6. Design of the simulated journeys. Pilot recording characteristics, route inputs and scenario rules inform generated journeys for analytical demonstration. Source: AI assisted schematic prepared for this thesis.*

The provenance lists selected pilot identifiers that do not fully match the retained pilot export. Their exact correspondence remains unresolved, so it is not assumed that all synthesis inputs came from the ten retained records. Similarly, the generator's annotated geometry is not assumed to be identical to the thesis route reference without reconciliation. Correspondence between generated [movement]{.movement-record} and [command records]{.rider-attribution} was part of scenario construction, not independent evidence that a physical cause produced a particular sensor response. The simulation demonstrates whether records can be processed coherently and how outputs change under analytical choices. Agreement with the researcher's expectations cannot independently validate those same expectations.

### Synthetic traversal roster

The archive contains 32 paired sessions across 15 simulated dates, 23 October to 6 November 2026. Each session consists of an outward and return traversal, giving 64 traversals in total. Each directional traversal represents one endpoint to endpoint journey. The generated journeys represent motorcycle travel but are not a set of observations recorded by that vehicle. The roster assigns 11 morning, seven off peak and 14 evening sessions. Both legs share the session period, and the outward leg always precedes the return. Direction and leg order therefore coincide. The generator's period speed factors and route based event placement also constrain comparisons by time and place. Repeated synthetic traversals demonstrate the analysis structure but do not increase the amount of independently observed field evidence.

## Reading the linked records

For an eligible journey the first output is a list of intentional reports, each with its own label. A nearby usable position lets the analyst place the marker on the route. A further check asks whether a sustained change in movement began close enough in time to associate the two records. Suppose a slow stretch took 30 seconds and the expected time over the same distance at the reference speed was 20 seconds. The estimated extra time is ten seconds. If two reports link to that stretch, the extra time enters the total once. If neither can be linked, they can still describe what was reported. Appendix B gives the calculations and timing rules used for these decisions.

## Supervisor feedback and revision

Supervisor feedback informed the formatting of the thesis, the use of the keyword word cloud and the choice of graphics to explain the method and findings. The researcher revised the order of topics and moved material to the chapter where readers first need it. For example, Figure 3.1 accompanies the choice of functional segments in Methodology, while Integration explains how those segments were used to locate reports. The submitted version incorporates these revisions.
