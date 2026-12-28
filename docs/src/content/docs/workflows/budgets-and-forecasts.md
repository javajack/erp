---
title: "Budgets and forecasts"
description: "Budgets by account and dimension, budget control on spending, and rolling cash and profit forecasts."
sidebar:
  order: 11
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

## Budgets

| Feature | Detail |
|---|---|
| Structure | Amount per account or account group [gap GP-B-001], per period, per any combination of entity, branch and dimensions |
| Versions | Original, revised, latest estimate; each kept for comparison |
| Entry | Spreadsheet-style grid, import, copy last year's actuals with a percentage change, spread a yearly figure by a seasonality pattern |
| Drivers | Lines can be formulas on statistical accounts: rooms sold times average rate, headcount times cost per head, covers times average bill |
| Ownership | Each branch or department owner fills their part; consolidation up the hierarchy; approval workflow |
| Storage | Budget figures live in the scenario ledger with the same accounts and dimensions as actuals, so every report can compare them |

## Budget control

| Level | Behaviour when a document would exceed the budget |
|---|---|
| Off | No test |
| Inform | Shows remaining budget on purchase and expense documents |
| Warn (default) | Shows the excess; the user may go on |
| Ask for a reason | Requires a reason to proceed |
| Ask for approval | Routes to the budget owner |
| Stop | Refuses until the budget is revised. Applies only where the entity sets it |

The check counts actuals plus approved-but-unposted commitments. The level is set per account group and scope; the entity may raise it. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-WF-1]

## Forecasts

| Forecast | Built from |
|---|---|
| Cash, short term | Open receivables adjusted by each customer's payment behaviour, scheduled payables, payroll dates, tax and statutory due dates, loan instalments, recurring documents |
| Profit, rolling | Actuals to date plus budget or trend for remaining periods; adjustable by driver |
| Scenario | A named set of what-if changes (a new store from July; price up 5%; a delayed collection) held in the scenario ledger and compared side by side |

Forecasts state their assumptions in plain language and are regenerated on schedule. An agent maintains them and explains what moved since the last version.

### Daily cash calendar

[review S3-49] Start with reconciled available cash by account, separating restricted money, clearing, undrawn facilities and stale feeds. Show dated receipts by expected payment, promise and delay scenario against supplier deadlines, payroll, tax, BSP and loan dates. Replace each forecast slice as it becomes committed, paid or financed. Exclude internal transfers from consolidated flows. Show the first shortfall day, peak gap and eligible invoices for [financing](/workflows/loans-and-capital/#financing-an-invoice).

Estimate each customer's funding cost by summing daily positive attributable outflows still unfunded times the stated annual funding rate divided by the day basis. Include tax paid before collection and credit receipts once. Label unassigned costs, uncertainty and assumed collection dates. Preserve forecast versions and compare each to bank actuals. Scenarios post no actual journals.

## Detailed rules

The finance administrator sets budgets' control modes and the budget settings below; each change is dated and audited.

### Limits

- A budget has two limits, each with its own control mode: the **annual** amount, and the **accumulated monthly** amount, which is the sum of the period shares (monthly by default) for periods that have started on or before the document's posting date. [gap GL-A-104]
- A budget on a group (of accounts, branches or dimension values) is compared with the total of everything beneath it. A document is tested against every budget that covers its line. [gap GL-A-104] No node under the group gets its own copy of the group amount. [gap GP-B-002]

### What counts against a limit

| Component | Amount, in functional currency [gap GL-A-104] |
|---|---|
| Purchase requests approved and still open | Quantity not yet ordered × estimated rate |
| Purchase orders approved and not closed | Ordered amount not yet billed |
| Actuals | Debits less credits on the account and dimension |
| This document | Its net debit |

- [review S3-50] Compute the proposed state after releasing converted quantities in their original periods. For a 100 order partly billed for 40 at expected price, show 60 committed and 40 actual. Recheck all affected annual and period limits under ordered locks including overlapping scopes and the active version. Show each result. Apply the more permissive rule on conflicting controls with warning and audit. Never grant approval rights through a budget override.
- The components in the table are added together and the sum is compared with the limit; they are never compared with it one by one. [gap GP-B-003]
- Each commitment is placed in a period by its own date: the request date for a request and the order date for an order. [gap GP-C-004] A request quantity not yet ordered must be converted to the unit in which the estimated rate is stated before it is multiplied. [gap GP-C-004] A foreign amount is converted to functional currency at the order's rate for an order, and at the rate for the request date for a request. [gap GP-C-004] A commitment that is closed, stopped, rejected or cancelled releases its amount at once. [gap GP-C-004]
- The annual test counts items dated within the fiscal year. The monthly test counts those from the start of the year to the end of the posting date's month, so later-dated actuals of the same fiscal year are left out. [gap GP-B-004] An amount that has moved from request to order to bill counts once. [gap GL-A-104]
- A limit is exceeded only when the total less the limit, rounded to the currency precision, is above zero; reaching it exactly is allowed. A document that does not increase the amount used, such as a credit or reversal, is not tested. [gap GL-A-104]
- The test runs when a request or order is approved and when a bill or journal posts. It runs inside that transaction with the budget's balances locked, so two concurrent documents cannot both use the same remainder; the later one is tested against the first. [gap GL-A-104] Where a clash between concurrent operations on the same budget stops one of them, it must return a distinct, retryable conflict result, never an over-budget refusal. [review S3-116] Retryable contention leaves the original command pending for resumption. Use the same key within the operation, including after worker replacement. Retrying with the same idempotency key must be safe. [gap GP-C-005]
- Every change that increases an approved commitment (an amendment, an added line, a higher quantity or rate, or a re-opening) must be tested again for the increase. [gap GP-A-005]
- The test applies to the final lines, after [splits](/core/dimensions-and-books/#splits-and-allocation-shares) and derived lines. It must not apply to closing journals or to reversals made by period close. [gap GP-A-006]

### Budget records and versions

- A budget line must name accounts and dimension values that belong to its entity. Never apply another entity's records. Warn on missing mapping and keep a local draft with the unresolved field. [review S3-116] An amount of zero or less is a check at level warn. [gap GP-A-001] [decision SWEEP-WF-2]
- Only one version of a budget controls at a time. A second budget for the same entity, account or account group, dimension values and period, overlapping even by one day, is a check at level warn; a revision of the same budget is not a second budget, and cancelled budgets are ignored. Where two such budgets cover a line, the one that leaves more remaining applies, and the result says so. Two concurrent saves must not leave one budget with two controlling versions. [gap GP-A-002] [decision SWEEP-WF-3]
- While a revision is in draft or awaiting approval, the earlier approved version must keep controlling. Approving the revision switches control to it in one atomic step. [gap GP-B-006]
- Activating a budget or a revision whose annual amount is below the amount already used (as counted in [what counts against a limit](#what-counts-against-a-limit)) must show the used amount. [gap GP-A-003] Activation is then a check at level warn by default: the user may go on, and the shortfall is recorded. An amount equal to the used amount passes. The test runs at every activation, revisions included. [gap GP-A-003] [decision SWEEP-WF-4]

### Period shares

- Each budget states the frequency of its period shares: monthly (default), quarterly, half-yearly or yearly. Periods start with the budget's first month, and the last one ends on the budget's end date. [gap GP-C-001] An equal share is the annual amount divided by the number of periods, rounded to the currency precision; the last share takes the residue, so the shares add up to the annual amount exactly. [gap GP-C-001]
- Manual shares and seasonality patterns are expected to total exactly the annual amount and exactly 100 percent. A difference is a check at level warn at every save and again at approval; the annual test uses the annual amount and the monthly test uses the shares as entered. [gap GP-C-002] [decision SWEEP-WF-5] Changing the annual amount must rescale manual shares by their percentages, rounded as above, with the last share taking the residue. Old share amounts are never kept. [gap GP-C-002]
- A budget that spans several fiscal years must carry a separate annual amount, with its own shares, for each year, so that each limit and the use compared with it cover the same window. A multi-year budget with only one total is kept as a draft that controls nothing until the amount for each year is entered, and an exception asks for them. [gap GP-C-003] [decision SWEEP-WF-6]

### Control policy and messages

- A budget control policy must say which mode applies, or that there is no control, for each class of event (request, order, actual posting) and for each of the two limits. [gap GP-A-004] A policy that controls requests or orders but has no control on actual postings is a check at level warn. [gap GP-A-004] [decision SWEEP-WF-7]
- The default mode for each limit and event class is a named setting (configurable default: warn for both the annual and the accumulated monthly limit) [decision SWEEP-WF-1]. A change of mode follows [effective dates](/core/configuration-model/#effective-dates): the mode in force on the document's business date applies. [gap GP-C-006]
- Where the entity has set ask for approval or stop, no role, held company-wide or otherwise, turns that result into a warning. [gap GP-B-005] [decision SWEEP-WF-1]
- A budget refusal or warning must return the budget, the limit tested, the excess and the amounts by component (requests, orders, actuals and this document), with links to the records. [gap GP-A-007]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| BUD-01 | Budgets by account, period and dimensions with versions | P1 |
| BUD-02 | Budget versus actual in every report | P1 |
| BUD-03 | Budget control modes with commitments counted | P2 |
| BUD-04 | Short-term cash forecast from open items and schedules | P1 |
| BUD-05 | Driver-based lines using statistical accounts | P2 |
| BUD-06 | Named scenarios in the scenario ledger | P2 |
