# Data provenance and handling

## Dataset A: BNNT thin-film nanocomposite nanofiltration

Casanova, S., Liu, T., Chew, J., Livingston, A. and Mattia, D. (2019). *Dataset for "High Flux Thin-Film Nanocomposites with Embedded Boron Nitride Nanotubes for Nanofiltration"*. University of Bath Research Data Archive. https://doi.org/10.15125/BATH-00686

Landing page: https://researchdata.bath.ac.uk/686/

The record exposes small tabular files for salt rejection/permeance, fouling, contact angle, zeta potential, chlorine resistance and related measurements, plus microscopy and XPS files. Individual files are CC BY 4.0 as marked on the record. Retain attribution and verify the record before redistributing any file.

**Important analytical limitation:** the core salt rejection/permeance table contains only four BNNT loadings (0, 0.01, 0.02 and 0.03 wt%) with repeated salt tests. This is not a large independent ML training dataset. Use it for transparent descriptive analysis, uncertainty/error-bar plots and material-loading trade-off analysis—not high-dimensional ML claims.

## Dataset B: Forward-osmosis micropollutant benchmark (separate process)

Jafari, M. (2025). *ChemEngML/MP_FO_ML: MP_FO Scripts*, Version 3. Zenodo. https://doi.org/10.5281/zenodo.15748192

Landing page: https://researchdata.bath.ac.uk/1560/

The dataset contains forward-osmosis experiments and is **not** a BNNT nanofiltration dataset. It may be used only as a separate membrane-process ML benchmark and must be labelled accordingly. Do not pool it with Dataset A or claim its predictions describe BNNT nanofiltration.

The source CSV is available at https://github.com/ChemEngML/MP_FO_ML/blob/main/Dataset.csv. The analysis script downloads it at runtime. Do not commit a third-party copy unless its licence and redistribution terms have been checked.

## Provenance rules

- Preserve original source files unchanged when permitted.
- Store derived/cleaned data separately and document every transformation.
- Keep source/reference identifiers for grouped validation.
- Report missingness and excluded-row counts.
- Never describe literature-reported measurements as newly conducted laboratory experiments.
