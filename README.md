# Traffic Slowdown Events, Attributed Causes, and Delay Patterns for Motorcycle Travel along the Bojepokhari to Shiva Chowk Corridor

This MSc thesis examines a smartphone and rider reporting method on a 7,512 m corridor in Kathmandu. Pilot records document practical use. A separate set of 64 simulated traversals demonstrates analysis of reported causes, recurrence and delay.

## Open the thesis

Open this folder as a vault in Obsidian and start here or in the [thesis contents](docs/thesis/index.md). The Markdown chapters, embedded figures and supplementary notes use local links and work with the core Obsidian features.

- [Read the thesis (PDF)](output/thesis.pdf)
- [Thesis contents](docs/thesis/index.md)
- [Supplementary corridor and instrument documentation](docs/supplementary/README.md)
- [Data and analysis files](data/README.md)
- [Download the simulation dataset, v1.0.0](https://github.com/sups23/kathmandu-motorcycle-slowdowns/releases/tag/simulation-v1.0.0)
- [Citation records](references/bibliography.bib)
- [Workspace guidance](AGENTS.md)
- [Project repository on GitHub](https://github.com/sups23/kathmandu-motorcycle-slowdowns)

## Build the Word document locally

With the local export kit installed in `export/`, run `./export/export.sh` from the vault root. The editable Word file is written to `output/thesis.docx`. The build uses Pandoc, Python 3, ImageMagick, `rsvg-convert`, Fontconfig, Times New Roman and LibreOffice Writer. The local export kit and Word document are ignored by Git. A new clone can be opened directly as a vault. Copy the local export kit and `docs/thesis/verify.py` into a clone to enable Word export there.
