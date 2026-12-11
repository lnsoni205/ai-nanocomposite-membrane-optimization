"""Descriptive analysis of published BNNT-TFN measurements.

Values are transcribed from the University of Bath dataset table and are
published experimental measurements, not newly performed experiments.
The source table reports salt-rejection repeats separately from one
permeance series; these are deliberately not duplicated or paired.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
FIG = ROOT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

# Bath dataset: salts_rejection_permeance.csv, DOI 10.15125/BATH-00686.
rejection_rows = [
    (0.00, "CaCl2", 74.60), (0.01, "CaCl2", 97.48),
    (0.02, "CaCl2", 81.23), (0.03, "CaCl2", 45.13),
    (0.00, "CaCl2", 71.93), (0.01, "CaCl2", 94.47),
    (0.02, "CaCl2", 80.68), (0.03, "CaCl2", 41.99),
    (0.00, "MgSO4", 92.16), (0.01, "MgSO4", 91.55),
    (0.02, "MgSO4", 94.05), (0.03, "MgSO4", 78.02),
    (0.00, "MgSO4", 90.99), (0.01, "MgSO4", 92.70),
    (0.02, "MgSO4", 91.90), (0.03, "MgSO4", 82.11),
    (0.00, "NaCl", 38.08), (0.01, "NaCl", 26.58),
    (0.02, "NaCl", 22.87), (0.03, "NaCl", 20.46),
    (0.00, "NaCl", 32.00), (0.01, "NaCl", 41.80),
    (0.02, "NaCl", 37.60), (0.03, "NaCl", 20.15),
]
permeance_rows = [
    (0.00, 1.13333, 0.49361),
    (0.01, 2.73333, 1.40990),
    (0.02, 4.46667, 1.25318),
    (0.03, 4.13333, 0.75592),
]
rej = pd.DataFrame(rejection_rows, columns=["BNNT_wt_pct", "salt", "rejection_pct"])
perm = pd.DataFrame(permeance_rows, columns=[
    "BNNT_wt_pct", "permeance_LMH_bar", "reported_error"
])
rej_summary = rej.groupby(["salt", "BNNT_wt_pct"]).agg(
    rejection_mean=("rejection_pct", "mean"),
    rejection_sd=("rejection_pct", "std"),
    n=("rejection_pct", "size"),
).reset_index()

rej.to_csv(OUT / "bnnt_salt_rejection_transcribed.csv", index=False)
perm.to_csv(OUT / "bnnt_permeance_transcribed.csv", index=False)
rej_summary.to_csv(OUT / "bnnt_salt_rejection_summary.csv", index=False)

fig, ax = plt.subplots(figsize=(8, 5))
for salt, group in rej_summary.groupby("salt"):
    ax.errorbar(group["BNNT_wt_pct"], group["rejection_mean"],
                yerr=group["rejection_sd"], marker="o", capsize=3, label=salt)
ax.set_xlabel("BNNT loading (wt%)")
ax.set_ylabel("Salt rejection (%)")
ax.set_title("Published salt-rejection measurements by BNNT loading")
ax.legend(title="Salt")
fig.tight_layout()
fig.savefig(FIG / "bnnt_salt_rejection.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 5))
ax.errorbar(perm["BNNT_wt_pct"], perm["permeance_LMH_bar"],
            yerr=perm["reported_error"], marker="o", capsize=4)
ax.set_xlabel("BNNT loading (wt%)")
ax.set_ylabel("Permeance (LMH/bar)")
ax.set_title("Published permeance measurements by BNNT loading")
fig.tight_layout()
fig.savefig(FIG / "bnnt_permeance.png", dpi=300)
plt.close(fig)

print("Saved descriptive tables and figures. These are source-data summaries, not new experiments.")
