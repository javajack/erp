# Employee expenses, advances and lifecycle

## Purpose and scope

This chapter follows employee money and responsibilities from hiring to departure. Its source is the HRMS version-16 revision `e1cfb4c16c6370ef857a32c7898effe4c5387c2d` pinned for the review of 26 December 2026. The rules cover document metadata, server actions, scheduled work, browser defaults and the accounting interfaces used here. Test citations identify examples in the source tree. No application code was run.

Keep three questions separate. How much did the employee request? How much did the reviewer sanction? How much remains to pay or recover? Approval and settlement change through different events. For example, a partially funded advance can become Claimed when all the money actually paid has been used (H-CLAIMS-LIFECYCLE-037). A claim covered by advances can become Paid without a bank payment (H-CLAIMS-LIFECYCLE-172).

## Entities

The last column links to the full field contract, including link targets, naming, role grants, defaults and conditions. Child tables have no independent submission cycle here. A submittable type still requires an effective submit permission. In particular the listed role grants for Exit Interview and Travel Request omit submit.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Asset Request | Request to issue or return equipment | Decision, date, reason | Employee, Asset, Asset Movement | Submittable, rename enabled, tracked · H-CLAIMS-LIFECYCLE-325 to H-CLAIMS-LIFECYCLE-335 |
| Bank Details Change Request | Requested salary bank replacement | Bank, account, proof, decision | Employee | Submittable, rename enabled, tracked · H-CLAIMS-LIFECYCLE-336 to H-CLAIMS-LIFECYCLE-344 |
| Employee Advance | Cash requested for employee spending | Request, paid, claimed, returned, currency | Employee, payment and claim references | Submittable, tracked · H-CLAIMS-LIFECYCLE-345 to H-CLAIMS-LIFECYCLE-358 |
| Employee Boarding Activity | One scheduled responsibility | Weight, offset, duration, assignee | Boarding templates, Task | Child, tracked · H-CLAIMS-LIFECYCLE-359 to H-CLAIMS-LIFECYCLE-366 |
| Employee Onboarding | Hiring project | Offer, joining date, start, status | Employee, Project, activities | Submittable, tracked · H-CLAIMS-LIFECYCLE-367 to H-CLAIMS-LIFECYCLE-378 |
| Employee Onboarding Template | Reusable hiring plan | Title and organizational scope | Onboarding, activities | Standalone, tracked · H-CLAIMS-LIFECYCLE-379 to H-CLAIMS-LIFECYCLE-383 |
| Employee Promotion | Effective change of role and pay | Date, current and revised compensation | Employee, property changes, salary assignment | Submittable, tracked · H-CLAIMS-LIFECYCLE-384 to H-CLAIMS-LIFECYCLE-403 |
| Employee Property History | One changed property | Field, old and new values | Promotion or transfer | Child, tracked · H-CLAIMS-LIFECYCLE-404 to H-CLAIMS-LIFECYCLE-406 |
| Employee Separation | Departure project | Notice, start, activities, status | Employee, Project | Submittable, tracked · H-CLAIMS-LIFECYCLE-407 to H-CLAIMS-LIFECYCLE-416 |
| Employee Separation Template | Reusable departure plan | Title, company, grade | Separation, activities | Standalone, tracked · H-CLAIMS-LIFECYCLE-417 to H-CLAIMS-LIFECYCLE-421 |
| Employee Skill | One skill assessment | Proficiency and evaluation date | Skill map, Skill | Child, tracked · H-CLAIMS-LIFECYCLE-422 to H-CLAIMS-LIFECYCLE-424 |
| Employee Skill Map | Employee capabilities | Designation, skills, training | One map per employee | Standalone · H-CLAIMS-LIFECYCLE-425 to H-CLAIMS-LIFECYCLE-429 |
| Employee Transfer | Reassignment within or between companies | Effective date and replacement option | Original and replacement Employee | Submittable, tracked · H-CLAIMS-LIFECYCLE-430 to H-CLAIMS-LIFECYCLE-437 |
| Exit Interview | Departure discussion | Meeting date, outcome, questionnaire | Employee, interviewers | Submittable, rename enabled, tracked · H-CLAIMS-LIFECYCLE-438 to H-CLAIMS-LIFECYCLE-451 |
| Expense Claim | Expense reimbursement voucher | Sanctions, taxes, advances, payable | Employee, project, payment vouchers | Submittable · H-CLAIMS-LIFECYCLE-452 to H-CLAIMS-LIFECYCLE-481 |
| Expense Claim Account | Company expense mapping | Default account | Claim type and Company | Child · H-CLAIMS-LIFECYCLE-482 to H-CLAIMS-LIFECYCLE-483 |
| Expense Claim Advance | Application of a payment to a claim | Paid, unclaimed, return, allocation, rate | Advance and payment reference | Child · H-CLAIMS-LIFECYCLE-484 to H-CLAIMS-LIFECYCLE-493 |
| Expense Claim Detail | One expense line | Date, claimed and sanctioned amounts | Claim type, account, project | Child · H-CLAIMS-LIFECYCLE-494 to H-CLAIMS-LIFECYCLE-500 |
| Expense Claim Type | Classification of spend | Description and deferral choice | Company account rows | Standalone, rename enabled · H-CLAIMS-LIFECYCLE-501 to H-CLAIMS-LIFECYCLE-504 |
| Expense Taxes and Charges | One claim tax or charge | Rate, tax and total | Account, cost center, project | Child, tracked · H-CLAIMS-LIFECYCLE-505 to H-CLAIMS-LIFECYCLE-510 |
| Full and Final Asset | Property to return or buy out | Custody, actual cost and recovery | Settlement and Asset Movement | Child, tracked · H-CLAIMS-LIFECYCLE-511 to H-CLAIMS-LIFECYCLE-516 |
| Full and Final Outstanding Statement | One amount payable or recoverable | Settlement decision, amount, payroll flag | Statement and dynamic reference | Child, tracked · H-CLAIMS-LIFECYCLE-517 to H-CLAIMS-LIFECYCLE-522 |
| Full and Final Statement | Employee exit reconciliation | Departure date, totals and payment status | Outstanding items, assets, journal | Submittable, tracked · H-CLAIMS-LIFECYCLE-523 to H-CLAIMS-LIFECYCLE-532 |
| Travel Itinerary | A leg of employee travel | Route, dates, lodging and advance choice | Travel request | Child, tracked · H-CLAIMS-LIFECYCLE-533 to H-CLAIMS-LIFECYCLE-543 |
| Travel Request | Trip funding request | Purpose, funding, traveler and identity | Employee, itinerary, costs | Submittable, tracked · H-CLAIMS-LIFECYCLE-544 to H-CLAIMS-LIFECYCLE-556 |
| Travel Request Costing | Projected travel expenditure | Sponsored, funded and total amounts | Travel request and expense type | Child, tracked · H-CLAIMS-LIFECYCLE-557 to H-CLAIMS-LIFECYCLE-560 |
| Vehicle Log | Odometer and spending record | Readings, fuel, price and service | Vehicle, Employee, claim | Submittable, tracked · H-CLAIMS-LIFECYCLE-561 to H-CLAIMS-LIFECYCLE-569 |
| Vehicle Service | Service performed on a vehicle | Type, frequency, expense | Log and service item | Child, tracked · H-CLAIMS-LIFECYCLE-570 to H-CLAIMS-LIFECYCLE-572 |
| Vehicle Service Item | Reusable maintenance classification | Unique service item | Vehicle service rows | Standalone, rename enabled · H-CLAIMS-LIFECYCLE-573 to H-CLAIMS-LIFECYCLE-575 |

## Lifecycle and states

Document status distinguishes draft, submitted and cancelled. A business status may differ. Discard retains the cancelled state explicitly for requests, advances, claims, interviews and statements (H-CLAIMS-LIFECYCLE-019, H-CLAIMS-LIFECYCLE-038, H-CLAIMS-LIFECYCLE-154, H-CLAIMS-LIFECYCLE-140, H-CLAIMS-LIFECYCLE-240). Cancelling a submitted document can reverse other records. An amendment must not reuse activity task links (H-CLAIMS-LIFECYCLE-001). The field rules identify values excluded when copying. Naming precedence, counters, amendment suffixes, field-based names and the fallback identifier are defined in H-CLAIMS-LIFECYCLE-601 through H-CLAIMS-LIFECYCLE-608.

| Record | What drives the state | Rule |
|---|---|---|
| Advance | On submitted documents compare claimed, returned and combined totals with paid, in that order, before classifying funding. | H-CLAIMS-LIFECYCLE-037 |
| Claim | Rejection wins for a rejected submission. Approved submissions use the immediate flag, sanctions, residual and reimbursements. A zero sanction can leave Submitted. | H-CLAIMS-LIFECYCLE-172 |
| Boarding | Project progress defaults to Pending, is In Process strictly between zero and full completion and Completed at exactly full completion. | H-CLAIMS-LIFECYCLE-009, H-CLAIMS-LIFECYCLE-324 |
| Statement | Insertion sets Unpaid. A referencing journal submission sets Paid and cancellation resets Unpaid, without summing journal amounts. | H-CLAIMS-LIFECYCLE-221, H-CLAIMS-LIFECYCLE-238 |
| Interview | Only a Completed interview can be submitted, which writes the interview date to the employee field `held_on`. Cancellation clears that field and sets the status to Cancelled. | H-CLAIMS-LIFECYCLE-140 |
| Timesheet | Billing percentage can supersede document status. A slip supersedes billing, then a slip with an invoice yields Completed. | H-CLAIMS-LIFECYCLE-318, H-CLAIMS-LIFECYCLE-614 |
| Checklist (unconnected mixin) | Draft is Pending; submitted is Completed when every row is completed or skipped, otherwise In Process or one of two preboarding values that the field options do not list. | H-CLAIMS-LIFECYCLE-081 |

Cancelling a final statement does not change its `status`, so a cancelled statement keeps Paid or Unpaid, and the framework refuses the cancellation while a submitted journal still references it (H-CLAIMS-LIFECYCLE-642). Cancelling a boarding document keeps the last `boarding_status` (H-CLAIMS-LIFECYCLE-007).

## Main flows

### Hire, change and release an employee

1. Choose an accepted submitted offer. Load template activities and check for duplicate onboarding. Submit to create the project, schedule missing tasks and assign explicit users plus enabled role members. Holiday shifting treats both endpoints independently (H-CLAIMS-LIFECYCLE-002 through H-CLAIMS-LIFECYCLE-008, H-CLAIMS-LIFECYCLE-060, H-CLAIMS-LIFECYCLE-065). Submission as a whole fails when the composed project name already exists, when no holiday list can be resolved, when a task date falls outside the Task or Project date limits, or when assignment is not permitted (H-CLAIMS-LIFECYCLE-002, H-CLAIMS-LIFECYCLE-005, H-CLAIMS-LIFECYCLE-616, H-CLAIMS-LIFECYCLE-617). The boarding document's `notify_users_by_email` flag does not suppress these assignment notifications (H-CLAIMS-LIFECYCLE-004, H-CLAIMS-LIFECYCLE-617).
2. Check required tasks when mapping an employee or validating an employee linked to an unfinished submitted onboarding. Both completion and cancellation of a required task qualify. Employee insertion can update the applicant and offer even if the offer remains a draft (H-CLAIMS-LIFECYCLE-061, H-CLAIMS-LIFECYCLE-063, H-CLAIMS-LIFECYCLE-273 through H-CLAIMS-LIFECYCLE-276).
3. Protect employee-controlled edits using the previous linked user. Employee updates grant approver roles, and User validation restores applicable roles. Deletion releases a transfer link and triggers a refetch (H-CLAIMS-LIFECYCLE-272, H-CLAIMS-LIFECYCLE-274, H-CLAIMS-LIFECYCLE-277 through H-CLAIMS-LIFECYCLE-279).
4. Promotion previews evaluate proposed employee fields before payroll formulas. Submission saves history and revised cost. Both letter formats choose role changes and pay using H-CLAIMS-LIFECYCLE-599 and H-CLAIMS-LIFECYCLE-600. A separate action prepares a draft salary assignment, and cancellation deletes linked drafts or cancels submitted assignments (H-CLAIMS-LIFECYCLE-104 through H-CLAIMS-LIFECYCLE-124). Transfers can instead copy the employee, move the user and mark the old employee Left. The replacement link must be empty before that transfer can be cancelled (H-CLAIMS-LIFECYCLE-133 through H-CLAIMS-LIFECYCLE-136). Promotion cancellation restores the cost captured on the promotion, which need not be the earlier Employee value (H-CLAIMS-LIFECYCLE-122).
5. Separation reuses project and task creation. A save after submission adds tasks only for rows without one, and cancellation deletes every task of the project, including tasks no row points to. The deletion skips link checks but not permission checks (H-CLAIMS-LIFECYCLE-007, H-CLAIMS-LIFECYCLE-064). Project progress drives `boarding_status` through the default, progress-based or weighted percentage methods (H-CLAIMS-LIFECYCLE-009, H-CLAIMS-LIFECYCLE-324). The direct completion action writes Completed to tasks and project without running their validations (H-CLAIMS-LIFECYCLE-062). The exit questionnaire requires batch-wide write access and both settings. Sent records are skipped. If any selected employee has no email address the closing summary itself raises an error (H-CLAIMS-LIFECYCLE-137 through H-CLAIMS-LIFECYCLE-144).

The alternative checklist in H-CLAIMS-LIFECYCLE-071 through H-CLAIMS-LIFECYCLE-103 declares row planning, progress, dependency and assignment actions. Its imports and data model differ from the project controller in this checkout. Treat it as unconnected until the missing dependencies and class binding are established.

Its intended flow is as follows.

1. Pick the newest matching template and default each row's action, reference type, progress and due date (H-CLAIMS-LIFECYCLE-072, H-CLAIMS-LIFECYCLE-073, H-CLAIMS-LIFECYCLE-079, H-CLAIMS-LIFECYCLE-633).
2. While draft, plan rows: add, remove locally added rows, reorder, set due dates and assignees (H-CLAIMS-LIFECYCLE-085, H-CLAIMS-LIFECYCLE-086, H-CLAIMS-LIFECYCLE-089 through H-CLAIMS-LIFECYCLE-094, H-CLAIMS-LIFECYCLE-620). Reordering does not recompute states (H-CLAIMS-LIFECYCLE-094).
3. After submission, automatic rows complete from evidence such as a user, an employee, a sent letter or an assignment; manual rows are completed, reopened, skipped or marked In Progress or Stuck (H-CLAIMS-LIFECYCLE-076 through H-CLAIMS-LIFECYCLE-078, H-CLAIMS-LIFECYCLE-095 through H-CLAIMS-LIFECYCLE-099). ToDo records follow the rows (H-CLAIMS-LIFECYCLE-080, H-CLAIMS-LIFECYCLE-082 through H-CLAIMS-LIFECYCLE-084).
4. Lock reasons are information only and do not block completion (H-CLAIMS-LIFECYCLE-075). Mandatory rows gate employee creation (H-CLAIMS-LIFECYCLE-074). Duplicate-action, circular-requirement, NDA print format and standard-activity helpers exist, some without any caller (H-CLAIMS-LIFECYCLE-100 through H-CLAIMS-LIFECYCLE-103).

### Request, spend and reimburse

1. Select employee, currency and receivable account. Validation resets settlement counters. Submission can fill a domestic default. Use the outgoing payment factory to prepare payment and the advance ledger to derive actual funding (H-CLAIMS-LIFECYCLE-032 through H-CLAIMS-LIFECYCLE-045, H-CLAIMS-LIFECYCLE-302 through H-CLAIMS-LIFECYCLE-309, H-CLAIMS-LIFECYCLE-319).
2. Build a claim from an advance, delivery trip or vehicle log, or enter expenses directly. Candidate advances expand to individual payment rows. Apply older unreferenced claims against the oldest payments first. Deduct returns before allocation (H-CLAIMS-LIFECYCLE-193 through H-CLAIMS-LIFECYCLE-199, H-CLAIMS-LIFECYCLE-250). Drafting from an advance does not test the advance's status or eligibility (H-CLAIMS-LIFECYCLE-194). The delivery trip button appears only for a submitted trip with an employee, a limit the server method does not repeat (H-CLAIMS-LIFECYCLE-641).
3. Check employee scope and sanctions. Sum rounded rows, validate advances against the then-current taxes, fill accounts and dimensions, recompute taxes and status, and only then apply the final immediate-payment override (H-CLAIMS-LIFECYCLE-145 through H-CLAIMS-LIFECYCLE-172). On the form, entering a new expense amount resets its sanction. Changing the residual redistributes advances in display order (H-CLAIMS-LIFECYCLE-213, H-CLAIMS-LIFECYCLE-217).
4. Submission updates projects and tasks, posts qualifying expenses, refreshes reimbursement and advances and creates any exchange journal. Payment and journal events recalculate reimbursement. A submitted unreconciliation does so too (H-CLAIMS-LIFECYCLE-173, H-CLAIMS-LIFECYCLE-177 through H-CLAIMS-LIFECYCLE-192). Reposting after submission is restricted to specific accounting field changes (H-CLAIMS-LIFECYCLE-174).
5. Cancellation rebuilds project costs, reverses eligible entries, refreshes balances, publishes changes and removes references. It does not cancel the exchange journal, which stays submitted (H-CLAIMS-LIFECYCLE-593). Advance cancellation has its own optional unlink policy (H-CLAIMS-LIFECYCLE-046, H-CLAIMS-LIFECYCLE-047, H-CLAIMS-LIFECYCLE-175, H-CLAIMS-LIFECYCLE-176). Vehicle cancellation separately handles linked draft claims before adjusting the latest reading (H-CLAIMS-LIFECYCLE-249, H-CLAIMS-LIFECYCLE-253).

### Settle departures

1. Require the relieving date. Load withheld slips into an empty payable table, create missing component placeholders, reconcile all positive advance balances and reconstruct assets only for an empty asset table (H-CLAIMS-LIFECYCLE-221 through H-CLAIMS-LIFECYCLE-227).
2. Select readable references and settle both sides. Return each owned asset marked for return or choose recovery. Cost recovery increases receivables. Placeholders are blank: the loader does not search gratuities, claims, encashments, bonuses or loans (H-CLAIMS-LIFECYCLE-224). Loan handling is conditional on the Lending installation, and its accrual call fails on the first unaccrued schedule line with the pinned lending code (H-CLAIMS-LIFECYCLE-228 through H-CLAIMS-LIFECYCLE-231, H-CLAIMS-LIFECYCLE-236, H-CLAIMS-LIFECYCLE-237, H-CLAIMS-LIFECYCLE-241 through H-CLAIMS-LIFECYCLE-244).
3. Prepare a bank journal from an Unpaid submitted statement in the browser. Complete its blank balancing account. The journal reference drives the statement status and the linked benefit updates (H-CLAIMS-LIFECYCLE-232 through H-CLAIMS-LIFECYCLE-239, H-CLAIMS-LIFECYCLE-245). A generated draft alone does not mark the statement Paid. Payable lines carry no reference to their source, so the journal does not mark an Expense Claim reimbursed (H-CLAIMS-LIFECYCLE-232). To cancel a statement, cancel the referencing journal first (H-CLAIMS-LIFECYCLE-642).

### Request equipment or change bank details

1. Check employee status and the requested decision. For a return verify custody and competing drafts. For bank changes check for any competing employee draft (H-CLAIMS-LIFECYCLE-018 through H-CLAIMS-LIFECYCLE-025, H-CLAIMS-LIFECYCLE-028).
2. Notify only eligible readers. Submit after approval or rejection. Approval permits movement mapping for equipment or saves the replacement salary account on the employee (H-CLAIMS-LIFECYCLE-023, H-CLAIMS-LIFECYCLE-026, H-CLAIMS-LIFECYCLE-027, H-CLAIMS-LIFECYCLE-029). Cancelling an approved bank change does not restore the earlier account, and mapping a movement neither checks for an existing one nor writes back to the request.

## Calculations

- Server coercion and precision are defined in H-CLAIMS-LIFECYCLE-030 and H-CLAIMS-LIFECYCLE-031. Apply rounding at the indicated intermediate steps. Browser handling of negative halves and number formats is specified separately in H-CLAIMS-LIFECYCLE-212.
- For a claim, sum each sanctioned line after field rounding. A percentage tax uses that same aggregate for each rate. The residual equals sanctions plus taxes less allocations. Outstanding also subtracts reimbursements. Convert each base field separately after rounding the source. The advance payment rate applies to paid and unclaimed amounts while the claim rate applies to allocation (H-CLAIMS-LIFECYCLE-157 through H-CLAIMS-LIFECYCLE-171, H-CLAIMS-LIFECYCLE-190).
- For example, with 100 sanctioned, 10 tax and 40 allocated in the same currency the residual is 70. A reimbursement of 20 leaves 50 outstanding. The settlement reference lookup instead starts from 70 and deducts both 20 and 40, giving 10. Preserve this distinction when comparing the two screens (H-CLAIMS-LIFECYCLE-190, H-CLAIMS-LIFECYCLE-237).
- Each payment row takes the full return amount on its advance. For two payments of 50 each, no claims and a return of 10, the proposed allocations are 40 and 40. The advance itself has 90 left after returns (H-CLAIMS-LIFECYCLE-197, H-CLAIMS-LIFECYCLE-225). Keep row suggestions separate from the actual balance.
- The exchange posting adds running differences. For successive rounded differences of 2 and 3, the rows receive 2 and 5 and the journal amount is 7. A running difference of zero skips the row write (H-CLAIMS-LIFECYCLE-187, H-CLAIMS-LIFECYCLE-188).
- A payroll return draft starts from paid less claimed. The browser return journal also subtracts prior returns. The scheduled banner subtracts actual returns from submitted salary deductions and floors at zero (H-CLAIMS-LIFECYCLE-048, H-CLAIMS-LIFECYCLE-054, H-CLAIMS-LIFECYCLE-058).
- For salary proposals, the revised base drives simultaneous changes. A new annual cost alone can trigger interpolation and bounded bisection. Evaluate a full pay cycle with the promoted employee, then annualize by payroll frequency (H-CLAIMS-LIFECYCLE-107 through H-CLAIMS-LIFECYCLE-112).
- Projects attribute a line to its own project before falling back to the header. Tasks use header-level totals and require both header project and task to match. Gross margin subtracts time, claims, purchases and consumed materials from billing (H-CLAIMS-LIFECYCLE-177, H-CLAIMS-LIFECYCLE-314 through H-CLAIMS-LIFECYCLE-317).
- Project claim cost adds `sanctioned_amount` in claim currency without conversion, and time cost and billable totals use transaction-currency columns, so foreign-currency projects mix currencies (H-CLAIMS-LIFECYCLE-314, H-CLAIMS-LIFECYCLE-315).
- Project completion by task count, progress or weight is rounded to two places and capped just below full while work is unfinished (H-CLAIMS-LIFECYCLE-324).
- Allocation preview is unclaimed less returned, or paid less claimed and returned; it has no rounding or floor (H-CLAIMS-LIFECYCLE-198).
- Employee payment drafts derive principal from the source type, take absolute outstanding, convert with rates and then allocate in base currency; a claim payable in another currency is proposed without conversion because the factory reads `conversion_rate` rather than the claim's `exchange_rate` (H-CLAIMS-LIFECYCLE-303, H-CLAIMS-LIFECYCLE-306 through H-CLAIMS-LIFECYCLE-309).
- Vehicle claim amount is service expenses plus price times fuel quantity; zero is refused and a negative total is accepted (H-CLAIMS-LIFECYCLE-250). Vehicle cancellation subtracts only that log's distance from the vehicle reading (H-CLAIMS-LIFECYCLE-249).
- Retirement date is birth date plus the configured age, 60 by default (H-CLAIMS-LIFECYCLE-282).
- Browser totals and tax edits recompute separately from the server, with their own rounding points (H-CLAIMS-LIFECYCLE-211, H-CLAIMS-LIFECYCLE-219, H-CLAIMS-LIFECYCLE-246).

## Ledger postings

The forward posting path checks account and period eligibility, then allocates and merges entries. It compares the rounded base imbalance to a tolerance of 0.5 in company currency. From one minimum unit through that tolerance, it adjusts a rounding account and checks the balance again (H-CLAIMS-LIFECYCLE-581 through H-CLAIMS-LIFECYCLE-589). Freeze and closing dates also constrain reversal (H-CLAIMS-LIFECYCLE-590).

The claim prepares a batch only for positive sanctions. Its company-currency amounts use base fields. Account and transaction amounts use the claim currency as supplied to the ledger builder. The journal factories for returns and final settlement produce drafts. The exchange journal is saved and submitted immediately.

| Event | Debit | Credit | Basis and cancellation | Rules |
|---|---|---|---|---|
| Dimension balancing | Offset account for original credits | Offset account for original debits | Divide the reversed values equally among qualifying dimensions. The cancellation dispatcher skips this forward step. | H-CLAIMS-LIFECYCLE-580 |
| Rounding | Rounding account when credits exceed debits | Rounding account when debits exceed credits | Use the revised difference after existing rounding contributions are removed. | H-CLAIMS-LIFECYCLE-587 through H-CLAIMS-LIFECYCLE-589 |
| Expense recognition | Each expense and tax head | Employee payable and allocated advance accounts | Sanctions and taxes split between residual and advances. Omit zero residual. Reverse eligible rows by swapping sides. | H-CLAIMS-LIFECYCLE-178 through H-CLAIMS-LIFECYCLE-186 |
| Immediate payment | Employee payable | Mode account | Nonzero residual on a marked-paid claim. The same cancellation batch reverses both legs. | H-CLAIMS-LIFECYCLE-184 |
| Exchange difference | Exchange account for positive, payable for negative | Opposite account | Absolute cumulative difference in company currency. The journal has separate references. | H-CLAIMS-LIFECYCLE-187, H-CLAIMS-LIFECYCLE-188 |
| Return journal | Bank or cash | Employee advance | Same nominal amount in each account currency. The posted journal controls reversal. | H-CLAIMS-LIFECYCLE-049 through H-CLAIMS-LIFECYCLE-053 |
| Final settlement | Eligible payables and any net receivable balance | Receivables, recoveries and any net payable balance | Amounts use debit precision except the balancing line. Journal cancellation resets payment state. | H-CLAIMS-LIFECYCLE-232 through H-CLAIMS-LIFECYCLE-239 |
| Payment ledgers | Receivable debit increases signed value | Payable credit increases signed value | Use base and account amounts. Cancellation inverts signs. Advance events precede ordinary payment rows. | H-CLAIMS-LIFECYCLE-319 through H-CLAIMS-LIFECYCLE-321 |

Reversal rows are rebuilt from the claim at cancellation time and are not merged, split by cost center, offset or rounded again, so they can differ row for row from the original entries (H-CLAIMS-LIFECYCLE-186). Advance paid and returned totals are rebuilt from the advance payment ledger, and over-payment and over-return are refused (H-CLAIMS-LIFECYCLE-040 through H-CLAIMS-LIFECYCLE-043).

## Validations by document

| Document | Checks and exceptions | Rules |
|---|---|---|
| Asset Request and Bank Details Change Request | Inactive employee, direct cancellation, missing rejection reason, submit rights, undecided submission and duplicate drafts. Custody applies to returns. | H-CLAIMS-LIFECYCLE-018 through H-CLAIMS-LIFECYCLE-028 |
| Employee Advance | Positive principal, matching currency, receivable account and paid and returned limits. | H-CLAIMS-LIFECYCLE-032 through H-CLAIMS-LIFECYCLE-043 |
| Expense Claim | Company and employee identity, department, approver, workflow exception, per-line cap, payment sign, allocation references, ceilings and posting prerequisites. | H-CLAIMS-LIFECYCLE-145 through H-CLAIMS-LIFECYCLE-150, H-CLAIMS-LIFECYCLE-156 through H-CLAIMS-LIFECYCLE-166, H-CLAIMS-LIFECYCLE-178 |
| Expense Claim Type | Match each row's company to its account (a blank row company is refused too) before checking repeated company mappings. | H-CLAIMS-LIFECYCLE-201, H-CLAIMS-LIFECYCLE-202 |
| Employee Onboarding | Duplicate offer and required project tasks. | H-CLAIMS-LIFECYCLE-060, H-CLAIMS-LIFECYCLE-061 |
| Employee Promotion and Employee Transfer | Future dates prevent submission. Existing assignments restrict creation. Replacement links restrict transfer cancellation. | H-CLAIMS-LIFECYCLE-116, H-CLAIMS-LIFECYCLE-119, H-CLAIMS-LIFECYCLE-120, H-CLAIMS-LIFECYCLE-133, H-CLAIMS-LIFECYCLE-136 |
| Exit Interview and Full and Final Statement | Departure date, duplicate interview or incomplete interview, unsettled balances and pending returns. | H-CLAIMS-LIFECYCLE-137 through H-CLAIMS-LIFECYCLE-141, H-CLAIMS-LIFECYCLE-221, H-CLAIMS-LIFECYCLE-230, H-CLAIMS-LIFECYCLE-231 |
| Employee Onboarding and Employee Separation tasks | Existing project name, missing holiday list, task date limits and assignment permission. | H-CLAIMS-LIFECYCLE-002, H-CLAIMS-LIFECYCLE-005, H-CLAIMS-LIFECYCLE-616, H-CLAIMS-LIFECYCLE-617 |
| Project | Manual percentage range and setting Completed by hand while tasks are unfinished. | H-CLAIMS-LIFECYCLE-324 |
| Onboarding checklist (unconnected) | Row existence, draft or submitted state, activity name, action type, duplicate actions and circular requirements. | H-CLAIMS-LIFECYCLE-085 through H-CLAIMS-LIFECYCLE-102 |
| Employee Promotion salary assignment | Submitted promotion with structure and base, no existing or conflicting assignment, and locked re-check on save. | H-CLAIMS-LIFECYCLE-119, H-CLAIMS-LIFECYCLE-120, H-CLAIMS-LIFECYCLE-597, H-CLAIMS-LIFECYCLE-598 |
| Payment Entry | Positive amounts and rates, allowed reference types, matching party and account, unmatched journal side. | H-CLAIMS-LIFECYCLE-609 through H-CLAIMS-LIFECYCLE-611 |
| Ledger posting | Closed period, disabled account, freeze and closing dates, account dimension rules and balance allowance. | H-CLAIMS-LIFECYCLE-581, H-CLAIMS-LIFECYCLE-582, H-CLAIMS-LIFECYCLE-587, H-CLAIMS-LIFECYCLE-590, H-CLAIMS-LIFECYCLE-591 |
| Travel Request and Vehicle Log | Reject inactive travelers and decreasing readings. Existing claims or zero vehicle costs block mapping. | H-CLAIMS-LIFECYCLE-247 through H-CLAIMS-LIFECYCLE-250 |
| Company, Employee and Journal Entry | Check payroll account, protected employee fields, hiring prerequisites and individual claim debits. | H-CLAIMS-LIFECYCLE-266, H-CLAIMS-LIFECYCLE-272, H-CLAIMS-LIFECYCLE-273, H-CLAIMS-LIFECYCLE-192 |

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| `notify_users_by_email` | The boarding controller passes it to the assignment service, which does not read it, so it has no effect on task assignment mail. | H-CLAIMS-LIFECYCLE-004, H-CLAIMS-LIFECYCLE-617 |
| `send_holiday_reminders` | HR Settings enables `send_holiday_reminders` by default and requires frequency when enabled, defaulting to Weekly. | H-CLAIMS-LIFECYCLE-010 |
| `send_holiday_reminders` | HR Settings enables `send_holiday_reminders` by default but frequency defaults to Weekly. | H-CLAIMS-LIFECYCLE-011 |
| `sender_email` | HR Settings supplies `sender_email` from the selected sender when empty and frequency is read again. | H-CLAIMS-LIFECYCLE-013 |
| `send_birthday_reminders`, `sender_email` | HR Settings defaults `send_birthday_reminders` on and supplies `sender_email`. | H-CLAIMS-LIFECYCLE-015 |
| `send_work_anniversary_reminders`, `sender_email` | HR Settings defaults `send_work_anniversary_reminders` on and supplies `sender_email`. | H-CLAIMS-LIFECYCLE-016 |
| `rounding_method` | An explicit method overrides System Settings `rounding_method` which falls back to legacy banker rounding. | H-CLAIMS-LIFECYCLE-030 |
| `use_number_format_from_currency` | System Settings `use_number_format_from_currency` enables currency format lookup. | H-CLAIMS-LIFECYCLE-031 |
| `default_employee_advance_account` | Company `default_employee_advance_account` supplies the domestic fallback. | H-CLAIMS-LIFECYCLE-036 |
| `unlink_payment_on_cancellation_of_employee_advance` | HR Settings `unlink_payment_on_cancellation_of_employee_advance` defaults off. | H-CLAIMS-LIFECYCLE-046 |
| `default_cash_account` | Company `default_cash_account` supplies the cash fallback. | H-CLAIMS-LIFECYCLE-051 |
| `repay_unclaimed_amount_from_salary` | `repay_unclaimed_amount_from_salary` selects payroll recovery. | H-CLAIMS-LIFECYCLE-058 |
| `notify_users_by_email` | `notify_users_by_email` enables assignment notification. | H-CLAIMS-LIFECYCLE-082 |
| `notify_users_by_email` | `notify_users_by_email` controls cancellation messages. | H-CLAIMS-LIFECYCLE-084 |
| `number_format` | Database `number_format` controls separator interpretation with comma grouping and decimal point fallback. | H-CLAIMS-LIFECYCLE-123 |
| `create_new_employee_id` | `create_new_employee_id` selects replacement. | H-CLAIMS-LIFECYCLE-134 |
| `exit_questionnaire_web_form`, `exit_questionnaire_notification_template` | HR Settings requires `exit_questionnaire_web_form` and `exit_questionnaire_notification_template`. | H-CLAIMS-LIFECYCLE-141 |
| `exit_questionnaire_notification_template` | HR Settings `exit_questionnaire_notification_template` chooses content. | H-CLAIMS-LIFECYCLE-142 |
| `expense_approver_mandatory_in_expense_claim` | HR Settings `expense_approver_mandatory_in_expense_claim` defaults off. | H-CLAIMS-LIFECYCLE-149 |
| `prevent_self_expense_approval` | HR Settings `prevent_self_expense_approval` defaults off. | H-CLAIMS-LIFECYCLE-150 |
| `enable_multi_currency_expense_claim` | HR Settings `enable_multi_currency_expense_claim` defaults off. | H-CLAIMS-LIFECYCLE-155 |
| `mandatory_for_bs`, `mandatory_for_pl` | Accounting Dimension Detail supplies company defaults and `mandatory_for_bs` and `mandatory_for_pl` switches. | H-CLAIMS-LIFECYCLE-169 |
| Repost modified dimensions | Accounts Settings allowed types govern reposting despite claim registration. | H-CLAIMS-LIFECYCLE-174 |
| `use_legacy_budget_controller` | Accounts Settings `use_legacy_budget_controller` defaults off and skips the initial budget check when enabled. | H-CLAIMS-LIFECYCLE-185 |
| `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` restrict reversal. | H-CLAIMS-LIFECYCLE-186 |
| `enable_immutable_ledger` | Accounts Settings `enable_immutable_ledger` defaults off and moves reversals to the cancellation date when enabled. | H-CLAIMS-LIFECYCLE-186 |
| `exchange_gain_loss_account` | Company `exchange_gain_loss_account` must be denominated in company currency. | H-CLAIMS-LIFECYCLE-188 |
| `default_expense_claim_payable_account`, `default_payroll_payable_account` | Company `default_expense_claim_payable_account` precedes `default_payroll_payable_account`. | H-CLAIMS-LIFECYCLE-195 |
| `expense_approver_mandatory_in_expense_claim`, `enable_multi_currency_expense_claim` | HR Settings `expense_approver_mandatory_in_expense_claim` controls required approval and `enable_multi_currency_expense_claim` controls currency fields. | H-CLAIMS-LIFECYCLE-206 |
| `allow_stale`, `stale_days` | Unless Accounts Settings `allow_stale` is enabled require dates strictly later than lookup day minus `stale_days`. | H-CLAIMS-LIFECYCLE-209 |
| `allow_pegged_currencies_exchange_rates` | Accounts Settings `allow_pegged_currencies_exchange_rates` enables pegging. | H-CLAIMS-LIFECYCLE-210 |
| `rounding_method` | Boot `rounding_method` defaults to legacy banker rounding. | H-CLAIMS-LIFECYCLE-212 |
| Create missing placeholders | Installed lending adds Loan. | H-CLAIMS-LIFECYCLE-224 |
| `default_payroll_payable_account` | Company `default_payroll_payable_account` supplies the encashment account. | H-CLAIMS-LIFECYCLE-236 |
| `currency_precision` | Database `currency_precision` defaults here to two when false. | H-CLAIMS-LIFECYCLE-242 |
| `emp_created_by` | HR Settings `emp_created_by` defaults to Naming Series. | H-CLAIMS-LIFECYCLE-271 |
| `retirement_age` | HR Settings `retirement_age` is nonnegative and falls back to 60 when false. | H-CLAIMS-LIFECYCLE-282 |
| `float_precision` | System Settings `float_precision` defaults here to two when false. | H-CLAIMS-LIFECYCLE-289 |
| `default_bank_account`, `default_cash_account` | Company `default_bank_account` and `default_cash_account` supply fallbacks. | H-CLAIMS-LIFECYCLE-304 |
| `exchange_gain_loss_account`, `cost_center` | Company `exchange_gain_loss_account` and `cost_center` supply new exchange deductions. | H-CLAIMS-LIFECYCLE-309 |
| `include_holiday` | Leave Type `include_holiday` keeps holidays in usage. | H-CLAIMS-LIFECYCLE-323 |
| `apply_strict_user_permissions` | System Settings `apply_strict_user_permissions` defaults off and moves the create check to the end when enabled. | H-CLAIMS-LIFECYCLE-576 |
| `automatically_post_balancing_accounting_entry`, `offsetting_account` | Accounting Dimension Detail `automatically_post_balancing_accounting_entry` selects the `offsetting_account` for the company. | H-CLAIMS-LIFECYCLE-580 |
| `exempted_role` | Accounting Period `exempted_role` grants the exception. | H-CLAIMS-LIFECYCLE-581 |
| `round_off_account` | Company `round_off_account` bypasses percentage splitting. | H-CLAIMS-LIFECYCLE-583 |
| `round_off_account`, `default_expense_account`, `round_off_cost_center`, `round_off_for_opening` | Company `round_off_account` falls back to `default_expense_account`. Company `round_off_cost_center` supplies a missing center and `round_off_for_opening` selects the opening account. | H-CLAIMS-LIFECYCLE-588 |
| `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` set the freeze and its exception. | H-CLAIMS-LIFECYCLE-590 |
| `enable_immutable_ledger` | Accounts Settings `enable_immutable_ledger` defaults off. | H-CLAIMS-LIFECYCLE-592 |
| `enable_immutable_ledger` | Accounts Settings `enable_immutable_ledger` defaults off. | H-CLAIMS-LIFECYCLE-594 |
| `delete_linked_ledger_entries` | Accounts Settings `delete_linked_ledger_entries` defaults off. | H-CLAIMS-LIFECYCLE-596 |
| `default_amend_naming` | Document Naming Settings `default_amend_naming` defaults to Amend Counter. Amended Document Naming Settings overrides by document type. | H-CLAIMS-LIFECYCLE-602 |
| `book_advance_payments_in_separate_party_account` | Payment Entry `book_advance_payments_in_separate_party_account` bypasses this mismatch check. | H-CLAIMS-LIFECYCLE-610 |
| `frequency` | HR Settings value Weekly or Monthly selects which holiday job sends. | H-CLAIMS-LIFECYCLE-010, H-CLAIMS-LIFECYCLE-011 |
| `country_change` | Request flag on a Company update that runs regional setup and seeds salary components. | H-CLAIMS-LIFECYCLE-255 |
| `ignore_chart_of_accounts` | When set, Company updates do not fill payroll and advance accounts or claim type mappings. | H-CLAIMS-LIFECYCLE-263, H-CLAIMS-LIFECYCLE-264 |
| `company_data_to_be_ignored` | Hook list of types whose records are deleted directly with a Company. | H-CLAIMS-LIFECYCLE-267 |
| Push notification service of `hrms` | When enabled, claim notifications also attempt a push message. | H-CLAIMS-LIFECYCLE-639 |

## Scheduled and background work

Weekly and monthly jobs check the matching frequency and holiday switch. They consider all Active employees, omit weekly holidays, and use inclusive rolling periods that can cross calendar boundaries (H-CLAIMS-LIFECYCLE-010 through H-CLAIMS-LIFECYCLE-013). Daily jobs send birthday and work anniversary notifications for earlier years on the same month and day, separating celebrants from other colleagues (H-CLAIMS-LIFECYCLE-014 through H-CLAIMS-LIFECYCLE-017). No report scheduler is defined for this package. The holiday job processes employees in one loop without per-employee error handling, so one failure stops the rest (H-CLAIMS-LIFECYCLE-013).

Inserting an equipment or bank request queues an alert to authorized HR readers (H-CLAIMS-LIFECYCLE-023). Resource refresh events run after commit (H-CLAIMS-LIFECYCLE-039, H-CLAIMS-LIFECYCLE-153, H-CLAIMS-LIFECYCLE-274). Project tasks and assignment calls happen in the submission path. Do not make an uncommitted change visible to a client receiving a refresh.

Document events wired from outside the documents themselves are: project validation and task updates into boarding status (H-CLAIMS-LIFECYCLE-009); payment, journal and unreconciliation events into claim reimbursement (H-CLAIMS-LIFECYCLE-191, H-CLAIMS-LIFECYCLE-192); journal events into final statement status (H-CLAIMS-LIFECYCLE-238); claim submission into usage telemetry, which carries no amounts or employee data (H-CLAIMS-LIFECYCLE-638); and company updates and deletion into setup and cleanup (H-CLAIMS-LIFECYCLE-255, H-CLAIMS-LIFECYCLE-263 through H-CLAIMS-LIFECYCLE-268).

## Callable methods

The rule trigger gives the qualified endpoint. Payment reference validation and generic pricing are detailed in H-CLAIMS-LIFECYCLE-609 through H-CLAIMS-LIFECYCLE-613. The checklist methods marked below are declarations in the separate activity mixin. Browser buttons may impose more conditions than the server method.

| Method | Purpose | Rule IDs |
|---|---|---|
| `get_onboarding_details` | Read activities of any parent the caller may read | H-CLAIMS-LIFECYCLE-008 |
| `make_asset_movement` | Prepare an asset movement | H-CLAIMS-LIFECYCLE-027 |
| `create_return_through_additional_salary` | Draft a payroll deduction | H-CLAIMS-LIFECYCLE-048 |
| `make_return_entry` | Authorize return preparation | H-CLAIMS-LIFECYCLE-049 through H-CLAIMS-LIFECYCLE-053 |
| `get_employee_advance_return` | Outstanding scheduled deductions | H-CLAIMS-LIFECYCLE-054 |
| `mark_onboarding_as_completed` | Complete onboarding directly | H-CLAIMS-LIFECYCLE-062 |
| `make_employee` | Prepare employee from onboarding | H-CLAIMS-LIFECYCLE-063 |
| `sync_activities` (separate mixin) | Synchronize checklist | H-CLAIMS-LIFECYCLE-080 |
| `assign_activity` (separate mixin) | Assign or release a row | H-CLAIMS-LIFECYCLE-089 |
| `set_activity_due_date` (separate mixin) | Plan a deadline | H-CLAIMS-LIFECYCLE-090 |
| `add_activity` (separate mixin) | Insert checklist work | H-CLAIMS-LIFECYCLE-091 |
| `remove_activity` (separate mixin) | Delete local activities | H-CLAIMS-LIFECYCLE-093 |
| `reorder_activities` (separate mixin) | Reorder the checklist | H-CLAIMS-LIFECYCLE-094 |
| `complete_activity` (separate mixin) | Finish manual work | H-CLAIMS-LIFECYCLE-095 |
| `reopen_activity` (separate mixin) | Reopen manual work | H-CLAIMS-LIFECYCLE-096 |
| `skip_activity` (separate mixin) | Skip checklist work | H-CLAIMS-LIFECYCLE-097 |
| `unskip_activity` (separate mixin) | Restore skipped work | H-CLAIMS-LIFECYCLE-098 |
| `set_activity_progress` (separate mixin) | Record checklist progress | H-CLAIMS-LIFECYCLE-099 |
| `get_current_salary` | Read current salary | H-CLAIMS-LIFECYCLE-106 |
| `get_revised_salary_details` | Preview proposed salary | H-CLAIMS-LIFECYCLE-114 |
| `calculate_revised_base` | Preview target salary | H-CLAIMS-LIFECYCLE-115 |
| `make_salary_structure_assignment` | Draft revised assignment | H-CLAIMS-LIFECYCLE-121 |
| `send_exit_questionnaire` | Authorize questionnaire batch | H-CLAIMS-LIFECYCLE-141 through H-CLAIMS-LIFECYCLE-143 |
| `get_expense_claim_account_and_cost_center` | Supply row defaults; refuses the whole request when no account is mapped | H-CLAIMS-LIFECYCLE-168, H-CLAIMS-LIFECYCLE-637 |
| `calculate_taxes` | Calculate noncompounding taxes | H-CLAIMS-LIFECYCLE-170 through H-CLAIMS-LIFECYCLE-171 |
| `get_advances` | Find candidate advances | H-CLAIMS-LIFECYCLE-193 |
| `get_expense_claim` | Create claim from advance | H-CLAIMS-LIFECYCLE-194 |
| `get_default_payable_account` | Resolve company payable | H-CLAIMS-LIFECYCLE-195 |
| `get_allocation_amount` | Calculate available allocation | H-CLAIMS-LIFECYCLE-198 |
| `make_expense_claim_for_delivery_trip` | Map delivery trip | H-CLAIMS-LIFECYCLE-199 |
| `get_outstanding_statements` | Load outstanding components | H-CLAIMS-LIFECYCLE-222 |
| `create_journal_entry` | Draft settlement payable debits | H-CLAIMS-LIFECYCLE-232 through H-CLAIMS-LIFECYCLE-235 |
| `get_account_and_amount` | Resolve payroll references | H-CLAIMS-LIFECYCLE-236 through H-CLAIMS-LIFECYCLE-237 |
| `make_expense_claim` | Draft vehicle expenses | H-CLAIMS-LIFECYCLE-250 |
| `get_draft_expense_claims` | List draft vehicle claims | H-CLAIMS-LIFECYCLE-251 |
| `get_draft_expense_claim_cancellation_actions` | Predict cancellation actions | H-CLAIMS-LIFECYCLE-252 |
| `get_timeline_data` | Attendance timeline | H-CLAIMS-LIFECYCLE-280 |
| `get_assignable_masters` | Gate assignment shortcuts | H-CLAIMS-LIFECYCLE-281 |
| `get_retirement_date` | Suggest retirement date | H-CLAIMS-LIFECYCLE-282 |
| `get_employee_overview` | Resolve overview period | H-CLAIMS-LIFECYCLE-284 through H-CLAIMS-LIFECYCLE-294 |
| `get_employee_transactions` | Merge recent transactions | H-CLAIMS-LIFECYCLE-295 through H-CLAIMS-LIFECYCLE-297 |
| `has_activity` | Detect employee activity | H-CLAIMS-LIFECYCLE-298 |
| `get_payment_entry_for_employee` | Resolve employee payment source | H-CLAIMS-LIFECYCLE-302 through H-CLAIMS-LIFECYCLE-309 |
| `get_payment_reference_details` | Dispatch reference lookup | H-CLAIMS-LIFECYCLE-310 |
| `get_reference_details_for_employee` | Return employee reference balances | H-CLAIMS-LIFECYCLE-311 through H-CLAIMS-LIFECYCLE-312 |
| `set_exchange_rate_in_advance` | Write rates back to advances | H-CLAIMS-LIFECYCLE-313 |

## Browser and form behaviour

These behaviours exist in the forms or lists; a server call may not repeat them.

| Area | Behaviour | Rules |
|---|---|---|
| Employee Advance | Choice filters, payment, claim and return buttons, deduction banner and foreign-currency display. | H-CLAIMS-LIFECYCLE-055 through H-CLAIMS-LIFECYCLE-059 |
| Boarding | Reload activities on template change, pending-status lists and department filter. | H-CLAIMS-LIFECYCLE-066 through H-CLAIMS-LIFECYCLE-069 |
| Skills and properties | Designation replaces skills; promotion and transfer property picker with field exclusions. | H-CLAIMS-LIFECYCLE-070, H-CLAIMS-LIFECYCLE-125, H-CLAIMS-LIFECYCLE-126 |
| Promotion | Choice filters, reload of current pay, grade seeding, live salary calculation, assignment prompts, letter preview and email. | H-CLAIMS-LIFECYCLE-127 through H-CLAIMS-LIFECYCLE-132 |
| Exit Interview | Contact refresh from the employee. | H-CLAIMS-LIFECYCLE-139 |
| Expense Claim | Dashboard, approver search, employee search, link filters, currency and rate, totals, tax edits, advance loading and selection, payment and ledger buttons. The claim list also loads `company`. | H-CLAIMS-LIFECYCLE-200, H-CLAIMS-LIFECYCLE-203 through H-CLAIMS-LIFECYCLE-219, H-CLAIMS-LIFECYCLE-615 |
| Final statement and vehicle | Total recomputation on edits, account filters on claim types, and vehicle cleanup confirmation. | H-CLAIMS-LIFECYCLE-220, H-CLAIMS-LIFECYCLE-245, H-CLAIMS-LIFECYCLE-246, H-CLAIMS-LIFECYCLE-254 |
| Employee form | Assignment buttons, retirement date fill and an overview tab that shows a no-activity state. | H-CLAIMS-LIFECYCLE-281, H-CLAIMS-LIFECYCLE-646, H-CLAIMS-LIFECYCLE-648, H-CLAIMS-LIFECYCLE-649 |
| Payment Entry | Reference pickers for employees and allocation of a picked reference. | H-CLAIMS-LIFECYCLE-650, H-CLAIMS-LIFECYCLE-653 |

Changing the employee on a statement replaces only the advance rows; payable and asset rows are not rebuilt (H-CLAIMS-LIFECYCLE-226). Editing an asset action or removing a row does not by itself recompute statement totals (H-CLAIMS-LIFECYCLE-246).

## Company setup, dashboards and employee master

| Behaviour | Rules |
|---|---|
| Regional setup and removal, their error reporting, and seeded salary components | H-CLAIMS-LIFECYCLE-255 through H-CLAIMS-LIFECYCLE-258 |
| Gratuity presets for the United Arab Emirates | H-CLAIMS-LIFECYCLE-262 |
| Default accounts, claim expense account creation and payroll payable check | H-CLAIMS-LIFECYCLE-263 through H-CLAIMS-LIFECYCLE-266 |
| Direct deletion of company records and clearing of singleton values | H-CLAIMS-LIFECYCLE-267, H-CLAIMS-LIFECYCLE-268 |
| Dashboard extensions | H-CLAIMS-LIFECYCLE-269, H-CLAIMS-LIFECYCLE-270, H-CLAIMS-LIFECYCLE-300, H-CLAIMS-LIFECYCLE-301 |
| Employee naming, protected self-service fields, onboarding link, offer acceptance, approver roles and transfer release | H-CLAIMS-LIFECYCLE-271 through H-CLAIMS-LIFECYCLE-279 |

## India-specific behaviour

The regional installer adds Employee bank and tax fields including IFSC, MICR and PAN. Bank approval copies IFSC only when metadata exposes the field. It does not check the country directly (H-CLAIMS-LIFECYCLE-029, H-CLAIMS-LIFECYCLE-259). India setup also supplies the gratuity preset, report access and salary component flags (H-CLAIMS-LIFECYCLE-260, H-CLAIMS-LIFECYCLE-261). The setup adds further payroll, house rent and tax relief fields, removed again on uninstall (H-CLAIMS-LIFECYCLE-259). The gratuity preset uses a five-year minimum and a fraction of 15 over 26 (H-CLAIMS-LIFECYCLE-260). These describe the application defaults at this revision.

## Reports

The report checklist contains no standalone report. The claim browser opens an external General Ledger view with company, voucher, date range and cancellation options (H-CLAIMS-LIFECYCLE-207). The employee dashboard exposes these reporting surfaces.

| View | Scope and filters | Output and computation |
|---|---|---|
| Attendance heatmap | Employee and attendance read access, submitted Present or Half Day within the strict one-year lower bound | Timestamp and count per date plus linked counts. Each qualifying row counts once (H-CLAIMS-LIFECYCLE-280). |
| Pay | Employee, company, salary slip access and selected period | Base gross, net, count, percentage change against a year earlier and monthly points including gaps (H-CLAIMS-LIFECYCLE-284 through H-CLAIMS-LIFECYCLE-287). |
| Attendance and leave | Visible submitted attendance through today and allocations as of today | Counts by status, marked days, days worked and rate, plus leave type, remaining, total, taken and pending sorted by remaining (H-CLAIMS-LIFECYCLE-288, H-CLAIMS-LIFECYCLE-289, H-CLAIMS-LIFECYCLE-322, H-CLAIMS-LIFECYCLE-323). |
| Pipeline | Each permitted category independently, without period restriction | Open leave days and starts, converted draft and unpaid claim totals and advance balances to pay and settle. An advance with no usable rate counts as zero (H-CLAIMS-LIFECYCLE-290 through H-CLAIMS-LIFECYCLE-294). |
| Recent transactions | Employee, optional type, capped row limit and type permissions | Date, name, type, translated label, status, amount, days, outstanding and currency. Claims use company amounts, advances retain their currency (H-CLAIMS-LIFECYCLE-295 through H-CLAIMS-LIFECYCLE-298). |

Access to the dashboard needs read permission on the employee, and pay needs general Salary Slip read permission (H-CLAIMS-LIFECYCLE-283). A section that fails is returned empty with an error marker while the others still load (H-CLAIMS-LIFECYCLE-285). A tab with no activity shows nothing to compute (H-CLAIMS-LIFECYCLE-646).

## Porting notes

- Mapping checks source read and target creation permissions. The strict user permission switch delays the creation check until fields, eligible child tables and factory overrides are present (H-CLAIMS-LIFECYCLE-576 through H-CLAIMS-LIFECYCLE-578).
- Claim integration includes invoice, audit, dimension, bank reconciliation, reposting and search registration (H-CLAIMS-LIFECYCLE-579). Forward ledger processing can add dimension offsets, split rows by cost center, merge matching entries and normalize signs. Payment ledger creation precedes final general ledger balancing and validation (H-CLAIMS-LIFECYCLE-580 through H-CLAIMS-LIFECYCLE-592).
- The claim cancellation handler detaches exchange journal references. It does not itself cancel the exchange journal. Deletion is a separate operation with immutable ledger restrictions, repost and unreconciliation cleanup, and optional ledger removal (H-CLAIMS-LIFECYCLE-593 through H-CLAIMS-LIFECYCLE-596).

- Preserve event order and distinguish direct field writes from full document saves. For instance, initial validation resets advance counters while ledger updates rebuild them. Avoid resubmitting or revalidating the entire advance when writing a ledger-derived status (H-CLAIMS-LIFECYCLE-032, H-CLAIMS-LIFECYCLE-043).
- Duplicate checks and assignment previews read before writing. No local lock serializes two concurrent draft requests or two users preparing a new assignment. Saving an assignment checks employee identity and locks a new promotion link before checking for duplicates (H-CLAIMS-LIFECYCLE-597, H-CLAIMS-LIFECYCLE-598). Test competing actions (H-CLAIMS-LIFECYCLE-025, H-CLAIMS-LIFECYCLE-028, H-CLAIMS-LIFECYCLE-118 through H-CLAIMS-LIFECYCLE-121).
- Use transaction-scoped caches for company, account and employee data. Keep the role grant on claim approval at its declared permission level. A permission check on the parent and an unfiltered child query have different scopes (H-CLAIMS-LIFECYCLE-008, H-CLAIMS-LIFECYCLE-147, H-CLAIMS-LIFECYCLE-152).
- Treat the order of payment rows as significant. The exchange total adds successive running differences. The asset scan can append several entries for the same asset and repeats count scans. The final journal includes payroll amounts in its difference while skipping some debit lines (H-CLAIMS-LIFECYCLE-187, H-CLAIMS-LIFECYCLE-227, H-CLAIMS-LIFECYCLE-235).
- Review the history deletion filter before implementing cancellation. It carries no parent employee, and promotion cancellation passes no effective date. Vehicle cleanup compares translated descriptions. The questionnaire failure message uses an unmatched formatting argument. These are observable risks in this revision (H-CLAIMS-LIFECYCLE-124, H-CLAIMS-LIFECYCLE-253, H-CLAIMS-LIFECYCLE-143).
- Employee, Project, Timesheet and Payment Entry use replacement controllers. Dashboard hooks extend Employee, Holiday List, Project, Task, Timesheet and Bank Account. Company removal directly deletes configured records and clears matching singleton values (H-CLAIMS-LIFECYCLE-267 through H-CLAIMS-LIFECYCLE-272, H-CLAIMS-LIFECYCLE-299, H-CLAIMS-LIFECYCLE-314 through H-CLAIMS-LIFECYCLE-318).
- Several writes skip document validation: direct onboarding completion, discard actions, interview date, transfer user move and status, and vehicle odometer (H-CLAIMS-LIFECYCLE-062, H-CLAIMS-LIFECYCLE-134, H-CLAIMS-LIFECYCLE-140, H-CLAIMS-LIFECYCLE-249). Decide for each whether the new system should validate.
- Some guards read before writing without a lock: duplicate onboarding, exit interview, asset return, bank request and vehicle claim (H-CLAIMS-LIFECYCLE-060, H-CLAIMS-LIFECYCLE-138, H-CLAIMS-LIFECYCLE-025, H-CLAIMS-LIFECYCLE-028, H-CLAIMS-LIFECYCLE-250).
- Known defects not to copy: history deletion without a parent filter (H-CLAIMS-LIFECYCLE-124), accumulating exchange differences (H-CLAIMS-LIFECYCLE-187), double deduction of advances in the settlement claim lookup (H-CLAIMS-LIFECYCLE-237), full return deducted on every payment row (H-CLAIMS-LIFECYCLE-197), cancellation that leaves the exchange journal submitted (H-CLAIMS-LIFECYCLE-593), and a settlement recovery line that sets a party on any account type and so can block journal submission (H-CLAIMS-LIFECYCLE-234).
- Cancelling a statement cancels lending records matched by loan and date only and fails when no repayment exists (H-CLAIMS-LIFECYCLE-244).
- Clamp the transaction list limit to a positive range (H-CLAIMS-LIFECYCLE-295). Do not assume the advance rate follows a payment, because no event calls the write-back (H-CLAIMS-LIFECYCLE-313, H-CLAIMS-LIFECYCLE-652).

## Open questions

- H-CLAIMS-LIFECYCLE-071 — The controller lacks the imported template helper and the employee request module is missing. Which revision wires this mixin?
- H-CLAIMS-LIFECYCLE-073 — The implementation supplying template activities is absent.
- H-CLAIMS-LIFECYCLE-077 — The candidate role literal is unavailable.
- H-CLAIMS-LIFECYCLE-185 — How should the separate budget controller and its policies be implemented for the chosen company?
- H-CLAIMS-LIFECYCLE-188 — Can an external cancellation workflow cancel the journal separately before the claim handler runs?
- H-CLAIMS-LIFECYCLE-241 — Which Lending version supports this single-object call?
- H-CLAIMS-LIFECYCLE-243 — Which loan demand and journal rules apply in a compatible Lending release?
- H-CLAIMS-LIFECYCLE-613 — What account will the separate party accounting service select for sales and purchase orders under site-specific defaults?
- H-CLAIMS-LIFECYCLE-007 — Cancellation does not guard a blank project before querying tasks and fixes no order between parent and child tasks.
- H-CLAIMS-LIFECYCLE-124 — Was the missing parent restriction in history deletion intended?
- H-CLAIMS-LIFECYCLE-136 — How does the replacement link get cleared when the framework may refuse deleting the linked employee?
- H-CLAIMS-LIFECYCLE-143 — Do queued mails and sent flags roll back when the summary fails?
- H-CLAIMS-LIFECYCLE-197 — Is deducting the full return from every payment row intended?
- H-CLAIMS-LIFECYCLE-295 — How does the list query treat a negative limit?
- H-CLAIMS-LIFECYCLE-652 — Which external client, if any, calls the rate write-back?
