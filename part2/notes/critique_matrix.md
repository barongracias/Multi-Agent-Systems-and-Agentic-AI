# Part II Critique And Improvement Matrix

Use this as the source of truth before writing II.2 and II.3. Every problem must be argued from inspected source and lecture concepts.

| Problem / limitation | Source evidence | Planning/control concept | Failure mode | Proposed improvement | Trade-off |
|---|---|---|---|---|---|
| P1: adaptive revision proposes without critiquing | `replan_tail` reuses planner only (nodes.py:99-110); `merge_plan` splices immediately (nodes.py:116-125); upstream is a propose-critique loop (planning/graph.py, "Compiled propose-critique graph") | propose-critique pair (lecturer's intended design); quality gate on plan edits | an unreviewed replan can drop/corrupt still-needed steps with nothing to catch it — the mid-run edits have no gate while the initial plan does | reuse the existing `plan_reviewer` to critique `new_tail` between `replan_tail` and `merge_plan`, looping a few rounds | extra LLM call(s)/latency per revision |
| P2: a failed step halts instead of adapting | `route_after_review` returns END when last outcome not `fulfilled` (nodes.py:143-144), checked before `needs_adaptation` (147-149) | closed-loop adaptation / failure recovery | adaptation fires only after SUCCESS; one recoverable failure aborts an otherwise-good plan (the case adaptation is most needed) | route a non-`fulfilled` outcome to `replan_tail` (or a repair node) instead of END | loop risk on an unfixable step → pair with a bounded retry/abort budget |
| P3: unconstrained replan — silent truncation, no step budget | replanner prompt omits `maximum_number_of_steps_in_plan` that upstream planner/reviewer are prompted to respect (planner.yaml:26, plan_reviewer.yaml:43); routing keys only on `needs_adaptation` (nodes.py:148), so True + empty recs still rewrites (prompts.py:52); empty `new_tail` -> `route_after_merge` END (nodes.py:155-157) | bounded planning; safe completion vs silent failure | plan churn / oversize tail; remaining work silently dropped and reported as a clean finish | pass max-steps to the replanner; validate `new_tail` (require recs when adapting; empty tail = explicit `task_complete`, not silent END) | extra validation; may reject a legitimately empty tail |
| P4: control loop myopic, unbudgeted, wastefully unconditional | single LLM bool, no acceptance criterion (schemas.py; nodes.py:147-149; prompts.py:18-20); reviewer sees only last step (prompts.py:24-34) vs replanner all (nodes.py:94); `adaptive_history` unused (nodes.py:127-134) vs caps elsewhere (context.py:34,76); review runs every step (graph.py:38) then often discarded; summary/outcome DESYNC on unsupported-agent path (deep_research/nodes.py:199-202) | decision-agent quality; bounded control; cheap-guard-before-expensive-call; state consistency | drift/thrashing with no guard; wasted LLM calls; decisions on stale/partial/desynced state | symmetric reviewer context; structured acceptance signal; read `adaptive_history` to cap; make review conditional (skip on fail/exhausted); fix the desync | larger prompts/cost; over-tight budget/trigger suppresses a needed revision |

**Correct aspect worth keeping (state for balance):** the splice indexing is sound — `merge_plan` preserves the executed prefix structurally (not via the LLM) and leaves `step_index`, so execution resumes exactly at the first new-tail step (nodes.py:121-125).

Note: P3 and P4 are source-verified additions. For the 2-page Part II, Baron may keep the strongest 3-4 or merge P3/P4.

## Candidate Problem Types To Check

- Revision trigger too permissive or too weak.
- Replanning lacks a stable objective or acceptance criterion.
- State carried across revision is insufficient, inconsistent, or too verbose.
- Termination relies on brittle counters rather than verifiable progress.
- Adaptive revisions can invalidate prior work or ignore execution evidence.
- Planner/reviewer roles are not independent enough to catch failures.
- Cost/latency grows sharply because review occurs too often.

Do not include these in the report unless the source inspection supports them.

## Candidate Improvement Shape

For each selected problem:

- Change:
- Why it addresses the problem:
- What it trades off:
- New failure mode introduced:
