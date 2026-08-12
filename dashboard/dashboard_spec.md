# Power BI Dashboard Spec — Planning Department Portfolio View

## Page 1: Portfolio Overview
- **KPI cards:** Total portfolio budget, YTD Actual Cost, Portfolio CPI, Portfolio SPI, # projects flagged for escalation
- **Matrix:** Project × CPI/SPI/VAC, conditional formatting (red <0.9 CPI/SPI, amber 0.9–1.0, green ≥1.0)
- **Bar chart:** Forecast Variance at Completion (VAC) by project, sorted worst-to-best

## Page 2: Project Drill-Down
- **S-curve chart:** cumulative Planned Value vs. Earned Value vs. Actual Cost over time, selected project
- **WBS phase table:** phase-level CPI/SPI, % complete, cost code
- **Variation order tracker:** count and value of variation orders by phase

## Page 3: Cost Forecast
- **Table:** EAC, ETC, VAC per project with `forecast_flag` conditional icon
- **Trend line:** portfolio-level forecast overrun trend if tracked over multiple snapshot dates

## Key DAX measures

```dax
Portfolio CPI =
DIVIDE(SUM(mart_project_evm[earned_value_eur]), SUM(mart_project_evm[actual_cost_eur]))

Portfolio SPI =
DIVIDE(SUM(mart_project_evm[earned_value_eur]), SUM(mart_project_evm[planned_value_eur]))

Forecast Overrun Flag =
VAR vac = SUM(cost_to_complete_forecast[vac_eur])
RETURN
    SWITCH(
        TRUE(),
        vac < -500000, "🔴 Escalate",
        vac < 0, "🟠 Monitor",
        "🟢 On Track"
    )

Cost Variance % =
DIVIDE(
    SUM(mart_project_evm[cost_variance_eur]),
    SUM(mart_project_evm[planned_value_eur])
)
```

## Data model
Star schema off `mart_project_evm` (fact) with `dim_project` (project_type, budget) and `dim_wbs_phase` — one-to-many from project to phase-level detail, matching how a planning department actually drills from portfolio → project → phase.
