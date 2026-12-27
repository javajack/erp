---
title: "How modules attach to the kernel"
description: "The binding contract between first-party modules and the kernel: two ledgers, events, back-dating, single source and shared masters."
sidebar:
  order: 1
---

First-party modules are optional parts of the product, built on the same kernel as the books. They replace the outside stock, till, production, payroll and asset systems a business would otherwise need. The [feed path](/core/external-subledgers/) stays for a business that keeps such a system.

What each module does is defined by the [domain specifications](/domain-specs/). Those pages describe how a mature open-source ERP behaves. This page says how a module attaches to our kernel. Where the two disagree, this page wins.

## What the kernel provides

| Kernel part | What it does | Defined in |
|---|---|---|
| General ledger | Money. Balanced, append-only journals | [Ledger kernel](/core/ledger-kernel/) |
| Stock ledger | Quantity and value by item, location, batch and serial. Append-only | This page |
| Posting engine | Turns business events into ledger entries by versioned rules | [Posting engine](/core/posting-engine/), [catalogue](/core/posting-rule-catalogue/) |
| Document engine | Lifecycle, numbering, lineage, proposals, approvals, attachments | [Documents](/core/documents/) |
| Tax engine | The only place tax is computed | [Tax engine](/core/tax-engine/) |
| Shared masters | Party, item, tax code, unit, dimension, organisation, location | [Master data](/core/master-data/) |
| Rule packs | Dated statutory rates, thresholds, due dates and posting rules | [Rule packs](/adaptability/rule-packs/) |
| Operation registry | One definition per action, giving REST, MCP and forms | [Principles](/ai/principles/), [API design](/ai/api-design/) |

## The contract

| Clause | Rule |
|---|---|
| C1 | A module owns its masters, documents and sub-ledgers. It never writes ledger lines. It sends business events to the posting engine, which produces ledger entries from versioned posting rules. Every event carries an idempotency key, and a retried event does not post twice |
| C2 | The kernel has two append-only ledgers: the general ledger (money) and the stock ledger (quantity and value). No posted row in either is ever updated or deleted. A correction is a reversal or an adjustment entry |
| C3 | A back-dated stock movement never rewrites later movements. The engine posts valuation adjustment entries |
| C4 | Every module sub-ledger reconciles to named control accounts. Each module supplies a reconciliation report and a close checklist item |
| C5 | Shared masters live in the core. A module extends a shared master with its own fields and never keeps a second copy |
| C6 | Module documents use the core document engine. A module may add sub-states but does not invent states the engine already has |
| C7 | Tax is computed only by the tax engine. A module passes facts and stores the tax lines returned |
| C8 | A module is enabled per legal entity, with dependencies. For each value stream, exactly one source is authoritative on any business date: the module or an external feed [decision SWEEP-R1-6]. The source is chosen per entity, stream and branch; per entity is the default [decision MC-4] |
| C9 | Every module action is an operation in the operation registry, with preview before commit and structured errors |
| C10 | Statutory rates, thresholds and due dates come from dated rule packs, never from module code or settings |
| C11 | The domain specification is adopted by reference, stating what is adopted, adopted with a change and not adopted |

## What a module must and must not do

| A module must | A module must not |
|---|---|
| Send typed, versioned events with facts and an idempotency key | Write, change or delete a ledger row |
| Keep its sub-ledger reconcilable to named control accounts | Keep its own stock ledger, journal or balance that the books must be matched to by hand |
| Use the document engine for lifecycle, numbering, lineage and approval | Allocate legal numbers (except from a block the document engine has [reserved for an offline device](/core/documents/#numbering)) or run approvals itself |
| Extend shared masters | Copy a party, item, unit, tax code or location |
| Pass facts to the tax engine and store the returned lines | Compute or recompute tax |
| Read statutory values from the pack in force on the business date | Hold a rate, threshold or due date in code or a setting |
| Register every action as an operation with preview | Offer a screen-only or script-only action |

## Layers

~~~mermaid
flowchart TB
  SP["Sector packs: configuration, rules and documents on top of modules"]
  subgraph MOD["First-party modules (optional, per legal entity)"]
    M["Inventory, selling and buying, point of sale, manufacturing, payroll and HR, fixed assets, projects"]
  end
  subgraph KER["Kernel (always present)"]
    DOC["Document engine"]
    PE["Posting engine"]
    TAX["Tax engine"]
    SL[("Stock ledger")]
    GL[("General ledger")]
    SH["Shared masters, rule packs, operation registry"]
  end
  EXT["Outside systems"]
  SP --> M
  M --> DOC
  M --> TAX
  M -->|"business events"| PE
  PE --> SL
  PE --> GL
  M --> SH
  EXT -->|"feeds, same posting contract"| PE
~~~

[Sector packs](/sectors/) add the needs of an industry. A sector pack uses the modules and the kernel through the same operations and events. It gets no private way into a ledger.

## Module dependency map

An arrow points from a module to one that builds on it. A solid arrow is required. A dotted arrow is used when both are enabled.

~~~mermaid
flowchart LR
  CORE["Core and kernel"] --> INV["Inventory"]
  CORE --> TRD["Selling and buying"]
  CORE --> POS["Point of sale"]
  CORE --> PAY["Payroll and HR"]
  CORE --> AST["Fixed assets"]
  CORE --> PRJ["Projects"]
  INV --> MFG["Manufacturing"]
  TRD -.-> POS
  INV -.-> TRD
  INV -.-> POS
  INV -.-> AST
  TRD -.-> AST
  INV -.-> PRJ
  TRD -.-> PRJ
  TRD -.-> MFG
  PAY -.-> AST
  PAY -.-> PRJ
  AST -.-> PAY
  PRJ -.-> PAY
  PAY -.-> MFG
  MFG --> SEC["Sector packs"]
  POS --> SEC
~~~

| Module | Requires | Uses when enabled | Page |
|---|---|---|---|
| Inventory | Core | None | [Inventory](/modules/inventory/) |
| Selling and buying | Core | Inventory, for stocked goods | [Selling and buying](/modules/trade/) |
| Point of sale | Core | Selling and buying, for orders, price rules and schemes; inventory, for stocked goods [decision MC-5] | [Point of sale](/modules/point-of-sale/) |
| Manufacturing | Inventory | Payroll, for labour cost; selling and buying, for job work and order demand | [Manufacturing](/modules/manufacturing/) |
| Payroll and HR | Core | Projects, for timesheets; fixed assets, for assets held by a leaver. They are separate switches [decision AST-5] | [Payroll and HR](/modules/payroll-and-hr/) |
| Fixed assets | Core | Inventory, selling and buying, payroll [decision AST-5] | [Fixed assets and projects](/modules/assets-and-projects/) |
| Projects | Core | Inventory, selling and buying, payroll [decision AST-5] | [Fixed assets and projects](/modules/assets-and-projects/) |

Fixed assets and projects are two separate module switches. Either may be on without the other. [decision AST-5]

Point of sale works without selling and buying. A counter bill is the core sales invoice. Orders, price rules and schemes come only when selling and buying is on. [decision MC-5]

A sector pack states which modules it needs. The sector links in the diagram are examples. Each module page is the authority for its own dependency list.

### Enabling and disabling

- A module is enabled for a legal entity on any date. A date other than the first day of an accounting period is a check at level ask for a reason. Its required modules must already be enabled or be enabled in the same step. [decision SWEEP-R1-6]
- Enabling runs a guided setup: control accounts, number series, roles, opening balances and a tie-out. See [capabilities](/core/configuration-model/#capabilities-not-switches).
- A module can be disabled on any date. A date other than a period boundary, an enabled module that requires it, an open document of it, or a sub-ledger balance that is neither zero nor handed to a feed with a matching opening balance is a check at level ask for a reason. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R1-6]
- Open documents of a disabled module stay readable and are finished or cancelled in the core. Balances move by the cut-over entry on the chosen date. [decision SWEEP-R1-6]
- When a module that another module needs is disabled, the dependent module keeps working with the core documents. Its features that need the disabled module are switched off and listed in the warning. [decision SWEEP-R1-6]
- Disabling deletes nothing. History stays readable.

## The stock ledger

The stock ledger belongs to the kernel because inventory, selling and buying, point of sale, manufacturing and assets all write to it through events, and the stock accounts in the general ledger must reconcile to it.

| Entry field | Meaning |
|---|---|
| Identifier and sequence | Immutable; sequence rises per entity |
| Legal entity, item, location | Where and what |
| Batch, serial numbers | Where the item is tracked |
| Posting date and time | The business position of the entry. Order is date, time, then sequence |
| Recorded time | When the platform accepted it |
| Kind | Movement, reversal, or adjustment |
| Quantity | Signed, in the stock unit. Zero for a value-only adjustment |
| Value | Signed, in functional currency |
| Stock account | The control account the value was posted to |
| Source document and line, event, rule version | Provenance |
| Journal | The general ledger journal posted with it, if any |
| Adjusts, cause, reverses | Links for adjustments and reversals |

Running quantity, running value, rate and cost layers are projections rebuilt from entries. They are not fields that a later event may change.

The stock ledger obeys these rules, matching the general ledger [invariants](/core/ledger-kernel/#invariants):

- Entries are never updated or deleted.
- One event key produces one set of entries. A retry returns the first result.
- Stock entries and the journal for their value commit in one transaction.
- Amounts and quantities use exact decimals, with rounding only where a rule says.
- The engine, not the module, computes the cost of an outward movement.

### Negative stock

Negative stock means that an outward movement takes more than is on hand. It is offered. The check level is warn by default. An entity may raise or lower it, and may set stop per location or item group. [decision INV-1]

- At level warn the issue goes through and the override is recorded (who, when, what the check said, any reason) and shown on the exception list. [decision INV-1]
- The quantity not on hand is valued provisionally, which means at an estimate that is corrected later. The estimate is the latest known value of the item at that location, else its standard or last purchase value, else zero. [decision INV-1]
- Serial and batch items follow the same rule. The serial or batch is marked "not yet received". [decision INV-1]
- The shortage shows as an exception until the receipt arrives. [decision INV-1]
- A level of stop applies to entry made online. A bill made offline and synced later still posts, because the sale has already happened, and raises an exception. [decision INV-1]
- When the receipt arrives it keeps its own cost. The engine posts the difference as a linked valuation adjustment entry against the short issue (C3, MOD-CTR-R-007), keyed and dated as for [back-dated movements](#back-dated-stock-movements) (K9, MOD-CTR-R-008). [decision INV-1]

### Perpetual and periodic accounting

The entity chooses perpetual or periodic accounting. Quantities and values are kept in the stock ledger either way. Under perpetual accounting, stock events post to the inventory accounts as they happen. Under periodic accounting, stock events and their adjustments post no journal to an inventory account. Purchases are expensed, and a closing stock entry at period end (the period-end stock entry, [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting)) brings each [inventory account](/core/chart-of-accounts/#inventory-accounts) to the stock value. [decision INV-7]

## One transaction through a module

~~~mermaid
sequenceDiagram
  participant C as Caller (person or agent)
  participant O as Operation registry
  participant M as Module
  participant D as Document engine
  participant T as Tax engine
  participant P as Posting engine
  participant S as Stock ledger
  participant G as General ledger
  C->>O: preview operation
  O->>M: validate under caller's grants
  M->>T: facts (what, who, where, when, how much)
  T-->>M: tax lines and trace
  M->>P: simulate event
  P-->>C: stock entries, journal, tax, approvals, preview id
  C->>O: commit with preview id and idempotency key
  O->>D: post document (state, approval, number)
  D->>P: business event
  P->>P: check locks, value the movement, apply posting rule
  P->>S: stock entries and any adjustments
  P->>G: journal
  P-->>C: document posted, entry and journal ids
~~~

The document state change, stock entries and journal commit together or not at all. An event that moves stock without changing any account balance, such as a move between two locations that share a stock account, writes stock entries and no journal. The [ledger kernel](/core/ledger-kernel/) and [posting engine](/core/posting-engine/) pages speak of one journal per key and no posted document without a journal. Both need to allow this case.

## Back-dated stock movements

### The problem

The source behaviour, when an earlier movement is inserted or changed, recalculates later movements in place and regenerates their accounting (INV-R-073, INV-R-078). Our ledgers are append-only, so we keep the recalculation and change how it is recorded.

### Acceptance

A back-dated movement is checked as follows. A lock date never refuses it; it can change the date the movement posts on. [decision SWEEP-R1-2]

| Check | Rule |
|---|---|
| Stock lock date | The stock lock date of a location is the first date open to everyone for a movement. A movement dated before it is never refused. An actor with the right to post there posts it on its date. For anyone else it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] |
| Period lock | A movement dated in a locked period (invariant K5) is never refused. An actor with the right to post there posts it on its date. For anyone else it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] |
| Permission | The caller holds the right to back-date (INV-R-050) |
| Quantity | No later running quantity of an affected item, location or batch becomes negative where the entity has set the [negative stock](#negative-stock) level to stop. At any other level (warn by default) the movement is accepted under that level (INV-R-056). A synced offline bill is posted at any level, with an exception [decision INV-1] |
| Standard cost | For a standard-cost item, a movement dated before the latest cost effective point (INV-R-052) is allowed with a warning. It is valued at the standard in force on its date, and any difference goes to variance. The override is recorded and shown on the exception list [decision SWEEP-R1-3] |

A bill made offline that syncs for a locked date posts on the first open date, linked to the bill date, with a note. No approval is needed by default. Those allowed may reopen the period instead. [decision POS-5]

A late cost is not a movement. It needs only its own date to be open, even when the receipt it adds to is locked. A late cost dated in a closed or locked period is not refused. An actor with the right to post there posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note. [decision SWEEP-R1-2]

### What the engine does

1. Inserts the new movement at its date and time. Nothing already posted changes.
2. Replays the affected item and location (the item, location and batch for an individually valued batch) from that point, using stored quantities and recorded incoming costs.
3. For each later movement, compares the recalculated value with its current value: original value plus adjustments already posted.
4. Where they differ, posts a valuation adjustment entry for the difference. It links to the movement it adjusts and to the cause.
5. Follows dependent movements: the receiving leg of a transfer, the output of a production, and a return priced from an issue.
6. Posts the journal for each adjustment, using the same account roles, party and dimensions as the adjusted movement. Each adjustment has its own key, made of the causing event's key and the movement it adjusts, so one key still means one journal (invariant K9).

The replay may stop early once running quantity, value and cost layers equal what they were before (INV-R-077).

### Date of an adjustment

Take the later of the adjusted movement's date and the date of the causing document. If that date is open, use it. Otherwise use the first day of the earliest open period after it. Open means that the general ledger accepts the journal from the actor committing the cause, with the same lock checks as any other journal.

A soft-closed period is one that only an actor holding the exempt role may post into. Revaluation posts into it for an actor allowed to post there. For anyone else the adjustment posts in the first open period, linked to the original date, with a note. It is never refused. [decision MC-3]

For a back-dated movement the cause is dated on or before every movement it affects, so the adjustment takes the original movement's date when that period is open. For a late cost, such as a freight bill, the adjustment takes the later date of that bill.

### Reading values

| Question | How it is read |
|---|---|
| Value of a movement | Original value plus its adjustments |
| Stock value as at a date | All entries with a posting date up to that date. This agrees with the general ledger under perpetual accounting, apart from manual journals to stock accounts, which show on the "manual inventory adjustment" line [decision CORE-8]. Under periodic accounting it agrees at each date that has its closing stock entry [decision INV-7] |
| Margin of one sale or batch | The movement with all its adjustments, whatever their dates |
| What we knew on a day | Add a filter on recorded time |

### Cancellation

Cancelling a stock document posts reversal entries. By default they are dated on the original posting date, so the pair nets to nothing at that point. The user may choose a later date. The system then warns that stock and value between the two dates stay as first posted. [decision MC-6]

Each adjustment already posted to the movement is reversed on that adjustment's own date, or on the chosen later date if that is after it [decision MC-6]. Later movements are adjusted by the same process. A locked date never refuses a cancellation. This covers the original date or a reversal date locked by the stock lock date or a [period lock](/core/ledger-kernel/#period-locks-k5). An actor with the right to post there posts the reversal on that date. For anyone else it posts in the first open period, linked to the original date, with a note. [decision SWEEP-R1-2] A later quantity that would go negative falls under the [negative stock](#negative-stock) level: warn by default, and a refusal only where the entity has set stop [decision INV-1]. Where stop refuses it, the user corrects with a return or an adjustment document dated today [decision INV-1].

### Stock counts

A count states what was on the shelf at a time. A movement back-dated before a count is allowed and must not change that. The count is restated by a linked adjustment: the engine posts an adjustment against the count that carries the opposite quantity and its value, so the balance after the count stays as counted. The preview shows this with a warning, and the user gives a reason (level: ask for a reason). The reason is recorded with who and when, and shows on the exception list. Approval is needed only if the entity asks for it. [decision MC-1]

### Size and concurrency

The engine locks the affected balances in a fixed order (INV-R-118). Up to a threshold number of affected movements, the movement and its adjustments commit together. The entity can change the threshold. It starts at 1,000 and is adjusted from measurement. Above it, the movement commits at once with a pending marker and the adjustments post as a resumable background job, one item at a time and each item atomically. The user's own posting never waits for the job. New movements of a pending item are accepted, and the job adjusts them with the rest where their value changes. [decision MC-2] A request to lock the period while an item is pending is accepted. The lock takes effect when the revaluation finishes, and the user is told. [decision SWEEP-R1-4] Recomputing "recalculated less current" makes a rerun safe: a completed item yields no new entry.

### Worked example

Item X at one location, moving average. November is open. All amounts are in rupees.

| Date | Movement | Quantity | Value | Balance quantity | Balance value | Average rate |
|---|---|---|---|---|---|---|
| 3 Nov | R1 receipt at 10 | 100 | 1,000 | 100 | 1,000 | 10.00 |
| 10 Nov | I1 issue | -60 | -600 | 40 | 400 | 10.00 |
| 15 Nov | R2 receipt at 15 | 60 | 900 | 100 | 1,300 | 13.00 |
| 20 Nov | I2 issue | -50 | -650 | 50 | 650 | 13.00 |
| 25 Nov | R3 receipt at 16 | 50 | 800 | 100 | 1,450 | 14.50 |

On 5 December a receipt R4 of 100 at 14, dated 5 November, is entered. The replay gives:

| Date | Movement | Quantity | Value before | Recalculated value | Adjustment | Balance quantity | Balance value | Average rate |
|---|---|---|---|---|---|---|---|---|
| 3 Nov | R1 | 100 | 1,000 | 1,000 | none | 100 | 1,000 | 10.00 |
| 5 Nov | R4 (new) | 100 | none | 1,400 | none | 200 | 2,400 | 12.00 |
| 10 Nov | I1 | -60 | -600 | -720 | -120 | 140 | 1,680 | 12.00 |
| 15 Nov | R2 | 60 | 900 | 900 | none | 200 | 2,580 | 12.90 |
| 20 Nov | I2 | -50 | -650 | -645 | +5 | 150 | 1,935 | 12.90 |
| 25 Nov | R3 | 50 | 800 | 800 | none | 200 | 2,735 | 13.675 |

| Entry | Dated | Adjusts | Debit | Credit |
|---|---|---|---|---|
| R4 receipt | 5 Nov | none | Inventory 1,400 | Goods received not billed 1,400 |
| A1 | 10 Nov | I1 | Cost of goods sold 120 | Inventory 120 |
| A2 | 20 Nov | I2 | Inventory 5 | Cost of goods sold 5 |

Check: 1,450 + 1,400 - 120 + 5 = 2,735, which equals the recalculated balance.

Later, November is hard closed, and on 10 December a freight bill adds 200 to the cost of R1. The later of each movement date and 10 December is 10 December, so all entries carry that date. No November figure changes.

| Entry | Adjusts | Value of movement before | After | Adjustment |
|---|---|---|---|---|
| A3 | R1 | 1,000 | 1,200 | +200 |
| A4 | I1 | -720 | -780 | -60 |
| A5 | I2 | -645 | -680 | -35 |

The balance becomes 2,735 + 200 - 60 - 35 = 2,840 for 200 units, a rate of 14.20. A3 debits inventory 200 and credits the charge clearing account 200. A4 and A5 debit cost of goods sold 95 in total and credit inventory 95.

### Alternatives rejected

| Alternative | Why rejected |
|---|---|
| Rewrite later entries and regenerate their journals, as the source does | Breaks C2 and invariant K3. Signed-off figures change silently |
| Reverse and repost each later movement in full | Append-only, but triples the entries, makes unchanged documents look corrected and adds noise for a small value change |
| Post one lump correction dated today | Cost of each sale and batch becomes unknown, and past-date stock value is wrong while the period is still open |
| Refuse all back-dating | Purchase bills and receipts are often entered late. Users would enter false dates |
| Value only at period end | Gives no cost or margin during the period and supports neither FIFO nor per-serial cost |

## Control accounts and reconciliation

Every module sub-ledger agrees with named general ledger control accounts (C4).

| Module | Sub-ledger | Control accounts |
|---|---|---|
| Inventory | Stock ledger | Inventory accounts, goods in transit, stock on approval |
| Selling and buying | Open items, unbilled receipts and deliveries | Receivables, payables, accrual accounts |
| Point of sale | Shift and tender records | Till and settlement clearing |
| Manufacturing | Stock ledger and production order costs | Work in progress (material and order cost), stock at job worker |
| Payroll and HR | Employee balances | Salary payable, statutory payables, staff advances |
| Fixed assets and projects | Asset register, project costs | Asset cost, accumulated depreciation, capital work in progress |

Each module page names its accounts exactly. Stock events, the opening entry and their reversals post to a stock control account ([inventory accounts](/core/chart-of-accounts/#inventory-accounts)). The module's own events remain the normal way to change stock value. A manual journal to a stock control account is the exception route: it is allowed, with a warning, at level ask for a reason by default. An entity may raise or lower the level. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The amount is shown as a "manual inventory adjustment" line on the stock-to-ledger reconciliation (the comparison of stock value with the stock account balances), so that the reconciliation still ties. [decision CORE-8] The "manual inventory adjustment" line applies to an entity on perpetual stock accounting. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown [decision CORE-8]. For an entity on periodic accounting the stock control account also accepts the period-end stock entry ([`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting)), and it agrees with the stock ledger after that entry [decision INV-7]. The goods in transit account also accepts the feed's line for a [transfer with a feed branch](#transfers-between-a-module-branch-and-a-feed-branch) [decision MC-4]. A manual journal to another control account that a module owns is also allowed, with a warning and a reason, at level ask for a reason by default. Its amount is shown as an unallocated item (one not yet tied to a sub-ledger record) on that account's reconciliation until someone assigns it. Access rights still apply, including the special permission and the party and bill reference that a [manual journal](/workflows/journals-and-adjustments/#manual-journal) needs on a receivable or payable control account. [decision CORE-10] Invariant K6 requires a party only on party control accounts, so a stock control account carries none. [decision PAY-1] Salary payable that an entity keeps as a total may also carry no party. The per-employee detail is then in the payroll register. [decision PAY-1]

## Single source per value stream

| Value stream | Module source | Feed source |
|---|---|---|
| Stock quantity and value | Inventory | Stock valuation movement |
| Counter sales | Point of sale | Daily sales summary |
| Payroll cost | Payroll and HR | Payroll register |
| Production cost | Manufacturing | Work in progress and cost values |
| Other sales and purchases | Core documents and selling and buying | Documents or summaries from the outside system |
| Asset register and depreciation | Fixed assets | Journals or values from the outside system |

Rules:

1. The platform records, per entity, value stream and branch, the source and the date from which it applies [decision SWEEP-R1-6]. One source for the whole entity is the default. A branch may have a different one, and each source is then reconciled for its own branches. [decision MC-4]
2. The feed inbox refuses a message for a stream and branch whose source on that business date is a module. A module refuses to post a stream and branch whose source is a feed. [decision MC-4] This stays a refusal: one source per stream and branch prevents the same stock being posted twice. The entity changes the source by a cut-over, which is always available. [decision SWEEP-R1-5]
3. A source changes by a cut-over on any date. A date other than a period boundary, or an outgoing source not yet reconciled to its control accounts up to that date, is a check at level ask for a reason. [decision SWEEP-R1-6]
4. The incoming source starts with an opening balance that agrees with the control accounts. A difference is posted as an approved adjustment, never absorbed.
5. Late items dated before the cut-over date belong to the outgoing source. After the cut-over they are entered as adjustments in the new source, dated in an open period. [decision SWEEP-R1-6]
6. Streams are independent. An outside till may send sales by feed while inventory is the source of stock. The till then sends item quantities as stock issue requests, and its sales feed carries no stock value.

### Transfers between a module branch and a feed branch

A stock transfer may run between a branch that runs the module and a branch on a feed. The stock-in-transit account (goods in transit) holds the value on the way. [decision MC-4]

- From the module branch: the module posts an issue to the stock-in-transit account. The feed branch reports the receipt through its feed. The in-transit balance clears when that receipt arrives. [decision MC-4]
- From the feed branch, the direction is mirrored: the feed reports the issue to the stock-in-transit account, and the module branch posts the receipt, which clears the balance. [decision MC-4]
- An old in-transit balance shows on the exception list. [decision MC-4]

## Shared masters, documents, tax and operations

- The core's billing item becomes the finance face of the item master when inventory is enabled. Its identifier does not change (C5).
- Location is a shared master. Inventory adds stock account, stock lock date and capacity to it.
- Module documents follow the [core lifecycle](/core/documents/#lifecycle). Progress such as "partly received" is a derived sub-status (C6).
- Tax lines are stored at posting and are never recalculated by a module (C7).
- Each operation declares a side-effect class. Previews allocate no number and post nothing (C9).

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-CTR-R-001 | No module interface can write, update or delete a ledger row | C1, C2 |
| MOD-CTR-R-002 | Every module event carries entity, business date, source document, version, line and idempotency key; a retry returns the first result | C1, [posting engine](/core/posting-engine/) |
| MOD-CTR-R-003 | Document state, stock entries and journal commit in one transaction | C1, [posting engine](/core/posting-engine/#properties-the-engine-guarantees) |
| MOD-CTR-R-004 | The stock ledger is a kernel ledger, append-only, with the fields and rules on this page | C2 |
| MOD-CTR-R-005 | Running balances, rates and cost layers are rebuildable projections of stock entries | C2 |
| MOD-CTR-R-006 | A movement dated before the stock lock date of any location it touches, or in a locked period, is never refused. An actor with the right to post there posts it on its date; for anyone else it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | C3 |
| MOD-CTR-R-007 | A back-dated movement or late cost posts valuation adjustment entries linked to the adjusted movement and the cause | C3 |
| MOD-CTR-R-008 | An adjustment is dated the later of the adjusted movement and the cause, or the first day of the earliest later open period. A soft-closed period is open to an actor allowed to post there. For anyone else the adjustment takes the first open period, linked to the original date, with a note. It is never refused [decision MC-3] | C3, K5 |
| MOD-CTR-R-009 | Preview of a back-dated movement lists every adjustment, its date and its accounts | C3, C9 |
| MOD-CTR-R-010 | A rerun of revaluation posts no entry for a movement already at its recalculated value | C3 |
| MOD-CTR-R-011 | A request to lock a period while a revaluation that affects it is pending is accepted. The lock takes effect when the revaluation finishes, and the user is told [decision SWEEP-R1-4] | C3, C4 |
| MOD-CTR-R-012 | Stock cancellation reverses each entry on that entry's own date by default. A later date is allowed, with a warning that stock and value between the two dates stay as first posted. A locked date never refuses it: an actor with the right to post there posts on that date, and for anyone else the reversal posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | C2, [period locks](/core/ledger-kernel/#period-locks-k5) |
| MOD-CTR-R-013 | A movement back-dated before a count is allowed and keeps the counted balance by a linked adjustment to the count, with a preview warning and a reason from the user; approval only if the entity asks for it [decision MC-1] | C3, Design decision: a count is a physical fact |
| MOD-CTR-R-014 | Each module names its control accounts and ships a reconciliation report and a close checklist task | C4, [period close](/workflows/period-close/) |
| MOD-CTR-R-015 | A module extends shared masters by the same identifier and holds no copy | C5 |
| MOD-CTR-R-016 | Module documents use the core lifecycle, numbering, lineage, approval and attachment services | C6 |
| MOD-CTR-R-017 | Modules compute no tax | C7 |
| MOD-CTR-R-018 | Enabling checks dependencies, takes effect on the chosen date and completes a tie-out. A date inside a period, or an unmet condition for enabling or disabling, is a check at level ask for a reason [decision SWEEP-R1-6] | C8 |
| MOD-CTR-R-019 | One source per entity, value stream, branch and business date is enforced by the inbox and by the module [decision MC-4]. This stays a refusal, because one source per stream and branch prevents the same stock being posted twice; a cut-over changes the source [decision SWEEP-R1-5] [decision SWEEP-R1-6] | C8 |
| MOD-CTR-R-020 | Disabling a module deletes no data | C8, C2 |
| MOD-CTR-R-021 | Every module action is in the operation registry with preview, structured errors and a side-effect class | C9 |
| MOD-CTR-R-022 | Statutory values are read from the pack in force on the business date | C10 |
| MOD-CTR-R-023 | Sector packs use only published operations, events and extension points | C1, [rule packs](/adaptability/rule-packs/) |

## Decisions taken

1. A movement back-dated before a count: restate the count, or refuse the movement?

   Decision (27 December 2026): Allowed. The count is restated by a linked adjustment, shown in the preview with a warning, and the user gives a reason. Approval only if the entity asks for it. [decision MC-1]

2. Above how many affected movements does revaluation run as a job?

   Decision (27 December 2026): A background job above a threshold the entity can change. Start at 1,000 and adjust from measurement. The user's own posting never waits for it. [decision MC-2]

3. May revaluation post into a soft-closed period when the actor holds the exempt role?

   Decision (27 December 2026): Yes for an actor allowed to post there. For anyone else it posts in the first open period, linked to the original date, with a note. It is never refused. [decision MC-3]

4. May one entity use a module at some branches and a feed at others for the same stream?

   Decision (27 December 2026): Allowed. The source is chosen per entity, stream and branch; per entity is the default. C8 says so. [decision MC-4]

5. Is point of sale usable without selling and buying?

   Decision (27 December 2026): Allowed. A counter bill is the core sales invoice. Orders, price rules and schemes come only when selling and buying is on. [decision MC-5]

6. Should reversals of stock documents be allowed to carry a later date than the original?

   Decision (27 December 2026): Allowed. The default is the original date. A later date warns that stock and value between the two dates stay as first posted. [decision MC-6]
