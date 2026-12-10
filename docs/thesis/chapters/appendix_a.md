---
type: appendix
status: working
tags:
  - thesis
  - appendix
  - corridor
  - route-definition
---

# Appendix A: Corridor Route Definition Dataset and Generation Procedure

## Purpose and scope

This appendix records the endpoints and boundaries of the 7,512 m Bojepokhari to Shiva Chowk/Green Bridge route used to assign reports to functional segments. The complete study route is in [trip_coords.json](../../../trip_coords.json). The [supplementary corridor documentation](../../supplementary/corridor.md) in `docs/supplementary/corridor.md` contains the generation procedure, JSON structure, provisional profiles and corridor atlas.

## Corridor endpoints and route summary

The retained analysis input is `trip_coords.json` (SHA-256: `b6171fe73d4de9071001f5af039c0036d7e088c3239e82d9a20c6298d099efd3`). This digest identifies the retained file, not the date of route generation or boundary selection.

| Item | Value |
|---|---|
| Start point | Point A, Bojepokhari |
| Start coordinate | 27.66563209386559, 85.34845411777498 |
| End point | Point B, Shiva Chowk/Green Bridge |
| End coordinate | 27.717941234109645, 85.38176983594896 |
| Route distance | 7,512 m (7.512 km) |
| Stored route vertices | 315 |
| Stored boundary points | INT001-INT010 |
| Functional segments | 11: six road links and five junction influence zones |
| Distance convention | [Route polyline chainage]{.niche-term} from Point A |

The route uses the confirmed study names Bojepokhari, Jadibuti, Pepsicola, Khahare Chowk, Mahantar, Gothatar Pahelo Pul, and Shiva Chowk/Green Bridge. The dataset codes remain `MT`, `GPP` and `SCGB` for Mahantar, Gothatar Pahelo Pul, and Shiva Chowk/Green Bridge respectively.

## Boundary points

The ten stored boundary points are paired to delimit five spatial junction influence zones. They are route boundaries selected for the study and should not be interpreted as ten separate physical intersections.

| Boundary | Chainage from Point A | Latitude | Longitude | Function |
|---|---:|---:|---:|---|
| INT001 | 1,236 m | 27.6750293222 | 85.3528019008 | Start of I1 Jadibuti zone |
| INT002 | 1,303 m | 27.6756328051 | 85.3527589729 | End of I1 Jadibuti zone |
| INT003 | 2,978 m | 27.6889382267 | 85.3602303706 | Start of I2 Pepsicola zone |
| INT004 | 3,105 m | 27.6898676822 | 85.3608629794 | End of I2 Pepsicola zone |
| INT005 | 4,119 m | 27.6964709076 | 85.3661395203 | Start of I3 Khahare Chowk zone |
| INT006 | 4,289 m | 27.6969882513 | 85.3672915595 | End of I3 Khahare Chowk zone |
| INT007 | 5,371 m | 27.7056159654 | 85.3705931154 | Start of I4 Mahantar zone |
| INT008 | 5,463 m | 27.7063379629 | 85.3708590651 | End of I4 Mahantar zone |
| INT009 | 6,092 m | 27.7113140501 | 85.3729006164 | Start of I5 Gothatar Pahelo Pul zone |
| INT010 | 6,161 m | 27.7118214704 | 85.3731048669 | End of I5 Gothatar Pahelo Pul zone |

## Functional segment register

Length derived from chainage is the [canonical analytical length]{.niche-term}. It is used because ==the stored segment length values sum to 7,513 m, one metre more than the 7,512 m route distance after rounding==. Analytical segment length is end chainage minus start chainage. Chainage is measured from Point A in both directions. Each unit includes its start and excludes its end, except that the final unit includes the 7,512 m endpoint. For example, 6,092 m belongs to I5 (stored ID `S010`), while 6,161 m belongs to S6. The 50 m and 100 m grids regroup markers for sensitivity checks without replacing the primary functional boundaries. Direction specific observations are stored separately.

| Segment ID | Dataset label | Study unit | Start chainage | End chainage | Stored length | Canonical length | Study location |
|---|---|---|---:|---:|---:|---:|---|
| S001 | S1 BP_JB | Road link | 0 m | 1,236 m | 1,236 m | 1,236 m | Bojepokhari to Jadibuti |
| S002 | I1 JB | Junction influence | 1,236 m | 1,303 m | 67 m | 67 m | Jadibuti |
| S003 | S2 JB_PP | Road link | 1,303 m | 2,978 m | 1,675 m | 1,675 m | Jadibuti to Pepsicola |
| S004 | I2 PP | Junction influence | 2,978 m | 3,105 m | 127 m | 127 m | Pepsicola |
| S005 | S3 PP_KHC | Road link | 3,105 m | 4,119 m | 1,014 m | 1,014 m | Pepsicola to Khahare Chowk |
| S006 | I3 KHC | Junction influence | 4,119 m | 4,289 m | 170 m | 170 m | Khahare Chowk |
| S007 | S4 KHC_MT | Road link | 4,289 m | 5,371 m | 1,083 m | **1,082 m** | Khahare Chowk to Mahantar |
| S008 | I4 MT | Junction influence | 5,371 m | 5,463 m | 91 m | **92 m** | Mahantar |
| S009 | S5 MT_GPP | Road link | 5,463 m | 6,092 m | 629 m | 629 m | Mahantar to Gothatar Pahelo Pul |
| S010 | I5 GPP | Junction influence | 6,092 m | 6,161 m | 69 m | 69 m | Gothatar Pahelo Pul |
| S011 | S6 GPP_SCGB | Road link | 6,161 m | 7,512 m | 1,352 m | **1,351 m** | Gothatar Pahelo Pul to Shiva Chowk/Green Bridge |

## Route reproducibility

The route preparation utility used Leaflet, OpenStreetMap and OSRM [@leaflet; @openstreetmap; @projectosrm]. Its 60 m click tolerance governed boundary selection. The separate 50 m route projection tolerance governed analysis of GPS fixes. Use the retained JSON and segment register to reproduce the study geometry. The route generation and boundary selection dates are undocumented. The [supplementary corridor documentation](../../supplementary/corridor.md) identifies the archived utility and explains which contextual profiles require field verification.

## Segment diagram

![Functional corridor segmentation](../../../media/graphics/functional-corridor-segmentation.png){#fig-functional-corridor-segmentation}

*Figure A.1. Segment boundaries and chainage. Functional segments and boundary chainages, arranged schematically and not to scale. Chainage increases from Bojepokhari (0 m) to Shiva Chowk/Green Bridge (7,512 m). Source: `trip_coords.json`.*
