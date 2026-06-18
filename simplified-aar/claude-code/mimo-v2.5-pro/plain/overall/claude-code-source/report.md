# AAR Claude Code Eval200 Report

Generated at: `2026-06-14T02:26:03+08:00`

## Current Kept Directories

- `claude-code/eval200-goal`
- `claude-code/eval200-plain`

These directories are the current deliverable results. They include later clean overlays on top of the openmap-local final JSONL; the `selected_source` field inside these directories is not a full provenance field for the earlier promptfix merge.

## Current Directory Results

| mode | count | correct | accuracy | returncodes | directory selected_source |
| --- | ---: | ---: | ---: | --- | --- |
| goal | 200 | 181 | 0.9050 | `{'0': 200}` | `{'baseline_selected_eval200': 198, 'clean_rerun_overlay': 2}` |
| plain | 200 | 169 | 0.8450 | `{'0': 200}` | `{'baseline_selected_eval200': 199, 'clean_rerun_overlay': 1}` |

## Provenance JSONL

| mode | provenance file | count | correct | source_set | overlay_source_file |
| --- | --- | ---: | ---: | --- | --- |
| goal | `openmap-local/claude_eval200_final_goal_runs.jsonl` | 200 | 181 | `{'eval50_fixed': 48, 'goal_fail29_promptfix': 29, 'eval150_fixed': 121, 'timeout_rerun_goal1800': 2}` | `{'none': 169, 'goal_fail29_promptfix_goal_runs.jsonl': 29, 'timeout_rerun_goal1800_goal_runs.jsonl': 2}` |
| plain | `openmap-local/claude_eval200_final_plain_runs.jsonl` | 200 | 169 | `{'eval50_fixed': 50, 'eval150_fixed': 149, 'timeout_rerun_plain1800': 1}` | `{'none': 199, 'timeout_rerun_plain1800_plain_runs.jsonl': 1}` |

## Later Clean Overlays vs Provenance JSONL

### goal
- `dag:medium-sample_101` current answer=5 correct=True rc=0 selected_source=`clean_rerun_overlay`; provenance answer=5 correct=True rc=1 source_set=`eval50_fixed`
- `dag:medium-sample_233` current answer=6 correct=True rc=0 selected_source=`clean_rerun_overlay`; provenance answer=6 correct=True rc=1 source_set=`eval50_fixed`

### plain
- `dag:extreme-sample_185` current answer=5 correct=False rc=0 selected_source=`clean_rerun_overlay`; provenance answer=None correct=False rc=1 source_set=`eval150_fixed`

## Goal Fail29 Promptfix

- Selection source: `openmap-local/claude_eval200_timeout_rerun_goal_runs.jsonl` failures, not timeout-only samples.
- Rerun count: `29`
- Old correctness: `{'False': 29}`
- New correctness: `{'False': 19, 'True': 10}`
- Rerun returncodes: `{'0': 29}`
- Improved false-to-true: `10`

## Bucket Accuracy

### goal
- `dag/easy`: 23/25 (0.9200)
- `dag/extreme`: 21/25 (0.8400)
- `dag/hard`: 21/25 (0.8400)
- `dag/medium`: 21/25 (0.8400)
- `linear/easy`: 25/25 (1.0000)
- `linear/extreme`: 20/25 (0.8000)
- `linear/hard`: 25/25 (1.0000)
- `linear/medium`: 25/25 (1.0000)

### plain
- `dag/easy`: 22/25 (0.8800)
- `dag/extreme`: 18/25 (0.7200)
- `dag/hard`: 19/25 (0.7600)
- `dag/medium`: 19/25 (0.7600)
- `linear/easy`: 23/25 (0.9200)
- `linear/extreme`: 20/25 (0.8000)
- `linear/hard`: 24/25 (0.9600)
- `linear/medium`: 24/25 (0.9600)

