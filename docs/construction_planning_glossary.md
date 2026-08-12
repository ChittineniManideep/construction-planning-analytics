# Construction Planning Domain Glossary

| Term | Definition | Where it shows up |
|---|---|---|
| **WBS (Work Breakdown Structure)** | The hierarchical decomposition of a project into phases/work packages — the organizing structure for both schedule and cost | `wbs_phase` throughout |
| **Primavera P6** | The industry-standard scheduling tool for large construction/infrastructure programmes — the schedule export in this project (`schedule_tasks_p6export.csv`) is shaped the way a P6 task export actually looks: baseline dates, % complete, task status | `data/schedule_tasks_p6export.csv` |
| **Procore** | Widely used construction project management / cost management platform — the cost export here (`cost_transactions_procore_export.csv`) mirrors a Procore cost-code budget-vs-actual structure | `data/cost_transactions_procore_export.csv` |
| **Earned Value Management (EVM)** | The standard framework for measuring project performance by comparing planned, earned, and actual cost — not just "are we on budget" but "are we getting the progress we paid for" | `dbt_models/marts/mart_project_evm.sql` |
| **Planned Value (PV)** | The budgeted cost of work scheduled to be done by a given point in time | `mart_project_evm.planned_value_eur` |
| **Earned Value (EV)** | The budgeted cost of work actually completed — this is "earned" regardless of what was actually spent | `mart_project_evm.earned_value_eur` |
| **Actual Cost (AC)** | What was actually spent to achieve the earned value | `mart_project_evm.actual_cost_eur` |
| **CPI (Cost Performance Index)** | EV ÷ AC — below 1.0 means the project is spending more than the value of work completed (over budget) | Core KPI throughout |
| **SPI (Schedule Performance Index)** | EV ÷ PV — below 1.0 means less work has been completed than was scheduled (behind schedule) | Core KPI throughout |
| **EAC (Estimate at Completion)** | Forecast total cost of the project given current performance trends — the number a planning department reports to leadership as "what will this actually cost" | `analysis/cost_to_complete_forecast.py` |
| **ETC (Estimate to Complete)** | Forecast cost of remaining work — EAC minus what's already spent | `analysis/cost_to_complete_forecast.py` |
| **VAC (Variance at Completion)** | Original budget minus EAC — the forecast overrun or underrun | `analysis/cost_to_complete_forecast.py` |
| **S-curve** | The cumulative PV/EV/AC plotted over time — a signature construction planning visual, so named because cost/progress accumulation typically traces an S-shape (slow start, fast middle, slow finish) | `dashboard/dashboard_spec.md` Page 2 |
| **Variation Order (VO)** | A formally agreed change to the scope/cost of a contract after work has started — tracked separately because VOs are a major driver of cost overrun and a common source of client dispute | `variation_order_count` |
| **Cost code** | The budget line classification system (mirrors a chart of accounts) that ties actual spend back to the original estimate, phase by phase | `cost_code` |
