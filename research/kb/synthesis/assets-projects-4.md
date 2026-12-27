---
title: "Fixed assets and projects (part 4)"
description: "Projects, tasks, timesheets, project costing, budgets and reports."
sidebar:
  order: 113
---

Part 4 covers projects, tasks, timesheets, project costing and budgets. These packages post nothing to the general or stock ledgers; they read them and keep stored totals on projects and tasks.

## Requirements: masters and permissions

### AST-R-101 Activity types and rates
An activity type has a unique name, default costing and billing rates and a disabled flag. (E-PROJECTS-004, E-PROJECTS-070) An activity cost holds hourly costing and billing rates (default 0) for an activity type and optionally an employee; its title is employee and activity type; only one record may exist per employee and activity type, and one default without employee per activity type. (E-PROJECTS-001, E-PROJECTS-002, E-PROJECTS-231)

### AST-R-102 Project, task and timesheet record shapes
| Record | Shape | Rules |
|---|---|---|
| Project | not submittable; numbered series; unique name; company mandatory; status Open, On hold, Completed, Cancelled; priority Low, Medium, High | (E-PROJECTS-016, E-PROJECTS-017) |
| Project progress fields | method Manual, Task Completion (default), Task Progress, Task Weight; actual dates and hours read-only | (E-PROJECTS-018) |
| Project access and money | customer, sales order, user list (restricted level); estimate entered, all other totals read-only | (E-PROJECTS-019, E-PROJECTS-020) |
| Project progress collection | off by default; Hourly, Twice Daily, Daily, Weekly with their times; subject and message required when on | (E-PROJECTS-021) |
| Project user, template, template task, type | | (E-PROJECTS-014, E-PROJECTS-007, E-PROJECTS-009, E-PROJECTS-010) |
| Task | tree; status Open, Working, Pending Review, Overdue, Template, Completed, Cancelled; priority to Urgent | (E-PROJECTS-024, E-PROJECTS-025) |
| Task planning, actuals, template fields | expected times, weight not negative, progress percentage; actuals read-only; completion fields | (E-PROJECTS-026, E-PROJECTS-027, E-PROJECTS-028) |
| Task dependency row, type, dependent row | | (E-PROJECTS-030, E-PROJECTS-031, E-PROJECTS-006) |
| Timesheet and totals | submittable; numbered series; status incl. Partially Billed, Billed, Payslip | (E-PROJECTS-033, E-PROJECTS-034, E-PROJECTS-035, E-PROJECTS-036) |
| Time log | activity, times, hours, billable, rates and amounts, task, project, invoice link | (E-PROJECTS-038, E-PROJECTS-039, E-PROJECTS-040) |
| Project update | submittable; sent flag; users list | (E-PROJECTS-012) |
| Settings | two overlap switches and invoice timesheet fetch, all off | (E-PROJECTS-015) |
| Dashboard panels | computed only, no stored data | (E-PROJECTS-022) |

### AST-R-103 Permissions by role
The system must enforce these role rights (roles are those of the source; map them to the new role model).

| Record | Rights | Rules |
|---|---|---|
| Activity cost | Projects User: full | (E-PROJECTS-003) |
| Activity type | System and HR Manager full; Projects User no delete; Employee read | (E-PROJECTS-005) |
| Project | Projects Manager full including restricted fields; Projects User the same without export and without the restricted fields; Desk User read and report on the restricted fields; other listed roles select | (E-PROJECTS-023) |
| Project template | System Manager full; Projects Manager no delete; Projects User read | (E-PROJECTS-008) |
| Project type | managers full; Projects User read | (E-PROJECTS-011) |
| Project update | Projects User create, write, submit, delete | (E-PROJECTS-013) |
| Task | Projects User and HR Manager manage; others select | (E-PROJECTS-029) |
| Task type | managers manage; Projects User read | (E-PROJECTS-032) |
| Timesheet | Projects, Manufacturing, Accounts, HR users and HR Manager may submit and cancel; HR User without delete; Employee create, read and write only; only Accounts User may read and write billing hours, rates and amounts | (E-PROJECTS-037) |

### AST-R-104 Rates lookup
Rates come from the activity cost of employee and activity type, else the default activity cost, else the activity type. In a currency other than the global default they are converted at the transaction date rate; a missing or zero exchange rate is refused, as is an unknown currency. Stored rates are amounts in the global default currency; a conversion is not rounded and, without a transaction date, uses the current date; the first record found is used even when its rates are zero. (E-PROJECTS-314) The lookup needs timesheet read, and select on the activity type and, when given, the employee; a missing activity type is refused. (E-PROJECTS-313) A form fetches rates for each activity, rereads them when the employee changes and drops stale replies. (E-PROJECTS-088) The start date used is the earliest row time, else today. (E-PROJECTS-087)

## Requirements: projects

### AST-R-105 Save sequence
Saving a project must: check the template; for existing projects only, adjust user access (a new project gets it after insert); send welcome mail; recalculate costing, then percent complete and status; then refuse an expected end before the expected start and an actual end before the actual start (the recalculated actual dates). Equal dates pass, and a check is skipped when either date is empty. (E-PROJECTS-151) A newly chosen disabled template is refused (an unchanged one disabled later is accepted). (E-PROJECTS-152) The project type named External cannot be deleted. (E-PROJECTS-225)

### AST-R-106 Percent complete
No tasks: 0. Task Completion (or no method): tasks Completed or Cancelled / all tasks × 100. Task Progress and Task Weight: weighted average progress, Completed and Cancelled counting 100; weights are task weights only for Task Weight with a non-zero total, else 1. The result is 100 only when nothing counted is unfinished, else min(round(value, 2), 99.99). It is recalculated for Cancelled and On hold projects too. In the weighted methods a task is unfinished only when its weight is non-zero and its progress below 100, so an open task at 100 counts as finished and an unfinished task of zero weight does not hold the project open. (E-PROJECTS-164, E-PROJECTS-165)

### AST-R-107 Completion and status
- A project set to Completed with no tasks becomes Manual at 100. With Manual, a Completed project is 100, otherwise a value outside 0 to 100 is refused, and no other derivation happens. (E-PROJECTS-163)
- An existing non-manual project not yet Completed cannot be set Completed while percent is below 100. (E-PROJECTS-167)
- Unless Cancelled or On hold, a non-manual project is Completed at exactly 100 and Open otherwise, so a Completed project reopens when its tasks are no longer all done, and a new project saved as Completed with unfinished tasks is set to Open without refusal. (E-PROJECTS-166)

### AST-R-108 Create tasks from a template
After insert, when the project has a template and no task names it: a blank start becomes today and a blank project type comes from the template (both used for the run but not stored), one task per template row is created (status Open, subject, description, weight, type, issue, group flag, colour, priority, expected hours, milestone, source template task), with the user's permissions and the normal task validations. (E-PROJECTS-153, E-PROJECTS-154)

1. Start = first non-holiday on or after project start + template offset days; end = first non-holiday on or after start + duration days; holidays from the project list, else the company list; only full-day holidays move a date, days inside the duration are calendar days, and with neither list no date moves. (E-PROJECTS-155)
2. Set all parent links before dependencies, first extending a parent (recursively upward) to cover the child's end. A task whose template parent was not copied gets no parent. (E-PROJECTS-156, E-PROJECTS-157)
3. Copy dependencies among the copied tasks, skipping missing predecessors. (E-PROJECTS-158)
4. Reschedule dependents of tasks whose dates differ from plain template arithmetic, whether a holiday or a group extension moved them. (E-PROJECTS-159)

A separate default-list lookup, which uses the given company (with none given, the default company, else the first) and refuses a company without a list, has no caller and does not apply to task dates. (E-PROJECTS-195)

### AST-R-109 Template rules
Every listed task must be a template task; when its parent is also listed, start + duration must not exceed the parent's. (E-PROJECTS-226) All dependencies of listed tasks must be listed. (E-PROJECTS-224) For a template task, parent and predecessors must be templates. (E-PROJECTS-245) The picker offers only template tasks. (E-PROJECTS-068)

### AST-R-110 After creation, access and sharing
After creation: create template tasks, link a named sales order to the project and recompute the sales total, grant users access. The order's project is overwritten without the order's validations; changing the sales order on a later save does not repeat this. (E-PROJECTS-160) Each new enabled user with an email is invited once (flag set only then). (E-PROJECTS-172) All listed users get a share on creation; later, removed users lose it and added ones gain it. The share grants read only, and it is refused unless the saving user may share the project. (E-PROJECTS-173) Deleting a project clears the project link in the header of its sales orders, whatever their status; item rows are not changed. (E-PROJECTS-161)

### AST-R-111 Project status action
Setting status needs write on the project and accepts only Completed or Cancelled: every task not already there is set, predecessors first, with rescheduling off and permissions ignored, then the project. (E-PROJECTS-193) The order is topological over the affected tasks only, and a circular dependency makes the change fail. (E-PROJECTS-194) The form offers it with confirmation. (E-PROJECTS-062)

- Each task still passes the normal task validations and can stop the whole operation; the project is then saved with the user's permissions and full validation. For a non-manual project, Completed is refused when the recalculated percent is below 100 and the project was not already Completed; Cancelled is kept. (E-PROJECTS-340)

### AST-R-112 Duplicate a project
Needs read on a saved source and a different name. Copy the project with the new name and no template (so no template tasks), copy tasks, then restore the template link. All field values are kept, including status, percent complete, customer and sales order (so that order is linked to the copy); the new name becomes the project name, while the record gets a new number from the series. (E-PROJECTS-188) Tasks are copied parents first, parents re-pointed (blank if not copied), dependencies restored to copies where they exist, else to the original. Task status, progress and actual figures are copied too, and inserts use the user's permissions and task validations. (E-PROJECTS-189) Renaming a project rewrites its own copy-of value only when that equals its old name; copy-of values on other projects are not updated. (E-PROJECTS-162)

### AST-R-113 Refresh of stored totals
Task and timesheet events recalculate percent complete and costing and write directly without project validation; a timesheet then also saves each affected project ignoring permissions, which does run validation. (E-PROJECTS-168) A manual refresh (write permission) recalculates costing and material cost but not percent or status. (E-PROJECTS-198) A daily job saves every non-cancelled project, unless the sales update frequency is each transaction, or monthly and today is not day 1. The save reruns validation (material cost is not recalculated), and a refusal on one project stops the rest. (E-PROJECTS-187)

### AST-R-114 Stored project totals
| Total | Definition | Rules |
|---|---|---|
| Actual start, end, hours, costing, billable | earliest and latest times and sums of base costing and billing amounts over submitted time logs; empty when there are no rows, not rounded; then purchase, sales, billed, margin (not material) | (E-PROJECTS-169) |
| Purchase, sales, billed, material | from the booked-document calculations below | (E-PROJECTS-170) |
| Gross margin | billed − (timesheet costing + purchase cost + material cost); percent = margin / billed × 100, 0 if billed is zero; unrounded; expense claims excluded | (E-PROJECTS-171) |

Purchase cost and margin are refreshed (project row locked) on submit and cancel of purchase invoices and landed cost vouchers only when the purchase update frequency is each transaction. (E-PROJECTS-196) Material cost and margin are refreshed, with no setting, on submit and cancel of stock entries, delivery notes and stock-updating sales invoices, and after valuation reposts (batches of 1,000 vouchers), locking each project. (E-PROJECTS-197)

### AST-R-115 Cost and revenue definitions
| Measure | Definition | Rules |
|---|---|---|
| Labour | sum of base costing amount and hours of submitted time logs, dated by start (else end) time | (E-PROJECTS-142) |
| Purchase | base net amount of never-stocked purchase invoice rows, minus landed cost capitalised into stock on submitted project rows of receipts, invoices, subcontract receipts and stock entries, whether or not consumed; may be negative | (E-PROJECTS-143, E-PROJECTS-047) |
| Never-stocked row | submitted, non-stock or unknown item or supplier-delivered, and not on a subcontract order; the row itself must name the project; negative rows summed with their sign | (E-PROJECTS-144) |
| Material | negated stock value difference of non-cancelled entries from stock entry, delivery note and sales invoice (not material receipts) plus additional and landed costs on submitted non-receipt stock entry rows; returns reduce it | (E-PROJECTS-145, E-PROJECTS-047) |
| Billed | base net amount of submitted sales invoice rows (returns included) naming the project, or blank rows of invoices whose header does | (E-PROJECTS-146) |
| Contract value | the same rule over submitted sales orders | (E-PROJECTS-147) |
| Expense claims | sanctioned amounts of submitted claims (row project, else claim project); only with the HR module | (E-PROJECTS-148) |
| By month | totals keyed year-month, added or subtracted with missing months as 0 | (E-PROJECTS-149) |

### AST-R-116 Costing view
Needs project read; cost, billing and contract figures are computed from booked documents, not stored totals (status, percent complete and estimate are read from the project); a failing section is logged, returned empty and flagged. (E-PROJECTS-125, E-PROJECTS-126) Cost is split into labour, purchases and materials, plus expenses with HR; billing by month. (E-PROJECTS-127) Months are contiguous from first to last with zeros. (E-PROJECTS-128) The billing and driver sections are shared. (E-PROJECTS-129) The project activity summary shows hours per activity (draft and submitted), without timesheet permission filtering. (E-PROJECTS-150)

Headline: cost = all sources but billed; used percent = round(cost × 100 / estimate, 1); billed percent = round(billed x 100 / contract, 1) (both empty on a zero divisor); percent complete to 1 decimal; variance = forecast − estimate (only with an estimate). The forecast uses the unrounded percent complete and is not rounded. (E-PROJECTS-133)

### AST-R-117 Forecast, health and margins
Forecast = cost × 100 / percent complete when status is Open or On hold and 0 < percent < 100, else cost. (E-PROJECTS-134) Health, in order: empty (no cost and no billing), none (no estimate), over (cost > estimate), risk (forecast > estimate × 105 / 100), else ok. (E-PROJECTS-135, E-PROJECTS-046) Margin = billed − cost and percent of billed; planned margin = contract − estimate when both non-zero; a project with no customer, no contract value and nothing billed is internal. (E-PROJECTS-136)

### AST-R-118 Cost drivers and labour rate gaps
Labour by activity or employee from submitted logs on timesheets the user may read: hours, and for users allowed to see cost, amount and unpriced hours, ordered by amount (else hours), top 5 groups. (E-PROJECTS-138, E-PROJECTS-137) Suppliers by base net of never-stocked rows with invoice count, items by consumed value; top 5 each; landed cost is not subtracted from supplier amounts and capitalised costs are not added to items, so the lists need not add up to the totals. (E-PROJECTS-139, E-PROJECTS-137) Unpriced hours (zero costing rate, over all activities; only for users allowed to see cost): share = round(unpriced / all × 100, 1); average rate = amount / priced hours (0 if none); estimate = unpriced hours × rate (empty if rate 0); understated when share ≥ 5. (E-PROJECTS-140, E-PROJECTS-137) Lists a user may not open are returned as no value, not as an empty list. (E-PROJECTS-137)

### AST-R-119 Who sees what on costing
| Data | Condition | Rules |
|---|---|---|
| Totals | project read; count every document | (E-PROJECTS-141, E-PROJECTS-131, E-PROJECTS-125) |
| Driver rows, documents | driver lists limit time logs, never-stocked purchases and consumption rows to records the user may read (other driver queries are not limited); opening documents follows read on the source type (materials need stock entry and stock ledger; expenses the HR module) | (E-PROJECTS-131, E-PROJECTS-141) |
| Labour cost | timesheet read and either Administrator or field-level access to the costing rate | (E-PROJECTS-132) |
| Dashboard reports | enabled, permitted by report role and report permission, filtered to the project | (E-PROJECTS-130) |

### AST-R-120 Billing card
Orders and invoices naming the project, newest first, with counts; invoices limited to 5 (pages of 20, negative start = 0), orders limited to 5 only when a list filter exists; unreadable kinds are reported absent, not zero. (E-PROJECTS-108, E-PROJECTS-109, E-PROJECTS-110, E-PROJECTS-108) Amount per document = base net of rows counted through the header plus rows naming the project. (E-PROJECTS-112) The list filter is the header project if all documents use it, row project if all do, none if mixed. (E-PROJECTS-111)

### AST-R-121 Ledger entries and accounts view access
Needs project read and ledger read. (E-PROJECTS-094) Only non-cancelled entries of the project and company the user may read count; fiscal-year figures use posting date within the year, ends included. (E-PROJECTS-100) A ledger page lists profit-and-loss entries of the current fiscal year, newest first, 20 per page. (E-PROJECTS-095, E-PROJECTS-041) The view reports the fiscal year containing today, currency, whether budgets are visible and manageable, permitted reports, one row per account and a monthly series; amounts are not rounded. The view and the ledger page are refused when no active fiscal year of the company contains today. (E-PROJECTS-096, E-PROJECTS-095)

### AST-R-122 Accounts view figures
Accounts shown: profit-and-loss accounts with ledger entries, an applicable budget, open order or request amounts, that the user may list, by root type descending then name. (E-PROJECTS-097) Read the ledger once by account and month. (E-PROJECTS-099) Actual = debit − credit, negated for income; for expense accounts committed = ordered + requested. Commitments are 0 on income accounts, and only expense accounts get a budget status. (E-PROJECTS-098)

- Ordered: over submitted, not Closed purchase orders dated in the fiscal year with amount > billed: (amount − billed) × conversion rate (1 if missing), over item rows naming the project, with no company filter. (E-PROJECTS-101)
- Requested: over submitted purchase material requests not Stopped, in the year, stock quantity > ordered: (stock quantity − ordered) × rate / conversion factor, over item rows naming the project, with no rounding, currency conversion or company filter. (E-PROJECTS-102)
- Only readable documents count; a type the user cannot read counts 0. (E-PROJECTS-103)
- Monthly series: fiscal start to the earlier of today and year end; actual on expense accounts (only budgeted ones if any budget) and budget distribution, both cumulative. Distribution of months before the fiscal year is left out, and the budget line is empty without budgets. (E-PROJECTS-104)

## Requirements: project budgets

### AST-R-123 Applicable budgets and distribution
With budget read, use submitted budgets for the project and company whose period includes today; a later one for the same account replaces an earlier one. (E-PROJECTS-105) Distribution is summed by budget and month. (E-PROJECTS-106) Spend over the whole budget period (across fiscal years): spent is all of it, spent-to-date up to the end of the current month. (E-PROJECTS-107)

- Spend is always debit − credit, with no sign reversal for income accounts (so it is normally negative there); spent includes future-dated entries and spent-to-date includes later days of the current month; a budgeted account with no entry uses 0 for both. (E-PROJECTS-337)

### AST-R-124 Control stages, exceedance and status
Stages in order: purchase order, material request, expense, cumulative, each with a flag and an annual and monthly action. (E-PROJECTS-043) Strongest rule = first Stop in stage order, else first Warn, else tracking only. (E-PROJECTS-114) Available = amount − spent − ordered − requested, may be negative and is not rounded; ordered and requested are those of the current fiscal year and 0 for an income account. (E-PROJECTS-113) Compare per stage: order stage ordered amount; request stage requested; cumulative ordered + requested + actual; expense spend over the period (annual: spent; monthly: spent-to-date). Annual limit = amount; monthly limit = distribution up to and including the current month. Exceeded if round(value − limit) at amount precision > 0, so reaching a limit exactly is within it. Every checked stage is compared whatever its action, including Ignore or blank; without distribution rows the monthly limit is 0. (E-PROJECTS-115) Status: none without budget; blocked if any exceeded check is Stop; else over if an annual check; else over to date if only monthly; else ok. An exceeded check with Warn, Ignore or blank action still gives over or over to date. (E-PROJECTS-116)

### AST-R-125 Add a budget from a project
Needs project read (create and submit budget left to the permission system); actions Stop, Warn, Ignore; starting points and checked stages: Expense (expense), Purchase Order (order, expense), Material Request (request, order, expense). (E-PROJECTS-044, E-PROJECTS-117) An action or starting point outside these lists is refused. (E-PROJECTS-117) Stages chosen get their flag, the annual action the chosen action and monthly Ignore; other flags 0. (E-PROJECTS-118) Custom period amounts must be one per period; equal distribution is turned off and each gets amount and percent = amount × 100 / budget, unrounded; saving then refuses a split whose total amount differs from the budget amount, or total percent from 100, by more than 0.10 (difference rounded to 2 decimals). (E-PROJECTS-119) The budget is built against project and company, taking default years where none are given, and submitted. (E-PROJECTS-120, E-PROJECTS-117)

- The ordinary budget validations apply and can refuse the request: account required, a non-group profit-and-loss account of the company; amount above 0; a fiscal year restricted to companies must include this one; from year not after to year; no other draft or submitted budget for the same company, project and account over overlapping years; expense already booked in the period not above the new amount. (E-PROJECTS-335)

### AST-R-126 Fiscal years, periods, listing and dialog
Enabled fiscal years with no company list or listing the company; a date before the first maps to the first, other unmatched to the last. (E-PROJECTS-122) Default years from project expected start (else today) to expected end (the from year when there is no end or the end year is earlier); refused with no usable year; flag when the end is beyond the last year. (E-PROJECTS-121) Periods follow the budget's splitting, flagged as inside the project dates (all if a date is missing); refused when the from fiscal year starts after the to year ends. (E-PROJECTS-123) Listing shows all budgets of the project that the user may list, in every status. (E-PROJECTS-124, E-PROJECTS-064) The add dialog offers expense accounts without an active budget (one with only a draft budget is still offered), amount, split (default Monthly), equal distribution (default on), action (default Stop), check from (default Purchase Order). (E-PROJECTS-065) Unequal periods: each in-project period (all if none) gets round(amount / n, 2), the last the remainder; a total off by more than 0.01 is refused. (E-PROJECTS-066)

## Requirements: overview

### AST-R-127 Overview access and tasks read
Needs project read; sections fail independently. (E-PROJECTS-199) Fields hidden by permission level are blanked (not for Administrator). (E-PROJECTS-200) All non-template tasks the user may see are read; Completed and Cancelled are closed. (E-PROJECTS-201, E-PROJECTS-049) Summary and next open milestone. (E-PROJECTS-202) The margin card uses stored billed and margin and is omitted if any margin field is hidden. Cost = billed − margin; the margin percent is the stored one to 1 decimal, empty when nothing is billed. (E-PROJECTS-210, E-PROJECTS-049)

### AST-R-128 Task urgency
| Flag | Rule | Rules |
|---|---|---|
| Overdue | due date before today, except Pending Review with a future review date | (E-PROJECTS-203) |
| Due soon | due today to today + 7 | (E-PROJECTS-203, E-PROJECTS-049) |
| Blocked | open, with a predecessor not Completed or Cancelled, ignoring its own subtasks | (E-PROJECTS-204) |
| Attention reason | Overdue, Blocked, Unassigned (not groups), Due Soon, in that order; a stored Overdue shows as Open unless the date test says so | (E-PROJECTS-205) |

The attention list sorts by reason, priority, due date, name; shows total and first 10. (E-PROJECTS-206, E-PROJECTS-049) Statistics: open, due soon, overdue with largest lateness, logged hours against expected hours of non-cancelled non-group tasks. (E-PROJECTS-207)

### AST-R-129 Outcomes and breakdowns
For closed projects: finish date = latest completion date of completed tasks (a task without one counts its last modification date); days late against expected end; counts of completed, cancelled, open and late. (E-PROJECTS-208) Open tasks of a closed project are listed. (E-PROJECTS-209) Status breakdown uses fixed order with overdue decided by date. (E-PROJECTS-212, E-PROJECTS-050) Workload per assignee counts open non-group tasks, unassigned last. (E-PROJECTS-213) Delivery outcome per task: Cancelled, Still Open, No Due Date, Late, On Time. (E-PROJECTS-214, E-PROJECTS-050) Completed non-group tasks are credited to current assignees and past non-cancelled to-dos. (E-PROJECTS-215) The delivery outcome and completed-by-assignee breakdowns exist only for closed projects. (E-PROJECTS-211)

### AST-R-130 Planned against completed
No chart for Manual method, Cancelled project, or all tasks cancelled or none. (E-PROJECTS-216) Weight = task weight (Task Weight method, non-zero total) else 1; planned = weight of tasks planned by the date; completed = weight of closed tasks (Cancelled included) by the date, plus at the latest point (not Task Completion) open weight × progress / 100; percent of total, 1 decimal. (E-PROJECTS-218) A task is planned on its due date, else project end, else chart end; closes on completion date else last change. A plan exists when at least half the tasks have due dates. (E-PROJECTS-219) Axis from the earliest of the expected start (without one, all task dates), Completed tasks' closing dates and today while open, to the latest of task due and expected start dates, Completed tasks' closing dates, the axis start, expected end and today while open, in steps of 7 × max(1, ceil(span / (7 × 60))) days. (E-PROJECTS-220) Results report planned and completed points, counts of undated tasks, and for completed projects with a plan the worst gap. (E-PROJECTS-217) Gap = (planned − completed) / total × 100, largest positive with date. (E-PROJECTS-221)

### AST-R-131 Unbilled time
Needs timesheet read and the billing amount field; sums base billing amount and permitted billing hours of submitted, billable, uninvoiced rows of the project. (E-PROJECTS-222, E-PROJECTS-223)

- The source labels the total with the global default currency although timesheet base amounts are in the timesheet company's currency, so different currencies can be added together. (E-PROJECTS-222)

## Requirements: tasks

### AST-R-132 Task save order
Saving must run: inherit project from parent; refuse a project change that would leave child tasks behind; group conversion check; default end date; date checks; progress check; status rules; reopen clearing; dependency text; template relations; completion date; default weight; parent is a group; completed parent; web form permission; project access. (E-PROJECTS-233)

### AST-R-133 Parent, project and group rules
| Rule | Rules |
|---|---|
| With a parent and new parent or project: a blank project takes the parent's (and company); a different project is refused | (E-PROJECTS-250) |
| Parent must be a group, and never the task itself or a descendant | (E-PROJECTS-247) |
| A group with children cannot become non-group | (E-PROJECTS-248, E-PROJECTS-072, E-PROJECTS-270) |
| A group cannot change project while direct children keep another | (E-PROJECTS-252) |
| An open task cannot be newly placed under a Completed parent | (E-PROJECTS-253) |
| A task with children cannot be deleted; delete needs project access, removes from parent dependencies and recalculates; project access is checked even when permissions are ignored; other records linking to the task (such as another task's dependency rows) still block deletion | (E-PROJECTS-267) |

### AST-R-134 Dates and weights
With expected start and hours but no end, end = start + hours (clock hours). (E-PROJECTS-236) An expected or actual end dated before its start date is refused (an earlier time on the same day passes), even for old values and during rescheduling. (E-PROJECTS-234) Weight is copied from the task type when missing (an entered 0 is kept on a new task), or on a saved task when the type changed and the weight did not. (E-PROJECTS-235) Progress must be 0 to 100; Completed sets 100. (E-PROJECTS-243) Completion date must not be in the future. (E-PROJECTS-246)

### AST-R-135 Date conflicts
Conflicts: task ends after its parent (dates) (E-PROJECTS-237); group ends before a non-cancelled child (by at least a day, when its end changed) (E-PROJECTS-238); start or end outside the project expected dates (E-PROJECTS-239). A conflict is refused when the save is not a reschedule and the task is new or a conflicting field changed; old unchanged conflicts are ignored; during rescheduling it is only a warning. (E-PROJECTS-240)

### AST-R-136 Task status rules
- Template tasks are Template; a non-template Template becomes Open; a false Overdue becomes Working with actual hours else Open. (E-PROJECTS-241)
- Completing needs every predecessor Completed or Cancelled; blank completion date becomes today; assignments close. (E-PROJECTS-242)
- Reopening a Completed task clears completion date and person, and progress unless changed in the same save. (E-PROJECTS-244)
- Completed closes assignments; Cancelled clears them. (E-PROJECTS-256)

### AST-R-137 Overdue job
A task is overdue when its expected end date is before today. Daily, all tasks not Cancelled, Completed or Template are re-evaluated (skipping Pending Review with a future review date); marking sets the status directly and recalculates the project. (E-PROJECTS-268, E-PROJECTS-269)

### AST-R-138 Dependencies and after-save effects
After saving: tree positions, cycle check, leave old parent, reschedule dependents, recalculate projects, clear assignments, join parent's dependencies, in that order. (E-PROJECTS-255) Each task is added to its parent's dependencies. The parent is saved with the user's permissions and task validations, so a user who may save the child but not the parent is refused when the row must be added. (E-PROJECTS-265) It is removed on reparent or delete (E-PROJECTS-266). The predecessor text skips a name contained in the text so far. (E-PROJECTS-254) A task must not depend on itself through others; the source search stops after 15 expansions each way, and can be switched off (as for rescheduling moves). (E-PROJECTS-258)

Design decision: check the full dependency graph, because a cycle breaks ordering.

 The task's project is recalculated unless the save came from the project; a project the task has just left is recalculated too. (E-PROJECTS-257)

### AST-R-139 Rescheduling dependents
Schedule end = later of expected and actual end. Dependents are tasks in the same project listing this one (not its parent); nothing moves without an end or when suppressed. (E-PROJECTS-259) Only dependents with a start and status Open, Working or Overdue move. A start at or before the end moves to the day after; when the end moved earlier and the dependent started the day after the old end, it moves back after the later of the new end and other predecessors, unless that is not earlier. Moves are saved as reschedules without the cycle check, so date conflicts only warn. Each moved task is saved with the original save's permission setting (a refusal fails the whole change) and reschedules its own dependents. (E-PROJECTS-260) "Earlier" means the old end's date is after the new end date. (E-PROJECTS-261) The new start keeps the time of day; the end shifts by the same amount; weekends and holidays are ignored. (E-PROJECTS-262)

### AST-R-140 Task totals and time-driven status
From submitted time logs: costing and billing totals, hours, earliest and latest times, all empty when there are no rows. (E-PROJECTS-263) Completed or Cancelled stays; else no rows gives Open, any row flagged completed gives Completed, else Working; the derived status replaces any other, including Pending Review and Overdue. (E-PROJECTS-295)

### AST-R-141 Task and project access
Saving a task needs select on affected projects (both on a project change; the current one on status, progress or weight change). (E-PROJECTS-251) In web forms a new or moved task needs write on the project or being its user. (E-PROJECTS-264) Bulk status change saves each task through normal checks, one by one in the order received with no dependency sort; any refusal fails the whole request. The list offers it for Open and Completed only. (E-PROJECTS-272)

### AST-R-142 Task lists, tree and screens
Project task list needs project read, a permitted sort field and direction; 50 rows, only tasks the user may read (templates included), empty last, options sorted by position. (E-PROJECTS-191, E-PROJECTS-192, E-PROJECTS-057) Tree children, roots, add one and add many follow permissions; All Tasks or the project itself as parent means root; adding many skips rows without a subject and one refused task fails the whole request. (E-PROJECTS-274, E-PROJECTS-275, E-PROJECTS-276, E-PROJECTS-075) Task search matches the search field or subject with no status filter (E-PROJECTS-331); project search matches the name or a project search field. (E-PROJECTS-271) Making a timesheet from a task builds an unsaved sheet with project, task, completion and hours = hours already logged (saving unchanged logs them again); it needs task read, and timesheet create unless strict user permissions are on. (E-PROJECTS-273) Picker restrictions and group conversion on the form. (E-PROJECTS-071, E-PROJECTS-072) List, calendar, board (no dragging into Overdue) and inline edits. (E-PROJECTS-073, E-PROJECTS-074, E-PROJECTS-058, E-PROJECTS-059, E-PROJECTS-060) Saving a dialog must refuse concurrent changes and save only changed values. (E-PROJECTS-060) A board per project is returned if one the user may list exists, else created; project read is required. (E-PROJECTS-190) Customer name helper exists with no caller. (E-PROJECTS-232) A helper detects changed rows. (E-PROJECTS-249)

## Requirements: progress collection

### AST-R-143 Which projects and when
Only projects with collection on, status Open and the matching frequency. (E-PROJECTS-178) Hourly: within from–to inclusive, wrapping past midnight; every hourly run in the window creates a new request. (E-PROJECTS-179) Daily, twice daily, weekly (named weekday) after their times; Daily and Weekly create one request per run, Twice Daily as many as are due; (E-PROJECTS-180) number due = times passed today − project updates dated today (any status, however created), at least 0. (E-PROJECTS-181)

### AST-R-144 Sending and collecting
Nothing on a full-day holiday of the project's own list (no company default) or with no user rows; else create a project update (sent 0) and send each enabled user a copy with replies to the incoming mailbox; the update is created even when no user is enabled. (E-PROJECTS-182) One tracked copy per recipient, unlinked from the timeline. (E-PROJECTS-183) Replies of today's unsent updates are appended once; a reply arriving after that day is not collected. (E-PROJECTS-184) When per-user copies exist only a direct reply from the copy's recipient (case ignored) counts, otherwise the sender is credited; the author must be a project user; content is sanitised. (E-PROJECTS-185) Yesterday's unsent updates are mailed to enabled users and marked sent, even with no reply collected and with no holiday check. (E-PROJECTS-186)

### AST-R-145 Manual reminder
Restricted to Projects Manager; processes all projects, counting draft updates and listing yesterday's, and mails every project user, whatever the project's status or frequency and even with no update, unless any holiday in any list is dated today. (E-PROJECTS-227, E-PROJECTS-228) See part 5 before copying.

## Requirements: timesheets

### AST-R-146 Save order
Status; user; missing from times; row date checks; hours and billing hours; project, task, activity and overlap checks; access; cancelled tasks; header dates; exchange rate; rates and amounts; totals and percent billed. Status is set first, so it reflects the percent billed held before this save. (E-PROJECTS-278)

### AST-R-147 Times and hours
A missing from time = to time − hours (positive hours). (E-PROJECTS-296) Negative hours or end before start are refused. (E-PROJECTS-297) The check runs on the values as sent, after a missing from time is derived and before hours are recomputed, so negative entered hours are refused even when the times give a positive duration; zero hours pass a draft save. (E-PROJECTS-357) With from time and hours, to time = from + hours when different by a second or more; after submit such a change is not stored. (E-PROJECTS-299) With both times, hours = seconds between them / 3600, rounded to 6 decimals (E-PROJECTS-286, E-PROJECTS-356); billing hours strictly above worked hours only warn, and only on rows with both times. (E-PROJECTS-286, E-PROJECTS-362) Billing hours: 0 when not billable; a billable row takes worked hours when billing hours are zero or worked hours differ from the saved row while billing hours do not. (E-PROJECTS-287) Row dates: header start = earliest from date, end = latest to date; user = the employee's user (empty if none), or the document owner without an employee. A cancelled sheet keeps its dates, and a missing row time counts as today. (E-PROJECTS-291) Form behaviour: times and hours follow each other, hours = seconds / 3600. (E-PROJECTS-082)

### AST-R-148 Row project, activity and task checks
Each row: set end, check overlap, take the task's project when blank, check header project and task project; check a disabled activity type (always for drafts, else when changed). (E-PROJECTS-298, E-PROJECTS-300) After submit a filled-in project is not stored. (E-PROJECTS-300) With a header project every row must carry exactly that project (a blank one still blank after the task fill is refused); a task's project, when it has one, must equal the row's. (E-PROJECTS-301) Disabled activity types are refused. (E-PROJECTS-302) No time on cancelled tasks. (E-PROJECTS-281) Pickers: active employees; non-group, non-cancelled tasks; open projects (of the customer). (E-PROJECTS-076) Header project and task choices fill row projects. (E-PROJECTS-083)

### AST-R-149 Overlap
Rows must not overlap other draft or submitted logs of the same user and of the same employee, unless the respective ignore setting is on or the value is empty; also within the sheet. (E-PROJECTS-303) Overlap = starts or ends strictly inside, or covers entirely; end-to-start touching is allowed. Within one sheet all rows are compared, and a row without times is compared with other sheets as the current time. (E-PROJECTS-304) 

Design decision: the check must be safe against concurrent saves, because two sheets saved at once would otherwise both pass.

### AST-R-150 Exchange rate
Company currency or none: 1. Saved sheet with currency changed and rate unchanged: the start-date rate is assigned even if none is found. Otherwise only a rate of 0 or 1 is looked up: 0 takes the result (0 if none); 1 is kept when a rate exists and becomes 0 when none does; other rates are kept. A lookup needing the external provider is refused for a non-system user. (E-PROJECTS-279) Submit refuses a zero rate. (E-PROJECTS-280) Form fetches and labels currencies. (E-PROJECTS-089, E-PROJECTS-077)

### AST-R-151 Rates and amounts
Activity rates are looked up when the row has an activity, the exchange rate is non-zero and the costing rate, or the billing rate on a billable row, is missing; each missing rate then takes the looked-up value, else 0, and entered rates are kept. Billing = billing rate × billing hours, costing = costing rate × hours; neither rounded; base = × exchange rate, rounded to field precision. (E-PROJECTS-306) On an employee change, rates still equal to the saved ones are refetched. (E-PROJECTS-305) A form computes the same without rounding. (E-PROJECTS-085, E-PROJECTS-084)

### AST-R-152 Totals, billing percent and status
All rows add hours and costing; billable rows add billable hours and billing amount; billable rows with an invoice add to billed; non-billable rows get billing rate 0; header totals are not rounded. (E-PROJECTS-288, E-PROJECTS-086) Percent billed = billed / billable amount × 100 when both positive, else billed / billable hours × 100 when both positive, else 0. (E-PROJECTS-289) Status follows draft, submitted, cancelled; Billed when percent billed, rounded to field precision, is at least 100, Partially Billed between 0 and 100; Completed when the header carries an invoice, overriding all others including Cancelled. (E-PROJECTS-290, E-PROJECTS-067, E-PROJECTS-090) With the HR module these status rules are replaced: a linked salary slip gives Payslip, Completed needs both a sales invoice and a salary slip (whatever the document status), and a sales invoice alone no longer gives Completed. (E-PROJECTS-290, H-CLAIMS-LIFECYCLE-318)

### AST-R-153 Submit, change after submit, cancel, discard
Submit needs a from time (later saves may have only a to time), activity type when there is an employee, non-zero hours. (E-PROJECTS-293) Then update tasks (totals, status; a completion takes the last completed log date, capped at today, when the task has none) and projects, saved ignoring permissions; completing a task whose predecessor is neither Completed nor Cancelled is refused, which undoes the submit or cancel. (E-PROJECTS-294) After submit, access is checked for rows whose totals change or are removed, then rechecked and updated; header totals, percent billed and status are not recalculated. (E-PROJECTS-283, E-PROJECTS-284) Cancel refuses changes to rows, checks access, updates tasks and projects. (E-PROJECTS-292) Discarding a draft sets Cancelled without validation. (E-PROJECTS-282)

### AST-R-154 Access for time logs
Unless permissions are ignored, the user needs select on every task, every project and each task's current project, since these are saved without permission checks. (E-PROJECTS-285)

### AST-R-155 Invoicing time
A sheet yields, to a user with read on it, an unsaved sales invoice (neither its status nor submission is tested): refused with no billable hours or with billed hours equal to billable hours. Rate = (billable amount − billed) / (billable hours − billed), unrounded; an item line only when an item is given; project = header's or the single one of unbilled rows (an empty project counts as one); one link row per unbilled billable log, amounts copied in the sheet currency without conversion. (E-PROJECTS-312, E-PROJECTS-078) Submitted, billable, uninvoiced logs are offered, limited to sheets and projects the user may list (rows without project included), filtered by project, sheet, customer (or no customer) and a date range applied only when both dates are given, with no company filter. (E-PROJECTS-308) Converted amount of one log, at today's rate (E-PROJECTS-309); sheet picker (Submitted or Payslip with billable amount) (E-PROJECTS-310); billable figures of a sheet (E-PROJECTS-311). Cancelling a sales invoice unlinks its logs and recalculates, without validation. (E-PROJECTS-307)

- The log conversion uses today's rate and does not round; no rate gives 0, which the form does not write; a currency that does not exist is refused. (E-PROJECTS-350)
- The sheet picker does not offer Partially Billed sheets, although they can still hold unbilled rows, and does not test the invoice link on rows. (E-PROJECTS-351)

### AST-R-156 Screens, timer and calendar
The timer starts or resumes a row, records expected hours and warns once. (E-PROJECTS-079, E-PROJECTS-080, E-PROJECTS-081) Quick-create from a project fills project and company. (E-PROJECTS-053) Form pickers, panels, events, buttons, duplicate, estimate and budgets. (E-PROJECTS-054, E-PROJECTS-055, E-PROJECTS-056, E-PROJECTS-061, E-PROJECTS-063, E-PROJECTS-064) Calendar events of draft and submitted logs. (E-PROJECTS-315, E-PROJECTS-090) Portal lists give a website user linked to customers their projects (others get the permission-filtered list) and log rows of submitted timesheets on those customers' non-cancelled invoices or projects. (E-PROJECTS-175, E-PROJECTS-316, E-PROJECTS-048) Web task form. (E-PROJECTS-332) User search and cost center lookup are permission checked. (E-PROJECTS-176, E-PROJECTS-177) Project Update browser naming and data. (E-PROJECTS-069) Task template picker. (E-PROJECTS-068)

## Reports

### AST-R-157 Project and time reports
| Report | Content | Rules |
|---|---|---|
| Daily timesheet summary | submitted logs in a date range, one row per log; From after To refused | (E-PROJECTS-091, E-PROJECTS-317, E-PROJECTS-318) |
| Delayed tasks | delay = completion (else today) − expected end; 0 for Completed without date or no end; excludes Template and Cancelled (a chosen status replaces the Cancelled exclusion); From after To refused; chart delayed or on track | (E-PROJECTS-319, E-PROJECTS-320, E-PROJECTS-321) |
| Project summary | tasks total, completed, overdue; totals count every status and overdue means stored status Overdue; chart of first 30; average completion unweighted; counts are not permission filtered | (E-PROJECTS-092, E-PROJECTS-322, E-PROJECTS-323) |
| Project stock tracking | purchased (receipts and stock-updating invoices), issued (stock entry rows without target warehouse), delivered (negated value difference of delivery notes and sales invoices); no permission or company filter | (E-PROJECTS-324, E-PROJECTS-325, E-PROJECTS-326, E-PROJECTS-327) |
| Timesheet billing summary | hours, billing hours, base billing amount; drafts optional; From after To refused; no company filter; totals before grouping | (E-PROJECTS-093, E-PROJECTS-328, E-PROJECTS-329, E-PROJECTS-330, E-PROJECTS-052) |
| Project timeline | per-day count of draft and submitted logs over the last year, no permission filtering | (E-PROJECTS-174) |
| Dashboards, links and indexes | | (E-PROJECTS-229, E-PROJECTS-230, E-PROJECTS-277) |
