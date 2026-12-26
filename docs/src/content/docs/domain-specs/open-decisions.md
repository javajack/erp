---
title: "Open decisions from the gap analysis"
description: "Points where applying the gap analysis to the finance core needs a product owner's decision."
sidebar:
  order: 127
---

The two gap analyses were applied to the finance core pages on 26 December 2026. Every statement added or tightened there ends with its gap id, for example [gap GL-A-068], so it can be traced back to the row that proposed it and to the rules behind that row. Two reviewers then read all the edited pages for contradictions and fixed what they could settle from the rules and the kernel invariants.

The points below are the ones they could not settle. Each needs a decision by the product owner. Until then the pages carry the reviewers' provisional wording.

For the product owner. These were left by the two reviewers (core pages and workflow pages) and have not been decided. Page names are relative to the specification folder. Where both reviewers raised the same question, it appears once.

## 1. Calling an outside exchange rate provider while posting

- Gap ids: GD-A-030, GL-A-084, GD-C-008
- Pages: core/dimensions-and-books, core/posting-engine, platform/architecture
- Question: When the rate table and pegs give no rate, posting may call an external provider. This sits awkwardly with posting giving the same result every time and with calls to outside systems leaving through the outbox. Should the provider only load the rate table?
- Options and what each changes:
  - Keep the call during posting (the current text): a missing rate can be filled at once, but the same event may not give the same journal, and posting depends on the provider answering.
  - Provider only loads the rate table: the fourth lookup step and its timeout and cache move out of posting; with no table or peg rate, posting is refused and the user is asked for a rate.

## 2. What "several currencies per party" lifts

- Gap ids: GL-A-004, GL-C-004, GL-A-037
- Pages: core/dimensions-and-books, core/ledger-kernel, core/master-data
- Question: Today the setting lets a party be posted in more than one currency. In the source behaviour it relaxes only the first-invoice check and the party's ledger currency stays fixed. Keep the wider setting?
- Options and what each changes:
  - Keep the wider setting: balances, open items, statements and revaluation are kept per party and currency.
  - Narrow it: only the first-invoice check is relaxed; the exceptions in the kernel, master data and dimensions pages must be rewritten.

## 3. Payments when a document is reversed and reposted

- Gap ids: GL-A-016, GL-A-018
- Pages: core/open-items, core/documents, core/posting-engine
- Question: Reversing a journal undoes every settlement of its open items. A coding correction keeps the document number and figures: should its payments stay allocated?
- Options and what each changes:
  - Release them (what the reversal rule says now): after a correction, users must allocate the payments again.
  - Keep them allocated: the reversal rule needs an exception that moves the settlements to the new journal.

## 4. Reversals for a deactivated party

- Gap ids: GL-A-007, GD-C-022
- Pages: core/master-data
- Question: A deactivated customer or supplier is refused on every new journal, reversals included, so an old invoice cannot be cancelled. The rules to never block history point the other way. Should reversals be allowed?
- Options and what each changes:
  - Keep the refusal: the party must be reactivated before an old document can be cancelled.
  - Allow reversals: the party block table needs an exception; new business stays refused.

## 5. Merging lines from different document lines

- Gap ids: GL-C-023, GD-C-012
- Pages: core/posting-engine, core/posting-rule-catalogue
- Question: The merge key includes the source document line, so lines from different invoice lines never merge, though the catalogue rule assumes some do. Is that intended?
- Options and what each changes:
  - Keep it in the key: journals carry one line per document line, with simple drill-back.
  - Remove it: lines that match on everything else merge into fewer journal lines; the link from each document line to its journal line is still kept.

## 6. Editing top-level account groups

- Gap ids: GL-A-040, GL-A-047
- Pages: core/chart-of-accounts
- Question: A top-level group cannot be edited after it is created, but the chart also promises free renaming and passes group renames on to member charts. Which holds?
- Options and what each changes:
  - Keep the lock: free renaming (COA-05) and passed-on renames need an exception for top-level groups.
  - Allow renaming only: the lock then covers structure (parent, group status) and not the name.
  - Remove the lock: top-level groups follow the same tree rules as other accounts.

## 7. Who changes settings that affect money

- Gap ids: GL-A-106, GL-C-035, GD-A-035, GL-A-084
- Pages: core/configuration-model, core/dimensions-and-books, core/documents, core/open-items, workflows/purchases-and-payables, multi-entity/access-and-approvals and other pages
- Question: Pages name a "finance administrator", an "accountant with configuration rights" or a "user with accounting configuration permission", and access and approvals defines none of these as a standard role. The over-billing allowance and the maximum rate age each have two different changers. Which role changes what? Only the repost document types setting has been aligned (to the finance administrator).
- Options and what each changes:
  - One role for all money settings: every page names it, and it is added to the standard roles.
  - Different roles by setting: each role is defined in access and approvals, and each setting names exactly one.
  - Define it as a permission (change configuration) granted through any role: pages name the permission instead of a role.

## 8. Confirm the widened inventory account rule

- Gap ids: GL-A-103
- Pages: core/chart-of-accounts, core/posting-rule-catalogue, workflows/purchases-and-payables
- Question: The inventory rule was widened so that documents that receive or return stock, such as bills and supplier notes, count as stock events; manual journals are still refused. Is that the intended rule?
- Options and what each changes:
  - Confirm: no change; supplier bills can post to inventory accounts.
  - Narrow to stock feeds only: stock bills must post to a clearing account instead, which changes `J032`, `J036` and the purchase accounting rules.

## 9. Bill exchange rate against receipt exchange rate

- Gap ids: GD-C-015, GD-A-038
- Pages: workflows/purchases-and-payables, core/posting-rule-catalogue
- Question: Purchases refuses a same-currency bill whose rate differs from the receipt's, for stock valued at receipt. The `J034` table posts an exchange difference for "same price, different exchange rate" without limiting it to other receipts. The source behaviour shows both paths. Which applies?
- Options and what each changes:
  - Keep the refusal and limit the `J034` line to receipts not covered by it: a stock bill at another rate cannot be posted.
  - Drop the refusal: the bill posts at its own rate and `J034` records the exchange difference.

## 10. Who may post to a bank ledger

- Gap ids: none (older text); related GL-A-050, GD-B-018
- Pages: workflows/banking-and-cash, core/chart-of-accounts, workflows/journals-and-adjustments
- Question: Banking controls say only bank documents and reconciled lines post to a bank ledger. Supplier holds, account currency rules, statement matching, payroll and other events assume that manual journals and other postings can move it. Which is right? The same question applies to manual journals on employee and fixed-asset control accounts, which the new manual journal exception does not mention.
- Options and what each changes:
  - Keep the restriction: manual journals, payroll and other events must go through a bank document or clearing account.
  - Widen it: banking controls list the other allowed postings, including permitted manual journals.

## 11. Unit that succeeds or fails in bulk allocation

- Gap ids: GD-A-022, GL-C-055
- Pages: workflows/sales-and-receivables, core/posting-engine
- Question: A bulk allocation batch commits or rolls back as a whole, while the posting engine says each item in a many-item run commits on its own. Is the batch the unit for allocation?
- Options and what each changes:
  - Batch is the unit (current sales text): the posting engine rule needs an exception for allocation.
  - Each item is the unit: one failure no longer rolls back the rest of its batch; the sales rule changes.

## 12. Journal and value for loyalty points earned

- Gap ids: GD-A-051, GD-B-008
- Pages: workflows/sales-and-receivables, core/posting-rule-catalogue
- Question: Points must be a liability from the sale, but no page states the journal or the value posted when they are earned. How are they valued and posted?
- Options and what each changes:
  - Post a liability at each sale at a stated value per point: needs a catalogue event and a valuation rule.
  - Defer part of the sale revenue by the value of the points: needs a different catalogue event and an allocation rule.
  - Post the liability at period end from the points outstanding: the "from sale" wording must change.

## 13. Rounding up or down on invoice totals

- Gap ids: GL-B-010
- Pages: core/configuration-model, workflows/sales-and-receivables
- Question: The settings example offers `up` and `down` for invoice total rounding, while the rounding rules name only tie rules and sales fixes half away from zero. Does directional rounding stay?
- Options and what each changes:
  - Keep it: the rounding rules must say that the entity may choose `up` or `down` for invoice totals.
  - Remove it: the settings example loses `up` and `down`.

## 14. Confirm the manual journal balance rule (already applied)

- Gap ids: GD-C-017, GL-B-001
- Pages: workflows/journals-and-adjustments, core/posting-engine
- Question: A manual journal's difference within the round-off bound is now posted as an explicit round-off line and not refused. Is that right?
- Options and what each changes:
  - Confirm: no change.
  - Refuse any difference on manual journals: the journals page and the round-off bound for journals in the posting engine change.
