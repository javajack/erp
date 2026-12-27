# Decisions review R4 (27 December 2026)

Paths are under `docs/src/content/docs/`. All 11 pages and the 3 decision pages were read in full. All 11 pages pass `research/_tools/check_page.py` after the edits.

## Problems found and fixed

| File | Section | Class | Decision | What changed |
|---|---|---|---|---|
| workflows/sales-and-receivables.md | Detailed rules, lead sentence | CONTRADICTS | CORE-7 | "Accountant with configuration rights" replaced by the permission change accounting configuration |
| workflows/sales-and-receivables.md | Customer statements | CONTRADICTS | CORE-2 | "The party's currency" (one only) is now one of the currencies the party is posted in |
| workflows/sales-and-receivables.md | Refunds | CONTRADICTS | POS-6 | Added that a counter return without the original bill has no original receipt and is still allowed, with a reason |
| workflows/purchases-and-payables.md | Validations | LEVEL WORDING | F2 | "Warning or block" is now "Warn or stop" |
| workflows/purchases-and-payables.md | Detailed rules, lead sentence | CONTRADICTS | CORE-7 | Names the permission |
| workflows/period-close.md | Locks, back-dated documents | CONTRADICTS | POS-5, MC-3 | The default of holding every late item now excepts late counter bills (first open date) and revaluation (first open period) |
| workflows/period-close.md | Locks and Detailed rules lead sentence | CONTRADICTS | CORE-7 | Both sentences name the permission |
| workflows/banking-and-cash.md | Cash table | LEVEL WORDING | F2 | "Blocked or warned" is now "Warn or stop" |
| workflows/banking-and-cash.md | Detailed rules, lead sentence | CONTRADICTS | CORE-7 | Names the permission |
| workflows/banking-and-cash.md | Receipts, payments and transfers | CROSS | CORE-1 | Added the "awaiting rate" case for a pair that never had a rate, as on the sales and journals pages |
| workflows/fixed-assets.md | Controls | CROSS | CORE-10 | Added the warning, reason and default level to the manual journal statement, as on the journals page |
| workflows/fixed-assets.md | Detailed rules, lead sentence | CONTRADICTS | CORE-7 | Names the permission |
| core/master-data.md | Data quality rules | INTERNAL | CORE-4 | A deactivated party leaves the default pick lists but can still be chosen; "hides it from new documents" read as a refusal |
| core/configuration-model.md | Settings that affect money | CONTRADICTS | F2 (overdue-amount limit) | "A new sales invoice is refused" is now a check at level warn; setting renamed from "Refuse sales on overdue balance" |
| multi-entity/access-and-approvals.md | Segregation of duties and ACC-05 | LEVEL WORDING | F2 | "block" is now "stop" |
| platform/migration-and-onboarding.md | Cut-over sequence, step 6 | INTERNAL | INV-1 | "All pass" now allows the negative stock check to be overridden with a record |

No firm point was found weakened and no arithmetic error was found. No change was needed in workflows/journals-and-adjustments.md or platform/architecture.md.

## Not decided, still refuses

| File | Statement |
|---|---|
| workflows/purchases-and-payables.md | A duplicate supplier bill is blocked (also core/configuration-model) |
| workflows/purchases-and-payables.md | Billing above the ceiling is refused at posting; default allowance zero |
| workflows/purchases-and-payables.md | A bill naming a closed receipt, or dated before its order, is refused |
| workflows/sales-and-receivables.md | A credit note above the returnable quantity, or a refund above the unrefunded credit, is refused |
| workflows/sales-and-receivables.md | Loyalty redemption beyond available points, including back-dated, is refused |
| workflows/sales-and-receivables.md, core/documents.md | Pause or stop of recurring billing may not delay an invoice past the statutory date (compare F7) |
| workflows/sales-and-receivables.md, core/master-data.md | Payment-term templates with no rows or duplicate rows are refused; a later due date needs the credit controller |
| workflows/journals-and-adjustments.md | A journal line referring to an order or invoice may not exceed its total or open balance |
| workflows/journals-and-adjustments.md | Reason code and narration are mandatory; a line with no amount is refused |
| workflows/period-close.md | Year-end close is refused until the stock agreement checks pass |
| workflows/period-close.md | Period close is refused while a recognition journal is unposted; a run posts nothing if a fiscal period is missing (compare F6) |
| workflows/banking-and-cash.md | Receiving more than was paid in a same-currency transfer, a net-negative receipt or payment, and a missing instrument reference are refused |
| core/master-data.md | A frozen party is refused; with no role named nobody can override |
| workflows/fixed-assets.md | A purchase return or bill cancellation is refused while linked assets stand in the way |
| platform/migration-and-onboarding.md | Commit needs trial balance, control accounts, open bills and stock to agree to the paisa; a Tally file lacking bill lines is rejected |

## Could not settle

- CORE-7 says pages name the permission, not a role. Pages outside this lane still name "finance administrator", "accountant with configuration rights" or "user with accounting configuration permission": core/documents, core/ledger-kernel, core/posting-engine, core/posting-rule-catalogue, core/organisation-model, core/tax-engine, core/open-items, core/dimensions-and-books, adaptability/rule-packs, multi-entity/inter-branch-and-inter-company and workflows/budgets-and-forecasts. The access and configuration pages say how to read these.
- workflows/period-close.md still gives "finance administrator" by default the right to reverse a recognition run, and a task to confirm a new fiscal year. These are actions, not settings, so they were left.
- The further point "any module setting whose default was stop becomes warn" may or may not reach the billing ceiling. modules/trade design decision 8 keeps over-billing refused, under the core ceiling. The product owner should say.
- The flexibility principle says an unplaced journal difference may go to the unassigned postings account if the user chooses. workflows/journals-and-adjustments and core/posting-engine refuse a difference above the round-off bound and offer no such choice. CORE-14 covers only the difference within the bound.
- workflows/period-close.md: holding back-dated documents after a soft close is still the default for documents other than the two cases now excepted. No listed decision covers it.
- core/configuration-model.md lets "a named role" exceed the over-billing allowance; workflows/purchases-and-payables calls it a permission. No listed decision covers the difference.
