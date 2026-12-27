---
title: "Inventory module"
description: "Items, locations, stock documents, tracking and counting on top of the kernel's stock ledger."
sidebar:
  order: 2
---

This page says how inventory attaches to our kernel. The behaviour itself is in the domain specifications for the [inventory core](/domain-specs/inventory-core/) (requirement prefix INV) and [inventory documents](/domain-specs/inventory-documents/) (prefix STK). The [module contract](/modules/module-contract/) is binding, including the design for [back-dated movements](/modules/module-contract/#back-dated-stock-movements).

## Purpose and boundary

The module tells a business what stock it has, where it is, which batch or serial number it is and what it cost.

| Inside the module | Left elsewhere |
|---|---|
| Stock fields of items, variants, units, locations | Item, unit and location identity: core |
| Stock issues, receipts, transfers, counts, opening stock | Stock ledger, valuation and adjustment entries: kernel |
| Batches and serial numbers | Orders, commercial goods receipt and delivery, returns, pricing and landed cost allocation: [selling and buying](/modules/trade/) |
| Material requests, pick lists, reservations, putaway, packing slips | Production orders, bills of material, subcontracting: [manufacturing](/modules/manufacturing/) |
| Quality inspection, reorder proposals | Counter billing: [point of sale](/modules/point-of-sale/) |
| | Capitalising stock into an asset: [fixed assets](/modules/assets-and-projects/) |
| | Carrier shipments and delivery trips: outside the product ([scope](/start/scope-and-non-goals/)) |
| | Industry needs such as drug registers or recipes: [sector packs](/sectors/) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core masters, documents, posting and tax engines"] --> INV["Inventory"]
  SL[("Stock ledger")] --> INV
  INV --> MFG["Manufacturing (requires)"]
  INV -.-> TRD["Selling and buying (uses)"]
  INV -.-> POS["Point of sale (uses)"]
  INV -.-> AST["Fixed assets and projects (uses)"]
  INV --> SEC["Sector packs that handle goods"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only |
| Required by | Manufacturing |
| Enable | From a period start. Needs inventory accounts, a goods received not billed account, a stock adjustment account, at least one location, opening stock and a tie-out. Stock source for the entity must not be a feed from that date |
| Presentation | An entity using the module keeps perpetual inventory |
| Disable | From a period boundary, after manufacturing is disabled, with no open stock document or reservation, and with stock either zero or handed to a feed at an equal value |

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
| Item | Valuation method, account defaults, reorder levels | Legal entity or location | [Part 2](/domain-specs/inventory-core-2/) |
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
| Quality inspection | accepted, rejected | None; may block posting | None | STK-R-100 to STK-R-104, INV-R-401 to INV-R-405 |
| Packing slip | none | None | None | STK-R-120, STK-R-121 |
| Goods receipt and delivery (owned by selling and buying) | billed status | Inward or outward | See the events below | STK-R-150 to STK-R-198 |

An amendment is a reversal of the old version followed by the new one.

## Events sent to the posting engine

Every event carries: entity, branch, posting date and time, source document, version and line, item, stock-unit quantity, location or locations, batch and serial numbers, dimensions, reason code where a loss or gain is booked, and the idempotency key (entity, source, document, version, event, line, book). An inward event carries the incoming cost. An outward event carries no value: the engine computes it.

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Goods received before bill (`J033`) | A goods receipt posts | Supplier, order line, accepted cost | Inventory / goods received not billed | Cancel the receipt |
| Stock supplier bill (`J032`) | A purchase bill that receives stock posts | Supplier, cost including capitalised amounts | Inventory / payable, with tax lines from the tax engine | Cancel the bill |
| Stock sold (`J150`) | A delivery, or an invoice that moves stock, posts | Customer | Cost of goods sold / inventory | Cancel the document |
| Stock returned by customer (`J010`) | A return is accepted | Original issue line | Inventory / cost of goods sold | Cancel the return |
| Stock returned to supplier | A supplier return posts | Original receipt line | A supplier return document: goods received not billed / inventory, both before and after the bill. After billing, the debit note then posts payable / goods received not billed under `J036`. A debit note that itself moves stock credits inventory directly. See proposed additions for a price difference | Cancel the return |
| Branch dispatch and receipt (`J115`, `J116`) | A transfer crosses branches | Both branches, transfer key | As in the catalogue | Cancel receipt, then dispatch |
| Transfer between registrations (`J117`, `J118`) | A taxable transfer posts | Both registrations | Tax lines only, from the tax engine | With the transfer |
| Trial dispatch (`J164`) | Goods go out on approval | Customer | Stock on approval / inventory | Return document |
| Sample or promotion issue (`J165`) | Samples are released | Reason | Advertising / inventory | Cancel the issue |
| Abnormal loss (`J151`) | Damage, expiry or theft is approved | Reason | Abnormal waste / inventory. Tax credit review by the tax engine | Cancel the issue |
| Write-down and recovery (`J152`, `J153`) | Period-end assessment | Basis of estimate | Write-down / allowance, and the reverse. No stock entry | Catalogue rules |
| Stock receipt without supplier (proposed) | Stock is found, donated or returned from internal use | Reason, incoming cost | Inventory / stock adjustment | Cancel the receipt |
| Repack (proposed) | A repack posts | Inputs, outputs, added charges | Output inventory / input inventory and charges absorbed | Cancel the repack |
| Internal consumption (proposed) | Stock is used by the business | Expense category | Expense / inventory | Cancel the issue |
| Location transfer (proposed) | A move within a branch posts | Source and destination | Destination inventory / source inventory, if the accounts differ | Cancel the transfer |
| Count difference (proposed) | A count posts | Counted quantity and rate | Inventory / stock adjustment, or the reverse | Cancel the count, or count again |
| Stock valuation adjustment (proposed) | The engine finds a changed value | Adjusted movement, cause | Same pair as the adjusted movement | Removed by reversing the cause |
| Added cost on stock (proposed) | Landed cost or a price difference reaches a receipt | Receipt line, amount | Inventory / charge clearing | Cancel the cost document |
| Opening stock and source cut-over (proposed) | The module is enabled | Quantity and value by item and location | Inventory / cut-over or opening difference | Reverse the opening before later movements exist |
| Standard cost revaluation (proposed) | A new standard cost takes effect | Old and new cost | Inventory / revaluation, or the reverse | Reversal of the cost record |

Production issues, outputs and job work (`J146` to `J149`, `J154`, `J155`) belong to the manufacturing page. Which document raises `J033`, `J032` and `J150` is set by the selling and buying page; the stock side is as above. When that module is off, a stock receipt and a stock issue raise `J033` and `J150`.

### Proposed additions to the posting catalogue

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

- Each stock entry stores the account it was posted to. Changing the account set on a location or item moves the remaining value with a posted transfer between the two accounts, so the tie still holds.
- The reconciliation report gives, per account and date: stock ledger value, general ledger balance, difference, and the entries behind any difference. It also lists pending revaluations, negative balances and aged in-transit and unbilled lines.
- Entries and journals commit together, so the expected difference is zero with no tolerance.
- Close checklist task: the difference is zero, no revaluation is pending, no stock document dated in the period is waiting to post, and counts due in the period are posted.
- At year end the [stock agreement gate](/workflows/period-close/#stock-agreement-before-year-end) is written for a feed. For a module entity it becomes this task with zero tolerance, as that page now states.

## Adoption of the domain specification

"Read" means the requirement text was read. "Scanned" means titles were read and the text was searched for changes to posted records; such a group needs a closer review before build.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Item master | INV-R-001 to INV-R-014 | Adopted. Changed: INV-R-013 delete and merge, INV-R-008 method change (C2) | Read |
| Units | INV-R-015 to INV-R-018 | Adopted. Changed: INV-R-018, no rewrite of balances to a new unit (C2) | Read |
| Variants and alternatives | INV-R-019 to INV-R-026 | Adopted | Read |
| Opening stock | INV-R-027, INV-R-028 | Adopted; posts through the opening event (C1) | Read |
| Locations | INV-R-029 to INV-R-032 | Adopted on the shared location master. Changed: INV-R-030 delete, INV-R-032 account change (C5, C4) | Read |
| Stock dimensions and company restriction | INV-R-033 to INV-R-036 | Adopted as entity visibility and core dimensions. INV-R-034: no value written back to a posted line (C2) | Read |
| Price lists and line defaulting | INV-R-037 to INV-R-042 | Not adopted here; prices and line defaults belong to the core catalogue and selling and buying (C5) | Read |
| Replenishment and series | INV-R-043 to INV-R-045 | Adopted; reorder creates proposals (C6) | Read |
| Standard cost | INV-R-046, INV-R-052, INV-R-061 | Adopted. Balance value comes from entries, not today's rate (C2) | Read |
| Ledger entries and controls | INV-R-047 to INV-R-053 | Changed: kernel stock ledger; stock lock date and period locks replace several freeze controls; INV-R-053 not needed (C2, C3) | Read |
| Negative stock | INV-R-054 to INV-R-056 | Adopted; a later settlement posts an adjustment (C3) | Read |
| Balances and commitments | INV-R-057 to INV-R-059 | Adopted as projections | Read |
| Valuation methods | INV-R-060, INV-R-062 to INV-R-072 | Adopted as kernel valuation. Changed: INV-R-068 refresh writes no document (C2); INV-R-072 platform rounding (K11) | Read |
| Back-dating and reposting | INV-R-073 to INV-R-079 | Replaced by [the contract design](/modules/module-contract/#back-dated-stock-movements) (C3) | Read |
| Stock closing | INV-R-080, INV-R-081 | Adopted as a rebuildable projection; it is not a lock (C2) | Read |
| Stock accounting | INV-R-082 to INV-R-085 | Changed: posting rules and reversal entries; no periodic mode inside the module (C1, C2) | Read |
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
| Inspection | STK-R-100 to STK-R-104 | Adopted | STK-R-102, STK-R-104 read |
| Shipments and delivery trips | STK-R-110 to STK-R-117 | Not adopted (logistics execution is out of scope) | Scanned |
| Packing slips | STK-R-120, STK-R-121 | Adopted | Scanned |
| Landed cost | STK-R-130 to STK-R-133 | Document belongs to selling and buying; the reverse-and-repost of receipts (STK-R-133) is replaced by added-cost events (C2) | Read |
| Product bundles | STK-R-140, STK-R-141 | Left to selling and buying | Scanned |
| Delivery and receipt | STK-R-150 to STK-R-198 | Commercial rules belong to selling and buying; stock movements (STK-R-175 to STK-R-178) adopted with C3 | STK-R-150 to STK-R-156, STK-R-160 to STK-R-168 and STK-R-175 to STK-R-182 read; rest scanned |
| Putaway | STK-R-200 to STK-R-204 | Adopted | Read |
| Material requests and pick lists | STK-R-210 to STK-R-226 | Adopted with core states (C6) | STK-R-211, STK-R-212, STK-R-221 read; rest scanned |
| Counts | STK-R-240 to STK-R-249 | Adopted, except rewriting of posted figures (STK-R-247) and comparison adjustments (STK-R-248) (C2) | Read |
| Reservations and shared controls | STK-R-260 to STK-R-269 | Adopted | STK-R-260 to STK-R-268 read; STK-R-269 scanned |
| Stock views and repost actions | STK-R-300 to STK-R-314 | Views adopted; STK-R-304 not adopted (C3) | STK-R-303, STK-R-304 read; rest scanned |
| Subcontracting | STK-R-400 to STK-R-432 | Left to manufacturing | STK-R-417, STK-R-418 read; rest scanned |

## Where our invariants change the source behaviour

1. Design decision: no reposting. The source recalculates later movements in place and saves new rates into ledger rows (INV-R-073, INV-R-075, INV-R-078, INV-R-294, INV-R-295). This conflicts with C2 and C3. Options are rewrite, reverse and repost, or adjust. We adjust, as in the contract.
2. Design decision: accounting is never regenerated. The source deletes a voucher's ledger rows and writes new ones (INV-R-078). This breaks invariant K3. Options are regeneration or a further journal. Each value change posts its own journal.
3. Design decision: cancellation adds rows and changes none. The source marks originals cancelled (INV-R-079, INV-R-084, INV-R-664, STK-R-054). Options are to keep a cancelled flag or to add linked reversals. We post reversals dated on the original date; "cancelled" is derived from the link.
4. Design decision: running figures are projections. The source shifts stored balances on later rows (INV-R-073, INV-R-066). Options are to update stored balances or to derive them. We store quantity and value per entry and rebuild running figures.
5. Design decision: late costs adjust. Landed cost and repricing from the bill reverse and repost or re-rate the receipt (STK-R-133, STK-R-167, STK-R-168, INV-R-454). Options are to re-rate the receipt or to post the added cost. We post an added-cost event on the receipt line. The engine splits its effect between stock on hand and movements already issued.
6. Design decision: posted documents keep their figures. Replay writes rates and amounts back to documents, counts and projects (INV-R-235, INV-R-274, INV-R-298, INV-R-299, INV-R-335, STK-R-247). Options are to overwrite or to show both. We read current values from the ledger and show them beside the posted figures.
7. Design decision: no repair records. A repair tool inserts an unsubmitted ledger record, and a comparison adjustment counts stock out and in to restore figures (INV-R-209, INV-R-262 to INV-R-276). Options are to keep such repairs or to report and adjust. With append-only entries and rebuildable balances, the audit reports differences and a person approves an adjustment with a reason.
8. Design decision: a count survives back-dating. In the source a later count stops the quantity shift, and a later comparison adjustment blocks the movement (INV-R-073, INV-R-053). Options are to refuse the movement or to adjust the count. We post an adjustment to the count so the counted balance holds.
9. Design decision: a shortage settled later adjusts the issue. Where negative stock is allowed, the source gives a receipt into a shortage a value change that can differ from quantity times its cost (INV-R-062, INV-R-063). Options are to leave the difference inside the receipt or to adjust the short issue. We keep the receipt at its cost and post the difference against the short issue, so no movement's original value differs from its facts.
10. Design decision: history blocks destructive master changes. Deleting an item removes balances, prices and variants, merging rebuilds valuation from 1900, and a unit change rewrites balances (INV-R-013, INV-R-018). Options are to allow before first use or never. We allow delete and unit change only before any stock entry; otherwise the item is deactivated, and a duplicate is emptied by posted transfer documents.
11. Design decision: a valuation method changes only forward. Switching a used item to Moving Average reposts earlier entries (INV-R-008, INV-R-814). Options are to revalue history or to change forward only. We change the method from a period start, carry quantity and value across and leave history unchanged.
12. Design decision: dimensions and batches are retired, not removed. Deleting a dimension removes ledger fields, and cancellation deletes automatically created batches (INV-R-806, STK-R-417). Options are removal or deactivation. We deactivate both.
13. Design decision: two locks only. The source has a freeze date, a freeze age, a closing and a period check (INV-R-050, INV-R-051, STK-R-055). Options are to keep four controls or two. We use the stock lock date per location and the ledger's period locks. A rolling freeze age may advance the stock lock date by schedule.
14. Design decision: exact arithmetic. The source uses binary floating point and a legacy rounding default (INV-R-072, STK-R-001). Options are to reproduce the source rounding or use the platform rule. We use exact decimals and a named tie rule, as in the [configuration model](/core/configuration-model/#rounding).

## Settings and rule-pack parameters

Settings are declared in the registry, dated and audited.

| Setting | Level | Default |
|---|---|---|
| Valuation method | Entity, item | FIFO |
| Allow negative stock | Entity, item, location (for offline counters); batch separately | Off |
| Stock lock date; automatic advance after N days | Location | Empty; off |
| Who may back-date | Entity | Stock manager role |
| Revaluation job threshold | Entity | See contract open decisions |
| Picking order (FIFO, LIFO, expiry) | Entity | FIFO |
| Serial and batch tracking; batch-wise pooled valuation | Entity | Off; off |
| Stock reservation; partial reservation | Entity | Off; on |
| Automatic reorder; notification | Entity | Off; off |
| Putaway | Entity | Off |
| Inspection missing or rejected: stop or warn | Entity | Stop |
| Over-delivery and over-receipt allowance | Entity, item | 0 |
| Rounding tie rule; quantity precision | Entity | Half away from zero; 3 |
| Stock account by location, item group or item | Entity | By location |

| Rule-pack parameter | Used for |
|---|---|
| Input tax credit treatment of lost, destroyed or free-issued goods | Passed to the tax engine on loss and sample events |
| Movement document (e-way bill) applicability and validity | Sub-state on goods movements |
| Tax treatment of transfers between registrations | Transfer events |
| Permitted valuation methods for the books and for tax | Restricts the valuation setting |

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `stock.balance` | query | Quantity and value by item, location, batch, serial, as at a date and as known on a date |
| `stock.ledger` | query | Entries with their adjustments and links |
| `stock.explain_cost` | query | Why a movement costs what it does |
| `stock.availability` | query | On hand, reserved, ordered, projected |
| `stock.reconcile` | query | Tie to control accounts with differences |
| `stock.movement.preview`, `stock.movement.commit` | preview, commit | Issue, receipt, transfer, repack; preview shows adjustments |
| `stock.document.cancel.preview`, `.commit` | preview, commit | Reversal and the resulting adjustments |
| `stock.count.preview`, `stock.count.commit` | preview, commit | Post a count |
| `stock.opening.preview`, `.commit` | preview, commit | Opening stock and tie-out |
| `stock.standard_cost.preview`, `.commit` | preview, commit | Set a cost and revalue |
| `stock.request.preview`, `.commit` | preview, commit | Material request or reorder proposal |
| `stock.pick.preview`, `.commit` | preview, commit | Pick list |
| `stock.reservation.preview`, `.commit` | preview, commit | Reserve or release |
| `stock.inspection.preview`, `.commit` | preview, commit | Record a result |
| `stock.item.preview`, `.commit` | preview, commit | Stock fields of an item |
| `stock.location.lock.preview`, `.commit` | preview, commit | Move a stock lock date (administrative) |

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Stock kept outside | The module stays off. The [stock valuation movement feed](/core/external-subledgers/#stock-valuation-movement) sends values. No stock ledger quantities are held |
| Module on | The feed for stock is refused from the cut-over date |
| Outside till or e-commerce system, stock inside | It sends item quantities as stock issue requests with its source keys; the module values them |
| Moving from feed to module | Reconcile the feed to its closing value, count stock, post the cut-over event, confirm the tie |
| Moving from module to feed | Close and reconcile the module's last period, send the closing value as the feed's opening, post a reversing cut-over. History stays |
| Periodic inventory | Only for entities without the module |

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-INV-R-001 | Inventory posts only through events; it holds no ledger write access | C1 |
| MOD-INV-R-002 | Outward events carry no value; the engine values them | C1, C2, INV-R-060 |
| MOD-INV-R-003 | Retrying a document posting creates no second stock entry or journal | C1, INV-R-047 |
| MOD-INV-R-004 | Stock quantities and values shown anywhere come from the kernel stock ledger | C2 |
| MOD-INV-R-005 | Each stock entry stores its stock account | C4 |
| MOD-INV-R-006 | A change of stock account on a location or item posts a transfer of the remaining value | C4, Design decision: keeps the tie |
| MOD-INV-R-007 | A manual journal to a stock control account is refused | C4, [inventory accounts](/core/chart-of-accounts/#inventory-accounts) |
| MOD-INV-R-008 | The reconciliation report and close task block a lock on any difference or pending revaluation | C4 |
| MOD-INV-R-009 | Item stock fields extend the core item by the same identifier | C5 |
| MOD-INV-R-010 | An item with a stock entry cannot be deleted or have its stock unit changed | C2, INV-R-013, INV-R-018 |
| MOD-INV-R-011 | Valuation method changes take effect at a period start and rewrite nothing | C2, INV-R-008 |
| MOD-INV-R-012 | Stock documents use core states; progress is a derived sub-state | C6 |
| MOD-INV-R-013 | Posted document figures are never overwritten by revaluation | C2, INV-R-298 |
| MOD-INV-R-014 | Cancellation posts reversals and changes no existing row or serial and batch list | C2, INV-R-664 |
| MOD-INV-R-015 | Added costs post as value adjustments on the receipt line and flow to later movements | C3, STK-R-133 |
| MOD-INV-R-016 | A receipt settling a shortage posts the cost difference against the short issue | C3, INV-R-062, INV-R-063 |
| MOD-INV-R-017 | Tax on loss, sample and transfer events comes from the tax engine | C7 |
| MOD-INV-R-018 | Enabling needs accounts, locations, opening stock and a zero-difference tie-out | C8 |
| MOD-INV-R-019 | The stock feed and the module cannot both post for one entity and period | C8 |
| MOD-INV-R-020 | Reorder runs and agent-suggested counts create proposals, not postings | C6, [principles](/ai/principles/#3-proposals-not-mutations) |
| MOD-INV-R-021 | Every write has a preview showing stock entries, adjustments and journal | C9 |
| MOD-INV-R-022 | Statutory treatment of stock events is read from packs | C10 |
| MOD-INV-R-023 | When selling and buying is off, stock receipt and issue documents remain usable | C8 |

## Open decisions for the product owner

| Number | Question | Recommendation |
|---|---|---|
| 1 | Is negative stock offered at all | Offer it, off by default, never for serial items |
| 2 | Is LIFO offered in India | Keep it out of statutory books; let the pack say which methods are allowed |
| 3 | Is Standard Cost in the first release | Later; it adds revaluation and variance rules |
| 4 | May an item have different valuation methods in different entities | Yes, per entity |
| 5 | Which page owns goods receipt and delivery documents | Selling and buying owns them; inventory owns their stock effect. Confirm with that page |
| 6 | Are packing slips enough for dispatch, with trips and carriers outside | Yes |
| 7 | Periodic inventory for a module user who wants quantities without perpetual accounting | Not supported |
| 8 | Should the groups marked "Scanned" be reviewed before build | Yes |
