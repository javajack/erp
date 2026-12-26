---
title: "Budgets and forecasts"
description: "Budgets by account and dimension, budget control on spending, and rolling cash and profit forecasts."
sidebar:
  order: 11
---

## Budgets

| Feature | Detail |
|---|---|
| Structure | Amount per account or account group, per period, per any combination of entity, branch and dimensions |
| Versions | Original, revised, latest estimate; each kept for comparison |
| Entry | Spreadsheet-style grid, import, copy last year's actuals with a percentage change, spread a yearly figure by a seasonality pattern |
| Drivers | Lines can be formulas on statistical accounts: rooms sold times average rate, headcount times cost per head, covers times average bill |
| Ownership | Each branch or department owner fills their part; consolidation up the hierarchy; approval workflow |
| Storage | Budget figures live in the scenario ledger with the same accounts and dimensions as actuals, so every report can compare them |

## Budget control

| Mode | Behaviour when a document would exceed the budget |
|---|---|
| Inform | Shows remaining budget on purchase and expense documents |
| Warn | Requires a reason to proceed |
| Approve | Routes to the budget owner |
| Block | Refuses until budget is revised |

The check counts actuals plus approved-but-unposted commitments. Mode is set per account group and scope.

## Forecasts

| Forecast | Built from |
|---|---|
| Cash, short term | Open receivables adjusted by each customer's payment behaviour, scheduled payables, payroll dates, tax and statutory due dates, loan instalments, recurring documents |
| Profit, rolling | Actuals to date plus budget or trend for remaining periods; adjustable by driver |
| Scenario | A named set of what-if changes (a new store from July; price up 5%; a delayed collection) held in the scenario ledger and compared side by side |

Forecasts state their assumptions in plain language and are regenerated on schedule. An agent maintains them and explains what moved since the last version.

## Detailed rules

The finance administrator sets budgets' control modes; each change is dated and audited.

### Limits

- A budget has two limits, each with its own control mode: the **annual** amount, and the **accumulated monthly** amount, which is the sum of the monthly shares for months that have started on or before the document's posting date. [gap GL-A-104]
- A budget on a group (of accounts, branches or dimension values) is compared with the total of everything beneath it. A document is tested against every budget that covers its line. [gap GL-A-104]

### What counts against a limit

| Component | Amount, in functional currency [gap GL-A-104] |
|---|---|
| Purchase requests approved and still open | Quantity not yet ordered × estimated rate |
| Purchase orders approved and not closed | Ordered amount not yet billed |
| Actuals | Debits less credits on the account and dimension |
| This document | Its net debit |

- The annual test counts items dated within the fiscal year. The monthly test counts those from the start of the year to the end of the posting date's month. An amount that has moved from request to order to bill counts once. [gap GL-A-104]
- A limit is exceeded only when the total less the limit, rounded to the currency precision, is above zero; reaching it exactly is allowed. A document that does not increase the amount used, such as a credit or reversal, is not tested. [gap GL-A-104]
- The test runs when a request or order is approved and when a bill or journal posts. It runs inside that transaction with the budget's balances locked, so two concurrent documents cannot both use the same remainder; the later one is tested against the first. [gap GL-A-104]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| BUD-01 | Budgets by account, period and dimensions with versions | P1 |
| BUD-02 | Budget versus actual in every report | P1 |
| BUD-03 | Budget control modes with commitments counted | P2 |
| BUD-04 | Short-term cash forecast from open items and schedules | P1 |
| BUD-05 | Driver-based lines using statistical accounts | P2 |
| BUD-06 | Named scenarios in the scenario ledger | P2 |
