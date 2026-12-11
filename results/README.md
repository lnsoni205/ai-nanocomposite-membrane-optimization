# Preliminary BNNT descriptive results

These are descriptive calculations from the published Bath dataset table, not new laboratory experiments and not ML predictions.

Source: Casanova et al. (2019), University of Bath Research Data Archive, DOI: https://doi.org/10.15125/BATH-00686, file `salts_rejection_permeance.csv`.

## Salt rejection

Two reported test values are summarized for each salt/loading pair using the arithmetic mean and sample standard deviation (n=2). See `bnnt_salt_rejection_summary.csv`.

Key descriptive observations:
- CaCl2 rejection is highest at 0.01 wt% BNNT in these two reported tests (mean 95.975%); it declines substantially at 0.03 wt% (mean 43.560%).
- MgSO4 rejection is highest at 0.02 wt% (mean 92.975%) and lower at 0.03 wt% (mean 80.065%).
- NaCl rejection is comparatively low across all loadings and reaches a mean of 20.305% at 0.03 wt%.

## Permeance

The source file reports one permeance value and associated error for each loading: 1.13333, 2.73333, 4.46667 and 4.13333 LMH/bar at 0, 0.01, 0.02 and 0.03 wt%, respectively. These values are kept separate from the salt-specific rejection repeats because the source table does not provide a permeance value for each salt test.

## Interpretation limits

Only four loading levels are represented in this core table. Repeated salt-test values are not independent material formulations. These data support descriptive comparison and trade-off visualization, not a credible high-dimensional supervised ML benchmark. The published study also contains additional fouling, contact-angle, zeta-potential, chlorine-resistance and characterization files that require separate extraction and contextual interpretation.

The descriptive observations above should not be generalized beyond the experimental conditions and membrane system in the cited source.
