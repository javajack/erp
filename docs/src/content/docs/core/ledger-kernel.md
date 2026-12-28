---
title: "Ledger kernel"
description: "The append-only double-entry ledger at the centre of the platform: data shape, invariants, time model and scaling."
sidebar:
  order: 3
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

The kernel is deliberately small. It stores balanced journals, applies the rules below, and never changes what it has stored. The rules that carry the [five firm points](/product/flexibility-principle/#what-stays-firm) have no level: a journal that breaks balance (K1, K2), immutability (K3, K4), single posting (K9) or exact arithmetic (K11) is refused. The business checks inside the other rules, such as dimensions, dates and control detail, follow the [shared check levels](/core/configuration-model/#layered-resolution) with the outcome each rule states. [decision SWEEP-R3-8] Everything else in the platform is a producer of journals or a view over them. [review S1-5]

## Shape

~~~mermaid
erDiagram
  JOURNAL ||--|{ ENTRY_LINE : contains
  JOURNAL }o--|| OWNING_BOOK : "belongs to"
  JOURNAL }o--o| SOURCE_DOCUMENT : "posted from"
  JOURNAL }o--o| JOURNAL : "reverses"
  ENTRY_LINE }o--|| ACCOUNT : "posts to"
  ENTRY_LINE }o--o| PARTY : "sub-ledger"
  ENTRY_LINE }o--o| BRANCH : "at"
  ENTRY_LINE }o--o| TAX_REGISTRATION : "under"
  ENTRY_LINE }o--o{ DIMENSION_VALUE : "tagged"
  ENTRY_LINE ||--o{ OPEN_ITEM : "creates"
~~~

### Journal (header)

| Field | Meaning |
|---|---|
| `id`, `sequence` | Immutable identifier and a per-book monotonic sequence [review S1-126] |
| `book_id`, `legal_entity` or `group_id` | The owning book. Each legal entity has exactly one, so for an ordinary journal "per owning book" means per legal entity. Use a tenant-scoped book ID throughout. The only other kind is a group's [reporting book](/multi-entity/consolidation/) for elimination journals, which has a group owner instead of a member and balances in reporting currency [review S1-126] |
| `layer` | `statutory`, `tax`, `management` or `elimination` (see [Dimensions and books](/core/dimensions-and-books/)) |
| `posting_date` | Business date: the day it counts in the books. If absent keep the event awaiting a date with an exception. Only a reversal request may default to today [gap GL-C-013] [review S1-127] |
| `recorded_at` | System time: when the platform accepted it |
| `period` | Fiscal period derived from posting date |
| `source` | Document type, id and version, or `manual`, or an external system reference |
| `event_type`, `rule_version` | The business event and the posting-rule version that produced the lines |
| `reverses`, `reversed_by` | Forward link on reversal, inverse list derived by lookup [review S1-6] |
| `actor`, `on_behalf_of` | Who posted: a user, an agent or a system job, and for whom |
| `idempotency_key` | References the command result [review S1-7] |
| `prev_hash`, `hash` | Hash chain per owning book [review S1-126] for tamper evidence |
| `marks` | Set at posting: "rate provisional" where an unattended posting used an earlier exchange rate [decision CORE-1], and a mark where a line went to the unassigned postings account [decision CORE-15] |
| `narration` | Free text |

### Entry line

| Field | Meaning |
|---|---|
| `line_id`, `ordinal` | Immutable line ID and unique position within journal. Scope every key and reference by tenant and owning entity, including across year partitions. Link source shares, settlements and partial reversals by line ID in append-only relations [review S1-6] |
| `account` | A postable (leaf) account |
| `side`, `amount` | Debit or credit, in the entity's functional currency. `amount` is never negative: a negative figure is recorded as a positive amount on the opposite side [gap GL-C-024] |
| `txn_currency`, `txn_amount`, `rate` | Transaction currency amount and the rate used |
| `account_currency`, `account_amount` | Amount in the account's own currency. It must be stated where the account currency differs from the transaction currency; each line keeps its own rate, and no line's rate or amount may be derived from another line's rate [gap GD-C-027] |
| `party` | Customer, supplier, employee or other party when the account is a control account. Blank on salary payable where the entity keeps it as a total [decision PAY-1], and may be blank on a manual journal line to a control account other than receivable, payable or tax (see K6) [decision CORE-10] |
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
| K1 | Debits equal credits per journal, per owning book, per layer, in functional currency [review S1-126] | Deferred constraint at commit |
| K2 | With `branch_balancing = full`, debits equal credits per branch as well; the posting engine adds inter-branch lines so this holds | Constraint plus engine |
| K3 | Posted journals and lines are never updated or deleted | No update or delete privilege on ledger tables; hash chain |
| K4 | Correct by linked reversal with optional replacement, or a linked adjustment for the delta [review S1-5] | Append operations only |
| K5 | A closed or locked period accepts no journal in the locked layers, except from an actor with the right to post there. A cancellation, a stock movement, an advance application, a settlement or an opening entry dated there is never refused: for an actor without that right it posts in the first open period, linked to the intended date, with a note [decision SWEEP-R1-2]. Every other event dated there has the same outcome [review S1-8] | Period table checked in the transaction |
| K6 | Control accounts accept lines from their sub-ledger documents and, on a party control account, carry a party, with the manual journal cases stated at the end of this rule [decision CORE-10]. No journal type is exempt from the party rule, including reversals, reposts, closing journals and opening balances [gap GL-C-003]. A [manual journal](/workflows/journals-and-adjustments/#manual-journal) line on a receivable or payable control account, allowed only with the special permission and carrying a party and bill reference, is a sub-ledger entry for this rule [gap GD-B-018]. One exception to the party rule: salary payable is kept per employee by default, but where the entity has chosen by setting to keep it as a total, its lines carry no party and the per-employee detail is held in the payroll register [decision PAY-1]. A manual journal may post to any control account. Receivable, payable and tax control accounts keep their existing conditions: the special permission, the party or tax registration, and on receivable and payable accounts a bill reference. Every other control account (bank, employee, fixed asset, accrual, clearing, till, voucher, loyalty, work in progress per order) accepts a manual journal line with a warning and a reason, at level ask for a reason by default. The override is recorded and shown on the exception list. An amount not tagged with its party, asset or other reference is an unallocated item (an amount not yet assigned) on that account's reconciliation until someone assigns it. Inventory accounts follow their own manual journal rule [decision CORE-10]. Payroll and other events may also post to a bank ledger; those lines appear as book entries to be matched in reconciliation [decision CORE-10] | Account attribute and entity setting checked on insert |
| K7 | Tax controls carry their applicable registration or entity tax identity [review S1-9] | Account attribute checked on insert |
| K8 | Dimension requirements of the account are applied (for example, expense accounts need a cost centre where the entity says so). A blank mandatory dimension takes the entity's default value, else is left blank, and raises an exception. A value outside an allow or deny list is a check at level warn [decision SWEEP-R3-8]. A missing cost centre takes the entity's default and raises an exception (see [dimension checks](#dimension-checks-k8)) [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15] | Rule evaluated on insert |
| K9 | One result per bound request. At most one committed set of effects per source event, even across channels, key expiry and partitions. Each journal has a distinct effect ID [review S1-7] | Transactional uniqueness registry outside year partitions, see [posting contract](/core/posting-engine/#command-contract) |
| K10 | Every line traces to its source document and posting rule; every posted document lists its journals | Foreign keys |
| K11 | Amounts use exact decimal arithmetic; rounding happens only where a rule says, and the difference is an explicit line | Numeric types; no floating point |
| K12 | For sequential issuance allocate on posting or consume a reserved slot. Account for every number including voids and cancellations. Without a series use a provisional ID and report the gap [review S1-126] | Serialised allocator |

[core] K6 and K7 also govern [historical imports](/platform/migration-and-onboarding/). An import is a transport. Classify each financial row as its original sub-ledger document, a supported opening or an authorised journal. Preserve the party, registration and source links. Keep pre-cutover stock movements as read-only quantity evidence. Historical financial stock entries follow the authorised stock valuation source or the manual inventory adjustment route under CORE-8. Reconcile the opening layer to the imported value without a second journal. If 100 of imported AR has 80 identified, post 80 to the supported items and offer the unassigned account for 20. A later reclassification clears that 20 without a second opening.

[review S1-9] When required control detail is missing, hold the amount on unassigned postings with the source, intended role and outstanding reference request. Correct by linked reclassification when supplied. Keep manual control permissions and the salary and unallocated exceptions in K6. A holding entry never asserts a verified registration.

## Two clocks

Every journal has a **business date** and a **recorded time**. Keeping both gives three abilities auditors and owners ask for:

| Question | How it is answered |
|---|---|
| What were the books for March? | Filter by `posting_date` |
| What did the March books look like when we signed them on 30 April? | Filter by `posting_date` and `recorded_at` up to 30 April |
| What was entered late or back-dated, and by whom? | Compare the two clocks |

Back-dating is therefore visible, never silent.

[review S1-10] Allocate sequence at final append under the owning book head lock held to commit. Reserve a contiguous range per transaction. Chain the previous digest with versioned canonical header bytes and ordered lines, excluding the digest itself. Specify UTF-8, sorted field names, explicit nulls, fixed-scale amounts and UTC timestamps. Verify from independent anchors across archive boundaries. Store the final sequence at each signed cut with report parameters, calendar and mapping versions. Filter by business date and that committed sequence for exact reproduction, even with equal timestamps. Record settlement-only and clearance changes on the same ordered stream with their own event IDs.

## States live outside the ledger

The ledger holds only posted journals. Drafts, items awaiting approval, documents awaiting an exchange rate [decision CORE-1] and agent proposals live in the [document layer](/core/documents/). Two further stores sit beside the ledger:

| Store | Contents | Appears in statutory reports? |
|---|---|---|
| Posted ledger | Balanced, immutable journals | Yes |
| Provisional ledger | Journals for documents that are approved but not final (for example, accruals awaiting a bill, memo entries) | Only when a report asks for "including provisional" |
| Scenario ledger | What-if journals: forecasts, budget scenarios, an agent's simulation of a proposed action | Never |

All three use the same structure and the same invariants, so a simulation exercises the real rules.

[review S1-11] Isolate scenario and provisional IDs, sequences and balances from live effects. Preview consumes no numbers or counters. Post a recognised accrual in statutory books. Promotion references one provisional ID and atomically retires it from combined views when the live journal posts. Release or offset the accrual once as bills arrive.

## Balances

Balances are a derived, rebuildable projection:

- A balance row exists per entity, layer, account, branch, party (for control accounts), registration (for tax accounts) and period.
- A party posted in more than one currency has its balances kept per party and currency [decision CORE-2]. Salary payable kept as a total has no party on its balance [decision PAY-1].
- Rows are updated in the same transaction as the journal for small tenants, and by an ordered projector for large ones. Either way the ledger lines are the truth and a balance can be recomputed from them at any time.
- Period close writes a snapshot. Opening balances of a new year are computed, not posted as a giant journal, except for an approved transfer of profit to reserves or capital under the closing policy.

## Sub-ledgers

A sub-ledger is a filtered view of lines on control accounts:

| Sub-ledger | Control accounts | Key |
|---|---|---|
| Receivables | Trade receivables, advances from customers | Party and currency, open item [decision CORE-2] |
| Payables | Trade payables, advances to suppliers | Party and currency, open item [decision CORE-2] |
| Employees | Salaries payable, staff advances, reimbursements | Employee. Salary payable kept as a total has its employee detail in the payroll register [decision PAY-1] |
| Banks and cash | Each bank and cash account | Statement line match |
| Fixed assets | Asset cost, accumulated depreciation | Asset |
| Loans | Borrowings, loans given | Loan |
| Tax | Each tax component | Registration, period |

[review S1-12] The filtered lines tie by definition. Independently reconcile allocations, registers, bank matches and unassigned amounts at the same cut, showing each difference and owner. A manual journal line on a control account other than receivable, payable or tax that lacks its party, asset or other reference is shown on that reconciliation as an unallocated item until someone assigns it [decision CORE-10].

## Storage and scale

| Concern | Approach |
|---|---|
| Write path | Single append per journal with its lines; no in-place change |
| Partitioning | Entry lines partitioned by tenant and fiscal year |
| Hot reads | Index scoped lines by account, party, date and sequence. Apply complete transaction ranges once, advancing the projection cursor atomically. Report its cut and lag. For read-after-write, wait for the returned sequence or combine the projection with the missing committed tail at one cut [review S1-10] |
| Large tenants | Dedicated database or shard; projector for balances; read replicas for reports |
| Archival | Closed years move to cheaper storage but stay queryable; statutory retention applies |
| Tamper evidence | Per-book [review S1-126] hash chain; periodic anchor of the latest hash to a separate store |

Sizing targets and tenancy choices are in [Platform architecture](/platform/architecture/).

[review S1-17] Company accounting software must preserve a transaction trail and dated edit log that cannot be disabled (`R-SCO-001`). Capture previous and new values, actor, delegated principal, channel, server time and source for book changes including imports, master remapping and overrides. Append audit evidence atomically, including for privileged jobs. Provide scoped export, gap detection and restore verification.

## Detailed rules

Every setting named below is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited. [decision CORE-7]

### What a journal must contain

- Every journal must carry its owning book [review S1-126], posting date and source, and every line an account, a side and an amount. Keep zero-value detail on the source. A fully zero event receives a unique no-money outcome and no journal. Preserve rounded-away foreign units in the [linked currency register](#linked-currency-register); an exchange difference line passes because its functional amount is not zero, even when its transaction amount is. The posting engine drops zero lines when it [normalises](/core/posting-engine/#canonical-journal) a journal, and the kernel refuses any that still reaches it [gap GL-A-001] [review S1-13]
- A journal must have at least two lines. Offer the bounded rounding or explicit unassigned choice for a difference before this test. Otherwise keep the unbalanced proposal for correction [gap GL-A-009] [review S1-13]

### Dimension checks (K8)

Each dimension must have, per entity, two separate settings: mandatory on profit and loss accounts, and mandatory on balance sheet accounts. A disabled dimension, or an entity without the setting, imposes nothing [gap GL-A-052]

An account may also restrict a dimension by a value list in one of two modes, and may make the dimension mandatory. A blank mandatory value is not refused: it takes the entity's default value for the dimension, else is left blank, and raises an exception [decision SWEEP-R3-8]. This is settled before list membership is tested; a blank optional value passes [gap GL-A-008]. So a blank mandatory cost centre takes the entity's default cost centre and raises an exception [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15]

| Case | Outcome |
|---|---|
| Mandatory cost centre is blank | Not refused. The line takes the entity's default cost centre and an exception (an item on a list that someone must look at and clear) is raised [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15] |
| Any other mandatory dimension is blank | Not refused. The line takes the entity's default value, else is left blank, and an exception naming the dimension and account is raised [decision SWEEP-R3-8] |
| Allow mode, value not in the list (an empty list admits no value) | Check at level warn, naming the value, dimension and account. The override is recorded and shown on the exception list [decision SWEEP-R3-8] |
| Deny mode, value in the list | Check at level warn, naming the value, dimension and account. The override is recorded and shown on the exception list [decision SWEEP-R3-8] |

Reversals and the year-end closing journal carry the dimension values of the lines they offset and are not re-tested against these rules. [gap GL-A-008]

### Amounts and currencies

- The decimal places of each currency (its minor units) must come from platform reference data, never from a user's or entity's number format. Keep missing precision pending reference setup [gap GL-C-006] [review S1-127]
- Each amount must be rounded to the minor units of its currency before lines are summed. Balance checks and balance queries add the stored amounts and never round a column total into agreement [gap GL-C-007]

[review S1-127] Store posted amounts as integer minor units or equivalent exact scaled decimals, pinning the precision version. Transport amounts and positive rates as base-ten strings for lossless interchange. Preserve rational intermediate results through division until the specified rounding step. Test half units, inverse quotes, extreme values and overflow. On representation failure retain the original input and return the field for repair. Never truncate or wrap.
- A missing or non-numeric amount stays pending correction with its original field. It is never read as zero [gap GL-C-008] [review S1-127]
- Every account has an account currency, the functional currency unless set otherwise. For events posted by rules prefer functional or transaction currency. Warn on a third currency and show a separately rated amount or use unassigned postings if the mapping is unresolved. A tax role account, or an exchange gain or loss account, in the wrong currency is not refused: the line posts to the unassigned postings account and an exception is raised [decision SWEEP-R3-10]. Manual journals, payments, own-account transfers and closing journals may use a third currency. A line with a party in an account currency other than the one already used for that party in the entity's posted lines is a check at level warn by default, and the override is recorded; the entity may set stop with the setting [several currencies per party](/core/dimensions-and-books/#one-currency-per-party) [gap GL-C-004] [decision SWEEP-R3-6]. Unless it is stop, a party may be posted in more than one currency [decision CORE-2] [decision SWEEP-R3-6] [review S1-14]
- An account amount that is not supplied equals the functional amount when the account currency is functional, and the transaction amount when it is the transaction currency. Otherwise it is the functional amount divided by the account currency's rate, rounded to that currency's minor units (not a fixed two places). Retain supplied amounts including explicit zero. Show conversion mismatches and account for FX or rounding separately. Use functional units per currency unit with a positive line rate for each foreign amount [gap GL-C-005]. A missing rate does not stop the line: the rate is obtained as in [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate) [decision CORE-1] [review S1-14]
- The kernel refuses any imbalance, however small: the producing rule must emit an explicit round-off line that states its reason [gap GD-B-003]. A larger difference that the user chooses to place on the unassigned postings account is also an explicit line with a reason, so the journal balances [decision SWEEP-R3-9]

### Linked currency register

The linked currency register keeps foreign units that have no functional amount left to post. It never posts by itself: a row changes no account balance in functional currency, and only a journal does. [decision OPUS-3]

- **Purpose.** A foreign amount can be so small that it rounds to zero in functional currency, or its functional amount can be reversed while units remain, as at the [year-end sweep](/core/posting-rule-catalogue/#year-end-sweep). Without the register those units would vanish and the foreign balance of an account would no longer agree with the bank or the party.
- **Owner.** The core ledger kernel owns it. The [posting engine](/core/posting-engine/#canonical-journal) writes its rows in the same transaction as the journal or the no-money outcome they belong to. No module, pack or person writes a row directly.
- **Fields.** Register id; entity and owning book; event key; source document, version and line; journal and entry line, where there is one; reason (rounded away, zero-functional detail, closing residue); account, party, branch, registration and dimensions; open item, asset, lot, settlement or split reference; transaction currency and signed transaction amount; account currency and account amount; rate, rate date and rate source; posting date and recorded time; the row it reverses. The functional amount is always zero.
- **Changes.** Rows are append-only. Reversing or cancelling the source adds an opposite row that names the first.
- **Agreement with the ledger.** For each account, party and transaction currency, the transaction amounts on entry lines plus the register rows equal the foreign balance shown in the sub-ledger and compared with the bank or party statement. The functional total of the register is zero, so the trial balance is complete without it. The scheduled check tests both and reports a difference; it corrects nothing.
- **Unrealised exchange difference.** Period-end revaluation takes the foreign balance including register rows, multiplies it by the closing rate and compares the result with the functional balance in the ledger. The difference posts by `J113` or `J180`, which move the functional amount only. The register rows stay as they are.
- **Realised exchange difference.** When an item is settled, its register rows are settled with it. They carry no functional amount, so any functional value they bring at the settlement rate is part of the realised difference posted with `J114`. A row consumed once is linked to that settlement and is not used again.

### Reversal

- A reversal copies every stored line with debit and credit exchanged, keeping the functional, transaction and account amounts, rate, party, branch, registration, dimensions, tax reference and open item. Its posting date is today unless the request gives another date, and its period follows that date. Mirror the original account ID even after a [merge](/core/master-data/#account-currency-and-account-merge). Roll both IDs into the survivor view [gap GL-A-015] [review S1-15]
- A reversal must be built from the stored lines of the original journal, never rebuilt from the document or the current rules. Every posted line, including tax lines such as tax adjusted on an advance, must get its reversing line, even if the document or its rules have changed since, and no history is purged before a repost [gap GL-B-005] [gap GD-C-022]

[review S1-136] If balancing changed since posting, keep the original reversal lines intact. Under full balancing include separately identified reciprocal lines in that reversal journal for any remaining differences, and reconcile them against the opening branch bridge. Never normalise or regenerate an original line. A reclassification out of unassigned references each original share and creates the proper control detail once.
- A partial reversal, which only an operation on the [source document](/core/documents/#lifecycle) may ask for, must name the lines it reverses by identifier, never select them by matching field values, and the named lines must balance on their own under K1 and K2 [gap GL-B-004]
- Each line can be reversed only once. A repeated request returns the existing reversal, a different request for an already reversed line is refused, and reversal never picks up earlier reversing lines of the same document [gap GL-C-011]

[review S1-15] Enforce unique reversal of each source line transactionally. After partial reversal cancel only the remaining balanced lines. A concurrent loser reloads that set. For part of a line post a linked delta and track the residual so a later cancellation also unwinds the delta exactly once.
- A journal that the platform derives from a document or settlement, such as a realised exchange difference, must record that source. Cancelling the source reverses its derived journals in the same transaction; undoing one allocation reverses only the journals derived from that pair [gap GL-A-083]. An amendment that keeps the party reverses exchange difference journals only for payments it releases; for payments that stay allocated they stay [decision CORE-3]. A coding correction is not a cancellation: the document's settlements move to the new journal, and the journals derived from them are not reversed [decision CORE-3]
- Cancellation never marks or edits original lines. No mode, option, setting, role or job may change or delete ledger rows along with their document, or purge a posted or cancelled voucher, its number or its journals [gap GL-B-003] [gap GD-B-005]

### Period locks (K5)

- Every journal, including reversals and reposts, is checked at commit against the locks on its own posting date, and a user exempted from a soft close is exempted by that same check [gap GL-B-007]
- The dates tested are as follows [gap GL-C-009]

| Action | Dates that must be open to the actor |
|---|---|
| New journal | Its posting date |
| Reversing journal, including a scheduled auto-reversal | The reversal's posting date |
| Cancelling a document | The original posting date and the reversal's posting date are tested. A date that is not open to the actor does not refuse the cancellation: it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] |
| Reverse-and-repost | The original posting date and the new journals' posting dates |

- A lock's scope may be as narrow as one document type. The original posting date is tested on cancellation too. A later-dated reversal therefore never changes balances in a period that is locked to the actor: it posts in an open period, linked to the original date, with a note [gap GL-A-025] [decision SWEEP-R1-2]
- A lock covers its start and end dates, both inclusive. A year-end close covers every date up to and including its end date, so the first open date is the next day [gap GL-C-012]
- A lock over a date range must start on or before it ends, warn on future or overlapping ranges and show their combined coverage. Every check tests the journal's posting date, and each event schema states which document date becomes it (for example, the available-for-use date for capitalising an asset) [gap GL-A-028] [review S1-8]
- A range of one day is valid, and two ranges that share a start or end date overlap [gap GL-C-015]
- After a year-end close, no journal may be dated on or before the latest closing end date in the layers it locks, except the closing journal, its reversal on reopening, and adjustments through a controlled reopen or the audit adjustments period ([Period close](/workflows/period-close/#year-end)). A cancellation, a stock movement, an advance application, a settlement or an opening entry entered after a year-end close is not refused; the next rule applies [gap GL-A-027] [decision SWEEP-R3-11] [decision SWEEP-R1-2]
- A cancellation, a stock movement, an advance application, a settlement effective date or an opening entry that is dated in a closed or locked period, or entered after a year-end close, is never refused. An actor with the right to post there (an access permission) posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note. [decision SWEEP-R3-11] [decision SWEEP-R1-2]

[review S1-8] Apply this to all writes, including ordinary bills and both sides of a repost. Use the earliest common permitted day on or after the requested posting day, keeping the original tax facts. Show both dates and affected returns. If none is defined, retain a pending event. Use a shared period guard for posting and an exclusive one for close, reopen and lock changes. Recheck scope and version inside the transaction. After year-end only controlled reopening or an authorised adjustment period permits a change there.

### Year-end close and snapshots

[review S1-16] Warn on gaps or out-of-order closes and show the uncovered days. Use these checks for the default sequential run. For an exception, compute from inception and flag incomplete coverage [gap GL-A-030]

| Rule | Detail |
|---|---|
| Start | The day after the latest earlier close in the same fiscal year ends; the first day of the fiscal year if there is none |
| End | On or after the start and no later than the fiscal year end |
| Predecessor | The latest close ending before the start, in any year, must be complete |
| Gap | If that close does not end the day before the start, no journal other than opening and closing journals may be dated in the gap; with no earlier close, none may be dated before the start |
| Later close | On changing an earlier close, invalidate dependent closes and recalculate their transfer differences by linked adjustments [review S1-16] |

- Opening balances are computed, and the one posted year-end transfer is the closing journal, with dimension detail; the stored snapshot is a rebuildable projection and not a ledger entry [gap GL-B-006]
- The closing journal rounds each account's net, per dimension combination, to the currency's minor units before testing it for zero, and writes no line where the functional net is zero [gap GL-C-019]
- A snapshot holds gross debit and credit totals, in functional, transaction and account currency, keyed by entity, layer, account, branch, party, registration, currency and every dimension, including custom ones. It adds the previous close's snapshot to the lines since, without netting or dropping zero totals, or scans from inception if the predecessor is incomplete. Group reporting amounts are not stored; they are derived at consolidation [gap GL-A-034] [review S1-16]

[review S1-16] Build at a pinned stream cut. On a late posting invalidate affected and subsequent snapshots in the posting transaction and queue a transfer review. Publish a shadow rebuild only if its generation still matches, replaying intervening commits before switching live projections. Retain old versions for signed reports.
- Snapshots must be built from committed ledger lines only, including round-off and balancing lines, never from the figures used to build the closing journal [gap GL-C-017]
- A snapshot is building, complete or invalid. A report may start from the latest complete snapshot that ends before its period and then read lines from the next day; with none, or where the reader's access limits cannot be applied to a snapshot, it reads the lines directly. A setting can force direct reading [gap GL-A-035]
- [review S1-16] Reopening defaults to ask for approval. It posts a reversal of the closing journal dated on the closing end date and marks that close's snapshots invalid; no ledger row is changed or deleted. A large close may be reversed by a background job, and its snapshots stay invalid from the moment it starts [gap GL-A-024]

### Projections and integrity checks

- An operation must rebuild the open-item projection from journals and settlement records together. It runs all or nothing: on any error the previous projection stays, the error is recorded and the run can be retried. It changes no ledger line or settlement record and does not re-apply current master-data rules to past entries [gap GL-A-023]
- Settlement records are separate and append-only: matching and unmatching never change a posted line, and an allocation is undone by a new record that names the one it cancels [gap GL-B-013]
- A comparison of open items with control account balances, by account and party, must run as proof that the two agree, including after a rebuild that touched only allocations [gap GL-B-019]. A party posted in more than one currency is compared per currency [decision CORE-2]. Salary payable kept as a total is not compared by party [decision PAY-1]. Unallocated lines from manual journals are listed as unallocated items in the comparison [decision CORE-10]
- Bank clearance is its own audited record (who cleared or uncleared, when, and the clearance date), never a date written onto a journal or document [gap GL-B-018]
- A scheduled check must test, over a look-back window, that each journal balances, that balances recompute from lines and that open items agree with control accounts, counting unallocated items from manual journals separately [decision CORE-10]. It stores each finding with the journal or account and the run time, removes a finding only when a later run covering it passes, and never corrects the ledger itself. It is on by default, with a configurable look-back (default 60 days) [gap GL-A-102]
- The scheduled check must also compare statement results with each other for each period in the look-back window: the profit must equal the movement in equity, where equity includes profit not yet closed. [gap GP-A-043] Capital, distributions and other entries posted directly to equity are first taken out of the movement. The closing journal changes neither figure: it is left out of the profit, and its transfer only moves profit within equity. The finding reports the first period that disagrees. [gap GP-A-043]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| LED-01 | Journal and entry-line structure as above, with party, branch, registration and dimensions on applicable lines [review S1-9] | P0 |
| LED-02 | Invariants K1 to K12 enforced inside the database transaction | P0 |
| LED-03 | Business date and recorded time on every journal; as-known-on reporting | P0 |
| LED-04 | Linked reversal or adjustment ; one-call reverse-and-repost [review S1-5] | P0 |
| LED-05 | Provisional and scenario ledgers with the same rules | P1 |
| LED-06 | Rebuildable balance projection with period snapshots | P0 |
| LED-07 | Hash chain per owning book [review S1-126] with verification endpoint | P1 |
| LED-08 | Layers for statutory, tax, management and elimination entries | P0 |
| LED-09 | Sequential allocation with reservation, provisional and gap accounting [review S1-126] | P0 |
| LED-10 | Actor and on-behalf-of recorded for every journal, including agent identity and trace reference | P0 |
| LED-11 | [Linked currency register](#linked-currency-register): append-only foreign units without a functional amount, written with their source event, agreed to foreign balances and never posting by itself [decision OPUS-3] | P0 |
