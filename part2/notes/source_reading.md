# Part II Source Reading Notes

Studied repository: `https://github.com/borisbolliet/cmbagent_lg/tree/adaptive-planning`

Pinned local commit: `d7d0592a714e4cc01c97f1b77afdd57a208b18db`

Local source path: `external/cmbagent_lg/cmbagent_lg/adaptive_planning/`

## Reading Order

1. `graph.py`
2. `state.py`
3. `schemas.py`
4. `nodes.py`
5. `prompts.py`
6. `__init__.py`

## Graph Topology

Initial source pass:

- Upstream planning loop is not inside this graph. `graph.py` says the planning loop in `cmbagent_lg.planning` produces the initial `Plan`, and this graph consumes it (lines 10-11).
- Nodes: `execute_step`, `adaptive_review`, `replan_tail`, `merge_plan` (lines 31-36).
- Normal edges: `START -> execute_step`, `execute_step -> adaptive_review`, `replan_tail -> merge_plan` (lines 37-38 and 44).
- Conditional edges after review: `adaptive_review -> replan_tail`, `adaptive_review -> execute_step`, or `adaptive_review -> END` via `route_after_review` (lines 39-43).
- Conditional edges after merge: `merge_plan -> execute_step` or `merge_plan -> END` via `route_after_merge` (lines 45-49).
- Source docstring summary: `START -> execute_step -> adaptive_review`, optionally `replan_tail -> merge_plan`, then either back to `execute_step` or `END` (lines 1-14).

Resolved after reading `nodes.py` (`route_after_review` lines 140-150, `route_after_merge` lines 153-157). Both routers check conditions in order:

- `route_after_review` → `END` (checked FIRST, before any adaptation): (1) `step_outcomes[-1]["fulfilled"]` is falsy, i.e. the last step FAILED (lines 143-144); or (2) `step_index > len(plan.sub_tasks)`, i.e. the plan is exhausted (lines 145-146). Note: a failed step halts the whole run — adaptation never fires on failure, only on a fulfilled step.
- `route_after_review` → `replan_tail`: only if not halted above and `review.needs_adaptation` is True (lines 147-149). `needs_adaptation` is a pure LLM-set boolean (`schemas.py`), with no objective acceptance criterion.
- `route_after_review` → `execute_step` ("next step"): otherwise (not halted, `needs_adaptation` False) (line 150).
- `route_after_merge` → `END` only when `step_index > len(plan.sub_tasks)` (i.e. the merged tail left no remaining steps); otherwise → `execute_step` (lines 155-157). It does NOT separately check for failure or "invalid" state — only the step-index bound.

## State Threaded Through The Graph

Record exact source lines for:

- Plan representation:
- Current step/index:
- Completed step outputs:
- Revision/adaptive-review fields:
- Termination counters/guards:
- Fixed user/task context:

## Required Walkthrough Points

- What triggers a plan revision:
- What part of the plan may change:
- What is held fixed across revision:
- How execution resumes after revision:
- How the loop is guaranteed to terminate:

Known from `graph.py` docstring, to verify in node/state code:

- Only not-yet-executed steps may change; the completed prefix and outputs are held fixed (lines 12-14).

## Source-Grounded Observations

Use this section only for claims backed by inspected source.

- Observation:
  - Evidence:
  - Report relevance:

## Open Questions

- TODO
