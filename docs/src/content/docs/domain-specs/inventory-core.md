---
title: "Inventory core"
description: "Items, units, warehouses, stock ledger, valuation, serial numbers and batches: scope, records and lifecycles."
sidebar:
  order: 10
---

&lt;!-- parts:start -->
:::note[This specification has 9 parts]
1. [Inventory core](/domain-specs/inventory-core/)
2. [Inventory core (part 2)](/domain-specs/inventory-core-2/): 46 requirements, INV-R-001 to INV-R-046
3. [Inventory core (part 3)](/domain-specs/inventory-core-3/): 39 requirements, INV-R-047 to INV-R-085
4. [Inventory core (part 4)](/domain-specs/inventory-core-4/): 35 requirements, INV-R-086 to INV-R-120
5. [Inventory core (part 5)](/domain-specs/inventory-core-5/)
6. [Inventory core (part 6: further requirements for stock ledger, valuation, reposting and closing)](/domain-specs/inventory-core-6/): 135 requirements, INV-R-201 to INV-R-335
7. [Inventory core (part 8: further requirements for stock and subcontracting controllers)](/domain-specs/inventory-core-8/): 131 requirements, INV-R-401 to INV-R-531
8. [Inventory core (part 11: further requirements for serial numbers, batches and serial-batch bundles)](/domain-specs/inventory-core-11/): 90 requirements, INV-R-601 to INV-R-690
9. [Inventory core (part 14: further requirements for items, item details lookup, prices, warehouses and stock settings)](/domain-specs/inventory-core-14/): 75 requirements, INV-R-801 to INV-R-875

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

## 1. Scope

This page specifies the inventory core of a new system: the item master, units of measure, variants, warehouses, item prices and replenishment, the stock ledger, stock balances, valuation, back-dated revaluation, stock closing, stock accounting, and serial numbers and batches.

The facts come from verified business rules extracted from an existing ERP (ERPNext). Each statement ends with the ids of its rules. All four source packages have been re-read line by line in the knowledge base.

The page is split into five parts.

| Part | File | Content |
| --- | --- | --- |
| 1 | inventory-core.md | Scope, concepts and records, lifecycles |
| 2 | inventory-core-2.md | Requirements: items, units, variants, warehouses, prices, replenishment |
| 3 | inventory-core-3.md | Requirements: stock ledger, balances, valuation, reposting, closing, accounting |
| 4 | inventory-core-4.md | Requirements: serial numbers, batches, bundles, transaction controls |
| 5 | inventory-core-5.md | Calculations, settings, architecture, India, competitors, decisions, open questions, traceability |

Out of scope:
- Stock documents (receipts, deliveries, transfers, reconciliation, reservation, planning) belong to the page inventory-documents. This page names them only where they change the core.
- Quality inspection and subcontracting rules found in the stock control package are not specified here.
- Pricing rules, promotions and tax calculation are not specified here.
- Screen behaviour, record field layouts, role permission grants, the item search index and country-independent lookup conveniences are not specified in detail.

Note on the wider specification: the accounting platform pages (core/master-data and core/external-subledgers) currently treat stock quantities, batches, serials and valuation as belonging to an external operational system that only sends accounting effects. This page specifies that operational core. Which of the two applies to the new product is an open question (section 11).

## 2. Concepts and records

Terms used on this page:
- **Item**: a thing that is bought, sold, made or held.
- **Stock unit**: the unit in which the ledger counts an item.
- **Warehouse**: a place that holds stock; warehouses form a tree, and only leaf warehouses hold stock.
- **Movement** (ledger entry): one signed quantity of one item in one warehouse at one posting instant, written by a source document.
- **Posting instant**: posting date plus posting time; ties are broken by creation time.
- **Balance** (bin): the current quantity and value of one item in one warehouse.
- **Voucher**: the source document of a movement; a voucher line is one row of it.
- **Layer**: a (quantity, rate) pair in a FIFO or LIFO queue.
- **Bundle**: the list of serial numbers and batches moved by one voucher line.
- **Repost** (revaluation): a background recalculation of later movements after a change in the past.

| Record | What it represents | Key data | ERPNext name |
| --- | --- | --- | --- |
| Item | Master of a stock or service thing | code, group, stock unit, flags, valuation method, series | Item |
| Item group, Brand | Classification with default accounts and warehouses | defaults per company | Item Group, Brand |
| Company default row | Per-company defaults | warehouse, price list, accounts, cost center, supplier | Item Default |
| Unit and conversion | Units and factors | factor to stock unit, category | UOM, UOM Conversion Factor, UOM Conversion Detail |
| Template, variant, attribute | Family of items differing by attributes | attribute values, abbreviations | Item (has variants, variant of), Item Attribute |
| Alternative item | Approved substitute | source, alternative, two-way | Item Alternative |
| Warehouse | Stock location in a tree | parent, company, account, type | Warehouse, Warehouse Type |
| Stock dimension | Extra analysis field on lines and ledger | direction, condition, required | Inventory Dimension |
| Price list, item price | Selling and buying prices | currency, unit, party, batch, validity | Price List, Item Price |
| Reorder rule | Replenishment level per warehouse | level, quantity, request type | Item Reorder |
| Standard cost | Effective-dated unit cost | item, company, rate, date | Item Standard Cost |
| Stock ledger entry | One movement | quantity, rates, value, layers | Stock Ledger Entry |
| Balance | Current stock and commitments | actual, reserved, ordered and others | Bin |
| Revaluation request | Queued recalculation | basis, pair or voucher, status | Repost Item Valuation |
| Closing and closing balance | Frozen stock snapshot | end date, status, quantity, value | Stock Closing Entry, Stock Closing Balance |
| Batch | Lot with dates and balance | id, item, manufacture, expiry, valuation switch | Batch |
| Serial number | One identified unit | item, warehouse, status, warranty | Serial No |
| Bundle and entry | Serials and batches of one movement | direction, warehouse, quantity, rate | Serial and Batch Bundle, Serial and Batch Entry |
| Settings | Global switches | see section 6 | Stock Settings, Stock Reposting Settings |

~~~mermaid
erDiagram
  ITEM ||--o{ LEDGER_ENTRY : moves
  WAREHOUSE ||--o{ LEDGER_ENTRY : holds
  ITEM ||--o{ BALANCE : "has"
  WAREHOUSE ||--o{ BALANCE : "has"
  ITEM ||--o{ BATCH : "has"
  ITEM ||--o{ SERIAL : "has"
  LEDGER_ENTRY }o--o| BUNDLE : "carries"
  BUNDLE ||--o{ BUNDLE_ENTRY : lists
  BATCH ||--o{ BUNDLE_ENTRY : "in"
  SERIAL ||--o{ BUNDLE_ENTRY : "in"
  ITEM ||--o{ ITEM_PRICE : priced
  ITEM ||--o{ ITEM : "template of"
~~~

## 3. Lifecycles

### 3.1 Stock movement

~~~mermaid
stateDiagram-v2
  [*] --> Active : source document submitted
  Active --> Cancelled : source document cancelled
  Cancelled --> [*]
~~~

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| Create | Voucher submission | Freeze, closing, item, bundle, availability | Valued entry, balance and batch totals updated, accounting | ([E-CTL-STOCK-446](/kb/rules/e-ctl-stock-4/#e-ctl-stock-446), [E-STK-LEDGER-250](/kb/rules/e-stk-ledger-3/#e-stk-ledger-250)) |
| Cancel | Voucher cancellation | Closing, standard cost, running revaluation | Originals flagged cancelled, reversal entries written | ([E-STK-LEDGER-244](/kb/rules/e-stk-ledger-2/#e-stk-ledger-244), [E-STK-LEDGER-245](/kb/rules/e-stk-ledger-2/#e-stk-ledger-245), [E-STK-LEDGER-249](/kb/rules/e-stk-ledger-3/#e-stk-ledger-249), [E-STK-LEDGER-505](/kb/rules/e-stk-ledger-4/#e-stk-ledger-505)) |

### 3.2 Revaluation request

~~~mermaid
stateDiagram-v2
  [*] --> Queued
  Queued --> InProgress
  InProgress --> Completed
  InProgress --> Failed
  Failed --> Queued : restart
  Queued --> Skipped : covered or voucher cancelled
~~~

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| Queued | Submission of a request | Request validation | Closings marked outdated | ([E-STK-LEDGER-095](/kb/rules/e-stk-ledger-1/#e-stk-ledger-095), [E-STK-LEDGER-108](/kb/rules/e-stk-ledger-1/#e-stk-ledger-108), [E-STK-LEDGER-110](/kb/rules/e-stk-ledger-1/#e-stk-ledger-110)) |
| In Progress | Scheduled job or manual start | Still queued; reference completed | Entries replayed | ([E-STK-LEDGER-122](/kb/rules/e-stk-ledger-2/#e-stk-ledger-122), [E-STK-LEDGER-133](/kb/rules/e-stk-ledger-2/#e-stk-ledger-133)) |
| Completed | All stages done | - | Accounting regenerated, later requests skipped | ([E-STK-LEDGER-123](/kb/rules/e-stk-ledger-2/#e-stk-ledger-123), [E-STK-LEDGER-115](/kb/rules/e-stk-ledger-1/#e-stk-ledger-115)) |
| Failed or retry | Error | Error class | Rollback; timeout or deadlock stays In Progress | ([E-STK-LEDGER-124](/kb/rules/e-stk-ledger-2/#e-stk-ledger-124)) |
| Restart | User | Failed, write access | Progress cleared | ([E-STK-LEDGER-112](/kb/rules/e-stk-ledger-1/#e-stk-ledger-112)) |
| Skipped | Newer work or voucher cancellation | Queued | Not run | ([E-STK-LEDGER-115](/kb/rules/e-stk-ledger-1/#e-stk-ledger-115), [E-STK-LEDGER-249](/kb/rules/e-stk-ledger-3/#e-stk-ledger-249)) |

### 3.3 Stock closing

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Cancelled : discard
  Draft --> Queued : submit
  Queued --> InProgress
  InProgress --> Completed
  InProgress --> Outdated : concurrent change
  InProgress --> Failed
  Failed --> InProgress : generate again
  Completed --> Outdated : back-dated posting
  Completed --> InProgress : regenerate
  Outdated --> InProgress : regenerate
  Completed --> Cancelled : cancel
~~~

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| Submit | User | End date, no overlap | Queued then In Progress at once | ([E-STK-LEDGER-068](/kb/rules/e-stk-ledger-1/#e-stk-ledger-068), [E-STK-LEDGER-078](/kb/rules/e-stk-ledger-1/#e-stk-ledger-078)) |
| Publish | Background job | Still submitted, no concurrent change | Balances written; Completed or Outdated | ([E-STK-LEDGER-080](/kb/rules/e-stk-ledger-1/#e-stk-ledger-080), [E-STK-LEDGER-081](/kb/rules/e-stk-ledger-1/#e-stk-ledger-081)) |
| Outdate | Back-dated movement or revaluation | Ends on or after the posting date | Status only | ([E-STK-LEDGER-067](/kb/rules/e-stk-ledger-1/#e-stk-ledger-067), [E-STK-LEDGER-110](/kb/rules/e-stk-ledger-1/#e-stk-ledger-110)) |
| Regenerate | User | No later closing, no period voucher | Balances deleted and rebuilt | ([E-STK-LEDGER-079](/kb/rules/e-stk-ledger-1/#e-stk-ledger-079)) |
| Cancel | User | No later closing, no period voucher | Balances deleted | ([E-STK-LEDGER-072](/kb/rules/e-stk-ledger-1/#e-stk-ledger-072), [E-STK-LEDGER-074](/kb/rules/e-stk-ledger-1/#e-stk-ledger-074), [E-STK-LEDGER-075](/kb/rules/e-stk-ledger-1/#e-stk-ledger-075)) |

### 3.4 Serial and batch bundle

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted : with the voucher
  Submitted --> Cancelled : voucher cancelled
  Draft --> [*] : delete
~~~

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| Draft | Manual entry or automatic allocation | Item tracking, identifiers | Priced and totalled | ([E-STK-SERIAL-124](/kb/rules/e-stk-serial-2/#e-stk-serial-124), [E-STK-SERIAL-104](/kb/rules/e-stk-serial-1/#e-stk-serial-104)) |
| Submit | Voucher posting | Voucher number, returns, availability | Sources recorded, ledger linked | ([E-STK-SERIAL-105](/kb/rules/e-stk-serial-1/#e-stk-serial-105), [E-STK-SERIAL-195](/kb/rules/e-stk-serial-2/#e-stk-serial-195), [E-STK-SERIAL-199](/kb/rules/e-stk-serial-2/#e-stk-serial-199)) |
| Cancel | Voucher cancellation | Later movements, balances | Links cleared, serial status updated | ([E-STK-SERIAL-075](/kb/rules/e-stk-serial-1/#e-stk-serial-075), [E-STK-SERIAL-200](/kb/rules/e-stk-serial-2/#e-stk-serial-200), [E-STK-SERIAL-201](/kb/rules/e-stk-serial-2/#e-stk-serial-201)) |
| Delete | User | Not attached to a submitted voucher line | Draft row links cleared | ([E-STK-SERIAL-193](/kb/rules/e-stk-serial-2/#e-stk-serial-193), [E-STK-SERIAL-194](/kb/rules/e-stk-serial-2/#e-stk-serial-194), [E-STK-SERIAL-209](/kb/rules/e-stk-serial-2/#e-stk-serial-209)) |

### 3.5 Serial number status

~~~mermaid
stateDiagram-v2
  [*] --> Inactive : imported master
  Inactive --> Active : received
  [*] --> Active : received
  Active --> Delivered : issued on sale
  Active --> Consumed : used in production or issue
  Active --> Inactive : purchase return
  Delivered --> Active : returned or cancelled
  Consumed --> Active : returned or cancelled
~~~

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| To Active | Positive movement into a warehouse | Not already in stock | Warehouse and company set | ([E-STK-SERIAL-059](/kb/rules/e-stk-serial-1/#e-stk-serial-059), [E-STK-SERIAL-078](/kb/rules/e-stk-serial-1/#e-stk-serial-078), [E-STK-SERIAL-132](/kb/rules/e-stk-serial-2/#e-stk-serial-132)) |
| To Delivered | Negative non-purchase movement | Available | Customer and warranty set | ([E-STK-SERIAL-058](/kb/rules/e-stk-serial-1/#e-stk-serial-058), [E-STK-SERIAL-079](/kb/rules/e-stk-serial-1/#e-stk-serial-079)) |
| To Consumed | Manufacture, Material Issue, Repack, consumption | Available | Warehouse cleared | ([E-STK-SERIAL-058](/kb/rules/e-stk-serial-1/#e-stk-serial-058)) |
| To Inactive | Purchase return, Disassemble issue, or cancellation of the source voucher | - | Warehouse cleared | ([E-STK-SERIAL-058](/kb/rules/e-stk-serial-1/#e-stk-serial-058), [E-STK-SERIAL-059](/kb/rules/e-stk-serial-1/#e-stk-serial-059)) |

### 3.6 Standard cost

| Transition | Trigger | Checks | Effects | Rules |
| --- | --- | --- | --- | --- |
| Draft to Submitted | User or reconciliation | Method, rate, dates | Reconciliation revalues balances | ([E-STK-ITEM-149](/kb/rules/e-stk-item-2/#e-stk-item-149), [E-STK-ITEM-150](/kb/rules/e-stk-item-2/#e-stk-item-150), [E-STK-ITEM-155](/kb/rules/e-stk-item-2/#e-stk-item-155)) |
| Submitted to Cancelled | User or owning reconciliation | No movements from the effective date | Revaluation reversed | ([E-STK-ITEM-157](/kb/rules/e-stk-item-2/#e-stk-item-157), [E-STK-ITEM-158](/kb/rules/e-stk-item-2/#e-stk-item-158), [E-STK-ITEM-159](/kb/rules/e-stk-item-2/#e-stk-item-159)) |
