"""Reproducible descriptive analysis of the published BNNT-TFN dataset.

Downloads the original University of Bath CSV (CC BY 4.0), parses its
salt-rejection and permeance measurements, and produces descriptive outputs.
These are published measurements, not new laboratory experiments.
"""
from pathlib import Path
import io
import requests
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
FIG = ROOT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)
SOURCE_URL = "https://researchdata.bath.ac.uk/686/27/salts_rejection_permeance.csv"


def load_source():
    response = requests.get(SOURCE_URL, timeout=60)
    response.raise_for_status()
    raw = pd.read_csv(io.BytesIO(response.content), header=None)

    rejection_rows = []
    current_salt = None
    for _, row in raw.iterrows():
        label = row.iloc[0]
        if isinstance(label, str) and label.strip().endswith(("test 1", "test 2")):
            current_salt = label.strip().rsplit(" ", 2)[0]
            continue
        loading = pd.to_numeric(label, errors="coerce")
        rejection = pd.to_numeric(row.iloc[1], errors="coerce")
        error = pd.to_numeric(row.iloc[2], errors="coerce")
        if current_salt and pd.notna(loading) and pd.notna(rejection) and pd.notna(error):
            rejection_rows.append((float(loading), current_salt,
                                   float(rejection), float(error)))

    permeance_rows = []
    for _, row in raw.iterrows():
        loading = pd.to_numeric(row.iloc[4], errors="coerce")
        permeance = pd.to_numeric(row.iloc[5], errors="coerce")
        error = pd.to_numeric(row.iloc[6], errors="coerce")
        if pd.notna(loading) and pd.notna(permeance) and pd.notna(error):
            permeance_rows.append((float(loading), float(permeance), float(error)))

    if len(rejection_rows) != 24 or len(permeance_rows) != 4:
        raise ValueError(
            f"Unexpected source layout: {len(rejection_rows)} rejection rows, "
            f"{len(permeance_rows)} permeance rows"
        )
    return rejection_rows, permeance_rows


def main():
    rejection_rows, permeance_rows = load_source()
    rej = pd.DataFrame(rejection_rows, columns=[
        "BNNT_wt_pct", "salt", "rejection_pct", "source_reported_error_pct"
    ])
    perm = pd.DataFrame(permeance_rows, columns=[
        "BNNT_wt_pct", "permeance_LMH_bar", "source_reported_error"
    ])

    summary = rej.groupby(["salt", "BNNT_wt_pct"]).agg(
        rejection_mean_pct=("rejection_pct", "mean"),
        between_test_sd_pct=("rejection_pct", "std"),
        mean_source_reported_error_pct=("source_reported_error_pct", "mean"),
        n=("rejection_pct", "size"),
    ).reset_index()

    rej.to_csv(OUT / "bnnt_salt_rejection_transcribed.csv", index=False)
    perm.to_csv(OUT / "bnnt_permeance_transcribed.csv", index=False)
    summary.to_csv(OUT / "bnnt_salt_rejection_summary.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    for salt, group in summary.groupby("salt"):
        ax.errorbar(group["BNNT_wt_pct"], group["rejection_mean_pct"],
                    yerr=group["between_test_sd_pct"], marker="o", capsize=3,
                    label=salt)
    ax.set_xlabel("BNNT loading (wt%)")
    ax.set_ylabel("Salt rejection (%)")
    ax.set_title("Published salt-rejection measurements by BNNT loading")
    ax.legend(title="Salt")
    fig.tight_layout()
    fig.savefig(FIG / "bnnt_salt_rejection.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.errorbar(perm["BNNT_wt_pct"], perm["permeance_LMH_bar"],
                yerr=perm["source_reported_error"], marker="o", capsize=4)
    ax.set_xlabel("BNNT loading (wt%)")
    ax.set_ylabel("Permeance (LMH/bar)")
    ax.set_title("Published permeance measurements by BNNT loading")
    fig.tight_layout()
    fig.savefig(FIG / "bnnt_permeance.png", dpi=300)
    plt.close(fig)
    print("Parsed original Bath CSV:", len(rej), "rejection observations and",
          len(perm), "permeance observations.")
    print("Saved source-data summaries and figures; no new experiments or ML model were performed.")


if __name__ == "__main__":
    main()
