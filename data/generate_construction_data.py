"""
Synthetic construction planning data — shaped like real exports from the
two systems a main-contractor planning department actually runs on:
Primavera P6 (schedule) and Procore (cost).
"""
import numpy as np
import pandas as pd

np.random.seed(21)
N_PROJECTS = 15

project_types = np.random.choice(
    ["Residential", "Commercial Fit-Out", "Infrastructure", "Mixed-Use"],
    N_PROJECTS, p=[0.35, 0.30, 0.15, 0.20]
)
budget_eur_m = np.where(
    project_types == "Infrastructure",
    np.random.uniform(15, 60, N_PROJECTS),
    np.random.uniform(3, 25, N_PROJECTS),
).round(2)

projects = pd.DataFrame({
    "project_id": [f"PRJ{7000+i}" for i in range(N_PROJECTS)],
    "project_name": [f"{t} Project {i+1}" for i, t in enumerate(project_types)],
    "project_type": project_types,
    "total_budget_eur": (budget_eur_m * 1_000_000).round(0),
    "planned_duration_weeks": np.random.randint(20, 104, N_PROJECTS),
    "pct_complete": np.clip(np.random.beta(2, 2, N_PROJECTS), 0.05, 0.98).round(3),
})

# --- Schedule (Primavera P6-style WBS task export) ---
wbs_phases = ["Enabling Works", "Substructure", "Superstructure", "Envelope", "MEP Fit-Out", "Finishes", "Handover"]
schedule_rows = []
for _, p in projects.iterrows():
    for phase in wbs_phases:
        baseline_start_wk = np.random.randint(0, int(p.planned_duration_weeks * 0.7))
        duration_wk = max(2, int(p.planned_duration_weeks / len(wbs_phases) * np.random.uniform(0.7, 1.3)))
        phase_pct_complete = np.clip(p.pct_complete + np.random.normal(0, 0.15), 0, 1)
        schedule_rows.append({
            "project_id": p.project_id,
            "wbs_phase": phase,
            "baseline_start_week": baseline_start_wk,
            "baseline_finish_week": baseline_start_wk + duration_wk,
            "pct_complete": round(phase_pct_complete, 3),
            "task_status": "Complete" if phase_pct_complete >= 0.99 else ("In Progress" if phase_pct_complete > 0 else "Not Started"),
        })
schedule = pd.DataFrame(schedule_rows)

# --- Cost (Procore-style cost-code transaction export) ---
cost_codes = {
    "Enabling Works": "01-ENAB", "Substructure": "02-SUBS", "Superstructure": "03-SUPR",
    "Envelope": "04-ENVL", "MEP Fit-Out": "05-MEP", "Finishes": "06-FIN", "Handover": "07-HAND",
}
cost_rows = []
for _, p in projects.iterrows():
    for phase in wbs_phases:
        budget_line = p.total_budget_eur / len(wbs_phases) * np.random.uniform(0.7, 1.4)
        phase_row = schedule[(schedule.project_id == p.project_id) & (schedule.wbs_phase == phase)].iloc[0]
        committed_cost = budget_line * np.random.uniform(0.85, 1.15)
        actual_cost = committed_cost * phase_row.pct_complete * np.random.uniform(0.9, 1.2)
        cost_rows.append({
            "project_id": p.project_id,
            "cost_code": cost_codes[phase],
            "wbs_phase": phase,
            "budget_line_eur": round(budget_line, 2),
            "committed_cost_eur": round(committed_cost, 2),
            "actual_cost_eur": round(actual_cost, 2),
            "variation_order_count": np.random.poisson(0.8),
        })
costs = pd.DataFrame(cost_rows)

projects.to_csv("data/projects.csv", index=False)
schedule.to_csv("data/schedule_tasks_p6export.csv", index=False)
costs.to_csv("data/cost_transactions_procore_export.csv", index=False)

print(f"projects: {len(projects)}, schedule rows: {len(schedule)}, cost rows: {len(costs)}")
