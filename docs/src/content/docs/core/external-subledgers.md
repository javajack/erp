---
title: "External sub-ledgers"
description: "How outside inventory, point-of-sale, property management, e-commerce and payroll systems feed accounting; first-party modules use the same posting contract."
sidebar:
  order: 10
---

[core] Intake and reconciliation. [pack] Column names and tolerances use [published mappings](/product/layer-map/).

Feeds are the path for a business that keeps an outside stock, till, payroll or other operational system. The platform's [first-party modules](/modules/module-contract/) use the same posting contract, and for each value stream of an entity, at each branch, only one of the two is the source in a period. The source may differ by branch; one source for the whole entity is the default. [decision MC-4]

Inventory and operational processes differ so much between a pharmacy, a hotel and a factory that none of them is built into the kernel. The kernel instead acts as an **accounting hub**: [first-party modules](/modules/module-contract/) or external operational systems own their detail and send accounting events; the hub posts, reconciles and reports.

## The contract

~~~mermaid
flowchart LR
  subgraph Ops[Operational systems the business already runs]
    POS[Point of sale]
    PMS[Hotel or clinic management]
    INV[Inventory or warehouse]
    ECOM[Marketplace and web store]
    PG[Payment gateway]
    PAY[Payroll]
  end
  Ops -->|events over API, file or connector| IN[Inbox<br/>validate, de-duplicate, hold]
  IN --> PE[Posting engine]
  PE --> L[(Ledger)]
  L --> REC[Reconciliation<br/>feed totals versus ledger versus bank]
  REC -->|exceptions| Q[Review queue]
~~~

Every feed follows the same five rules:

1. **Summaries or documents, the source chooses.** A POS may send each bill or one summary per shift; both post correctly.
2. **Idempotent.** Each message carries the source system, a source key and a version. Resending replaces nothing and duplicates nothing.
3. **Correctable.** Link the corrected version to the prior effect. Apply a signed delta or reverse and replace once. Evidence-only changes need no journal.
4. **Balanced at the source boundary.** A feed declares control totals; the inbox refuses to post a message whose parts do not add up to its own control totals, because an event must be counted from workable figures (a firm point). The message is kept as evidence with a discrepancy preview, and a corrected message or a person's correction lets it post. A person's correction may place an unexplained difference on the unassigned postings account as an explicit line, with a reason. No feed or unattended job may do that by itself. [review S1-99] [decision OPUS-15]
5. **Reconcilable.** Each feed type has a matching reconciliation that proves the money arrived.

[review S1-99] Apply the [command contract](/core/posting-engine/#command-contract). Pin tenant, entity, branch, stream, source instance, session, timezone, coverage interval, record IDs, currency, schema, mapping version, payload digest and predecessor. Atomically reserve coverage and component IDs against native, detailed and summary postings. When a summary owns the slot, details enrich it only. With unclear coverage keep evidence pending attribution. Corrections replace only the expected head. Replayed versions return prior outcomes, changed bytes under one version raise a conflict and out-of-order versions wait for their predecessor.

Stage large files in resumable chunks. Verify manifest counts and totals before promoting a complete session. Advance the contiguous source cursor with the durable inbox outcome. List gaps, rejected rows and expected but missing days. Change source ownership by dated cutover and retain prior IDs on subsequent adjustments.

## Standard feeds

### Daily sales summary

For retail, restaurants, hotels, clinics, salons and any counter business.

| Section | Fields |
|---|---|
| Header | Branch, business date, shift, source system, document number range used |
| Sales | Per income category and tax class: taxable value, each tax component, exempt value |
| Reductions | Discounts, complimentary items, returns, voids |
| Collections | Per tender: cash, each card acquirer, each UPI provider, wallets, credit to named customers, redemption of advances and gift vouchers |
| Other | Tips, service charge, round-off, cash over or short, paid-outs from the till |
| B2B documents | Invoices issued to registered customers, listed individually for tax reporting |

[review S1-100] Post one summary with bill links. Debit till for cash, clearing for electronic tenders, AR for credit and the relevant liability for redemptions. Credit sales and tax once, with tips due to staff as a payable. B2B detail included in the totals has no second sale.

[review S1-100] By collector, terminal and shift reconcile opening float + cash received + paid-in less refunds, expenses and handovers to counted cash. Record dual handover evidence, deposit and shortage separately. Show daily owner exceptions for voids after receipt, backdating, discounts, gaps, unmatched occupancy or meter evidence and overdue hand-ins. Flag absent independent feeds. Ask for a reason when client funds are affected.

### Stock valuation movement

| Section | Fields |
|---|---|
| Header | Branch or warehouse, period, valuation method used by the source |
| Movements by stock category | Receipts against supplier documents, issues to cost of sales, transfers out and in, production consumption and output, adjustments (damage, expiry, shrinkage, count differences), revaluation |
| Closing | Closing value by category, for cross-check |

Result: journals between inventory, goods received not billed, cost of goods sold, work in progress and adjustment accounts. The hub checks that opening value plus movements equals the closing value sent.

A business with no stock system and without the [inventory module](/modules/inventory/) can instead post **periodic inventory**: purchases expense through the year and a closing-stock entry at period end from a counted or estimated value.

An entity that runs the inventory module may choose perpetual accounting (the default) or periodic accounting. [decision INV-7]

A stock transfer may run between a branch that runs the module and a branch on a stock feed. The feed reports its side: the receipt of goods the module branch issued, or the issue of goods the module branch will receive. The value stays in stock in transit until the other side arrives. See [transfers between a module branch and a feed branch](/modules/module-contract/#transfers-between-a-module-branch-and-a-feed-branch). [decision MC-4]

[review S1-101] Produce a custody statement by owner, processor, challan, lot, unit, weight or purity. Show opening, dispatch, partial receipts, scrap, agreed loss, counts, closing and overdue differences. Preserve external ownership. Reconcile cost separately. A valuation reply to an already booked bill carries its effect ID and posts only an incremental change.

### Settlement report

For marketplaces, food aggregators, payment gateways and card acquirers.

| Section | Fields |
|---|---|
| Per settlement | Period covered, orders or transactions included, gross amount |
| Deductions | Commission, fixed fees, shipping, advertising, penalties, tax on fees, tax collected or deducted at source by the operator |
| Adjustments | Returns, chargebacks, reserves held and released |
| Net | Amount remitted, bank reference, date |

[review S1-102] [core] Use [settlement matching](#settlement-matching) for statement components, deductions and bank evidence across providers.

### Payroll register

| Section | Fields |
|---|---|
| Per run | Entity, period, pay date |
| Per cost centre and branch | Earnings by component, employee deductions by component, employer contributions by component |
| Liabilities | Net pay, each statutory due, loan recoveries, reimbursements |

[review S1-103] Link the register to employee detail or a protected reconciliation reference, establishment, work state, wage period, actual payment dates and component bases. Reconcile gross plus claims less deductions and recoveries to net cash. Keep employer cost separate. Follow J104 to J107 and J211, projecting ordinary salary withholding until payment (`R-SIT-002`).

[review S1-103] The four labour codes were announced effective 21 November 2025 with transitional continuity (`R-SLC-001`). Select the applicable provision, scheme, State rules and dates separately. Warn on missing coverage and preserve submitted values and source version.

### Purchase and expense documents from other systems

Procurement or inventory systems may send supplier bills they have already matched to receipts. These arrive as **proposed purchase bills** with evidence attached and flow through normal approval.

## Connectors

| Route | Use |
|---|---|
| REST API and webhooks | Systems that can call out |
| MCP tools | Agents operating another system on the user's behalf |
| File drop (CSV, spreadsheet, JSON) with mapping templates | Legacy systems and daily exports |
| E-mail inbox | Settlement statements and reports sent as attachments |
| Prebuilt connectors | Popular Indian POS, PMS, marketplace and gateway products; prioritised by the [use-case research](/evidence/business-types/) |

A **mapping** converts the source vocabulary (their tender codes, their categories) to the platform's income categories, tax classes and payment methods. Mappings are configuration: versioned, testable with sample files, and explainable.

## Reconciliation built on feeds

| Check | Compares | Exception |
|---|---|---|
| Sales to tax | Sum of feed sales by registration and period with tax return data | Sales missing from the return or the reverse |
| Tender to bank | Clearing account per tender with bank settlement lines | Short settlement, missing day, unexplained fee |
| Stock to ledger | Closing value sent by the stock system with the inventory accounts | Difference by category |
| Operator to books | Marketplace statement totals with receivable movements | Orders not settled after the expected days |
| Payroll to payments | Net pay and dues with bank debits | Unpaid or overpaid components |

## Detailed rules

- The stock-to-ledger check also runs at year-end close, with its tolerance, confirmation and closing statement; see [stock agreement before year-end](/workflows/period-close/#stock-agreement-before-year-end). [gap GL-A-032] It is a check at level ask for a reason by default, not a gate. An entity may raise or lower it. A user who gives a reason can go on with the close, and the override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-10]
- A daily sales summary must carry the source system's session identifier. The inbox accepts one summary per source system and session: a second one under a different source key is refused, naming the message already accepted. A new version under the same key is a correction. The test is enforced by a uniqueness constraint, so two messages arriving together cannot both post. [gap GD-C-032] This stays a refusal because a second summary would post the same session twice; a correction is sent as a new version of the first summary. [decision SWEEP-R2-9]
- Approved billable time arrives from the [fixed assets and projects module](/modules/assets-and-projects/) or as a feed: each entry carries project, customer (may be blank), start and end, hours, amount and currency, and is billed under the [billable time rules](/workflows/sales-and-receivables/#billable-time), once only. [gap GD-A-013]
- For each stock line of a purchase bill, the platform sends the stock system (the [inventory module](/modules/inventory/), or an external one through its feed) the line's cost (net plus capitalised amounts) with a reference to the bill line, as set out in [landed cost and capitalised tax](/workflows/purchases-and-payables/#landed-cost-and-capitalised-tax). Cancelling the bill sends the reversal. [gap GD-A-036]

## Settlement matching

[core] EXT-01 to EXT-03 and EXT-07 use [OPN-02 allocation limits](/core/open-items/#allocation-limits), [BNK-02 and BNK-05](/workflows/banking-and-cash/) and [J005, J026 to J030 and J055](/core/posting-rule-catalogue/#settlement-and-custody-variants). Marketplace, restaurant, hotel, insurance, export, government supply, fuel and lender statements share one matcher.

1. [core] Stage a manifest by provider account, entity, stream, period, session, schema and digest. Record statement revision, currency, opening, reported net and closing. Retain raw rows. Map each to an original order or wallet event, effect type, signed amount, occurrence and optional prior effect. Pin the sign map. Distinguish two same-kind fees by provider occurrence or reviewed source reference. A payout ID, row position or file name alone cannot identify an economic effect. Cross-link manual rescue orders to later feed aliases.
2. [core] Progress received → mapped → proposed → partially allocated → reconciled. Track disputes, prior decisions, corrections and bank confirmation independently per share. Compare campaign terms, effective intervals, pause request and confirmed pause, fee basis and permitted variance. Warn on missing keys, ambiguous duplicates, sign changes, unmatched totals and unproved charges. Keep ambiguous observations pending with a manual identification option. Ask for a reason on diverted funds or lender exposure.
3. [core] Match explicit references first. Rank remaining candidates by party, currency, gross, date and open amount. Compare sales less returns, fees, fee tax, evidenced deductions and new reserves plus releases and signed corrections with reported net. Reconcile opening plus movements less payments to closing. Retain residuals by age and owner. Allocate many to many under one version check. Link a correction to the original occurrence and post only its delta.
4. [core] The payout screen shows contract, source lines, matched bills, claims, outstanding reserves and dated bank legs. Use J005.1 for card advice before bank confirmation, J027.1 for a billed fee, J027.2 for a disputed debit, J028.1 for transit, J028.2 for negative carry and J028.3 for independent chargebacks. Confirm against the existing bank leg first. A reserve release uses J029. Undo by linked compensation and reopen dependent shares. Example, gross 1,180 less fees 118, tax assets 6 and reserve 50 leaves 1,006 in transit. Bank 1,000 leaves 6 in transit.
5. [core] For wallet rows keep pending, booked, reversed and disputed status, usage shares and refund links. Compare provider opening plus top-ups and refunds less confirmed debits with closing under J067.1. For pooled remittances and scrolls keep separate bank, declaration, tax and issuer checks with dated evidence lists per bank. A matched bank credit never closes an external case by itself.

[core] Use the [operation contract](/product/layer-map/#operation-contract) for the following routes and tools. POST `feeds/settlements` / `feeds.submit_settlement` accepts manifest and rows and returns row results, proposal and unresolved occurrences. GET `settlements/{id}/bridge` / `analyse.explain_settlement` reads the cut. POST `settlements/{id}:allocate` / `post.settle_open_items` takes action, linked shares and versions and returns effective allocations, entries and residuals. An allocation emits `allocation.recorded` and its undo `allocation.reversed`, whatever screen, feed or sector it came from. A wallet statement is a settlement feed of kind wallet. POST `feeds/statements` / `feeds.submit_statement` stages bank statement rows and issuer evidence rows for matching and posts nothing by itself. Every accepted feed session emits `feed.received` with its stream. The Bank job proposes on import and rechecks ageing daily. It escalates uncertain matches to the accountant. No job invents a bank outcome.

[pack] Supply column and sign maps, alias formats, campaign terms, tolerances, bank checklists, dispute templates and payout reports.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| EXT-01 | Inbox with schema validation, control totals, idempotency and correction by replacement | P0 |
| EXT-02 | Daily sales summary feed with tender clearing accounts | P0 |
| EXT-03 | Settlement report feed for marketplaces, aggregators and gateways | P0 |
| EXT-04 | Stock valuation movement feed and the periodic-inventory alternative | P0 |
| EXT-05 | Payroll register feed | P0 |
| EXT-06 | Mapping templates with test files | P0 |
| EXT-07 | Feed-specific reconciliations with exception queue | P1 |
| EXT-08 | File-drop and e-mail routes in addition to API | P1 |

## Open questions from review

[review S1-103] Which State and establishment-specific rules and saved schemes apply to each wage component at the review date? Which external providers support stable constituent IDs and authoritative remittance evidence? No live connector or complete State matrix was verified. A status table of final State labour code rules at 28 December 2026 is recorded as secondary evidence (`S-LIT-059`) [review L2-083].
