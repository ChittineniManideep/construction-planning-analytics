# Construction Planning & Cost Analytics Platform
### A simulated main-contractor planning department — schedule (Primavera P6-style) and cost (Procore-style) data, integrated into Earned Value KPIs and a Power BI reporting layer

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
