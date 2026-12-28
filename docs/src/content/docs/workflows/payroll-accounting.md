---
title: "Payroll accounting"
description: "Booking salary cost, statutory dues and employee balances from a payroll register, whether the payroll module or an external system produces it."
sidebar:
  order: 10
---

[core] Payroll posting and settlement. [module: payroll and HR] Employment, payslips and native runs under [C1](/modules/module-contract/).

The platform does not compute payslips in its core. A payroll system (the platform's own optional [payroll and HR module](/modules/payroll-and-hr/), or a third-party product through a feed) produces a **payroll register**; the platform books it, tracks every statutory liability to payment, and reports cost by branch and department. Statutory computation rules are covered in the [payroll statutory pack](/compliance/payroll-statutory/).

## From register to ledger

~~~mermaid
flowchart LR
  PR[Payroll register<br/>per employee, component, cost centre] --> J[Payroll journal]
  J --> NP[Salary payable before payment tax] --> BP[Salary payment batch]
  J --> SD[Statutory dues payable<br/>per registration] --> CH[Challan payments by due date]
  J --> OD[Other deductions<br/>loans, advances, insurance]
  J --> EC[Employer cost by branch,<br/>department, project]
~~~

| Register element | Ledger treatment |
|---|---|
| Earnings (basic, allowances, overtime, incentives, arrears) | Dr salary and wages by component group, with branch, department and project dimensions |
| Employer contributions to retirement and insurance funds | Dr employer contribution expense, Cr the respective payable under the right registration |
| Employee contributions deducted | Cr the respective payable |
| Ordinary salary withholding | [core] Project at accrual. Credit tax payable under the deductor registration on payment (J106) |
| State-level deductions | Cr payable under the state registration |
| Loan and advance recoveries | Cr staff loans and advances per employee |
| Reimbursements paid through payroll | Dr employee payable (clears approved claims) |
| Accrued pay before payment tax | Cr salaries payable per employee or in total, by setting |
| Provisions (gratuity, leave, bonus) | Dr employee benefit expense, Cr provision; monthly by rule or from an actuarial figure |
| Contract staff and consultants | Direct hires on payroll. For contractor staff and consultants billed by a vendor, test payer, service, thresholds and exceptions before withholding (`03-231`, `02-038`, `03-227`) |

### Run control

[review S3-37] Identify each regular, arrears, exit or off-cycle run by employer, source and run ID. Match employee, employment spell, earning period, component and source line across module and feed. Reconcile gross earnings plus approved reimbursements less employee deductions and recoveries to net pay. Employer charges sit outside that calculation. Show negative net as a recovery under review. Missing dimensions warn and use an unassigned split.

For gross 100, claim 5, employee contributions 8, salary tax 4 and employer contributions 9, Dr wages 100, Dr employee payable 5, Dr employer cost 9, Cr contributions 17 and Cr salaries payable 97 ([J104, J105 and J211](/core/posting-rule-catalogue/)). On payment J106 debits salaries payable 97 and credits bank 93 and salary tax payable 4. Even on the same day recognise withholding once. Consume the claim reservation once. Apply prior provisions by Dr provision, Cr employee cost for amounts already charged. For a corrected register show employee deltas and post a linked adjustment. Reconcile aggregated journals to the restricted employee schedule.

## Tracking liabilities to payment

Each statutory payable is an obligation with a registration, a period, an amount and a due date. The compliance calendar lists them; [review S3-38] Match actual paid shares to challan and bank debit by establishment and component. Dr payable, Cr bank once. Track short, excess, returned and unmatched payments and acknowledgement status independently. For salary clear the confirmed share under J106, splitting bank and newly triggered tax. Review any returned tax share against remittance evidence. Reverse only returned lines and reopen those employees. Never resend unknown bank outcomes. A late or short payment is flagged with the interest and penalty the pack computes.

[review S3-40] On resignation, dismissal, removal or retrenchment, schedule the wage component within two working days under the ordinary rule. Apply any governing variation and show the dated calendar and warning. Track other exit components on their own clocks (`R-WF-001`).

## Employee sub-ledger

| Balance | Source |
|---|---|
| Salary payable | Payroll journal less payment |
| Advances and loans | Advance documents less recoveries |
| Reimbursements due | Approved claims less payment |
| Full-and-final dues | Settlement register on exit |

## Cost analysis

| View | Use |
|---|---|
| Employee cost by branch, department, project | Profitability and budgets |
| Cost-to-company versus booked cost | Reconciliation with the payroll system |
| Headcount as a statistical measure | Allocation basis and per-head ratios |
| Capitalised employee cost | Development projects where the standard allows |

### Wage and client evidence

[review S3-38] Compare attendance, paid shifts and billed posts by site and month. Reconcile the dated labour and salary tax pack to register bases, excluded components, arrears, employer shares, wage dates and exit dues. Warn on differences and show consequences. Keep vendor bills separate from employees. Prepare a scoped bundle of wage proof, challans, licences, missing items and expiry dates. Mask personal fields and require export rights on each retrieval. Payment and filing remain human actions.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PAY-01 | Payroll register (from the module or a feed) producing one journal per run with dimension splits | P0 |
| PAY-02 | Statutory payables per registration and period, tracked to challan | P0 |
| PAY-03 | Employee sub-ledger for payables, advances, loans and claims | P0 |
| PAY-04 | Monthly provisions for long-term employee benefits by rule or supplied figure | P1 |
| PAY-05 | Salary payment batch through the bank integration | P1 |
| PAY-06 | Optional statutory payroll computation (payroll and HR module) | P2 |
