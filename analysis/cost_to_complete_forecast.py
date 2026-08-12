"""
Estimate at Completion (EAC) / Estimate to Complete (ETC) forecasting —
the standard construction cost-forecasting method, built directly on the
EVM mart output. This is the same "support building forecasting models"
JD requirement as the FP&A scenario work, applied to construction cost
control instead of real estate cashflow.
"""
import pandas as pd

evm = pd.read_csv("dbt_models/sample_output_evm.csv")
projects = pd.read_csv("data/projects.csv")

df = evm.merge(projects[["project_id", "total_budget_eur", "pct_complete"]], on="project_id")

# EAC (CPI-based method): assumes current cost performance trend continues
# for the remainder of the project — the standard forecasting approach
# used when there's no reason to expect efficiency to change
df["eac_cpi_method_eur"] = df.total_budget_eur / df.cpi

# ETC: remaining cost to complete under the CPI-based forecast
df["etc_eur"] = df.eac_cpi_method_eur - df.ac

# Variance at Completion: forecast overrun/underrun vs. original budget
df["vac_eur"] = df.total_budget_eur - df.eac_cpi_method_eur

df["forecast_flag"] = df.vac_eur.apply(
    lambda v: "Forecast Overrun — Escalate" if v < -500_000
    else ("Forecast Overrun — Monitor" if v < 0 else "On/Under Budget")
)

output = df[["project_id", "total_budget_eur", "cpi", "spi", "eac_cpi_method_eur", "etc_eur", "vac_eur", "forecast_flag"]]
output = output.sort_values("vac_eur")
output.to_csv("analysis/cost_to_complete_forecast.csv", index=False)

print(output.to_string(index=False))
print(f"\nPortfolio total forecast overrun/underrun: €{output.vac_eur.sum():,.0f}")
print(f"Projects flagged for escalation: {(output.forecast_flag == 'Forecast Overrun — Escalate').sum()}")
