---
title: "Expenses and reimbursements"
description: "Employee claims, advances, corporate cards, petty spends and how they reach the books with tax credit intact."
sidebar:
  order: 4
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

Small spends are numerous, poorly documented and paid from mixed sources: personal cards, company cards, cash, UPI. This workflow keeps them out of suspense and tracks input credit against document, purpose, place, receipt and filing evidence [review S3-109].

## Documents

| Document | Purpose | Journal |
|---|---|---|
| Expense claim | Employee asks to be repaid | Dr expense by category and dimension, Dr input tax where creditable, Cr employee payable |
| Advance to employee | Travel or project float | Dr staff advance, Cr bank or cash |
| Advance settlement | Claim adjusted against advance | Dr employee payable, Cr staff advance up to the matched amount. Dr cash or bank, Cr advance for money returned. Pay only the residual claim [review S3-35] |
| Reimbursement payment | Paying approved claims | Dr employee payable, Cr bank; or routed through payroll |
| Company card statement | Spends on a corporate card | On posted spend Dr expense or staff recovery and eligible input, Cr card liability. Match an existing payable by Dr payable instead. Statement matching adds no expense. Dr card liability, Cr bank on settlement [review S3-35] |
| Petty cash voucher | Cash spend at a branch | Dr expense, Cr petty cash |
| Mileage and per-diem claim | Rate-based | Dr allowed travel expense, Cr employee payable at the selected policy rate [review S3-35] |

## Flow

~~~mermaid
flowchart LR
  S[Spend happens] --> C[Capture: photo, forward, card feed, UPI message]
  C --> X[Extract and classify]
  X --> P[Policy check]
  P --> A[Approve, on by default]
  A --> J[Post]
  J --> R[Reimburse or settle card]
~~~

## Policy as rules

| Rule | Example |
|---|---|
| Limits | Hotel per night by city tier and grade; meals per day |
| Evidence | Receipt expected above an amount; tax invoice in the company's name needed for credit |
| Time | Claim within a number of days of the spend |
| Category restrictions | No alcohol; personal items flagged |
| Approver | While approval is on (the default): manager, then finance above an amount; project owner for billable spends |
| Billable | Recharged to a customer with or without markup |

Each policy rule is a check at level warn by default; the entity may raise it, up to stop. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-WF-8]

A claim pays money to the person who raised it, so by default it is approved by someone else: the level is ask for approval. This is a separation of duties, which is an access right and not a business rule. The entity may lower it to ask for a reason (the business purpose), for example where the owner is the only user, and may name the approvers. Self-approval stays blocked. A lower business check never grants approval, payment release or access rights. Check both preparer and beneficiary, including delegated agents. [review S3-36] [decision SWEEP-WF-9]

Violations are shown to the claimant before submission, then to any approver with the rule that was breached.

## Tax points

| Situation | Treatment |
|---|---|
| Bill names the company and its registration | Input credit considered under the pack's eligibility table |
| Bill names the employee | Expense by default. Warn and show tax exposure on a contrary claim [review S3-109] |
| Categories where credit is blocked by law | Expense by default and retain the blocked reason. Warn on any contrary claim [review S3-109] |
| Spends attracting reverse charge | Dr pending input or cost, Cr reverse-charge liability per P05. Default to expense or pending for unsupported input above. A contrary claim warns with tax impact [review S3-36] |
| Payments to individuals that attract withholding | Flagged; rare in claims but common in petty contractor payments |
| Cash payments above the legal limit to one person in a day | Flagged at entry |

## Corporate cards

Card feeds arrive as lines. Each line needs an owner and evidence. The platform asks the cardholder for the receipt through chat or e-mail, proposes a category from merchant data, and keeps unmatched lines in a per-cardholder queue. Month-end shows what is still unexplained.

### Site cash and split receipts

[review S3-36] Allow offline photo or voice capture with site, custodian, date, payee and device event ID. Sync once. Show remaining advance, cash handed over and missing evidence by age. A missing receipt warns. Split by personal, reimbursable, company-paid and client-recharge amounts. Check cash and withholding across channels by actual vendor and test recharge GST separately. Track a missing deduction on an already paid invoice separately from staff repayment.

Reserve each approved net claim once across payroll, bank and petty cash. Link receipt, card movement and claim. Similar photos are a check at level warn by default: the claim goes on, and the pair is shown to the reviewer and on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). From 28 December 2026 this replaces the default level ask for a reason [decision OPUS-12]. The same claim, card movement or receipt is still never paid twice: a confirmed duplicate links to the first. A confirmed shared spend has one cost. On rejection release unused reservations and recover only confirmed overpayments.

## Where agents help

| Task | Agent role | Default autonomy |
|---|---|---|
| Read receipts | Extracts merchant, date, amount, tax, registration | Proposes |
| Assemble a trip claim | Groups receipts by trip dates and locations | Proposes |
| Policy pre-check | Explains violations to the claimant | Automatic |
| Chase missing receipts | Drafts requests | Send only under an active, scoped grant [review S3-109] |
| Spot duplicates and personal spends | Compares across claims and cards | Alerts |

[core] For unpaid advances and signed transfers use [cash custody](/core/open-items/#cash-and-field-custody) and J108.1 or J109.1. Reconcile later bill evidence against the original expense.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| EXP-01 | Claims, advances, settlements, petty cash and card statements with the journals above | P0 |
| EXP-02 | Capture by photo, forward and chat with extraction | P0 |
| EXP-03 | Policy rules with pre-submission feedback | P1 |
| EXP-04 | Credit eligibility per line from pack tables | P0 |
| EXP-05 | Card feed with per-cardholder queues | P2 |
| EXP-06 | Billable expenses recharged to customers | P2 |
| EXP-07 | Reimbursement through payment run or payroll feed | P1 |
