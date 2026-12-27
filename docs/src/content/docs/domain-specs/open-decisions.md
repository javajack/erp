---
title: "Finance core decisions"
description: "The decisions left open when the gap analysis was applied to the finance core, decided under the flexibility principle."
sidebar:
  order: 127
---

The two gap analyses were applied to the finance core pages on 26 December 2026, and two reviewers left 14 points they could not settle. All were decided on 27 December 2026 under the [flexibility principle](/product/flexibility-principle/), together with one new point (15) that the principle itself raises. The last line of each decision names the rule of the principle it rests on.

Each decision can be changed later. A changed decision is a new entry here with its date, not an edit of the old one. Page names are relative to the specification folder.

## 1. Calling an outside exchange rate provider while posting

- Gap ids: GD-A-030, GL-A-084, GD-C-008
- Pages: core/dimensions-and-books, core/posting-engine, platform/architecture
- **Decision:** The provider only loads the rate table, so posting gives the same journal every time. A missing rate never stops a posting. A person is asked for a rate, and the rate they give is accepted and stored. An unattended posting (API, agent, batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception. The maximum rate age is a check at level warn.
- Rests on: F6

## 2. What "several currencies per party" lifts

- Gap ids: GL-A-004, GL-C-004, GL-A-037
- Pages: core/dimensions-and-books, core/ledger-kernel, core/master-data
- **Decision:** Keep the wider setting. A party may be posted in more than one currency; balances, open items, statements and revaluation are kept per party and currency.
- Rests on: F4

## 3. Payments when a document is reversed and reposted

- Gap ids: GL-A-016, GL-A-018
- Pages: core/open-items, core/documents, core/posting-engine
- **Decision:** A coding correction keeps its payments allocated: the settlements move to the new journal. A true cancellation still releases them.
- Rests on: F1

## 4. Reversals for a deactivated party

- Gap ids: GL-A-007, GD-C-022
- Pages: core/master-data
- **Decision:** Reversals, settlements, refunds and corrections of existing documents are always allowed for a deactivated party. A new document for such a party is a check at level "ask for a reason" by default; the entity may raise or lower it.
- Rests on: F1, F2

## 5. Merging lines from different document lines

- Gap ids: GL-C-023, GD-C-012
- Pages: core/posting-engine, core/posting-rule-catalogue
- **Decision:** Entity setting. Default: one journal line per document line, for simple drill-back. Option: merge lines that match on everything else; the link from each document line to its journal line is kept either way.
- Rests on: F4

## 6. Editing top-level account groups

- Gap ids: GL-A-040, GL-A-047
- Pages: core/chart-of-accounts
- **Decision:** Remove the lock. Top-level groups follow the same tree rules as other accounts and may be renamed and restructured. A change that moves accounts between statement classes shows its effect on the reports first and asks for a reason.
- Rests on: F1

## 7. Who changes settings that affect money

- Gap ids: GL-A-106, GL-C-035, GD-A-035, GL-A-084
- Pages: core/configuration-model, multi-entity/access-and-approvals and the pages that name a role
- **Decision:** It is a permission, "change accounting configuration", that any role can be given. Pages name the permission, not a role. The standard owner and finance administrator roles hold it by default.
- Rests on: F4

## 8. The widened inventory account rule

- Gap ids: GL-A-103
- Pages: core/chart-of-accounts, core/posting-rule-catalogue, workflows/purchases-and-payables
- **Decision:** Confirmed: documents that receive or return stock may post to inventory accounts. A manual journal to an inventory account is also allowed, with a warning and a reason. Its amount is shown as a "manual inventory adjustment" line on the stock-to-ledger reconciliation, so that the reconciliation still ties.
- Rests on: F1

## 9. Bill exchange rate against receipt exchange rate

- Gap ids: GD-C-015, GD-A-038
- Pages: workflows/purchases-and-payables, core/posting-rule-catalogue
- **Decision:** Drop the refusal. The bill posts at its own rate and `J034` records the exchange difference.
- Rests on: F1

## 10. Who may post to a bank ledger

- Gap ids: GL-A-050, GD-B-018
- Pages: workflows/banking-and-cash, core/chart-of-accounts, workflows/journals-and-adjustments
- **Decision:** Widen it. Manual journals, payroll and other events may post to a bank ledger; they appear as book entries to be matched in reconciliation. The same holds for employee and fixed-asset control accounts: a manual journal is allowed, and a line without its party or asset is shown as an unallocated item on the control account reconciliation until someone assigns it.
- Rests on: F1

## 11. Unit that succeeds or fails in bulk allocation

- Gap ids: GD-A-022, GL-C-055
- Pages: workflows/sales-and-receivables, core/posting-engine
- **Decision:** Each item is the unit by default, so one failure does not hold back the rest. The caller may ask for all-or-nothing for a batch.
- Rests on: F4

## 12. Journal and value for loyalty points earned

- Gap ids: GD-A-051, GD-B-008
- Pages: workflows/sales-and-receivables, core/posting-rule-catalogue
- **Decision:** A liability is posted at each sale at the entity's stated value per point: debit the loyalty deferral role, credit loyalty liability. The entity maps the deferral role to a contra-revenue account (default) or to an expense account. A period-end adjustment for points expected to lapse is optional.
- Rests on: F4

## 13. Rounding up or down on invoice totals

- Gap ids: GL-B-010
- Pages: core/configuration-model, workflows/sales-and-receivables
- **Decision:** Keep it. An entity may choose nearest, up or down for invoice totals.
- Rests on: F4

## 14. The manual journal balance rule

- Gap ids: GD-C-017, GL-B-001
- Pages: workflows/journals-and-adjustments, core/posting-engine
- **Decision:** Confirmed. A difference within the round-off bound is posted as an explicit round-off line.
- Rests on: F1

## 15. An account role with no account mapped

- Gap ids: MFG-R-108 and rule F6
- Pages: core/posting-engine, core/chart-of-accounts, workflows/period-close
- **Decision:** New. Every chart has an "unassigned postings" account. When a posting rule cannot resolve an account, the line posts there and an exception is raised; the event is not refused. The earlier "no suspense plug" rule changes: a balance on this account or on the opening-balance difference account is a warning at period close, with a reason, not a refusal.
- Rests on: F6

## Recurring billing while earlier invoices are unpaid

- Gap id: GP-A-016
- Pages: core/documents, workflows/sales-and-receivables
- **Decision:** Each agreement states whether billing continues, pauses or stops while earlier documents are overdue. The default is to continue, with a warning on the agreement. A paused period is recorded as skipped, with the reason.
- Rests on: F1, F4

## Further points decided while applying

Applying the decisions to the pages raised points the list above did not settle. They were decided the same day on the same principle.

| Point | Decision | Rests on |
|---|---|---|
| An unattended posting for a currency pair that has never had a rate | The document is accepted and kept as "awaiting rate", an exception is raised, and it posts by itself when a rate is entered. Zero or 1 is never assumed. | F6 |
| A group translation run with no rate for the period | It uses the latest earlier rate, marks the result provisional and raises an exception. If the currency has never had a rate, the run completes for the other entities; that entity is left out, marked "awaiting rate", with an exception. | F6 |
| A receivable or payable line that lands on the unassigned postings account | It has no open item. Reassigning it is a correction journal, which creates the open item with the original document date and due date. | F6 |
| A missing cost centre where the entity requires one | The line takes the entity's default cost centre and an exception is raised. If there is no default either, the line posts without a cost centre and the exception still asks for one. | F6 |
| A document whose receivable or payable line is on the unassigned postings account | Its settlement status shows "Unassigned", never "Paid", until the line is reassigned. | F6 |
| A manual journal to a control account | Receivable, payable and tax accounts keep their conditions (special permission, party, bill reference). On every other control account it is allowed with a warning and a reason, and an untagged amount is an unallocated item on that account's reconciliation. | F1 |
| Exchange differences when a document is amended | Reversed only for payments that are released; for payments that stay allocated they stay. | F1 |
| Payments when a document is amended | An amendment that keeps the party keeps its payments allocated up to the new amount; any excess becomes an unallocated advance. | F1 |
| The level of the period-close check on unassigned postings and the opening difference | "Ask for a reason" by default. | F2 |
| Changing the type of an account that has history | Allowed, with the effect on the reports shown first and a reason. Posted journals are not changed. | F1 |
| The adjustment for loyalty points expected to lapse | Debit loyalty liability, credit the loyalty deferral role. | F4 |
| Price and exchange rate both differ between receipt and bill | The price difference is worked out first at the receipt rate; what remains is the exchange difference. | F1 |
| Rounding of a credit note | A credit note for a whole invoice reverses the invoice's rounded total exactly; a partial credit note rounds by the entity's rule. | F4 |
| The overdue-amount limit on new sales | A check at level warn by default. | F2 |
| Number series for orders and other internal documents | An ordinary series that may have gaps; an entity may choose gapless. Legal documents keep the series the pack requires. | F4 |

## Design decisions on source defects

The domain specifications carried twelve statements labelled "Design decision", where the specification differs from the source code. Each was either confirmed, because it corrects a figure, or changed to a warning, because it only stopped a user.

| Requirement | Outcome | What was decided |
|---|---|---|
| GSTR-R-605 | Confirmed | The export action checks a real export right. This is an access right. |
| GSTR-R-623 | Confirmed | Total rows are marked in a way that does not depend on the display language. |
| GSTR-R-627 | Confirmed | Permission is checked before a forced registration lookup. This is an access right. |
| GSTR-R-635 | Confirmed | Rescaled reverse-charge rows keep their sign. |
| GSTR-R-637 | Confirmed | C-Form invoice values come from the invoice on the server, not from the caller. |
| MFG-R-028 | Changed to a warning | Generating demand on a forecast that is not a draft warns; on a posted forecast the new rows go into an amended version. |
| MFG-R-056 | Confirmed, and loosened | A stopped order stays stopped until re-opened. A closed order may be re-opened with a reason. |
| MFG-R-065 | Changed to a warning | A consumption entry made while the setting is off is allowed with a warning. |
| MFG-R-068 | Confirmed | The server checks quantity against its own pending figure. |
| MFG-R-071 | Changed to a check | A manual time log that fails the timer's checks is allowed with a reason. |
| MFG-R-098 | Changed to a warning | A received percentage of 100 or more warns. |
| MFG-R-108 | Changed, no refusal | A line with no account posts to the unassigned postings account with an exception. |

## Older refusals revised

After the decisions were applied, four independent reviews read the pages in full and listed the most significant statements that still refused or blocked something and that no decision covered. Each was decided the same day on the same principle. This table covers the finance core, workflow and onboarding pages. "Kept" means the refusal stays, with the reason: it protects one of the things that stay firm.

| Tag | What was refused | Decision | Rests on |
|---|---|---|---|
| SWEEP-R3-1 | A registered or reported document cannot be cancelled; a coding correction is refused if a filed return figure would differ | Allowed in the books at level "ask for a reason", with the consequence shown: the books will differ from what was reported, and the difference is listed for the next return or an amended one. The outside registration itself changes only if the government system accepts it. | F7 |
| SWEEP-R3-2 | A due date before the posting or bill date, or past the terms limit | Check at level warn. | F2 |
| SWEEP-R3-3 | A recurring agreement line with no price | The run goes on for the other lines and agreements. That invoice is kept as a draft and an exception asks for the price. | F6 |
| SWEEP-R3-4 | A posting against the account's required balance side | Check at level warn. | F2 |
| SWEEP-R3-5 | A deactivated account refuses all postings; a frozen account with no override role refuses everyone | Reversals, corrections and the engine's own balancing lines always post. A new posting to a deactivated account is at level "ask for a reason". A frozen account can always be overridden by a holder of the "change accounting configuration" permission, so it is never locked for everyone. | F1 |
| SWEEP-R3-6 | A second currency for a party is refused unless a setting is on | Allowed with a warning by default; the entity may set stop. | F2 |
| SWEEP-R3-7 | A foreign-currency rate of exactly 1 | Check at level warn. A zero or negative rate is KEPT as refused, because no amount can be worked out from it. | F2; firm: figures |
| SWEEP-R3-8 | A blank mandatory dimension, or a value outside an allow or deny list | A blank mandatory dimension takes the entity's default value, else is left blank, with an exception. A value outside the list is a check at level warn. | F6, F2 |
| SWEEP-R3-9 | A journal difference above the round-off bound | The user may choose to place it on a line to the unassigned postings account, with a reason; an API caller may ask for the same. The journal still balances. Without that choice the journal is returned for correction. | firm point 1 |
| SWEEP-R3-10 | A tax role account, or an exchange gain or loss account, missing or in the wrong currency | The line posts to the unassigned postings account with an exception. | F6 |
| SWEEP-R3-11 | Advance application, a settlement effective date, or an opening entry dated in a closed or locked period or after a year-end close | Never refused. An actor with the right to post there posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note. | F1 |
| SWEEP-R3-12 | An opening entry with income lines at a year start | Check at level warn. | F2 |
| SWEEP-R3-13 | Write-off tolerance defaults to zero and anything above needs approval | Default level "ask for a reason". Approval is an option the entity may set. | F2 |
| SWEEP-R4-1 | A duplicate supplier bill is blocked | Check at level "ask for a reason". | F2 |
| SWEEP-R4-2 | Billing above the ceiling (default allowance zero); a bill naming a closed receipt or dated before its order | Checks at level warn. | F2 |
| SWEEP-R4-3 | A credit note above the returnable quantity; a refund above the unrefunded credit | Checks at level "ask for a reason". | F2 |
| SWEEP-R4-4 | Loyalty redemption beyond the available points, including back-dated | Check at level warn. The balance may go negative and then shows on the exception list. | F1 |
| SWEEP-R4-5 | Pausing or stopping recurring billing may not delay an invoice past the statutory date | Check at level warn, with the statutory consequence shown. | F7 |
| SWEEP-R4-6 | A payment-term template with no rows or duplicate rows | No rows means due on the document date. Duplicate rows are a warning. The right to give a later due date stays a permission. | F6 |
| SWEEP-R4-7 | A journal line referring to an order or invoice above its total or open balance | Check at level warn; the excess becomes an unallocated advance. | F1 |
| SWEEP-R4-8 | A manual journal line with no amount | The line is dropped and the user is informed. The reason code and narration stay: they are the recorded reason. | F1 |
| SWEEP-R4-9 | Year-end close refused until the stock agreement checks pass; period close refused while a recognition journal is unposted | Checks at level "ask for a reason". | F2 |
| SWEEP-R4-10 | A recognition run posts nothing if a fiscal period is missing | The run posts for the periods that exist and raises an exception for the missing one. | F6 |
| SWEEP-R4-11 | Receiving more than was paid in a same-currency transfer; a missing instrument reference | Checks at level warn. The difference on a transfer goes to bank charges or, if the user does not say, to the unassigned postings account. | F2, F6 |
| SWEEP-R4-12 | A net-negative receipt or payment | The user is offered the opposite document; if they go on, it is a check at level "ask for a reason". | F1 |
| SWEEP-R4-13 | A frozen party with no override role named | A holder of the "change accounting configuration" permission can always override, so a party is never locked for everyone. | F1 |
| SWEEP-R4-14 | A purchase return or bill cancellation while linked assets exist | Allowed at level "ask for a reason". The linked assets show on the exception list for disposal or adjustment. | F1 |
| SWEEP-R4-15 | Migration commit needs the trial balance, control accounts, open bills and stock to agree exactly; a Tally file with no bill lines is rejected | The commit is at level "ask for a reason"; differences post to the opening-balance difference account with an exception. A file with no bill lines is loaded as on-account balances, with an exception. | F6 |
