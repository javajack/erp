---
title: "Selling and buying module"
description: "Quotations, orders, delivery, receipt, returns, pricing and landed cost on top of the core's invoices and the kernel's two ledgers."
sidebar:
  order: 3
---

[module: trade] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how selling and buying attaches to our kernel. The behaviour is in the domain specifications for trade cycles ([part 1](/domain-specs/trade-cycles/), [part 2](/domain-specs/trade-cycles-2/), [part 3](/domain-specs/trade-cycles-3/), prefix TRD) and, for delivery, receipt and landed cost, in [stock documents part 2](/domain-specs/inventory-documents-2/) (prefix STK). Invoices, bills, receipts and payments stay in the core: [sales and receivables](/workflows/sales-and-receivables/) and [purchases and payables](/workflows/purchases-and-payables/). The [module contract](/modules/module-contract/) is binding.

## Purpose and boundary

The module handles what is agreed and what moves before and around the invoice.

| Inside the module | Left elsewhere |
|---|---|
| Price lists, item prices, pricing rules, promotional schemes, coupons, shipping charge rules | Tax and withholding: [tax engine](/core/tax-engine/) |
| Quotations, proforma invoices, sales orders, blanket agreements | Invoices, bills, credit and debit notes, receipts, payments, advances, open items: core |
| Requests for quotation, supplier quotations, supplier scorecard, purchase orders. Sourcing (requests for quotation and scorecard) is an optional feature, built later [decision TRD-3] | Stock ledger and valuation: kernel. Issues, transfers, pick lists, reservations, packing, inspection, batches and serials: [inventory](/modules/inventory/) |
| Delivery and goods receipt documents, sales and supplier returns of goods | Counter billing, shifts, gift vouchers: [point of sale](/modules/point-of-sale/). Loyalty rules: [core](/workflows/sales-and-receivables/#loyalty-points), with or without the counter [decision POS-7] |
| Landed cost, drop shipment, product bundles, sales partner and team commission figures (reported by default; accrual is an option the entity can switch on [decision TRD-4]), installation records | Subcontracting: [manufacturing](/modules/manufacturing/). Assets bought or sold: [fixed assets](/modules/assets-and-projects/). Leads, opportunities and delivery trips: outside the product |

### Where the line runs

[review S2-16] Core documents own party bills and tax postings. Send delivery, advance, deduction and billing facts separately to the tax engine. If tax arises earlier, propose a linked core tax entry against the appropriate interim account and clear it on billing. Show the due period and any uncovered amount. The invoice posts only the remaining net tax effect. A module document may move stock and post the matching cost or accrual.

| Step | Owner | Creates receivable, payable or tax | Posts to a ledger |
|---|---|---|---|
| Quotation, order, proforma, request for quotation, supplier quotation | Module | No | No |
| Delivery, goods receipt | Module | Separate core event if due [review S2-16] | Stock with [inventory](/modules/inventory/), earned sales accrual also without it |
| Invoice, bill, credit note, debit note | Core | Yes | Yes |
| Receipt, payment, advance, refund | Core | Settles or creates advances | Yes |

A business that does not need orders goes on using core invoices and bills exactly as before.

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core: parties, items, documents, invoices, posting and tax engines"] --> TRD["Selling and buying"]
  INV["Inventory"] -.->|"stocked goods"| TRD
  TRD -.-> POS["Point of sale (uses)"]
  TRD -.-> AST["Fixed assets and projects (uses)"]
  TRD --> SEC["Sector packs that trade goods or services"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only |
| Uses | Inventory, for stocked goods |
| Required by | No module. Point of sale uses it when enabled [decision MC-5] |
| Enable | On any date; a date other than a period start is a check at level ask for a reason. Needs number series, approval rows and, where receipts and deliveries are to post, the unbilled purchase accrual, unbilled sales accrual, charge clearing and purchase price difference accounts; an unmet need is a check at the same level. Open orders are brought in as documents that post nothing. Open unbilled receipts and deliveries are brought in line by line and tied to the accrual balances [decision SWEEP-R1-6] |
| Disable | On any date. A date other than a period boundary, an open order, an unbilled receipt or delivery, or an accrual or clearing balance neither zero nor handed to a feed is a check at level ask for a reason. Open documents stay readable and are finished or cancelled in the core. Balances move by the cut-over entry on that date [decision SWEEP-R1-6]. Point of sale may stay on [decision MC-5] |

### Without the inventory module

Orders, delivery and receipt documents still work. They record quantities and drive order progress, the billing ceiling and credit exposure. They post nothing to the stock ledger, and no cost of goods sold or unbilled purchase accrual. Cost reaches the books through the bill (periodic inventory) or through a [stock feed](/core/external-subledgers/#stock-valuation-movement). The unbilled sales accrual is still available, because it concerns revenue and not stock. Landed cost is then carried on the bill as capitalised charges and sent to the stock system, as in [landed cost and capitalised tax](/workflows/purchases-and-payables/#landed-cost-and-capitalised-tax).

## Records

| Record owned by the module | Defined in |
|---|---|
| Quotation, sales order, delivery schedule line, proforma, installation record, sales return of goods | [Trade cycles](/domain-specs/trade-cycles/) |
| Request for quotation, supplier quotation, supplier scorecard, purchase order, blanket agreement, goods receipt, supplier return | [Trade cycles](/domain-specs/trade-cycles/) |
| Price list, item price, pricing rule, promotional scheme, coupon and its use ledger, shipping charge rule | [Part 2](/domain-specs/trade-cycles-2/) |
| Product bundle | [Trade cycles](/domain-specs/trade-cycles/), [stock documents part 2](/domain-specs/inventory-documents-2/) |
| Landed cost document | [Stock documents part 2](/domain-specs/inventory-documents-2/) |
| Progress figures of orders, deliveries and receipts (projections) | [Trade cycles](/domain-specs/trade-cycles/) |

| Shared master extended | What the module adds | Level | Defined in |
|---|---|---|---|
| Party | Default price list, sales team and partner, item restrictions, scorecard standing. Credit limits, holds and terms are already in the [core](/core/master-data/#party) | Entity | [Trade cycles](/domain-specs/trade-cycles/) |
| Item | For sale and for purchase flags, maximum discount, minimum order quantity, over-delivery and over-billing allowances, last purchase rate (a projection) | Tenant and entity | [Trade cycles](/domain-specs/trade-cycles/) |
| Location | Sales return location | Entity | [Trade cycles](/domain-specs/trade-cycles/) |
| Unit | Units allowed per item when selling and buying | Tenant | [Trade cycles](/domain-specs/trade-cycles/) |

## Documents

All documents follow the [core lifecycle](/core/documents/#lifecycle): Draft, Proposed, Submitted, Approved, Posted, Cancelled, Amended. "Posted" means confirmed and numbered. Orders use an ordinary number series that may have gaps. An entity may choose a gapless series (one with no missing numbers) for them [decision TRD-6]. Progress is a derived sub-state. "Stock" and "ledger" below assume the inventory module for stocked goods.

| Document | Sub-states | Stock ledger | General ledger | Requirement ids |
|---|---|---|---|---|
| Quotation | open, partly ordered, ordered, lost, expired | None | None | TRD-R-010 to TRD-R-017 |
| Proforma invoice | issued | None | None | TRD-R-050 to TRD-R-052 |
| Sales order | to deliver, to bill, on hold, closed, completed | None; inventory may hold a reservation | None | TRD-R-018 to TRD-R-030, TRD-R-039 to TRD-R-049 |
| Request for quotation, supplier quotation | reply state, ordered, expired | None | None | TRD-R-058 to TRD-R-063 |
| Purchase order | to receive, to bill, on hold, closed, delivered, completed | None | None | TRD-R-067 to TRD-R-080 |
| Blanket agreement | ordered quantity | None | None | TRD-R-071, TRD-R-072 |
| Delivery | to bill, partly billed, billed, returned, closed | Outward at engine cost | Cost of goods sold, stock on approval or sample expense; also the unbilled sales accrual where the entity accrues at each delivery [decision TRD-1] | STK-R-150 to STK-R-157, STK-R-175 to STK-R-178, STK-R-180 |
| Goods receipt | to bill, partly billed, billed, returned, closed | Accepted and rejected inward | Inventory against unbilled purchase accrual | STK-R-160 to STK-R-163, STK-R-165 to STK-R-167, STK-R-181, TRD-R-081 to TRD-R-083 |
| Sales return (goods received back) | credited or not | Inward | Inventory against cost of goods sold | TRD-R-093 to TRD-R-100, STK-R-156 |
| Supplier return | debit noted or not | Outward | See events | TRD-R-093 to TRD-R-099 |
| Landed cost | none | Value-only entries | Inventory against charge clearing | STK-R-130 to STK-R-133 |
| Drop-shipment confirmation | none | None | None | TRD-R-086 to TRD-R-088 |
| Installation record | none | None | None | TRD-R-057 |
| Invoice, bill, credit or debit note (core) | settlement status | Only a line that itself moves stock | Core rules | TRD-R-040, TRD-R-041 |

### How an order becomes an invoice without double posting

~~~mermaid
flowchart LR
  SO["Sales order: no posting"] --> DN["Delivery: stock and cost"]
  DN --> SI["Invoice from delivery: receivable, revenue, tax"]
  SO --> SI2["Invoice that moves stock: receivable, revenue, tax, stock and cost"]
  SO --> SI3["Invoice before delivery: receivable, revenue (deferred if the entity chooses), tax"]
  SI3 --> DN2["Delivery: stock, cost, release of any deferred revenue"]
~~~

1. Each invoice line has exactly one stock source: a delivery line it is linked to, itself (it moves stock), or none (service, drop shipment or not yet delivered). A line linked to a delivery never moves stock. Allow later dispatch proof against the same movement, with no second stock effect. [review S2-17]
2. Purchases mirror this. A bill line linked to a receipt line clears the accrual (`J034`). A bill line that itself receives stock posts `J032`.
3. Billed and delivered quantities are derived from the links. A second billing of the same quantity, or billing above the [billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts), is a check at level warn; the entity may raise it. An override is recorded (who, when, what the check said, any reason) and shown on the exception list. [decision SWEEP-R1-8]
4. The event key includes the source document and line, so a retry posts nothing twice.
5. An advance against an order stays a core advance (`J012`, `J038`) and is applied to the invoice (`J014`, `J039`). The order shows the derived advance balance.
6. Goods invoiced before delivery follow the entity's accounting policy. By default revenue is recognised at invoice, and a period-end list shows the goods invoiced and not delivered. As an option, per entity or item group, revenue is deferred until delivery [decision TRD-7].

[review S2-17] Split combined lines into allocations by fulfilment line and stock source. Check exposure and claim the unconsumed quantities, accrual amounts and cost links atomically in stable order. A distinct extra bill may exceed the ceiling with a warning. Keep the excess unmatched and show the disputed amount. Never clear an accrual, consume an advance, move the same goods or recognise the same revenue twice. [core] [J191](/core/posting-rule-catalogue/) releases only unbilled accrual shares. Reconcile billed returns awaiting credit in supplier return clearing by return line. Reverse allocations by link on cancellation.

[review S2-17] For a bill before physical receipt, debit goods in transit if owned, otherwise pending delivery clearing, with eligible input tax separately, and credit payable. Receipt clears that debit into inventory or purchases for the matched share without another payable. Keep rejected goods in a separate custody quantity until ownership and valuation are resolved.

[review S2-17] Check recognition against contract, transfer and acceptance evidence at each event and close. Warn on mismatches with invoice defaults, preview deferral or accrual and align cost of sales with earned units. Track owned goods awaiting recognition separately. Compute earned unbilled accrual less active prior accruals including partial invoices and returns. Reverse only the share released. Test delivery 10, two closes, invoice 6 and return 1 unbilled. Three remain accrued.

## Events sent to the posting engine

Every event carries entity, branch, business date, source document, version and line, party, item, quantity, location, dimensions, the linked order and fulfilment lines, and the idempotency key. Inward events carry the accepted cost. Outward events carry no value. Tax comes from the tax engine.

The inventory account postings below apply under perpetual accounting. Under periodic accounting the purchases account takes the place of inventory where an event records a purchase, a supplier return, a supplier note or an added cost, and a stock movement alone writes its stock entry and no journal to an inventory account. The period-end stock entry is [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting). [decision INV-7]

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Goods received before bill (`J033`) | A receipt of stocked goods posts | Accepted and rejected quantity, order price | Inventory / unbilled purchase accrual | Cancel the receipt |
| Goods bill matched to receipt (`J034`) | A bill linked to receipts posts | Receipt lines | Unbilled purchase accrual and input tax / payable | Cancel the bill |
| Stock bill without receipt (`J032`) | A bill that receives stock posts | Cost including capitalised amounts | Inventory and input tax / payable | Cancel the bill |
| Stock sold (`J150`) | A delivery, or an invoice line that moves stock, posts | Customer | Cost of goods sold / inventory | Cancel the document |
| Goods on approval (`J164`) and samples (`J165`) | A delivery of that purpose posts | Reason | As in the catalogue | Return or cancel |
| Sales invoice, credit note, debit note (`J001`, `J002`, `J009`, `J011`) | The core document posts | Fulfilment links | Core rules | Core rules |
| Customer return of stock (`J010`) | A sales return posts | Original issue line | Inventory / cost of goods sold | Cancel the return |
| Purchase return after billing (`J036`) | A supplier confirms credit | Original bill line, return line | Payable / supplier return clearing for the billed share moved by J191, else stock or expense; reversed input tax; a price difference to purchase price difference | Cancel the note |
| Bill match with price difference (changes the [price difference line of `J034`](/core/posting-rule-catalogue/#receipt-accruals-and-bill-matching) for a module entity) [decision CAT] | A matched bill differs from the receipt; a standard-cost item posts the difference to purchase price difference instead, as the catalogue says | Receipt lines, difference | Accrual, input tax and charge clearing / payable | Cancel the bill |
| Added cost on stock: one rule in the kernel catalogue, listed once and raised by either this module or inventory [decision TRD-8] | Landed cost or a price difference reaches a receipt | Receipt line, amount | Inventory / charge clearing, or the reverse | Cancel the cost document |
| Supplier return of stock [decision CAT] | A supplier return document posts, before or after the bill | Original receipt line | Unbilled purchase accrual / inventory, so that the stock leaves once | Cancel the return |
| Delivered, not invoiced [decision CAT] | Period end (default) or each delivery, as the entity sets, for delivered lines that meet the recognition test [decision TRD-1] | Delivery lines, order price | Unbilled sales accrual / revenue | Reversed by the invoice that bills the line |
| Invoiced before delivery and its release, only where the entity defers revenue until delivery [decision TRD-7] [decision CAT] | Invoice posts before delivery; delivery later | Invoice and delivery lines | Receivable / deferred revenue and output tax; then deferred revenue / revenue | Core cancellation |
| Drop-shipped goods billed [decision CAT] | The supplier bill posts | Order link | Cost of goods sold and input tax / payable | Cancel the bill |
| Commission accrual (`J225`), only where the entity switches accrual on [decision TRD-4] | A commission figure is accrued | Sales partner or team member, amount | Commission expense / commission payable | A reversing entry |

### Unbilled receipts and deliveries

| Situation | Posted | Cleared by | What stays open |
|---|---|---|---|
| Received, not billed | At receipt: `J033` at order price or accepted cost | `J034` when the bill matches; a return before billing | Receipt lines with unbilled quantity |
| Delivered, not invoiced | By default, at delivery: cost only (`J150`); at period end: revenue accrual without tax. Where the entity accrues at each delivery: cost and revenue accrual, without tax, at delivery [decision TRD-1] | The invoice reverses the accrual for the quantity it bills, dated with the invoice | Delivery lines with unbilled quantity |

The tax engine is asked whether tax is due on a delivery that has no invoice. Where the rule pack requires an invoice at or before the movement and none exists, the delivery is a check at level warn that shows the statutory consequence. The delivery goes through, and the override is recorded (who, when, what the check said, any reason) and shown on the exception list. The invoice may also move the stock itself. [decision SWEEP-R1-1] Rejected goods carry no value unless the entity is billed for them and chooses to value them.

### Landed cost

1. The charge bill posts to charge clearing, with input tax where creditable (`J035` with charge clearing as the expense role). Non-creditable tax is added to the amount, as the tax engine marks it.
2. The landed cost document spreads the charge over receipt lines by quantity, value or manual shares (STK-R-131) and raises "added cost on stock" for each line.
3. The engine splits the effect between stock still on hand and movements already issued, using [valuation adjustment entries](/modules/module-contract/#back-dated-stock-movements). The receipt is not touched.
4. For imports, `J173` posts non-recoverable duty to trading stock. A module entity must post it to charge clearing and then raise the added cost, because the module's values reach a stock account only through stock events. A manual journal to a stock account is an exception route, not the way the module posts [decision CORE-8].

[review S2-19] Track estimated freight per shipment and receipt. Show estimated and actual margin side by side. Match the final charge to the estimate, reverse the corresponding provision and allocate only the net cost change. Serialize allocations on charge and receipt versions. Sum signed shares to the source amount, assigning rounding residue by stable line order. Warn on a zero basis, offer manual shares and leave unallocated value in clearing. A repeated allocation key cannot add value twice.

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT] Figures are synthetic. Each example balances.

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Bill match with price difference | Receipt 10,000, bill 10,400 plus tax 1,872 | Unbilled purchase accrual 10,000, input tax 1,872, charge clearing 400 | Payable 12,272 |
| Added cost for that difference | Same receipt | Inventory 400 | Charge clearing 400 |
| Landed cost: charge bill | Freight 1,000 plus tax 180 | Charge clearing 1,000, input tax 180 | Payable 1,180 |
| Landed cost: allocation | Two receipt lines valued 6,000 and 4,000 | Inventory 600 and 400 | Charge clearing 1,000 |
| Supplier return before billing | Accrued 2,000, engine cost 2,050 | Unbilled purchase accrual 2,000, purchase price difference 50 | Inventory 2,050 |
| Supplier discount on stock held (changes `J037`) | Credit 500 plus tax 90 | Payable 590 | Charge clearing 500, input tax 90 |
| Added cost for that discount | Same | Charge clearing 500 | Inventory 500 |
| Delivered, not invoiced, at 30 November | Order price 12,000 | Unbilled sales accrual 12,000 | Revenue 12,000 |
| Its reversal, with the invoice of 3 December | Invoice 12,000 plus tax 2,160 posts under `J001` | Revenue 12,000 | Unbilled sales accrual 12,000 |
| Invoiced before delivery, where the entity defers revenue [decision TRD-7] | Invoice 10,000 plus tax 1,800 | Receivable 11,800 | Deferred revenue 10,000, output tax 1,800 |
| Release on delivery, where revenue was deferred [decision TRD-7] | Same | Deferred revenue 10,000 | Revenue 10,000 |
| Drop-shipped goods billed | Cost 5,000 plus tax 900 | Cost of goods sold 5,000, input tax 900 | Payable 5,900 |

A drop shipment confirmed to the customer before the supplier bill arrives is accrued with `J099`, using cost of goods sold as the expense role. Reverse the matched J099 share when the supplier bill posts. For J225 debit commission payable on settlement, with only the difference to expense. Pass withholding facts at both accrual and payment. [review S2-18]

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| Receivables, payables, advances | Core open items. The module adds no second sub-ledger |
| Unbilled purchase accrual (the same role as inventory's goods received not billed) | Receipt lines with unbilled quantity, at receipt value |
| Unbilled sales accrual | Delivered, unbilled lines accrued and not yet reversed |
| Deferred revenue, commission payable, pending delivery and drop shipment accrual | Unreleased invoice shares, unpaid earnings, unmatched early bills and outstanding confirmations respectively [review S2-18] |
| Charge clearing | Charge bills and differences not yet allocated, less allocations still awaiting a bill |
| Stock on approval (with inventory) | Delivery lines out on approval |

- The reconciliation report lists, per account and date, the sub-ledger total, the ledger balance, the difference and the open lines with their age. A manual journal to these accounts is allowed, with a warning, at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. Its amount is shown as an unallocated item (one not yet tied to a receipt, delivery, charge or open item) on that account's reconciliation until someone assigns it. On receivables and payables, a manual journal still needs the special permission, the party and a bill reference, as for any [manual journal](/workflows/journals-and-adjustments/#manual-journal); such a line is already tied to its open item. [decision CORE-10] Stock on approval is a stock account, so under perpetual accounting a manual journal there is shown as a "manual inventory adjustment" line instead; under periodic accounting the period-end stock entry absorbs it and no separate line is shown [decision CORE-8].
- Close checklist task: each difference is zero, with unallocated items [decision CORE-10] and manual inventory adjustments [decision CORE-8] shown on their own lines; every delivered, unbilled line is accrued or marked as not yet earned with a reason; goods invoiced and not delivered are listed [decision TRD-7]; receipt lines without a bill and charges without an allocation are reviewed; no delivery or receipt dated in the period is waiting to post.
- Purchase price difference is a profit and loss account, not a control account.

## Adoption of the domain specification

"Read" means the requirement text was read.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Rules shared by orders | TRD-R-001 to TRD-R-009, TRD-R-339 | Adopted. Changed: status and progress are projections (TRD-R-001, TRD-R-002, TRD-R-003) (C2, C6) | Read |
| Quotations | TRD-R-010 to TRD-R-017, TRD-R-338 | Adopted. Changed: TRD-R-017 subtracts what was already ordered or invoiced. Lead handling in TRD-R-011, TRD-R-016 not adopted | Read |
| Sales orders | TRD-R-018 to TRD-R-030, TRD-R-340 | Adopted. Changed: TRD-R-026 to TRD-R-028 use core states and versions (C6) | Read |
| Credit limits and holds | TRD-R-031 to TRD-R-038, TRD-R-341 | Changed: one credit and hold policy with the core. The entity may set a different credit level for order, delivery and invoice; the default is warn at every stage [decision TRD-2] | Read |
| Documents from an order | TRD-R-039 to TRD-R-049, TRD-R-337 | Adopted. Work orders (TRD-R-337, part of TRD-R-049) belong to manufacturing | Read |
| Proforma | TRD-R-050 to TRD-R-052 | Adopted | Read |
| Commission | TRD-R-053, TRD-R-054 | Adopted. Commission is reported by default; accrual is an option the entity can switch on [decision TRD-4] | Read |
| Bundles and installation | TRD-R-055 to TRD-R-057, STK-R-140, STK-R-141 | Adopted | Read |
| Sourcing and scorecard | TRD-R-058 to TRD-R-066 | Adopted as an optional feature of the product; built later [decision TRD-3] | Read |
| Purchase orders | TRD-R-067 to TRD-R-080 | Adopted. Changed: TRD-R-074, TRD-R-077 by versions; TRD-R-078 as a projection (C2) | Read |
| Receiving and billing | TRD-R-081 to TRD-R-085 | Adopted. TRD-R-085 belongs to manufacturing | Read |
| Drop shipment | TRD-R-086 to TRD-R-088 | Changed: TRD-R-087 records confirmations, it edits nothing (C2) | Read |
| Over-fulfilment limits | TRD-R-089 to TRD-R-092 | Adopted. Changed: going over a quantity allowance is a check at level warn by default; an entity may raise it up to stop, and an override is recorded and shown on the exception list [decision F2]. The core billing ceiling governs amounts; going over it, or billing a quantity a second time, is a check at level warn that the entity may raise [decision SWEEP-R1-8] | Read |
| Returns | TRD-R-093 to TRD-R-100 | Adopted on the [core return tests](/core/documents/#returns-credit-and-debit-notes). Cost follows the original issue and its adjustments (C3) | Read |
| Prices and pricing rules | TRD-R-101 to TRD-R-123 | Adopted. Changed: TRD-R-105 price write-back is an audited master change. For TRD-R-113, decision tables are the default for a rule's condition. A free expression is also allowed, in a restricted expression language that can only read the document and return a value; it is versioned and can be tested before use [decision TRD-5] | Read |
| Schemes and coupons | TRD-R-124 to TRD-R-127 | Adopted. Changed: TRD-R-125 makes new rule versions | Read |
| Loyalty | TRD-R-128 to TRD-R-131 | Left to the [core rules](/workflows/sales-and-receivables/#loyalty-points), which work with or without the counter; [point of sale](/modules/point-of-sale/) applies them at the counter [decision POS-7] | Read |
| Shipping charges | TRD-R-132, TRD-R-133 | Adopted as charge lines that the tax engine then taxes (C7) | Read |
| Tax templates and tax rules | TRD-R-134 to TRD-R-141 | Not adopted; the tax engine and packs decide (C7, C10) | Read |
| Withholding | TRD-R-142 to TRD-R-151 | Not adopted (C7, C10) | Read |
| Buying and selling validation, defaults | TRD-R-201 to TRD-R-209 | Adopted as server validation. Subcontracting (TRD-R-207) to manufacturing; budget (TRD-R-208) to the core | Read |
| Purchase valuation | TRD-R-210 to TRD-R-217 | Changed: the tax engine says which amounts enter cost; TRD-R-217 expense pair not adopted | Read |
| Internal transfers and receipt stock movements | TRD-R-218 to TRD-R-227 | Left to inventory and the kernel; cancellation per C2 | Read |
| Assets on purchase | TRD-R-228, TRD-R-229 | Left to fixed assets; nothing is deleted (C2) | Read |
| Progress and returned quantities | TRD-R-230 to TRD-R-233 | Adopted | Read |
| Costing and sales stock posting | TRD-R-234 to TRD-R-245 | Changed: the kernel computes cost (C1); TRD-R-241 becomes a visible learned rule | Read |
| Lead, opportunity and other statuses | TRD-R-246, TRD-R-247 | Lead and opportunity not adopted; pick list status to inventory; counter statuses to point of sale | Read |
| Entry-time behaviour | TRD-R-248 to TRD-R-281 | Adopted on the server for every entry path (C9). Payment requests are core | Read |
| Packages and putaway | TRD-R-282 to TRD-R-284 | Left to inventory, except bundle import | Read |
| Return valuation and mapping | TRD-R-285 to TRD-R-290 | Adopted; values come from the ledger | Read |
| Cost lookup, conversion, rounding | TRD-R-291 to TRD-R-296 | Lookup belongs to the kernel; TRD-R-296 replaced by [platform rounding](/core/configuration-model/#rounding) | Read |
| Landed cost and old subcontracting | TRD-R-297 to TRD-R-299 | TRD-R-297 replaced by added-cost events (C2); the rest to manufacturing or not adopted | Read |
| Posting controls, bins, batches | TRD-R-300 to TRD-R-313 | Left to kernel and inventory; two locks only (C3) | Read |
| Party change, terms, advances, exchange | TRD-R-314 to TRD-R-321 | Core rules govern terms, accounts, advances and rates | Read |
| Pricing reset, inspection, form data | TRD-R-322 to TRD-R-325 | Pricing reset adopted; inspection to inventory | Read |
| Budget checks | TRD-R-326 to TRD-R-329 | Left to the core | Read |
| Tracked valuation, revaluation, return lookups | TRD-R-330 to TRD-R-336 | Valuation is the kernel's; TRD-R-332 and write-back in TRD-R-335 not adopted (C2, C3) | Read |
| Delivery and receipt documents | STK-R-150 to STK-R-157, STK-R-160 to STK-R-163, STK-R-165 to STK-R-168, STK-R-170 to STK-R-178, STK-R-180 to STK-R-188, STK-R-190 to STK-R-198 | Adopted here for commercial rules. Changed: STK-R-153, STK-R-162 cancel by reversal; STK-R-155, STK-R-170 billed figures are projections; STK-R-168 becomes added cost (C2, C3) | Read |
| Landed cost | STK-R-130 to STK-R-133 | Changed: STK-R-133 replaced by added-cost events (C2) | Read |
| Price lists and line defaults | INV-R-037 to INV-R-042 | Provisionally adopted with the prices above (C5) | Not reviewed |

## Where our invariants change the source behaviour

1. Design decision: progress is derived. The source writes delivered, billed and ordered figures back onto submitted documents and their rows (TRD-R-002, TRD-R-013, TRD-R-075, STK-R-155, STK-R-170). This conflicts with C2 and C6 for posted documents. Options are stored counters or a projection from links. We use a rebuildable projection, recomputed from all posted linked lines.
2. Design decision: a confirmed order changes by version. The source edits items of a submitted order in place (TRD-R-028, TRD-R-077). The core allows cancel, amend or adjust. We amend: a new version with stable line identifiers, checked again for limits and ceilings. Use the [nonfinancial document lifecycle](/core/documents/#lifecycle) for the confirmed order. No journal arises from confirmation alone. [review S2-62]
3. Design decision: cancellation adds reversals. The source flips statuses, marks ledger rows cancelled or deletes linked records (TRD-R-026, TRD-R-074, TRD-R-226, TRD-R-299, STK-R-153, STK-R-162). Options are flags or linked reversals. We reverse. A date before the stock lock date or in a locked period never refuses the cancellation: an actor with the right to post there posts on that date, and for anyone else it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2].
4. Design decision: late cost never re-rates a receipt. The source rewrites receipt lines and reposts stock and accounts (STK-R-133, STK-R-168, TRD-R-297, TRD-R-332, TRD-R-335). Options are to re-rate or to add cost. We add cost and let the engine adjust issued quantities (C3).
5. Design decision: a direct delivery is a record of its own. The source edits the received quantity on the submitted purchase order (TRD-R-087). We post dated confirmation records and derive the quantity; a mistake is reversed.
6. Design decision: the module is the pricing system. The core applies price lists and typed discounts only, and leaves automatic rules, schemes and freight to the sending system (`GD-A-049`, `GD-A-046` on [sales and receivables](/workflows/sales-and-receivables/#pricing-and-charges)). With the module enabled, the platform is that system (TRD-R-109 to TRD-R-125, TRD-R-133). Each line records the price list, rule and version. That core page needs the change.
7. Design decision: one credit policy. The source blocks or lets a role override at order, delivery and invoice (TRD-R-035, TRD-R-036). Offer all six levels in the module contract. [review S2-21] Options are two policies or one. One setting applies by default at order confirmation, delivery and invoice. The entity may set a different level for each. The default level is warn at every stage. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. Exposure is as the core defines it [decision TRD-2].
8. Design decision: over-billing is warned, not refused. The source refuses (TRD-R-090), and the core also routes the bill to an exception queue (`GL-C-035`). Billing above the core ceiling, or billing a quantity a second time, is a check at level warn; the entity may raise it. An override is recorded and shown on the exception list. [decision SWEEP-R1-8]
9. Design decision: calculations run on the server. The source applies several in the form only (TRD-R-248, TRD-R-249, TRD-R-269). Every entry path, including agents and imports, gets the same result (C9).
10. Design decision: the module computes no tax. The source holds tax templates, rules, row arithmetic and withholding with its own journals (TRD-R-134 to TRD-R-151). We pass facts to the tax engine and store what it returns.
11. Design decision: cost follows the tax engine's marks. The source derives capitalised tax from rates, and the last row takes a remainder (TRD-R-213, TRD-R-215). We capitalise only the rows marked as changing item cost, spread by the core remainder rule.
12. Design decision: rules are versioned. Saving a scheme overwrites, deletes or disables generated rules (TRD-R-125). We create new effective-dated versions so that old lines still explain their price.
13. Design decision: revenue for unbilled deliveries. The source posts only cost at delivery (STK-R-180). Options are revenue at every delivery, an accrual at period end, or nothing. The entity chooses: accrue at period end (default) or at each delivery. The default keeps one revenue posting for the usual case and matches the books at each close [decision TRD-1].
14. Design decision: billing a quotation quantity a second time is warned. The source subtracts nothing when invoicing from a quotation (TRD-R-017). We subtract quantity already ordered or invoiced from what is proposed. Billing that quantity again is a check at level warn; the entity may raise it. [decision SWEEP-R1-8]

## Settings and rule-pack parameters

| Setting | Level | Default |
|---|---|---|
| Check on negative commercial prices (exchange rates must be positive), [review S2-21] repeated items, zero-quantity lines and a second order for the same customer purchase order; stop stays available [decision F2] | Entity, per side | Warn |
| Quotation validity days; check on an order from an expired quotation, with stop available [decision F2] | Entity | None; warn |
| Same rate as source: on, check level (stop stays available), override role [decision F2] | Entity, per side | Off; warn |
| Validate selling price floor. When on, a price below the floor, or a discount above the item's maximum, is a check at level warn by default; stop stays available [decision F2] | Entity | Off |
| Over-delivery, over-receipt, over-order, over-picking and agreement allowances. Going over one is a check at level warn by default; stop stays available [decision F2] | Entity, item | 0 |
| Over-billing allowance, applied by the [core billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts). Going over it, or billing a quantity a second time, is a check at level warn; the entity may raise it [decision SWEEP-R1-8] | Entity, item | 0 |
| Require order for bill or invoice; require receipt or delivery | Entity, with party exemptions | Off |
| Bill for rejected quantity; value rejected material | Entity | Off; off |
| Price fallbacks; write prices back from transactions | Entity | Off |
| Credit limit level at order confirmation, delivery and invoice [decision TRD-2] | Entity | One setting for all three, at warn; each may be set differently |
| When to accrue delivered, unbilled lines: at period end or at each delivery [decision TRD-1] | Entity | At period end |
| Revenue on goods invoiced before delivery: recognise at invoice, or defer until delivery [decision TRD-7] | Entity accounting policy, per entity or item group | Recognise at invoice |
| Commission accrual [decision TRD-4] | Entity | Off; commission is reported only |
| Order number series: ordinary, or gapless [decision TRD-6] | Entity | Ordinary; may have gaps |
| Proforma invoices; commission; scorecard | Entity | Off |

| Rule-pack parameter | Used for |
|---|---|
| Time by which an invoice is due for a movement of goods, and the purposes that may move without one | Delivery checks |
| Movement document (e-way bill) applicability and validity | Sub-state on deliveries and returns |
| Tax on advances; time limit and conditions for credit notes | Advances and returns |
| Electronic invoice applicability | Invoices and notes raised from module documents |
| Statutory payment limit for small suppliers | Due dates of bills from purchase orders |

### Supplier capture and claims

[review S2-20] [module: trade] Enrich one [core] [purchase bill proposal](/core/documents/#purchase-bill-capture) through its own operation, `purchase_bill`. The separate `trade.capture` operation was merged into it on 28 December 2026. Compare order and receipt shares by alias, pack factor, lot, MRP, free units and scheme. For distinct bills with similar numbers [ask for a reason](/workflows/purchases-and-payables/) by default. Apply F5 on conflicting levels and record the override. One original still posts once.

[module: trade] Attach scheme and price evidence to [core] [principal claims](/core/documents/#principal-and-supplier-claims) through the core `claim` operation. The separate `trade.claim` operation was merged into it on 28 December 2026. Return the same claim ID, recognised shares and expected versus realised margin. Use J037.1 to J037.4 through the posting engine.

## Operations for API and MCP

| Operation | Kind | MCP tool | Permission | What it does |
|---|---|---|---|---|
| `price.quote` | query | `find.get_price_quote` | `books.read` | Price of lines with the rules applied and why |
| `order.progress`, `trade.open_lines` | query | `analyse.run_report` | `books.read` | Delivered, billed and open quantities; unbilled lines and age; goods invoiced and not delivered [decision TRD-7] |
| `trade.reconcile` | query | `analyse.run_report` | `books.read` | Tie of accrual and clearing accounts |
| `credit.exposure` | query | `find.get_credit_exposure` | `books.read` | Exposure and limit of a party |
| `quotation.preview`, `.commit` | preview, commit | `draft.prepare_quotation` | `books.draft` and the sales grant | Create, amend or mark lost. A bid to a public buyer is a quotation of kind bid |
| `order.preview`, `.commit` | preview, commit | `draft.prepare_order` | `books.draft` and the order grant | Sales or purchase order, amendment, hold, close, reopen |
| `sourcing.preview`, `.commit` | preview, commit | `draft.prepare_sourcing` | `books.draft` and the purchase grant | Request for quotation, supplier quotation, agreement |
| `delivery.preview`, `.commit` | preview, commit | `draft.prepare_delivery` | `books.draft` and the stock grant | Delivery or drop-shipment confirmation |
| `acceptance.preview`, `.commit` | preview, commit | `draft.prepare_acceptance` | `books.draft` and the order grant | Accepted, rejected and disputed shares of what was delivered: buyer certificate, signed delivery proof, attendance, store sale report or billing link |
| `goods_receipt.preview`, `.commit` | preview, commit | `draft.prepare_goods_receipt` | `books.draft` and the stock grant | Goods receipt. Named `receipt` until 28 December 2026, which clashed with the money receipt |
| `goods_return.preview`, `.commit` | preview, commit | `draft.prepare_goods_return` | `books.draft` and the stock grant | Sales or supplier return. Named `return` until 28 December 2026, which clashed with the tax return |
| `bill_match.preview`, `.commit` | preview, commit | `draft.prepare_bill_match` | `books.draft` | Match a supplier bill to work orders, commitments or receipts, with advances applied once |
| `landed_cost.preview`, `.commit` | preview, commit | `draft.prepare_landed_cost` | `books.draft` and the stock grant | Allocation to stock, with adjustments shown, or an analytical split of an outbound expense |
| `load.preview`, `.commit` | preview, commit | `draft.prepare_load` | `books.draft` and the dispatch grant | Shipment, consignment, trip or handoff, with its legs, papers and custody |
| `service_cost.preview`, `.commit` | preview, commit | `draft.prepare_service_cost` | `books.draft` and the dispatch grant | Usage slip or hire, with its payer channel, payee and accrued cost |
| `route_session.preview`, `.commit` | preview, commit | `draft.prepare_route_session` | `books.draft` and the route grant | Open a selling run, record a visit or promise, close the run |
| `partner_statement.preview`, `.commit` | preview, commit | `draft.prepare_partner_statement` | `books.draft` | Commission or royalty for a partner and period |
| `order.to_invoice.preview`, `.commit` | preview, commit | `draft.prepare_order_billing` | `books.draft` | Draft core invoice or bill from orders and fulfilments |
| `accrual.unbilled.preview`, `.commit` | preview, commit | `draft.prepare_unbilled_accrual` | `books.draft` | Period-end accrual of delivered, unbilled lines, for entities that accrue at period end [decision TRD-1] |
| `pricing_rule.preview`, `.commit` | preview, commit | `draft.prepare_pricing_rule` | `books.draft` and the pricing grant | Price lists, rules, tariffs, schemes, coupons (administrative) |
| `document.cancel.preview`, `.commit` ([core]) | preview, commit | `post.reverse_document` | `books.post` and the reversal grant | Reversal with its effects. Named `trade.document.cancel` until 28 December 2026 |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names. An MCP tool saves a draft or a proposal. `post.post_document` posts it.

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| An outside system takes orders and invoices | Its documents or summaries arrive by feed; the module's orders are not used for that stream. One source per stream (C8) |
| Outside stock system, module orders | The stock feed owns stock value. Module receipts and deliveries are quantity records only: no `J033`, `J150` or `J010`. Bill lines post to the account the feed design uses and their cost is sent to the stock system |
| Outside stock system reports deliveries | Deliveries may arrive as records against orders with source keys; they update progress and post nothing |
| Moving from feed to module | On any date (inside a period: a check at level ask for a reason) [decision SWEEP-R1-6]: reconcile the feed's accrual and stock balances, bring open orders and unbilled lines, tie out |
| Moving from module to feed | On any date. Bill, return or hand over every open line with a matching opening balance, and close the accounts. A line or balance left over is a check at level ask for a reason; its document stays readable and is finished or cancelled in the core [decision SWEEP-R1-6] |

## Distributor records and commitments

[module: trade] Extend MOD-TRD-R-013, MOD-TRD-R-018 and MOD-TRD-R-022 under [C1 to C10](/modules/module-contract/) for wholesale, pharmacy, farm inputs, equipment, projects and mobile retail. Warn on missing ties and inconsistent quantities. Ask for a reason on overlapping claims, customer money and exit differences. The names in the tables of this section and of the two sections after it are the operations listed [above](#operations-for-api-and-mcp), or core operations where marked.

| [module: trade] Operation | Inputs and effect |
|---|---|
| [core] `purchase_bill`, `sales_invoice`, `note` | Cross-reference principal system, file row, photo region, issued sale, document line, pack factor and device revision to the [core] origin. Classify purchase, sale, note or evidence before matching. An already issued sale links its copy. Changed units show a proposed difference |
| [core] `claim` | Freeze notice time, terms version, location, serial or lot, entitled owner, source bill and stock position. Subtract previous eligible quantity consumed under the same benefit. Distinguish debtor from distributor or broker. Lock snapshot shares when accepting. A new notice can only adjust a previously earned share by difference |
| `route_session` | Open a versioned run with operator, credit snapshot, visits, promises and load references. Link [core] receipts and [module: inventory] counts. Close with unvisited stops, missing handovers and differences assigned. Routing vehicles stays external |
| `bill_match` | Per work order show agreed plus approved changes less cancelled and received shares. Show received unbilled separately from AP. Deduct unapplied committed advances once from cash still required. Reconcile J034 and J187 by conversion receipt, accepted bill amount, release and undo |
| [core] `report.run` on exit | Pin source cut, principal and agreement revision. Reconcile titled goods, off-book custody, returns, open debt, unapplied notes, incentives and unresolved claims to individual controls. Expose corrections since that cut. Ending the agreement writes off nothing |

[pack] Configure distribution file maps, route names, benefit terms, price tolerances and the exit worksheet.

## Orders and acceptance

[module: trade] MOD-TRD-R-004, MOD-TRD-R-005 and MOD-TRD-R-013 extend order lineage for public bids, textile stores, franchise retail, catering and education. Use [J001, J009, J193, J194 and J225](/core/posting-rule-catalogue/) under C1, C6 and C7.

- [module: trade] Record bid lot, offer version, award and revisions by stable line. Allocate delivered, accepted, rejected and disputed quantities with objection evidence and separate contract payment anchors. Acceptance does not infer invoicing. Link signed attendance or measured units to service order and period.
- [module: trade] Preserve dispatch and transport proof, approval quantity, store identity, event sequence, correction and independent return and billing clocks. Overlapping store reports consume each event once. A provisional return links inspection, dispute and intake separately. Choose one commercial route per share, credit, repurchase or no concession. A subsequent change unwinds the old route first.
- [module: trade] Supply measured service and return facts to [core] [PTN-04](/multi-entity/patterns/) for royalty statements. Version commission terms by interval, basis, partner and trigger. Link qualifying collection shares, net returns and prior statements. Current due equals cumulative earned less prior booked net. Adjust or claw back only the delta through J225 and send previous withholding and changed facts to [core] TAX-05.

[pack] Supply lot forms, clocks, attendance units, acceptance thresholds and royalty bases. Warn on disputed counts, overdue approval and ambiguous terms. Ask for a reason on contested offsets.

## Loads and service costs

[module: trade] Extend MOD-TRD-R-005, MOD-TRD-R-008 and MOD-TRD-R-010 with delivery evidence for transport, exports, imports, marketplaces and wholesale. Use [J035, J097.1, J099 and J187.1 to J187.2](/core/posting-rule-catalogue/) through [C1 to C10](/modules/module-contract/). Dispatch optimisation and carrier operations stay outside.

| [module: trade] Registered action | Result |
|---|---|
| `load` | Book grouped loads by order and package. Link cargo quantity and custody across legs with dated tariff, readings, handoff and remaining balance. Transfers alone never bill |
| `delivery`, `acceptance` | Bind delivery, rejection, shortage and invoice shares to signed proof. Compare billed freight with scale or dimensional weight, volume, unit factor and contract basis by leg |
| `service_cost` | Connect usage to one payer channel, owner, broker role and verified payee. Show commitments and service accruals separately. Release accrued cost only by matched performed share. Customer billing and supplier cost run independently |
| [core] `claim` | Pass original charge, cause and supported offsets to the [core] claim desk. Admitted offsets use J007.1 |
| `landed_cost` | Split by shipment and original allocation with measured bases. Compare charged quantity to partial estimate coverage before J187.2. Replay issued cost via J186. Outbound expense shares are analytical only. Show the unallocated remainder in both views |

[pack] Set document names, tariff bands, proof templates, volume factors and variance tolerances. Warn on missing legs or bases. Ask for a reason on disputed custody or payee authority.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-TRD-R-001 | The module posts only through events and holds no ledger write access | C1 |
| MOD-TRD-R-002 | Quotations, orders and sourcing documents post nothing | C1, TRD-R-024 |
| MOD-TRD-R-003 | Use core documents for trade open items and tax events. Accruals such as J225 reconcile separately [review S2-16] | C7, Design decision: one path to tax |
| MOD-TRD-R-004 | Each invoice or bill line has one stock source: a fulfilment line, itself or none | C1, Design decision: no double posting |
| MOD-TRD-R-005 | Billed, delivered and received figures are derived from posted links and can be rebuilt | C2, TRD-R-002 |
| MOD-TRD-R-006 | For module stock accrue owned unbilled receipts. A matched bill clears the covered receipt value [review S2-17] | C4, STK-R-181 |
| MOD-TRD-R-007 | A price difference between bill and receipt posts to charge clearing and becomes added cost; for a standard-cost item it posts to purchase price difference [decision CAT] | C3, STK-R-168 |
| MOD-TRD-R-008 | Delivered, unbilled lines that are earned are accrued at period end (default) or at each delivery, as the entity sets, and reversed by the invoice, with no tax line [decision TRD-1] | C4, C7 |
| MOD-TRD-R-009 | An invoice before delivery recognises revenue at invoice by default, and the goods not delivered are listed at period end. Where the entity's accounting policy defers, per entity or item group, revenue is deferred until delivery [decision TRD-7] | [sales and receivables](/workflows/sales-and-receivables/#revenue-timing) |
| MOD-TRD-R-010 | Landed cost posts added-cost events and changes no posted receipt | C2, C3, STK-R-133 |
| MOD-TRD-R-011 | A stock account receives module values only through stock events | C4 |
| MOD-TRD-R-012 | Module documents use the core lifecycle, numbering, lineage and approval | C6 |
| MOD-TRD-R-013 | A change to a confirmed order is a new version with stable line identifiers | C6, TRD-R-028 |
| MOD-TRD-R-014 | Cancellation posts reversals and is never refused for a locked date. An actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | C2, C3 |
| MOD-TRD-R-015 | Tax and withholding come from the tax engine; no module setting holds a rate | C7, C10 |
| MOD-TRD-R-016 | Each priced line records its price list, rule and version | `GD-A-049`, TRD-R-120 |
| MOD-TRD-R-017 | Coupon use is checked and counted atomically and given back on cancellation | TRD-R-127 |
| MOD-TRD-R-018 | One credit and hold policy applies to orders, deliveries and invoices. By default one credit setting covers all three, at warn; the entity may set a different level for each [decision TRD-2] | TRD-R-036, Design decision: one policy |
| MOD-TRD-R-019 | Party and item fields are extensions of the core record | C5 |
| MOD-TRD-R-020 | Without inventory, fulfilment documents post no stock value | C8 |
| MOD-TRD-R-021 | The module posts no stock event for an entity, branch and business date [decision SWEEP-R1-6] whose stock source is a feed [decision MC-4]. Route distinct evidence to the owner under C8. A cut-over changes the source [review S2-21] [decision SWEEP-R1-5] | C8 |
| MOD-TRD-R-022 | The reconciliation report and close task cover every accrual and clearing account | C4 |
| MOD-TRD-R-023 | Every write is a registered operation with preview showing stock entries, journal, tax and limit checks | C9 |
| MOD-TRD-R-024 | Orders, reorders and reminders suggested by an agent are proposals | C6, [principles](/ai/principles/#3-proposals-not-mutations) |

## Decisions taken

1. Accrue delivered, unbilled lines at period end, or at each delivery?

   Decision (27 December 2026): An entity setting: at period end (default) or at each delivery. [decision TRD-1]

2. Is the credit limit action at order confirmation and delivery the same as at invoice?

   Decision (27 December 2026): One setting by default. The entity may set a different level for order, delivery and invoice. The default level is warn at every stage. [decision TRD-2]

3. Is supplier sourcing (requests for quotation and scorecard) in the first release?

   Decision (27 December 2026): It is in the product as an optional feature, built later. [decision TRD-3]

4. Is commission only reported, or also accrued?

   Decision (27 December 2026): Reported by default. Accrual is an option the entity can switch on. [decision TRD-4]

5. May a price rule's condition be a free expression (TRD-R-113)?

   Decision (27 December 2026): Decision tables are the default. A free expression is also allowed, in a restricted expression language that can only read the document and return a value. It is versioned and can be tested before use. [decision TRD-5]

6. Are orders numbered in a legal series?

   Decision (27 December 2026): They use an ordinary series that may have gaps. An entity may choose a gapless series. [decision TRD-6]

7. Is the billed-before-delivery deferral the default for goods?

   Decision (27 December 2026): It is an entity accounting policy. The default is to recognise at invoice, with a period-end list of goods invoiced and not delivered. The option is to defer until delivery, per entity or item group. [decision TRD-7]

8. Does inventory or this module own the added-cost posting rule?

   Decision (27 December 2026): Neither. It is in the kernel catalogue, listed once, and either module raises it. [decision TRD-8]
