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
| Restrictions | Control and tax accounts cannot be touched unless the user holds a special permission, and then only with party or registration filled in |
| Reason and evidence | A reason code and narration are mandatory; attachments encouraged and required above an amount |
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
| Employee benefit provisions | Payroll system or actuary | Dr employee cost, Cr provision for gratuity or leave |
| Bonus and incentives | Policy rate on wages or scheme | Dr employee cost, Cr bonus payable |
| Interest | Loan and deposit schedules | Dr or Cr interest accrued |
| Exchange revaluation | Open foreign-currency items and balances | Dr or Cr unrealised exchange difference |
| Inventory | Stock feed or count | See [External sub-ledgers](/core/external-subledgers/#stock-valuation-movement) |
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
