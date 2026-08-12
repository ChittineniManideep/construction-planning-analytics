# Construction Planning & Cost Analytics Platform
### A simulated main-contractor planning department — schedule (Primavera P6-style) and cost (Procore-style) data, integrated into Earned Value KPIs and a Power BI reporting layer

## Why this project exists

The technical stack for this role is already a near-perfect match — this project exists purely to round out the two minor gaps: construction domain vocabulary and familiarity with the project management systems (Primavera P6, Procore) that planning departments run on. It's intentionally lighter than a gap-closing project for a structural mismatch — the JD itself says construction experience is "advantageous," not required.

| JD Requirement | Where it's addressed |
|---|---|
| Power BI dashboards | `dashboard/dashboard_spec.md` — page layout, DAX measures |
| SQL — CTEs, window functions | `dbt_models/marts/mart_project_evm.sql` — window functions for cumulative S-curve values |
| Data pipelines & automation (dbt/Airflow/ADF pattern) | `dbt_models/` staging → marts structure |
| Data governance / validation | `dbt_models/schema_tests.yml` |
| Forecasting models | `analysis/cost_to_complete_forecast.py` — Estimate at Completion (EAC) |
| Stakeholder KPI definition | `docs/construction_planning_glossary.md` — the actual KPI vocabulary a planning department reports (CPI, SPI, variance) |
| **Construction industry (advantageous)** | Domain-accurate data shape: WBS-structured schedule, cost codes, variation orders |
| **Project management systems (Primavera/Procore)** | `data/generate_construction_data.py` — schedule extract shaped like a P6 export, cost extract shaped like a Procore cost-code export |

## The simulated business

A main contractor running 15 concurrent projects (residential, commercial fit-out, infrastructure), each broken into a Work Breakdown Structure (WBS) with scheduled tasks (Primavera P6-style: task, baseline dates, % complete) and cost transactions against approved budget lines (Procore-style: cost code, committed cost, actual cost).

## Repo structure

```
construction-planning-analytics/
├── README.md
├── data/
│   └── generate_construction_data.py     # Projects, WBS/schedule tasks, cost transactions
├── dbt_models/
│   ├── staging/                          # Cleaned schedule & cost extracts
│   ├── marts/mart_project_evm.sql        # Earned Value KPIs: PV, EV, AC, CPI, SPI
│   └── schema_tests.yml                  # Data quality/governance tests
├── analysis/
│   └── cost_to_complete_forecast.py      # EAC/ETC forecasting per project
├── dashboard/
│   └── dashboard_spec.md                 # Power BI page layout + DAX measures
└── docs/
    └── construction_planning_glossary.md # WBS, EVM, CPI/SPI, EAC, S-curve, variation order, RFI
```
