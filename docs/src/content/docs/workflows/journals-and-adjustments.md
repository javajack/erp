---
title: "Journals and adjustments"
description: "Manual journals, accruals, prepayments, provisions and other entries that do not start from a commercial document."
sidebar:
  order: 7
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

Most ledger lines should come from documents and feeds. Manual journals are the exception path and are treated as such: fewer are better, and each one is explained.

## Manual journal

| Feature | Detail |
|---|---|
| Lines | Any number of debit and credit lines naming accounts directly, with party, branch and dimensions as each account requires |
| Restrictions | A manual journal may post to any control account. Receivable, payable and tax control accounts keep their existing conditions: the special permission, the party or tax registration, and on receivable and payable accounts a bill reference. Every other control account (bank, employee, fixed asset, accrual, clearing, till, voucher, loyalty, work in progress per order) accepts a manual journal line with a warning and a reason, at level ask for a reason by default. The override is recorded and shown on the exception list. An amount not tagged with its party, asset or other reference is an unallocated item (an amount not yet assigned) on that account's reconciliation until someone assigns it. Inventory accounts follow their own manual journal rule [decision CORE-10]. A line on a receivable or payable control account creates or settles an open item through its bill reference, and is a sub-ledger entry under [K6](/core/ledger-kernel/#invariants) [gap GD-B-018] [decision CORE-10] |
| Bank lines | A manual journal line on a bank ledger appears as a book entry to be matched in reconciliation, with the warning and reason in the row above [decision CORE-10] |
| Inventory accounts | A manual journal to an inventory account is allowed, with a warning, at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The amount is shown as a "manual inventory adjustment" line on the stock-to-ledger reconciliation (the comparison of stock value with the inventory account balances), so that the reconciliation still ties [decision CORE-8]. The "manual inventory adjustment" line applies to an entity on perpetual stock accounting. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown [decision CORE-8] |
| Reason and evidence | Ask for a reason by default and warn on missing narration. Preserve the original text [decision SWEEP-R4-8]; warn on absent evidence above the configured amount [review S3-46]. Generated reference text is added as extra narration and never replaces what the user typed [gap GD-B-021] |
| Approval | By decision table; a manual journal above a threshold, or touching sensitive accounts, needs a second person |
| Templates | Saved patterns with fixed accounts and variable amounts |
| Auto-reversing | Posts its reversal on a chosen date, normally the first day of the next period |
| Recurring | Schedule with fixed or formula-based amounts |
| Import | Spreadsheet upload validated line by line before any posting |
| Layer | Statutory by default; tax, management or elimination when chosen |

## Accountant's voucher idiom

Accountants trained on voucher-based packages think in voucher types and enter data from the keyboard at speed. The platform keeps that idiom as an **entry mode** over the same documents:

| Voucher type they expect | Platform document |
|---|---|
| Sales, Purchase | Sales invoice, purchase bill |
| Receipt, Payment | Receipt, payment |
| Contra | Own-account transfer |
| Journal | Manual journal |
| Debit note, Credit note | Same |
| Memorandum, optional | Provisional journal |
| Reversing journal | Auto-reversing journal |

Keyboard-first entry, account lookup by typing, repeat-last-narration, quick party creation in line, and a single screen that switches type with a key are requirements, because speed of entry is the main reason accountants stay with incumbent tools.

## Period adjustments

| Adjustment | Driven by | Journal pattern |
|---|---|---|
| Accrued expense | Service received, bill not yet in | Dr expense, Cr accrued expenses; reverses when the bill posts or on the first day of the next period |
| Prepaid expense | Bill covers future periods | On bill Dr prepaid, Cr supplier for the net service. Account separately for tax and withholding per P24. [review S3-47] Each period Dr expense, Cr prepaid by schedule |
| Accrued income | Earned, not invoiced | Dr unbilled revenue, Cr revenue; reverses on invoice |
| Deferred income | Invoiced or received in advance | On invoice Dr customer, Cr deferred revenue and applicable output tax. [review S3-47] Each period Dr deferred revenue, Cr revenue |
| Depreciation | Asset register | See [Fixed assets](/workflows/fixed-assets/) |
| Provision for doubtful debts | Ageing rule or specific identification | Dr provision expense, Cr provision |
| Employee benefit provisions | Payroll module, external payroll system or actuary | Dr employee cost, Cr provision for gratuity or leave |
| Bonus and incentives | Policy rate on wages or scheme | Dr employee cost, Cr bonus payable |
| Interest | Loan and deposit schedules | Dr accrued interest receivable, Cr interest income or Dr interest expense, Cr accrued payable. Clear prior accruals on settlement [review S3-47] |
| Exchange revaluation | Open foreign-currency items and balances | For an asset increase Dr valuation adjustment, Cr unrealised gain. Reverse for a loss or a liability increase [review S3-47] |
| Inventory | Inventory module, stock feed or count | See [External sub-ledgers](/core/external-subledgers/#stock-valuation-movement) |
| Income-tax provision | Computation from statutory and tax layers | Dr tax expense, Cr provision for tax; advance tax and tax credits set off |
| Deferred tax | Timing differences between layers | For an increase in recognised deferred tax liability Dr tax expense, Cr liability. For an asset Dr asset, Cr tax benefit. Follow the underlying equity or reserve route where applicable [review S3-47] |
| Prior-period items | Errors found after the year is locked | Show the applicable framework's current adjustment or restatement route including opening equity and comparatives. Keep issued figures and post linked corrections only [review S3-47] |

Each scheduled adjustment is a **schedule** document: it has a basis, a start and end, a method, and produces dated journals that can be traced back to it.

## Reclassification and correction

| Need | Tool |
|---|---|
| Wrong account or dimension on a posted document, period open | Reverse-and-repost through the document with corrected coding. Its payments stay allocated: the settlements move to the new journal. A true cancellation still releases them [decision CORE-3] |
| Same, period closed | Reclassification journal in the current period with a link to the original |
| Bulk recoding (for example, a category mapped to the wrong account for three months) | Bulk reverse-and-repost by filter, previewed as a difference report before applying. Payments stay allocated and move to the new journals [decision CORE-3] |
| Splitting a balance across dimensions | Dimension reclassification journal |

## Controls on manual journals

- Listed in every period's review with author, approver and reason.
- Flags for round amounts, entries posted outside working hours, entries just under approval limits, and accounts rarely used.
- A manual journal that duplicates what a document type would do (for example, crediting a customer directly) is warned against, with the right document suggested.
- Agents may draft manual journals; posting one always needs a human approver.

## Detailed rules

### Amounts and balance

Each line's amount in its own currency is rounded to that currency's precision first, then converted and rounded again. The journal must balance in functional currency after this. A difference within the bound for [round-off and conversion residue](/core/posting-engine/#round-off-and-conversion-residue) is posted as an explicit round-off line [decision CORE-14]; For a larger difference, the user may choose to place it on a line to the unassigned postings account (a holding account on every chart), with a reason; an API caller may ask for the same. The journal still balances. Without that choice the journal is returned for correction, showing the difference, including on imports [decision SWEEP-R3-9]. [core] Ignore an entirely empty row at level inform. Warn on an economic line missing its amount, retain the row and source in draft and offer a computable provisional amount with an exception. Never infer zero or post invented figures [gap GD-C-017] [decision SWEEP-R4-8]

A foreign-currency line with no rate does not stop the journal. A person is asked for a rate, and only a positive rate is used [review S3-46]. An unattended posting (API, agent or batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). The maximum rate age is a check at level warn ([finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate)) [decision CORE-1]. If the pair of currencies has never had a rate, there is no earlier one to use: the journal is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1]

### Lines that refer to a document

Separate informational links from settlement instructions. Only an explicit settlement consumes a balance. Warn on closed, unapproved, unposted or wrong-side references below and offer an unapplied item with its own identity. Keep control-account permissions firm. [review S3-46] An explicit allocation is tested against the limits below. Going above an order total or an open balance is a check at level warn by default, not a refusal. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level [gap GD-A-055] [decision SWEEP-R4-7]

| Reference | Rule |
|---|---|
| Advance | A customer advance is a credit and a supplier advance a debit [gap GD-A-055] |
| Sales or purchase order | A sales order takes no debit and a purchase order no credit. The order must be approved, not closed and not fully billed. Existing advances plus this journal above the order's total is a check at level warn; if the user goes on, the excess becomes an unallocated advance (money on the party not yet set against a bill) [gap GD-A-055] [decision SWEEP-R4-7] |
| Invoice or bill | It must be posted. An amount above its open balance is a check at level warn; if the user goes on, the excess becomes an unallocated advance. Debit and credit notes are outside this test [gap GD-A-055] [decision SWEEP-R4-7] |
| Earlier journal | Not itself. That journal must have an unmatched line on the same account with an amount on the opposite side. An asset account is credited and a liability account debited. System exchange-difference journals are exempt from the side tests [gap GD-A-055] |

Document holds apply too (see [holds](/workflows/purchases-and-payables/#holds-on-bills-and-suppliers)).

### One reversal per journal

A journal has at most one posted whole reversal, keeping its original rates (see [reversal](/core/ledger-kernel/#reversal)). A partial reversal of named lines, which only an operation on the source document may ask for, reverses each line only once. A draft reversal does not count. A reversal journal is not itself reversed; post a new journal instead [gap GD-A-058]

[review S3-48] Lock original lines across whole, partial, scheduled and document-triggered reversals. Reverse a balanced remaining set only. For expense accrued 100 and invoice covering 60, reverse 60 on matching and leave 40 due. If an automatic reversal already cleared 100, release nothing again. Recheck withholding at accrual and invoice against one cumulative base. Track input eligibility separately. A cancellation or recode appends allocation movements, preserving the earlier as-of view.

### Posting in the background

A large journal (more lines than a configurable default of 100) may be posted or cancelled in the background. The document then shows **posting pending** or **cancellation pending**, and the call returns a job handle. It is not posted until the journal is written. [review S3-115] Record dependent requests as waiting with a warning. On completion recheck balances and rights against the committed version. A failed prerequisite leaves a review task. A repeated dependent command cannot post twice. A repeated request adds no second job; a failure returns the document to its previous state with the error [gap GD-A-008]

### Revaluation runs

Scope, tolerance and scheduling are in [period-end revaluation](/core/dimensions-and-books/#period-end-revaluation). Also:

- A functional balance left on an account and party whose foreign balance is zero is a realised difference. Its clearing journal posts to the realised exchange difference account and is never auto-reversed [gap GD-A-032]
- Each run records whether its unrealised entries reverse and on what date, taken from the entity setting [gap GD-B-017]
- There is one live run per entity and date. To redo it, its posted journals are first reversed and its drafts discarded; only then can a new run be made [gap GD-C-033]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| JNL-01 | Manual journal with reason, evidence, approval, templates, recurrence and auto-reversal | P0 |
| JNL-02 | Keyboard-first voucher entry mode covering the familiar voucher types | P0 |
| JNL-03 | Spreadsheet import with full validation before posting | P0 |
| JNL-04 | Schedule documents for prepaid, deferred, accrual and provision adjustments | P1 |
| JNL-05 | Bulk reverse-and-repost with difference preview | P1 |
| JNL-06 | Manual-journal risk flags and review list | P1 |
| JNL-07 | Human approval for any manual journal drafted by an agent | P0 |
