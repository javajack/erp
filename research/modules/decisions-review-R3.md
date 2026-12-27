# Decisions review R3: finance core pages (27 December 2026)

Reviewed: core/ledger-kernel, core/posting-engine, core/posting-rule-catalogue, core/chart-of-accounts, core/documents, core/open-items, core/dimensions-and-books (paths under docs/src/content/docs/).

## Problems found and fixed

| File | Section | Class | Decision | What changed |
|---|---|---|---|---|
| core/ledger-kernel.md | Detailed rules, opening line | CONTRADICTS | CORE-7 | "finance administrator" replaced by the permission change accounting configuration |
| core/ledger-kernel.md | Invariants, K6 | CROSS (chart-of-accounts) | CORE-10 | Added that payroll and other events may post to a bank ledger, matched in reconciliation |
| core/ledger-kernel.md | Dimension checks table | INTERNAL | CORE-15 | Removed the CORE-15 tag from "any other mandatory dimension is blank: refused"; CORE-15 does not decide that refusal (listed below) |
| core/posting-engine.md | Detailed rules, opening line | CONTRADICTS | CORE-7 | Permission in place of the role |
| core/posting-rule-catalogue.md | J001 | CONTRADICTS | TRD-7 | The gate required delivery; now an invoice before delivery recognises at invoice by default, J193 where the entity defers |
| core/posting-rule-catalogue.md | J148 | CONTRADICTS | MFG-4 | Normal capacity was the only basis; now workstation rates by default, normal capacity optional |
| core/posting-rule-catalogue.md | Rounding lines; Advance application; Receipt accruals; Deferral proration; Bank statement lines (5 places) | CONTRADICTS | CORE-7 | Permission in place of "finance administrator" or "finance setting" |
| core/posting-rule-catalogue.md | How rules are extended | CONTRADICTS | CORE-10 | Custom templates could not reach control accounts except through sub-ledgers; an event may now post to a bank ledger |
| core/chart-of-accounts.md | Charts shared across a group | CONTRADICTS | CORE-7 | Permission in place of "group finance head" |
| core/chart-of-accounts.md | Industry overlays, Manufacturing | CONTRADICTS | MFG-4 | Workstation rates by default, normal capacity optional |
| core/chart-of-accounts.md | Requirements, COA-03 | INTERNAL | CORE-10 | Added bank postings by payroll and other events, as in the control accounts row |
| core/documents.md | Cancelling; Correcting the coding; Recurring agreements (3 places) | CONTRADICTS | CORE-7 | Permission in place of "accountant" or "finance administrator" |
| core/documents.md | Returns, rates test | CONTRADICTS | F2 (module point: stop defaults become warn) | Negative rate was refused; now level warn, stop available |
| core/documents.md | Validation, zero quantity | CONTRADICTS | F2 (same point) | Zero-quantity line was refused; now level warn, stop available |
| core/dimensions-and-books.md | Currencies; Finding a rate; Pegs; One currency per party; Revaluation (5 places) | CONTRADICTS | CORE-7 | Permission in place of "accountant with configuration rights" |

Count: CONTRADICTS 22, INTERNAL 2, CROSS 1, LEVEL WORDING 0, FIRM POINT WEAKENED 0, ARITHMETIC 0. Total 25. core/open-items.md needed no change.

## Not decided, still refuses

Left unchanged. These are the most significant, not all of them.

1. core/documents.md, freeze levels: a registered or reported document cannot be cancelled.
2. core/documents.md, correcting the coding: refused if a filed return figure would differ.
3. core/documents.md, due date limit: a date before the posting or bill date, or past the terms limit, is refused.
4. core/documents.md, recurring agreements: a missing price refuses the line.
5. core/chart-of-accounts.md, required balance side: the posting is refused.
6. core/chart-of-accounts.md, account states: a deactivated account refuses all postings, engine balancing lines included; a frozen one with no override role refuses everyone.
7. core/dimensions-and-books.md, one currency per party: a second currency is refused unless the setting (off by default) is on.
8. core/dimensions-and-books.md, rates: a foreign-currency rate of exactly 1, or zero or negative, is refused.
9. core/ledger-kernel.md, dimension checks: other blank mandatory dimensions and values outside allow or deny lists are refused.
10. core/posting-engine.md, round-off: a difference above the bound is refused. The principle's firm point 1 also offers the unassigned postings account if the user chooses; the page does not.
11. core/posting-engine.md, tax role accounts (and core/posting-rule-catalogue.md, exchange gain or loss account currency): the posting is refused.
12. core/posting-rule-catalogue.md, advance application: refused in a closed or locked period.
13. core/posting-rule-catalogue.md and core/ledger-kernel.md, opening entries: refused after a year-end close, or with income lines at a year start.
14. core/open-items.md, effective date of a settlement: a date in a closed or locked period is refused.
15. core/open-items.md, write-off: the tolerance defaults to zero and anything above it needs approval.

## Could not settle

- The CORE further point on negative rates and zero-quantity lines is worded for "module settings". It was applied to core/documents.md because modules/trade.md states warn for the same checks and adopts the core return tests.
- [decision POS-6] is cited for the exchange remainder rule (catalogue J200 and Exchange remainder, and modules/point-of-sale.md). The POS-6 question is about refunds without the original bill and does not state the remainder rule. Left as is.
- core/chart-of-accounts.md rule 2 still refuses removing the sub-type of a control, tax, bank, fixed-asset or inventory account that has history. CORE-6 covers change of type, not sub-type.
- core/open-items.md still says "a user with accounting configuration permission". Left, since core/configuration-model.md states this means the CORE-7 permission.
- "group finance head" was read as a role naming a money-affecting setting (independent accounts). If that setting is meant as group governance only, revert that one change.
