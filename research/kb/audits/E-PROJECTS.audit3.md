# E-PROJECTS audit 3

Date: 2026-12-26. Independent read of the cited code; nothing under sources/ was run.

## Counts

Rules judged: 30

By verdict: {"faithful":28,"inaccurate":1,"incomplete":1}

By severity: {"none":28,"medium":1,"low":1}

Dispositions sampled: 0. Functions checked: 4; behaviours found missing: 0.

## High-severity findings

None.

## Pattern

The two findings concern context around the cited lines rather than the lines themselves: the framework lifecycle (a value assigned in a post-save hook is not stored, E-PROJECTS-300) and a caller-side condition (E-PROJECTS-214). Other rules that cite on_update_after_submit (for example E-PROJECTS-299, not judged here) may be worth checking for the same persistence issue.

## All non-faithful rules

- E-PROJECTS-300 (inaccurate, medium): On a draft save the fill is stored. On a submitted timesheet set_project runs from on_update_after_submit (timesheet.py 138-141), which Frappe calls after the database write (frappe/model/document.py run_post_save_methods, lines 1803-1804; before_update_after_submit does not set it). The filled project is used by the checks in memory but is not saved, and update_task_and_project (line 140) has already run without it.
- E-PROJECTS-214 (incomplete, low): The outcome logic matches, but the rule says every task of the project without stating that the breakdown exists only for Completed or Cancelled projects (project_overview.py line 125-126) and that the task set is the non-template tasks the user can read (lines 373-395; E-PROJECTS-201).
