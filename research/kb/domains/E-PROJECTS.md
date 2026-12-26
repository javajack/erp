# Projects and timesheets (E-PROJECTS)

## Purpose and scope

This area tracks work and its money. A Project groups a tree of Tasks, a team, progress reporting and cost, revenue and budget figures. A Timesheet records time spent on tasks and activities, prices it for billing and costing, and feeds the Sales Invoice. Rates come from Activity Cost and Activity Type. The package posts nothing to the general or stock ledgers; it reads them.

Rules are in `rules/E-PROJECTS.jsonl` and are cited here by id.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Activity Cost | Hourly cost and billing rate for an employee and activity, or a default for an activity | activity type, employee, two rates | Activity Type, Employee | plain master (E-PROJECTS-001, E-PROJECTS-002, E-PROJECTS-231) |
| Activity Type | Kind of work time is tracked against | unique name, default rates, disabled | used by Activity Cost and time logs | disabled (E-PROJECTS-004, E-PROJECTS-302) |
| Project | A piece of work with team, plan, progress and money | status, percent complete method, dates, totals, users | Customer, Sales Order, Project Type, Project Template, Company | not submittable (E-PROJECTS-016 to E-PROJECTS-022) |
| Project User | A person with access to a project | user, welcome flag, view flags | child of Project and Project Update | child row (E-PROJECTS-014) |
| Project Template | Named set of tasks used to start projects | tasks, project type, disabled | Task through rows | disabled (E-PROJECTS-007) |
| Project Template Task | One template row | task, subject | child of Project Template | child row (E-PROJECTS-009) |
| Project Type | Grouping of projects | name, description | Project, Project Template | External cannot be deleted (E-PROJECTS-010, E-PROJECTS-225) |
| Project Update | A progress request and the replies to it | project, sent flag, date, time, users | Project, Project User | submittable (E-PROJECTS-012) |
| Projects Settings | One settings record | two overlap switches, invoice timesheet fetch | read by Timesheet and Sales Invoice | single (E-PROJECTS-015) |
| Task | A unit of work in a tree | subject, project, parent, status, dates, weight, progress, dependencies, totals | Project, Task, Task Type, Issue | tree, status driven (E-PROJECTS-024 to E-PROJECTS-028) |
| Task Depends On | A predecessor of a task | task, subject, project | child of Task | child row (E-PROJECTS-030) |
| Dependent Task | A child table with a single task link | task | Task | child row (E-PROJECTS-006) |
| Task Type | Grouping of tasks with a default weight | name, weight | Task | plain master (E-PROJECTS-031) |
| Timesheet | Time logs of a person, priced | employee, currency, exchange rate, totals, status | Employee, Customer, Project, Sales Invoice | submittable (E-PROJECTS-033 to E-PROJECTS-036) |
| Timesheet Detail | One time log | activity, times, hours, billable flag, rates, amounts, invoice link | child of Timesheet; Task, Project | child row (E-PROJECTS-038 to E-PROJECTS-040) |

Permissions by role are in E-PROJECTS-003, E-PROJECTS-005, E-PROJECTS-008, E-PROJECTS-011, E-PROJECTS-013, E-PROJECTS-023, E-PROJECTS-029, E-PROJECTS-032 and E-PROJECTS-037. Costing rates and row amounts sit at a higher permission level (E-PROJECTS-039, E-PROJECTS-132).

## Lifecycle and states

**Project** has no submit step. Status is Open, On hold, Completed or Cancelled (E-PROJECTS-017).
- For methods other than Manual, saving a project that is not On hold or Cancelled sets Completed when percent complete is 100 and Open otherwise (E-PROJECTS-166).
- Setting an existing, non-manual project to Completed by hand while percent complete is below 100 is refused (E-PROJECTS-167). A manual project set to Completed is forced to 100 percent instead, and its status is never changed automatically (E-PROJECTS-163).
- A project set to Completed with no tasks becomes Manual at 100 percent (E-PROJECTS-163).
- "Set Project Status" moves the project and all its tasks to Completed or Cancelled (E-PROJECTS-193, E-PROJECTS-194, E-PROJECTS-062). Task and project validations still run, so any task can stop the whole change (E-PROJECTS-340).
- Deleting a project unlinks its Sales Orders (E-PROJECTS-161).

**Task** status is Open, Working, Pending Review, Overdue, Template, Completed or Cancelled (E-PROJECTS-025).
- Template tasks are forced to Template; an Overdue that is not really overdue reverts to Working or Open (E-PROJECTS-241).
- Completing needs all predecessors Completed or Cancelled, fills the completion date and closes assignments (E-PROJECTS-242, E-PROJECTS-243).
- Reopening clears completion data (E-PROJECTS-244). Finished tasks lose their assignments (E-PROJECTS-256).
- Overdue is set by a daily job (E-PROJECTS-268, E-PROJECTS-269).
- Time logs move a task between Open, Working and Completed, but never out of Completed or Cancelled (E-PROJECTS-295).

**Timesheet** follows Draft, Submitted, Cancelled, with derived Partially Billed, Billed and Completed; a header `sales_invoice` gives Completed even on a cancelled document, and the status is computed before the percent billed of the same save (E-PROJECTS-290). The HR application replaces these status rules. Discarding a draft sets Cancelled (E-PROJECTS-282). Cancelling a Sales Invoice unlinks its time logs and recalculates (E-PROJECTS-307). Payslip is a status option that other code may set (E-PROJECTS-035).

A submitted Timesheet is not fully revalidated when edited, so header totals, percent billed and status stay as they were (E-PROJECTS-283, E-PROJECTS-284).

**Project Update** is created by the reminder job with `sent` 0 and marked 1 after the daily summary email (E-PROJECTS-182, E-PROJECTS-186).

## Main flows

### Create a project from a template
1. Choose a template that is not disabled (E-PROJECTS-152). The template itself must contain only template tasks, respect parent durations and include all dependencies (E-PROJECTS-224, E-PROJECTS-226).
2. After insert, tasks are generated if none exist yet (E-PROJECTS-160, E-PROJECTS-153), copying task fields (E-PROJECTS-154). A start date or project type defaulted at this point appears not to be saved (E-PROJECTS-153).
3. Dates are offsets from the expected start, pushed past holidays (E-PROJECTS-155, E-PROJECTS-195).
4. Parents are linked first and group end dates extended (E-PROJECTS-156, E-PROJECTS-157), then dependencies are copied (E-PROJECTS-158) and holiday-shifted successors rescheduled (E-PROJECTS-159).
5. A linked Sales Order is updated, and users are shared and invited (E-PROJECTS-160, E-PROJECTS-172, E-PROJECTS-173).

### Save a project
The order is template check, access changes, welcome mail, costing, percent complete, date order (E-PROJECTS-151). Task and Timesheet events refresh a project without running validation (E-PROJECTS-168, E-PROJECTS-257, E-PROJECTS-294).

### Duplicate a project
The caller-sent document is copied with every value, including status, progress, customer and Sales Order (which is re-linked to the copy). The new name becomes `project_name`; the record name comes from the naming series. The source is copied without a template, tasks are copied in tree order and dependencies re-pointed, then the template link restored (E-PROJECTS-188, E-PROJECTS-189). Renaming a project rewrites a matching `copied_from` (E-PROJECTS-162).

### Save and update a task
1. Checks run in a fixed order (E-PROJECTS-233): parent project inheritance (E-PROJECTS-250), group conversion (E-PROJECTS-248, E-PROJECTS-252), default end date (E-PROJECTS-236), dates (E-PROJECTS-234, E-PROJECTS-237 to E-PROJECTS-240), progress and status (E-PROJECTS-241 to E-PROJECTS-244), dependency text (E-PROJECTS-254), template relations (E-PROJECTS-245), completion date (E-PROJECTS-246), default weight (E-PROJECTS-235), parent is a group and not completed (E-PROJECTS-247, E-PROJECTS-253), access (E-PROJECTS-251, E-PROJECTS-264).
2. After saving (E-PROJECTS-255): tree update, cycle check (E-PROJECTS-258), leave old parent (E-PROJECTS-266), reschedule dependents (E-PROJECTS-259 to E-PROJECTS-262), refresh projects (E-PROJECTS-257), clear assignments (E-PROJECTS-256), join new parent's dependencies (E-PROJECTS-265).
3. Deleting is refused when children exist (E-PROJECTS-267).

Rescheduled dependents are saved with the permission setting of the original save, so a user who may not write a dependent fails the whole change (E-PROJECTS-260). A parent gets its child added to its dependencies with the user's own permissions (E-PROJECTS-265).

### Record time
1. Enter rows by hand or with the timer (E-PROJECTS-079 to E-PROJECTS-081); the browser derives hours, project and billable hours (E-PROJECTS-082 to E-PROJECTS-084) and rates (E-PROJECTS-087 to E-PROJECTS-089).
2. On save (E-PROJECTS-278): status, user and dates (E-PROJECTS-290, E-PROJECTS-291), missing start times (E-PROJECTS-296), date checks (E-PROJECTS-297), hours and billing hours (E-PROJECTS-286, E-PROJECTS-287, E-PROJECTS-356, E-PROJECTS-362; the hour checks of the previous step see the hours as sent, E-PROJECTS-357), then per row the end time (E-PROJECTS-299), overlap, project inherited from the task and project and activity checks (E-PROJECTS-298 to E-PROJECTS-304), access (E-PROJECTS-285), cancelled tasks (E-PROJECTS-281), exchange rate (E-PROJECTS-279), rates and amounts (E-PROJECTS-305, E-PROJECTS-306), totals (E-PROJECTS-288, E-PROJECTS-289).
3. Submit needs a non-zero exchange rate and complete rows (E-PROJECTS-280, E-PROJECTS-293), then updates tasks and projects (E-PROJECTS-294, E-PROJECTS-263, E-PROJECTS-295).
4. Changes after submit are access-checked and revalidated when they affect totals (E-PROJECTS-283, E-PROJECTS-284).
5. Cancel refuses edits to the rows and updates tasks and projects (E-PROJECTS-292).

### Bill time
A Timesheet with unbilled billable hours can produce an unsaved Sales Invoice (E-PROJECTS-312). The form offers the button only on a submitted one (E-PROJECTS-078), but the method itself does not check the status. Amounts are copied in the Timesheet currency without conversion, and the item rate is the unrounded average of the unbilled amount over the unbilled hours. Sales Invoice code also pulls unbilled logs and rates (E-PROJECTS-308 to E-PROJECTS-310, E-PROJECTS-350). Partly billed timesheets are not offered by the invoice picker (E-PROJECTS-351).

### Collect progress
Projects with progress collection on and status Open (E-PROJECTS-178) are asked by email on their frequency (E-PROJECTS-179 to E-PROJECTS-182); replies are matched and stored (E-PROJECTS-183 to E-PROJECTS-185); a summary follows the next day (E-PROJECTS-186).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Percent complete | Count of Completed or Cancelled tasks, or weighted progress; 100 only when nothing is unfinished, else capped at 99.99 | E-PROJECTS-164, E-PROJECTS-165 |
| Project time totals | Submitted time logs: dates, hours, base costing and billing amounts | E-PROJECTS-169 |
| Purchase, sales, billed, material | From booked documents | E-PROJECTS-170, E-PROJECTS-143 to E-PROJECTS-147, E-PROJECTS-149 |
| Gross margin | Billed less labour, purchases and materials; expense claims excluded | E-PROJECTS-171 |
| Task totals | From submitted time logs | E-PROJECTS-263 |
| Row duration | Seconds between the times over 3600, rounded to 6 decimals | E-PROJECTS-286, E-PROJECTS-356 |
| Billing hours | 0 when not billable; else the hours, unless a different value was entered | E-PROJECTS-287, E-PROJECTS-084 |
| Time log amounts | Rate times billing hours (billing) or hours (costing), not rounded; base values at the exchange rate, rounded to field precision | E-PROJECTS-306, E-PROJECTS-085 |
| Rate lookup | Employee activity cost, then default activity cost, then activity type; the first record wins even with zero rates; converted from the global default currency, unrounded | E-PROJECTS-314 |
| Timesheet totals and percent billed | Billed amounts over billable amounts, else hours | E-PROJECTS-288, E-PROJECTS-289, E-PROJECTS-086 |
| Exchange rate | 1 for company currency; an existing rate is kept except 0 or 1, which are looked up | E-PROJECTS-279, E-PROJECTS-089 |
| Invoice rate from a timesheet | Unbilled amount over unbilled hours | E-PROJECTS-312 |
| Overlap detection | Strictly inside or covering; touching is allowed | E-PROJECTS-304 |
| Holiday-aware task dates | Forward one day while a holiday | E-PROJECTS-155 |
| Rescheduling | Successor starts the day after; weekends and holidays ignored | E-PROJECTS-260 to E-PROJECTS-262 |
| Costing tab forecast, health, margins | Cost scaled by percent complete for running projects | E-PROJECTS-126, E-PROJECTS-133 to E-PROJECTS-136 |
| Cost sources | Labour, purchases and materials, expense claims with HR | E-PROJECTS-127, E-PROJECTS-142, E-PROJECTS-148 |
| Accounts view | Actuals, commitments, monthly series | E-PROJECTS-097 to E-PROJECTS-104, E-PROJECTS-337, E-PROJECTS-338 |
| Budget control | Distribution, spend, exceeded checks, status | E-PROJECTS-105 to E-PROJECTS-107, E-PROJECTS-113 to E-PROJECTS-116 |
| Budget periods dialog | Even split with remainder on the last period, 2 decimals | E-PROJECTS-066, E-PROJECTS-119, E-PROJECTS-120 to E-PROJECTS-123 |
| Labour drivers and rate gaps | Grouped hours and cost; unpriced hours share | E-PROJECTS-137 to E-PROJECTS-141 |
| Overview figures | Due dates, blocked tasks, weights, time axis, gap | E-PROJECTS-202 to E-PROJECTS-223 |

## Ledger postings

The package writes no general, stock, payment, tax, leave or loan ledger entries. It reads ledger entries for costing and budgets (E-PROJECTS-095, E-PROJECTS-100, E-PROJECTS-145). The values it stores on projects when purchases or stock movements happen are in E-PROJECTS-196 and E-PROJECTS-197; these are stored totals, not ledger rows.

| Stored value updated | When | Rules |
|---|---|---|
| Project purchase cost and margin | Purchase Invoice and Landed Cost Voucher submit or cancel, if Buying Settings update frequency is Each Transaction | E-PROJECTS-196 |
| Project material cost and margin | Stock movements and valuation reposts | E-PROJECTS-197 |

## Validations by document

| Document | Refusals | Rules |
|---|---|---|
| Activity Cost | second record for the same employee and activity, or second default | E-PROJECTS-231 |
| Project | disabled template newly chosen; manual percent outside 0 to 100; hand completion below 100; date order | E-PROJECTS-152, E-PROJECTS-163, E-PROJECTS-167, E-PROJECTS-151 |
| Project duplicate, status, task list | unsaved source, same name, missing permission; status other than Completed or Cancelled; bad sort | E-PROJECTS-188, E-PROJECTS-193, E-PROJECTS-191 |
| Holiday lookup | company without a default holiday list | E-PROJECTS-195 |
| Project budget | disallowed action or stage; wrong number of amounts; amounts or percentages off by more than 0.10; no fiscal year; total mismatch over 0.01 in the browser; and the ordinary Budget refusals (amount not positive, overlapping budget, wrong account, spend already above the amount) | E-PROJECTS-117, E-PROJECTS-119, E-PROJECTS-121, E-PROJECTS-066, E-PROJECTS-335 |
| Project estimate (browser) | amount of zero or less | E-PROJECTS-063 |
| Project Template | non-template task, ends after parent, missing dependency | E-PROJECTS-224, E-PROJECTS-226 |
| Project Type | deleting External | E-PROJECTS-225 |
| Task | dates against parent, children and project (refuse or warn) | E-PROJECTS-237 to E-PROJECTS-240 |
| Task | predecessor open on completion; progress range; future completion date | E-PROJECTS-242, E-PROJECTS-243, E-PROJECTS-246 |
| Task | template relations; parent not a group; group with children; children or parent in another project | E-PROJECTS-245, E-PROJECTS-247, E-PROJECTS-248, E-PROJECTS-250, E-PROJECTS-252 |
| Task | open task under completed parent; circular dependency; web access; project access; delete with children | E-PROJECTS-253, E-PROJECTS-258, E-PROJECTS-264, E-PROJECTS-251, E-PROJECTS-267 |
| Timesheet | no exchange rate at submit; cancelled task; rows changed during cancel; mandatory row fields | E-PROJECTS-280, E-PROJECTS-281, E-PROJECTS-292, E-PROJECTS-293 |
| Timesheet rows | negative hours or end before start; project mismatch; disabled activity; overlap; no permission on task or project | E-PROJECTS-297, E-PROJECTS-301, E-PROJECTS-302, E-PROJECTS-303, E-PROJECTS-285 |
| Timesheet rows (warning only) | billing hours above worked hours, rows with both times only | E-PROJECTS-362 |
| Timesheet submit or cancel | a task that would become Completed still has an open predecessor | E-PROJECTS-294 |
| Task from the web form | no write access to the project and not a project user | E-PROJECTS-264 |
| Sales Invoice from timesheet | no billable hours, or all billed | E-PROJECTS-312 |
| Rate lookup | permissions; missing exchange rate | E-PROJECTS-313, E-PROJECTS-314 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Projects Settings `ignore_user_time_overlap` | Skips the per-user overlap check | E-PROJECTS-303 |
| Projects Settings `ignore_employee_time_overlap` | Skips the per-employee overlap check | E-PROJECTS-303 |
| Projects Settings `fetch_timesheet_in_sales_invoice` | Sales Invoice fetches timesheets when a project is chosen (behaviour lives outside this package) | E-PROJECTS-015 |
| Selling Settings `sales_update_frequency` | Daily (default) refreshes every day, Monthly on day 1 only, Each Transaction skips the job | E-PROJECTS-187 |
| Buying Settings `project_update_frequency` | Purchase cost is refreshed on submit and cancel only for Each Transaction (default) | E-PROJECTS-196 |
| Accounts Settings `allow_stale`, `stale_days`; Currency Exchange Settings `disabled` | Which stored exchange rate a Timesheet may use, and whether an external provider is asked | E-PROJECTS-279 |
| HR application installed | Adds expense claim cost, replaces Timesheet status rules, adds dashboard entries | E-PROJECTS-127, E-PROJECTS-148, E-PROJECTS-229 |
| Company `default_holiday_list` | Fallback holiday list | E-PROJECTS-155, E-PROJECTS-195 |
| Project `percent_complete_method` | How progress is derived | E-PROJECTS-163 to E-PROJECTS-166 |
| Project `collect_progress` and schedule fields | Progress request emails | E-PROJECTS-021, E-PROJECTS-178 to E-PROJECTS-180 |
| Project `holiday_list` | Task scheduling and reminder suppression | E-PROJECTS-155, E-PROJECTS-182 |
| Timesheet Billing Summary `include_draft_timesheets` | Adds drafts to the report | E-PROJECTS-328 |

## Scheduled and background work

| Schedule | Work | Rules |
|---|---|---|
| hourly | Hourly progress requests | E-PROJECTS-179 |
| hourly maintenance | Daily, twice daily and weekly requests; collect replies | E-PROJECTS-180, E-PROJECTS-181, E-PROJECTS-184 |
| daily maintenance | Send yesterday's summaries | E-PROJECTS-186 |
| daily maintenance | Refresh all non-cancelled projects, subject to the sales frequency | E-PROJECTS-187 |
| daily maintenance | Mark tasks overdue | E-PROJECTS-269 |

The daily project refresh has no error isolation: a refusal on one project stops the rest (E-PROJECTS-187). The Project Update module's own `daily_reminder` has no scheduler entry (E-PROJECTS-227).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_project_costing` | Costing tab figures | E-PROJECTS-125 to E-PROJECTS-136 |
| `get_project_invoices` | Page of billed invoices | E-PROJECTS-110, E-PROJECTS-108 |
| `get_project_accounts` | Accounts view | E-PROJECTS-094, E-PROJECTS-096 |
| `get_ledger_entries` | Ledger page for a project | E-PROJECTS-095 |
| `create_project_budget` | Create and submit a budget | E-PROJECTS-117 to E-PROJECTS-120 |
| `get_budget_defaults` | Fiscal year defaults | E-PROJECTS-121, E-PROJECTS-122 |
| `get_budget_periods` | Periods for custom distribution | E-PROJECTS-123 |
| `get_project_budgets` | List budgets | E-PROJECTS-124 |
| `get_project_overview` | Overview tab | E-PROJECTS-199 to E-PROJECTS-223 |
| `get_users_for_project` | Member picker | E-PROJECTS-176 |
| `get_cost_center_name` | Project cost center; used by sales forms to fill item cost centers | E-PROJECTS-177, E-PROJECTS-342 |
| `create_duplicate_project` | Duplicate with tasks | E-PROJECTS-188 |
| `create_kanban_board_if_not_exists` | Board for a project | E-PROJECTS-190 |
| `get_project_tasks` | Task list | E-PROJECTS-191, E-PROJECTS-192 |
| `set_project_status` | Close or cancel project and tasks | E-PROJECTS-193 |
| `update_costing_and_billing` | Manual cost refresh | E-PROJECTS-198 |
| `daily_reminder` (Project Update) | Summary reminder, Projects Manager only | E-PROJECTS-227, E-PROJECTS-228 |
| `check_if_child_exists` | Children of a task | E-PROJECTS-270 |
| `get_project` | Project search of the task module (not used by the Task form) | E-PROJECTS-271 |
| `set_multiple_status` | Bulk task status | E-PROJECTS-272 |
| `make_timesheet` | Timesheet from a task | E-PROJECTS-273 |
| `get_children`, `add_node`, `add_multiple_tasks` | Task tree | E-PROJECTS-274 to E-PROJECTS-276, E-PROJECTS-346 |
| `get_projectwise_timesheet_data` | Unbilled logs | E-PROJECTS-308 |
| `get_timesheet_detail_rate` | Converted log amount | E-PROJECTS-309 |
| `get_timesheet` | Timesheet picker | E-PROJECTS-310 |
| `get_timesheet_data` | Billable figures (no caller found) | E-PROJECTS-311 |
| `make_sales_invoice` | Invoice from timesheet | E-PROJECTS-312 |
| `get_activity_cost` | Rates for a row | E-PROJECTS-313, E-PROJECTS-314 |
| `get_events` | Calendar events | E-PROJECTS-315 |
| `query_task` | Task link search | E-PROJECTS-331 |

## User interface behaviour that exists only in the browser

- Project form: quick-create related documents, pickers, panels, buttons, status and duplicate dialogs, estimate dialog, budget list and add-budget dialog (E-PROJECTS-053 to E-PROJECTS-056, E-PROJECTS-061 to E-PROJECTS-066); list indicator (E-PROJECTS-067).
- Project Tasks tab: listing, inline edits, dialog that saves only changes (E-PROJECTS-057 to E-PROJECTS-060).
- Project Template picker (E-PROJECTS-068); Project Update browser naming (E-PROJECTS-069); Activity Type labels (E-PROJECTS-070).
- Task form, list, calendar, Kanban and tree (E-PROJECTS-071 to E-PROJECTS-075).
- Timesheet form pickers, defaults, invoice button, timer, row calculations, calendar and list (E-PROJECTS-076 to E-PROJECTS-090).

## India-specific behaviour

No rule in this package is specific to India.

## Portal, search and dashboards

Website portal lists of projects and timesheets (E-PROJECTS-048, E-PROJECTS-175, E-PROJECTS-316), the Task web form (E-PROJECTS-332, E-PROJECTS-333), portal timesheet access (E-PROJECTS-354), project timeline and activity summary (E-PROJECTS-150, E-PROJECTS-174), dashboard links (E-PROJECTS-229, E-PROJECTS-230, E-PROJECTS-277), task indexes (E-PROJECTS-277) and the customer name helper (E-PROJECTS-232).

## Reports

### Daily Timesheet Summary
Answers what time was logged in a period. Filters: from and to date, default today (E-PROJECTS-091); a From Date after the To Date is refused; only submitted timesheets the user may see, with `from_time` inside the whole days given (E-PROJECTS-317). Columns: timesheet, employee, employee name, from time, to time, hours, activity type, task, project, status. Each value is the stored row value; ordered by timesheet name (E-PROJECTS-318).

### Delayed Tasks Summary
Answers which tasks are late and by how much. Filters: project, date range, priority, status (E-PROJECTS-091, E-PROJECTS-320). Template and Cancelled tasks are left out; rows sort by delay, largest first. Columns: task, subject, project, status, priority, progress, expected start, expected end, completed on (actual end), delay in days. Delay is completion (or today) less expected end, and 0 for some cases (E-PROJECTS-319). Chart: delayed against on track (E-PROJECTS-321).

### Project Summary
Answers the progress of projects. Filters: company, active flag, status, type, priority (E-PROJECTS-092). Columns: project, name, type, status, total tasks, tasks completed, tasks overdue, completion, start date, end date. Counts come from tasks by status, with no permission filter (E-PROJECTS-322). Chart and header figures: E-PROJECTS-323.

### Project wise Stock Tracking
Answers the stock value bought, issued and delivered per project. No filters (E-PROJECTS-092). Columns: project, purchased, issued and delivered cost, name, status, company, customer, project value (the estimate), start date, completion date (E-PROJECTS-324). Figures: E-PROJECTS-325, E-PROJECTS-326, E-PROJECTS-327.

### Timesheet Billing Summary
Answers hours and billable amounts by employee, project or date. Filters: employee, project, dates defaulting to last month, grouping, drafts (E-PROJECTS-093). Columns: date, project, employee, timesheet, working hours, billing hours, billing amount in company currency (E-PROJECTS-328, E-PROJECTS-329). A second user-permission filter drops rows after reading (E-PROJECTS-355). Totals are computed from the remaining ungrouped rows (E-PROJECTS-330, E-PROJECTS-052). There is no company filter.

Who may run each report is in E-PROJECTS-334.

### Project dashboard tabs
- Costing tab: cost, billing, forecast, drivers, reports and access flags (E-PROJECTS-046, E-PROJECTS-125 to E-PROJECTS-141).
- Billing card: sales orders and invoices with list filters (E-PROJECTS-108 to E-PROJECTS-112).
- Accounts view: per-account actual, commitment and budget, with a monthly series (E-PROJECTS-041, E-PROJECTS-094 to E-PROJECTS-107, E-PROJECTS-113 to E-PROJECTS-116, E-PROJECTS-337, E-PROJECTS-338).
- Budgets: stages, checks, creation and listing (E-PROJECTS-043, E-PROJECTS-044, E-PROJECTS-117 to E-PROJECTS-124, E-PROJECTS-335).
- Overview tab: summary, attention list, statistics, outcome, profitability, breakdowns, planned against completed, unbilled time (E-PROJECTS-049, E-PROJECTS-050, E-PROJECTS-199 to E-PROJECTS-223).

## Porting notes

Framework assumptions:
- Document status (draft, submitted, cancelled), event order, tree maintenance, naming series, sharing, assignments, permission filtering and date range checks are supplied by the framework; its source is outside this tree (E-PROJECTS-151, E-PROJECTS-234).
- Many internal saves ignore permissions (E-PROJECTS-193, E-PROJECTS-266, E-PROJECTS-294), so access is checked explicitly beforehand (E-PROJECTS-251, E-PROJECTS-285).
- Recalculations that bypass validation write stored totals directly (E-PROJECTS-168, E-PROJECTS-198, E-PROJECTS-268, E-PROJECTS-307).

Concurrency and performance:
- Purchase and material refreshes lock each project row (E-PROJECTS-196, E-PROJECTS-197); other recalculations show no lock in the cited code.
- The daily refresh saves every non-cancelled project (E-PROJECTS-187); the reminder method processes all projects and users without limit (E-PROJECTS-227, E-PROJECTS-228); the overview reads all tasks of a project (E-PROJECTS-201).
- Reposting processes voucher numbers in batches of 1000 (E-PROJECTS-197).
- A dashboard section that fails is logged and returned empty rather than failing the request (E-PROJECTS-125, E-PROJECTS-199).
- Portal project listing filters by customer link and skips record permissions (E-PROJECTS-175).

Fragile areas and likely defects to decide on before re-implementing:
- The reminder email checks for any holiday today, and ignores project status and frequency (E-PROJECTS-227).
- Purchase cost subtracts capitalised landed cost even before the goods are consumed (E-PROJECTS-143).
- The billable figures method reads an amount key its query does not return (E-PROJECTS-311).
- Budget status treats an exceeded Warn or Ignore check like any other overrun (E-PROJECTS-116).
- Task dates defaulted from a template are not stored on the project (E-PROJECTS-153).
- A Timesheet made from a task starts with the hours already logged, so saving it unchanged counts them twice (E-PROJECTS-273).
- A non-billable time log can keep a non-zero base billing rate (E-PROJECTS-288, E-PROJECTS-306).
- Converting a log amount for an invoice uses today's rate (E-PROJECTS-309, E-PROJECTS-350).
- The unbilled-time card can add amounts of different company currencies under one label (E-PROJECTS-222).
- Planned against completed counts open-task progress for an empty method, unlike percent complete (E-PROJECTS-218).
- Deleting a task does not renumber the tree (E-PROJECTS-267).
- The portal invoice column combines two fields with a logical OR (E-PROJECTS-316).
- The cycle check expands only 15 entries each way, so longer cycles pass (E-PROJECTS-258); a cycle can make the bulk status ordering fail (E-PROJECTS-194).
- The dependency text skips a name contained in an earlier one (E-PROJECTS-254).
- The browser uses a different naming series for Project Update than the definition (E-PROJECTS-069, E-PROJECTS-012).
- Stored project margin excludes expense claims (E-PROJECTS-171) while the costing tab includes them (E-PROJECTS-127).
- The report Project wise Stock Tracking applies no permission filtering (E-PROJECTS-324); Project Summary counts tasks without it (E-PROJECTS-322).

## Open questions
- Whether the naming series set by the browser or the definition option applies to Project Updates created by other means (E-PROJECTS-069).
- The exact comparison and message of the framework date range check (E-PROJECTS-151, E-PROJECTS-234).
- The customer name helper reads a field the Task definition does not have, and no caller was found (E-PROJECTS-232).
- No caller was found for the changed-row helper (E-PROJECTS-249).
- The timesheet billable figures method reads `billing_amt`, which its query does not select (E-PROJECTS-311).
- How the Task web form's Closed status is treated on save (E-PROJECTS-333).
- How the calendar's project filter is resolved against Timesheet (E-PROJECTS-315).
- No caller of `get_project`, `get_timesheet_data` or the holiday list lookup, and no scheduler entry for the Project Update reminder (E-PROJECTS-271, E-PROJECTS-311, E-PROJECTS-195, E-PROJECTS-227).
- No code that fills `copied_from` (E-PROJECTS-162) and no consumer of `activity_summary` (E-PROJECTS-150).
- What a `page_length` of 0 returns from the ledger page (E-PROJECTS-095) and how an empty hourly window time is read (E-PROJECTS-179).
