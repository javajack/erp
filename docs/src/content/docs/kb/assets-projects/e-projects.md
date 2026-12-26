---
title: "Projects and timesheets"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (6,479 lines of logic in 63 files). **344 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This area tracks work and its money. A Project groups a tree of Tasks, a team, progress reporting and cost, revenue and budget figures. A Timesheet records time spent on tasks and activities, prices it for billing and costing, and feeds the Sales Invoice. Rates come from Activity Cost and Activity Type. The package posts nothing to the general or stock ledgers; it reads them.

Rules are in `rules/E-PROJECTS.jsonl` and are cited here by id.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Activity Cost | Hourly cost and billing rate for an employee and activity, or a default for an activity | activity type, employee, two rates | Activity Type, Employee | plain master ([E-PROJECTS-001](/kb/rules/e-projects-1/#e-projects-001), [E-PROJECTS-002](/kb/rules/e-projects-1/#e-projects-002), [E-PROJECTS-231](/kb/rules/e-projects-2/#e-projects-231)) |
| Activity Type | Kind of work time is tracked against | unique name, default rates, disabled | used by Activity Cost and time logs | disabled ([E-PROJECTS-004](/kb/rules/e-projects-1/#e-projects-004), [E-PROJECTS-302](/kb/rules/e-projects-3/#e-projects-302)) |
| Project | A piece of work with team, plan, progress and money | status, percent complete method, dates, totals, users | Customer, Sales Order, Project Type, Project Template, Company | not submittable ([E-PROJECTS-016](/kb/rules/e-projects-1/#e-projects-016) to [E-PROJECTS-022](/kb/rules/e-projects-1/#e-projects-022)) |
| Project User | A person with access to a project | user, welcome flag, view flags | child of Project and Project Update | child row ([E-PROJECTS-014](/kb/rules/e-projects-1/#e-projects-014)) |
| Project Template | Named set of tasks used to start projects | tasks, project type, disabled | Task through rows | disabled ([E-PROJECTS-007](/kb/rules/e-projects-1/#e-projects-007)) |
| Project Template Task | One template row | task, subject | child of Project Template | child row ([E-PROJECTS-009](/kb/rules/e-projects-1/#e-projects-009)) |
| Project Type | Grouping of projects | name, description | Project, Project Template | External cannot be deleted ([E-PROJECTS-010](/kb/rules/e-projects-1/#e-projects-010), [E-PROJECTS-225](/kb/rules/e-projects-2/#e-projects-225)) |
| Project Update | A progress request and the replies to it | project, sent flag, date, time, users | Project, Project User | submittable ([E-PROJECTS-012](/kb/rules/e-projects-1/#e-projects-012)) |
| Projects Settings | One settings record | two overlap switches, invoice timesheet fetch | read by Timesheet and Sales Invoice | single ([E-PROJECTS-015](/kb/rules/e-projects-1/#e-projects-015)) |
| Task | A unit of work in a tree | subject, project, parent, status, dates, weight, progress, dependencies, totals | Project, Task, Task Type, Issue | tree, status driven ([E-PROJECTS-024](/kb/rules/e-projects-1/#e-projects-024) to [E-PROJECTS-028](/kb/rules/e-projects-1/#e-projects-028)) |
| Task Depends On | A predecessor of a task | task, subject, project | child of Task | child row ([E-PROJECTS-030](/kb/rules/e-projects-1/#e-projects-030)) |
| Dependent Task | A child table with a single task link | task | Task | child row ([E-PROJECTS-006](/kb/rules/e-projects-1/#e-projects-006)) |
| Task Type | Grouping of tasks with a default weight | name, weight | Task | plain master ([E-PROJECTS-031](/kb/rules/e-projects-1/#e-projects-031)) |
| Timesheet | Time logs of a person, priced | employee, currency, exchange rate, totals, status | Employee, Customer, Project, Sales Invoice | submittable ([E-PROJECTS-033](/kb/rules/e-projects-1/#e-projects-033) to [E-PROJECTS-036](/kb/rules/e-projects-1/#e-projects-036)) |
| Timesheet Detail | One time log | activity, times, hours, billable flag, rates, amounts, invoice link | child of Timesheet; Task, Project | child row ([E-PROJECTS-038](/kb/rules/e-projects-1/#e-projects-038) to [E-PROJECTS-040](/kb/rules/e-projects-1/#e-projects-040)) |

Permissions by role are in [E-PROJECTS-003](/kb/rules/e-projects-1/#e-projects-003), [E-PROJECTS-005](/kb/rules/e-projects-1/#e-projects-005), [E-PROJECTS-008](/kb/rules/e-projects-1/#e-projects-008), [E-PROJECTS-011](/kb/rules/e-projects-1/#e-projects-011), [E-PROJECTS-013](/kb/rules/e-projects-1/#e-projects-013), [E-PROJECTS-023](/kb/rules/e-projects-1/#e-projects-023), [E-PROJECTS-029](/kb/rules/e-projects-1/#e-projects-029), [E-PROJECTS-032](/kb/rules/e-projects-1/#e-projects-032) and [E-PROJECTS-037](/kb/rules/e-projects-1/#e-projects-037). Costing rates and row amounts sit at a higher permission level ([E-PROJECTS-039](/kb/rules/e-projects-1/#e-projects-039), [E-PROJECTS-132](/kb/rules/e-projects-2/#e-projects-132)).

## Lifecycle and states

**Project** has no submit step. Status is Open, On hold, Completed or Cancelled ([E-PROJECTS-017](/kb/rules/e-projects-1/#e-projects-017)).
- For methods other than Manual, saving a project that is not On hold or Cancelled sets Completed when percent complete is 100 and Open otherwise ([E-PROJECTS-166](/kb/rules/e-projects-2/#e-projects-166)).
- Setting an existing, non-manual project to Completed by hand while percent complete is below 100 is refused ([E-PROJECTS-167](/kb/rules/e-projects-2/#e-projects-167)). A manual project set to Completed is forced to 100 percent instead, and its status is never changed automatically ([E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163)).
- A project set to Completed with no tasks becomes Manual at 100 percent ([E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163)).
- "Set Project Status" moves the project and all its tasks to Completed or Cancelled ([E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193), [E-PROJECTS-194](/kb/rules/e-projects-2/#e-projects-194), [E-PROJECTS-062](/kb/rules/e-projects-1/#e-projects-062)). Task and project validations still run, so any task can stop the whole change ([E-PROJECTS-340](/kb/rules/e-projects-3/#e-projects-340)).
- Deleting a project unlinks its Sales Orders ([E-PROJECTS-161](/kb/rules/e-projects-2/#e-projects-161)).

**Task** status is Open, Working, Pending Review, Overdue, Template, Completed or Cancelled ([E-PROJECTS-025](/kb/rules/e-projects-1/#e-projects-025)).
- Template tasks are forced to Template; an Overdue that is not really overdue reverts to Working or Open ([E-PROJECTS-241](/kb/rules/e-projects-2/#e-projects-241)).
- Completing needs all predecessors Completed or Cancelled, fills the completion date and closes assignments ([E-PROJECTS-242](/kb/rules/e-projects-2/#e-projects-242), [E-PROJECTS-243](/kb/rules/e-projects-2/#e-projects-243)).
- Reopening clears completion data ([E-PROJECTS-244](/kb/rules/e-projects-3/#e-projects-244)). Finished tasks lose their assignments ([E-PROJECTS-256](/kb/rules/e-projects-3/#e-projects-256)).
- Overdue is set by a daily job ([E-PROJECTS-268](/kb/rules/e-projects-3/#e-projects-268), [E-PROJECTS-269](/kb/rules/e-projects-3/#e-projects-269)).
- Time logs move a task between Open, Working and Completed, but never out of Completed or Cancelled ([E-PROJECTS-295](/kb/rules/e-projects-3/#e-projects-295)).

**Timesheet** follows Draft, Submitted, Cancelled, with derived Partially Billed, Billed and Completed; a header `sales_invoice` gives Completed even on a cancelled document, and the status is computed before the percent billed of the same save ([E-PROJECTS-290](/kb/rules/e-projects-3/#e-projects-290)). The HR application replaces these status rules. Discarding a draft sets Cancelled ([E-PROJECTS-282](/kb/rules/e-projects-3/#e-projects-282)). Cancelling a Sales Invoice unlinks its time logs and recalculates ([E-PROJECTS-307](/kb/rules/e-projects-3/#e-projects-307)). Payslip is a status option that other code may set ([E-PROJECTS-035](/kb/rules/e-projects-1/#e-projects-035)).

A submitted Timesheet is not fully revalidated when edited, so header totals, percent billed and status stay as they were ([E-PROJECTS-283](/kb/rules/e-projects-3/#e-projects-283), [E-PROJECTS-284](/kb/rules/e-projects-3/#e-projects-284)).

**Project Update** is created by the reminder job with `sent` 0 and marked 1 after the daily summary email ([E-PROJECTS-182](/kb/rules/e-projects-2/#e-projects-182), [E-PROJECTS-186](/kb/rules/e-projects-2/#e-projects-186)).

## Main flows

### Create a project from a template
1. Choose a template that is not disabled ([E-PROJECTS-152](/kb/rules/e-projects-2/#e-projects-152)). The template itself must contain only template tasks, respect parent durations and include all dependencies ([E-PROJECTS-224](/kb/rules/e-projects-2/#e-projects-224), [E-PROJECTS-226](/kb/rules/e-projects-2/#e-projects-226)).
2. After insert, tasks are generated if none exist yet ([E-PROJECTS-160](/kb/rules/e-projects-2/#e-projects-160), [E-PROJECTS-153](/kb/rules/e-projects-2/#e-projects-153)), copying task fields ([E-PROJECTS-154](/kb/rules/e-projects-2/#e-projects-154)). A start date or project type defaulted at this point appears not to be saved ([E-PROJECTS-153](/kb/rules/e-projects-2/#e-projects-153)).
3. Dates are offsets from the expected start, pushed past holidays ([E-PROJECTS-155](/kb/rules/e-projects-2/#e-projects-155), [E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195)).
4. Parents are linked first and group end dates extended ([E-PROJECTS-156](/kb/rules/e-projects-2/#e-projects-156), [E-PROJECTS-157](/kb/rules/e-projects-2/#e-projects-157)), then dependencies are copied ([E-PROJECTS-158](/kb/rules/e-projects-2/#e-projects-158)) and holiday-shifted successors rescheduled ([E-PROJECTS-159](/kb/rules/e-projects-2/#e-projects-159)).
5. A linked Sales Order is updated, and users are shared and invited ([E-PROJECTS-160](/kb/rules/e-projects-2/#e-projects-160), [E-PROJECTS-172](/kb/rules/e-projects-2/#e-projects-172), [E-PROJECTS-173](/kb/rules/e-projects-2/#e-projects-173)).

### Save a project
The order is template check, access changes, welcome mail, costing, percent complete, date order ([E-PROJECTS-151](/kb/rules/e-projects-2/#e-projects-151)). Task and Timesheet events refresh a project without running validation ([E-PROJECTS-168](/kb/rules/e-projects-2/#e-projects-168), [E-PROJECTS-257](/kb/rules/e-projects-3/#e-projects-257), [E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294)).

### Duplicate a project
The caller-sent document is copied with every value, including status, progress, customer and Sales Order (which is re-linked to the copy). The new name becomes `project_name`; the record name comes from the naming series. The source is copied without a template, tasks are copied in tree order and dependencies re-pointed, then the template link restored ([E-PROJECTS-188](/kb/rules/e-projects-2/#e-projects-188), [E-PROJECTS-189](/kb/rules/e-projects-2/#e-projects-189)). Renaming a project rewrites a matching `copied_from` ([E-PROJECTS-162](/kb/rules/e-projects-2/#e-projects-162)).

### Save and update a task
1. Checks run in a fixed order ([E-PROJECTS-233](/kb/rules/e-projects-2/#e-projects-233)): parent project inheritance ([E-PROJECTS-250](/kb/rules/e-projects-3/#e-projects-250)), group conversion ([E-PROJECTS-248](/kb/rules/e-projects-3/#e-projects-248), [E-PROJECTS-252](/kb/rules/e-projects-3/#e-projects-252)), default end date ([E-PROJECTS-236](/kb/rules/e-projects-2/#e-projects-236)), dates ([E-PROJECTS-234](/kb/rules/e-projects-2/#e-projects-234), [E-PROJECTS-237](/kb/rules/e-projects-2/#e-projects-237) to [E-PROJECTS-240](/kb/rules/e-projects-2/#e-projects-240)), progress and status ([E-PROJECTS-241](/kb/rules/e-projects-2/#e-projects-241) to [E-PROJECTS-244](/kb/rules/e-projects-3/#e-projects-244)), dependency text ([E-PROJECTS-254](/kb/rules/e-projects-3/#e-projects-254)), template relations ([E-PROJECTS-245](/kb/rules/e-projects-3/#e-projects-245)), completion date ([E-PROJECTS-246](/kb/rules/e-projects-3/#e-projects-246)), default weight ([E-PROJECTS-235](/kb/rules/e-projects-2/#e-projects-235)), parent is a group and not completed ([E-PROJECTS-247](/kb/rules/e-projects-3/#e-projects-247), [E-PROJECTS-253](/kb/rules/e-projects-3/#e-projects-253)), access ([E-PROJECTS-251](/kb/rules/e-projects-3/#e-projects-251), [E-PROJECTS-264](/kb/rules/e-projects-3/#e-projects-264)).
2. After saving ([E-PROJECTS-255](/kb/rules/e-projects-3/#e-projects-255)): tree update, cycle check ([E-PROJECTS-258](/kb/rules/e-projects-3/#e-projects-258)), leave old parent ([E-PROJECTS-266](/kb/rules/e-projects-3/#e-projects-266)), reschedule dependents ([E-PROJECTS-259](/kb/rules/e-projects-3/#e-projects-259) to [E-PROJECTS-262](/kb/rules/e-projects-3/#e-projects-262)), refresh projects ([E-PROJECTS-257](/kb/rules/e-projects-3/#e-projects-257)), clear assignments ([E-PROJECTS-256](/kb/rules/e-projects-3/#e-projects-256)), join new parent's dependencies ([E-PROJECTS-265](/kb/rules/e-projects-3/#e-projects-265)).
3. Deleting is refused when children exist ([E-PROJECTS-267](/kb/rules/e-projects-3/#e-projects-267)).

Rescheduled dependents are saved with the permission setting of the original save, so a user who may not write a dependent fails the whole change ([E-PROJECTS-260](/kb/rules/e-projects-3/#e-projects-260)). A parent gets its child added to its dependencies with the user's own permissions ([E-PROJECTS-265](/kb/rules/e-projects-3/#e-projects-265)).

### Record time
1. Enter rows by hand or with the timer ([E-PROJECTS-079](/kb/rules/e-projects-1/#e-projects-079) to [E-PROJECTS-081](/kb/rules/e-projects-1/#e-projects-081)); the browser derives hours, project and billable hours ([E-PROJECTS-082](/kb/rules/e-projects-1/#e-projects-082) to [E-PROJECTS-084](/kb/rules/e-projects-1/#e-projects-084)) and rates ([E-PROJECTS-087](/kb/rules/e-projects-1/#e-projects-087) to [E-PROJECTS-089](/kb/rules/e-projects-1/#e-projects-089)).
2. On save ([E-PROJECTS-278](/kb/rules/e-projects-3/#e-projects-278)): status, user and dates ([E-PROJECTS-290](/kb/rules/e-projects-3/#e-projects-290), [E-PROJECTS-291](/kb/rules/e-projects-3/#e-projects-291)), missing start times ([E-PROJECTS-296](/kb/rules/e-projects-3/#e-projects-296)), date checks ([E-PROJECTS-297](/kb/rules/e-projects-3/#e-projects-297)), hours and billing hours ([E-PROJECTS-286](/kb/rules/e-projects-3/#e-projects-286), [E-PROJECTS-287](/kb/rules/e-projects-3/#e-projects-287), [E-PROJECTS-356](/kb/rules/e-projects-3/#e-projects-356), [E-PROJECTS-362](/kb/rules/e-projects-3/#e-projects-362); the hour checks of the previous step see the hours as sent, [E-PROJECTS-357](/kb/rules/e-projects-3/#e-projects-357)), then per row the end time ([E-PROJECTS-299](/kb/rules/e-projects-3/#e-projects-299)), overlap, project inherited from the task and project and activity checks ([E-PROJECTS-298](/kb/rules/e-projects-3/#e-projects-298) to [E-PROJECTS-304](/kb/rules/e-projects-3/#e-projects-304)), access ([E-PROJECTS-285](/kb/rules/e-projects-3/#e-projects-285)), cancelled tasks ([E-PROJECTS-281](/kb/rules/e-projects-3/#e-projects-281)), exchange rate ([E-PROJECTS-279](/kb/rules/e-projects-3/#e-projects-279)), rates and amounts ([E-PROJECTS-305](/kb/rules/e-projects-3/#e-projects-305), [E-PROJECTS-306](/kb/rules/e-projects-3/#e-projects-306)), totals ([E-PROJECTS-288](/kb/rules/e-projects-3/#e-projects-288), [E-PROJECTS-289](/kb/rules/e-projects-3/#e-projects-289)).
3. Submit needs a non-zero exchange rate and complete rows ([E-PROJECTS-280](/kb/rules/e-projects-3/#e-projects-280), [E-PROJECTS-293](/kb/rules/e-projects-3/#e-projects-293)), then updates tasks and projects ([E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294), [E-PROJECTS-263](/kb/rules/e-projects-3/#e-projects-263), [E-PROJECTS-295](/kb/rules/e-projects-3/#e-projects-295)).
4. Changes after submit are access-checked and revalidated when they affect totals ([E-PROJECTS-283](/kb/rules/e-projects-3/#e-projects-283), [E-PROJECTS-284](/kb/rules/e-projects-3/#e-projects-284)).
5. Cancel refuses edits to the rows and updates tasks and projects ([E-PROJECTS-292](/kb/rules/e-projects-3/#e-projects-292)).

### Bill time
A Timesheet with unbilled billable hours can produce an unsaved Sales Invoice ([E-PROJECTS-312](/kb/rules/e-projects-3/#e-projects-312)). The form offers the button only on a submitted one ([E-PROJECTS-078](/kb/rules/e-projects-1/#e-projects-078)), but the method itself does not check the status. Amounts are copied in the Timesheet currency without conversion, and the item rate is the unrounded average of the unbilled amount over the unbilled hours. Sales Invoice code also pulls unbilled logs and rates ([E-PROJECTS-308](/kb/rules/e-projects-3/#e-projects-308) to [E-PROJECTS-310](/kb/rules/e-projects-3/#e-projects-310), [E-PROJECTS-350](/kb/rules/e-projects-3/#e-projects-350)). Partly billed timesheets are not offered by the invoice picker ([E-PROJECTS-351](/kb/rules/e-projects-3/#e-projects-351)).

### Collect progress
Projects with progress collection on and status Open ([E-PROJECTS-178](/kb/rules/e-projects-2/#e-projects-178)) are asked by email on their frequency ([E-PROJECTS-179](/kb/rules/e-projects-2/#e-projects-179) to [E-PROJECTS-182](/kb/rules/e-projects-2/#e-projects-182)); replies are matched and stored ([E-PROJECTS-183](/kb/rules/e-projects-2/#e-projects-183) to [E-PROJECTS-185](/kb/rules/e-projects-2/#e-projects-185)); a summary follows the next day ([E-PROJECTS-186](/kb/rules/e-projects-2/#e-projects-186)).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Percent complete | Count of Completed or Cancelled tasks, or weighted progress; 100 only when nothing is unfinished, else capped at 99.99 | [E-PROJECTS-164](/kb/rules/e-projects-2/#e-projects-164), [E-PROJECTS-165](/kb/rules/e-projects-2/#e-projects-165) |
| Project time totals | Submitted time logs: dates, hours, base costing and billing amounts | [E-PROJECTS-169](/kb/rules/e-projects-2/#e-projects-169) |
| Purchase, sales, billed, material | From booked documents | [E-PROJECTS-170](/kb/rules/e-projects-2/#e-projects-170), [E-PROJECTS-143](/kb/rules/e-projects-2/#e-projects-143) to [E-PROJECTS-147](/kb/rules/e-projects-2/#e-projects-147), [E-PROJECTS-149](/kb/rules/e-projects-2/#e-projects-149) |
| Gross margin | Billed less labour, purchases and materials; expense claims excluded | [E-PROJECTS-171](/kb/rules/e-projects-2/#e-projects-171) |
| Task totals | From submitted time logs | [E-PROJECTS-263](/kb/rules/e-projects-3/#e-projects-263) |
| Row duration | Seconds between the times over 3600, rounded to 6 decimals | [E-PROJECTS-286](/kb/rules/e-projects-3/#e-projects-286), [E-PROJECTS-356](/kb/rules/e-projects-3/#e-projects-356) |
| Billing hours | 0 when not billable; else the hours, unless a different value was entered | [E-PROJECTS-287](/kb/rules/e-projects-3/#e-projects-287), [E-PROJECTS-084](/kb/rules/e-projects-1/#e-projects-084) |
| Time log amounts | Rate times billing hours (billing) or hours (costing), not rounded; base values at the exchange rate, rounded to field precision | [E-PROJECTS-306](/kb/rules/e-projects-3/#e-projects-306), [E-PROJECTS-085](/kb/rules/e-projects-1/#e-projects-085) |
| Rate lookup | Employee activity cost, then default activity cost, then activity type; the first record wins even with zero rates; converted from the global default currency, unrounded | [E-PROJECTS-314](/kb/rules/e-projects-3/#e-projects-314) |
| Timesheet totals and percent billed | Billed amounts over billable amounts, else hours | [E-PROJECTS-288](/kb/rules/e-projects-3/#e-projects-288), [E-PROJECTS-289](/kb/rules/e-projects-3/#e-projects-289), [E-PROJECTS-086](/kb/rules/e-projects-1/#e-projects-086) |
| Exchange rate | 1 for company currency; an existing rate is kept except 0 or 1, which are looked up | [E-PROJECTS-279](/kb/rules/e-projects-3/#e-projects-279), [E-PROJECTS-089](/kb/rules/e-projects-1/#e-projects-089) |
| Invoice rate from a timesheet | Unbilled amount over unbilled hours | [E-PROJECTS-312](/kb/rules/e-projects-3/#e-projects-312) |
| Overlap detection | Strictly inside or covering; touching is allowed | [E-PROJECTS-304](/kb/rules/e-projects-3/#e-projects-304) |
| Holiday-aware task dates | Forward one day while a holiday | [E-PROJECTS-155](/kb/rules/e-projects-2/#e-projects-155) |
| Rescheduling | Successor starts the day after; weekends and holidays ignored | [E-PROJECTS-260](/kb/rules/e-projects-3/#e-projects-260) to [E-PROJECTS-262](/kb/rules/e-projects-3/#e-projects-262) |
| Costing tab forecast, health, margins | Cost scaled by percent complete for running projects | [E-PROJECTS-126](/kb/rules/e-projects-2/#e-projects-126), [E-PROJECTS-133](/kb/rules/e-projects-2/#e-projects-133) to [E-PROJECTS-136](/kb/rules/e-projects-2/#e-projects-136) |
| Cost sources | Labour, purchases and materials, expense claims with HR | [E-PROJECTS-127](/kb/rules/e-projects-2/#e-projects-127), [E-PROJECTS-142](/kb/rules/e-projects-2/#e-projects-142), [E-PROJECTS-148](/kb/rules/e-projects-2/#e-projects-148) |
| Accounts view | Actuals, commitments, monthly series | [E-PROJECTS-097](/kb/rules/e-projects-1/#e-projects-097) to [E-PROJECTS-104](/kb/rules/e-projects-1/#e-projects-104), [E-PROJECTS-337](/kb/rules/e-projects-3/#e-projects-337), [E-PROJECTS-338](/kb/rules/e-projects-3/#e-projects-338) |
| Budget control | Distribution, spend, exceeded checks, status | [E-PROJECTS-105](/kb/rules/e-projects-1/#e-projects-105) to [E-PROJECTS-107](/kb/rules/e-projects-1/#e-projects-107), [E-PROJECTS-113](/kb/rules/e-projects-1/#e-projects-113) to [E-PROJECTS-116](/kb/rules/e-projects-1/#e-projects-116) |
| Budget periods dialog | Even split with remainder on the last period, 2 decimals | [E-PROJECTS-066](/kb/rules/e-projects-1/#e-projects-066), [E-PROJECTS-119](/kb/rules/e-projects-1/#e-projects-119), [E-PROJECTS-120](/kb/rules/e-projects-1/#e-projects-120) to [E-PROJECTS-123](/kb/rules/e-projects-1/#e-projects-123) |
| Labour drivers and rate gaps | Grouped hours and cost; unpriced hours share | [E-PROJECTS-137](/kb/rules/e-projects-2/#e-projects-137) to [E-PROJECTS-141](/kb/rules/e-projects-2/#e-projects-141) |
| Overview figures | Due dates, blocked tasks, weights, time axis, gap | [E-PROJECTS-202](/kb/rules/e-projects-2/#e-projects-202) to [E-PROJECTS-223](/kb/rules/e-projects-2/#e-projects-223) |

## Ledger postings

The package writes no general, stock, payment, tax, leave or loan ledger entries. It reads ledger entries for costing and budgets ([E-PROJECTS-095](/kb/rules/e-projects-1/#e-projects-095), [E-PROJECTS-100](/kb/rules/e-projects-1/#e-projects-100), [E-PROJECTS-145](/kb/rules/e-projects-2/#e-projects-145)). The values it stores on projects when purchases or stock movements happen are in [E-PROJECTS-196](/kb/rules/e-projects-2/#e-projects-196) and [E-PROJECTS-197](/kb/rules/e-projects-2/#e-projects-197); these are stored totals, not ledger rows.

| Stored value updated | When | Rules |
|---|---|---|
| Project purchase cost and margin | Purchase Invoice and Landed Cost Voucher submit or cancel, if Buying Settings update frequency is Each Transaction | [E-PROJECTS-196](/kb/rules/e-projects-2/#e-projects-196) |
| Project material cost and margin | Stock movements and valuation reposts | [E-PROJECTS-197](/kb/rules/e-projects-2/#e-projects-197) |

## Validations by document

| Document | Refusals | Rules |
|---|---|---|
| Activity Cost | second record for the same employee and activity, or second default | [E-PROJECTS-231](/kb/rules/e-projects-2/#e-projects-231) |
| Project | disabled template newly chosen; manual percent outside 0 to 100; hand completion below 100; date order | [E-PROJECTS-152](/kb/rules/e-projects-2/#e-projects-152), [E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163), [E-PROJECTS-167](/kb/rules/e-projects-2/#e-projects-167), [E-PROJECTS-151](/kb/rules/e-projects-2/#e-projects-151) |
| Project duplicate, status, task list | unsaved source, same name, missing permission; status other than Completed or Cancelled; bad sort | [E-PROJECTS-188](/kb/rules/e-projects-2/#e-projects-188), [E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193), [E-PROJECTS-191](/kb/rules/e-projects-2/#e-projects-191) |
| Holiday lookup | company without a default holiday list | [E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195) |
| Project budget | disallowed action or stage; wrong number of amounts; amounts or percentages off by more than 0.10; no fiscal year; total mismatch over 0.01 in the browser; and the ordinary Budget refusals (amount not positive, overlapping budget, wrong account, spend already above the amount) | [E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117), [E-PROJECTS-119](/kb/rules/e-projects-1/#e-projects-119), [E-PROJECTS-121](/kb/rules/e-projects-1/#e-projects-121), [E-PROJECTS-066](/kb/rules/e-projects-1/#e-projects-066), [E-PROJECTS-335](/kb/rules/e-projects-3/#e-projects-335) |
| Project estimate (browser) | amount of zero or less | [E-PROJECTS-063](/kb/rules/e-projects-1/#e-projects-063) |
| Project Template | non-template task, ends after parent, missing dependency | [E-PROJECTS-224](/kb/rules/e-projects-2/#e-projects-224), [E-PROJECTS-226](/kb/rules/e-projects-2/#e-projects-226) |
| Project Type | deleting External | [E-PROJECTS-225](/kb/rules/e-projects-2/#e-projects-225) |
| Task | dates against parent, children and project (refuse or warn) | [E-PROJECTS-237](/kb/rules/e-projects-2/#e-projects-237) to [E-PROJECTS-240](/kb/rules/e-projects-2/#e-projects-240) |
| Task | predecessor open on completion; progress range; future completion date | [E-PROJECTS-242](/kb/rules/e-projects-2/#e-projects-242), [E-PROJECTS-243](/kb/rules/e-projects-2/#e-projects-243), [E-PROJECTS-246](/kb/rules/e-projects-3/#e-projects-246) |
| Task | template relations; parent not a group; group with children; children or parent in another project | [E-PROJECTS-245](/kb/rules/e-projects-3/#e-projects-245), [E-PROJECTS-247](/kb/rules/e-projects-3/#e-projects-247), [E-PROJECTS-248](/kb/rules/e-projects-3/#e-projects-248), [E-PROJECTS-250](/kb/rules/e-projects-3/#e-projects-250), [E-PROJECTS-252](/kb/rules/e-projects-3/#e-projects-252) |
| Task | open task under completed parent; circular dependency; web access; project access; delete with children | [E-PROJECTS-253](/kb/rules/e-projects-3/#e-projects-253), [E-PROJECTS-258](/kb/rules/e-projects-3/#e-projects-258), [E-PROJECTS-264](/kb/rules/e-projects-3/#e-projects-264), [E-PROJECTS-251](/kb/rules/e-projects-3/#e-projects-251), [E-PROJECTS-267](/kb/rules/e-projects-3/#e-projects-267) |
| Timesheet | no exchange rate at submit; cancelled task; rows changed during cancel; mandatory row fields | [E-PROJECTS-280](/kb/rules/e-projects-3/#e-projects-280), [E-PROJECTS-281](/kb/rules/e-projects-3/#e-projects-281), [E-PROJECTS-292](/kb/rules/e-projects-3/#e-projects-292), [E-PROJECTS-293](/kb/rules/e-projects-3/#e-projects-293) |
| Timesheet rows | negative hours or end before start; project mismatch; disabled activity; overlap; no permission on task or project | [E-PROJECTS-297](/kb/rules/e-projects-3/#e-projects-297), [E-PROJECTS-301](/kb/rules/e-projects-3/#e-projects-301), [E-PROJECTS-302](/kb/rules/e-projects-3/#e-projects-302), [E-PROJECTS-303](/kb/rules/e-projects-3/#e-projects-303), [E-PROJECTS-285](/kb/rules/e-projects-3/#e-projects-285) |
| Timesheet rows (warning only) | billing hours above worked hours, rows with both times only | [E-PROJECTS-362](/kb/rules/e-projects-3/#e-projects-362) |
| Timesheet submit or cancel | a task that would become Completed still has an open predecessor | [E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294) |
| Task from the web form | no write access to the project and not a project user | [E-PROJECTS-264](/kb/rules/e-projects-3/#e-projects-264) |
| Sales Invoice from timesheet | no billable hours, or all billed | [E-PROJECTS-312](/kb/rules/e-projects-3/#e-projects-312) |
| Rate lookup | permissions; missing exchange rate | [E-PROJECTS-313](/kb/rules/e-projects-3/#e-projects-313), [E-PROJECTS-314](/kb/rules/e-projects-3/#e-projects-314) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Projects Settings `ignore_user_time_overlap` | Skips the per-user overlap check | [E-PROJECTS-303](/kb/rules/e-projects-3/#e-projects-303) |
| Projects Settings `ignore_employee_time_overlap` | Skips the per-employee overlap check | [E-PROJECTS-303](/kb/rules/e-projects-3/#e-projects-303) |
| Projects Settings `fetch_timesheet_in_sales_invoice` | Sales Invoice fetches timesheets when a project is chosen (behaviour lives outside this package) | [E-PROJECTS-015](/kb/rules/e-projects-1/#e-projects-015) |
| Selling Settings `sales_update_frequency` | Daily (default) refreshes every day, Monthly on day 1 only, Each Transaction skips the job | [E-PROJECTS-187](/kb/rules/e-projects-2/#e-projects-187) |
| Buying Settings `project_update_frequency` | Purchase cost is refreshed on submit and cancel only for Each Transaction (default) | [E-PROJECTS-196](/kb/rules/e-projects-2/#e-projects-196) |
| Accounts Settings `allow_stale`, `stale_days`; Currency Exchange Settings `disabled` | Which stored exchange rate a Timesheet may use, and whether an external provider is asked | [E-PROJECTS-279](/kb/rules/e-projects-3/#e-projects-279) |
| HR application installed | Adds expense claim cost, replaces Timesheet status rules, adds dashboard entries | [E-PROJECTS-127](/kb/rules/e-projects-2/#e-projects-127), [E-PROJECTS-148](/kb/rules/e-projects-2/#e-projects-148), [E-PROJECTS-229](/kb/rules/e-projects-2/#e-projects-229) |
| Company `default_holiday_list` | Fallback holiday list | [E-PROJECTS-155](/kb/rules/e-projects-2/#e-projects-155), [E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195) |
| Project `percent_complete_method` | How progress is derived | [E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163) to [E-PROJECTS-166](/kb/rules/e-projects-2/#e-projects-166) |
| Project `collect_progress` and schedule fields | Progress request emails | [E-PROJECTS-021](/kb/rules/e-projects-1/#e-projects-021), [E-PROJECTS-178](/kb/rules/e-projects-2/#e-projects-178) to [E-PROJECTS-180](/kb/rules/e-projects-2/#e-projects-180) |
| Project `holiday_list` | Task scheduling and reminder suppression | [E-PROJECTS-155](/kb/rules/e-projects-2/#e-projects-155), [E-PROJECTS-182](/kb/rules/e-projects-2/#e-projects-182) |
| Timesheet Billing Summary `include_draft_timesheets` | Adds drafts to the report | [E-PROJECTS-328](/kb/rules/e-projects-3/#e-projects-328) |

## Scheduled and background work

| Schedule | Work | Rules |
|---|---|---|
| hourly | Hourly progress requests | [E-PROJECTS-179](/kb/rules/e-projects-2/#e-projects-179) |
| hourly maintenance | Daily, twice daily and weekly requests; collect replies | [E-PROJECTS-180](/kb/rules/e-projects-2/#e-projects-180), [E-PROJECTS-181](/kb/rules/e-projects-2/#e-projects-181), [E-PROJECTS-184](/kb/rules/e-projects-2/#e-projects-184) |
| daily maintenance | Send yesterday's summaries | [E-PROJECTS-186](/kb/rules/e-projects-2/#e-projects-186) |
| daily maintenance | Refresh all non-cancelled projects, subject to the sales frequency | [E-PROJECTS-187](/kb/rules/e-projects-2/#e-projects-187) |
| daily maintenance | Mark tasks overdue | [E-PROJECTS-269](/kb/rules/e-projects-3/#e-projects-269) |

The daily project refresh has no error isolation: a refusal on one project stops the rest ([E-PROJECTS-187](/kb/rules/e-projects-2/#e-projects-187)). The Project Update module's own `daily_reminder` has no scheduler entry ([E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_project_costing` | Costing tab figures | [E-PROJECTS-125](/kb/rules/e-projects-2/#e-projects-125) to [E-PROJECTS-136](/kb/rules/e-projects-2/#e-projects-136) |
| `get_project_invoices` | Page of billed invoices | [E-PROJECTS-110](/kb/rules/e-projects-1/#e-projects-110), [E-PROJECTS-108](/kb/rules/e-projects-1/#e-projects-108) |
| `get_project_accounts` | Accounts view | [E-PROJECTS-094](/kb/rules/e-projects-1/#e-projects-094), [E-PROJECTS-096](/kb/rules/e-projects-1/#e-projects-096) |
| `get_ledger_entries` | Ledger page for a project | [E-PROJECTS-095](/kb/rules/e-projects-1/#e-projects-095) |
| `create_project_budget` | Create and submit a budget | [E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117) to [E-PROJECTS-120](/kb/rules/e-projects-1/#e-projects-120) |
| `get_budget_defaults` | Fiscal year defaults | [E-PROJECTS-121](/kb/rules/e-projects-1/#e-projects-121), [E-PROJECTS-122](/kb/rules/e-projects-1/#e-projects-122) |
| `get_budget_periods` | Periods for custom distribution | [E-PROJECTS-123](/kb/rules/e-projects-1/#e-projects-123) |
| `get_project_budgets` | List budgets | [E-PROJECTS-124](/kb/rules/e-projects-2/#e-projects-124) |
| `get_project_overview` | Overview tab | [E-PROJECTS-199](/kb/rules/e-projects-2/#e-projects-199) to [E-PROJECTS-223](/kb/rules/e-projects-2/#e-projects-223) |
| `get_users_for_project` | Member picker | [E-PROJECTS-176](/kb/rules/e-projects-2/#e-projects-176) |
| `get_cost_center_name` | Project cost center; used by sales forms to fill item cost centers | [E-PROJECTS-177](/kb/rules/e-projects-2/#e-projects-177), [E-PROJECTS-342](/kb/rules/e-projects-3/#e-projects-342) |
| `create_duplicate_project` | Duplicate with tasks | [E-PROJECTS-188](/kb/rules/e-projects-2/#e-projects-188) |
| `create_kanban_board_if_not_exists` | Board for a project | [E-PROJECTS-190](/kb/rules/e-projects-2/#e-projects-190) |
| `get_project_tasks` | Task list | [E-PROJECTS-191](/kb/rules/e-projects-2/#e-projects-191), [E-PROJECTS-192](/kb/rules/e-projects-2/#e-projects-192) |
| `set_project_status` | Close or cancel project and tasks | [E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193) |
| `update_costing_and_billing` | Manual cost refresh | [E-PROJECTS-198](/kb/rules/e-projects-2/#e-projects-198) |
| `daily_reminder` (Project Update) | Summary reminder, Projects Manager only | [E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227), [E-PROJECTS-228](/kb/rules/e-projects-2/#e-projects-228) |
| `check_if_child_exists` | Children of a task | [E-PROJECTS-270](/kb/rules/e-projects-3/#e-projects-270) |
| `get_project` | Project search of the task module (not used by the Task form) | [E-PROJECTS-271](/kb/rules/e-projects-3/#e-projects-271) |
| `set_multiple_status` | Bulk task status | [E-PROJECTS-272](/kb/rules/e-projects-3/#e-projects-272) |
| `make_timesheet` | Timesheet from a task | [E-PROJECTS-273](/kb/rules/e-projects-3/#e-projects-273) |
| `get_children`, `add_node`, `add_multiple_tasks` | Task tree | [E-PROJECTS-274](/kb/rules/e-projects-3/#e-projects-274) to [E-PROJECTS-276](/kb/rules/e-projects-3/#e-projects-276), [E-PROJECTS-346](/kb/rules/e-projects-3/#e-projects-346) |
| `get_projectwise_timesheet_data` | Unbilled logs | [E-PROJECTS-308](/kb/rules/e-projects-3/#e-projects-308) |
| `get_timesheet_detail_rate` | Converted log amount | [E-PROJECTS-309](/kb/rules/e-projects-3/#e-projects-309) |
| `get_timesheet` | Timesheet picker | [E-PROJECTS-310](/kb/rules/e-projects-3/#e-projects-310) |
| `get_timesheet_data` | Billable figures (no caller found) | [E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311) |
| `make_sales_invoice` | Invoice from timesheet | [E-PROJECTS-312](/kb/rules/e-projects-3/#e-projects-312) |
| `get_activity_cost` | Rates for a row | [E-PROJECTS-313](/kb/rules/e-projects-3/#e-projects-313), [E-PROJECTS-314](/kb/rules/e-projects-3/#e-projects-314) |
| `get_events` | Calendar events | [E-PROJECTS-315](/kb/rules/e-projects-3/#e-projects-315) |
| `query_task` | Task link search | [E-PROJECTS-331](/kb/rules/e-projects-3/#e-projects-331) |

## User interface behaviour that exists only in the browser

- Project form: quick-create related documents, pickers, panels, buttons, status and duplicate dialogs, estimate dialog, budget list and add-budget dialog ([E-PROJECTS-053](/kb/rules/e-projects-1/#e-projects-053) to [E-PROJECTS-056](/kb/rules/e-projects-1/#e-projects-056), [E-PROJECTS-061](/kb/rules/e-projects-1/#e-projects-061) to [E-PROJECTS-066](/kb/rules/e-projects-1/#e-projects-066)); list indicator ([E-PROJECTS-067](/kb/rules/e-projects-1/#e-projects-067)).
- Project Tasks tab: listing, inline edits, dialog that saves only changes ([E-PROJECTS-057](/kb/rules/e-projects-1/#e-projects-057) to [E-PROJECTS-060](/kb/rules/e-projects-1/#e-projects-060)).
- Project Template picker ([E-PROJECTS-068](/kb/rules/e-projects-1/#e-projects-068)); Project Update browser naming ([E-PROJECTS-069](/kb/rules/e-projects-1/#e-projects-069)); Activity Type labels ([E-PROJECTS-070](/kb/rules/e-projects-1/#e-projects-070)).
- Task form, list, calendar, Kanban and tree ([E-PROJECTS-071](/kb/rules/e-projects-1/#e-projects-071) to [E-PROJECTS-075](/kb/rules/e-projects-1/#e-projects-075)).
- Timesheet form pickers, defaults, invoice button, timer, row calculations, calendar and list ([E-PROJECTS-076](/kb/rules/e-projects-1/#e-projects-076) to [E-PROJECTS-090](/kb/rules/e-projects-1/#e-projects-090)).

## India-specific behaviour

No rule in this package is specific to India.

## Portal, search and dashboards

Website portal lists of projects and timesheets ([E-PROJECTS-048](/kb/rules/e-projects-1/#e-projects-048), [E-PROJECTS-175](/kb/rules/e-projects-2/#e-projects-175), [E-PROJECTS-316](/kb/rules/e-projects-3/#e-projects-316)), the Task web form ([E-PROJECTS-332](/kb/rules/e-projects-3/#e-projects-332), [E-PROJECTS-333](/kb/rules/e-projects-3/#e-projects-333)), portal timesheet access ([E-PROJECTS-354](/kb/rules/e-projects-3/#e-projects-354)), project timeline and activity summary ([E-PROJECTS-150](/kb/rules/e-projects-2/#e-projects-150), [E-PROJECTS-174](/kb/rules/e-projects-2/#e-projects-174)), dashboard links ([E-PROJECTS-229](/kb/rules/e-projects-2/#e-projects-229), [E-PROJECTS-230](/kb/rules/e-projects-2/#e-projects-230), [E-PROJECTS-277](/kb/rules/e-projects-3/#e-projects-277)), task indexes ([E-PROJECTS-277](/kb/rules/e-projects-3/#e-projects-277)) and the customer name helper ([E-PROJECTS-232](/kb/rules/e-projects-2/#e-projects-232)).

## Reports

### Daily Timesheet Summary
Answers what time was logged in a period. Filters: from and to date, default today ([E-PROJECTS-091](/kb/rules/e-projects-1/#e-projects-091)); a From Date after the To Date is refused; only submitted timesheets the user may see, with `from_time` inside the whole days given ([E-PROJECTS-317](/kb/rules/e-projects-3/#e-projects-317)). Columns: timesheet, employee, employee name, from time, to time, hours, activity type, task, project, status. Each value is the stored row value; ordered by timesheet name ([E-PROJECTS-318](/kb/rules/e-projects-3/#e-projects-318)).

### Delayed Tasks Summary
Answers which tasks are late and by how much. Filters: project, date range, priority, status ([E-PROJECTS-091](/kb/rules/e-projects-1/#e-projects-091), [E-PROJECTS-320](/kb/rules/e-projects-3/#e-projects-320)). Template and Cancelled tasks are left out; rows sort by delay, largest first. Columns: task, subject, project, status, priority, progress, expected start, expected end, completed on (actual end), delay in days. Delay is completion (or today) less expected end, and 0 for some cases ([E-PROJECTS-319](/kb/rules/e-projects-3/#e-projects-319)). Chart: delayed against on track ([E-PROJECTS-321](/kb/rules/e-projects-3/#e-projects-321)).

### Project Summary
Answers the progress of projects. Filters: company, active flag, status, type, priority ([E-PROJECTS-092](/kb/rules/e-projects-1/#e-projects-092)). Columns: project, name, type, status, total tasks, tasks completed, tasks overdue, completion, start date, end date. Counts come from tasks by status, with no permission filter ([E-PROJECTS-322](/kb/rules/e-projects-3/#e-projects-322)). Chart and header figures: [E-PROJECTS-323](/kb/rules/e-projects-3/#e-projects-323).

### Project wise Stock Tracking
Answers the stock value bought, issued and delivered per project. No filters ([E-PROJECTS-092](/kb/rules/e-projects-1/#e-projects-092)). Columns: project, purchased, issued and delivered cost, name, status, company, customer, project value (the estimate), start date, completion date ([E-PROJECTS-324](/kb/rules/e-projects-3/#e-projects-324)). Figures: [E-PROJECTS-325](/kb/rules/e-projects-3/#e-projects-325), [E-PROJECTS-326](/kb/rules/e-projects-3/#e-projects-326), [E-PROJECTS-327](/kb/rules/e-projects-3/#e-projects-327).

### Timesheet Billing Summary
Answers hours and billable amounts by employee, project or date. Filters: employee, project, dates defaulting to last month, grouping, drafts ([E-PROJECTS-093](/kb/rules/e-projects-1/#e-projects-093)). Columns: date, project, employee, timesheet, working hours, billing hours, billing amount in company currency ([E-PROJECTS-328](/kb/rules/e-projects-3/#e-projects-328), [E-PROJECTS-329](/kb/rules/e-projects-3/#e-projects-329)). A second user-permission filter drops rows after reading ([E-PROJECTS-355](/kb/rules/e-projects-3/#e-projects-355)). Totals are computed from the remaining ungrouped rows ([E-PROJECTS-330](/kb/rules/e-projects-3/#e-projects-330), [E-PROJECTS-052](/kb/rules/e-projects-1/#e-projects-052)). There is no company filter.

Who may run each report is in [E-PROJECTS-334](/kb/rules/e-projects-3/#e-projects-334).

### Project dashboard tabs
- Costing tab: cost, billing, forecast, drivers, reports and access flags ([E-PROJECTS-046](/kb/rules/e-projects-1/#e-projects-046), [E-PROJECTS-125](/kb/rules/e-projects-2/#e-projects-125) to [E-PROJECTS-141](/kb/rules/e-projects-2/#e-projects-141)).
- Billing card: sales orders and invoices with list filters ([E-PROJECTS-108](/kb/rules/e-projects-1/#e-projects-108) to [E-PROJECTS-112](/kb/rules/e-projects-1/#e-projects-112)).
- Accounts view: per-account actual, commitment and budget, with a monthly series ([E-PROJECTS-041](/kb/rules/e-projects-1/#e-projects-041), [E-PROJECTS-094](/kb/rules/e-projects-1/#e-projects-094) to [E-PROJECTS-107](/kb/rules/e-projects-1/#e-projects-107), [E-PROJECTS-113](/kb/rules/e-projects-1/#e-projects-113) to [E-PROJECTS-116](/kb/rules/e-projects-1/#e-projects-116), [E-PROJECTS-337](/kb/rules/e-projects-3/#e-projects-337), [E-PROJECTS-338](/kb/rules/e-projects-3/#e-projects-338)).
- Budgets: stages, checks, creation and listing ([E-PROJECTS-043](/kb/rules/e-projects-1/#e-projects-043), [E-PROJECTS-044](/kb/rules/e-projects-1/#e-projects-044), [E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117) to [E-PROJECTS-124](/kb/rules/e-projects-2/#e-projects-124), [E-PROJECTS-335](/kb/rules/e-projects-3/#e-projects-335)).
- Overview tab: summary, attention list, statistics, outcome, profitability, breakdowns, planned against completed, unbilled time ([E-PROJECTS-049](/kb/rules/e-projects-1/#e-projects-049), [E-PROJECTS-050](/kb/rules/e-projects-1/#e-projects-050), [E-PROJECTS-199](/kb/rules/e-projects-2/#e-projects-199) to [E-PROJECTS-223](/kb/rules/e-projects-2/#e-projects-223)).

## Porting notes

Framework assumptions:
- Document status (draft, submitted, cancelled), event order, tree maintenance, naming series, sharing, assignments, permission filtering and date range checks are supplied by the framework; its source is outside this tree ([E-PROJECTS-151](/kb/rules/e-projects-2/#e-projects-151), [E-PROJECTS-234](/kb/rules/e-projects-2/#e-projects-234)).
- Many internal saves ignore permissions ([E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193), [E-PROJECTS-266](/kb/rules/e-projects-3/#e-projects-266), [E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294)), so access is checked explicitly beforehand ([E-PROJECTS-251](/kb/rules/e-projects-3/#e-projects-251), [E-PROJECTS-285](/kb/rules/e-projects-3/#e-projects-285)).
- Recalculations that bypass validation write stored totals directly ([E-PROJECTS-168](/kb/rules/e-projects-2/#e-projects-168), [E-PROJECTS-198](/kb/rules/e-projects-2/#e-projects-198), [E-PROJECTS-268](/kb/rules/e-projects-3/#e-projects-268), [E-PROJECTS-307](/kb/rules/e-projects-3/#e-projects-307)).

Concurrency and performance:
- Purchase and material refreshes lock each project row ([E-PROJECTS-196](/kb/rules/e-projects-2/#e-projects-196), [E-PROJECTS-197](/kb/rules/e-projects-2/#e-projects-197)); other recalculations show no lock in the cited code.
- The daily refresh saves every non-cancelled project ([E-PROJECTS-187](/kb/rules/e-projects-2/#e-projects-187)); the reminder method processes all projects and users without limit ([E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227), [E-PROJECTS-228](/kb/rules/e-projects-2/#e-projects-228)); the overview reads all tasks of a project ([E-PROJECTS-201](/kb/rules/e-projects-2/#e-projects-201)).
- Reposting processes voucher numbers in batches of 1000 ([E-PROJECTS-197](/kb/rules/e-projects-2/#e-projects-197)).
- A dashboard section that fails is logged and returned empty rather than failing the request ([E-PROJECTS-125](/kb/rules/e-projects-2/#e-projects-125), [E-PROJECTS-199](/kb/rules/e-projects-2/#e-projects-199)).
- Portal project listing filters by customer link and skips record permissions ([E-PROJECTS-175](/kb/rules/e-projects-2/#e-projects-175)).

Fragile areas and likely defects to decide on before re-implementing:
- The reminder email checks for any holiday today, and ignores project status and frequency ([E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227)).
- Purchase cost subtracts capitalised landed cost even before the goods are consumed ([E-PROJECTS-143](/kb/rules/e-projects-2/#e-projects-143)).
- The billable figures method reads an amount key its query does not return ([E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311)).
- Budget status treats an exceeded Warn or Ignore check like any other overrun ([E-PROJECTS-116](/kb/rules/e-projects-1/#e-projects-116)).
- Task dates defaulted from a template are not stored on the project ([E-PROJECTS-153](/kb/rules/e-projects-2/#e-projects-153)).
- A Timesheet made from a task starts with the hours already logged, so saving it unchanged counts them twice ([E-PROJECTS-273](/kb/rules/e-projects-3/#e-projects-273)).
- A non-billable time log can keep a non-zero base billing rate ([E-PROJECTS-288](/kb/rules/e-projects-3/#e-projects-288), [E-PROJECTS-306](/kb/rules/e-projects-3/#e-projects-306)).
- Converting a log amount for an invoice uses today's rate ([E-PROJECTS-309](/kb/rules/e-projects-3/#e-projects-309), [E-PROJECTS-350](/kb/rules/e-projects-3/#e-projects-350)).
- The unbilled-time card can add amounts of different company currencies under one label ([E-PROJECTS-222](/kb/rules/e-projects-2/#e-projects-222)).
- Planned against completed counts open-task progress for an empty method, unlike percent complete ([E-PROJECTS-218](/kb/rules/e-projects-2/#e-projects-218)).
- Deleting a task does not renumber the tree ([E-PROJECTS-267](/kb/rules/e-projects-3/#e-projects-267)).
- The portal invoice column combines two fields with a logical OR ([E-PROJECTS-316](/kb/rules/e-projects-3/#e-projects-316)).
- The cycle check expands only 15 entries each way, so longer cycles pass ([E-PROJECTS-258](/kb/rules/e-projects-3/#e-projects-258)); a cycle can make the bulk status ordering fail ([E-PROJECTS-194](/kb/rules/e-projects-2/#e-projects-194)).
- The dependency text skips a name contained in an earlier one ([E-PROJECTS-254](/kb/rules/e-projects-3/#e-projects-254)).
- The browser uses a different naming series for Project Update than the definition ([E-PROJECTS-069](/kb/rules/e-projects-1/#e-projects-069), [E-PROJECTS-012](/kb/rules/e-projects-1/#e-projects-012)).
- Stored project margin excludes expense claims ([E-PROJECTS-171](/kb/rules/e-projects-2/#e-projects-171)) while the costing tab includes them ([E-PROJECTS-127](/kb/rules/e-projects-2/#e-projects-127)).
- The report Project wise Stock Tracking applies no permission filtering ([E-PROJECTS-324](/kb/rules/e-projects-3/#e-projects-324)); Project Summary counts tasks without it ([E-PROJECTS-322](/kb/rules/e-projects-3/#e-projects-322)).

## Open questions
- Whether the naming series set by the browser or the definition option applies to Project Updates created by other means ([E-PROJECTS-069](/kb/rules/e-projects-1/#e-projects-069)).
- The exact comparison and message of the framework date range check ([E-PROJECTS-151](/kb/rules/e-projects-2/#e-projects-151), [E-PROJECTS-234](/kb/rules/e-projects-2/#e-projects-234)).
- The customer name helper reads a field the Task definition does not have, and no caller was found ([E-PROJECTS-232](/kb/rules/e-projects-2/#e-projects-232)).
- No caller was found for the changed-row helper ([E-PROJECTS-249](/kb/rules/e-projects-3/#e-projects-249)).
- The timesheet billable figures method reads `billing_amt`, which its query does not select ([E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311)).
- How the Task web form's Closed status is treated on save ([E-PROJECTS-333](/kb/rules/e-projects-3/#e-projects-333)).
- How the calendar's project filter is resolved against Timesheet ([E-PROJECTS-315](/kb/rules/e-projects-3/#e-projects-315)).
- No caller of `get_project`, `get_timesheet_data` or the holiday list lookup, and no scheduler entry for the Project Update reminder ([E-PROJECTS-271](/kb/rules/e-projects-3/#e-projects-271), [E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311), [E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195), [E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227)).
- No code that fills `copied_from` ([E-PROJECTS-162](/kb/rules/e-projects-2/#e-projects-162)) and no consumer of `activity_summary` ([E-PROJECTS-150](/kb/rules/e-projects-2/#e-projects-150)).
- What a `page_length` of 0 returns from the ledger page ([E-PROJECTS-095](/kb/rules/e-projects-1/#e-projects-095)) and how an empty hourly window time is read ([E-PROJECTS-179](/kb/rules/e-projects-2/#e-projects-179)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-projects-1/) | E-PROJECTS-001 to E-PROJECTS-123 |
| [Part 2](/kb/rules/e-projects-2/) | E-PROJECTS-124 to E-PROJECTS-243 |
| [Part 3](/kb/rules/e-projects-3/) | E-PROJECTS-244 to E-PROJECTS-362 |
