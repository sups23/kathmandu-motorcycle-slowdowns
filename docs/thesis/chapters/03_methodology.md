# Research Methodology and Ethics

## Research approach

This study combined a field pilot, iterative development of a collection procedure and a desk based analysis of simulated journeys. The pilot let the researcher judge when a rider could reasonably speak and whether a usable record survived the ride. Iteration allowed a difficulty encountered on one ride to inform the next trial. A separate simulation allowed the analysis to be examined across repeated journeys on the same route. All 64 journeys used to compare patterns of reports and delay were generated.

## Choice of corridor and units of comparison

The researcher chose the Bojepokhari to Shiva Chowk corridor for its accessibility for repeated rides and the variety of traffic settings along the route. During reconnaissance, the researcher observed narrow local roads, sections with two lanes in total, a signalised highway junction at Jadibuti and market areas around Pepsicola, Khahare Chowk and Mahantar Chowk. The road climbs and descends between Khahare Chowk and Gothatar Pahelo Pul, then follows a riverside section towards Shiva Chowk. Repeated rides made it possible to compare reports from successive visits to the same places. The scope of that comparison is this corridor.

A rider approaching an intersection may reach the back of a queue well before reaching the junction itself [@rouphailTrafficSignals, pp. 9-2–9-3]. A grid drawn at fixed distances can divide that approach in two. At Khahare Chowk, for example, a 100 m grid places the two illustrative reports from the junction zone in different cells. Each cell also covers part of a connecting road, so its total combines reports from the junction area with any reports from that stretch of road (Figure 3.1).

![Two views of the same illustrated road and report pins. Both pins fall in one functional junction zone. The 4,200 m grid boundary separates them, and each grid cell contains shaded junction road and grey adjoining road.](../../../media/graphics/methodology-khahare-segmentation-road-v2.png){#fig-khahare-segmentation-comparison}

*Figure 3.1. Junction zones and fixed grids. Functional segmentation keeps illustrative reports A and B within the same 170 m Khahare junction zone. The 100 m grid separates the reports at 4,200 m and includes part of an adjoining road link in each cell. The AI assisted road drawing and report positions are schematic. Junction zone boundaries follow the thesis route reference [@route_definition].*

The study therefore used eleven [functional segments]{.thesis-term}. Five cover the approaches and departures at major junctions, and six cover the roads between them [@route_definition]. This groups reports by the kind of place where they were made while leaving the cause of each slowdown open. The researcher fixed the boundaries before the pilot so that the locations of later reports could not influence their placement. The segments vary in length, so raw counts alone cannot show where interruptions were more common. Equal distance grids provided a check on how the choice of boundaries affected the result.

One passage in one direction was the unit for comparing visits. On the return journey the rider enters a junction from a different approach and can encounter different movements. Analysing each direction separately preserves that difference. Several reports during one passage add detail about that visit. They count as one visit when asking how often a place had a report.

## Development of the cause codebook

Before the study, the researcher drew on everyday riding experience to propose ten broad labels for interruptions, including `UNKNOWN` when the cause was unclear.

> [!note] Original ten labels
> `SIGNAL` · `QUEUE` · `BUS` · `PED` · `ROUGH` · `CONSTRUCTION` · `FRICTION` · `TURNING` · `MARKET` · `UNKNOWN`

During pilot review, the researcher approved eight additional labels to distinguish encounters that the original codebook grouped together.

> [!note] Eight labels added during pilot review
> `SLOW_LEAD_VEHICLE` · `MERGING` · `LEAD_TURN` · `CROSSING_TURN` · `PARKED_BIKE` · `PARKED_CAR` · `DELIVERY_STOP` · `SPEED_BREAKER`

Following one slow vehicle and reaching the back of a queue can produce similar speed traces. The revised codebook allowed the simulation to count these encounters separately. The availability of the eight additions on the phone during pilot rides remains unverified. Figure 3.2 illustrates selected distinctions, and Appendix B gives the full codebook.

![Illustrated examples comparing a queue with one slow vehicle ahead, vehicle manoeuvres, roadside obstructions, a speed breaker and a surface defect.](../../../media/graphics/methodology-cause-vignettes-v4.png){#fig-selected-cause-vignettes width=100%}

*Figure 3.2. Examples from the cause codebook. Examples of encounters the rider could distinguish in a spoken report. Solid blue arrows show the rider’s movement and dashed orange arrows show another vehicle’s movement. The scenes are AI assisted illustrations of hypothetical encounters.*

## How was the literature reviewed?

The review began with sources in the project bibliography. It asked what movement data could reveal about a slowdown, what someone present could report about the encounter and how the reliability of each record could be assessed. The sources covered motorcycle movement, travel time, smartphone measurements and reporting an event as it happens. Research on distraction, location privacy and incidental speech informed the review of ethical risks. An economics review explained how one traveller’s use of road space can add to the time others spend travelling [@lindsey2023, p. 22].

To judge whether methods from other settings could be used on this corridor, the researcher compared vehicles, locations and measurement checks. In the New Baneshwor study, the review distinguished observed traffic counts from modelled delay estimates. For the Kathmandu microbus study, it checked the routes, directions, periods and units in the original tables. The Oakland study informed how readings from a single passage could be grouped into one visit [@dhungana2023; @baral2015; @messier2018]. The researcher checked reported percentages against the original tables or figures to identify the comparison group.

The review was selective. A complete database search log and screening count were unavailable, so the extent of its coverage could not be verified.

## Collection and analysis

The rider experienced the slowdown directly and could report what they thought had caused it at the time. This made collection feasible without a passenger on every trip. It also made the evidence depend on when the rider felt able to speak. How often a separate observer would have agreed with the rider remains unknown.

The rider’s intended [spoken cause]{.rider-attribution} was the final attribution for each intentional report. Each report carried one primary label, including `UNKNOWN` when the cause was unclear. Known accidental activations were flagged separately. A slowdown visible only in the GPS record carried no rider attribution. Where a usable GPS reading was available near the time of command acceptance, it located the report on the corridor.

The analysis counted eligible reports by cause. A report could link to a qualifying slowdown onset within three seconds of command acceptance, with a preceding onset preferred. A report could arrive during sustained slowing and still miss the onset window. An unlinked report kept its label and any usable location, and its associated delay remained unknown.

For each linked slowdown, the analysis compared actual travel time with the time expected at the reference speed. This speed was the median of the fastest 20% of eligible GPS speed observations for the same segment and direction. Each linked slowdown contributed delay once, even when several reports referred to it. When a slowdown crossed a segment boundary, the analysis allocated extra time to the portions in each segment. Appendix B gives the full processing rules and worked examples.

> [!note] Counting reports and estimating delay
> Eligible reports contribute to cause counts. Each linked slowdown contributes to estimated delay once. An unlinked report has unknown delay.

## Quality and interpretation

The pilot checks compared file checksums with the archive register and measured intervals between usable GPS readings. Checking position accuracy would require independent location measurements. Checking speech recognition would require a reference for the words the rider spoke.

The simulation tested how alternative slowdown thresholds, reference speeds and spatial boundaries affected the results. Appendix B gives the settings and formulae.

## Ethical methodology

The study was designed to minimise foreseeable harm to the researcher riding alone, as well as to pedestrians, other riders and anyone else whose activities might be described. Riding took priority over collecting a report. Equipment was to be prepared while parked, and the rider could delay or omit speech whenever a situation demanded attention. A safe stop was required before touching the phone. Speaking still takes attention, even when both hands remain available for riding [@strayer2016].

> [!important] Riding takes priority
> Prepare the equipment while parked. Delay or omit a report whenever riding requires full attention. Stop safely before touching the phone.

The researcher confirmed that Softwarica College approved the study protocol, including smartphone GPS collection. GPS was recorded for study rides. For the pilot corridor checks, the researcher selected the portions of the assessed journeys between the Bojepokhari and Shiva Chowk endpoints. The study discontinued event photographs because they could identify pedestrians and other road users.

Attribution also carries a risk after collection. Describing a bus in a [rider’s report]{.rider-attribution} can direct attention to an encounter worth observing. Treating that report as proof of an operator’s fault could unfairly affect a person or business. The ethical assessment therefore asked what a safeguard was intended to prevent, what evidence could show it had been applied and what remained uncertain. The assessment checked whether the thesis preserved uncertainty in the rider’s reports and distinguished the rider’s explanation from a verified cause. Assessing whether safety procedures were followed during a ride required evidence of the rider’s actions.
