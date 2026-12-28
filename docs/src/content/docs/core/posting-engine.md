---
title: "Posting engine"
description: "How business events become journals through versioned, testable posting rules."
sidebar:
  order: 4
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

No user and no module writes ledger lines directly. They submit a **business event**; the posting engine turns it into a journal using **posting rules**. This is what lets a storekeeper, an external billing system and an AI agent all produce correct accounting without knowing an account code.

## Flow

~~~mermaid
flowchart LR
  D[Document or external feed] -->|business event| V[Validate against event schema]
  V --> X[Enrich: resolve branch, registration, party, settings on the business date]
  X --> T[Tax engine: determine and compute tax lines]
  T --> R[Posting rules: choose journal template]
  R --> A[Account determination: role to account]
  A --> B[Balance: inter-branch, round-off]
  B --> K{{Ledger kernel invariants}}
  K -->|ok| J[(Journal)]
  K -->|refused| E[Structured error with fix hints]
~~~

[review S1-18] Run these steps in order. Collect business checks under the [shared levels](/core/configuration-model/#layered-resolution). Return the first firm failure with dependent steps marked unevaluated. Atomically write journals, authoritative item changes, audit and outbox, plus synchronous balances or the projection events [gap GL-C-001]

1. Event schema: required fields, posting date and numeric amounts.
2. Idempotency key: a repeat returns the original result.
3. Enrichment, tax, posting rules and account determination.
4. Resolve dimension defaults and splits, then period locks and deactivated accounts. Reversals, corrections and the engine's own balancing lines always post to a deactivated account; a new posting to one is a check at level ask for a reason [decision SWEEP-R3-5]. A period lock never refuses an advance application, a settlement effective date or an opening entry; see [period locks](/core/ledger-kernel/#period-locks-k5) [decision SWEEP-R3-11]. [review S1-18]
5. [Normalisation](#canonical-journal), entity round-off on its responsible branch, then derive reciprocal branch lines from final minor units. Normalise those lines and test balance per journal and required branch and the two-line minimum. [review S1-18]
6. Account checks on each line, in this order: account details (entity, postable, currency), mandatory and restricted dimensions, required balance side, then account freeze. Include generated lines. Return all applicable check results in this order [gap GL-C-002]. Some of these checks do not refuse the line. The required balance side is a check at level warn [decision SWEEP-R3-4]. A value outside an allow or deny list is a check at level warn, and a blank mandatory dimension takes the entity's default value, else is left blank, with an exception [decision SWEEP-R3-8]. A freeze never stops a reversal, a correction or a balancing line, and a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) can always override it [decision SWEEP-R3-5]. A missing mandatory cost centre is not a failure: the line takes the entity's default cost centre and an exception is raised [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15] [review S1-18]
7. Commit.

## Command contract

[review S1-20] Preview without business writes, reservations or external calls. Return preview ID, proposed effects, dates, exceptions, totals and a digest over facts, master revisions, balances read, settings, rules and rates. Bind approval to scope, digest and expiry. At commit use serializable execution or lock by tenant, entity, resource kind and ID in a common order, taking ledger heads last. Revalidate the read set and permissions. A material change returns `STALE_PREVIEW` with a fresh proposal. Retry serialization failures within a bounded budget using the same key.

[review S1-20] Return result ID, status, effect IDs, committed sequence, checks and permitted next actions. Use [problem details](/ai/api-design/#errors) with code, field path, rule, level, trace ID, retry advice and fix hints. Redact inaccessible values. Audit principal, delegator and decisions. Deliver committed outbox messages at least once with event ID and order token. Deduplicate consumers and recover gaps by replay. Reconcile uncertain external effects before any repeat.

[review S1-19] Use this contract for every Core and Multi-entity command through forms, API, MCP and jobs. Authorise the principal and delegation before lookup and again before commit or returning saved data. Bind the idempotency key to tenant, entity, operation and canonical request digest including expected versions and explicit choices. Same key and body returns the saved outcome or job handle. Changed body gives a conflict. After timeout look up or retry that key.

[review S1-19] Persist a unique source identity separately, scoped to tenant, books, source namespace, immutable source ID and event kind with occurrence ID for repeatable actions. Map channel aliases to it. The initial posting slot survives document edits, rule upgrades, cancellation and key expiry. A correction names the predecessor and has its own occurrence. Enforce unique child effects by event and stable effect slot. Changed facts for an occupied slot return a diff and correction link. Similar bills use the ordinary duplicate check.

## Business events

An event is a typed, versioned fact with amounts labelled by **role**, never by account.

~~~json
{
  "source_namespace": "billing",
  "source_id": "billing:invoice:42",
  "event_type": "sales.invoice.posted",
  "schema_version": 3,
  "entity": "ent_acme",
  "branch": "br_mysuru",
  "business_date": "2026-12-26",
  "party": "cus_1042",
  "currency": "INR",
  "lines": [
    {"income_category": "room_revenue", "net_revenue": "8000.00", "taxable_value": "8000.00", "tax_class": "accommodation", "dimensions": {"department": "rooms"}}
  ],
  "totals": {"round_off": "0.00"},
  "idempotency_key": "inv-MYS-2612-0042"
}
~~~

Event types are grouped by source:

| Family | Examples |
|---|---|
| Sales | invoice posted, credit note posted, advance received, receipt allocated, write-off |
| Purchases | bill posted, debit note posted, advance paid, payment made |
| Expenses | expense claim approved, reimbursement paid, petty cash spent |
| Banking | transfer between accounts, bank charge, interest, cheque deposited, cheque bounced |
| Payroll | payroll run finalised, statutory dues paid, provision booked |
| Assets | acquired, capitalised, depreciation run, disposed, impaired |
| Loans | disbursed, instalment paid, interest accrued |
| Period | accrual, prepayment release, revaluation, closing transfer |
| Group | inter-branch transfer, inter-company charge, allocation run, elimination |
| External sub-ledgers | daily sales summary, stock valuation movement, settlement report from a marketplace or payment gateway |
| Manual | journal voucher (the only event whose lines name accounts directly) |

The full list with entries is in the [posting-rule catalogue](/core/posting-rule-catalogue/).

[core] In [summary mode](/modules/point-of-sale/#per-bill-or-per-shift-summary) the shift groups sealed balanced batches. Each batch is a posting document. A late bill enters a linked supplement with its own batch identity. Use one primary sales journal per summary and link any distinct derived effects. [decision POS-1] [review S1-128]

## Posting rules

A rule says: for this event type, under these conditions, produce these lines.

~~~yaml
rule: sales_invoice_standard
event: sales.invoice.posted
valid_from: 2017-07-01
when: { supply_type: [taxable, exempt, nil_rated] }
lines:
  - role: receivable          # one line for the invoice total
    side: debit
    amount: grand_total
    party: event.party
    open_item: { create: true, due: payment_terms }
  - role: revenue             # one line per invoice line
    side: credit
    amount: line.net_revenue
    for_each: lines
    dimensions: line.dimensions
  - role: output_tax          # one line per tax component the tax engine produced
    side: credit
    amount: tax.amount
    for_each: tax_lines
    registration: resolved.gstin
  - role: round_off
    side: auto
    amount: totals.round_off
    skip_if_zero: true
~~~

[review S1-21] The source ID identifies the invoice across retries. Parse wire money as exact decimals, including decimal strings. This simple template assumes no other charges, withholding or advances. Use earned consideration for revenue and post separate charges, deferrals and deductions through the applicable catalogue variant. A positive sales rounding increase credits round-off once.

Rules are data. They are effective-dated, versioned and shipped in packs:

| Pack | Contains | Who can change it |
|---|---|---|
| Base | Country-neutral rules: receivable, payable, bank, asset, accrual patterns | Platform |
| Country pack (India) | GST, TDS, TCS, statutory payroll lines, round-off conventions | Platform |
| [pack] Industry profile | Select account roles, dimensions and statement formats for existing operations | Platform defaults and entity settings |
| Tenant overrides | Additions at declared extension points: extra lines, different roles, custom events | Tenant |

## Account determination

A rule line names a **role**; a decision table maps the role to an account for the facts at hand. The most specific matching row wins.

| Role | Keyed by (most specific first) | Example result |
|---|---|---|
| `receivable` | party, party group, entity | Trade receivables |
| `revenue` | income category and branch, income category, entity default | Room revenue |
| `output_tax.cgst` | registration | Output CGST, Karnataka |
| `expense` | expense category and department, expense category | Repairs and maintenance |
| `payable` | party, party group, entity | Trade payables |
| `tds_payable` | withholding category, TAN | TDS payable, contractors |
| `round_off` | entity | Rounding difference |
| `interbranch` | counter-branch | Due to or from Pune warehouse |

Templates fill these tables at setup, so a new entity posts correctly on day one. Later changes are ordinary configuration with [impact preview](/core/configuration-model/#change-safely).

For `receivable` and `payable` the chain is party, then the party's group, then the entity default. If the party already has posted lines in a currency and the chosen account is missing or has another account currency, the engine must use the account on the party's most recent posted line, and failing that the entity default of the same account class. Unless the entity has set the [second-currency check](/core/dimensions-and-books/#one-currency-per-party) to stop, these currency tests are made per party and currency [decision CORE-2] [decision SWEEP-R3-6]. The line explanation records any such replacement [gap GL-A-038]. If no account results, the line goes to the unassigned postings account, as below [decision CORE-15]

[review S1-22] Restrict history to this tenant, entity, role, control subtype and currency, ordered by committed sequence then ordinal. Exclude holding accounts. Pin the chosen line. For tied mappings show alternatives, default to unassigned and raise an exception. On unresolved templates accept a pending event with editable balanced manual proposal. Never infer sides from a missing template.

This applies to every role. Every chart has an **unassigned postings** account. When a posting rule cannot resolve an account, the line posts to the entity's unassigned postings account, the journal is marked, and an exception is raised. An exception is an item on a list that someone must look at and clear. The event is not refused for that reason. [decision CORE-15]

A receivable or payable line that lands on the unassigned postings account has no open item. Reassigning it is a correction journal, which creates the [open item](/core/open-items/) with the original document date and due date. [decision CORE-15]

Where an entity requires a cost centre and a line has none, the posting is not stopped: the line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15].

An account for a tax role, whether from the tax configuration or a manual override, must be a postable account of the same entity that is not a receivable or payable control account, and a cost centre on the line must belong to the same entity. Save an incomplete mapping with a warning. Enforce access isolation and expose only permitted candidates. At posting, a tax role account that is missing, is in the wrong currency or breaks these account tests does not stop the event: the line posts to the unassigned postings account and an exception naming the account is raised. The same holds for an exchange gain or loss account that is missing or in the wrong currency. The posting still refuses a cost centre of another entity [gap GL-A-060] [decision SWEEP-R3-10] [review S1-22]

## Properties the engine guarantees

| Property | Meaning | Why it matters |
|---|---|---|
| Deterministic | Same event, same rule versions, same configuration on the business date and same rate table give the same journal. An outside exchange rate provider only loads that table and is never called while posting [decision CORE-1] | Reproducible audits and tests |
| Explainable | Each line records the rule, the role, the table row that chose the account, and the tax determination trace | "Why was this posted here?" has an exact answer |
| Simulable | `simulate(event)` returns the journal, tax and validations without posting | User previews, agent dry-runs, what-if analysis |
| Atomic | The document state change and the journal commit together. Every other effect of submission, including usage counters, loyalty points and order updates, commits in that same transaction or not at all [gap GD-C-008] | Every posted financial effect has a source and one committed result. Nonfinancial or all-zero results retain evidence without money lines. Claim every bill in exactly one sealed posting batch, including late supplements [decision POS-1] [review S1-128] |
| Idempotent | A retried event returns the first result. A limited-use counter, such as coupon use, must be enforced by a database constraint, never by reading and then writing. Excess use warns and is counted under the same lock, a retry does not count twice, and cancellation gives back one use, never below zero [gap GD-C-031] [review S1-23] | Safe integrations |
| Replaceable | `reverse_and_repost` keeps original economic facts, tax, rates and settlement shares. Apply only the chosen coding changes under current controls (see [Reverse-and-repost](#reverse-and-repost)) [review S1-128] | Fixing a wrong mapping without manual journals |

## Testing rules

Each pack ships **golden cases**: an event and the journal it must produce. They run:

- before a pack release,
- when a tenant changes an override (their overrides against the pack's cases, plus their own),
- as dated regression tests: exercise both sides of a change with affected and unaffected transactions. [review S1-128]

A tenant can add its own cases from real documents with one action: "this journal is correct, keep it so".

## External sub-ledgers

Inventory, point-of-sale, manufacturing, payroll and asset events come from the [first-party modules](/modules/module-contract/) or from an external system through a feed. Hotel property management, pharmacy and marketplace systems that a business keeps stay outside this platform. External systems send these events:

| Feed | Typical event content | Resulting journal |
|---|---|---|
| Daily sales summary from POS or PMS | Sales by income category and tax rate, discounts, tender-wise collections, tips, settlement in transit | Dr cash, card and UPI clearing accounts; Cr revenue by category; Cr output tax |
| Stock valuation movement | Value of receipts, issues and adjustments by stock category and branch | Dr or Cr inventory; Cr or Dr goods received not billed, cost of goods sold, adjustment accounts |
| Marketplace or gateway settlement | Gross sales, commission, fees, tax on fees, TCS, TDS, net paid | Clears matched receivables into bank or payout in transit, commission expense, input tax, tax credits receivable [review S1-128] |
| Payroll register | Earnings, deductions, employer contributions by cost centre | Salary expense, statutory payables, net pay payable |

Details and contracts are in [External sub-ledgers](/core/external-subledgers/).

## Detailed rules

Every setting named below is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited. [decision CORE-7]

### Canonical journal

Before the balance test the engine must normalise the lines in this order, so that the same input gives the same journal [gap GL-A-011]

1. Round each line to the minor units of its currency.
2. Move a negative amount to the opposite side.
3. Merge lines with an equal merge key, adding their functional, transaction and account amounts. The merged line keeps the position of the first, the explanation of each and the link to each document line [decision CORE-5].
4. Net debit against credit only where the posting rule asks for it: lines that differ only in side leave the difference on the larger side, and equal amounts cancel.
5. [review S1-24] Move zero-functional detail to the source document and the [linked currency register](/core/ledger-kernel/#linked-currency-register). Net only if all currency signs are compatible and every amount and allocation can be recovered. Include both rates, asset, lot, settlement and split IDs in the merge comparison. Preserve contributing amounts and explanations even for offsets.

The merge key is side, account, party, branch, registration, every enabled dimension (including cost centre and project), open item or settlement reference, due date, tax reference, line role, transaction currency, account currency, rate and source document line. A missing value matches only a missing value. A rule line may opt out of merging [gap GL-C-023]

Merging lines from different document lines is an entity setting, off by default. By default the source document line is part of the merge key, so there is one journal line per document line, for simple drill-back. With the setting on, the source document line is left out of the key, so lines that match on everything else are merged. The link from each document line to its journal line is kept either way. [decision CORE-5]

A reversal copies the stored lines and is not normalised again. [gap GL-A-011]

### Round-off and conversion residue

- The ledger has no tolerance (K1), so before commit the engine must turn a functional residue of at least one minor unit into an explicit `round_off` line, only up to a named bound for the document type (a setting; default five minor units for journals and payments and half of one currency unit for other documents) [gap GL-B-001]. For a larger difference, the user may choose to place it on a line to the unassigned postings account, with a reason; an API caller may ask for the same. The journal still balances. Without that choice the journal is returned for correction, naming the document and the signed amount [decision SWEEP-R3-9]. This includes a manual journal: a difference within the bound is posted as an explicit round-off line [decision CORE-14]
- On a payment in a foreign currency, the engine must compute the difference left by converting the allocations, deductions and taxes one by one, round it to the functional currency's minor units and post any non-zero result, of either sign, as a `round_off` line with the reason "currency conversion". Prove the difference from stored component conversions after realised exchange. Apply the same bound and explicit unassigned choice as above [gap GL-A-014] [review S1-25]

### Exchange rates

When a rate is needed and the document does not fix one, the engine must find it for the required rate type, using the document date, or the posting date if there is none. Between equal currencies the rate is 1. Otherwise the lookup order, rate side, maximum age and fallbacks are those of [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate). A zero or negative rate is refused, because no amount can be worked out from it [decision SWEEP-R3-7]. A rate of exactly 1 between different currencies is a check at level warn, unless the rate table or a peg gives 1 [decision SWEEP-R3-7]. Group reporting amounts are not converted at posting. [gap GL-A-012]

The engine never calls an outside rate provider while posting. The provider only loads the rate table, so posting gives the same journal every time. A missing rate never stops a posting. The one wait is the last row below [decision CORE-1]

| Who is posting or running | When the rate table has no rate within the age limit |
|---|---|
| A person | They are asked for a rate, naming both currencies and the date. The rate they give is accepted and stored [decision CORE-1] |
| Unattended: API, agent or batch | The latest earlier rate is used, the journal is marked "rate provisional" and an exception is raised [decision CORE-1] |
| Unattended, and no usable quote on or before the required date [review S1-129] | The document is accepted and kept in the state "[awaiting rate](/core/documents/#lifecycle)", an exception is raised, and it resumes automatically under the document revalidation rules. Zero or 1 is never assumed [decision CORE-1] |
| Group translation run: no rate for the period, but an earlier one exists | The latest earlier rate is used, the result is marked provisional and an exception is raised [decision CORE-1] |
| Group translation run: an entity's currency has no applicable current or earlier rate [review S1-129] | The run completes for the other entities. That entity is left out and marked "awaiting rate", and an exception is raised [decision CORE-1] |

The maximum rate age is a check at level warn [decision CORE-1]

### Reverse-and-repost

- Reverse-and-repost must obey every current control (period locks, dimension checks and budget checks), testing each document separately when requested and again when run. A deactivated or frozen account does not stop it, because reversals and corrections always post [decision SWEEP-R3-5]. The dimension checks have the outcomes in [dimension checks](/core/ledger-kernel/#dimension-checks-k8) [decision SWEEP-R3-8]. The reversal and the new journal both request the original posting date subject to K5 [gap GL-A-022] [review S1-26]
- [review S1-26] Warn on a recognition schedule. Carry unchanged recognised amounts and remaining slices across a coding change or atomically reverse affected recognitions and replace the schedule with linked deltas [gap GD-A-006]
- A coding correction keeps the document's payments allocated: in the same transaction, its settlements move to the new journal. A true cancellation still releases them ([settlement](/core/open-items/#settlement)) [decision CORE-3]
- Document lines must keep a stable identifier across versions, and changes are detected by that identifier, never by row position, so added, removed and moved lines are all seen [gap GD-C-026]
- A bulk run pages a stable manifest (default 50 per page) of documents, each posted, listed once and of a type that [may be reposted](/core/documents/#correcting-the-coding-of-a-posted-document) (an entity setting). Only a user holding the repost permission may start it [gap GL-A-021] [review S1-26]

| Item outcome | Meaning |
|---|---|
| Reposted | Reversal, new journal and the move of settlements committed together [decision CORE-3] |
| Skipped | Document was cancelled before its turn; nothing posted |
| Failed | Refused; the reason is kept and the existing journal stands |

The run is Completed when every item is Reposted or Skipped, Failed when none is, and Partially completed otherwise. [gap GL-A-021] Each document is the unit that succeeds or fails by default. The caller may ask for all-or-nothing for a batch, as for other [runs](#runs-that-post-many-journals). [decision CORE-11]

### Runs that post many journals

In a run over many items, such as recognition, depreciation, bulk allocation or bulk reposting, each item is the unit by default: it commits or rolls back on its own, and one failure does not hold back or undo the rest. The caller may ask for all-or-nothing for a batch: then every item in the batch commits, or none does [decision CORE-11]. The run must record every outcome and, when resumed, process only the items not yet done [gap GL-C-055]

[review S1-26] Persist the ordered manifest, expected versions and stable per-item keys before processing. Save committed outcomes with effects. For an atomic batch stage proposals and commit once across the whole batch, never per page. On rollback report all uncommitted items as such. Recheck access on resume.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| POS-01 | Versioned event schemas with amounts labelled by role | P0 |
| POS-02 | [core] Dated base and jurisdiction rules with published [pack] role bindings and scoped tenant overrides | P0 |
| POS-03 | Account determination by decision tables with most-specific-wins | P0 |
| POS-04 | Simulation endpoint returning journal, tax trace and validations | P0 |
| POS-05 | Per-line explanation stored with the journal | P0 |
| POS-06 | Reverse-and-repost under K5 [review S1-128] | P1 |
| POS-07 | Golden-case test harness for packs and tenant overrides | P0 |
| POS-08 | External sub-ledger events through the same engine | P0 |
| POS-09 | Structured errors with fix hints when the kernel refuses a journal | P0 |
