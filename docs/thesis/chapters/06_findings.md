# Findings

## Technical Findings (RQ1)

[**RQ1.** To what extent can smartphone sensing and structured rider attribution provide a practical method for collecting usable traffic slowdown records during motorcycle travel along the Bojepokhari to Shiva Chowk corridor, and what analysis of attributed causes, spatial recurrence and associated delay can those records support?]{color="#5DADE2"}

One rider could use the procedure to record both movement and reported causes during pilot travel. Neither of the two assessed traversals had a gap longer than five seconds between eligible GPS fixes. In the separate simulation, all 2,621 generated commands could be located, and 357 linked to 281 distinct slowdown episodes. Each episode contributed delay once, even when several markers linked to it. The records therefore supported three distinct analyses: counting [attributed labels]{.rider-attribution}, comparing where markers recurred and estimating associated delay where movement evidence supported it. Field recognition accuracy, completeness of rider reporting, rider workload and comparative collection efficiency [remained unmeasured]{.attention}.

### What did the pilot record?

The two pilot traversals checked had a typical interval of one second between usable GPS readings. The longest gaps were one second on one journey and four on the other. These readings were close enough together for the specified continuity check. They could still have placed the rider on the wrong side of a junction boundary. Checking position accuracy would require a position obtained independently. The audit also matched all 69 files to their recorded checksums. The archive held ten trip records, including short tests, alongside 70 event records and 37 audio index entries. These totals describe what survived in the archive.

Speech raises a separate accuracy question. The retained configuration mapped the command `log speed breaker` to `ROUGH`, although the later codebook assigns a speed breaker its own label. A file can therefore be complete and readable while carrying an unintended code. To find out whether the recogniser heard the words correctly, an assessor would need a trustworthy record of what was said as well as the output before mapping. The pilot did not establish a recognition accuracy rate. [[appendix_b#Pilot check register|Appendix B]] sets out the checks and the configurations to which they apply.

### What could the simulation locate and link?

The simulation supplied 32 journeys in each direction. All 2,621 generated reports could be placed on the route. Of those reports, 357 were recorded close enough to a qualifying change in movement to be linked under the timing rule. Some referred to the same stretch of slowing, leaving 281 distinct episodes. Figure 6.1 shows where the other reports went. Each of the 2,264 unlinked reports kept its label and location. Its associated delay remained unknown.

![Of 2,621 located commands in the simulation, 357 linked to 281 distinct episodes and 2,264 retained their labels and locations with delay unavailable.](../../../media/graphics/evaluation-linkage.png){#fig-evaluation-linkage}

*Figure 6.1. Linking reports to slowdown episodes. Across 64 simulated traversals, 357 of 2,621 command markers linked to 281 distinct episodes. Each episode contributed delay once. Sources: `commands.csv` and `episodes.csv`.*

The resulting linkage proportion was 13.6%. It answers “How many generated reports could be matched to a measurable episode?” The simulation contained no speech to recognise. In 208 cases an unlinked report actually fell *during* sustained slowing, but too far from its beginning to meet the association rule. That difference explains why a report inside a slow stretch could still lack a delay estimate. It does not tell us how late a real rider spoke.

Table 6.1 gives the two directions separately. The median, or middle value, describes a typical linked episode. The cumulative total adds positive excess time over all linked episodes. Neither measure covers parts of the journey outside those episodes.

| Measure in the simulation | Towards Shiva Chowk | Towards Bojepokhari |
|---|---:|---:|
| Generated reports | 1,313 | 1,308 |
| Reports linked to a movement episode | 184 | 173 |
| Distinct linked episodes | 147 | 134 |
| Median extra time per linked episode | 16.5 seconds | 15.5 seconds |
| Total positive extra time across linked episodes | 48.8 minutes | 47.7 minutes |

*Sources: simulated command records and episode summaries. The detailed directional results are in [[appendix_b#Directional episode results|Appendix B]].*

### What do the labels and repeat visits show?

A vehicle turning ahead, a slow vehicle ahead and merging were the three most frequent labels in the simulation. Together they made up 1,252 of the 2,621 reports. The generator placed the encounters and added 40 intentional `UNKNOWN` labels through a seeded revision. The resulting frequencies describe the scenarios supplied to the analysis. An investigation of what real riders encountered most often would need field observations made independently of those scenarios.

At Gothatar Pahelo Pul, every one of the 32 simulated outward passages contained a queue report. In the other direction, 11 of 32 passages had any report. None of the 43 reports in that zone linked to a movement episode. The data could therefore show that a label recurred on the outward journey without assigning even one second of delay to those particular reports. An episode linked to a report elsewhere could still extend into the zone. Figure 6.2 compares passages across the corridor.

![Directional marker recurrence across eleven functional segments. I5 at Gothatar Pahelo Pul has markers on 32 of 32 outward passages and 11 of 32 return passages.](../../../media/graphics/simulation-marker-recurrence.png){#fig-simulation-recurrence}

*Figure 6.2. Report recurrence by segment. Simulated passages with at least one marker out of eligible passages, by functional segment and direction. Source: `marker_persistence.csv`, all periods.*

The counting area also affected the apparent pattern. Using the whole 69 m junction zone gave 32 outward passages with a report. Counting only the 50 m cell from 6,100 to 6,150 m gave 21. The reports stayed in the same places. The smaller area left some of them outside the count. The Oakland case offers a related lesson about sampling. Several readings during one pass add information about that visit, while a further pass adds an occasion on which the location was observed [@messier2018, pp. 12564–12565].

### Where did linked slowdowns account for the most delay?

The road between Jadibuti and Pepsicola (S2) accounted for the most estimated delay in both simulated directions. Across 32 passages in each direction, linked slowdowns on this road added 16.5 minutes towards Shiva Chowk and 16.2 minutes towards Bojepokhari. Reports recurred on all 32 passages in each direction, as they did on several other roads. The total time lost distinguished S2 from those roads even where report recurrence was identical (Figure 6.3). These totals describe time accumulated across segments of different lengths in the simulation.

The distinction is especially clear at Gothatar Pahelo Pul (I5). None of the reports made in the junction zone linked to an episode, yet part of one outward episode extended into the zone and accounted for about 27 seconds of estimated delay there. No linked episode extended into I5 on the return journeys. This leaves the delay associated with the unlinked reports unknown. The calculation uses the time and distance travelled inside each segment during a linked slowdown. Appendix B explains how a GPS interval crossing a boundary was split.

![Paired panels show report recurrence and estimated delay by segment in each simulated direction. S2 ranks highest for total delay in both directions, although several segments have reports on every passage.](../../../media/graphics/evaluation-segment-delay.png){#fig-segment-delay width=15cm}

*Figure 6.3. Recurrence and estimated delay. Passages with at least one report out of 32 eligible passages per direction, alongside cumulative estimated delay in linked slowdowns by functional segment. Totals use the portions of episodes inside each segment. Sources: `marker_persistence.csv` and `segment_delay.csv`.*

### Time lost while the motorcycle was moving

In both simulated directions, more than half of the linked episodes had no recorded stopped time in the part of the episode that could be assessed. Those episodes accounted for 42.7% of the estimated positive delay towards Shiva Chowk and 46.5% towards Bojepokhari. The reason is straightforward. Covering a distance slowly takes extra time even when the motorcycle keeps moving. Counting only time at a standstill would miss it [@teply1989, pp. 24–25]. Figure 6.4 shows the shares for the two directions.

![Panel A shows the directional distributions of signed excess delay. Panel B shows that linked episodes with zero recorded stopped time account for 42.7% of total positive delay outward and 46.5% on return.](../../../media/graphics/evaluation-delay.png){#fig-evaluation-delay}

*Figure 6.4. Estimated delay and stopped time. Signed excess delay in the simulation and the shares of episodes and total positive delay with zero recorded stopped time. Each direction uses its own denominators. The distributions and shares use supported portions of distinct linked episodes, including those with incomplete recovery. Sources: `episodes.csv` and `exploratory/stopped_time_delay.csv`.*

Frequency also gave a different ranking from accumulated time. Towards Shiva Chowk, a vehicle turning ahead was recorded 254 times and a queue 168 times. Yet episodes carrying only the queue label accounted for about 814 seconds of excess time, compared with 237 seconds for episodes carrying only the label for a vehicle turning ahead. A report contributes one count regardless of how long slowing lasts. A longer episode contributes more seconds. Where several different labels shared an episode, the analysis counted its time once and kept it separate from the totals for single labels. These numbers describe a consequence of the generated scenario and counting rules. They cannot assign responsibility for delay on the road.

### Why could a longer journey have less recorded delay?

In 11 of the 32 paired simulated sessions, the longer leg had the smaller sum of linked episode delay. One longer leg contained 38 reports and no linked episode. There was nothing to add to its episode total, although the reported encounters remained in the record. Even when the comparison was restricted to pairs with linked episodes in both directions, the reversal appeared in 10 of 31 pairs. Journey time includes everything between the endpoints. Episode delay includes only extra time in the supported windows. The microbus case found a reversal between period percentiles for different measures. Here the comparison concerns the two legs of the same simulated session [@baral2015, p. 43, tables 1–2].

![Paired directional journey and episode comparisons](../../../media/graphics/evaluation-pairs.png){#fig-evaluation-pairs}

*Figure 6.5. Paired journey time and delay. Paired simulated sessions by which leg took longer and which had the greater sum of linked episode delay. Source: `exploratory/paired_sessions.csv`.*

The median off peak journey took about 25 minutes in each direction, compared with about 28 to 29 minutes in the morning and evening. The generator assigned different speeds to the periods and always placed the outward journey first. Those choices help explain why the generated times differ. The paired design cannot disentangle direction from leg order, and these times do not establish a peak hour effect on the actual corridor.

### How much do the results depend on the rules?

A stricter definition of slowing gave 188 linked episodes and a looser one gave 417, compared with 281 in the main analysis. Changing what qualified as the beginning of slowing could bring a report into the matching window or move it out. The looser rule therefore lost some existing links even as it added more. This matters if the outputs are used to choose a place for observation. The ranking or total may depend on a timing decision. [[appendix_b#Sensitivity results|Appendix B]] gives the settings and full directional comparison so that the reader can reproduce it.

### Assessment of H1

**H1 received qualified support.** One rider collected [movement]{.movement-record} and [command records]{.rider-attribution} during the pilot. Both audited traversals passed the GPS continuity check. Recognition accuracy, reporting completeness and comparative collection efficiency remained unmeasured.

The simulated journeys showed how the records could support cause counts, comparisons of recurrence and delay estimates for linked slowdowns. The stricter, primary and looser rules produced 188, 281 and 417 distinct linked episodes respectively on the same journeys. The choice of slowdown rule affects how many episodes enter the delay analysis. The generated traversals also underwent the historical spatial coverage check documented in Appendix B. The proposed resampling test was not run.

## Ethical Findings (RQ2)

[**RQ2.** What ethical implications and risks arise from this collection method for the researcher rider, observed road users and other affected groups, how were these addressed, and what evidence supports the implementation of the specified safeguards?]{color="#C00000"}

The researcher gave riding priority by preparing the equipment before setting off and delaying a spoken report when traffic demanded attention. Privacy concerns also changed the method. The researcher discontinued event photographs and restricted access to saved pilot audio. During analysis, the main ethical question was what a reader could reasonably conclude about other people from one motorcyclist’s report. The available evidence differed by safeguard. The treatment of reports can be checked in the analysis, while the account of conduct during rides comes principally from the rider.

Figure 6.6 summarises the safeguards and shows why the place where the rider spoke can matter when interpreting a report.

![The rider set up the phone while parked and recalled waiting to speak. Workload was unmeasured. Event photography stopped and access to saved pilot audio was restricted. A hypothetical street shows estimated slowdown onset before a command was accepted near a shop. Evidence for some safeguards came from the rider’s account, and H2 was not established.](../../../media/graphics/findings-rq2-safeguards-v2.png){#fig-rq2-safeguards width=15cm}

*Figure 6.6. Ethical safeguards. Ethical safeguards used in the pilot and in reporting. The bus and shop illustrate a hypothetical example of a report made after the encounter.*

### Could the rider give riding priority, and what might the records miss?

The researcher completed the equipment setup while parked before starting the pilot rides. The rider recalled occasions when it felt unsafe to speak immediately and waited a few seconds before reporting the cause. The protocol also allowed the rider to omit a report. This discretion mattered both to the rider and to the people whose movements required the rider’s attention. Speaking can place demands on attention even when both hands are free [@strayer2016, Results; Discussion]. The pilot did not independently measure workload or check screen interaction throughout each ride.

At a demanding junction, the rider may have had fewer opportunities to speak than on a quiet approach. A passage with no retained command therefore tells the reader little about how easy it was to ride. The record alone cannot distinguish a passage without a reportable encounter, a decision to stay silent or a command the phone failed to capture.

### What did the GPS record reveal about the researcher rider?

The researcher confirmed that Softwarica College approved the study protocol. A written determination for the protocol was unavailable in the thesis records. The GPS records located the study motorcycle at particular times during the research journeys. One pilot recording began about three minutes before the corridor passage selected for analysis. Within the selected passage, GPS positions and timestamps allowed reports to be placed along the route. The records describe the researcher’s movements during study rides and provide no basis for reconstructing ordinary travel habits.

### What information about people nearby could be retained or disclosed?

The researcher stopped taking event photographs because an image could identify a pedestrian or another rider while revealing little about why the motorcycle slowed. In the adopted arrangement, the TX F112 microphone was clipped to the rider’s vest at chest level. Vosk processed microphone input to recognise spoken commands. Recognition itself did not require a saved recording, although some pilot tests separately retained audio. A saved clip used to check the rider’s words could also contain someone else’s speech [@cychosz2020, secs. 3.2, 4.1–4.6]. The pilot did not test how clearly a person away from the motorcycle could be heard.

Access to saved pilot audio was restricted. The thesis includes a historical screenshot of the trip map in [Figure B.1](#fig-app-map) and withholds raw pilot audio, transcripts and trip coordinate records. The governance record specifies deletion of retained raw data four months after thesis completion. Completed deletion remains unverified.

### Could a delayed report associate an encounter with the wrong place?

Consider a rider who slows behind a bus, waits until traffic clears and speaks while passing a shop. The marker could accurately locate the motorcycle beside the shop even though the shop had no involvement. The analysis distinguished the motorcycle’s position when the phone accepted the command from the estimated point where slowing began. The study did not collect a separate, verified position for the physical source of each encounter.

Recurring markers can help a researcher choose an approach for closer observation. Assigning responsibility to a nearby business or operator would require evidence of what happened there, even if every marker were accurately placed.

### Whose judgement does a cause label preserve?

Suppose a bus stops to board passengers, a vehicle merges around it and the rider slows. The rider may report `MERGING` because that was the immediate interaction they experienced. Keeping one primary label per command makes reports comparable, but leaves some circumstances outside the record. Riding style, mood or time pressure could influence what the rider notices. The study did not measure those influences or obtain an independent account of each encounter.

The codebook allowed the rider to report `UNKNOWN` when a physical explanation was uncertain. Where a specific label was used, it remained the rider’s attribution. A movement trace could support an estimate of when slowing began or how long it lasted. It could not independently establish which person or activity caused it.

### Could a coding error send a maintenance team looking for the wrong problem?

The retained pilot configuration mapped `log speed breaker` to `ROUGH`. The revised codebook distinguishes a raised speed breaker from a visible surface defect. A maintenance team reading a count of `ROUGH` reports might therefore look for damaged pavement when the intended command referred to a traffic calming feature.

The thesis preserves the historical mapping and discloses the discrepancy in the [[appendix_b#Pilot check register|pilot check register]]. The mapping alone cannot establish whether the recogniser misheard the rider, and vibration alone cannot establish that the road surface was damaged. A misdirected inspection is a possible consequence of relying on the stored label. The pilot documented the mapping discrepancy itself.

### Whose time does the study count as delay?

The delay estimate describes extra time spent travelling on the study motorcycle. That time has an opportunity cost for the rider because it could have been spent on another activity [@lindsey2023, pp. 17, 22]. During the same interval, a passenger may be boarding a bus or a pedestrian may be crossing at a signal. Their access, waiting time and safety were outside the measurement. A `BUS` report describes a type of encounter and identifies no individual operator. A `SIGNAL` report can arise while a signal is working exactly as intended.

Moving a bus stop might save a motorcyclist time while making the service harder for passengers to reach. Assessing that change would also require evidence about passenger access and the safety of people walking to and from the stop.

### Could the simulation change which place a planner considers a priority?

The pilot records and the researcher’s riding experience informed the simulated journeys. The generator determined where encounters occurred, and the analysis rules affected which reports appeared in each summary. At Gothatar Pahelo Pul, all 32 simulated outward passages had a report within the full junction zone. Counting the same reports within a smaller 50 m cell gave 21 of those 32 passages. The report locations stayed fixed. Changing the area being counted changed how persistent the pattern appeared.

The simulation demonstrates how recurrence and delay can be analysed. Its results reflect both the scenarios the researcher chose and the rules used to summarise them. Establishing that a real junction warrants priority requires observations independent of the scenarios used to generate the figures.

### Would another rider feel equally free to stay silent?

In the pilot, the researcher was also the rider and could decide when to delay a command. A rider recruited for a future study might feel pressure to speak during a difficult manoeuvre if they believed their work would be judged by the number of reports. The pilot establishes that the researcher used the option to wait. How another rider would respond to that expectation remains unknown.

A future evaluation would need to make clear that skipping a report is an acceptable safety decision and assess workload after the rider has stopped. Report totals alone cannot measure how carefully or responsibly a person rode.

### Assessment of H2

**H2 was not established.** The hypothesis required documented evidence that each applicable safeguard had been implemented. The thesis withholds raw pilot material, discloses the historical coding discrepancy, retains uncertain labels and leaves delay unknown for unlinked reports. The evidence for preparing equipment while parked and delaying speech came principally from the researcher’s account. The available records supported individual safeguards but could not establish implementation of each safeguard across rides and data handling. Rider workload remained unmeasured, leaving the demands of reporting while riding uncertain.

## Data limitations and interpretation of the findings

Figure 6.7 shows how the pilot coverage, the simulated scenarios and the timing rule shape what the results can tell us.

![One researcher rode one corridor and could wait or skip a report. Scenario rules produced a queue at Gothatar Pahelo Pul on all 32 simulated outward passages. A speed curve shows a report during sustained slowing after the onset window. Its label and location are retained and its associated delay remains unknown.](../../../media/graphics/findings-data-limitations-v2.png){#fig-findings-data-limitations width=15cm}

*Figure 6.7. Limits of the study data. Limits on the interpretation of the pilot and simulated records. The speed curve on the right illustrates the matching rule using a hypothetical example.*

### How representative were the retained pilot records?

One researcher rode a corridor chosen for its accessibility and variety of traffic settings. The ten retained trip records included short equipment tests as well as corridor journeys. The microphone placement and command procedure changed during development, so the opportunities to capture a report also varied. A demanding encounter could go unreported while the rider concentrated on traffic. The pilot had no independent count of encounters against which to measure omissions. Pooling its labels to estimate how often riders encounter each cause would therefore give a misleading impression of the coverage.

The GPS audit established that usable readings arrived frequently on the two traversals assessed. A reading near a segment boundary could still place a report on the wrong side of it. Checking that would require an independent position measurement. A similar distinction applies to speech. A reference recording could help check what the rider said, while verifying the rider’s interpretation of the encounter would require independent contextual evidence.

### How did the simulation design shape the recurring patterns?

Pilot recording characteristics and the researcher’s experience informed the 64 simulated traversals. The generator assigned encounters to particular parts of the route. At Gothatar Pahelo Pul, all 32 outward queue reports came from the scenario rule for that segment. Their recurrence shows how consistently the analysis recovered that feature of the scenario. The frequency of queues on actual outward journeys remains unknown.

The generator also assigned different speeds to morning, off peak and evening journeys. Both legs of each session used the same period, and the outward leg always came first. These choices help explain differences in the simulated journey times. The paired results cannot separate the influence of direction from leg order or independently establish the size of a peak period effect on the corridor.

### Why did only some simulated reports link to a measurable slowdown?

A usable GPS position could locate a report even when the speed readings gave insufficient evidence for an associated delay. A link required sustained slowing with an onset within three seconds of command acceptance. Of 2,621 generated reports, 357 linked to 281 distinct episodes. Each episode contributed its delay once. Of the 2,264 unlinked reports, 208 fell inside a qualifying slowdown but outside the window around its onset. Their timing explains why those particular reports remained in the counts with their delay unknown.

The same journeys yielded 188 distinct linked episodes under the stricter slowdown thresholds and 417 under the looser thresholds. Changing a threshold could shift the estimated onset and bring a command into the matching window or move it out. The comparison measures how much the result depends on the chosen rules. Judging which rule best captures interruptions during real rides would require independent observations.

### Why could reports recur on every passage while estimated delay differed greatly?

On all 32 simulated outward passages, both the Jadibuti to Pepsicola road link (S2) and the Gothatar Pahelo Pul junction zone (I5) contained at least one report. Yet portions of 57 linked episodes fell within S2 and accumulated about 16.5 minutes of estimated delay there. Only one linked episode extended into I5, from a report recorded elsewhere. Its portion within I5 took 36.46 seconds to travel, compared with 9.92 seconds at the reference speed, giving 26.54 seconds of estimated delay. The queue reports recorded inside I5 remained unlinked.

Recurrence gives a passage the same weight whether it contains one report or several. Segment delay adds the difference between observed and expected travel time for each portion of a linked episode within the segment, including time spent stopped. These totals also cover segments of different lengths. They show where time accumulated in the simulated journeys. Establishing which part of the real corridor experiences the greatest delay per kilometre would require comparable field observations and a calculation that accounts for segment length.
