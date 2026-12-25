---
title: "Ledger kernel"
description: "The append-only double-entry ledger at the centre of the platform: data shape, invariants, time model and scaling."
sidebar:
  order: 3
---

The kernel is deliberately small. It stores balanced journals, refuses anything that breaks the rules below, and never changes what it has stored. Everything else in the platform is a producer of journals or a view over them.

## Shape

~~~mermaid
erDiagram
  JOURNAL ||--|{ ENTRY_LINE : contains
  JOURNAL }o--|| LEGAL_ENTITY : "belongs to"
  JOURNAL }o--o| SOURCE_DOCUMENT : "posted from"
  JOURNAL }o--o| JOURNAL : "reverses"
  ENTRY_LINE }o--|| ACCOUNT : "posts to"
  ENTRY_LINE }o--o| PARTY : "sub-ledger"
  ENTRY_LINE }o--o| BRANCH : "at"
  ENTRY_LINE }o--o| TAX_REGISTRATION : "under"
  ENTRY_LINE }o--o{ DIMENSION_VALUE : "tagged"
  ENTRY_LINE ||--o| OPEN_ITEM : "creates"
~~~

### Journal (header)

| Field | Meaning |
|---|---|
| `id`, `sequence` | Immutable identifier and a per-entity monotonic sequence |
| `legal_entity` | The books this journal belongs to |
| `layer` | `statutory`, `tax`, `management` or `elimination` (see [Dimensions and books](/core/dimensions-and-books/)) |
| `posting_date` | Business date: the day it counts in the books |
| `recorded_at` | System time: when the platform accepted it |
| `period` | Fiscal period derived from posting date |
| `source` | Document type, id and version, or `manual`, or an external system reference |
| `event_type`, `rule_version` | The business event and the posting-rule version that produced the lines |
| `reverses`, `reversed_by` | Links between a journal and its reversal |
| `actor`, `on_behalf_of` | Who posted: a user, an agent or a system job, and for whom |
| `idempotency_key` | Guarantees one journal for one request |
| `prev_hash`, `hash` | Hash chain per entity for tamper evidence |
| `narration` | Free text |

### Entry line

| Field | Meaning |
|---|---|
| `account` | A postable (leaf) account |
| `side`, `amount` | Debit or credit, in the entity's functional currency |
| `txn_currency`, `txn_amount`, `rate` | Transaction currency amount and the rate used |
| `party` | Customer, supplier, employee or other party when the account is a control account |
| `branch` | Operating unit |
| `registration` | Tax registration for tax accounts |
| `dimensions` | Cost centre, project, department and custom dimension values |
| `tax_ref` | Tax component, rate and the taxable line it came from |
| `open_item` | Bill reference this line creates or settles |
| `due_date` | For receivable and payable lines |
| `memo_qty`, `memo_uom` | Optional quantity for unit analysis; not stock |
| `line_role` | The semantic role the posting rule assigned (for example `revenue`, `output_tax.cgst`, `round_off`) |

## Invariants

The kernel enforces these in the database transaction, not in application code alone.

| # | Rule | Enforced by |
|---|---|---|
| K1 | Debits equal credits per journal, per legal entity, per layer, in functional currency | Deferred constraint at commit |
| K2 | With `branch_balancing = full`, debits equal credits per branch as well; the posting engine adds inter-branch lines so this holds | Constraint plus engine |
| K3 | Posted journals and lines are never updated or deleted | No update or delete privilege on ledger tables; hash chain |
| K4 | Corrections are a reversal journal plus a new journal, both linked | API offers only `reverse` |
| K5 | A closed or locked period accepts no journal in the locked layers | Period table checked in the transaction |
| K6 | Control accounts accept lines only from their sub-ledger documents and always carry a party | Account attribute checked on insert |
| K7 | Tax accounts always carry a registration | Account attribute checked on insert |
| K8 | Dimension requirements of the account are met (for example, expense accounts need a cost centre where the entity says so) | Rule evaluated on insert |
| K9 | One idempotency key yields one journal; a repeat returns the original | Unique index |
| K10 | Every line traces to its source document and posting rule; every posted document lists its journals | Foreign keys |
| K11 | Amounts use exact decimal arithmetic; rounding happens only where a rule says, and the difference is an explicit line | Numeric types; no floating point |
| K12 | Legally sequential document numbers are allocated at posting, per series, without gaps, and cancelled numbers remain on record | Serialised allocator |

## Two clocks

Every journal has a **business date** and a **recorded time**. Keeping both gives three abilities auditors and owners ask for:

| Question | How it is answered |
|---|---|
| What were the books for March? | Filter by `posting_date` |
| What did the March books look like when we signed them on 30 April? | Filter by `posting_date` and `recorded_at` up to 30 April |
| What was entered late or back-dated, and by whom? | Compare the two clocks |

Back-dating is therefore visible, never silent.

## States live outside the ledger

The ledger holds only posted journals. Drafts, items awaiting approval and agent proposals live in the [document layer](/core/documents/). Two further stores sit beside the ledger:

| Store | Contents | Appears in statutory reports? |
|---|---|---|
| Posted ledger | Balanced, immutable journals | Yes |
| Provisional ledger | Journals for documents that are approved but not final (for example, accruals awaiting a bill, memo entries) | Only when a report asks for "including provisional" |
| Scenario ledger | What-if journals: forecasts, budget scenarios, an agent's simulation of a proposed action | Never |

All three use the same structure and the same invariants, so a simulation exercises the real rules.

## Balances

Balances are a derived, rebuildable projection:

- A balance row exists per entity, layer, account, branch, party (for control accounts), registration (for tax accounts) and period.
- Rows are updated in the same transaction as the journal for small tenants, and by an ordered projector for large ones. Either way the ledger lines are the truth and a balance can be recomputed from them at any time.
- Period close writes a snapshot. Opening balances of a new year are computed, not posted as a giant journal, except for an approved transfer of profit to reserves or capital under the closing policy.

## Sub-ledgers

A sub-ledger is a filtered view of lines on control accounts:

| Sub-ledger | Control accounts | Key |
|---|---|---|
| Receivables | Trade receivables, advances from customers | Party, open item |
| Payables | Trade payables, advances to suppliers | Party, open item |
| Employees | Salaries payable, staff advances, reimbursements | Employee |
| Banks and cash | Each bank and cash account | Statement line match |
| Fixed assets | Asset cost, accumulated depreciation | Asset |
| Loans | Borrowings, loans given | Loan |
| Tax | Each tax component | Registration, period |

Because the sub-ledger is the same data as the general ledger, the two cannot disagree. Reconciling them is a check that passes by construction.

## Storage and scale

| Concern | Approach |
|---|---|
| Write path | Single append per journal with its lines; no in-place change |
| Partitioning | Entry lines partitioned by tenant and fiscal year |
| Hot reads | Balances and open items served from projections; drill-down reads lines by index on account, party and period |
| Large tenants | Dedicated database or shard; projector for balances; read replicas for reports |
| Archival | Closed years move to cheaper storage but stay queryable; statutory retention applies |
| Tamper evidence | Per-entity hash chain; periodic anchor of the latest hash to a separate store |

Sizing targets and tenancy choices are in [Platform architecture](/platform/architecture/).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| LED-01 | Journal and entry-line structure as above, with party, branch, registration and dimensions on every line | P0 |
| LED-02 | Invariants K1 to K12 enforced inside the database transaction | P0 |
| LED-03 | Business date and recorded time on every journal; as-known-on reporting | P0 |
| LED-04 | Reversal as the only correction; one-call reverse-and-repost | P0 |
| LED-05 | Provisional and scenario ledgers with the same rules | P1 |
| LED-06 | Rebuildable balance projection with period snapshots | P0 |
| LED-07 | Hash chain per entity with verification endpoint | P1 |
| LED-08 | Layers for statutory, tax, management and elimination entries | P0 |
| LED-09 | Gapless legal number series allocated at posting | P0 |
| LED-10 | Actor and on-behalf-of recorded for every journal, including agent identity and trace reference | P0 |
