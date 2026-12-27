---
title: "Journals and adjustments"
description: "Manual journals, accruals, prepayments, provisions and other entries that do not start from a commercial document."
sidebar:
  order: 7
---

Most ledger lines should come from documents and feeds. Manual journals are the exception path and are treated as such: fewer are better, and each one is explained.

## Manual journal

| Feature | Detail |
|---|---|
| Lines | Any number of debit and credit lines naming accounts directly, with party, branch and dimensions as each account requires |
| Restrictions | Control and tax accounts cannot be touched unless the user holds a special permission, and then only with party or registration filled in. A line on a receivable or payable control account must also carry a bill reference, so that it creates or settles an open item and is a sub-ledger entry under [K6](/core/ledger-kernel/#invariants) [gap GD-B-018] |
| Reason and evidence | A reason code and narration are mandatory; attachments encouraged and required above an amount. Generated reference text is added as extra narration and never replaces what the user typed [gap GD-B-021] |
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
| Prepaid expense | Bill covers future periods | On bill: Dr prepaid; each period: Dr expense, Cr prepaid by schedule |
| Accrued income | Earned, not invoiced | Dr unbilled revenue, Cr revenue; reverses on invoice |
| Deferred income | Invoiced or received in advance | On invoice: Cr deferred revenue; each period: Dr deferred revenue, Cr revenue |
| Depreciation | Asset register | See [Fixed assets](/workflows/fixed-assets/) |
| Provision for doubtful debts | Ageing rule or specific identification | Dr provision expense, Cr provision |
| Employee benefit provisions | Payroll module, external payroll system or actuary | Dr employee cost, Cr provision for gratuity or leave |
| Bonus and incentives | Policy rate on wages or scheme | Dr employee cost, Cr bonus payable |
| Interest | Loan and deposit schedules | Dr or Cr interest accrued |
| Exchange revaluation | Open foreign-currency items and balances | Dr or Cr unrealised exchange difference |
| Inventory | Inventory module, stock feed or count | See [External sub-ledgers](/core/external-subledgers/#stock-valuation-movement) |
| Income-tax provision | Computation from statutory and tax layers | Dr tax expense, Cr provision for tax; advance tax and tax credits set off |
| Deferred tax | Timing differences between layers | Dr or Cr deferred tax |
| Prior-period items | Errors found after the year is locked | Posted in the current year to a prior-period account with disclosure |

Each scheduled adjustment is a **schedule** document: it has a basis, a start and end, a method, and produces dated journals that can be traced back to it.

## Reclassification and correction

| Need | Tool |
|---|---|
| Wrong account or dimension on a posted document, period open | Reverse-and-repost through the document with corrected coding |
| Same, period closed | Reclassification journal in the current period with a link to the original |
| Bulk recoding (for example, a category mapped to the wrong account for three months) | Bulk reverse-and-repost by filter, previewed as a difference report before applying |
| Splitting a balance across dimensions | Dimension reclassification journal |

## Controls on manual journals

- Listed in every period's review with author, approver and reason.
- Flags for round amounts, entries posted outside working hours, entries just under approval limits, and accounts rarely used.
- A manual journal that duplicates what a document type would do (for example, crediting a customer directly) is warned against, with the right document suggested.
- Agents may draft manual journals; posting one always needs a human approver.

## Detailed rules

### Amounts and balance

Each line's amount in its own currency is rounded to that currency's precision first, then converted and rounded again. The journal must balance in functional currency after this. A difference within the bound for [round-off and conversion residue](/core/posting-engine/#round-off-and-conversion-residue) is posted only as an explicit line; a larger one is refused, showing it, including on imports. A line with no amount, or a foreign-currency line with no rate, is refused [gap GD-C-017]

### Lines that refer to a document

A journal line that names an order, invoice or earlier journal is a settlement and obeys the same limits [gap GD-A-055]

| Reference | Rule |
|---|---|
| Advance | A customer advance is a credit and a supplier advance a debit [gap GD-A-055] |
| Sales or purchase order | A sales order takes no debit and a purchase order no credit. The order must be approved, not closed and not fully billed. Existing advances plus this journal must not exceed its total [gap GD-A-055] |
| Invoice or bill | It must be posted. The amount must not exceed its open balance, except for debit and credit notes [gap GD-A-055] |
| Earlier journal | Not itself. That journal must have an unmatched line on the same account with an amount on the opposite side. An asset account is credited and a liability account debited. System exchange-difference journals are exempt from the side tests [gap GD-A-055] |

Document holds apply too (see [holds](/workflows/purchases-and-payables/#holds-on-bills-and-suppliers)).

### One reversal per journal

A journal has at most one posted whole reversal, keeping its original rates (see [reversal](/core/ledger-kernel/#reversal)). A partial reversal of named lines, which only an operation on the source document may ask for, reverses each line only once. A draft reversal does not count. A reversal journal is not itself reversed; post a new journal instead [gap GD-A-058]

### Posting in the background

A large journal (more lines than a configurable default of 100) may be posted or cancelled in the background. The document then shows **posting pending** or **cancellation pending**, and the call returns a job handle. It is not posted until the journal is written. Settlement, reversal, cancellation and other dependent actions are refused until then. A repeated request adds no second job; a failure returns the document to its previous state with the error [gap GD-A-008]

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
