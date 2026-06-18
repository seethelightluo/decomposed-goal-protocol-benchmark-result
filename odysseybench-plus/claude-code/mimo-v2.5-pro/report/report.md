# OdysseyBench Claude Code Report

Generated at: `2026-06-14T17:26:39+08:00`

Scoring script: `claude-code/score_odyssey_runs.py`.
This uses the current path-tolerant scoring rule: if an expected path is wrong
but the required text/file exists elsewhere in the sample workspace, the sample
is given the verification opportunity.

## Source Runs

| split | plain run | goal run |
| --- | --- | --- |
| first50 | `full-plus-plain-20260613-200629` | `full-plus-goal-20260613-200629` |
| tail250 | `full-plus-plain-tail250-20260613-232720` | `full-plus-goal-tail250-20260613-232720` |

All four source summaries are complete:

| run | rows | status |
| --- | ---: | --- |
| `full-plus-plain-20260613-200629` | 50/50 | `{'ok': 50}` |
| `full-plus-goal-20260613-200629` | 50/50 | `{'ok': 50}` |
| `full-plus-plain-tail250-20260613-232720` | 250/250 | `{'ok': 250}` |
| `full-plus-goal-tail250-20260613-232720` | 250/250 | `{'ok': 250}` |

## Accuracy

| version | first50 | tail250 | full300 |
| --- | ---: | ---: | ---: |
| plain | 39/50 = 78.0% | 153/250 = 61.2% | 192/300 = 64.0% |
| goal | 46/50 = 92.0% | 150/250 = 60.0% | 196/300 = 65.3% |

## Layer Accuracy

| layer | plain | goal |
| --- | ---: | ---: |
| 1 | 70/93 = 75.3% | 76/93 = 81.7% |
| 2 | 66/95 = 69.5% | 63/95 = 66.3% |
| 3 | 56/112 = 50.0% | 57/112 = 50.9% |

## Wrong-Question Diff

| bucket | count |
| --- | ---: |
| common wrong | 78 |
| plain wrong, goal right | 30 |
| goal wrong, plain right | 26 |

Goal mainly improves layer 1 and is slightly ahead overall, but it loses some
layer 2 samples relative to plain.

## Path Repairs Used By Scorer

| version | repaired samples |
| --- | --- |
| plain | `3-14/1`, `3-21/0`, `3-40/0`, `3-46/0`, `3-49/0`, `3-80/0` |
| goal | `2-41/2`, `3-13/0`, `3-14/1`, `3-40/0`, `3-46/0`, `3-49/0`, `3-80/0` |
