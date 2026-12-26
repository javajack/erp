---
title: "Period close"
description: "Month-end and year-end as a tracked checklist of automated and human tasks, with locks, reconciliations and sign-off."
sidebar:
  order: 8
---

Close is where bookkeeping becomes reporting. In most small businesses it happens once a year in the accountant's office. The platform makes it a **continuous, mostly automated checklist** so that monthly numbers are trustworthy and year-end is short.

## The close checklist

A close is a document for one entity and period, holding tasks. Each task has an owner (a person, a role or an agent), a state, evidence and a result. Templates supply the standard list; tenants add their own.

~~~mermaid
flowchart TD
  A[1. Capture complete?] --> B[2. Reconcile]
  B --> C[3. Adjust]
  C --> D[4. Tax and statutory]
  D --> E[5. Review]
  E --> F[6. Lock and report]
~~~

| Stage | Task | Automated check or action |
|---|---|---|
| 1 Capture | All bank lines booked | Count of unreconciled lines per account is zero or explained |
| | All feeds received | Daily sales, settlements, payroll and stock feeds present for every day and branch |
| | No drafts or proposals left | List of documents not yet posted, by owner |
| | Bills for all debits | Bank debits without a bill |
| | Recurring documents raised | Templates that should have fired |
| 2 Reconcile | Banks and cash | Reconciliation statements frozen; cash counts recorded |
| | Clearing accounts | Each tender clears to its expected residual |
| | Receivables and payables | Sub-ledger equals control account (always true by construction; reported for the file); negative balances and stale on-account items listed |
| | Inter-branch and inter-company | Each pair nets to zero; differences listed |
| | Tax ledgers | Books versus tax-portal ledgers and statements |
| | Loans | Balance versus lender statement |
| | Stock | Ledger versus the stock system's closing value |
| 3 Adjust | Depreciation | Run per layer |
| | Prepaid release and deferred revenue recognition | Schedules run |
| | Accruals | Expenses incurred but not billed (from purchase orders, recurring patterns, last year's same month); revenue earned but not invoiced |
| | Provisions | Bad debts by ageing rule; gratuity and leave from the payroll system; bonus |
| | Foreign currency revaluation | Open items and bank balances |
| | Interest accruals | Loans, deposits, overdue supplier payments under statute |
| | Allocations | Head-office cost and shared-service allocation runs |
| 4 Tax and statutory | Indirect-tax return data | Outward and inward summaries tie to the ledgers |
| | Withholding | Deducted versus deposited; pending challans |
| | Statutory payroll dues | Paid by due dates |
| | Credit reversals | Rules that fire with time (unpaid suppliers, blocked use) |
| 5 Review | Variance analysis | Each line versus prior month, prior year and budget; unusual movements explained in words |
| | Anomaly scan | Round-sum journals, weekend postings, back-dated entries, entries to rarely used accounts, reversed-and-reposted patterns |
| | Manual journals review | All manual journals of the period, with author and reason |
| 6 Lock and report | Lock the period | By layer and by branch; reopen needs approval and is logged |
| | Reporting pack | Financial statements, management pack, covenant and lender reports |
| | Sign-off | Named approver; snapshot of balances stored |

## Locks

| Lock | Scope | Effect |
|---|---|---|
| Soft close | Entity, branch, module (sales, purchases, bank) | Blocks everyone except holders of a role the soft close names, such as a finance role |
| Hard close | Entity and layer | Blocks everyone; only a reopen with approval lifts it |
| Tax-period lock | Registration and return period | Set when a return is filed; documents of that period can only be corrected through the legal route |
| Year lock | Entity | Set after audit sign-off |

Back-dated documents arriving after a soft close are redirected to the current period with the original date kept as a reference, or held for the controller's decision, according to a setting. The default is to hold: nothing is posted until the controller decides. A redirected journal must always record the original document date. The finance administrator changes the setting, and the change is dated and audited. [gap GD-B-016]

A lock may be as narrow as one document type, such as sales invoices only. Cancelling, or reversing and reposting, tests the original posting date as well as the dates of the new journals, so a later-dated reversal cannot cancel a document in a locked period ([period locks](/core/ledger-kernel/#period-locks-k5)). [gap GL-A-025]

There is no separate freeze-through date: to stop entries up to a date, lock every period up to it. No one has an implicit exemption, the owner, administrators and system jobs included. Only a holder of a role that a soft close names may post into it, and nobody may post into a hard close. [gap GL-A-026]

## Year-end

| Step | Detail |
|---|---|
| Closing stock | From the stock feed or a counted value |
| Tax provision and deferred tax | From the statutory and tax layers |
| Appropriations | Transfer to reserves, dividends, partners' remuneration and interest, profit sharing by ratio |
| Closing entries | Income and expense to profit and loss, then to retained earnings or capital accounts. Computed as a closing journal in a separate closing period so that the pre-close trial balance remains reportable |
| Opening balances | Derived from prior-year closing snapshot; no manual carry-forward |
| Audit adjustments | Posted into the closed year through a controlled reopen or an "audit adjustments" period, with the pre-audit and post-audit views both retained |
| New-year setup | Number series for the new year, budget roll-forward, rate and rule updates from packs |

## Continuous close

Because feeds, bank lines and rules run daily, most stage 1 and 2 tasks can show green every day. The platform shows a **close-readiness score** per entity and branch, with the list of what is holding it back, so month-end is a review of exceptions.

## Where agents help

| Task | Agent role | Default autonomy |
|---|---|---|
| Run the checklist | Executes automated tasks, collects evidence, assigns the rest | Automatic |
| Propose accruals | From patterns, open orders and contracts, with the basis shown | Proposes |
| Write variance commentary | Explains movements by drilling into documents | Drafts |
| Chase people | Missing bills, unexplained bank lines, branch cash-ups | Automatic |
| Prepare the audit file | Schedules, reconciliations, samples requested by the auditor | Automatic |

## Detailed rules

Every setting named below is changed by the entity's finance administrator, and each change is dated and audited.

### Stock agreement before year-end

This gate applies to an entity whose stock system sends valuation movements and has at least one dated on or before the closing end date. The year-end close must be refused until both checks pass, in this order. [gap GL-A-032]

1. **Values agree.** Take the balance of all inventory accounts, inactive ones included, up to the end date, and the stock system's closing value for that date across all branches and warehouses. Round each to the currency precision, subtract, and round the difference. A zero difference passes. Otherwise the difference must be at most the tolerance percentage of the absolute stock value (configurable default 1 percent, inclusive), and a named person must confirm that exact signed amount. A zero stock value allows no difference. The refusal shows both balances and the date. [gap GL-A-032]
2. **Stock closing is complete and current.** The stock system must have sent a completed closing statement covering the whole entity for exactly that end date. A statement that is missing, in progress or outdated is refused. So is one followed by any new, corrected or cancelled movement dated on or before the end date; a change at the same instant as the statement passes. [gap GL-A-032]

The confirmation records acceptance and posts nothing. A changed difference needs a new confirmation. [gap GL-A-032]

### Deferred revenue and expense runs

The schedule arithmetic is in [deferral proration](/core/posting-rule-catalogue/#deferral-proration). [gap GL-A-086]

- The run is automatic (on by default) and also available on request. It must recognise every period that is due and not yet recognised, oldest first, so missed runs catch up. A scheduled run recognises periods up to the previous day. [gap GL-A-086]
- A period whose amount is zero in the transaction currency, or rounds to zero in the functional currency, posts nothing and is carried forward. [gap GL-A-086]
- If a period's end date is locked for the run, the journal is dated on the last day of the month that contains the first open date after the lock, even when that is later than the run's cut-off. The journal records the original period end, and the next period is still measured from it. [gap GL-A-086]
- Each source line and period is posted on its own, with an idempotency key made of both. A failure rolls back that one posting, marks the source document with the error, raises a task and lets the other items continue. A later run retries it and cannot post it twice. [gap GL-A-086]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| CLS-01 | Close checklist document with task templates, owners, evidence and state | P1 |
| CLS-02 | Automated completeness and reconciliation checks listed above | P1 |
| CLS-03 | Soft, hard, tax-period and year locks with audited reopen | P0 |
| CLS-04 | Accrual, prepaid, deferred revenue, revaluation and provision runs | P1 |
| CLS-05 | Closing journal in a closing period; derived opening balances | P0 |
| CLS-06 | Audit-adjustment handling with pre- and post-audit views | P1 |
| CLS-07 | Close-readiness score per entity and branch | P2 |
| CLS-08 | Anomaly scan and manual-journal review list | P1 |
