# Decisions review R2

Review date: 27 December 2026. Reviewer: independent of the editors. Files reviewed: modules/manufacturing.md, modules/payroll-and-hr.md, modules/assets-and-projects.md, core/external-subledgers.md, core/tax-engine.md, start/scope-and-non-goals.md (under docs/src/content/docs/), and research/kb/synthesis/manufacturing.md and gst-returns-8.md.

## Problems found and fixed

| File | Section | Class | Decision | What changed |
|---|---|---|---|---|
| research/kb/synthesis/manufacturing.md | MFG-R-074 | CONTRADICTS | Any module setting whose default was stop (names a missing or rejected inspection) [F2] | A missing or not accepted inspection is no longer in the refusal list. New bullet: warn by default, stop is the entity's choice, override recorded. |
| research/kb/synthesis/manufacturing.md | MFG-R-077 and Settings | CONTRADICTS | Same [F2]. Judgment call, see below | Transfer or request above the requirement with "Excess job card transfer" off is now a warning by default. Net transfer below zero is unchanged. |
| modules/payroll-and-hr.md | Control accounts, close checklist task | INTERNAL | CORE-10 | The task demanded a zero difference although the page allows manual journals shown as unallocated items. Those are now shown on their own lines. |
| modules/assets-and-projects.md | Control accounts, close checklist task | INTERNAL | CORE-10 | Same fix. |
| core/tax-engine.md | Salary tax withholding | CROSS (payroll page) | PAY-2 | Override followed the general rule ("with a reason", tagged PAY-4). Now: a person may always enter or override the amount, with a note, including where no verified pack exists. |
| core/tax-engine.md | Tax-inclusive back-calculation | CONTRADICTS | CORE-7 | The tolerance was changed by "a finance administrator". Now names the permission. |
| core/tax-engine.md | Rounding level | CONTRADICTS | CORE-7 | Same fix for the rounding-level setting. |

By class: CONTRADICTS 4, INTERNAL 2, CROSS 1, LEVEL WORDING 0, FIRM POINT WEAKENED 0, ARITHMETIC 0. The posting examples on the three module pages balance.

No change: modules/manufacturing.md, core/external-subledgers.md, start/scope-and-non-goals.md, research/kb/synthesis/gst-returns-8.md. All checks pass on all eight files.

## Not decided, still refuses

Not changed. File names are short forms: "mfg synthesis" is research/kb/synthesis/manufacturing.md.

1. mfg synthesis, MFG-R-006: saving a BOM refuses zero quantity, inactive sub BOM, disabled item.
2. mfg synthesis, MFG-R-033: plan posting refuses quantity above the sales order ceiling.
3. mfg synthesis, MFG-R-043: work order above the plan row limit refused, except on re-opening.
4. mfg synthesis, MFG-R-061, R-062, R-075: requests, transfers and output above allowances refused.
5. mfg synthesis, MFG-R-064: consumption above the reserved quantity refused.
6. mfg synthesis, MFG-R-071: timer start and pause refusals (material, paused, capacity).
7. mfg synthesis, MFG-R-073: card processing more than earlier operations allow refused.
8. mfg synthesis, MFG-R-095: order above the blanket order allowance refused.
9. mfg synthesis, MFG-R-105 and R-109: missing secondary item rate refuses; a failed service receipt stops the subcontracting receipt.
10. core/tax-engine.md, Selecting rates and rules: a line with no matching rate is refused. This is the most significant one against F6.
11. core/tax-engine.md, Back-calculation: a residue above the tolerance is refused.
12. core/tax-engine.md, Discounts: discount above the grand total, or with no basis, refused.
13. core/external-subledgers.md, Detailed rules: a second summary for one source session is refused.
14. core/external-subledgers.md, Detailed rules: stock-to-ledger check "gates the year-end close" (workflows/period-close.md says the close is refused).
15. The three module pages, Enable and Disable rows: disabling needs no open documents and zero or handed-over balances.

## Could not settle

- **Published domain pages look stale.** docs/src/content/docs/domain-specs/manufacturing.md and gst-returns-8.md carry no decision tags, while the research synthesis files carry 33 and 6. The published manufacturing page still refuses posting a paused card. These pages are outside this review's file list.
- **Inspection default elsewhere.** The inventory synthesis files (inventory-core-8, inventory-documents-2 and -4) still give "Stop (default)" for the inspection actions. They are outside this review's file list.
- **Plan row limit.** "Going over a production plan row's limit is a warning" sits in the re-opening row of the further decisions. The pages apply it to re-opening only. If it is meant generally, MFG-R-043 and its worked example 3 must change.
- **Reach of "default was stop".** It was applied to the excess job card transfer switch. It was not applied to percentage ceilings (over-production, over-delivery) or the "deliver over-produced quantity" switch. The owner may want either line drawn differently.
- **Edits to submitted journals.** gst-returns-8, GSTR-R-625 "Fill missing registrations", describes setting a registration on submitted journals and ledger rows. No decision covers it, and it sits badly with the firm point that posted history is not edited.
- **Periodic accounting with manufacturing.** modules/manufacturing.md does not say whether an entity on periodic stock accounting posts to the work in progress and job worker accounts, which decision INV-7 would affect if they count as inventory accounts.
