select project_id, cost_code, wbs_phase, budget_line_eur, committed_cost_eur, actual_cost_eur, variation_order_count
from {{ source('raw', 'cost_transactions_procore_export') }}
