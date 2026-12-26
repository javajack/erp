# Gap review: workflows, multi-entity, core and platform pages (2026-12-26)

## Method

- Read all 15 pages in the set and the 11 reference pages in full.
- Checked the 89 gap ids marked on the 15 pages against their rows in `research/kb/synthesis/finance-gap-ledger.md` and `finance-gap-documents.md`. Opened selected rule records where a point was disputed.
- Scripted checks on the 15 pages: front matter, fences, table cell counts, internal links and anchors (no faults), and that no gap marker was lost (none). A word search looked for source-system vocabulary.
- No site build was run.

## Changes by page

### workflows/sales-and-receivables.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GD-B-002 (with GD-C-013) | Contradiction | "The check covers every invoice" against "except a return or opening invoice"; limit levels omitted the entity fallback | Table row now names both exceptions and the entity fallback |
| GD-A-009 | Vocabulary | "submitted order" is source-system usage; "Submitted" here means awaiting approval | "approved order", as on the budgets page |
| GD-A-050 | Readability | "refused for any other customer" did not say other than whom | States that the coupon is issued to one customer |
| GD-A-051 (with GD-B-008) | Contradiction | "redemption account" could be read as an expense, against "liability until redemption" | Names the liability account, or an expense account only under the documented policy choice |
| GD-A-046 | Readability | "as stated under additional charges" had no target | Linked to the invoice rules section |

### workflows/purchases-and-payables.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| none | Placement | Cross-reference on charges and debit notes sat under "Reserving amounts in payment batches" | Given its own heading, "Charges and debit notes" |

### workflows/journals-and-adjustments.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GD-C-017 (with GL-B-001) | Contradiction | "Any difference is refused" against the posting engine, which posts a round-off line within a bound for journals | Within the bound: explicit line; larger: refused. Links to the posting-engine rule |
| GD-A-055 | Vocabulary | "submitted" order | "approved" |

### workflows/period-close.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GL-A-026 | Contradiction | Lock table said finance roles can still post in a soft close; the detailed rule allows only a role the soft close names | Table row follows the detailed rule |

### core/configuration-model.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GL-B-010 (with GD-B-022, GD-C-001) | Contradiction | Allowed half to even on any setting; the sales rounding table fixes half away from zero per amount class | Half to even only where a rule pack names it for a statutory amount |
| GL-B-011 (with GD-C-002) | Contradiction | Fixed total rounding unit and a half-to-even setting, against the entity-set rounding unit and fixed tie rule | Entity-set unit, with the old unit as default; setting override removed |
| GL-A-106 (with GL-C-035, GD-A-035) | Contradiction | Over-billing row covered only order amounts, with no item value | Amount or quantity, order or receipt, item value first |
| GL-A-106 (with GD-A-010) | Contradiction | Overdue refusal tied to the credit limit; the rule is a separate overdue-amount limit (also E-ACC-SINV-683) | Row points to the separate limit |
| GL-A-106 (with GD-B-001) | Contradiction | Bill number unique "per supplier and year" against "per legal entity and supplier registration, year of bill date" | Aligned with the purchases page |

### multi-entity/inter-branch-and-inter-company.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GL-A-010, GL-A-051 | Duplication | Same requirement in two adjacent paragraphs | Merged into one, both markers kept |

### platform/architecture.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| GD-C-030 (with GD-A-023) | Contradiction | Late money listed cancelled and paid requests, not expired ones | "cancelled, expired or already paid" |

### adaptability/rule-packs.md

| Gap id | Kind | What was wrong | What was done |
|---|---|---|---|
| none (older text) | Invariant | A statutory turnover threshold written as a number | Replaced by the named parameter `in.gst.einvoice_threshold`; claim ids kept |

### Pages with no change

| Page | Checked |
|---|---|
| workflows/banking-and-cash.md | Import, matching, clearance, statement formula, transfer refusals against open items and the kernel. See decision 3 |
| workflows/budgets-and-forecasts.md | Limits and commitments against the control modes and posting-engine budget check |
| workflows/fixed-assets.md | Bill-to-asset rules against document cancellation |
| workflows/loans-and-capital.md | Discounting currency rule; share-register scope |
| multi-entity/access-and-approvals.md | Freeze override against account states and period locks |
| core/organisation-model.md | Fiscal-year rules against balance queries and period close |
| core/external-subledgers.md | Stock gate and session rule against period close and the feed rules |

## Decisions needed from a person

1. **Who changes money settings.** Pages say "finance administrator", "accountant with configuration rights" or "user with accounting configuration permission". None is a standard role in access-and-approvals. The over-billing allowance (configuration-model against purchases) and the maximum rate age (configuration-model against dimensions-and-books) are each given two different changers.
2. **Bill rate against receipt rate (GD-C-015, GD-A-038).** Purchases refuses a same-currency bill whose rate differs from the receipt's, for stock valued at receipt. The catalogue's J034 table posts an exchange difference for "same price, different exchange rate" without limiting it to other receipts. The source records (E-ACC-PINV-JE-199, 246) show both paths.
3. **Who may post to a bank ledger.** Banking, Controls (older text) says only bank documents and reconciled lines. Supplier holds, account currency rules and statement-line matching assume manual journals can move a bank account.
4. **Bulk allocation atomicity (GD-A-022, GL-C-055).** A batch commits or rolls back as a whole; the posting engine says each item in a many-item run commits on its own. Confirm that the batch is the unit for allocation.
5. **Loyalty earning (GD-A-051, GD-B-008).** Points must be a liability from the sale, but no page states the journal or the value posted when they are earned.
6. **Settings-registry example.** The YAML in configuration-model offers `up` and `down` for invoice total rounding, while GL-B-010 speaks only of the two tie rules and the sales page fixes half away from zero. Say whether directional rounding stays.

## Wrong on pages that could not be edited

| Page | Problem |
|---|---|
| core/posting-engine.md, Exchange rates (GL-A-012) | Says external feeds only load the rate table and are never called during posting. Dimensions-and-books (GD-A-030) calls an external provider during lookup, with a timeout. Posting-engine also omits pegs |
| core/posting-engine.md, Exchange rates (GL-A-012) | "By default there is no limit" on rate age; dimensions-and-books (GL-A-084) and the settings registry say 7 days |
| core/dimensions-and-books.md, Period-end revaluation (GL-A-080) | A leftover functional amount with zero foreign balance is offset against the unrealised account. GD-A-032 (journals page) makes it realised, to the realised account, never auto-reversed. The gap row supports the journals page |
| core/chart-of-accounts.md, Inventory accounts (GL-A-103) | Perpetual inventory accounts "accept lines only from stock events", opening import and reversals. J032, J034 and purchases GD-A-040 post supplier bills to inventory. The gap row concerns manual journals only |
| core/master-data.md, Supplier holds (GL-A-050) | Does not say a payment hold needs a reason (purchases, GD-A-003); incomplete rather than contradictory |
| core/tax-engine.md | Heading and text say "company-currency"; the specification term is functional currency. The sales page links to that heading's anchor, so change both together |
| core/tax-engine.md; core/posting-rule-catalogue.md (J047) | Older text writes a rupee limit (trace example) and a "180-day" period as numbers, not rule-pack parameters |

Choice to confirm, already applied: the journals balance rule follows GL-B-001, so a manual journal's difference within the bound is rounded off and not refused.
