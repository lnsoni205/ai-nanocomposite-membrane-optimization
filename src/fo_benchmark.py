"""Grouped-CV baseline benchmark for the separate forward-osmosis dataset.

This is not a BNNT nanofiltration model. It evaluates the FO micropollutant
benchmark independently and groups records by Reference ID to reduce
study-level leakage. Results are written to results/ and are generated only
when this script is executed locally.
"""
from __future__ import annotations

from pathlib import Path
import io
import requests
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.model_selection import GroupKFold, cross_validate

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "metrics"
DATA_URL = "https://raw.githubusercontent.com/ChemEngML/MP_FO_ML/main/Dataset.csv"
TARGETS = ["Water Flux, Jw (LMH)", "Removal Rate (%)", "Reverse Salt Flux, Js (gMH)"]
GROUP_COL = "Reference ID"


def load_data() -> pd.DataFrame:
    response = requests.get(DATA_URL, timeout=60)
    response.raise_for_status()
    return pd.read_csv(io.BytesIO(response.content), encoding="utf-8-sig")


def build_preprocessor(frame: pd.DataFrame, target: str):
    excluded = set(TARGETS + [GROUP_COL, "Reference", "Additional references", "ID number"])
    features = [c for c in frame.columns if c not in excluded]
    X = frame[features]
    numeric = X.select_dtypes(include=["number"]).columns.tolist()
    categorical = [c for c in features if c not in numeric]
    transformers = []
    if numeric:
        transformers.append(("num", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), numeric))
    if categorical:
        transformers.append(("cat", Pipeline([
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore")),
        ]), categorical))
    return ColumnTransformer(transformers, sparse_threshold=0), features


def evaluate_target(frame: pd.DataFrame, target: str) -> pd.DataFrame:
    if target not in frame.columns:
        return pd.DataFrame([{"target": target, "status": "target column absent"}])
    work = frame.copy()
    work[target] = pd.to_numeric(work[target], errors="coerce")
    work[GROUP_COL] = work[GROUP_COL].astype("string")
    work = work.dropna(subset=[target, GROUP_COL])
    if work[GROUP_COL].nunique() < 3 or len(work) < 30:
        return pd.DataFrame([{
            "target": target, "status": "insufficient rows/groups for grouped CV",
            "n": len(work), "groups": work[GROUP_COL].nunique()
        }])

    preprocessor, features = build_preprocessor(work, target)
    X, y, groups = work[features], work[target], work[GROUP_COL]
    n_splits = min(5, int(groups.nunique()))
    cv = GroupKFold(n_splits=n_splits)
    models = {
        "DummyMean": DummyRegressor(strategy="mean"),
        "Ridge": Ridge(alpha=1.0),
        "RandomForest": RandomForestRegressor(
            n_estimators=400, min_samples_leaf=2, max_features=0.8,
            random_state=42, n_jobs=-1
        ),
        "ExtraTrees": ExtraTreesRegressor(
            n_estimators=400, min_samples_leaf=2, max_features=0.8,
            random_state=42, n_jobs=-1
        ),
    }
    rows = []
    scoring = {
        "mae": "neg_mean_absolute_error",
        "rmse": "neg_root_mean_squared_error",
        "r2": "r2",
    }
    for name, estimator in models.items():
        pipe = Pipeline([("prep", preprocessor), ("model", estimator)])
        scores = cross_validate(pipe, X, y, groups=groups, cv=cv,
                                scoring=scoring, n_jobs=1,
                                error_score="raise")
        rows.append({
            "target": target, "model": name, "n": len(work),
            "groups": groups.nunique(), "folds": n_splits,
            "MAE_mean": -scores["test_mae"].mean(),
            "MAE_sd": scores["test_mae"].std(ddof=1),
            "RMSE_mean": -scores["test_rmse"].mean(),
            "RMSE_sd": scores["test_rmse"].std(ddof=1),
            "R2_mean": scores["test_r2"].mean(),
            "R2_sd": scores["test_r2"].std(ddof=1),
            "status": "grouped cross-validation"
        })
    return pd.DataFrame(rows)


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    data = load_data()
    data = data.loc[:, ~data.columns.astype(str).str.match(r"^Unnamed:")]
    audit = pd.DataFrame({
        "column": data.columns,
        "dtype": [str(t) for t in data.dtypes],
        "missing_n": data.isna().sum().values,
        "missing_pct": (data.isna().mean().values * 100).round(2),
        "unique_n": [data[c].nunique(dropna=True) for c in data.columns],
    })
    audit.to_csv(RESULTS / "fo_data_audit.csv", index=False)
    summary = {
        "rows": len(data),
        "columns": len(data.columns),
        "reference_groups": data[GROUP_COL].nunique(dropna=True),
        "unique_membrane_descriptions": data["FO membrane description"].nunique(dropna=True),
        "unique_micropollutants": data["Micro Pollutant"].nunique(dropna=True),
    }
    pd.Series(summary, name="value").to_csv(RESULTS / "fo_dataset_summary.csv")
    outputs = [evaluate_target(data, target) for target in TARGETS]
    pd.concat(outputs, ignore_index=True).to_csv(
        RESULTS / "fo_grouped_cv_metrics.csv", index=False
    )
    print("Dataset audit and grouped-CV results saved under results/metrics/")
    print(summary)


if __name__ == "__main__":
    main()

# Reproducibility workflow trigger: source benchmark script revision.
