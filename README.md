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

The repository contains a source-transcribed BNNT salt-rejection/permeance table, a descriptive-analysis script, and a separate FO benchmark script. The BNNT summary is a calculation from the published source table; it is not a new experiment. The BNNT script remains source-transcription-based and still requires an independent comparison against the original Bath CSV before publication. The FO grouped-CV benchmark was executed in GitHub Actions on 11 December 2026 (Python 3.11); its audit and metrics are stored in `results/metrics/`. The FO benchmark is exploratory and does not establish a reliable predictive model.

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

When executed, the FO script is intended to write a missingness/schema audit and grouped cross-validation metrics to `results/metrics/`. It groups by the source study's `Reference ID` to reduce optimistic performance caused by mixing records from the same reference across folds. The workflow completed successfully and wrote `fo_data_audit.csv`, `fo_dataset_summary.csv`, and `fo_grouped_cv_metrics.csv` under `results/metrics/`. Treat this as an external FO benchmark, not as BNNT membrane predictions.

## Interpretation caution

The BNNT dataset has only four filler loadings in the core salt/permeance table and repeated measurements at those loadings. The current BNNT script therefore performs descriptive summaries and plots only; it intentionally does not train a machine-learning model on this small table. The FO benchmark is a distinct process and material domain. Its results cannot establish predictive performance for BNNT nanofiltration membranes.


## BNNT uncertainty handling

The rejection summary reports both the standard deviation between the two source test series and the mean of the error values supplied in the original Bath CSV. These are different quantities and should not be conflated. The plotted rejection error bars in the current script use between-test SD; the original source-reported errors remain available in the transcribed table and summary CSV.


## Forward-osmosis source-data audit (computed 11 December 2026)

The public source CSV was retrieved from the cited ChemEngML repository and parsed for this audit. It contains **641 non-empty data rows**, **27 named columns**, **18 distinct Reference ID groups**, **25 distinct membrane-description strings**, and **103 distinct micropollutant names** in the retrieved CSV snapshot. The 103-name count differs from the 102 reported in an earlier local audit; the current workflow output and committed `fo_dataset_summary.csv` use the directly computed value of 103. The membrane-description count is a count of text labels, not a verified count of physical membrane products.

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

The source archive's descriptive metadata and this direct CSV row count may differ; the counts above describe the exact CSV snapshot retrieved for this audit. The raw source CSV is not redistributed in this repository. Full column-level missingness and uniqueness counts are in `results/metrics/fo_data_audit.csv`; row and target counts are in `results/metrics/fo_dataset_summary.csv`.

The high missingness in some predictors and targets means target-specific usable sample sizes will differ. Model evaluation must report the actual rows and groups retained for each target and must not silently impute missing target values. The dataset has 18 reference groups, so five-fold grouped CV is the maximum proposed split count here; performance uncertainty will remain substantial.


## Executed FO grouped-CV benchmark (11 December 2026)

The GitHub Actions workflow completed successfully using Python 3.11. The target-specific grouped-CV sample sizes were 467 rows across 17 reference groups for water flux, 636 rows across 18 groups for removal rate, and 311 rows across 11 groups for reverse salt flux. Five-fold GroupKFold was used.

The exploratory results do **not** support a claim of strong predictive performance: mean fold R² values were negative for every evaluated model and target. ExtraTrees had the lowest mean MAE among the tested models for each target (water flux 4.00 LMH; removal rate 13.22 percentage points; reverse salt flux 2.25 gMH), but its mean R² remained negative (-0.49, -0.93, and -1.07, respectively). The Ridge model was particularly unstable, with very large errors for removal rate and reverse salt flux. Fold-to-fold standard deviations were substantial.

Accordingly, these outputs are reported as a **negative/limited baseline result**, not as a validated predictive model or optimization engine. The FO dataset is heterogeneous, has only 11–18 usable study groups depending on target, and contains substantial missingness. Further work should examine study-level heterogeneity, target distributions/outliers, feature availability, and external validation before any predictive claim. The FO results must not be transferred to BNNT nanofiltration.

The exact generated outputs are committed under `results/metrics/`. The original GitHub Actions run and artifact are available at: https://github.com/lnsoni205/ai-nanocomposite-membrane-optimization/actions/runs/48713578382
