# Supplementary corridor documentation

[Appendix A](../thesis/chapters/appendix_a.md) records the segment boundaries and analytical chainages. The fixed study route is available as [trip_coords.json](../../trip_coords.json). The [provisional profiles](#supporting-context-profiles-not-route-data) below describe the available corridor context and its limits.

## Generation procedure

The current route artefact and screenshots were supplied by the researcher. The earlier route preparation procedure used a small browser utility developed by the author for route preparation and geographical visualisation only. ==it was not the Android data collection application and did not collect the thesis sensor or voice records.== The current file and screenshots are treated as the fixed route inputs for the present study. The documented workflow of the route preparation utility was:

1. A Leaflet map was displayed with an OpenStreetMap basemap [@openstreetmap; @leaflet].
2. The researcher selected Point A and Point B on the map.
3. Optional route shaping waypoints were added where the intended corridor needed to be represented explicitly.
4. The utility submitted the ordered points to the [OSRM]{.niche-term} driving route service [@projectosrm] and received a route polyline.
5. Normal map clicks after route generation were treated as intersection or segment boundary selections. Each selected point was snapped to the nearest route position, subject to the tool's [60 m click tolerance rule]{.niche-term}.
6. Boundary points were sorted along the route and assigned sequential identifiers from `INT001` to `INT010`.
7. Consecutive boundaries were sliced from the route polyline. The utility calculated each slice length from its route coordinates and exported the corridor, route, boundary and segment records.
8. The complete route and individual segment map views were used to prepare the route screenshots included in the manuscript. The current researcher supplied screenshots document the fixed route geometry and are not evidence of present day road conditions.

The 60 m click tolerance governed boundary selection in the map utility. It is distinct from the 50 m route projection tolerance used to analyse GPS fixes. Reproduce the spatial assignments from the retained JSON rather than by routing again through a live service. The workflow does not establish current conditions or the cause of a slowdown.

## Route preparation record

| Item | Value |
|---|---|
| Route generation date | Not documented independently of file creation |
| Current workspace file creation timestamp | 12 September 2026, 18:04:09 UTC, filesystem birth time, this may reflect copying into the workspace and does not independently establish route generation |
| Route preparation tool | Simple author developed web tool for highlighting route segments, using an OpenStreetMap basemap, no formal release identifier supplied |

## Data structure summary

The digital artefact contains the following main objects:

| Object | Contents |
|---|---|
| `corridor` | Point A, Point B and total route distance |
| `waypoints` | Visible route shaping waypoints, where used |
| `locked_waypoints` | Hidden route shaping anchors, where used |
| `route` | Ordered latitude/longitude route vertices |
| `intersections` | Boundary identifiers, coordinates and distance from Point A |
| `segments` | Segment identifiers, names, endpoints, lengths and sliced coordinates |

Coordinates in the exported route records are stored as latitude and longitude pairs. The route positions used for chainage and boundary ordering are preserved through the ordered route geometry and boundary records.

## Supporting context profiles: not route data

The following provisional profiles are contextual hypotheses or reported descriptions, not JSON confirmed characteristics. Dates, methods and coverage require field record reconciliation. They cannot assign event causes. Required updates cover widths, lanes, surface, access, crossings, parking, vehicle mix and transport operation. Junctions additionally require actual approach geometry and control. For historical comparison only, the Jadibuti to Koteshwor study describes six lanes, three each direction, on its main section [@pradhananga2021, p. 3], surveyed on 22–24 September 2019 [@pradhananga2021, p. 4]. This is not current geometry for every approach or the whole corridor. Khahare approach connections and widths require dated field verification.

| Unit | Provisional context requiring verification |
|---|---|
| S1 | Narrow local/riverside connector, motorcycles, cars and taxis expected, Nepal Yatayat reported |
| S2 | Wider connector with mixed traffic and adjoining inflows |
| S3 | Commercial link with private/public transport and pedestrian activity |
| S4 | Narrow graded connector, school and public transport context reported |
| S5 | Short graded connector, cars, taxis and motorcycles expected |
| S6 | Curving riverside connector, relatively sparse mixed traffic expected |
| I1 | Reported major road interface; verify signal control and approach geometry |
| I2 | Possible local inflows; verify approach geometry and usual traffic activity |
| I3 | Reported local junction complex; verify control and approach geometry |
| I4 | Narrow junction with turning and reported public transport activity |
| I5 | Connection near the Bagmati crossing, study route does not cross the bridge |

Vehicle mix and public transport presence remain qualitative: no classified shares, service frequencies, dwell times or passenger counts are established by these profiles. Retain observation date, direction, method and uncertainty for any eventual update.

## Route reproducibility

The vault retains the route JSON, the segment register and the route screenshots. The original working repository archived the map utility at commit `b28ff82293c660639030b950220eaee27f64fd2e` under `src/`. That snapshot documents the utility. The version used to generate the retained route is undocumented. The following list describes the recommended contents of a reproducibility archive:

- the complete digital route definition artefact.
- the route preparation utility or an archived copy of its release version.
- the route generation inputs, including endpoint and boundary selections.
- the generated complete route and segment screenshots.
- the basemap attribution required by OpenStreetMap.
- and the final segment register used before primary slowdown analysis.

The route service and basemap may change over time. The retained JSON and segment register fix the geometry and boundaries used for this analysis; they do not establish when those boundaries were first selected. Future route preparation should record the generation date, tool version, inputs and any available response or export checksum. Any change to primary boundaries should be documented before examining slowdown outcomes.

## Corridor atlas

![Consolidated corridor atlas](../../media/graphics/consolidated-corridor-atlas.png){#fig-consolidated-corridor-atlas}

*Corridor atlas. Fixed route geometry with approved contextual photographs. Chainage increases from Bojepokhari (0 m) to Shiva Chowk/Green Bridge (7,512 m). Maps document geometry and photographs their photographed setting, not slowdown causes. Source: AI generated layout using researcher supplied maps and photographs.*
