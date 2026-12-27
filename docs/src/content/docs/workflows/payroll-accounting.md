---
title: "Payroll accounting"
description: "Booking salary cost, statutory dues and employee balances from a payroll register, whether the payroll module or an external system produces it."
sidebar:
  order: 10
---

The platform does not compute payslips in its core. A payroll system (the platform's own optional [payroll and HR module](/modules/payroll-and-hr/), or a third-party product through a feed) produces a **payroll register**; the platform books it, tracks every statutory liability to payment, and reports cost by branch and department. Statutory computation rules are covered in the [payroll statutory pack](/compliance/payroll-statutory/).

## From register to ledger

~~~mermaid
flowchart LR
  PR[Payroll register<br/>per employee, component, cost centre] --> J[Payroll journal]
  J --> NP[Net pay payable] --> BP[Salary payment batch]
  J --> SD[Statutory dues payable<br/>per registration] --> CH[Challan payments by due date]
  J --> OD[Other deductions<br/>loans, advances, insurance]
  J --> EC[Employer cost by branch,<br/>department, project]
~~~

| Register element | Ledger treatment |
|---|---|
| Earnings (basic, allowances, overtime, incentives, arrears) | Dr salary and wages by component group, with branch, department and project dimensions |
| Employer contributions to retirement and insurance funds | Dr employer contribution expense, Cr the respective payable under the right registration |
| Employee contributions deducted | Cr the respective payable |
| Income tax deducted from salary | Cr tax withheld on salary, under the right deductor registration |
| State-level deductions | Cr payable under the state registration |
| Loan and advance recoveries | Cr staff loans and advances per employee |
| Reimbursements paid through payroll | Dr employee payable (clears approved claims) |
| Net pay | Cr salaries payable per employee or in total, by setting |
| Provisions (gratuity, leave, bonus) | Dr employee benefit expense, Cr provision; monthly by rule or from an actuarial figure |
| Contract staff and consultants | Direct hires on payroll. For contractor staff and consultants billed by a vendor, test payer, service, thresholds and exceptions before withholding (`03-231`, `02-038`, `03-227`) |

## Tracking liabilities to payment

Each statutory payable is an obligation with a registration, a period, an amount and a due date. The compliance calendar lists them; payment of the challan clears the payable and stores the acknowledgement. A late or short payment is flagged with the interest and penalty the pack computes.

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

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PAY-01 | Payroll register (from the module or a feed) producing one journal per run with dimension splits | P0 |
| PAY-02 | Statutory payables per registration and period, tracked to challan | P0 |
| PAY-03 | Employee sub-ledger for payables, advances, loans and claims | P0 |
| PAY-04 | Monthly provisions for long-term employee benefits by rule or supplied figure | P1 |
| PAY-05 | Salary payment batch through the bank integration | P1 |
| PAY-06 | Optional statutory payroll computation (payroll and HR module) | P2 |
