select project_id, wbs_phase, baseline_start_week, baseline_finish_week, pct_complete, task_status
from {{ source('raw', 'schedule_tasks_p6export') }}
