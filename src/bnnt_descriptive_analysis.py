"""Descriptive analysis of published BNNT-TFN measurements.

Source: University of Bath dataset, DOI 10.15125/BATH-00686.
The values below are transcribed from the source CSV. They are published
measurements, not new laboratory experiments. Rejection error bars reported
by the source are retained separately from the SD between the two tests.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
FIG = ROOT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

# Source file: salts_rejection_permeance.csv (University of Bath, CC BY 4.0).
# Columns: BNNT loading (wt%), rejection (%), source-reported error (%).
rejection_rows = [
    (0.00, "CaCl2", 74.60, 2.07), (0.01, "CaCl2", 97.48, 2.40),
    (0.02, "CaCl2", 81.23, 2.11), (0.03, "CaCl2", 45.13, 2.46),
    (0.00, "CaCl2", 71.93, 2.04), (0.01, "CaCl2", 94.47, 2.20),
    (0.02, "CaCl2", 80.68, 2.07), (0.03, "CaCl2", 41.99, 2.54),
    (0.00, "MgSO4", 92.16, 1.76), (0.01, "MgSO4", 91.55, 1.75),
    (0.02, "MgSO4", 94.05, 1.77), (0.03, "MgSO4", 78.02, 1.69),
    (0.00, "MgSO4", 90.99, 1.76), (0.01, "MgSO4", 92.70, 1.75),
    (0.02, "MgSO4", 91.90, 1.77), (0.03, "MgSO4", 82.11, 1.70),
    (0.00, "NaCl", 38.08, 0.77), (0.01, "NaCl", 26.58, 0.79),
    (0.02, "NaCl", 22.87, 0.80), (0.03, "NaCl", 20.46, 0.81),
    (0.00, "NaCl", 32.00, 1.09), (0.01, "NaCl", 41.80, 1.08),
    (0.02, "NaCl", 37.60, 1.09), (0.03, "NaCl", 20.15, 1.10),
]
permeance_rows = [
    (0.00, 1.13333, 0.49361),
    (0.01, 2.73333, 1.40990),
    (0.02, 4.46667, 1.25318),
    (0.03, 4.13333, 0.75592),
]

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

print("Saved source-data summaries and figures; no new experiments or ML model were performed.")
