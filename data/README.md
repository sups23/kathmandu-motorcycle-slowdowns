# Data and analysis

The route definition, analysis scripts and retained summaries are also available in the [project repository on GitHub](https://github.com/sups23/kathmandu-motorcycle-slowdowns).

| File or collection | Contents |
|---|---|
| [Fixed route definition](../trip_coords.json) | JSON geometry and stored boundary chainages for the 7,512 m study corridor. See [Appendix A](../docs/thesis/chapters/appendix_a.md). |
| [Simulation report](../main-study-data/roadlog-corridor-64-final.report.json) and [provenance](../main-study-data/roadlog-corridor-64-final.provenance.json) | Verification summary and record of how the simulated traversals were prepared. |
| [Simulation analysis](../main-study-data/analysis/simulation/README.md) | Scripts and derived output tables for the 64 simulated traversals, including labels, recurrence, linkage and delay. |
| [Exploratory results](../main-study-data/analysis/simulation/exploratory/README.md) | Supplemental comparisons and their tables. |
| [Pilot GPS summary](../analysis/results/pilot_reconciled_quality.json) | Aggregate continuity checks for two historical pilot traversals. |
| [Figure provenance](../media/graphics/evaluation-provenance.json) | The inputs used for the analytical charts. |

The synthetic records demonstrate the method. The study does not estimate observed traffic patterns from them. Raw pilot audio, transcripts, precise trajectories and device exports are retained under the researcher's access controls. The historical interface images are presentation evidence with a separate release scope.

## Simulation download and checksums

For a full simulation rerun, download `roadlog-corridor-64-final.zip` from the [simulation dataset release, v1.0.0](https://github.com/sups23/kathmandu-motorcycle-slowdowns/releases/tag/simulation-v1.0.0). Place the ZIP in `main-study-data/` alongside its report and provenance. Use the SHA-256 below to verify the download.

| File | SHA-256 |
|---|---|
| `trip_coords.json` | `b6171fe73d4de9071001f5af039c0036d7e088c3239e82d9a20c6298d099efd3` |
| `roadlog-corridor-64-final.zip` | `d4ce32e216c15312a25be6e66c90ae66f4755dba37ee33e184279a9c28501a74` |
