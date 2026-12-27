---
title: "Expenses and reimbursements"
description: "Employee claims, advances, corporate cards, petty spends and how they reach the books with tax credit intact."
sidebar:
  order: 4
---

Small spends are numerous, poorly documented and paid from mixed sources: personal cards, company cards, cash, UPI. This workflow keeps them out of suspense and preserves input credit where a valid tax invoice exists.

## Documents

| Document | Purpose | Journal |
|---|---|---|
| Expense claim | Employee asks to be repaid | Dr expense by category and dimension, Dr input tax where creditable, Cr employee payable |
| Advance to employee | Travel or project float | Dr staff advance, Cr bank or cash |
| Advance settlement | Claim adjusted against advance | Cr staff advance; balance paid or recovered |
| Reimbursement payment | Paying approved claims | Dr employee payable, Cr bank; or routed through payroll |
| Company card statement | Spends on a corporate card | Dr expense per line, Cr card liability; settlement Dr card liability, Cr bank |
| Petty cash voucher | Cash spend at a branch | Dr expense, Cr petty cash |
| Mileage and per-diem claim | Rate-based | Computed from policy rates |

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

A claim pays money to the person who raised it, so by default it is approved by someone else: the level is ask for approval. This is a separation of duties, which is an access right and not a business rule. The entity may lower it to ask for a reason (the business purpose), for example where the owner is the only user, and may name the approvers. Self-approval stays blocked while approval is on. [decision SWEEP-WF-9]

Violations are shown to the claimant before submission, then to any approver with the rule that was breached.

## Tax points

| Situation | Treatment |
|---|---|
| Bill names the company and its registration | Input credit considered under the pack's eligibility table |
| Bill names the employee | Expense only; no credit |
| Categories where credit is blocked by law | Expense only; stored as blocked so the reason is reportable |
| Spends attracting reverse charge | Liability and credit lines added by the engine |
| Payments to individuals that attract withholding | Flagged; rare in claims but common in petty contractor payments |
| Cash payments above the legal limit to one person in a day | Flagged at entry |

## Corporate cards

Card feeds arrive as lines. Each line needs an owner and evidence. The platform asks the cardholder for the receipt through chat or e-mail, proposes a category from merchant data, and keeps unmatched lines in a per-cardholder queue. Month-end shows what is still unexplained.

## Where agents help

| Task | Agent role | Default autonomy |
|---|---|---|
| Read receipts | Extracts merchant, date, amount, tax, registration | Proposes |
| Assemble a trip claim | Groups receipts by trip dates and locations | Proposes |
| Policy pre-check | Explains violations to the claimant | Automatic |
| Chase missing receipts | Messages cardholders | Automatic |
| Spot duplicates and personal spends | Compares across claims and cards | Alerts |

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
