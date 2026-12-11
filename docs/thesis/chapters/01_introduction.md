# Introduction

Urban traffic delays affect more than just the time needed to reach a destination. In Kathmandu, congestion has been associated with longer journeys and household fuel consumption [@bista2021]. But the length of a journey tells only part of the story. A rider may lose time in one long queue or through several shorter interruptions. Journeys with similar overall times can therefore involve very different experiences. Journey times and average speeds summarise the trip as a whole, but they do not show where the rider slowed down or how long each slowdown lasted [@mohanrao2012; @baral2015]. Figure 1.1 contrasts the view from a travelling smartphone with observation at one location.

![Illustrative traffic interruptions alongside smartphone movement records and the limited viewing area of a fixed camera](../../../media/graphics/illustrated-introduction-collection-limits.png){#fig-journeys-hide-interruptions width=100%}

*Figure 1.1. Smartphone and fixed camera views. The smartphone follows the rider. The fixed camera shows traffic in one viewing area. Source: AI assisted illustration prepared for this thesis.*

## Problem Context

Consider a microbus stopping to pick up passengers. A motorcyclist travelling behind it may have to slow. The stop gives someone access to transport and interrupts someone else’s journey. Data from the smartphone’s sensors can show where and when the rider slowed, but the same movement pattern could arise behind the microbus, at a red signal or behind a vehicle waiting to turn. From the sensor data alone, it is unclear which of these situations the rider encountered.

The location of a slowdown can also be misleading. A queue can extend well back from the junction where traffic is being held [@rouphailTrafficSignals, pp. 9-2–9-3; @lighthill1955, pp. 318–319]. A motorcycle may be able to pass through a gap that a larger vehicle cannot use [@asaithambi2016; @kanagaraj2015], so even riders approaching the same queue may begin to slow at different points. If slowdowns recur on one stretch of the corridor, their locations alone cannot establish whether riders repeatedly encountered the same obstruction or faced different interruptions there.

## Motivation

A commuter knows how long a journey took. A transport planner investigating that journey needs to know whether the same part of the road repeatedly interrupted progress and whether those interruptions took much time. Several brief waits and one long queue can give similar arrival times. A junction camera can show why vehicles waited within its view, while a phone can follow one rider between junctions. The [rider’s observations]{.rider-attribution}, together with the [movement data]{.movement-record} from the phone, can help a planner identify which interruptions warrant a closer look. Those observations can also document an interruption when the [movement data]{.movement-record} are too limited to estimate the delay.

## Economic Theories

**Congestion externalities.** Road space and the time available to use it are limited. In the economic account of congestion, someone entering a busy road considers the cost of their own trip, while some of the additional waiting falls on people already there [@lindsey2023, p. 22]. In the earlier microbus example, the stop allows a passenger to board, but it may also delay the rider behind the bus. A [rider’s report]{.rider-attribution} cannot tell a planner how much passengers gained from that stop or what would happen if it were moved.

**The opportunity cost of travel time.** Time spent travelling is time a person cannot use for another activity. An extra few minutes might mean leaving earlier for work or having less time to change buses. The value of those minutes depends on the traveller and the alternatives open to them [@lindsey2023, pp. 17, 22]. In Kathmandu, household research has also examined fuel use associated with congestion [@bista2021]. The thesis examines one aspect of that opportunity cost by estimating the extra time a slowdown adds to the rider’s journey when the [movement record]{.movement-record} supports a comparison.

## Role of Smartphone Sensing and Rider Reports

A planner investigating delays on the Bojepokhari to Shiva Chowk corridor may want to know where interruptions recur and how much time they take. A rider travelling behind a microbus can report that it stopped to pick up passengers, while the phone records how the motorcycle’s speed changed (Figure 1.2). Across repeated journeys, the [rider’s reports]{.rider-attribution} can show where particular encounters recur. Where the [movement record]{.movement-record} supports a comparison, [smartphone sensing]{.thesis-term} also allows the study to estimate the delay associated with a reported interruption.

![Illustrated relationship between motorcycle movement records and a driver's spoken cause command](../../../media/graphics/illustrated-01-movement-evidence-v3.png){#fig-movement-evidence-attribution}

*Figure 1.2. Movement and rider reports. The smartphone records movement alongside the rider's [spoken explanation]{.rider-attribution}. Source: AI assisted illustration prepared for this thesis.*

In 11 of the 32 simulated round trips, the leg that took longer had less total estimated delay associated with reported interruptions. Journey time covers the whole passage, while the episode measure adds estimated extra time only during slowdowns linked to reports.
