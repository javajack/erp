# Decisions review R1 (27 December 2026)

Lane: modules/module-contract.md, inventory.md, trade.md, point-of-sale.md (under docs/src/content/docs/). All four read in full, with flexibility-principle.md, modules/open-decisions.md and research/kb/synthesis/open-decisions.md. Other pages were only searched or read in part, to compare.

## Problems found and fixed

| # | File | Section | Class | Decision | What changed |
|---|---|---|---|---|---|
| 1 | module-contract.md | Back-dated stock movements, Acceptance | CROSS (with point-of-sale.md) | POS-5 | The lock checks did not allow for a synced offline bill on a locked date. Added that it posts on the first open date with a note, so it meets both checks. |
| 2 | trade.md | Events sent to the posting engine | CROSS | INV-7 | Inventory postings were stated with no periodic case. Added the periodic rule. |
| 3 | point-of-sale.md | Events sent to the posting engine | CROSS | INV-7 | Same as 2, for sales and returns. |
| 4 | inventory.md | Events sent to the posting engine | CROSS (with module contract and catalogue) | INV-7 | The periodic note did not say that the purchases account takes the place of inventory. Added. |
| 5 | trade.md | Adoption, over-fulfilment limits | CONTRADICTS | Any module setting with default stop (F2) | TRD-R-089 to 092 were adopted unchanged, so quantity allowances still refused. Now warn by default, stop available. |
| 6 | trade.md | Settings | CONTRADICTS | F2 | Allowances row had no level. Split: quantity allowances at warn; over-billing stays with the core billing ceiling, unchanged. |
| 7 | inventory.md | Settings | CONTRADICTS | F2 | Over-delivery and over-receipt row had no level. Now warn, stop available. |
| 8 | trade.md | Settings | CONTRADICTS | F2 | Price floor and discount cap had no level (source refuses). Now warn when on. |
| 9 | trade.md | Settings | CONTRADICTS | F2 | A second order for the same customer purchase order (source setting, default refusal) was missing. Added to the warn row. |
| 10 | trade.md | Events table | CONTRADICTS (omission) | TRD-4 | No event for commission accrual. Added J225. The catalogue states no reversal, so the row says a reversing entry. |
| 11 | trade.md | Events table, MOD-TRD-R-007 | INTERNAL, CROSS | CAT | "purchase price variance" changed to "purchase price difference", as in the decision list, J034 and the rest of the page. |
| 12 | trade.md | Design decision 7 | LEVEL WORDING | TRD-2 | "warns, requires approval or blocks" restated with the level names. |

No firm point was found weakened. The worked examples and posting tables touched by decisions balance.

Items 8 and 9 rest on the general "default was stop" decision, which names examples "among others". Check that reading.

## Not decided, still refuses

| # | File | Statement |
|---|---|---|
| 1 | trade.md | Delivery refused when the rule pack requires an invoice at or before the movement. This looks at odds with F7; no listed decision covers it. |
| 2 | module-contract.md, trade.md | Cancellation refused when a date involved is locked (core rule K5 also tests the original date). |
| 3 | module-contract.md | Movement dated before the stock lock date refused (MOD-CTR-R-006). |
| 4 | module-contract.md | Standard-cost item: movement before the latest cost effective point not accepted. |
| 5 | module-contract.md | Period cannot be locked while a revaluation is pending (MOD-CTR-R-011). |
| 6 | module-contract.md | Feed inbox and module refuse the stream that the other owns. |
| 7 | module-contract.md | Module enable and disable only at period boundaries and only when conditions hold. |
| 8 | inventory.md | Reconciliation and close task block a lock on any difference (MOD-INV-R-008). |
| 9 | trade.md | Core billing ceiling refuses over-billing without the permission; second billing of a quantity refused. |
| 10 | point-of-sale.md | Shift close refused until every bill has reached the platform (MOD-POS-R-003). |
| 11 | point-of-sale.md | Offline: no credit sales, no redemption of points, vouchers or limited coupons, no return of a bill the device does not hold. |
| 12 | point-of-sale.md | Duplicate device series or number refused; same idempotency key with other content refused. |
| 13 | point-of-sale.md | Short or over above a set amount needs a second person's approval; default threshold 0. |
| 14 | point-of-sale.md | Refund against an original bill never exceeds what was paid and not yet refunded. |
| 15 | point-of-sale.md | Unpaid part of a bill needs a named customer and the right to sell on credit. |

## Could not settle

- A synced offline bill from a cashier without the right to back-date, or for a standard-cost item before the latest cost point: the module contract's acceptance checks would refuse it, while POS-3 says an offline bill always syncs and posts. POS-3 speaks of negative stock only, and access rights are firm, so neither was changed.
- module-contract.md tags the refusal of cancellation on locked dates [decision MC-6]. MC-6 decides only that a later date is allowed; the refusal comes from the lock rules. Left as is.
- point-of-sale.md tags the original-bill refund rules [decision POS-6], although POS-6 decides the case without the original bill. Left as is.
- Outside this lane: core/posting-rule-catalogue.md, "Receipt accruals and bill matching", says "Purchase price variance" where J034 and J191 say "purchase price difference".
- Outside this lane: the domain specifications (trade cycles TRD-R-022, TRD-R-089 to 092) still describe the source refusals. The module pages now state the change.
