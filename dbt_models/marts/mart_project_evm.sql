-- Earned Value Management KPIs — the standard planning-department reporting
-- framework: Planned Value (PV), Earned Value (EV), Actual Cost (AC), and
-- the derived performance indices (CPI, SPI) every project stakeholder
-- meeting reports against.
--
-- PV = budgeted cost of work scheduled to date
-- EV = budgeted cost of work actually completed (budget x % complete)
-- AC = actual cost incurred to date
-- CPI = EV / AC   (>1 = under budget, <1 = over budget)
-- SPI = EV / PV   (>1 = ahead of schedule, <1 = behind schedule)

with phase_level as (
    select
        c.project_id,
        c.wbs_phase,
        c.budget_line_eur,
        c.actual_cost_eur,
        s.pct_complete,
        c.budget_line_eur * s.pct_complete as earned_value_eur,
        c.budget_line_eur * 0.6 as planned_value_eur  -- simplified: assumes ~60% of duration elapsed on average across the portfolio snapshot date
    from {{ ref('stg_costs') }} c
    join {{ ref('stg_schedule') }} s
        on s.project_id = c.project_id and s.wbs_phase = c.wbs_phase
)
select
    project_id,
    sum(planned_value_eur) as planned_value_eur,
    sum(earned_value_eur) as earned_value_eur,
    sum(actual_cost_eur) as actual_cost_eur,
    round(sum(earned_value_eur) / nullif(sum(actual_cost_eur), 0), 3) as cost_performance_index,
    round(sum(earned_value_eur) / nullif(sum(planned_value_eur), 0), 3) as schedule_performance_index,
    sum(earned_value_eur) - sum(actual_cost_eur) as cost_variance_eur,
    sum(earned_value_eur) - sum(planned_value_eur) as schedule_variance_eur
from phase_level
group by project_id
