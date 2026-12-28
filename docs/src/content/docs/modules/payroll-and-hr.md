---
title: "Payroll and HR module"
description: "Employee records, leave, attendance, pay calculation and settlements that produce the same payroll register the core already books."
sidebar:
  order: 5
---

[module: payroll and HR] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how payroll and HR attach to our kernel. The behaviour is in the [payroll](/domain-specs/payroll/) (requirement prefix PAY) and [HR](/domain-specs/hr/) (prefix HR) domain specifications. The [module contract](/modules/module-contract/) is binding. The ledger side is already set by [payroll accounting](/workflows/payroll-accounting/), [expenses and reimbursements](/workflows/expenses-and-reimbursements/) and the [payroll statutory pack](/compliance/payroll-statutory/).

The governing rule is simple: the module produces the same **payroll register** that the core accepts from an outside system, and sends it as an event. Accounting does not depend on who calculated the pay.

Records and the register come first. Statutory computation is added per component and state as rule packs are verified. A user may always enter or override a statutory amount by hand, with a note. The override is recorded (who, when, what was computed, the note) and shown on the exception list. [decision PAY-2]

## Purpose and boundary

| Inside the module | Left elsewhere |
|---|---|
| Employee records, calendars, leave, shifts, attendance, overtime | Party identity: core |
| Pay components, structures, assignments, slips, pay runs, arrears, withholding | Journals, open items, bank payments: kernel and core |
| Salary tax declarations and proofs, benefit applications | Withholding computation: [tax engine](/core/tax-engine/), where salary tax withholding is a new determination kind [decision PAY-4] |
| Gratuity, leave encashment, bonus and provision schedules, full and final settlement | Rates, ceilings, due dates, forms: [rule packs](/adaptability/rule-packs/) |
| HR rules on the core's expense claim and employee advance | The claim, advance and payment documents themselves: core |
| Recruitment, onboarding, appraisal, training, grievances (no ledger effect). Recruitment and performance are optional features, built later [decision PAY-5] | Asset custody records, project and timesheet billing: [fixed assets and projects](/modules/assets-and-projects/) |
| Roster templates and service labels. [core] J055.2 owns tip custody | [Sector packs](/sectors/) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core masters, documents, posting and tax engines, rule packs"] --> PAY["Payroll and HR"]
  PAY -.->|"labour cost rates"| MFG["Manufacturing"]
  PAY -.->|"employee cost, custodian"| AST["Fixed assets and projects"]
  AST -.->|"timesheets for hourly pay"| PAY
  PAY --> SEC["Sector packs with staff rules"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only |
| Uses when enabled | Projects for timesheets; fixed assets for assets held by a leaver. The two are separate module switches [decision AST-5] |
| Required by | Nothing. Manufacturing and projects use it when enabled |
| Enable | On any date; a date other than the first day of a payroll month that starts an accounting period is a check at level ask for a reason, and so is an unmet need below [decision SWEEP-R1-6]. Needs component accounts, statutory registrations, employees with assignments, and opening balances: salary and statutory payables, advances, loans, leave days, provisions and the year-to-date pay and tax of each employee |
| Payroll cost source | Where the module calculates pay, the payroll register feed must not cover that date for the branches of the entity that use the module [decision MC-4]. HR records may be used while pay comes from a feed [decision PAY-6] |
| Disable | On any date. The check looks for a period boundary, no unposted slip or open run, and balances zero or handed to a feed at equal value. This is a check at level ask for a reason by default; an entity may raise or lower it. A user who gives a reason may still disable. Open documents stay readable and are finished or cancelled in the core, and balances move by the cut-over entry. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-11] [decision SWEEP-R1-6] |

## Records

| Record owned by the module | Defined in |
|---|---|
| Component, structure, assignment, additional pay, slip, pay run | [Payroll](/domain-specs/payroll/) |
| Arrear, unpaid-day correction, salary withholding, overtime slip | [Payroll](/domain-specs/payroll/), [part 3](/domain-specs/payroll-3/) |
| Payroll period, exemption declaration and proof, benefit application, claim and ledger, incentive, gratuity | [Payroll, part 4](/domain-specs/payroll-4/) |
| Holiday calendar, leave type, policy, allocation, application, leave ledger, encashment | [HR](/domain-specs/hr/) |
| Shift, punch, attendance, correction request | [HR](/domain-specs/hr/) |
| Boarding plan, promotion, transfer, separation, full and final statement, recruitment and performance records (the last two optional, built later [decision PAY-5]) | [HR](/domain-specs/hr/) |
| Benefit provision schedule (amount by employee, type and month) | This page |

| Shared record extended | What the module adds | Defined in |
|---|---|---|
| Party (role employee) | Employment, joining and relieving dates, establishment, work location, statutory memberships, bank details, approvers | [Master data](/core/master-data/#party), [HR](/domain-specs/hr/) |
| Organisation | Department, designation, grade, payroll payable and advance accounts | [HR](/domain-specs/hr/) |
| Location | Establishment and work location, which select labour law | [Payroll statutory](/compliance/payroll-statutory/) |
| Dimension | Cost centre, project and department shares of each employee | [Payroll](/domain-specs/payroll/) |
| Expense claim and employee advance (core documents) | Approver routing, expense types, trip and vehicle links, recovery through pay | [HR](/domain-specs/hr/) |
| Staff loan (the core [loan record](/workflows/loans-and-capital/#borrowings)) | Recovery through pay; the module keeps no loan record of its own [decision PAY-3] | [Loans and capital](/workflows/loans-and-capital/) |

The core's minimal employee record becomes the finance face of the same employee. There is no second employee list (C5).

## Documents

Documents follow the [core lifecycle](/core/documents/#lifecycle). Business statuses are derived sub-states (C6). Payroll and HR write nothing to the stock ledger.

| Document | Sub-states | General ledger effect | Requirement ids |
|---|---|---|---|
| Component, structure, assignment, tax declaration and proof | active | None | PAY-R-001 to PAY-R-006, PAY-R-010 to PAY-R-012, PAY-R-015 to PAY-R-022, PAY-R-321 to PAY-R-323 |
| Additional pay, incentive, retention bonus, benefit claim, overtime slip | none | None until on a posted slip | PAY-R-030 to PAY-R-032, PAY-R-341 to PAY-R-344 |
| Salary slip | withheld | Posts as part of the run's register event | PAY-R-101 to PAY-R-108, PAY-R-110 to PAY-R-119, PAY-R-130 to PAY-R-138, PAY-R-140 to PAY-R-146, PAY-R-150 to PAY-R-153, PAY-R-160 to PAY-R-163 |
| Pay run | queued, failed, posted, paid | Register event; payment proposal | PAY-R-201 to PAY-R-222 |
| Salary withholding and release | withheld, released | Holds payment only; accrual posts normally | PAY-R-230 to PAY-R-232 |
| Arrear, unpaid-day correction | none | Through later slips | PAY-R-240 to PAY-R-242, PAY-R-250 to PAY-R-252 |
| Leave, attendance, shift documents | approved, rejected | None | HR-R-001 to HR-R-004, HR-R-010 to HR-R-048, HR-R-101 to HR-R-108, HR-R-110 to HR-R-115, HR-R-120 to HR-R-126, HR-R-130 to HR-R-136, HR-R-140 to HR-R-144 |
| Leave encashment | unpaid, paid | Uses the provision; through pay or a direct payable | HR-R-060 to HR-R-065 |
| Gratuity | unpaid, paid | Uses the provision; through pay or a direct payable | PAY-R-350 to PAY-R-352 |
| Expense claim, employee advance | unpaid, partly paid, paid, claimed, returned | Core journals, `J108` to `J110` | HR-R-201 to HR-R-207, HR-R-210 to HR-R-219 |
| Full and final statement | unpaid, paid | Settlement of open items | HR-R-260 to HR-R-265 |
| Recruitment, performance, training, grievance (recruitment and performance are optional, built later [decision PAY-5]) | per record | None | HR-R-301 to HR-R-303, HR-R-310 to HR-R-314, HR-R-320 to HR-R-323, HR-R-330 to HR-R-333, HR-R-340 to HR-R-341, HR-R-345 to HR-R-347, HR-R-350 to HR-R-353 |

## Events sent to the posting engine

Payroll events carry entity, branch, statutory registration, payroll month, pay date, pay run and slip versions, cost centre, department and project, component, employee as party on employee balances, and the idempotency key. Where salary payable is kept in total, its lines carry no employee and the per-employee detail stays in the payroll register. [decision PAY-1]

The **payroll register event** carries, for each slip and split by cost centre and branch: earnings by component, employee deductions by component and employer contributions by component; and per employee: net pay, advance and loan recoveries and claims reimbursed. It declares control totals, as the [feed contract](/core/external-subledgers/#payroll-register) requires. One event is one balanced journal. Its lines keep the slip they came from as their source line, so lines of different slips are not merged and one slip can be cancelled by reversing exactly its own lines ([partial reversal](/core/ledger-kernel/#reversal)). A later batch of slips in the same run is a further event with its own key.

| Event | Raised when | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|
| Payroll register: employee side (`J104`) | Slips of a run post | Employee cost by component group / salary payable (per employee by default, or in total by setting), statutory payables by component and state levies. Ordinary salary tax remains projected until payment [review S2-27] [decision PAY-1] | Cancel the slips, which reverses the register lines |
| Payroll register: employer side (`J105`) | Same event, same journal | Employer contribution and charge expense / statutory payables | Same |
| Recoveries and claims in the register [decision CAT] | Same event | Staff payable / salary payable for claims paid with pay; salary payable / staff advance and staff loan for recoveries | Same |
| Salary payment (`J106`) | Bank run confirmed | Salary payable / net bank amount and newly triggered salary tax payable [review S2-27] | Reconcile failed lines, restoring unpaid salary and reversing only tax that did not arise. Track deposited differences separately; with a total, the payroll register shows which employee [decision PAY-1] |
| Statutory settlement (`J107`) | Challan accepted | Statutory payables / bank. Interest and damages are separate expense lines | Core payment reversal |
| Employee advance (`J108`) | Money released | Staff advance / bank | Cancel the payment |
| Expense claim (`J109`) | Claim posts | Expense + input tax / advance applied + staff payable only for excess. For partial clearance use [J109.1](/core/open-items/#cash-and-field-custody) | Cancel the claim |
| Reimbursement (`J110`) | Claim paid outside payroll | Staff payable / bank | Cancel the payment |
| Staff loan disbursed and interest [decision CAT] | Loan paid; interest falls due | Staff loan / bank; staff loan / interest income | Cancel; reverse the accrual |
| Benefit provision [decision CAT] | Monthly rule approved; for gratuity, a supplied actuarial figure replaces the rule [decision PAY-7] | Employee benefit expense / provision for gratuity, leave or bonus | Reversal, or a release for a fall in estimate |
| Provision used [decision CAT] | Gratuity, encashment or bonus becomes payable | Provision + expense for any shortfall / gross salary payable before J106 [review S2-27] | Cancel the document |
| Actuarial remeasurement (`J111`) | Report approved, where the framework requires | OCI remeasurement / benefit obligation | Reversal |
| Recovery at exit [decision CAT] | Settlement posts notice pay or asset recovery | Salary payable / staff advance and recovery income, with tax from the tax engine | Cancel the statement |

[review S2-29] Keep one regular slip per employer, employee and pay period. Attach non-overlapping branch and source segments with dated earnings and year-to-date opening facts. Claim a supplement by entitlement and revision. Arrears use revised entitlement less amounts already booked. Lock employee totals and shared recovery, claim and leave balances in canonical order across runs. Version the run manifest and commit each balanced slip group and progress together. Resume failed groups only. Reconcile paid or filed items before proposing correction deltas. Cancellation never recreates bank cash. A supplied actuarial closing target posts only the remaining change after uses and existing provisions, split by accounting framework.

Payments are core payment documents. The module proposes them; releasing money follows the normal approval (C6, C9).

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT]

All figures are synthetic test inputs. They imply no rate, ceiling or tax rule.

[review S2-27] One register for a month before payment. On payment debit salary payable 94,350 and credit bank 89,350 and salary tax payable 5,000. Reconcile slip net cash separately from accrued salary.

| Line | Debit | Credit |
|---|---|---|
| Salaries by component | 1,00,000 | |
| Employer provident fund | 3,600 | |
| Employer state insurance and charges | 650 | |
| Staff payable, claim reimbursed through pay | 1,500 | |
| Provident fund payable (employee 3,600 and employer 3,600) | | 7,200 |
| State insurance payable (employee 150 and employer 650) | | 800 |
| Professional tax payable | | 400 |
| Staff advance recovered | | 2,000 |
| Staff loan recovered | | 1,000 |
| Salary payable, per employee (the default; a total is the other setting [decision PAY-1]) [review S2-27] | | 94,350 |
| Total | 1,05,750 | 1,05,750 |

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Benefit provision | Monthly charge | Gratuity expense 4,000, leave expense 2,500, bonus expense 3,000 | Gratuity provision 4,000, leave provision 2,500, bonus provision 3,000 |
| Gratuity used, with shortfall | Provision 60,000, award 65,000 | Gratuity provision 60,000 and gratuity expense 5,000 | Salary payable 65,000 |
| Leave encashment used | Days paid on exit | Leave provision 8,000 | Salary payable 8,000 before withholding [review S2-27] |
| Staff loan disbursed | Loan to an employee | Staff loan 24,000 | Bank 24,000 |
| Staff loan interest | One month | Staff loan 200 | Interest income 200 |
| Full and final | Salary 30,000, gratuity 65,000 and leave 8,000 are payable; advance 2,000 and asset 5,000 are recovered | Salary payable 1,03,000 | Staff advance 2,000, recovery income 5,000, salary tax payable 500 and bank 95,500 [review S2-27] |

## Control accounts and reconciliation

| Control account role | Key | Agrees with |
|---|---|---|
| Salary payable | Employee, slip or settlement. With a total, one balance, with the detail in the payroll register [decision PAY-1] | Accrued salary after recoveries and claims less amounts discharged, including tax withheld at payment. Show held pay separately [review S2-27] |
| Staff payable (reimbursements due) | Employee, claim | Approved claims less paid |
| Staff advances | Employee, advance | Advance documents less claimed, returned and recovered |
| Staff loans | Employee, loan | Schedule of the core loan record [decision PAY-3] |
| Statutory payables, one per component | Registration, month | Register amounts less challans |
| Gratuity, leave and bonus provisions | Employee or pool, type | Provision schedule |

- Employee balances carry the employee as party (invariant K6). A manual journal to one of these control accounts is allowed, with a warning and a reason, at level ask for a reason by default; a line without its employee is an unallocated item on that account's reconciliation until someone assigns it [decision CORE-10]. For lines from the module's own events, the one exception is salary payable when the entity keeps it as a total: K6 is amended to allow this, and the per-employee detail stays in the payroll register. Per employee is the default. [decision PAY-1] Expense lines carry no party and are summed by cost centre and component.
- The reconciliation report gives, per account and month: register total, journal total, paid and outstanding, and the difference with the slips behind it. Bridge gross, deductions, employer cost and net cash to accrual and payment journals. [review S2-27]
- Close checklist task: every slip of the period is posted or explained; the difference is zero on every account, with unallocated items from manual journals shown on their own lines [decision CORE-10]; statutory dues for earlier months are paid or flagged with interest; provisions for the period are booked; no unpaid settlement is past its due date.

## Adoption of the domain specification

"Read" means the full requirement text was read. "Scanned" means the opening of each requirement and every sentence about cancelling, rewriting, recalculating or removing records were read; scanned groups need a closer review before build.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Components and structures | PAY-R-001 to PAY-R-006, PAY-R-010 to PAY-R-012 | Adopted. Changed: PAY-R-004 rules run on the server (C9); PAY-R-006 a push creates a new structure version (C6) | Scanned |
| Assignments and additional pay | PAY-R-015 to PAY-R-022, PAY-R-030 to PAY-R-032 | Adopted. Changed: PAY-R-015 and PAY-R-016, later edits are new dated versions (C6) | Scanned |
| Slip creation, days, components, totals | PAY-R-101 to PAY-R-108, PAY-R-110 to PAY-R-119, PAY-R-130 to PAY-R-138, PAY-R-140 to PAY-R-144, PAY-R-150 to PAY-R-153 | Adopted. Changed: PAY-R-104 one live regular slip per employee and period across all runs (C1), so the same pay is never counted twice; allow a typed off-cycle or supplementary slip for a bonus or a difference for the same period [decision SWEEP-PAY-1]. Release withheld pay against the existing payable [review S2-29]. PAY-R-151 exact decimals and a named rounding rule (K11) | Scanned |
| Loan repayment, submit, cancel, delivery | PAY-R-145, PAY-R-146, PAY-R-160 to PAY-R-163 | Changed: repayment posts in the register; cancel reverses and deletes no ledger row (C1, C2). Staff loans are core loan records [decision PAY-3] | Scanned |
| Pay runs and journals | PAY-R-201 to PAY-R-222 | Changed: register event replaces PAY-R-212 to PAY-R-216; PAY-R-211 keeps cancelled slips (C1, C2) | PAY-R-210, PAY-R-214, PAY-R-216 read; rest scanned |
| Overtime pay | PAY-R-223 | Adopted; statutory multipliers and rates from the pack (C10) | Scanned |
| Withholding, arrears, corrections | PAY-R-230 to PAY-R-232, PAY-R-240 to PAY-R-242, PAY-R-250 to PAY-R-252 | Adopted. Changed: status derived, ledger rows reversed (C2) | PAY-R-231, PAY-R-232 read; rest scanned |
| Salary tax and relief | PAY-R-301 to PAY-R-312, PAY-R-320 to PAY-R-324, PAY-R-330 to PAY-R-331 | Adopted as the facts and projection. Changed: computed by the tax engine from pack data (C7, C10), as a new determination kind [decision PAY-4]. Added as packs are verified; a statutory amount may be entered or overridden by hand with a note [decision PAY-2] | Scanned |
| Benefits, incentive, bonus | PAY-R-340 to PAY-R-344 | Adopted. Benefit ledger entries are reversed, not deleted (C2) | Scanned |
| Gratuity and salary loans | PAY-R-350 to PAY-R-352, PAY-R-355 | Changed: provision first; band fractions and minimum service from the pack (C10). Loans use the core loan record [decision PAY-3]. The gratuity provision follows the monthly rule until an actuarial figure is supplied [decision PAY-7] | PAY-R-352 read; rest scanned |
| Payroll reports and calculation detail | PAY-R-360 to PAY-R-364, PAY-R-401 to PAY-R-447 | Adopted as behaviour; PAY-R-409 rounding follows the platform rule | Scanned |
| Calendars and leave | HR-R-001 to HR-R-004, HR-R-010 to HR-R-048, HR-R-050 to HR-R-053 | Adopted. Changed: cancellations add reversing day movements (HR-R-028, HR-R-042) | Scanned |
| Leave encashment | HR-R-060 to HR-R-065 | Changed: uses the leave provision; rate from assignment or pack (C1, C10) | Scanned |
| Shifts, attendance, overtime | HR-R-101 to HR-R-108, HR-R-110 to HR-R-115, HR-R-120 to HR-R-126, HR-R-130 to HR-R-136, HR-R-140 to HR-R-144 | Adopted. Changed: HR-R-107 superseded assignments are kept; statutory overtime multipliers from the pack (C10) | Scanned |
| Advances and claims | HR-R-201 to HR-R-207, HR-R-210 to HR-R-219 | Adopted on the core documents (C5, C6). Changed: HR-R-207, HR-R-217 use core cancellation; HR-R-214 accounts by role; HR-R-216 posts `J109` (C1) | Scanned |
| Travel, vehicle, equipment, bank change | HR-R-220 to HR-R-223, HR-R-230 to HR-R-232 | Adopted; no ledger effect of their own | Scanned |
| Boarding, promotion, transfer | HR-R-240 to HR-R-245, HR-R-250 to HR-R-253 | Adopted; history rows are superseded, not deleted | Scanned |
| Full and final settlement | HR-R-260 to HR-R-265 | Changed: a settlement of open items through events, with dated tasks per due | Scanned |
| Recruitment, performance, training, records | HR-R-301 to HR-R-303, HR-R-310 to HR-R-314, HR-R-320 to HR-R-323, HR-R-330 to HR-R-333, HR-R-340 to HR-R-341, HR-R-345 to HR-R-347, HR-R-350 to HR-R-353 | Adopted as non-ledger records; finalised reviews are not rewritten (HR-R-332). Recruitment and performance are optional features, built later [decision PAY-5] | Scanned |
| Screen behaviour, rounding, payment references | HR-R-401 to HR-R-450 | Payment and open-item parts (HR-R-416 to HR-R-425) replaced by core open items; HR-R-443 not adopted (C2); rest adopted as server behaviour | Scanned |

## Where our invariants change the source behaviour

1. Design decision: one register, one journal. The source books salary and employer contributions as two journals and can leave slips submitted but unbooked, or re-read contributions (PAY-R-210, PAY-R-214, PAY-R-216). This conflicts with C1 and atomic posting. Options are to keep two journals or to send one register. We send one balanced event; a slip is posted only if its journal exists.
2. Design decision: cancellation keeps everything. Cancelling a run cancels journals and deletes slips, and cancelling slips, arrears or corrections deletes benefit ledger rows (PAY-R-161, PAY-R-211, PAY-R-242, PAY-R-252, PAY-R-342). Options are deletion or reversal. We reverse and keep the cancelled documents.
3. Design decision: leave is an append-only day ledger. The source removes leave movements on cancellation (HR-R-028, HR-R-029, HR-R-042). It is not a kernel ledger, but it drives pay. We add opposite movements.
4. Design decision: posted records are versioned. A component change is pushed into submitted structures, and assignments are edited after submission (PAY-R-006, PAY-R-015). Options are edit in place or a new version. We create a dated version; posted slips keep the one they used.
5. Design decision: statuses are not written directly. Withholding release writes slip and run flags regardless of state (PAY-R-232). We derive withheld, released and paid from documents and open items.
6. Design decision: the tax engine withholds. The source computes salary tax on the slip (PAY-R-302 to PAY-R-312). C7 allows one tax engine. Options are an exception for payroll or facts to the engine. Payroll supplies the projection, declarations, regime and periods remaining; the engine returns the amount and trace, using the pack. Salary tax withholding is a new determination kind in the engine. [decision PAY-4] A user may still enter or override the amount by hand, with a note. [decision PAY-2]
7. Design decision: statutory values leave the masters. Slabs, gratuity fractions and provident and insurance ceilings are employer-maintained data or seeded rules in the source (PAY-R-302, PAY-R-350, PAY-R-352). C10 requires dated packs. Employers keep company pay policy that is more generous than the law as settings on top.
8. Design decision: provide, then use. The source charges gratuity or encashment when it falls due (PAY-R-352, HR-R-062), while [payroll accounting](/workflows/payroll-accounting/) requires monthly provisions. The award uses the provision and expenses only the difference.
9. Design decision: claim corrections reverse stored lines. Cancelling a claim rebuilds reversal rows and can leave the exchange journal posted; editing dimensions reposts rows matched by position (HR-R-217, HR-R-414). We reverse the stored journals, exchange journals included, and correct coding by [reverse-and-repost](/core/documents/#correcting-the-coding-of-a-posted-document).
10. Design decision: nothing with history is deleted. Deleting a claim removes its links, cancelling a boarding plan deletes project tasks and deleting a company removes payroll records (HR-R-240, HR-R-415, HR-R-443). We refuse, or deactivate.

## Settings and rule-pack parameters

The full lists are in the payroll and HR domain specifications. Settings that change pay or posting:

| Setting | Level | Default |
|---|---|---|
| Payroll based on leave or attendance; unmarked day counts as | Entity | Leave; present |
| Holidays in working days; half-day paid fraction | Entity | Off; 0.5 |
| Component expense and liability accounts, by role | Entity, component | By template |
| Who may read individual salaries | Entity | Payroll role only |
| Provision method: rule or supplied figure | Entity, benefit | Rule. For gratuity, the monthly rule is replaced by an actuarial figure when one is supplied [decision PAY-7] |
| Salary payable kept per employee or in total | Entity | Per employee [decision PAY-1] |
| Self-approval of leave and claims | Entity | Blocked |
| Recovery of advances and core loan records through pay | Employee, advance or loan | On [decision PAY-3] |

| Rule-pack parameter | Used for |
|---|---|
| Wage definition, including the test on excluded allowances | Each contribution and benefit base |
| Provident fund, pension and insurance rates, wage ceilings and coverage periods | Register amounts |
| Salary tax slabs, regimes, exemption limits and perquisite valuation | Tax engine |
| Professional tax and welfare fund, by state, with certainty label | Deductions and employer charges |
| Gratuity qualifying service, fraction and ceiling; bonus eligibility and calculation ceilings | Awards and provisions |
| Leave and overtime minimums | Validation of policy |
| Due dates for deposits, returns and exit payments | Obligations, calendar, interest estimate |

Where a component or state has no verified pack yet, the statutory amount is entered by hand, with a note. [decision PAY-2]

A rule labelled unverified never drives an automatic deduction; the run goes on, shows the suggested amount as editable and raises an exception, and the amount is deducted only when a person confirms it or enters one by hand [review S2-31] [decision SWEEP-CMP-11] ([payroll statutory](/compliance/payroll-statutory/#state-content)).

### Statutory acceptance cases

[review S2-28] Run each case against dated pack data. Warn on divergence and show the effect on net pay, employer cost, liabilities and filings. Ask for a reason where worker interests are affected. Preserve the suggested amount beside any override.

| Check | Inputs and expected result |
|---|---|
| Wage base | Map every component by statute and effective date. For Code on Wages section 2(y), include overtime in the specified exclusions test. Add back the excess of (a) to (i) over 50% of remuneration. With included 40 and tested exclusions 60 out of 100, add 10. Show each component and denominator. `R-SW-010` |
| Provident fund | Screen establishment and membership history before applying the wage ceiling. Compare Social Security Code wages against ₹15,000 before 17 September 2026 and ₹25,000 from that date for ordinary mandatory coverage. Recheck workers who were excluded because they earned above the old ceiling, with a test case at ₹20,000. Show both September segments, higher-wage options, pension eligibility, employee share, employer split and ancillary charges separately. Reconcile member totals to ECR and payment. `R-SW-012` `R-SW-013` |
| ESI | [review S2-69] From 21 November 2026 test monthly entry at and just above ₹21,000 generally and ₹25,000 for the disability category specified in S.O. 6339(E). Restrict supporting evidence to authorised reviewers. `R-SW-047` A rise above the ceiling after a contribution period starts retains coverage for the remainder. Calculate on the applicable wage base independently of the coverage test. Reassess next period. `R-SW-011` |
| Pay and exit | [review S2-28] Code on Wages sections 1 to 41 took effect on 21 November 2025 (`R-SW-044`). Under section 17 flag monthly wages unpaid by the seventh of the following month. Test resignation, removal, dismissal and retrenchment wages against two working days, subject to applicable government variations and other law. Schedule each other exit benefit separately. Distinguish direct fixed-term service of one year for gratuity from contractor staff. `R-SW-014` `R-SW-015` |
| Salary tax | Reset at 1 April 2026. For ordinary salary under Income-tax Act 2025 section 392(1) apply the average rate on estimated salary for the payment tax year at payment. Pass prior employment, regime, projected taxable components, proofs, perquisites, arrears, prior tax and remaining payments. Reconcile actual deductions by employee, quarter and challan to statement 138 and certificate 130. Keep legacy 24Q and 16 for earlier periods. `R-SW-005` `R-SW-008` `R-SW-009` |

[review S2-28] Check minimum pay by appropriate government, zone, skill, occupation, days and effective rate. Split overnight attendance once across pay boundaries. Explain overtime hours and basis, deduction limits and carry-forward, bonus eligibility and ceiling, service breaks, leave and gratuity calculation per employee. Test join, transfer, exit and arrears across changes. Show employer and employee portions separately. A negative result prompts a recovery proposal and a zero bank payment.

### September provident fund transition

[review S2-68] Compare one September 2026 ECR with both segments. Use the EPFO example of ₹20,000 monthly wages, full attendance and a 12% contribution. For 1 to 16 September take 16/30 of the applicable monthly base and for 17 to 30 September take 14/30. Keep EPF and pension scheme (EPS) histories separate. These are example amounts in rupees before portal formatting. `R-SW-045`

| Membership before the change | September EPF base | EPS base | Employee EPF | Employer EPS | Employer EPF |
|---|---:|---:|---:|---:|---:|
| Excluded until 17 September | 9,333.33 | 9,333.33 | 1,120 | 777.47 | 342.53 |
| EPF on full wages, newly in EPS | 20,000 | 9,333.33 | 2,400 | 777.47 | 1,622.53 |
| EPF and EPS on the old ceiling | 17,333.33 | 17,333.33 | 2,080 | 1,443.87 | 636.13 |

[review S2-68] For a full October at ₹20,000 with EPS membership compare employee EPF of 2,400 and employer shares of 1,666 EPS plus 734 EPF. Show EDLI insurance and administration separately at 100 each in this example before establishment minima. Apply any minimum once per establishment. `R-SW-046`

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `employee.preview`, `.commit` | preview, commit | Employment record and versions |
| `leave.balance`, `attendance.view` | query | Days and marks |
| `leave.apply.preview`, `.commit`; `leave.decide.preview`, `.commit` [review S2-30] | preview, commit | Apply, approve, cancel |
| `attendance.record.preview`, `.commit`, `attendance.correct.preview`, `.commit` | preview, commit [review S2-30] | Punches and corrections |
| `payroll.run.preview` | preview | Slips, days, tax trace, journal and exceptions |
| `payroll.run.commit` | commit | Post the register |
| `document.cancel.preview`, `.commit` ([core]) | preview, commit | Reversal of a run and its effects. Named `payroll.run.cancel` until 28 December 2026 |
| `payroll.payment.propose.preview`, `.commit` | preview, commit [review S2-30] | Payment proposal for release |
| `payroll.slip.explain` | query | How each amount was reached |
| `payroll.provision.preview`, `.commit` | preview, commit | Monthly or actuarial provision |
| `final_settlement.preview`, `.commit` | preview, commit | Full and final. Named `settlement` until 28 December 2026, which clashed with the settlement of open items |
| `payroll.site_pack.preview`, `.commit` | preview, commit | Site and month evidence pack |
| `expense_claim.*`, `payment.*` ([core]) | preview, commit | The core operations, with HR rules, for staff claims and advances |
| `payroll.site_pack.preview`, `.commit` | preview, commit | Site compliance pack for one site and month (MOD-PAY-R-021) [decision OPUS-9] |
| `payroll.reconcile`, `payroll.dues` | query | Ties and statutory dues |
| `hr.record.preview`, `.commit` | preview, commit | Recruitment, performance (optional, built later [decision PAY-5]) and other records |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names.

[review S2-30] Separate change and approval of bank details, claim approval and payment release. Enforce on delegated agents too. Bind release to verified beneficiary version and outstanding slip shares. Mask salary, identifiers, accounts and proofs in exports, logs and tool errors unless specifically granted.

[module: payroll and HR] The site compliance pack is MOD-PAY-R-021. [decision OPUS-9] [review S2-30] `payroll.site_pack.preview` and `.commit` assemble permitted site-month rosters, wage registers, attendance, vacancies, client bill differences, licence, payslip and deposit evidence. Reconcile person-shifts once across sites. Show missing evidence and release status, with separate permission to share.

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Payroll run outside | Module off, or HR records only with no pay calculation. The [payroll register feed](/core/external-subledgers/#payroll-register) posts. HR records may be used in this case [decision PAY-6] |
| Module on and calculating pay | A payroll register feed that arrives from the cut-over date [decision PAY-6] for the branches whose source is the module [decision MC-4] is kept as evidence and is not posted by the feed. A difference from the module's register raises an exception [review S2-29] |
| HR records in the module, pay outside | Allowed: leave and attendance are exported; the outside system sends the register |
| Claims and advances | Stay core documents in both cases. A feed register may clear them by reference |
| Feed to module | On any date; a date other than a month start is a check at level ask for a reason [decision SWEEP-R1-6]. On that date: reconcile payables, advances, loans and provisions to the feed, load year-to-date pay and tax and leave balances, confirm the tie |
| Module to feed | Post the last run and provisions, export balances and year-to-date figures, switch the stream. History stays. A switch with a slip or run still open is allowed with a reason: it is finished or cancelled in the core, and balances move by the cut-over entry [decision SWEEP-R2-11] |

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-PAY-R-001 | Payroll posts only through events and holds no ledger write access | C1 |
| MOD-PAY-R-002 | The module's register event has the same content and control totals as the payroll register feed, plus employee references | C1, [external sub-ledgers](/core/external-subledgers/#payroll-register) |
| MOD-PAY-R-003 | A retried posting creates no second journal, and a slip is in at most one unreversed register | C1, PAY-R-104 |
| MOD-PAY-R-004 | A slip is posted only when its register journal commits with it | C1, PAY-R-210 |
| MOD-PAY-R-005 | Every employee balance line carries the employee as party and the document it belongs to. Where salary payable is kept in total, those lines carry no party and the payroll register holds the per-employee detail [decision PAY-1] | C4, K6 |
| MOD-PAY-R-006 | Statutory payables are kept per component, registration and month and tracked to challan | C4, [payroll statutory](/compliance/payroll-statutory/#finance-controls) |
| MOD-PAY-R-007 | A reconciliation report and close task cover every account in this page's control table | C4 |
| MOD-PAY-R-008 | The employee is one party record; no second employee, cost centre or location list exists | C5 |
| MOD-PAY-R-009 | Claims and advances are the core documents; the module adds rules and fields | C5, C6 |
| MOD-PAY-R-010 | Payroll documents use core states; payments are proposals until released | C6 |
| MOD-PAY-R-011 | Salary tax and other withholding are computed only by the tax engine from facts the module passes; salary tax withholding is its own determination kind [decision PAY-4]. A user may always enter or override a statutory amount by hand, with a note [decision PAY-2] | C7 |
| MOD-PAY-R-012 | Every statutory rate, ceiling, fraction and due date is read from the pack in force on the relevant date | C10 |
| MOD-PAY-R-013 | A posted slip is never recalculated; later changes go through arrears, corrections or a cancellation | C2, PAY-R-240, PAY-R-250 |
| MOD-PAY-R-014 | Cancellation posts reversals and deletes no slip, ledger row or movement of days | C2, PAY-R-211 |
| MOD-PAY-R-015 | Gratuity, leave and bonus awards use the provision before expense | Design decision: monthly cost matches the service that earned it |
| MOD-PAY-R-016 | Individual pay is readable only with an explicit grant, through every report, operation and drill-down | C9, Design decision: pay is personal data |
| MOD-PAY-R-017 | Every write has a preview showing slips, tax trace and journal, and returns structured errors | C9 |
| MOD-PAY-R-018 | Enabling loads opening balances and year-to-date figures and ties them to control accounts. A date inside a period, or an unmet need, is a check at level ask for a reason [decision SWEEP-R1-6] | C8 |
| MOD-PAY-R-019 | The payroll register feed and the module cannot both post for one entity, branch and business date [decision MC-4] [review S2-29]. HR records without pay calculation do not post, so they may run beside the feed [decision PAY-6] | C8 |
| MOD-PAY-R-020 | A multi-entity pay run is one balanced register per employing entity | C1, [payroll statutory](/compliance/payroll-statutory/#finance-controls) |
| MOD-PAY-R-021 | [module: payroll and HR] The site compliance pack assembles, for one site and month, the roster, wage register, attendance, licence, payslip and deposit evidence, shows what is missing and is shared only with permission. It posts nothing [decision OPUS-9] | C4, C9, Design decision: clients ask contractors for this evidence |

## Decisions taken

1. Is salary payable always kept per employee? [Payroll accounting](/workflows/payroll-accounting/) allows a total by setting.

   Decision (27 December 2026): Both, by setting. Per employee is the default. With a total, the per-employee detail stays in the payroll register. K6 is amended to allow it. [decision PAY-1]

2. Is statutory computation in the first release, or only leave, attendance and the register?

   Decision (27 December 2026): Records and register first. Statutory computation is added per component and state as packs are verified. A user may always enter or override a statutory amount by hand, with a note. [decision PAY-2]

3. Staff loans: a module record or the core loan record?

   Decision (27 December 2026): The core loan record, recovered through pay. [decision PAY-3]

4. Is salary tax withholding added to the tax engine as a new determination kind?

   Decision (27 December 2026): Yes, as a new determination kind in the tax engine. [decision PAY-4]

5. Are recruitment and performance part of the first release?

   Decision (27 December 2026): They are in the product as optional features and are built later. [decision PAY-5]

6. May HR records be used while pay comes from a feed?

   Decision (27 December 2026): Yes. [decision PAY-6]

7. Gratuity provision: monthly rule or actuarial figure for the first release?

   Decision (27 December 2026): Both. The monthly rule applies, and an actuarial figure replaces it when one is supplied. [decision PAY-7]

## Open questions from review

[review S2-31] [review S2-68] The scheme rounds each contribution to the nearest rupee and ESI rounds each share up (`S-LIT-034`, `S-LIT-030`). [review L2-079] Confirm the portal's own check of September prorated figures and treatment of incomplete attendance against live validations. Confirm current ESI filing layouts and state-by-state professional tax, welfare fund, overtime and minimum-wage notifications. The coverage tests above do not establish those details.
