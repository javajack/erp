---
title: "Selling and buying module"
description: "Quotations, orders, delivery, receipt, returns, pricing and landed cost on top of the core's invoices and the kernel's two ledgers."
sidebar:
  order: 3
---

This page says how selling and buying attaches to our kernel. The behaviour is in the domain specifications for trade cycles ([part 1](/domain-specs/trade-cycles/), [part 2](/domain-specs/trade-cycles-2/), [part 3](/domain-specs/trade-cycles-3/), prefix TRD) and, for delivery, receipt and landed cost, in [stock documents part 2](/domain-specs/inventory-documents-2/) (prefix STK). Invoices, bills, receipts and payments stay in the core: [sales and receivables](/workflows/sales-and-receivables/) and [purchases and payables](/workflows/purchases-and-payables/). The [module contract](/modules/module-contract/) is binding.

## Purpose and boundary

The module handles what is agreed and what moves before and around the invoice.

| Inside the module | Left elsewhere |
|---|---|
| Price lists, item prices, pricing rules, promotional schemes, coupons, shipping charge rules | Tax and withholding: [tax engine](/core/tax-engine/) |
| Quotations, proforma invoices, sales orders, blanket agreements | Invoices, bills, credit and debit notes, receipts, payments, advances, open items: core |
| Requests for quotation, supplier quotations, supplier scorecard, purchase orders | Stock ledger and valuation: kernel. Issues, transfers, pick lists, reservations, packing, inspection, batches and serials: [inventory](/modules/inventory/) |
| Delivery and goods receipt documents, sales and supplier returns of goods | Counter billing, shifts, loyalty points, gift vouchers: [point of sale](/modules/point-of-sale/) |
| Landed cost, drop shipment, product bundles, sales partner and team commission figures, installation records | Subcontracting: [manufacturing](/modules/manufacturing/). Assets bought or sold: [fixed assets](/modules/assets-and-projects/). Leads, opportunities and delivery trips: outside the product |

### Where the line runs

The core invoice or bill is the only document that creates a receivable, a payable or a tax line. No module document before it does. A module document may move stock and post the matching cost or accrual.

| Step | Owner | Creates receivable, payable or tax | Posts to a ledger |
|---|---|---|---|
| Quotation, order, proforma, request for quotation, supplier quotation | Module | No | No |
| Delivery, goods receipt | Module | No | Stock and cost or accrual, when the entity runs [inventory](/modules/inventory/) |
| Invoice, bill, credit note, debit note | Core | Yes | Yes |
| Receipt, payment, advance, refund | Core | Settles or creates advances | Yes |

A business that does not need orders goes on using core invoices and bills exactly as before.

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core: parties, items, documents, invoices, posting and tax engines"] --> TRD["Selling and buying"]
  INV["Inventory"] -.->|"stocked goods"| TRD
  TRD --> POS["Point of sale (requires)"]
  TRD -.-> AST["Fixed assets and projects (uses)"]
  TRD --> SEC["Sector packs that trade goods or services"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only |
| Uses | Inventory, for stocked goods |
| Required by | Point of sale |
| Enable | From a period start. Needs number series, approval rows and, where receipts and deliveries are to post, the unbilled purchase accrual, unbilled sales accrual, charge clearing and purchase price difference accounts. Open orders are brought in as documents that post nothing. Open unbilled receipts and deliveries are brought in line by line and tied to the accrual balances |
| Disable | From a period boundary, after point of sale is disabled, with no open order, no unbilled receipt or delivery and zero accrual and clearing balances, or those balances handed to a feed |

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

All documents follow the [core lifecycle](/core/documents/#lifecycle): Draft, Proposed, Submitted, Approved, Posted, Cancelled, Amended. "Posted" means confirmed and numbered. Progress is a derived sub-state. "Stock" and "ledger" below assume the inventory module for stocked goods.

| Document | Sub-states | Stock ledger | General ledger | Requirement ids |
|---|---|---|---|---|
| Quotation | open, partly ordered, ordered, lost, expired | None | None | TRD-R-010 to TRD-R-017 |
| Proforma invoice | issued | None | None | TRD-R-050 to TRD-R-052 |
| Sales order | to deliver, to bill, on hold, closed, completed | None; inventory may hold a reservation | None | TRD-R-018 to TRD-R-030, TRD-R-039 to TRD-R-049 |
| Request for quotation, supplier quotation | reply state, ordered, expired | None | None | TRD-R-058 to TRD-R-063 |
| Purchase order | to receive, to bill, on hold, closed, delivered, completed | None | None | TRD-R-067 to TRD-R-080 |
| Blanket agreement | ordered quantity | None | None | TRD-R-071, TRD-R-072 |
| Delivery | to bill, partly billed, billed, returned, closed | Outward at engine cost | Cost of goods sold, stock on approval or sample expense | STK-R-150 to STK-R-157, STK-R-175 to STK-R-180 |
| Goods receipt | to bill, partly billed, billed, returned, closed | Accepted and rejected inward | Inventory against unbilled purchase accrual | STK-R-160 to STK-R-167, STK-R-181, TRD-R-081 to TRD-R-083 |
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
  SO --> SI3["Invoice before delivery: receivable, deferred revenue, tax"]
  SI3 --> DN2["Delivery: stock, cost, release of deferred revenue"]
~~~

1. Each invoice line has exactly one stock source: a delivery line it is linked to, itself (it moves stock), or none (service, drop shipment or not yet delivered). A line linked to a delivery never moves stock. A line that moves stock cannot later be delivered.
2. Purchases mirror this. A bill line linked to a receipt line clears the accrual (`J034`). A bill line that itself receives stock posts `J032`.
3. Billed and delivered quantities are derived from the links. The [billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts) refuses a second billing of the same quantity.
4. The event key includes the source document and line, so a retry posts nothing twice.
5. An advance against an order stays a core advance (`J012`, `J038`) and is applied to the invoice (`J014`, `J039`). The order shows the derived advance balance.

## Events sent to the posting engine

Every event carries entity, branch, business date, source document, version and line, party, item, quantity, location, dimensions, the linked order and fulfilment lines, and the idempotency key. Inward events carry the accepted cost. Outward events carry no value. Tax comes from the tax engine.

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Goods received before bill (`J033`) | A receipt of stocked goods posts | Accepted and rejected quantity, order price | Inventory / unbilled purchase accrual | Cancel the receipt |
| Goods bill matched to receipt (`J034`) | A bill linked to receipts posts | Receipt lines | Unbilled purchase accrual and input tax / payable | Cancel the bill |
| Stock bill without receipt (`J032`) | A bill that receives stock posts | Cost including capitalised amounts | Inventory and input tax / payable | Cancel the bill |
| Stock sold (`J150`) | A delivery, or an invoice line that moves stock, posts | Customer | Cost of goods sold / inventory | Cancel the document |
| Goods on approval (`J164`) and samples (`J165`) | A delivery of that purpose posts | Reason | As in the catalogue | Return or cancel |
| Sales invoice, credit note, debit note (`J001`, `J002`, `J009`, `J011`) | The core document posts | Fulfilment links | Core rules | Core rules |
| Customer return of stock (`J010`) | A sales return posts | Original issue line | Inventory / cost of goods sold | Cancel the return |
| Purchase return after billing (`J036`) | A supplier confirms credit | Original bill line, return line | Payable / goods received not billed where a supplier return document moved the stock, else stock or expense; reversed input tax; a price difference to purchase price difference | Cancel the note |
| Bill match with price difference (proposed; changes the [price difference line of `J034`](/core/posting-rule-catalogue/#receipt-accruals-and-bill-matching) for a module entity) | A matched bill differs from the receipt; a standard-cost item posts the difference to purchase price variance instead, as the catalogue says | Receipt lines, difference | Accrual, input tax and charge clearing / payable | Cancel the bill |
| Added cost on stock (inventory proposal) | Landed cost or a price difference reaches a receipt | Receipt line, amount | Inventory / charge clearing, or the reverse | Cancel the cost document |
| Supplier return of stock (proposed) | A supplier return document posts, before or after the bill | Original receipt line | Unbilled purchase accrual / inventory, so that the stock leaves once | Cancel the return |
| Delivered, not invoiced (proposed) | Period end, for delivered lines that meet the recognition test | Delivery lines, order price | Unbilled sales accrual / revenue | Reversed by the invoice that bills the line |
| Invoiced before delivery and its release (proposed) | Invoice posts before delivery; delivery later | Invoice and delivery lines | Receivable / deferred revenue and output tax; then deferred revenue / revenue | Core cancellation |
| Drop-shipped goods billed (proposed) | The supplier bill posts | Order link | Cost of goods sold and input tax / payable | Cancel the bill |

### Unbilled receipts and deliveries

| Situation | Posted | Cleared by | What stays open |
|---|---|---|---|
| Received, not billed | At receipt: `J033` at order price or accepted cost | `J034` when the bill matches; a return before billing | Receipt lines with unbilled quantity |
| Delivered, not invoiced | At delivery: cost only (`J150`). At period end: revenue accrual without tax | The invoice reverses the accrual for the quantity it bills, dated with the invoice | Delivery lines with unbilled quantity |

The tax engine is asked whether tax is due on a delivery that has no invoice. Where the rule pack requires an invoice at or before the movement, the delivery is refused until one exists, or the invoice moves the stock itself. Rejected goods carry no value unless the entity is billed for them and chooses to value them.

### Landed cost

1. The charge bill posts to charge clearing, with input tax where creditable (`J035` with charge clearing as the expense role). Non-creditable tax is added to the amount, as the tax engine marks it.
2. The landed cost document spreads the charge over receipt lines by quantity, value or manual shares (STK-R-131) and raises "added cost on stock" for each line.
3. The engine splits the effect between stock still on hand and movements already issued, using [valuation adjustment entries](/modules/module-contract/#back-dated-stock-movements). The receipt is not touched.
4. For imports, `J173` posts non-recoverable duty to trading stock. A module entity must post it to charge clearing and then raise the added cost, because a stock account takes only stock events.

### Proposed additions to the posting catalogue

Figures are synthetic. Each example balances.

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
| Invoiced before delivery | Invoice 10,000 plus tax 1,800 | Receivable 11,800 | Deferred revenue 10,000, output tax 1,800 |
| Release on delivery | Same | Deferred revenue 10,000 | Revenue 10,000 |
| Drop-shipped goods billed | Cost 5,000 plus tax 900 | Cost of goods sold 5,000, input tax 900 | Payable 5,900 |

A drop shipment confirmed to the customer before the supplier bill arrives is accrued with `J099`, using cost of goods sold as the expense role.

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| Receivables, payables, advances | Core open items. The module adds no second sub-ledger |
| Unbilled purchase accrual (the same role as inventory's goods received not billed) | Receipt lines with unbilled quantity, at receipt value |
| Unbilled sales accrual | Delivered, unbilled lines accrued and not yet reversed |
| Charge clearing | Charge bills and differences not yet allocated, less allocations still awaiting a bill |
| Stock on approval (with inventory) | Delivery lines out on approval |

- The reconciliation report lists, per account and date, the sub-ledger total, the ledger balance, the difference and the open lines with their age. A manual journal to these accounts is refused.
- Close checklist task: each difference is zero; every delivered, unbilled line is accrued or marked as not yet earned with a reason; receipt lines without a bill and charges without an allocation are reviewed; no delivery or receipt dated in the period is waiting to post.
- Purchase price difference is a profit and loss account, not a control account.

## Adoption of the domain specification

"Read" means the requirement text was read.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Rules shared by orders | TRD-R-001 to TRD-R-009, TRD-R-339 | Adopted. Changed: status and progress are projections (TRD-R-001, TRD-R-002, TRD-R-003) (C2, C6) | Read |
| Quotations | TRD-R-010 to TRD-R-017, TRD-R-338 | Adopted. Changed: TRD-R-017 subtracts what was already ordered or invoiced. Lead handling in TRD-R-011, TRD-R-016 not adopted | Read |
| Sales orders | TRD-R-018 to TRD-R-030, TRD-R-340 | Adopted. Changed: TRD-R-026 to TRD-R-028 use core states and versions (C6) | Read |
| Credit limits and holds | TRD-R-031 to TRD-R-038, TRD-R-341 | Changed: one credit and hold policy with the core | Read |
| Documents from an order | TRD-R-039 to TRD-R-049, TRD-R-337 | Adopted. Work orders (TRD-R-337, part of TRD-R-049) belong to manufacturing | Read |
| Proforma | TRD-R-050 to TRD-R-052 | Adopted | Read |
| Commission | TRD-R-053, TRD-R-054 | Adopted as figures; no posting | Read |
| Bundles and installation | TRD-R-055 to TRD-R-057, STK-R-140, STK-R-141 | Adopted | Read |
| Sourcing and scorecard | TRD-R-058 to TRD-R-066 | Adopted | Read |
| Purchase orders | TRD-R-067 to TRD-R-080 | Adopted. Changed: TRD-R-074, TRD-R-077 by versions; TRD-R-078 as a projection (C2) | Read |
| Receiving and billing | TRD-R-081 to TRD-R-085 | Adopted. TRD-R-085 belongs to manufacturing | Read |
| Drop shipment | TRD-R-086 to TRD-R-088 | Changed: TRD-R-087 records confirmations, it edits nothing (C2) | Read |
| Over-fulfilment limits | TRD-R-089 to TRD-R-092 | Adopted; the core billing ceiling governs amounts | Read |
| Returns | TRD-R-093 to TRD-R-100 | Adopted on the [core return tests](/core/documents/#returns-credit-and-debit-notes). Cost follows the original issue and its adjustments (C3) | Read |
| Prices and pricing rules | TRD-R-101 to TRD-R-123 | Adopted. Changed: TRD-R-105 price write-back is an audited master change | Read |
| Schemes and coupons | TRD-R-124 to TRD-R-127 | Adopted. Changed: TRD-R-125 makes new rule versions | Read |
| Loyalty | TRD-R-128 to TRD-R-131 | Left to [point of sale](/modules/point-of-sale/) and the [core rules](/workflows/sales-and-receivables/#loyalty-points) | Read |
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
| Delivery and receipt documents | STK-R-150 to STK-R-198 | Adopted here for commercial rules. Changed: STK-R-153, STK-R-162 cancel by reversal; STK-R-155, STK-R-170 billed figures are projections; STK-R-168 becomes added cost (C2, C3) | Read |
| Landed cost | STK-R-130 to STK-R-133 | Changed: STK-R-133 replaced by added-cost events (C2) | Read |
| Price lists and line defaults | INV-R-037 to INV-R-042 | Provisionally adopted with the prices above (C5) | Not reviewed |

## Where our invariants change the source behaviour

1. Design decision: progress is derived. The source writes delivered, billed and ordered figures back onto submitted documents and their rows (TRD-R-002, TRD-R-013, TRD-R-075, STK-R-155, STK-R-170). This conflicts with C2 and C6 for posted documents. Options are stored counters or a projection from links. We use a rebuildable projection, recomputed from all posted linked lines.
2. Design decision: a confirmed order changes by version. The source edits items of a submitted order in place (TRD-R-028, TRD-R-077). The core allows cancel, amend or adjust. We amend: a new version with stable line identifiers, checked again for limits and ceilings. The [documents page](/core/documents/#lifecycle) says a posted document has a journal and needs to allow orders that have none.
3. Design decision: cancellation adds reversals. The source flips statuses, marks ledger rows cancelled or deletes linked records (TRD-R-026, TRD-R-074, TRD-R-226, TRD-R-299, STK-R-153, STK-R-162). Options are flags or linked reversals. We reverse, subject to the stock lock date and period locks.
4. Design decision: late cost never re-rates a receipt. The source rewrites receipt lines and reposts stock and accounts (STK-R-133, STK-R-168, TRD-R-297, TRD-R-332, TRD-R-335). Options are to re-rate or to add cost. We add cost and let the engine adjust issued quantities (C3).
5. Design decision: a direct delivery is a record of its own. The source edits the received quantity on the submitted purchase order (TRD-R-087). We post dated confirmation records and derive the quantity; a mistake is reversed.
6. Design decision: the module is the pricing system. The core applies price lists and typed discounts only, and leaves automatic rules, schemes and freight to the sending system (`GD-A-049`, `GD-A-046` on [sales and receivables](/workflows/sales-and-receivables/#pricing-and-charges)). With the module enabled, the platform is that system (TRD-R-109 to TRD-R-125, TRD-R-133). Each line records the price list, rule and version. That core page needs the change.
7. Design decision: one credit policy. The source blocks or lets a role override at order, delivery and invoice (TRD-R-035, TRD-R-036). The core warns, requires approval or blocks. Options are two policies or one. The core action applies at all three points, with exposure as the core defines it.
8. Design decision: over-billing is refused and queued. The source refuses (TRD-R-090); the core also routes the bill to an exception queue (`GL-C-035`). The core ceiling governs.
9. Design decision: calculations run on the server. The source applies several in the form only (TRD-R-248, TRD-R-249, TRD-R-269). Every entry path, including agents and imports, gets the same result (C9).
10. Design decision: the module computes no tax. The source holds tax templates, rules, row arithmetic and withholding with its own journals (TRD-R-134 to TRD-R-151). We pass facts to the tax engine and store what it returns.
11. Design decision: cost follows the tax engine's marks. The source derives capitalised tax from rates, and the last row takes a remainder (TRD-R-213, TRD-R-215). We capitalise only the rows marked as changing item cost, spread by the core remainder rule.
12. Design decision: rules are versioned. Saving a scheme overwrites, deletes or disables generated rules (TRD-R-125). We create new effective-dated versions so that old lines still explain their price.
13. Design decision: revenue for unbilled deliveries. The source posts only cost at delivery (STK-R-180). Options are revenue at every delivery, an accrual at period end, or nothing. We accrue at period end, which keeps one revenue posting for the usual case and matches the books at each close.
14. Design decision: a quotation cannot be billed twice. The source subtracts nothing when invoicing from a quotation (TRD-R-017). We subtract quantity already ordered or invoiced.

## Settings and rule-pack parameters

| Setting | Level | Default |
|---|---|---|
| Allow negative rates; repeated items; zero-quantity lines | Entity, per side | Off |
| Quotation validity days; allow order from expired quotation | Entity | None; off |
| Same rate as source: on, action (warn or stop), override role | Entity, per side | Off; stop |
| Validate selling price floor | Entity | Off |
| Over-delivery, over-receipt, over-billing, over-order, over-picking and agreement allowances | Entity, item | 0 |
| Require order for bill or invoice; require receipt or delivery | Entity, with party exemptions | Off |
| Bill for rejected quantity; value rejected material | Entity | Off; off |
| Price fallbacks; write prices back from transactions | Entity | Off |
| Credit action and check points | Entity | Core setting |
| Accrue delivered, unbilled lines at period end | Entity | On |
| Proforma invoices; commission; scorecard | Entity | Off |

| Rule-pack parameter | Used for |
|---|---|
| Time by which an invoice is due for a movement of goods, and the purposes that may move without one | Delivery checks |
| Movement document (e-way bill) applicability and validity | Sub-state on deliveries and returns |
| Tax on advances; time limit and conditions for credit notes | Advances and returns |
| Electronic invoice applicability | Invoices and notes raised from module documents |
| Statutory payment limit for small suppliers | Due dates of bills from purchase orders |

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `price.quote` | query | Price of lines with the rules applied and why |
| `order.progress`, `trade.open_lines` | query | Delivered, billed and open quantities; unbilled lines and age |
| `trade.reconcile` | query | Tie of accrual and clearing accounts |
| `credit.exposure` | query | Exposure and limit of a party |
| `quotation.preview`, `.commit` | preview, commit | Create, amend or mark lost |
| `order.preview`, `.commit` | preview, commit | Sales or purchase order, amendment, hold, close, reopen |
| `sourcing.preview`, `.commit` | preview, commit | Request for quotation, supplier quotation, agreement |
| `delivery.preview`, `.commit` | preview, commit | Delivery or drop-shipment confirmation |
| `receipt.preview`, `.commit` | preview, commit | Goods receipt |
| `return.preview`, `.commit` | preview, commit | Sales or supplier return |
| `landed_cost.preview`, `.commit` | preview, commit | Allocation, with adjustments shown |
| `order.to_invoice.preview`, `.commit` | preview, commit | Draft core invoice or bill from orders and fulfilments |
| `accrual.unbilled.preview`, `.commit` | preview, commit | Period-end accrual of delivered, unbilled lines |
| `pricing_rule.preview`, `.commit` | preview, commit | Price lists, rules, schemes, coupons (administrative) |
| `trade.document.cancel.preview`, `.commit` | preview, commit | Reversal with its effects |

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| An outside system takes orders and invoices | Its documents or summaries arrive by feed; the module's orders are not used for that stream. One source per stream (C8) |
| Outside stock system, module orders | The stock feed owns stock value. Module receipts and deliveries are quantity records only: no `J033`, `J150` or `J010`. Bill lines post to the account the feed design uses and their cost is sent to the stock system |
| Outside stock system reports deliveries | Deliveries may arrive as records against orders with source keys; they update progress and post nothing |
| Moving from feed to module | At a period boundary: reconcile the feed's accrual and stock balances, bring open orders and unbilled lines, tie out |
| Moving from module to feed | Bill, return or hand over every open line with a matching opening balance; close the accounts |

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-TRD-R-001 | The module posts only through events and holds no ledger write access | C1 |
| MOD-TRD-R-002 | Quotations, orders and sourcing documents post nothing | C1, TRD-R-024 |
| MOD-TRD-R-003 | Only core invoices, bills and notes create receivables, payables and tax lines | C7, Design decision: one path to tax |
| MOD-TRD-R-004 | Each invoice or bill line has one stock source: a fulfilment line, itself or none | C1, Design decision: no double posting |
| MOD-TRD-R-005 | Billed, delivered and received figures are derived from posted links and can be rebuilt | C2, TRD-R-002 |
| MOD-TRD-R-006 | A receipt of stocked goods posts the unbilled purchase accrual; the matched bill clears it at receipt value | C4, STK-R-181 |
| MOD-TRD-R-007 | A price difference between bill and receipt posts to charge clearing and becomes added cost; for a standard-cost item it posts to purchase price variance | C3, STK-R-168 |
| MOD-TRD-R-008 | Delivered, unbilled lines that are earned are accrued at period end and reversed by the invoice, with no tax line | C4, C7 |
| MOD-TRD-R-009 | An invoice before delivery defers revenue until delivery where the recognition policy requires delivery | [sales and receivables](/workflows/sales-and-receivables/#revenue-timing) |
| MOD-TRD-R-010 | Landed cost posts added-cost events and changes no posted receipt | C2, C3, STK-R-133 |
| MOD-TRD-R-011 | A stock account receives module values only through stock events | C4 |
| MOD-TRD-R-012 | Module documents use the core lifecycle, numbering, lineage and approval | C6 |
| MOD-TRD-R-013 | A change to a confirmed order is a new version with stable line identifiers | C6, TRD-R-028 |
| MOD-TRD-R-014 | Cancellation posts reversals and is refused when a date involved is locked | C2, C3 |
| MOD-TRD-R-015 | Tax and withholding come from the tax engine; no module setting holds a rate | C7, C10 |
| MOD-TRD-R-016 | Each priced line records its price list, rule and version | `GD-A-049`, TRD-R-120 |
| MOD-TRD-R-017 | Coupon use is checked and counted atomically and given back on cancellation | TRD-R-127 |
| MOD-TRD-R-018 | One credit and hold policy applies to orders, deliveries and invoices | TRD-R-036, Design decision: one policy |
| MOD-TRD-R-019 | Party and item fields are extensions of the core record | C5 |
| MOD-TRD-R-020 | Without inventory, fulfilment documents post no stock value | C8 |
| MOD-TRD-R-021 | The module posts no stock event for an entity and period whose stock source is a feed | C8 |
| MOD-TRD-R-022 | The reconciliation report and close task cover every accrual and clearing account | C4 |
| MOD-TRD-R-023 | Every write is a registered operation with preview showing stock entries, journal, tax and limit checks | C9 |
| MOD-TRD-R-024 | Orders, reorders and reminders suggested by an agent are proposals | C6, [principles](/ai/principles/#3-proposals-not-mutations) |

## Open decisions for the product owner

| Number | Question | Recommendation |
|---|---|---|
| 1 | Accrue delivered, unbilled lines at period end, or at each delivery | At period end |
| 2 | Credit limit action at order confirmation and delivery: same as at invoice | Yes, one setting |
| 3 | Is supplier sourcing (requests for quotation and scorecard) in the first release | Later |
| 4 | Is commission only reported, or also accrued | Report only; accrue through a bill or payroll |
| 5 | May a price rule's condition be a free expression (TRD-R-113) | No; use decision tables, as the platform does elsewhere |
| 6 | Are orders numbered in a legal series | No; an ordinary series that may have gaps |
| 7 | Is the billed-before-delivery deferral the default for goods | Yes where delivery is required for recognition; confirm with the accounting policy |
| 8 | Does inventory or this module own the added-cost posting rule | Kernel catalogue, listed once; raised by this module |
