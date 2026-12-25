---
title: "Migration and onboarding"
description: "Getting a business from its current system to live books in a day, with proof that nothing was lost."
sidebar:
  order: 5
---

Switching cost is the incumbents' strongest defence. Onboarding is therefore a product, run by the Onboarding agent and verified by tie-outs a CA can sign.

## Paths in

| Starting point | Path |
|---|---|
| New business, no books | Guided setup from a template; first invoice in minutes |
| Paper, spreadsheets or a billing app | Opening balances from the last balance sheet or a guided questionnaire; parties and items from a spreadsheet; open bills listed |
| Tally | Export of masters and vouchers; mapping of groups and ledgers to the chart; voucher types to document types; cost centres to dimensions |
| Zoho Books, BUSY, Marg and others | API or file import with the same mapping screens |
| Mid-year switch | Opening trial balance at the cut-over date plus open items, or full history for the current year |
| A CA moving many clients | Bulk onboarding with a firm-level template and a progress board |

## Steps

~~~mermaid
flowchart LR
  A[Connect or upload] --> B[Detect structure]
  B --> C[Propose mapping<br/>accounts, parties, taxes, dimensions]
  C --> D[Human review of<br/>unmapped and ambiguous items]
  D --> E[Dry-run import]
  E --> F{Tie-outs pass?}
  F -->|no| D
  F -->|yes| G[Commit]
  G --> H[Parallel-run checks<br/>for the first period]
~~~

| Step | Detail |
|---|---|
| Detect | Entity type, registrations, financial year, chart structure, voucher types, tax ledgers, bill-wise details, cost centres |
| Map | The agent proposes account mappings to the template chart using names, groups and usage; suspense, miscellaneous and unmatched parents are never auto-mapped |
| Preserve | Original ids, names, voucher numbers and dates are kept as external references, searchable forever |
| Order | Masters first, then opening balances, then open items, then vouchers |
| Dry run | Everything is validated and posted in a scratch ledger; nothing touches the books |
| Commit | One job, resumable, idempotent |

## Tie-outs

Migration is accepted only when these agree between the source and the platform.

| Check | Rule |
|---|---|
| Trial balance | Every account's closing balance at the cut-over date |
| Party balances | Receivable and payable per party |
| Open items | Each unpaid bill with its amount and due date; total equals the control account |
| Tax ledgers | Balances per registration and tax component; reconciled to the portal's ledgers where available |
| Bank | Book balance per account and the list of unreconciled items |
| Fixed assets | Cost, accumulated depreciation and net value per asset or block |
| Counts | Masters and vouchers by type, with a rejection log for anything not imported |
| Year-to-date figures needed for thresholds | Turnover by registration; payments to each party subject to withholding |

A signed migration report lists each check, its result and any accepted difference with its reason.

## First-week experience

| Day | What happens |
|---|---|
| 0 | Books live with opening position; bank feed or statement import connected; invoice template with the business's branding; e-invoice and e-way bill credentials linked if applicable |
| 1 to 3 | Intake agent begins reading bills in shadow mode; Bank agent proposes matches; the review queue teaches rules |
| 4 to 7 | First supplier-filing reconciliation; compliance calendar populated; CA invited with practice access |
| End of first period | Parallel-run comparison against the old system's reports; autonomy raised where accuracy is proven |

## Progressive disclosure

A sole trader sees invoices, bills, bank, and "what do I owe the government". Branches, dimensions, approvals, consolidation and budgets stay out of sight until the business turns on the capability or the platform notices it is needed (a second registration, a second user, a turnover threshold approaching). The default single-book experience and simplicity are on the "do not break" list from user research.

## Leaving

Export is the mirror of import: the full dataset in an open format and in Tally-compatible files, at any time, without a support ticket.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| MIG-01 | Tally masters and vouchers import with mapping, dry run and tie-out report | P0 |
| MIG-02 | Spreadsheet import workbook with validation and rejection log | P0 |
| MIG-03 | Opening balance and open-item onboarding for mid-year switches | P0 |
| MIG-04 | Preservation of source ids and numbers as external references | P0 |
| MIG-05 | Import from Zoho Books by API and from BUSY and Marg by file | P1 |
| MIG-06 | Bulk onboarding for practices | P1 |
| MIG-07 | Progressive disclosure driven by capabilities and detected need | P0 |
