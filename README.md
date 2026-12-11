# AI for Nanocomposite Membrane Design and Optimization

Reproducible research resources for the chapter:

**Artificial Intelligence and Machine Learning for Predictive Design and Optimization of Functional Nanocomposite Membranes for Sustainable Water Purification**

## Research objectives

This repository is being developed to support transparent, reproducible analysis of membrane-performance data. The planned workflow includes:

1. Dataset provenance, licence, and schema documentation.
2. Data validation, cleaning, and exploratory data analysis.
3. Baseline statistical models and machine-learning benchmarks, where the available sample size and data structure justify them.
4. Evaluation using leakage-aware validation and appropriate regression metrics.
5. Model interpretation and uncertainty analysis, where supported by the data.
6. Reproducible figures, tables, and documented computational environments.

## Data sources

### BNNT thin-film nanocomposite nanofiltration dataset

- University of Bath Research Data Archive.
- DOI: [10.15125/BATH-00686](https://doi.org/10.15125/BATH-00686)
- Licence: CC BY 4.0 (verify the record and individual file conditions before redistribution).
- Scope: membrane characterisation and performance measurements associated with boron nitride nanotube (BNNT) thin-film nanocomposite nanofiltration membranes.

The original data will be cited and its licence retained. Do not assume every associated publication figure or supplementary file can be redistributed.

### Forward-osmosis micropollutant dataset (separate benchmark)

- DOI: [10.5281/zenodo.15748192](https://doi.org/10.5281/zenodo.15748192)
- Scope: forward-osmosis micropollutant experiments.

This dataset represents a different membrane process and task. It will be analysed separately unless a scientifically justified harmonisation protocol is developed. Results from this dataset must not be presented as nanocomposite nanofiltration results.

## Planned repository structure

```text
.
├── data/
│   ├── README.md
│   ├── raw/              # Do not commit third-party data unless permitted
│   └── processed/
├── notebooks/            # EDA and reproducible experiments
├── src/                  # Reusable analysis and modelling code
├── results/
│   ├── tables/
│   └── metrics/
├── figures/
├── environment/
├── CITATION.cff
├── LICENSE
└── README.md
```

## Reproducibility and reporting policy

- No model scores, plots, or experimental findings are reported until generated from documented code and data.
- Published literature values are distinguished from results newly calculated in this repository.
- Train/test leakage will be actively checked. Where repeated measurements, membrane identities, or material families occur, grouped validation will be considered.
- Small datasets will not be used to justify unnecessarily complex models.
- All preprocessing, feature selection, hyperparameter tuning, and evaluation decisions will be documented.
- Dataset-specific limitations and missing metadata will be reported rather than silently imputed.

## Current status

The repository contains a source-transcribed BNNT salt-rejection/permeance table, a descriptive-analysis script, and a separate FO benchmark script. The BNNT summary is a calculation from the published source table; it is not a new experiment. The scripts have not yet been executed end-to-end in a clean reproducibility environment, and the FO grouped-CV benchmark has not yet been run. No new ML performance results are claimed.

## Citation

A version-specific citation and DOI will be added after a public release is archived with Zenodo. Until then, cite the original dataset records listed above when using their data.

## Authors

- Laxmi Narayan Soni — Department of Computer Science and Engineering, AKS University, Satna, Madhya Pradesh, India.
- Shailendra Yadav — Department of Chemistry, AKS University, Satna, Madhya Pradesh, India.

Author roles and final author metadata will be confirmed based on actual contributions and approval by all authors.


## Running the analyses

Create an environment and install dependencies:

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
```

Run the BNNT source-data descriptive analysis:

```bash
python src/bnnt_descriptive_analysis.py
```

Run the separate forward-osmosis benchmark (requires internet access to retrieve the cited source CSV):

```bash
python src/fo_benchmark.py
```

When executed, the FO script is intended to write a missingness/schema audit and grouped cross-validation metrics to `results/metrics/`. It groups by the source study's `Reference ID` to reduce optimistic performance caused by mixing records from the same reference across folds. These outputs have not yet been generated or independently checked. Treat this as an external FO benchmark, not as BNNT membrane predictions.

## Interpretation caution

The BNNT dataset has only four filler loadings in the core salt/permeance table and repeated measurements at those loadings. The current BNNT script therefore performs descriptive summaries and plots only; it intentionally does not train a machine-learning model on this small table. The FO benchmark is a distinct process and material domain. Its results cannot establish predictive performance for BNNT nanofiltration membranes.


## BNNT uncertainty handling

The rejection summary reports both the standard deviation between the two source test series and the mean of the error values supplied in the original Bath CSV. These are different quantities and should not be conflated. The plotted rejection error bars in the current script use between-test SD; the original source-reported errors remain available in the transcribed table and summary CSV.


## Forward-osmosis source-data audit (computed 11 December 2026)

The public source CSV was retrieved from the cited ChemEngML repository and parsed for this audit. It contains **641 non-empty data rows**, **27 named columns**, **18 distinct Reference ID groups**, **25 distinct membrane-description strings**, and **102 distinct micropollutant names**. The membrane-description count is a count of text labels, not a verified count of physical membrane products.

Target availability in this source extract:
- Water flux: 467 non-missing rows (27.1% missing).
- Reverse salt flux: 311 non-missing rows (48.5% missing).
- Removal rate: 637 non-missing rows (0.6% missing).

Important predictor missingness:
- Stokes radius/compound size: 63.8%.
- Membrane zeta potential: 18.9%.
- FO membrane description: 17.8%.
- Operating time: 14.0%.
- Temperature: 13.6%.
- Membrane contact angle: 11.9%.

The source archive's descriptive metadata and this direct CSV row count may differ; the counts above describe the exact CSV snapshot retrieved for this audit. The raw source CSV is not redistributed in this repository. Full column-level missingness and uniqueness counts are in `results/fo_schema_audit.csv`; row and target counts are in `results/fo_dataset_summary.csv`.

The high missingness in some predictors and targets means target-specific usable sample sizes will differ. Model evaluation must report the actual rows and groups retained for each target and must not silently impute missing target values. The dataset has 18 reference groups, so five-fold grouped CV is the maximum proposed split count here; performance uncertainty will remain substantial.
