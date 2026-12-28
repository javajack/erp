---
title: "Inventory module"
description: "Items, locations, stock documents, tracking and counting on top of the kernel's stock ledger."
sidebar:
  order: 2
---

[module: inventory] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how inventory attaches to our kernel. The behaviour itself is in the domain specifications for the [inventory core](/domain-specs/inventory-core/) (requirement prefix INV) and [inventory documents](/domain-specs/inventory-documents/) (prefix STK). The [module contract](/modules/module-contract/) is binding, including the design for [back-dated movements](/modules/module-contract/#back-dated-stock-movements).

## Purpose and boundary

The module tells a business what stock it has, where it is, which batch or serial number it is and what it cost.

| Inside the module | Left elsewhere |
|---|---|
| Stock fields of items, variants, units, locations | Item, unit and location identity: core |
| Stock issues, receipts, transfers, counts, opening stock | Stock ledger, valuation and adjustment entries: kernel |
| Batches and serial numbers | Orders, goods receipt and delivery documents, returns, pricing and landed cost allocation: [selling and buying](/modules/trade/). Inventory owns the stock effect of receipt and delivery [decision INV-5] |
| Material requests, pick lists, reservations, putaway, packing slips | Production orders, bills of material, subcontracting: [manufacturing](/modules/manufacturing/) |
| Quality inspection, reorder proposals | Counter billing: [point of sale](/modules/point-of-sale/) |
| | Capitalising stock into an asset: [fixed assets](/modules/assets-and-projects/) |
| | Carrier shipments and delivery trips: not in the module; they can be added later. Transporter and vehicle details are free fields on the dispatch ([scope](/start/scope-and-non-goals/)) [decision INV-6] |
| | Industry needs such as drug registers or recipes: [sector packs](/sectors/) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core masters, documents, posting and tax engines"] --> INV["Inventory"]
  SL[("Stock ledger")] --> INV
  INV -.-> MFG["Manufacturing (uses, recommended)"]
  INV -.-> TRD["Selling and buying (uses)"]
  INV -.-> POS["Point of sale (uses)"]
  INV -.-> AST["Fixed assets and projects (uses)"]
  INV --> SEC["Sector packs that handle goods"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only |
| Required by | No module. Manufacturing uses it, and it is recommended there [decision OPUS-7] |
| Enable | On any date; a date other than a period start is a check at level ask for a reason. Needs inventory accounts, a goods received not billed account, a stock adjustment account, at least one location, opening stock and a tie-out; an unmet need is a check at the same level [decision SWEEP-R1-6]. From that date the source of stock for any branch that uses the module is the module, not a feed [decision MC-4] |
| Presentation | The entity chooses perpetual accounting (stock events post to inventory accounts as they happen; the default) or periodic accounting (purchases are expensed and closing stock is entered at period end by the period-end stock entry, [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting)). Quantities are tracked either way [decision INV-7] |
| Disable | On any date. A date other than a period boundary, manufacturing still enabled, an open stock document or reservation, or stock neither zero nor handed to a feed at an equal value is a check at level ask for a reason. Open documents stay readable and are finished or cancelled in the core. Balances move by the cut-over entry on that date [decision SWEEP-R1-6] |

## Records

| Record owned by the module | Defined in |
|---|---|
| Batch, serial number, serial and batch list of a movement | [Inventory core](/domain-specs/inventory-core/), [part 4](/domain-specs/inventory-core-4/) |
| Stock dimension | [Part 2](/domain-specs/inventory-core-2/) |
| Reorder rule | [Part 2](/domain-specs/inventory-core-2/) |
| Standard cost record | [Part 2](/domain-specs/inventory-core-2/) |
| Stock balance and commitments (projection) | [Part 3](/domain-specs/inventory-core-3/) |
| Stock closing snapshot (projection) | [Part 3](/domain-specs/inventory-core-3/) |
| Stock movement document and movement type, material request, pick list, reservation, count, putaway rule, inspection and template, packing slip | [Inventory documents](/domain-specs/inventory-documents/) |

| Shared master extended | What inventory adds | Level | Defined in |
|---|---|---|---|
| Item | Stock flag, stock unit, tracking flags, variants, attributes, alternatives | Tenant | [Part 2](/domain-specs/inventory-core-2/) |
| Item | Valuation method by entity and item, account defaults and reorder levels by entity or location [review S2-6] | Legal entity or location | [Part 2](/domain-specs/inventory-core-2/) |
| Unit | Conversion factors | Tenant and item | [Part 2](/domain-specs/inventory-core-2/) |
| Location | Tree, leaf rule, stock account, transit type, stock lock date, capacity | Legal entity | [Part 2](/domain-specs/inventory-core-2/) |
| Dimension | Use on stock lines and stock entries | Entity | [Part 2](/domain-specs/inventory-core-2/) |
| Party | Customer or job worker as owner or holder of stock | Tenant | [Inventory documents](/domain-specs/inventory-documents/) |

The item is the same record as the core's [billing catalogue](/core/master-data/#billing-catalogue) entry. A service item gets no stock fields.

## Documents

All documents follow the [core lifecycle](/core/documents/#lifecycle): Draft, Proposed, Submitted, Approved, Posted, Cancelled, Amended. "Posted" replaces the source's "submitted". The sub-states below are derived.

| Document | Sub-states | Stock ledger effect | General ledger effect | Requirement ids |
|---|---|---|---|---|
| Stock issue | none | Outward at engine cost | Cr inventory, Dr expense or loss | STK-R-001 to STK-R-006, STK-R-050 to STK-R-055 |
| Stock receipt without supplier | none | Inward at stated cost | Dr inventory, Cr adjustment | STK-R-033 to STK-R-041 |
| Stock transfer | dispatched, in transit, received | Outward at source, inward at destination | Only where stock accounts differ, or across branches | STK-R-010, STK-R-011, STK-R-052, STK-R-053 |
| Repack | none | Inputs out, outputs in at consumed cost | Between stock accounts, plus added charges | STK-R-012 to STK-R-014, STK-R-037 |
| Stock count | none | Difference in quantity and value | Inventory against stock adjustment | STK-R-240 to STK-R-249, INV-R-085 |
| Opening stock | none | Inward | Inventory against opening difference or cut-over | INV-R-027, INV-R-028 |
| Standard cost change | none | Value-only entries | Inventory against revaluation | INV-R-046, INV-R-061 |
| Material request | pending, partly fulfilled, fulfilled, stopped | None | None | STK-R-210 to STK-R-215 |
| Pick list | open, partly delivered, completed | None | None | STK-R-220 to STK-R-226 |
| Reservation | reserved, partly used, delivered, closed | None; holds availability | None | STK-R-260 to STK-R-268 |
| Quality inspection | accepted, rejected | None; a missing or rejected inspection warns, and blocks posting only where the entity sets stop [decision F2] | None | STK-R-100 to STK-R-104, INV-R-401 to INV-R-405 |
| Packing slip | none | None | None | STK-R-120, STK-R-121 |
| Goods receipt and delivery (selling and buying owns the document, inventory its stock effect) [decision INV-5] | billed status | Inward or outward | See the events below | STK-R-150 to STK-R-157, STK-R-160 to STK-R-163, STK-R-165 to STK-R-168, STK-R-170 to STK-R-178, STK-R-180 to STK-R-188, STK-R-190 to STK-R-198 |

An amendment is a reversal of the old version followed by the new one.

Without selling and buying, inventory's plain receipt and issue documents do the job of goods receipt and delivery. [decision INV-5]

Packing slips are enough for dispatch. Transporter and vehicle details are free fields on the dispatch. Trips and carriers can be added later. [decision INV-6]

Counting, custody and physical evidence are in one section: [physical evidence and counts](#physical-evidence-and-counts). [decision OPUS-6]

## Negative stock

Negative stock means that an issue takes more than is on hand. It is offered, at check level warn by default. [decision INV-1]

- At warn the issue goes through. The override is recorded (who, when, what the check said, any reason) and shown on the exception list. [decision INV-1]
- The quantity not on hand is valued provisionally, which means at an estimate that is corrected later: the latest known value of the item at that location, else its standard or last purchase value, else zero. [decision INV-1]
- When the receipt arrives, a linked valuation adjustment on the short issue corrects the value, as in the [module contract](/modules/module-contract/#negative-stock) (C3). Until then the shortage shows as an exception. [decision INV-1]
- Serial and batch items follow the same rule, with the serial or batch marked "not yet received". [decision INV-1] A serial that the records show as already sold and not returned is not "not yet received". The same unit is never counted as sold twice: the bill still goes through with the serial left to be confirmed, and an exception asks someone to correct it. [decision SWEEP-SEC4-7]
- An entity may raise or lower the level, and may set stop per location or item group. [decision INV-1]
- A level of stop applies to entry made online. A bill made offline and synced later still posts, because the sale has already happened, and raises an exception. [decision INV-1]

## Valuation methods

- LIFO (last in, first out) is offered. The India pack warns that LIFO is not accepted for statutory books and marks the statutory statements. Management books may use it freely. [decision INV-2]
- Standard Cost is in the product. It is built after moving average and FIFO (first in, first out), and nothing built earlier may prevent it. [decision INV-3]
- An item may have different valuation methods in different entities. A change of method is allowed and posts a revaluation. [decision INV-4]

[review S2-6] Separate pools by entity, book, item, ownership, location and any individually valued batch or serial. Trace physical picks separately from valuation. Under AS 2 use specific identification for non-interchangeable goods and segregated project stock. Otherwise compare with FIFO or weighted average. Check that standard costs approximate actual costs. Warn on departures and show the difference to the selected statutory basis. Compare cost and net realisable value (NRV) at close. Show expected sale proceeds less completion and selling costs, evidence date, prior allowance, movement and net carrying amount by item. Limit a recovery proposal to the remaining allowance. `R-SW-001`

[review S2-6] Consume oldest layers for FIFO, newest for LIFO. For moving average divide positive pool value by positive quantity and carry rounding residue to the final unit. Match deficits oldest first within the pool, at the applicable method cost. Five issued at provisional 10 and three received at 12 leave two short at 10. Debit cost of sales 6 and credit inventory 6 for a perpetual sale. More receipts settle only the remainder. Do not average across zero.

## Events sent to the posting engine

Every event carries: entity, branch, posting date and time, source document, version and line, item, stock-unit quantity, location or locations, batch and serial numbers, dimensions, reason code where a loss or gain is booked, and the idempotency key (entity, source, document, version, event, line, book). An inward event carries the incoming cost. An outward event carries no value: the engine computes it.

The inventory account postings below apply under perpetual accounting. Under periodic accounting the same events write stock entries but no journal to an inventory account; where an event records a purchase, a supplier return or an added cost, the purchases account takes the place of inventory. [decision INV-7] The period-end stock entry for a periodic entity is [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting). [decision INV-7]

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Goods received before bill (`J033`) | A goods receipt posts | Supplier, order line, accepted cost | Inventory / goods received not billed | Cancel the receipt |
| Stock supplier bill (`J032`) | A purchase bill that receives stock posts | Supplier, cost including capitalised amounts | Inventory / payable, with tax lines from the tax engine | Cancel the bill |
| Stock sold (`J150`) | A delivery, or an invoice that moves stock, posts | Customer | Cost of goods sold / inventory | Cancel the document |
| Stock returned by customer (`J010`) | A return is accepted | Original issue line; for a counter refund without the original bill, the item's current value at that location [decision POS-6] | Inventory / cost of goods sold | Cancel the return |
| Stock returned to supplier | A supplier return posts | Original receipt line | [core] [J191](/core/posting-rule-catalogue/) debits the unused receipt accrual for unbilled units and supplier return clearing for billed units against inventory. J036 debits payable against that clearing and applicable reversed input once. A debit note that itself moves stock credits inventory directly. See the additions to the posting catalogue for a price difference [decision CAT] | Cancel the return |
| Branch dispatch and receipt (`J115`, `J116`) | A transfer crosses branches | Both branches, transfer key | As in the catalogue | Cancel receipt, then dispatch |
| Transfer between registrations (`J117`, `J118`) | A taxable transfer posts | Both registrations | Tax lines only, from the tax engine | With the transfer |
| Trial dispatch (`J164`) | Goods go out on approval | Customer | Stock on approval / inventory | Return document |
| Sample or promotion issue (`J165`) | Samples are released | Reason | Advertising / inventory | Cancel the issue |
| Abnormal loss (`J151`) | Damage, expiry or theft is approved | Reason | Abnormal waste / inventory. Tax credit review by the tax engine | Cancel the issue |
| Write-down and recovery (`J152`, `J153`) | Period-end assessment | Basis of estimate | Write-down / allowance, and the reverse. No stock entry | Catalogue rules |
| Stock receipt without supplier [decision CAT] | Stock is found, donated or returned from internal use | Reason, incoming cost | Inventory / stock adjustment | Cancel the receipt |
| Repack [decision CAT] | A repack posts | Inputs, outputs, added charges | Output inventory / input inventory and charges absorbed | Cancel the repack |
| Internal consumption [decision CAT] | Stock is used by the business | Expense category | Expense / inventory | Cancel the issue |
| Location transfer [decision CAT] | A move within a branch posts | Source and destination | Destination inventory / source inventory, if the accounts differ | Cancel the transfer |
| Count difference [decision CAT] | A count posts | Counted quantity and rate | Inventory / stock adjustment, or the reverse | Cancel the count, or count again |
| Stock valuation adjustment [decision CAT] | The engine finds a changed value | Adjusted movement, cause | Same pair as the adjusted movement | Removed by reversing the cause |
| Added cost on stock [decision CAT] | Landed cost or a price difference reaches a receipt | Receipt line, amount | Inventory / charge clearing | Cancel the cost document |
| Opening stock and source cut-over [decision CAT] | The module is enabled | Quantity and value by item and location | Inventory / cut-over or opening difference | Reverse with replay of any later movements [review S2-8] |
| Standard cost revaluation [decision CAT] | A new standard cost takes effect | Old and new cost | Inventory / revaluation, or the reverse | Reversal of the cost record |

Production issues, outputs and job work (`J146` to `J149`, `J154`, `J155`) belong to the manufacturing page. Which document raises `J033`, `J032` and `J150` is set by the selling and buying page; the stock side is as above. When that module is off, inventory's plain receipt and issue documents raise `J033` and `J150`. [decision INV-5]

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT]

Figures are synthetic. Each example balances. If the module takes over the same account the feed used, the cut-over posts only the difference.

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Stock receipt without supplier | Found items valued at 250 | Inventory 250 | Stock adjustment 250 |
| Repack | Inputs 1,000 and packing charge 50 | Inventory, output 1,050 | Inventory, input 1,000 and charges absorbed 50 |
| Internal consumption | Stationery from stock | Office expense 500 | Inventory 500 |
| Location transfer | Store to shop, different accounts | Inventory, shop 2,000 | Inventory, store 2,000 |
| Count shortage | 5 units at 40 missing | Stock adjustment 200 | Inventory 200 |
| Count surplus | 3 units at 40 found | Inventory 120 | Stock adjustment 120 |
| Valuation adjustment of an issue | Sale cost rises by 120 | Cost of goods sold 120 | Inventory 120 |
| Added cost, goods still on hand | Freight 300 on a receipt | Inventory 300 | Charge clearing 300 |
| Debit note that moves stock, with price difference (changes `J036`) | Returned at cost 1,000, supplier credits 960 | Payable 960 and price difference 40 | Inventory 1,000 |
| Standard cost revaluation | 100 units from 50 to 55 | Inventory 500 | Stock revaluation 500 |
| Opening stock, new books | Opening value 80,000 | Inventory 80,000 | Opening difference 80,000 |
| Source cut-over | Feed account holds 5,00,000, count is 4,92,000 | Inventory 4,92,000 and stock adjustment 8,000 | Inventory held for the feed 5,00,000 |

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| Inventory (by location, item group or item, as configured) | Value of stock entries carrying that account |
| Goods in transit | Value dispatched and not yet received |
| Stock on approval | Value out on approval |
| Goods received not billed | Open receipt lines not matched to a bill (shared with selling and buying) |

The write-down allowance is a contra account. It is shown beside stock value and is not part of the tie.

- Store the resolved account even in periodic mode. A remapping transfers remaining value between accounts through paired stock entries. Replay subsequent changes through that transfer. In periodic mode ordinary stock movements affect the inventory accounts through J227 at close. Keep opening, cut-over and manual entries in the comparison balance. [review S2-71] Recompute each close against the actual ledger including earlier J227 amounts. Post only the residual with a new cause and recheck affected later closes. A rerun without changes posts zero entries. [review S2-8]
- The reconciliation report gives, per account and date: stock ledger value, general ledger balance, difference, and the entries behind any difference. It also lists pending revaluations, negative balances (exceptions until the receipt arrives) [decision INV-1] and aged in-transit and unbilled lines.
- A manual journal to a stock control account is allowed, with a warning, at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The report shows the amount as a "manual inventory adjustment" line, so that the reconciliation still ties. The module's own events remain the normal way to change stock value. [decision CORE-8] The "manual inventory adjustment" line applies to an entity on perpetual stock accounting. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown [decision CORE-8].
- A manual journal to goods received not billed, which is not a stock account, is also allowed, with a warning and a reason. Its amount is shown as an unallocated item (one not yet tied to a receipt line) until someone assigns it. [decision CORE-10]
- Entries and journals commit together, so under perpetual accounting the expected difference, after the manual inventory adjustment line [decision CORE-8], is zero with no tolerance. Under periodic accounting it is zero once the closing stock entry (`J227`) is posted. [decision INV-7]
- A stock-to-ledger difference does not block a lock. It is a check at level ask for a reason, and the override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R1-7]
- A request to lock a period while a revaluation is pending is accepted. The lock takes effect when the revaluation finishes, and the user is told. [decision SWEEP-R1-4]
- Close checklist task: the difference is zero (for periodic accounting, after the closing stock entry) [decision INV-7], with separate manual lines under perpetual accounting and drill to the included manual journals under periodic accounting [review S2-71] [decision CORE-8]; any difference is a check at level ask for a reason [decision SWEEP-R1-7]. Any pending revaluation is listed [decision SWEEP-R1-4]. The task also checks that no stock document dated in the period is waiting to post, and that counts due in the period are posted.
- At year end the [stock agreement gate](/workflows/period-close/#stock-agreement-before-year-end) is written for a feed. For a module entity it becomes this task with zero tolerance: any difference is a check at level ask for a reason. [decision SWEEP-R1-7]

## Adoption of the domain specification

"Read" means the requirement text was read. "Scanned" means titles were read and the text was searched for changes to posted records; such a group is reviewed before build. This is a quality step for the builders, not a check on users. [decision INV-8]

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Item master | INV-R-001 to INV-R-014 | Adopted. Changed: INV-R-013 delete and merge, INV-R-008 method change (C2; per entity, posts a revaluation) [decision INV-4] | Read |
| Units | INV-R-015 to INV-R-018 | Adopted. Changed: INV-R-018, no rewrite of balances to a new unit (C2) | Read |
| Variants and alternatives | INV-R-019 to INV-R-026 | Adopted | Read |
| Opening stock | INV-R-027, INV-R-028 | Adopted; posts through the opening event (C1) | Read |
| Locations | INV-R-029 to INV-R-032 | Adopted on the shared location master. Changed: INV-R-030 delete, INV-R-032 account change (C5, C4) | Read |
| Stock dimensions and company restriction | INV-R-033 to INV-R-036 | Adopted as entity visibility and core dimensions. INV-R-034: no value written back to a posted line (C2) | Read |
| Price lists and line defaulting | INV-R-037 to INV-R-042 | Not adopted here; prices and line defaults belong to the core catalogue and selling and buying (C5) | Read |
| Replenishment and series | INV-R-043 to INV-R-045 | Adopted; reorder creates proposals (C6) | Read |
| Standard cost | INV-R-046, INV-R-052, INV-R-061 | Adopted; built after moving average and FIFO, and nothing built earlier may prevent it [decision INV-3]. Balance value comes from entries, not today's rate (C2). Changed: under INV-R-052 a movement dated before the latest cost point is allowed with a warning, is valued at the standard in force on its date, and any difference goes to variance [decision SWEEP-R1-3] | Read |
| Ledger entries and controls | INV-R-047 to INV-R-053 | Changed: kernel stock ledger; stock lock date and period locks replace several freeze controls; INV-R-053 not needed (C2, C3) | Read |
| Negative stock | INV-R-054 to INV-R-056 | Changed: check levels replace the allow switches, warn by default, and the negative stock refusals of INV-R-055 and INV-R-056 apply only at stop, and only to entry made online [decision INV-1]. A later settlement posts an adjustment (C3) | Read |
| Balances and commitments | INV-R-057 to INV-R-059 | Adopted as projections | Read |
| Valuation methods | INV-R-060, INV-R-062 to INV-R-072 | Adopted as kernel valuation, LIFO included with the India pack warning [decision INV-2]. Changed: INV-R-068 refresh writes no document (C2); INV-R-072 platform rounding (K11) | Read |
| Back-dating and reposting | INV-R-073 to INV-R-079 | Replaced by [the contract design](/modules/module-contract/#back-dated-stock-movements) (C3) | Read |
| Stock closing | INV-R-080, INV-R-081 | Adopted as a rebuildable projection; it is not a lock (C2) | Read |
| Stock accounting | INV-R-082 to INV-R-085 | Changed: posting rules and reversal entries (C1, C2). Perpetual or periodic accounting by entity choice [decision INV-7] | Read |
| Batches, serials, lists, tracked valuation, controls | INV-R-086 to INV-R-120 | Adopted. Changed: INV-R-108 lists are never unlinked from posted entries (C2) | Read |
| Account lookup and balance figures | INV-R-201 to INV-R-208 | Adopted; account roles replace fallback chains where they differ (C1) | Read |
| Serial count repair tool | INV-R-209 | Not adopted (C2) | Read |
| Ledger validation, enquiries, rate lookup | INV-R-210 to INV-R-228 | Adopted | Read |
| Revaluation requests | INV-R-229 to INV-R-244 | Not adopted; only resumability and failure notice carry over (C3) | Read |
| Ledger health audit and replay | INV-R-245 to INV-R-261 | Adopted as a read-only check and as the replay arithmetic | Read |
| Comparison adjustment | INV-R-262 to INV-R-276 | Not adopted as a document. A real difference is a finding, fixed by an approved adjustment (C2) | Read |
| Replay mechanics and writing values | INV-R-277 to INV-R-300 | Changed: values are computed the same way and recorded as adjustments (C3). Project roll-up belongs to projects | Read |
| Stock entry and subcontract costing | INV-R-301 to INV-R-311 | Changed (C2, C3); subcontract parts deferred to manufacturing | Read |
| Tracked pricing | INV-R-312 to INV-R-326 | Adopted as kernel valuation; no posted document is rewritten (C2) | Read |
| Accounting details, closing construction, reservation figures | INV-R-327 to INV-R-335 | Adopted except line refresh on posted counts (INV-R-335, C2) | Read |
| Inspection, line checks, bundles, returns on documents | INV-R-401 to INV-R-430 | Adopted; INV-R-419 clearing on cancel changed (C2) | Scanned |
| Source updates, capacity, accounting, landed charges, queuing | INV-R-431 to INV-R-467 | Adopted where the event design allows; INV-R-465 and INV-R-467 not adopted (C3) | Scanned; INV-R-441 to INV-R-446, INV-R-454 to INV-R-456 read |
| Subcontracting and inward processing | INV-R-468 to INV-R-531 | Left to the manufacturing page | Scanned |
| Bundle mechanics, availability, bundle valuation, entry screens | INV-R-601 to INV-R-690 | Adopted as behaviour of tracked movements; cancellation per C2 | Scanned |
| Master side effects, variants, warehouses, line lookup | INV-R-801 to INV-R-875 | Adopted for masters. Changed: INV-R-806 (C2). Price and line lookup belong to selling and buying | Scanned |
| Stock entry arithmetic, purposes, transit | STK-R-001 to STK-R-011 | Adopted | STK-R-001 to STK-R-006, STK-R-010, STK-R-011 read |
| Production, consumption, disassembly, subcontract dispatch | STK-R-012 to STK-R-032 | Repack parts adopted; the rest left to manufacturing | STK-R-012 to STK-R-014 read; rest scanned |
| Line pricing and charges | STK-R-033 to STK-R-042 | Adopted; operating cost (STK-R-042) left to manufacturing | STK-R-034, STK-R-037, STK-R-041, STK-R-042 read |
| Tracking, inspection, submit and cancel | STK-R-043 to STK-R-059 | Changed: atomic posting kept; reversal and adjustments instead of flags and reposting (C2, C3) | STK-R-050 to STK-R-057 read |
| Subcontracting movements and remaining entry rules | STK-R-060 to STK-R-075 | Subcontracting to manufacturing; STK-R-071 to STK-R-075 adopted | Scanned |
| Inspection | STK-R-100 to STK-R-104 | Adopted. Changed: a missing or rejected inspection is a check at level warn by default; an entity may raise it up to stop. An override is recorded and shown on the exception list [decision F2] | STK-R-102, STK-R-104 read |
| Shipments and delivery trips | STK-R-110, STK-R-115 to STK-R-117 | Not adopted now; trips and carriers can be added later [decision INV-6] | Scanned |
| Packing slips | STK-R-120, STK-R-121 | Adopted | Scanned |
| Landed cost | STK-R-130 to STK-R-133 | Document belongs to selling and buying; the reverse-and-repost of receipts (STK-R-133) is replaced by added-cost events (C2) | Read |
| Product bundles | STK-R-140, STK-R-141 | Left to selling and buying | Scanned |
| Delivery and receipt | STK-R-150 to STK-R-157, STK-R-160 to STK-R-163, STK-R-165 to STK-R-168, STK-R-170 to STK-R-178, STK-R-180 to STK-R-188, STK-R-190 to STK-R-198 | Commercial rules belong to selling and buying; stock movements (STK-R-175 to STK-R-178) adopted with C3 | STK-R-150 to STK-R-156, STK-R-160 to STK-R-163, STK-R-165 to STK-R-168 and STK-R-175 to STK-R-178, STK-R-180 to STK-R-182 read; rest scanned |
| Putaway | STK-R-200 to STK-R-204 | Adopted | Read |
| Material requests and pick lists | STK-R-210 to STK-R-215, STK-R-220 to STK-R-226 | Adopted with core states (C6) | STK-R-211, STK-R-212, STK-R-221 read; rest scanned |
| Counts | STK-R-240 to STK-R-249 | Adopted, except rewriting of posted figures (STK-R-247) and comparison adjustments (STK-R-248) (C2) | Read |
| Reservations and shared controls | STK-R-260 to STK-R-269 | Adopted | STK-R-260 to STK-R-268 read; STK-R-269 scanned |
| Stock views and repost actions | STK-R-300 to STK-R-304, STK-R-310 to STK-R-314 | Views adopted; STK-R-304 not adopted (C3) | STK-R-303, STK-R-304 read; rest scanned |
| Subcontracting | STK-R-400 to STK-R-401, STK-R-405 to STK-R-407, STK-R-410, STK-R-412 to STK-R-415, STK-R-417 to STK-R-420, STK-R-430 to STK-R-432 | Left to manufacturing | STK-R-417, STK-R-418 read; rest scanned |

## Where our invariants change the source behaviour

1. Design decision: no reposting. The source recalculates later movements in place and saves new rates into ledger rows (INV-R-073, INV-R-075, INV-R-078, INV-R-294, INV-R-295). This conflicts with C2 and C3. Options are rewrite, reverse and repost, or adjust. We adjust, as in the contract.
2. Design decision: accounting is never regenerated. The source deletes a voucher's ledger rows and writes new ones (INV-R-078). This breaks invariant K3. Options are regeneration or a further journal. Each value change posts its own journal.
3. Design decision: cancellation adds rows and changes none. The source marks originals cancelled (INV-R-079, INV-R-084, INV-R-664, STK-R-054). Options are to keep a cancelled flag or to add linked reversals. We post reversals dated on the original date by default; a later date is allowed, with a warning that stock and value between the two dates stay as first posted [decision MC-6]. A locked date never refuses the cancellation: an actor with the right to post there posts on that date, and for anyone else the reversal posts in the first open period, linked to the original date, with a note [decision SWEEP-R1-2]. "Cancelled" is derived from the link.
4. Design decision: running figures are projections. The source shifts stored balances on later rows (INV-R-073, INV-R-066). Options are to update stored balances or to derive them. We store quantity and value per entry and rebuild running figures.
5. Design decision: late costs adjust. Landed cost and repricing from the bill reverse and repost or re-rate the receipt (STK-R-133, STK-R-167, STK-R-168, INV-R-454). Options are to re-rate the receipt or to post the added cost. We post an added-cost event on the receipt line. The engine splits its effect between stock on hand and movements already issued.
6. Design decision: posted documents keep their figures. Replay writes rates and amounts back to documents, counts and projects (INV-R-235, INV-R-274, INV-R-298, INV-R-299, INV-R-335, STK-R-247). Options are to overwrite or to show both. We read current values from the ledger and show them beside the posted figures.
7. Design decision: no repair records. A repair tool inserts an unsubmitted ledger record, and a comparison adjustment counts stock out and in to restore figures (INV-R-209, INV-R-262 to INV-R-276). Options are to keep such repairs or to report and adjust. With append-only entries and rebuildable balances, the audit reports differences and a person approves an adjustment with a reason.
8. Design decision: a count survives back-dating. In the source a later count stops the quantity shift, and a later comparison adjustment blocks the movement (INV-R-073, INV-R-053). Options are to refuse the movement or to adjust the count. We allow the movement and post a linked adjustment to the count so the counted balance holds. The preview warns and the user gives a reason; approval only if the entity asks for it. [decision MC-1]
9. Design decision: a shortage settled later adjusts the issue. Where negative stock is allowed, the source gives a receipt into a shortage a value change that can differ from quantity times its cost (INV-R-062, INV-R-063). Options are to leave the difference inside the receipt or to adjust the short issue. Negative stock is offered at level warn by default, and the short issue is valued provisionally [decision INV-1]. We keep the receipt at its cost and post the difference against the short issue, so no movement's original value differs from its facts.
10. Design decision: history blocks destructive master changes. Deleting an item removes balances, prices and variants, merging rebuilds valuation from 1900, and a unit change rewrites balances (INV-R-013, INV-R-018). Options are to allow before first use or never. An item with no stock entry may still be deleted or have its unit changed. For a used item keep referenced versions. Offer a dated conversion with the original factor on each entry, or a successor item with a quantity conversion and equal-value transfer. Warn on rounding and show residuals. Retire the old version. [review S2-7]
11. Design decision: a valuation method changes only forward. Switching a used item to Moving Average reposts earlier entries (INV-R-008, INV-R-814). Options are to revalue history or to change forward only. Prefer a period start. Warn on other dates, simulate the new layers from traceable receipts, label missing history provisional and replay later movements after posting a revaluation, a value-only entry for any difference between the value carried and the value under the new method. The difference is posted under `J186` between the inventory account and the stock adjustment role, the one a count difference (`J185`) uses. History is unchanged. [decision INV-4]
12. Design decision: dimensions and batches are retired, not removed. Deleting a dimension removes ledger fields, and cancellation deletes automatically created batches (INV-R-806, STK-R-417). Options are removal or deactivation. We deactivate both.
13. Design decision: two locks only. The source has a freeze date, a freeze age, a closing and a period check (INV-R-050, INV-R-051, STK-R-055). Options are to keep four controls or two. We use the stock lock date per location and the ledger's period locks. A rolling freeze age may advance the stock lock date by schedule.
14. Design decision: exact arithmetic. The source uses binary floating point and a legacy rounding default (INV-R-072, STK-R-001). Options are to reproduce the source rounding or use the platform rule. We use exact decimals and a named tie rule, as in the [configuration model](/core/configuration-model/#rounding).

## Settings and rule-pack parameters

Settings are declared in the registry, dated and audited.

| Setting | Level | Default |
|---|---|---|
| Valuation method (FIFO, moving average, LIFO, Standard Cost, specific identification) [review S2-6]. May differ between entities; a change posts a revaluation [decision INV-2] [decision INV-3] [decision INV-4] | Entity, item | FIFO |
| Negative stock check level; serial and batch items follow it. Stop applies to entry made online [decision INV-1] | Entity; location or item group | Warn |
| Inventory accounting: perpetual or periodic [decision INV-7] | Entity | Perpetual |
| Stock lock date; automatic advance after N days | Location | Empty; off |
| Who may back-date | Entity | Stock manager role |
| Revaluation job threshold, in affected movements; adjusted from measurement [decision MC-2] | Entity | 1,000 |
| Picking order (FIFO, LIFO, expiry) | Entity | FIFO |
| Serial and batch tracking; batch-wise pooled valuation | Entity | Off; off |
| Stock reservation; partial reservation | Entity | Off; on |
| Automatic reorder; notification | Entity | Off; off |
| Putaway | Entity | Off |
| Inspection missing or rejected: check level, with stop available [decision F2] | Entity | Warn |
| Over-delivery and over-receipt allowance. Going over it is a check at level warn by default; stop stays available [decision F2] | Entity, item | 0 |
| Rounding tie rule; quantity precision | Entity | Half away from zero; 3 |
| Stock account by location, item group or item | Entity | By location |

| Rule-pack parameter | Used for |
|---|---|
| Input tax credit treatment of lost, destroyed or free-issued goods | Passed to the tax engine on loss and sample events |
| Movement document (e-way bill) applicability and validity | Sub-state on goods movements |
| Tax treatment of transfers between registrations | Transfer events |
| Permitted valuation methods for the books and for tax | A method outside them stays available, with a warning. The India pack warns that LIFO is not accepted for statutory books and marks the statutory statements; management books may use it freely [decision INV-2] |

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `stock.balance` | query | Quantity and value by item, location, batch, serial, as at a date and as known on a date |
| `stock.ledger` | query | Entries with their adjustments and links |
| `stock.explain_cost` | query | Why a movement costs what it does |
| `stock.availability` | query | On hand, reserved, ordered, projected |
| `stock.reconcile` | query | Tie to control accounts with differences |
| `stock.movement.preview`, `stock.movement.commit` | preview, commit | Issue, receipt, transfer, repack; preview shows adjustments |
| `document.cancel.preview`, `.commit` ([core]) | preview, commit | Reversal of a stock document and the resulting adjustments. Named `stock.document.cancel` until 28 December 2026 |
| `stock.count.preview`, `stock.count.commit` | preview, commit | Post a count |
| `stock.opening.preview`, `.commit` | preview, commit | Opening stock and tie-out |
| `stock.standard_cost.preview`, `.commit` | preview, commit | Set a cost and revalue |
| `stock.request.preview`, `.commit` | preview, commit | Material request or reorder proposal |
| `stock.pick.preview`, `.commit` | preview, commit | Pick list |
| `stock.reservation.preview`, `.commit` | preview, commit | Reserve or release |
| `stock.inspection.preview`, `.commit` | preview, commit | Record a result |
| `stock.item.preview`, `.commit` | preview, commit | Stock fields of an item |
| `stock.location.lock.preview`, `.commit` | preview, commit | Move a stock lock date (administrative) |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names.

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Stock kept outside | The module stays off, or the branch keeps the feed as its source. The [stock valuation movement feed](/core/external-subledgers/#stock-valuation-movement) sends values. No stock ledger quantities are held for stock kept outside [decision MC-4] |
| Branches differ | Allowed. The source is chosen per entity, stream and branch; per entity is the default [decision MC-4] |
| Transfer between a module branch and a feed branch | The value stays in goods in transit until the other side arrives; an old balance shows on the exception list ([module contract](/modules/module-contract/#transfers-between-a-module-branch-and-a-feed-branch)) [decision MC-4] |
| Module on | A stock feed message that arrives from the cut-over date for a branch whose source is the module is kept as evidence and is not posted by the feed [decision MC-4]. A movement it shows that the module does not hold is proposed to the module with its origin key, so it cannot post twice. [review S2-10] A second posting of the same stock stays refused. The entity changes the source by a cut-over, which is always available [decision SWEEP-R1-5] |
| Outside till or e-commerce system, stock inside | It sends item quantities as stock issue requests with its source keys; the module values them |
| Moving from feed to module | Reconcile the feed to its closing value, count stock, post the cut-over event, confirm the tie |
| Moving from module to feed | On any date [decision SWEEP-R1-6]: close and reconcile the module up to the cut-over date (a gap is a check at level ask for a reason), send the closing value as the feed's opening, post a reversing cut-over. History stays |
| Periodic inventory | Available with or without the module. With the module, quantities are tracked in the stock ledger [decision INV-7] |

## Physical evidence and counts

[module: inventory] One section covers counting, custody and the evidence behind them. MOD-INV-R-003, MOD-INV-R-005, MOD-INV-R-010 and MOD-INV-R-020 extend [kernel stock entries](/modules/module-contract/#the-stock-ledger) and [J183, J185 and J186](/core/posting-rule-catalogue/). Use it for mobile distribution, retail, textiles, cable, kitchens, commodities and site stores. It replaces the separate section on cycle counts and custody from 28 December 2026. [decision OPUS-6]

### Counting

- [module: inventory] (MOD-INV-R-024) Schedule rotating blind counts by location, bin, lot and risk. Suggested counts stay proposals. Accept mobile scans, tag readers, scale readings and manual counts, and count each device event once. [review S2-9]
- [module: inventory] (MOD-INV-R-025) Pin a cutoff sequence, roll intervening movements to the observation time, and keep uncounted apart from counted zero. `stock.count` splits opening, load, issues, returns, transfers, physical closing and variance by session, shift, vehicle or location, owner and ingredient. Distinguish goods still aboard from goods lost. Late evidence replays the count and posts linked differences. [review S2-9]
- [module: inventory] (MOD-INV-R-026) On review show expected and actual pieces, weight and cost. A variance in the business's own stock is a check at level warn, offers a recount or a linked adjustment, and appears on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). A variance in goods that belong to someone else is a check at level ask for a reason. [review S2-9] [decision OPUS-12]

### Custody

- [module: inventory] (MOD-INV-R-027) Separate owned, consigned, customer-owned, quarantined and transit quantities. Third-party goods stay out of owned value. The holder confirmation shows opening, dispatches, receipts, accepted loss, balance, ageing, disputes and signed evidence. [review S2-9]
- [module: inventory] (MOD-INV-R-028) `stock.inspection.commit` keeps expected and scanned serial, owner evidence and grade separately. Record unknown goods in unvalued custody pending identification. Ask for a reason on ownership conflicts. Link later acceptance or release to the same physical units.
- [module: inventory] (MOD-INV-R-029) Serialize reserve, release and pick against the same availability version. Subtract outstanding reservations once, retire consumed holds atomically and show any overcommitment separately with a warning. A retry cannot release or consume a hold twice. [review S2-9]

### Weights, packs and kits

- [module: inventory] (MOD-INV-R-030) Key each scale reading by device, epoch, session and sequence. Keep raw gross, tare, net, unit, precision and stability. Link a manual superseding ticket to the reading. Warn on instability, implausible tare and changed readings. Never count retransmission as another load.
- [module: inventory] (MOD-INV-R-031) Extend STK-R-120 packing with parent label, measured cuts, child and remainder labels, bale membership history, loss and return grade. Reconcile measured parent to children plus remaining and loss under the original conversion. Packaging itself changes no value.
- [module: inventory] (MOD-INV-R-032) One fulfilled share takes one dated kit revision and issue, or an existing manufactured output, never both.

[pack] Supply scale columns, piece and bale labels, grading terms, kit ratios, tolerances and count sheets.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-INV-R-001 | Inventory posts only through events; it holds no ledger write access | C1 |
| MOD-INV-R-002 | Outward events carry no value; the engine values them | C1, C2, INV-R-060 |
| MOD-INV-R-003 | Retrying a document posting creates no second stock entry or journal | C1, INV-R-047 |
| MOD-INV-R-004 | Stock quantities and values shown anywhere come from the kernel stock ledger | C2 |
| MOD-INV-R-005 | Each stock entry stores its stock account | C4 |
| MOD-INV-R-006 | A change of stock account transfers remaining value under the selected accounting mode [review S2-8] | C4, Design decision: keeps the tie |
| MOD-INV-R-007 | A manual journal to a stock control account is allowed with a warning and a reason, as a recorded override. Its amount shows as a "manual inventory adjustment" line on the stock-to-ledger reconciliation under perpetual accounting; under periodic accounting the period-end stock entry absorbs it and no separate line is shown. The module's events remain the normal way to change stock value [decision CORE-8] | C4, [inventory accounts](/core/chart-of-accounts/#inventory-accounts) |
| MOD-INV-R-008 | A stock-to-ledger difference at lock is a check at level ask for a reason; it does not block the lock [decision SWEEP-R1-7]. A lock requested while a revaluation is pending is accepted, takes effect when the revaluation finishes, and the user is told [decision SWEEP-R1-4]. Under periodic accounting the difference is taken after the closing stock entry [decision INV-7]. The manual inventory adjustment line is not a difference [decision CORE-8] | C4 |
| MOD-INV-R-009 | Item stock fields extend the core item by the same identifier | C5 |
| MOD-INV-R-010 | Preserve used identifiers and historical units. Offer retirement and prospective conversion [review S2-7] | C2, INV-R-013, INV-R-018 |
| MOD-INV-R-011 | Valuation method changes default to a period start, post a revaluation and rewrite nothing. Warn on other dates. [review S2-7] The method is set per entity [decision INV-4] | C2, INV-R-008 |
| MOD-INV-R-012 | Stock documents use core states; progress is a derived sub-state | C6 |
| MOD-INV-R-013 | Posted document figures are never overwritten by revaluation | C2, INV-R-298 |
| MOD-INV-R-014 | Cancellation posts reversals and changes no existing row or serial and batch list | C2, INV-R-664 |
| MOD-INV-R-015 | Added costs post as value adjustments on the receipt line and flow to later movements | C3, STK-R-133 |
| MOD-INV-R-016 | A short issue is valued provisionally; a receipt settling the shortage posts the cost difference against it [decision INV-1] | C3, INV-R-062, INV-R-063 |
| MOD-INV-R-017 | Tax on loss, sample and transfer events comes from the tax engine | C7 |
| MOD-INV-R-018 | Enabling expects accounts, locations, opening stock and a zero-difference tie-out. An unmet one is a check at level ask for a reason [decision SWEEP-R1-6] | C8 |
| MOD-INV-R-019 | The stock feed and the module cannot both post for one entity, branch and business date [decision SWEEP-R1-6] [decision MC-4]. Evidence from the other channel is kept and not posted by it. A cut-over changes posting authority [review S2-10] [decision SWEEP-R1-5] | C8 |
| MOD-INV-R-020 | Reorder runs and agent-suggested counts create proposals, not postings | C6, [principles](/ai/principles/#3-proposals-not-mutations) |
| MOD-INV-R-021 | Every write has a preview showing stock entries, adjustments and journal | C9 |
| MOD-INV-R-022 | Statutory treatment of stock events is read from packs | C10 |
| MOD-INV-R-023 | When selling and buying is off, inventory's plain receipt and issue documents do the job of goods receipt and delivery [decision INV-5] | C8 |
| MOD-INV-R-024 | Rotating blind counts are scheduled by location, bin, lot and risk; suggestions are proposals and each device event is counted once [decision OPUS-6] | C6, STK-R-240 |
| MOD-INV-R-025 | A count has a pinned cutoff, separates uncounted from counted zero, and takes late evidence as a linked difference [decision OPUS-6] | C2, C3 |
| MOD-INV-R-026 | A variance in own stock warns and goes to the owner's daily exception list; a variance in goods of someone else asks for a reason [decision OPUS-6] [decision OPUS-12] | C4 |
| MOD-INV-R-027 | Owned, consigned, customer-owned, quarantined and transit quantities stay separate, and third-party goods carry no owned value [decision OPUS-6] | C4 |
| MOD-INV-R-028 | Expected and scanned identity, owner evidence and grade are kept apart; unknown goods sit in unvalued custody [decision OPUS-6] | C2 |
| MOD-INV-R-029 | Reserve, release and pick are serialised against one availability version, and a hold is used once [decision OPUS-6] | C1, STK-R-260 |
| MOD-INV-R-030 | A scale reading has one device identity and keeps its raw values; a resend is not another load [decision OPUS-6] | C1 |
| MOD-INV-R-031 | Measured cuts, remainders and loss reconcile to the parent pack without changing value [decision OPUS-6] | C2, STK-R-120 |
| MOD-INV-R-032 | A fulfilled kit share uses one dated kit revision or one manufactured output [decision OPUS-6] | C1 |

## Decisions taken

1. Is negative stock offered at all?

   Decision (27 December 2026): Offered, at level warn by default. The issue goes through, is valued provisionally, is corrected when the receipt arrives and shows as an exception until then. Serial and batch items follow the same rule, with the serial or batch marked "not yet received". An entity may set stop per location or item group. [decision INV-1] A serial that the records show as already sold and not returned is not "not yet received". The same unit is never counted as sold twice: the bill still goes through with the serial left to be confirmed, and an exception asks someone to correct it. [decision SWEEP-SEC4-7] Stop applies to entry made online. A bill made offline and synced later still posts and raises an exception. [decision INV-1]

2. Is LIFO offered in India?

   Decision (27 December 2026): Offered. The India pack warns that LIFO is not accepted for statutory books and marks the statutory statements. Management books may use it freely. [decision INV-2]

3. Is Standard Cost in the first release?

   Decision (27 December 2026): In the product. It is built after moving average and FIFO, and nothing built earlier may prevent it. [decision INV-3]

4. May an item have different valuation methods in different entities?

   Decision (27 December 2026): Yes, per entity. A change of method is allowed and posts a revaluation. [decision INV-4]

5. Which page owns goods receipt and delivery documents?

   Decision (27 December 2026): Selling and buying owns the documents and inventory owns their stock effect. Without selling and buying, inventory's plain receipt and issue documents do the job. [decision INV-5]

6. Are packing slips enough for dispatch, with trips and carriers outside?

   Decision (27 December 2026): Yes. Transporter and vehicle details are free fields on the dispatch. Trips and carriers can be added later. [decision INV-6]

7. Periodic inventory for a module user who wants quantities without perpetual accounting?

   Decision (27 December 2026): Supported. The entity chooses perpetual or periodic accounting, and quantities are tracked either way. [decision INV-7]

8. Should the groups marked "Scanned" be reviewed before build?

   Decision (27 December 2026): Yes, review before build. This is a quality step for the builders, not a check on users. [decision INV-8]
