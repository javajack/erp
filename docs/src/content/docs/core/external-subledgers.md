---
title: "External sub-ledgers"
description: "How outside inventory, point-of-sale, property management, e-commerce and payroll systems feed accounting; first-party modules use the same posting contract."
sidebar:
  order: 10
---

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
3. **Correctable.** A corrected message for the same key produces a reversal and a new journal, with both retained.
4. **Balanced at the source boundary.** A feed declares control totals; the inbox refuses a message whose parts do not add up.
5. **Reconcilable.** Each feed type has a matching reconciliation that proves the money arrived.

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

Result: one journal per summary. Collections go to **clearing accounts** per tender; the bank reconciliation later clears them against actual settlements.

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

### Settlement report

For marketplaces, food aggregators, payment gateways and card acquirers.

| Section | Fields |
|---|---|
| Per settlement | Period covered, orders or transactions included, gross amount |
| Deductions | Commission, fixed fees, shipping, advertising, penalties, tax on fees, tax collected or deducted at source by the operator |
| Adjustments | Returns, chargebacks, reserves held and released |
| Net | Amount remitted, bank reference, date |

Result: clears the receivable from the operator; books fees as expense with input tax; books tax credits receivable; leaves the net amount to match the bank line.

### Payroll register

| Section | Fields |
|---|---|
| Per run | Entity, period, pay date |
| Per cost centre and branch | Earnings by component, employee deductions by component, employer contributions by component |
| Liabilities | Net pay, each statutory due, loan recoveries, reimbursements |

Result: one journal per run with dimension splits. Statutory dues appear as payables under the right registration and feed the compliance calendar.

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
