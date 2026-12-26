---
title: "Fixed assets and projects (part 4)"
description: "Projects, tasks, timesheets, project costing, budgets and reports."
sidebar:
  order: 113
---

Part 4 covers projects, tasks, timesheets, project costing and budgets. These packages post nothing to the general or stock ledgers; they read them and keep stored totals on projects and tasks.

## Requirements: masters and permissions

### AST-R-101 Activity types and rates [single pass]
An activity type has a unique name, default costing and billing rates and a disabled flag. ([E-PROJECTS-004](/kb/rules/e-projects-1/#e-projects-004), [E-PROJECTS-070](/kb/rules/e-projects-1/#e-projects-070)) An activity cost holds hourly costing and billing rates (default 0) for an activity type and optionally an employee; its title is employee and activity type; only one record may exist per employee and activity type, and one default without employee per activity type. ([E-PROJECTS-001](/kb/rules/e-projects-1/#e-projects-001), [E-PROJECTS-002](/kb/rules/e-projects-1/#e-projects-002), [E-PROJECTS-231](/kb/rules/e-projects-2/#e-projects-231))

### AST-R-102 Project, task and timesheet record shapes [single pass]
| Record | Shape | Rules |
|---|---|---|
| Project | not submittable; numbered series; unique name; company mandatory; status Open, On hold, Completed, Cancelled; priority Low, Medium, High | ([E-PROJECTS-016](/kb/rules/e-projects-1/#e-projects-016), [E-PROJECTS-017](/kb/rules/e-projects-1/#e-projects-017)) |
| Project progress fields | method Manual, Task Completion (default), Task Progress, Task Weight; actual dates and hours read-only | ([E-PROJECTS-018](/kb/rules/e-projects-1/#e-projects-018)) |
| Project access and money | customer, sales order, user list (restricted level); estimate entered, all other totals read-only | ([E-PROJECTS-019](/kb/rules/e-projects-1/#e-projects-019), [E-PROJECTS-020](/kb/rules/e-projects-1/#e-projects-020)) |
| Project progress collection | off by default; Hourly, Twice Daily, Daily, Weekly with their times; subject and message required when on | ([E-PROJECTS-021](/kb/rules/e-projects-1/#e-projects-021)) |
| Project user, template, template task, type | | ([E-PROJECTS-014](/kb/rules/e-projects-1/#e-projects-014), [E-PROJECTS-007](/kb/rules/e-projects-1/#e-projects-007), [E-PROJECTS-009](/kb/rules/e-projects-1/#e-projects-009), [E-PROJECTS-010](/kb/rules/e-projects-1/#e-projects-010)) |
| Task | tree; status Open, Working, Pending Review, Overdue, Template, Completed, Cancelled; priority to Urgent | ([E-PROJECTS-024](/kb/rules/e-projects-1/#e-projects-024), [E-PROJECTS-025](/kb/rules/e-projects-1/#e-projects-025)) |
| Task planning, actuals, template fields | expected times, weight not negative, progress percentage; actuals read-only; completion fields | ([E-PROJECTS-026](/kb/rules/e-projects-1/#e-projects-026), [E-PROJECTS-027](/kb/rules/e-projects-1/#e-projects-027), [E-PROJECTS-028](/kb/rules/e-projects-1/#e-projects-028)) |
| Task dependency row, type, dependent row | | ([E-PROJECTS-030](/kb/rules/e-projects-1/#e-projects-030), [E-PROJECTS-031](/kb/rules/e-projects-1/#e-projects-031), [E-PROJECTS-006](/kb/rules/e-projects-1/#e-projects-006)) |
| Timesheet and totals | submittable; numbered series; status incl. Partially Billed, Billed, Payslip | ([E-PROJECTS-033](/kb/rules/e-projects-1/#e-projects-033), [E-PROJECTS-034](/kb/rules/e-projects-1/#e-projects-034), [E-PROJECTS-035](/kb/rules/e-projects-1/#e-projects-035), [E-PROJECTS-036](/kb/rules/e-projects-1/#e-projects-036)) |
| Time log | activity, times, hours, billable, rates and amounts, task, project, invoice link | ([E-PROJECTS-038](/kb/rules/e-projects-1/#e-projects-038), [E-PROJECTS-039](/kb/rules/e-projects-1/#e-projects-039), [E-PROJECTS-040](/kb/rules/e-projects-1/#e-projects-040)) |
| Project update | submittable; sent flag; users list | ([E-PROJECTS-012](/kb/rules/e-projects-1/#e-projects-012)) |
| Settings | two overlap switches and invoice timesheet fetch, all off | ([E-PROJECTS-015](/kb/rules/e-projects-1/#e-projects-015)) |
| Dashboard panels | computed only, no stored data | ([E-PROJECTS-022](/kb/rules/e-projects-1/#e-projects-022)) |

### AST-R-103 Permissions by role [single pass]
The system must enforce these role rights (roles are those of the source; map them to the new role model).

| Record | Rights | Rules |
|---|---|---|
| Activity cost | Projects User: full | ([E-PROJECTS-003](/kb/rules/e-projects-1/#e-projects-003)) |
| Activity type | System and HR Manager full; Projects User no delete; Employee read | ([E-PROJECTS-005](/kb/rules/e-projects-1/#e-projects-005)) |
| Project | Projects Manager full including restricted fields; Projects User full without them; Desk User read and report on the restricted fields; other listed roles select | ([E-PROJECTS-023](/kb/rules/e-projects-1/#e-projects-023)) |
| Project template | System Manager full; Projects Manager no delete; Projects User read | ([E-PROJECTS-008](/kb/rules/e-projects-1/#e-projects-008)) |
| Project type | managers full; Projects User read | ([E-PROJECTS-011](/kb/rules/e-projects-1/#e-projects-011)) |
| Project update | Projects User create, write, submit, delete | ([E-PROJECTS-013](/kb/rules/e-projects-1/#e-projects-013)) |
| Task | Projects User and HR Manager manage; others select | ([E-PROJECTS-029](/kb/rules/e-projects-1/#e-projects-029)) |
| Task type | managers manage; Projects User read | ([E-PROJECTS-032](/kb/rules/e-projects-1/#e-projects-032)) |
| Timesheet | Projects, Manufacturing, Accounts, HR users and HR Manager may submit and cancel; Employee create and write only | ([E-PROJECTS-037](/kb/rules/e-projects-1/#e-projects-037)) |

### AST-R-104 Rates lookup [single pass]
Rates come from the activity cost of employee and activity type, else the default activity cost, else the activity type. In a currency other than the global default they are converted at the transaction date rate; a missing rate is refused. ([E-PROJECTS-314](/kb/rules/e-projects-3/#e-projects-314)) The lookup needs timesheet read, and select on the activity type and employee. ([E-PROJECTS-313](/kb/rules/e-projects-3/#e-projects-313)) A form fetches rates for each activity, rereads them when the employee changes and drops stale replies. ([E-PROJECTS-088](/kb/rules/e-projects-1/#e-projects-088)) The start date used is the earliest row time, else today. ([E-PROJECTS-087](/kb/rules/e-projects-1/#e-projects-087))

## Requirements: projects

### AST-R-105 Save sequence [single pass]
Saving a project must: check the template; for existing projects adjust user access, send welcome mail, recalculate costing and percent complete; then check expected start against expected end, and actual start against actual end. ([E-PROJECTS-151](/kb/rules/e-projects-2/#e-projects-151)) A newly chosen disabled template is refused (an unchanged one disabled later is accepted). ([E-PROJECTS-152](/kb/rules/e-projects-2/#e-projects-152)) The project type named External cannot be deleted. ([E-PROJECTS-225](/kb/rules/e-projects-2/#e-projects-225))

### AST-R-106 Percent complete [single pass]
No tasks: 0. Task Completion (or no method): tasks Completed or Cancelled / all tasks × 100. Task Progress and Task Weight: weighted average progress, Completed and Cancelled counting 100; weights are task weights only for Task Weight with a non-zero total, else 1. The result is 100 only when nothing counted is unfinished, else min(round(value, 2), 99.99). ([E-PROJECTS-164](/kb/rules/e-projects-2/#e-projects-164), [E-PROJECTS-165](/kb/rules/e-projects-2/#e-projects-165))

### AST-R-107 Completion and status [single pass]
- A project set to Completed with no tasks becomes Manual at 100. With Manual, a Completed project is 100, otherwise a value outside 0 to 100 is refused, and no other derivation happens. ([E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163))
- An existing project not yet Completed cannot be set Completed while percent is below 100. ([E-PROJECTS-167](/kb/rules/e-projects-2/#e-projects-167))
- Unless Cancelled or On hold, a non-manual project is Completed at exactly 100 and Open otherwise. ([E-PROJECTS-166](/kb/rules/e-projects-2/#e-projects-166))

### AST-R-108 Create tasks from a template [single pass]
After insert, when the project has a template and no task names it: a blank start becomes today, a blank project type comes from the template, one task per template row is created (status Open, subject, description, weight, type, issue, group flag, colour, priority, expected hours, milestone, source template task). ([E-PROJECTS-153](/kb/rules/e-projects-2/#e-projects-153), [E-PROJECTS-154](/kb/rules/e-projects-2/#e-projects-154))

1. Start = first non-holiday on or after project start + template offset days; end = first non-holiday on or after start + duration days; holidays from the project list, else the company list. ([E-PROJECTS-155](/kb/rules/e-projects-2/#e-projects-155))
2. Set all parent links before dependencies, first extending a parent (recursively upward) to cover the child's end. ([E-PROJECTS-156](/kb/rules/e-projects-2/#e-projects-156), [E-PROJECTS-157](/kb/rules/e-projects-2/#e-projects-157))
3. Copy dependencies among the copied tasks, skipping missing predecessors. ([E-PROJECTS-158](/kb/rules/e-projects-2/#e-projects-158))
4. Reschedule dependents of tasks whose dates moved because of holidays. ([E-PROJECTS-159](/kb/rules/e-projects-2/#e-projects-159))

When the company list is needed, a company without a default holiday list is refused; without a company the default, else first, company is used. ([E-PROJECTS-195](/kb/rules/e-projects-2/#e-projects-195))

### AST-R-109 Template rules [single pass]
Every listed task must be a template task; when its parent is also listed, start + duration must not exceed the parent's. ([E-PROJECTS-226](/kb/rules/e-projects-2/#e-projects-226)) All dependencies of listed tasks must be listed. ([E-PROJECTS-224](/kb/rules/e-projects-2/#e-projects-224)) For a template task, parent and predecessors must be templates. ([E-PROJECTS-245](/kb/rules/e-projects-3/#e-projects-245)) The picker offers only template tasks. ([E-PROJECTS-068](/kb/rules/e-projects-1/#e-projects-068))

### AST-R-110 After creation, access and sharing [single pass]
After creation: create template tasks, link a named sales order to the project and recompute the sales total, grant users access. ([E-PROJECTS-160](/kb/rules/e-projects-2/#e-projects-160)) Each new enabled user with an email is invited once (flag set only then). ([E-PROJECTS-172](/kb/rules/e-projects-2/#e-projects-172)) All listed users get a share on creation; later, removed users lose it and added ones gain it. ([E-PROJECTS-173](/kb/rules/e-projects-2/#e-projects-173)) Deleting a project clears the project link on its sales orders. ([E-PROJECTS-161](/kb/rules/e-projects-2/#e-projects-161))

### AST-R-111 Project status action [single pass]
Setting status needs write on the project and accepts only Completed or Cancelled: every task not already there is set, predecessors first, with rescheduling off and permissions ignored, then the project. ([E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193)) The order is topological over the affected tasks only. ([E-PROJECTS-194](/kb/rules/e-projects-2/#e-projects-194)) The form offers it with confirmation. ([E-PROJECTS-062](/kb/rules/e-projects-1/#e-projects-062))

### AST-R-112 Duplicate a project [single pass]
Needs read on a saved source and a different name. Copy the project with the new name and no template (so no template tasks), copy tasks, then restore the template link. ([E-PROJECTS-188](/kb/rules/e-projects-2/#e-projects-188)) Tasks are copied parents first, parents re-pointed (blank if not copied), dependencies restored to copies where they exist, else to the original. ([E-PROJECTS-189](/kb/rules/e-projects-2/#e-projects-189)) Renaming updates the stored copy-of name. ([E-PROJECTS-162](/kb/rules/e-projects-2/#e-projects-162))

### AST-R-113 Refresh of stored totals [single pass]
Task and timesheet events recalculate percent complete and costing and write directly without project validation. ([E-PROJECTS-168](/kb/rules/e-projects-2/#e-projects-168)) A manual refresh (write permission) recalculates costing and material cost but not percent or status. ([E-PROJECTS-198](/kb/rules/e-projects-2/#e-projects-198)) A daily job saves every non-cancelled project, unless the sales update frequency is each transaction, or monthly and today is not day 1. ([E-PROJECTS-187](/kb/rules/e-projects-2/#e-projects-187))

### AST-R-114 Stored project totals [single pass]
| Total | Definition | Rules |
|---|---|---|
| Actual start, end, hours, costing, billable | earliest and latest times and sums of base costing and billing amounts over submitted time logs; then purchase, sales, billed, margin | ([E-PROJECTS-169](/kb/rules/e-projects-2/#e-projects-169)) |
| Purchase, sales, billed, material | from the booked-document calculations below | ([E-PROJECTS-170](/kb/rules/e-projects-2/#e-projects-170)) |
| Gross margin | billed − (timesheet costing + purchase cost + material cost); percent = margin / billed × 100, 0 if nothing billed; unrounded; expense claims excluded | ([E-PROJECTS-171](/kb/rules/e-projects-2/#e-projects-171)) |

Purchase cost and margin are refreshed (project row locked) after purchase invoices and landed cost vouchers only when the purchase update frequency is each transaction. ([E-PROJECTS-196](/kb/rules/e-projects-2/#e-projects-196)) Material cost and margin are refreshed after stock movements and valuation reposts (batches of 1,000 vouchers), locking each project. ([E-PROJECTS-197](/kb/rules/e-projects-2/#e-projects-197))

### AST-R-115 Cost and revenue definitions [single pass]
| Measure | Definition | Rules |
|---|---|---|
| Labour | sum of base costing amount and hours of submitted time logs, dated by start (else end) time | ([E-PROJECTS-142](/kb/rules/e-projects-2/#e-projects-142)) |
| Purchase | base net amount of never-stocked purchase invoice rows, minus landed cost capitalised into stock on submitted project rows of receipts, invoices, subcontract receipts and stock entries | ([E-PROJECTS-143](/kb/rules/e-projects-2/#e-projects-143), [E-PROJECTS-047](/kb/rules/e-projects-1/#e-projects-047)) |
| Never-stocked row | submitted, non-stock or unknown item or supplier-delivered, and not on a subcontract order | ([E-PROJECTS-144](/kb/rules/e-projects-2/#e-projects-144)) |
| Material | negated stock value difference of non-cancelled entries from stock entry, delivery note and sales invoice (not material receipts) plus additional and landed costs on submitted non-receipt stock entry rows; returns reduce it | ([E-PROJECTS-145](/kb/rules/e-projects-2/#e-projects-145), [E-PROJECTS-047](/kb/rules/e-projects-1/#e-projects-047)) |
| Billed | base net amount of submitted sales invoice rows (returns included) naming the project, or blank rows of invoices whose header does | ([E-PROJECTS-146](/kb/rules/e-projects-2/#e-projects-146)) |
| Contract value | the same rule over submitted sales orders | ([E-PROJECTS-147](/kb/rules/e-projects-2/#e-projects-147)) |
| Expense claims | sanctioned amounts of submitted claims (row project, else claim project); only with the HR module | ([E-PROJECTS-148](/kb/rules/e-projects-2/#e-projects-148)) |
| By month | totals keyed year-month, added or subtracted with missing months as 0 | ([E-PROJECTS-149](/kb/rules/e-projects-2/#e-projects-149)) |

### AST-R-116 Costing view [single pass]
Needs project read; figures are computed from booked documents, not stored totals; a failing section is logged, returned empty and flagged. ([E-PROJECTS-125](/kb/rules/e-projects-2/#e-projects-125), [E-PROJECTS-126](/kb/rules/e-projects-2/#e-projects-126)) Cost is split into labour, purchases and materials, plus expenses with HR; billing by month. ([E-PROJECTS-127](/kb/rules/e-projects-2/#e-projects-127)) Months are contiguous from first to last with zeros. ([E-PROJECTS-128](/kb/rules/e-projects-2/#e-projects-128)) The billing and driver sections are shared. ([E-PROJECTS-129](/kb/rules/e-projects-2/#e-projects-129)) The project activity summary shows hours per activity (draft and submitted). ([E-PROJECTS-150](/kb/rules/e-projects-2/#e-projects-150))

Headline: cost = all sources but billed; used percent = round(cost × 100 / estimate, 1); billed percent = billed over contract (both empty on a zero divisor); percent complete to 1 decimal; variance = forecast − estimate (only with an estimate). ([E-PROJECTS-133](/kb/rules/e-projects-2/#e-projects-133))

### AST-R-117 Forecast, health and margins [single pass]
Forecast = cost × 100 / percent complete when status is Open or On hold and 0 &lt; percent &lt; 100, else cost. ([E-PROJECTS-134](/kb/rules/e-projects-2/#e-projects-134)) Health, in order: empty (no cost and no billing), none (no estimate), over (cost > estimate), risk (forecast > estimate × 105 / 100), else ok. ([E-PROJECTS-135](/kb/rules/e-projects-2/#e-projects-135), [E-PROJECTS-046](/kb/rules/e-projects-1/#e-projects-046)) Margin = billed − cost and percent of billed; planned margin = contract − estimate when both non-zero; a project with no customer, no contract value and nothing billed is internal. ([E-PROJECTS-136](/kb/rules/e-projects-2/#e-projects-136))

### AST-R-118 Cost drivers and labour rate gaps [single pass]
Labour by activity or employee from submitted logs: hours, and for users allowed to see cost, amount and unpriced hours, ordered by amount (else hours). ([E-PROJECTS-138](/kb/rules/e-projects-2/#e-projects-138)) Suppliers by base net of never-stocked rows with invoice count, items by consumed value; top 5 each. ([E-PROJECTS-139](/kb/rules/e-projects-2/#e-projects-139), [E-PROJECTS-045](/kb/rules/e-projects-1/#e-projects-045)) Unpriced hours: share = round(unpriced / all × 100, 1); average rate = amount / priced hours (0 if none); estimate = unpriced hours × rate (empty if rate 0); understated when share ≥ 5. ([E-PROJECTS-140](/kb/rules/e-projects-2/#e-projects-140), [E-PROJECTS-045](/kb/rules/e-projects-1/#e-projects-045)) Lists a user may not open are empty. ([E-PROJECTS-137](/kb/rules/e-projects-2/#e-projects-137))

### AST-R-119 Who sees what on costing [single pass]
| Data | Condition | Rules |
|---|---|---|
| Totals | project read; count every document | ([E-PROJECTS-141](/kb/rules/e-projects-2/#e-projects-141), [E-PROJECTS-131](/kb/rules/e-projects-2/#e-projects-131)) |
| Driver rows, documents | read on the source type (materials need stock entry and stock ledger; expenses the HR module) | ([E-PROJECTS-131](/kb/rules/e-projects-2/#e-projects-131), [E-PROJECTS-141](/kb/rules/e-projects-2/#e-projects-141)) |
| Labour cost | timesheet read and either Administrator or field-level access to the costing rate | ([E-PROJECTS-132](/kb/rules/e-projects-2/#e-projects-132)) |
| Dashboard reports | enabled, permitted by report role and report permission, filtered to the project | ([E-PROJECTS-130](/kb/rules/e-projects-2/#e-projects-130)) |

### AST-R-120 Billing card [single pass]
Orders and invoices naming the project, newest first, with counts; invoices limited to 5 (pages of 20, negative start = 0), orders limited to 5 only when a list filter exists; unreadable kinds are reported absent, not zero. ([E-PROJECTS-108](/kb/rules/e-projects-1/#e-projects-108), [E-PROJECTS-109](/kb/rules/e-projects-1/#e-projects-109), [E-PROJECTS-110](/kb/rules/e-projects-1/#e-projects-110), [E-PROJECTS-042](/kb/rules/e-projects-1/#e-projects-042)) Amount per document = base net of rows counted through the header plus rows naming the project. ([E-PROJECTS-112](/kb/rules/e-projects-1/#e-projects-112)) The list filter is the header project if all documents use it, row project if all do, none if mixed. ([E-PROJECTS-111](/kb/rules/e-projects-1/#e-projects-111))

### AST-R-121 Ledger entries and accounts view access [single pass]
Needs project read and ledger read. ([E-PROJECTS-094](/kb/rules/e-projects-1/#e-projects-094)) Only non-cancelled entries of the project and company the user may read count; fiscal-year figures use posting date within the year, ends included. ([E-PROJECTS-100](/kb/rules/e-projects-1/#e-projects-100)) A ledger page lists profit-and-loss entries of the current fiscal year, newest first, 20 per page. ([E-PROJECTS-095](/kb/rules/e-projects-1/#e-projects-095), [E-PROJECTS-041](/kb/rules/e-projects-1/#e-projects-041)) The view reports the fiscal year containing today, currency, whether budgets are visible and manageable, permitted reports, one row per account and a monthly series. ([E-PROJECTS-096](/kb/rules/e-projects-1/#e-projects-096))

### AST-R-122 Accounts view figures [single pass]
Accounts shown: profit-and-loss accounts with ledger entries, an applicable budget, open order or request amounts, that the user may list, by root type descending then name. ([E-PROJECTS-097](/kb/rules/e-projects-1/#e-projects-097)) Read the ledger once by account and month. ([E-PROJECTS-099](/kb/rules/e-projects-1/#e-projects-099)) Actual = debit − credit, negated for income; for expense accounts committed = ordered + requested. ([E-PROJECTS-098](/kb/rules/e-projects-1/#e-projects-098))

- Ordered: over submitted, not Closed purchase orders dated in the fiscal year with amount > billed: (amount − billed) × conversion rate (1 if missing). ([E-PROJECTS-101](/kb/rules/e-projects-1/#e-projects-101))
- Requested: over submitted purchase material requests not Stopped, in the year, stock quantity > ordered: (stock quantity − ordered) × rate / conversion factor. ([E-PROJECTS-102](/kb/rules/e-projects-1/#e-projects-102))
- Only readable documents count; a type the user cannot read counts 0. ([E-PROJECTS-103](/kb/rules/e-projects-1/#e-projects-103))
- Monthly series: fiscal start to the earlier of today and year end; actual on expense accounts (only budgeted ones if any budget) and budget distribution, both cumulative. ([E-PROJECTS-104](/kb/rules/e-projects-1/#e-projects-104))

## Requirements: project budgets

### AST-R-123 Applicable budgets and distribution [single pass]
With budget read, use submitted budgets for the project and company whose period includes today; a later one for the same account replaces an earlier one. ([E-PROJECTS-105](/kb/rules/e-projects-1/#e-projects-105)) Distribution is summed by budget and month. ([E-PROJECTS-106](/kb/rules/e-projects-1/#e-projects-106)) Spend over the whole budget period (across fiscal years): spent is all of it, spent-to-date up to the end of the current month. ([E-PROJECTS-107](/kb/rules/e-projects-1/#e-projects-107))

### AST-R-124 Control stages, exceedance and status [single pass]
Stages in order: purchase order, material request, expense, cumulative, each with a flag and an annual and monthly action. ([E-PROJECTS-043](/kb/rules/e-projects-1/#e-projects-043)) Strongest rule = first Stop in stage order, else first Warn, else tracking only. ([E-PROJECTS-114](/kb/rules/e-projects-1/#e-projects-114)) Available = amount − spent − ordered − requested, may be negative. ([E-PROJECTS-113](/kb/rules/e-projects-1/#e-projects-113)) Compare per stage: order stage ordered amount; request stage requested; cumulative ordered + requested + actual; expense spend over the period (annual: spent; monthly: spent-to-date). Annual limit = amount; monthly limit = distribution up to and including the current month. Exceeded if round(value − limit) at amount precision > 0. ([E-PROJECTS-115](/kb/rules/e-projects-1/#e-projects-115)) Status: none without budget; blocked if any exceeded check is Stop; else over if an annual check; else over to date if only monthly; else ok. ([E-PROJECTS-116](/kb/rules/e-projects-1/#e-projects-116))

### AST-R-125 Add a budget from a project [single pass]
Needs project read (create and submit budget left to the permission system); actions Stop, Warn, Ignore; starting points and checked stages: Expense (expense), Purchase Order (order, expense), Material Request (request, order, expense). ([E-PROJECTS-044](/kb/rules/e-projects-1/#e-projects-044), [E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117)) An action or starting point outside these lists is refused. ([E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117)) Stages chosen get their flag, the annual action the chosen action and monthly Ignore; other flags 0. ([E-PROJECTS-118](/kb/rules/e-projects-1/#e-projects-118)) Custom period amounts must be one per period; equal distribution is turned off and each gets amount and percent = amount × 100 / budget. ([E-PROJECTS-119](/kb/rules/e-projects-1/#e-projects-119)) The budget is built against project and company with default years and submitted. ([E-PROJECTS-120](/kb/rules/e-projects-1/#e-projects-120), [E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117))

### AST-R-126 Fiscal years, periods, listing and dialog [single pass]
Enabled fiscal years with no company list or listing the company; a date before the first maps to the first, other unmatched to the last. ([E-PROJECTS-122](/kb/rules/e-projects-2/#e-projects-122)) Default years from project expected start (else today) to expected end (else the from year); refused with no usable year; flag when the end is beyond the last year. ([E-PROJECTS-121](/kb/rules/e-projects-2/#e-projects-121)) Periods follow the budget's splitting, flagged as inside the project dates (all if a date is missing). ([E-PROJECTS-123](/kb/rules/e-projects-2/#e-projects-123)) Listing shows all budgets of the project in every status. ([E-PROJECTS-124](/kb/rules/e-projects-2/#e-projects-124), [E-PROJECTS-064](/kb/rules/e-projects-1/#e-projects-064)) The add dialog offers expense accounts without budget, amount, split (default Monthly), equal distribution (default on), action (default Stop), check from (default Purchase Order). ([E-PROJECTS-065](/kb/rules/e-projects-1/#e-projects-065)) Unequal periods: each in-project period (all if none) gets round(amount / n, 2), the last the remainder; a total off by more than 0.01 is refused. ([E-PROJECTS-066](/kb/rules/e-projects-1/#e-projects-066))

## Requirements: overview

### AST-R-127 Overview access and tasks read [single pass]
Needs project read; sections fail independently. ([E-PROJECTS-199](/kb/rules/e-projects-2/#e-projects-199)) Fields hidden by permission level are blanked (not for Administrator). ([E-PROJECTS-200](/kb/rules/e-projects-2/#e-projects-200)) All non-template tasks the user may see are read; Completed and Cancelled are closed. ([E-PROJECTS-201](/kb/rules/e-projects-2/#e-projects-201), [E-PROJECTS-049](/kb/rules/e-projects-1/#e-projects-049)) Summary and next open milestone. ([E-PROJECTS-202](/kb/rules/e-projects-2/#e-projects-202)) The margin card uses stored billed and margin and is omitted if any margin field is hidden. ([E-PROJECTS-210](/kb/rules/e-projects-2/#e-projects-210), [E-PROJECTS-049](/kb/rules/e-projects-1/#e-projects-049))

### AST-R-128 Task urgency [single pass]
| Flag | Rule | Rules |
|---|---|---|
| Overdue | due date before today, except Pending Review with a future review date | ([E-PROJECTS-203](/kb/rules/e-projects-2/#e-projects-203)) |
| Due soon | due today to today + 7 | ([E-PROJECTS-203](/kb/rules/e-projects-2/#e-projects-203), [E-PROJECTS-049](/kb/rules/e-projects-1/#e-projects-049)) |
| Blocked | open, with a predecessor not Completed or Cancelled, ignoring its own subtasks | ([E-PROJECTS-204](/kb/rules/e-projects-2/#e-projects-204)) |
| Attention reason | Overdue, Blocked, Unassigned (not groups), Due Soon, in that order; a stored Overdue shows as Open unless the date test says so | ([E-PROJECTS-205](/kb/rules/e-projects-2/#e-projects-205)) |

The attention list sorts by reason, priority, due date, name; shows total and first 10. ([E-PROJECTS-206](/kb/rules/e-projects-2/#e-projects-206), [E-PROJECTS-049](/kb/rules/e-projects-1/#e-projects-049)) Statistics: open, due soon, overdue with largest lateness, logged hours against expected hours of non-cancelled non-group tasks. ([E-PROJECTS-207](/kb/rules/e-projects-2/#e-projects-207))

### AST-R-129 Outcomes and breakdowns [single pass]
For closed projects: finish date = latest completion of completed tasks; days late against expected end; counts of completed, cancelled, open and late. ([E-PROJECTS-208](/kb/rules/e-projects-2/#e-projects-208)) Open tasks of a closed project are listed. ([E-PROJECTS-209](/kb/rules/e-projects-2/#e-projects-209)) Status breakdown uses fixed order with overdue decided by date. ([E-PROJECTS-212](/kb/rules/e-projects-2/#e-projects-212), [E-PROJECTS-050](/kb/rules/e-projects-1/#e-projects-050)) Workload per assignee counts open non-group tasks, unassigned last. ([E-PROJECTS-213](/kb/rules/e-projects-2/#e-projects-213)) Delivery outcome per task: Cancelled, Still Open, No Due Date, Late, On Time. ([E-PROJECTS-214](/kb/rules/e-projects-2/#e-projects-214), [E-PROJECTS-050](/kb/rules/e-projects-1/#e-projects-050)) Completed non-group tasks are credited to current assignees and past non-cancelled to-dos. ([E-PROJECTS-215](/kb/rules/e-projects-2/#e-projects-215)) The delivery outcome and completed-by-assignee breakdowns exist only for closed projects. ([E-PROJECTS-211](/kb/rules/e-projects-2/#e-projects-211))

### AST-R-130 Planned against completed [single pass]
No chart for Manual method, Cancelled project, or all tasks cancelled or none. ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)) Weight = task weight (Task Weight method, non-zero total) else 1; planned = weight of tasks planned by the date; completed = weight of closed tasks by the date, plus at the latest point (not Task Completion) open weight × progress / 100; percent of total, 1 decimal. ([E-PROJECTS-218](/kb/rules/e-projects-2/#e-projects-218)) A task is planned on its due date, else project end, else chart end; closes on completion date else last change. A plan exists when at least half the tasks have due dates. ([E-PROJECTS-219](/kb/rules/e-projects-2/#e-projects-219)) Axis from the earliest of the expected start (without one, all task dates), Completed tasks' closing dates and today while open, to the latest of task dates, the start, expected end and today while open, in steps of 7 × max(1, ceil(span / (7 × 60))) days. ([E-PROJECTS-220](/kb/rules/e-projects-2/#e-projects-220), [E-PROJECTS-051](/kb/rules/e-projects-1/#e-projects-051)) Results report planned and completed points, counts of undated tasks, and for completed projects the worst gap. ([E-PROJECTS-217](/kb/rules/e-projects-2/#e-projects-217)) Gap = (planned − completed) / total × 100, largest positive with date. ([E-PROJECTS-221](/kb/rules/e-projects-2/#e-projects-221))

### AST-R-131 Unbilled time [single pass]
Needs timesheet read and the billing amount field; sums base billing amount and permitted billing hours of submitted, billable, uninvoiced rows of the project. ([E-PROJECTS-222](/kb/rules/e-projects-2/#e-projects-222), [E-PROJECTS-223](/kb/rules/e-projects-2/#e-projects-223))

## Requirements: tasks

### AST-R-132 Task save order [single pass]
Saving must run: inherit project from parent and push to children; group conversion check; default end date; date checks; progress check; status rules; reopen clearing; dependency text; template relations; completion date; default weight; parent is a group; completed parent; web form permission; project access. ([E-PROJECTS-233](/kb/rules/e-projects-2/#e-projects-233))

### AST-R-133 Parent, project and group rules [single pass]
| Rule | Rules |
|---|---|
| With a parent and new parent or project: a blank project takes the parent's (and company); a different project is refused | ([E-PROJECTS-250](/kb/rules/e-projects-3/#e-projects-250)) |
| Parent must be a group | ([E-PROJECTS-247](/kb/rules/e-projects-3/#e-projects-247)) |
| A group with children cannot become non-group | ([E-PROJECTS-248](/kb/rules/e-projects-3/#e-projects-248), [E-PROJECTS-072](/kb/rules/e-projects-1/#e-projects-072), [E-PROJECTS-270](/kb/rules/e-projects-3/#e-projects-270)) |
| A group cannot change project while direct children keep another | ([E-PROJECTS-252](/kb/rules/e-projects-3/#e-projects-252)) |
| An open task cannot be newly placed under a Completed parent | ([E-PROJECTS-253](/kb/rules/e-projects-3/#e-projects-253)) |
| A task with children cannot be deleted; delete needs project access, removes from parent dependencies and recalculates | ([E-PROJECTS-267](/kb/rules/e-projects-3/#e-projects-267)) |

### AST-R-134 Dates and weights [single pass]
With expected start and hours but no end, end = start + hours (clock hours). ([E-PROJECTS-236](/kb/rules/e-projects-2/#e-projects-236)) Expected and actual start must not follow their end. ([E-PROJECTS-234](/kb/rules/e-projects-2/#e-projects-234)) Weight is copied from the task type when blank, or when the type changed and the weight did not. ([E-PROJECTS-235](/kb/rules/e-projects-2/#e-projects-235)) Progress must be 0 to 100; Completed sets 100. ([E-PROJECTS-243](/kb/rules/e-projects-3/#e-projects-243)) Completion date must not be in the future. ([E-PROJECTS-246](/kb/rules/e-projects-3/#e-projects-246))

### AST-R-135 Date conflicts [single pass]
Conflicts: task ends after its parent (dates) ([E-PROJECTS-237](/kb/rules/e-projects-2/#e-projects-237)); group ends before a non-cancelled child (by at least a day, when its end changed) ([E-PROJECTS-238](/kb/rules/e-projects-2/#e-projects-238)); start or end outside the project expected dates ([E-PROJECTS-239](/kb/rules/e-projects-2/#e-projects-239)). A conflict is refused when the save is not a reschedule and the task is new or a conflicting field changed; old unchanged conflicts are ignored; during rescheduling it is only a warning. ([E-PROJECTS-240](/kb/rules/e-projects-2/#e-projects-240))

### AST-R-136 Task status rules [single pass]
- Template tasks are Template; a non-template Template becomes Open; a false Overdue becomes Working with actual hours else Open. ([E-PROJECTS-241](/kb/rules/e-projects-3/#e-projects-241))
- Completing needs every predecessor Completed or Cancelled; blank completion date becomes today; assignments close. ([E-PROJECTS-242](/kb/rules/e-projects-3/#e-projects-242))
- Reopening a Completed task clears completion date and person, and progress unless changed in the same save. ([E-PROJECTS-244](/kb/rules/e-projects-3/#e-projects-244))
- Completed closes assignments; Cancelled clears them. ([E-PROJECTS-256](/kb/rules/e-projects-3/#e-projects-256))

### AST-R-137 Overdue job [single pass]
A task is overdue when its expected end date is before today. Daily, all tasks not Cancelled, Completed or Template are re-evaluated (skipping Pending Review with a future review date); marking sets the status directly and recalculates the project. ([E-PROJECTS-268](/kb/rules/e-projects-3/#e-projects-268), [E-PROJECTS-269](/kb/rules/e-projects-3/#e-projects-269))

### AST-R-138 Dependencies and after-save effects [single pass]
After saving: tree positions, cycle check, leave old parent, reschedule dependents, recalculate projects, clear assignments, join parent's dependencies, in that order. ([E-PROJECTS-255](/kb/rules/e-projects-3/#e-projects-255)) Each task is added to its parent's dependencies ([E-PROJECTS-265](/kb/rules/e-projects-3/#e-projects-265)) and removed on reparent or delete ([E-PROJECTS-266](/kb/rules/e-projects-3/#e-projects-266)). The predecessor text skips a name contained in the text so far. ([E-PROJECTS-254](/kb/rules/e-projects-3/#e-projects-254)) A task must not depend on itself through others; the source search stops after 15 expansions each way. ([E-PROJECTS-258](/kb/rules/e-projects-3/#e-projects-258))

Design decision: check the full dependency graph, because a cycle breaks ordering.

 The task's project is recalculated unless the save came from the project; a project the task has just left is recalculated too. ([E-PROJECTS-257](/kb/rules/e-projects-3/#e-projects-257))

### AST-R-139 Rescheduling dependents [single pass]
Schedule end = later of expected and actual end. Dependents are tasks in the same project listing this one (not its parent); nothing moves without an end or when suppressed. ([E-PROJECTS-259](/kb/rules/e-projects-3/#e-projects-259)) Only dependents with a start and status Open, Working or Overdue move. A start at or before the end moves to the day after; when the end moved earlier and the dependent started the day after the old end, it moves back after the later of the new end and other predecessors, unless that is not earlier. Moves are saved as reschedules without the cycle check. ([E-PROJECTS-260](/kb/rules/e-projects-3/#e-projects-260)) "Earlier" means the old end's date is after the new end date. ([E-PROJECTS-261](/kb/rules/e-projects-3/#e-projects-261)) The new start keeps the time of day; the end shifts by the same amount; weekends and holidays are ignored. ([E-PROJECTS-262](/kb/rules/e-projects-3/#e-projects-262))

### AST-R-140 Task totals and time-driven status [single pass]
From submitted time logs: costing and billing totals, hours, earliest and latest times. ([E-PROJECTS-263](/kb/rules/e-projects-3/#e-projects-263)) Completed or Cancelled stays; else no rows gives Open, any row flagged completed gives Completed, else Working. ([E-PROJECTS-295](/kb/rules/e-projects-3/#e-projects-295))

### AST-R-141 Task and project access [single pass]
Saving a task needs select on affected projects (both on a project change; the current one on status, progress or weight change). ([E-PROJECTS-251](/kb/rules/e-projects-3/#e-projects-251)) In web forms a new or moved task needs write on the project or being its user. ([E-PROJECTS-264](/kb/rules/e-projects-3/#e-projects-264)) Bulk status change saves each task through normal checks. ([E-PROJECTS-272](/kb/rules/e-projects-3/#e-projects-272))

### AST-R-142 Task lists, tree and screens [single pass]
Project task list needs project read, a permitted sort field and direction; 50 rows, empty last, options sorted by position. ([E-PROJECTS-191](/kb/rules/e-projects-2/#e-projects-191), [E-PROJECTS-192](/kb/rules/e-projects-2/#e-projects-192), [E-PROJECTS-057](/kb/rules/e-projects-1/#e-projects-057)) Tree children, roots, add one and add many follow permissions; All Tasks or the project itself as parent means root. ([E-PROJECTS-274](/kb/rules/e-projects-3/#e-projects-274), [E-PROJECTS-275](/kb/rules/e-projects-3/#e-projects-275), [E-PROJECTS-276](/kb/rules/e-projects-3/#e-projects-276), [E-PROJECTS-075](/kb/rules/e-projects-1/#e-projects-075)) Search by name or subject. ([E-PROJECTS-331](/kb/rules/e-projects-3/#e-projects-331), [E-PROJECTS-271](/kb/rules/e-projects-3/#e-projects-271)) Making a timesheet from a task copies project, hours, completion. ([E-PROJECTS-273](/kb/rules/e-projects-3/#e-projects-273)) Picker restrictions and group conversion on the form. ([E-PROJECTS-071](/kb/rules/e-projects-1/#e-projects-071)) List, calendar, board (no dragging into Overdue) and inline edits. ([E-PROJECTS-073](/kb/rules/e-projects-1/#e-projects-073), [E-PROJECTS-074](/kb/rules/e-projects-1/#e-projects-074), [E-PROJECTS-058](/kb/rules/e-projects-1/#e-projects-058), [E-PROJECTS-059](/kb/rules/e-projects-1/#e-projects-059), [E-PROJECTS-060](/kb/rules/e-projects-1/#e-projects-060)) Saving a dialog must refuse concurrent changes and save only changed values. ([E-PROJECTS-060](/kb/rules/e-projects-1/#e-projects-060)) A board is created per project on request. ([E-PROJECTS-190](/kb/rules/e-projects-2/#e-projects-190)) Customer name helper exists with no caller. ([E-PROJECTS-232](/kb/rules/e-projects-2/#e-projects-232)) A helper detects changed rows. ([E-PROJECTS-249](/kb/rules/e-projects-3/#e-projects-249))

## Requirements: progress collection

### AST-R-143 Which projects and when [single pass]
Only projects with collection on, status Open and the matching frequency. ([E-PROJECTS-178](/kb/rules/e-projects-2/#e-projects-178)) Hourly: within from–to inclusive, wrapping past midnight. ([E-PROJECTS-179](/kb/rules/e-projects-2/#e-projects-179)) Daily, twice daily, weekly (named weekday) after their times; ([E-PROJECTS-180](/kb/rules/e-projects-2/#e-projects-180)) number due = times passed today − updates already today, at least 0. ([E-PROJECTS-181](/kb/rules/e-projects-2/#e-projects-181))

### AST-R-144 Sending and collecting [single pass]
Nothing on a project holiday or with no users; else create a project update (sent 0) and send each enabled user a copy with replies to the incoming mailbox. ([E-PROJECTS-182](/kb/rules/e-projects-2/#e-projects-182)) One tracked copy per recipient, unlinked from the timeline. ([E-PROJECTS-183](/kb/rules/e-projects-2/#e-projects-183)) Replies of today's unsent updates are appended once. ([E-PROJECTS-184](/kb/rules/e-projects-2/#e-projects-184)) When per-user copies exist only a direct reply from the copy's recipient (case ignored) counts, otherwise the sender is credited; the author must be a project user; content is sanitised. ([E-PROJECTS-185](/kb/rules/e-projects-2/#e-projects-185)) Yesterday's unsent updates are mailed to enabled users and marked sent. ([E-PROJECTS-186](/kb/rules/e-projects-2/#e-projects-186))

### AST-R-145 Manual reminder [single pass]
Restricted to Projects Manager; processes all projects, counting draft updates and listing yesterday's, and mails every project user unless any holiday is dated today. ([E-PROJECTS-227](/kb/rules/e-projects-2/#e-projects-227), [E-PROJECTS-228](/kb/rules/e-projects-2/#e-projects-228)) See part 5 before copying.

## Requirements: timesheets

### AST-R-146 Save order [single pass]
Status; user; missing from times; row date checks; hours and billing hours; project, task, activity and overlap checks; access; cancelled tasks; header dates; exchange rate; rates and amounts; totals and percent billed. ([E-PROJECTS-278](/kb/rules/e-projects-3/#e-projects-278))

### AST-R-147 Times and hours [single pass]
A missing from time = to time − hours (positive hours). ([E-PROJECTS-296](/kb/rules/e-projects-3/#e-projects-296)) Negative hours or end before start are refused. ([E-PROJECTS-297](/kb/rules/e-projects-3/#e-projects-297)) With from time and hours, to time = from + hours when different by a second or more. ([E-PROJECTS-299](/kb/rules/e-projects-3/#e-projects-299)) With both times, hours = difference in hours; more billing hours than worked warns only. ([E-PROJECTS-286](/kb/rules/e-projects-3/#e-projects-286)) Billing hours: 0 when not billable; a billable row takes worked hours when billing hours are zero or worked hours changed but billing hours did not. ([E-PROJECTS-287](/kb/rules/e-projects-3/#e-projects-287)) Row dates: header start = earliest from date, end = latest to date; user = employee's user, else owner. ([E-PROJECTS-291](/kb/rules/e-projects-3/#e-projects-291)) Form behaviour: times and hours follow each other, hours = seconds / 3600. ([E-PROJECTS-082](/kb/rules/e-projects-1/#e-projects-082))

### AST-R-148 Row project, activity and task checks [single pass]
Each row: set end, check overlap, take the task's project when blank, check header project and task project; check a disabled activity type (always for drafts, else when changed). ([E-PROJECTS-298](/kb/rules/e-projects-3/#e-projects-298), [E-PROJECTS-300](/kb/rules/e-projects-3/#e-projects-300)) A header project forces every row's project; a task's project, when it has one, must equal the row's. ([E-PROJECTS-301](/kb/rules/e-projects-3/#e-projects-301)) Disabled activity types are refused. ([E-PROJECTS-302](/kb/rules/e-projects-3/#e-projects-302)) No time on cancelled tasks. ([E-PROJECTS-281](/kb/rules/e-projects-3/#e-projects-281)) Pickers: active employees; non-group, non-cancelled tasks; open projects (of the customer). ([E-PROJECTS-076](/kb/rules/e-projects-1/#e-projects-076)) Header project and task choices fill row projects. ([E-PROJECTS-083](/kb/rules/e-projects-1/#e-projects-083))

### AST-R-149 Overlap [single pass]
Rows must not overlap other draft or submitted logs of the same user and of the same employee, unless the respective ignore setting is on or the value is empty; also within the sheet. ([E-PROJECTS-303](/kb/rules/e-projects-3/#e-projects-303)) Overlap = starts or ends strictly inside, or covers entirely; end-to-start touching is allowed. ([E-PROJECTS-304](/kb/rules/e-projects-3/#e-projects-304)) 

Design decision: the check must be safe against concurrent saves, because two sheets saved at once would otherwise both pass.

### AST-R-150 Exchange rate [single pass]
Company currency or none: 1. Currency changed and rate unchanged: fetch for the start date. Rate 0 or 1: replaced by the lookup when found (0 takes even an empty result); other rates kept. ([E-PROJECTS-279](/kb/rules/e-projects-3/#e-projects-279)) Submit refuses a zero rate. ([E-PROJECTS-280](/kb/rules/e-projects-3/#e-projects-280)) Form fetches and labels currencies. ([E-PROJECTS-089](/kb/rules/e-projects-1/#e-projects-089), [E-PROJECTS-077](/kb/rules/e-projects-1/#e-projects-077))

### AST-R-151 Rates and amounts [single pass]
A missing costing rate, or billing rate on a billable row, is filled from the activity rates when the row has an activity and the exchange rate is non-zero; entered rates are kept. Billing = billing rate × billing hours, costing = costing rate × hours; base = × exchange rate, rounded to field precision. ([E-PROJECTS-306](/kb/rules/e-projects-3/#e-projects-306)) On an employee change, rates still equal to the saved ones are refetched. ([E-PROJECTS-305](/kb/rules/e-projects-3/#e-projects-305)) A form computes the same without rounding. ([E-PROJECTS-085](/kb/rules/e-projects-1/#e-projects-085), [E-PROJECTS-084](/kb/rules/e-projects-1/#e-projects-084))

### AST-R-152 Totals, billing percent and status [single pass]
All rows add hours and costing; billable rows add billable hours and billing amount; billable rows with an invoice add to billed; non-billable rows get billing rate 0. ([E-PROJECTS-288](/kb/rules/e-projects-3/#e-projects-288), [E-PROJECTS-086](/kb/rules/e-projects-1/#e-projects-086)) Percent billed = billed / billable amount × 100 when both positive, else billed / billable hours × 100 when both positive, else 0. ([E-PROJECTS-289](/kb/rules/e-projects-3/#e-projects-289)) Status follows draft, submitted, cancelled; Billed at ≥ 100, Partially Billed between 0 and 100; Completed when the header carries an invoice. ([E-PROJECTS-290](/kb/rules/e-projects-3/#e-projects-290), [E-PROJECTS-067](/kb/rules/e-projects-1/#e-projects-067), [E-PROJECTS-090](/kb/rules/e-projects-1/#e-projects-090))

### AST-R-153 Submit, change after submit, cancel, discard [single pass]
Submit needs a from time (later saves may have only a to time), activity type when there is an employee, non-zero hours. ([E-PROJECTS-293](/kb/rules/e-projects-3/#e-projects-293)) Then update tasks (totals, status; a completion takes the last completed log date, capped at today) and projects. ([E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294)) After submit, access is checked for rows whose totals change or are removed, then rechecked and updated. ([E-PROJECTS-283](/kb/rules/e-projects-3/#e-projects-283), [E-PROJECTS-284](/kb/rules/e-projects-3/#e-projects-284)) Cancel refuses changes to rows, checks access, updates tasks and projects. ([E-PROJECTS-292](/kb/rules/e-projects-3/#e-projects-292)) Discarding a draft sets Cancelled without validation. ([E-PROJECTS-282](/kb/rules/e-projects-3/#e-projects-282))

### AST-R-154 Access for time logs [single pass]
Unless permissions are ignored, the user needs select on every task, every project and each task's current project, since these are saved without permission checks. ([E-PROJECTS-285](/kb/rules/e-projects-3/#e-projects-285))

### AST-R-155 Invoicing time [single pass]
A submitted sheet with unbilled billable hours yields, to a user with read on the sheet, an unsaved sales invoice: refused with no billable hours or all billed. Rate = (billable amount − billed) / (billable hours − billed); project = header's or the single one of unbilled rows; one link row per unbilled log. ([E-PROJECTS-312](/kb/rules/e-projects-3/#e-projects-312), [E-PROJECTS-078](/kb/rules/e-projects-1/#e-projects-078)) Unbilled logs are offered filtered by project, sheet, customer and dates to permitted users. ([E-PROJECTS-308](/kb/rules/e-projects-3/#e-projects-308)) Converted amount of one log ([E-PROJECTS-309](/kb/rules/e-projects-3/#e-projects-309)); sheet picker (Submitted or Payslip with billable amount) ([E-PROJECTS-310](/kb/rules/e-projects-3/#e-projects-310)); billable figures of a sheet ([E-PROJECTS-311](/kb/rules/e-projects-3/#e-projects-311)). Cancelling a sales invoice unlinks its logs and recalculates, without validation. ([E-PROJECTS-307](/kb/rules/e-projects-3/#e-projects-307))

### AST-R-156 Screens, timer and calendar [single pass]
The timer starts or resumes a row, records expected hours and warns once. ([E-PROJECTS-079](/kb/rules/e-projects-1/#e-projects-079), [E-PROJECTS-080](/kb/rules/e-projects-1/#e-projects-080), [E-PROJECTS-081](/kb/rules/e-projects-1/#e-projects-081)) Quick-create from a project fills project and company. ([E-PROJECTS-053](/kb/rules/e-projects-1/#e-projects-053)) Form pickers, panels, events, buttons, duplicate, estimate and budgets. ([E-PROJECTS-054](/kb/rules/e-projects-1/#e-projects-054), [E-PROJECTS-055](/kb/rules/e-projects-1/#e-projects-055), [E-PROJECTS-056](/kb/rules/e-projects-1/#e-projects-056), [E-PROJECTS-061](/kb/rules/e-projects-1/#e-projects-061), [E-PROJECTS-063](/kb/rules/e-projects-1/#e-projects-063), [E-PROJECTS-064](/kb/rules/e-projects-1/#e-projects-064)) Calendar events of draft and submitted logs. ([E-PROJECTS-315](/kb/rules/e-projects-3/#e-projects-315), [E-PROJECTS-090](/kb/rules/e-projects-1/#e-projects-090)) Portal lists show a customer's projects and invoiced or project timesheets. ([E-PROJECTS-175](/kb/rules/e-projects-2/#e-projects-175), [E-PROJECTS-316](/kb/rules/e-projects-3/#e-projects-316), [E-PROJECTS-048](/kb/rules/e-projects-1/#e-projects-048)) Web task form. ([E-PROJECTS-332](/kb/rules/e-projects-3/#e-projects-332)) User search and cost center lookup are permission checked. ([E-PROJECTS-176](/kb/rules/e-projects-2/#e-projects-176), [E-PROJECTS-177](/kb/rules/e-projects-2/#e-projects-177)) Project Update browser naming and data. ([E-PROJECTS-069](/kb/rules/e-projects-1/#e-projects-069)) Task template picker. ([E-PROJECTS-068](/kb/rules/e-projects-1/#e-projects-068))

## Reports

### AST-R-157 Project and time reports [single pass]
| Report | Content | Rules |
|---|---|---|
| Daily timesheet summary | submitted logs in a date range, one row per log | ([E-PROJECTS-091](/kb/rules/e-projects-1/#e-projects-091), [E-PROJECTS-317](/kb/rules/e-projects-3/#e-projects-317), [E-PROJECTS-318](/kb/rules/e-projects-3/#e-projects-318)) |
| Delayed tasks | delay = completion (else today) − expected end; 0 for Completed without date or no end; excludes Template and Cancelled; chart delayed or on track | ([E-PROJECTS-319](/kb/rules/e-projects-3/#e-projects-319), [E-PROJECTS-320](/kb/rules/e-projects-3/#e-projects-320), [E-PROJECTS-321](/kb/rules/e-projects-3/#e-projects-321)) |
| Project summary | tasks total, completed, overdue; chart of first 30; counts are not permission filtered | ([E-PROJECTS-092](/kb/rules/e-projects-1/#e-projects-092), [E-PROJECTS-322](/kb/rules/e-projects-3/#e-projects-322), [E-PROJECTS-323](/kb/rules/e-projects-3/#e-projects-323)) |
| Project stock tracking | purchased (receipts and stock-updating invoices), issued (stock entry rows without target warehouse), delivered (negated value difference); no permission filter | ([E-PROJECTS-324](/kb/rules/e-projects-3/#e-projects-324), [E-PROJECTS-325](/kb/rules/e-projects-3/#e-projects-325), [E-PROJECTS-326](/kb/rules/e-projects-3/#e-projects-326), [E-PROJECTS-327](/kb/rules/e-projects-3/#e-projects-327)) |
| Timesheet billing summary | hours, billing hours, base billing amount; drafts optional; totals before grouping | ([E-PROJECTS-093](/kb/rules/e-projects-1/#e-projects-093), [E-PROJECTS-328](/kb/rules/e-projects-3/#e-projects-328), [E-PROJECTS-329](/kb/rules/e-projects-3/#e-projects-329), [E-PROJECTS-330](/kb/rules/e-projects-3/#e-projects-330), [E-PROJECTS-052](/kb/rules/e-projects-1/#e-projects-052)) |
| Project timeline | per-day count of logs over the last year | ([E-PROJECTS-174](/kb/rules/e-projects-2/#e-projects-174)) |
| Dashboards, links and indexes | | ([E-PROJECTS-229](/kb/rules/e-projects-2/#e-projects-229), [E-PROJECTS-230](/kb/rules/e-projects-2/#e-projects-230), [E-PROJECTS-277](/kb/rules/e-projects-3/#e-projects-277)) |
