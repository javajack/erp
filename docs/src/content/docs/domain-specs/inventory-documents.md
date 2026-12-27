---
title: "Stock documents"
description: "Behaviour of stock entries, receipts, deliveries, counts, reservations and subcontracting documents."
sidebar:
  order: 30
---

&lt;!-- parts:start -->
:::note[This specification has 4 parts]
1. [Stock documents](/domain-specs/inventory-documents/): 75 requirements, STK-R-001 to STK-R-075
2. [Stock documents (part 2)](/domain-specs/inventory-documents-2/): 60 requirements, STK-R-100 to STK-R-174
3. [Stock documents (part 3)](/domain-specs/inventory-documents-3/): 65 requirements, STK-R-200 to STK-R-432
4. [Stock documents (part 4)](/domain-specs/inventory-documents-4/)

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

This page specifies the documents that move, count, reserve and value stock. It is written for someone building a new system, so it states behaviour, not code. Requirements cite rule ids from the knowledge base. Statements from market research cite claim ids.

## 1. Scope

In scope:
- Stock entries (issue, receipt, transfer, manufacture, repack, disassembly, subcontracting movements).
- Purchase receipts and delivery notes with their returns, and the accounting they post.
- Landed cost vouchers, quality inspection, packing slips, shipments, delivery trips, product bundles.
- Stock reconciliation, stock reservation, pick lists, material requests, putaway.
- Outward and inward subcontracting, and the read-only stock views that came with these packages.

Out of scope: the stock ledger itself, valuation methods, serial numbers and batches. They belong to the inventory core page. This page says what each document posts and checks; the core page says how a movement is valued.

Rule packages used: E-STK-ENTRY, E-STK-RCPT-DLV, E-STK-PLAN, E-STK-REST and E-SUBCON. All five have been re-read line by line against the code.

The page is in parts:

| Part | File | Content |
|---|---|---|
| 1 | inventory-documents | Scope, records, lifecycles, stock entry requirements |
| 2 | inventory-documents-2 | Inspection, dispatch, landed cost, delivery notes, purchase receipts, shared controls |
| 3 | inventory-documents-3 | Putaway, material requests, pick lists, reconciliation, reservation, stock views, subcontracting |
| 4 | inventory-documents-4 | Worked calculations, settings, architecture notes, India, research, open items, traceability |

Terms used on this page:
- Line: one item row of a document. Header: the document-level fields.
- Stock unit: the unit in which the ledger counts an item. Factor: how many stock units one entered unit is.
- Submit: make a document effective. Cancel: reverse its effects.
- Repost: recompute ledger values after a change that affects earlier or later movements.
- Refusal: the system stops the action and keeps nothing of it.

## 2. Concepts and records

| Record | Represents | Key data | ERPNext name |
|---|---|---|---|
| Stock movement document | A goods movement not driven by sale or purchase | purpose, lines with source and target, quantity, rate | Stock Entry, Stock Entry Detail |
| Movement type | A named preset of a purpose | purpose, defaults | Stock Entry Type |
| Goods receipt | Goods or services received from a supplier | accepted and rejected quantity, rate, taxes | Purchase Receipt |
| Delivery | Goods sent to a customer or internal party | quantity, warehouse, components | Delivery Note |
| Landed cost allocation | Extra charges added to the cost of received goods | charges, sources, shares | Landed Cost Voucher |
| Inspection | A quality check of an item on a document | readings, decision | Quality Inspection, Quality Inspection Template |
| Consignment | Parcels handed to a carrier | parcels, delivery notes | Shipment |
| Vehicle run | Ordered stops for deliveries | driver, vehicle, stops | Delivery Trip |
| Packing slip | Contents of numbered packages | case range, quantities | Packing Slip |
| Bundle | An item sold as a set of stock items | components per bundle | Product Bundle, Packed Item |
| Count | Counted quantity and rate that replace the book figures | quantity, rate, difference account | Stock Reconciliation |
| Putaway rule | Capacity and priority of a warehouse for an item | capacity, priority | Putaway Rule |
| Request | A demand for stock | purpose, quantity, warehouses | Material Request |
| Pick list | Where to take stock from | locations, picked quantity | Pick List |
| Reservation | Stock set aside for a voucher line | reserved, delivered, transferred, consumed | Stock Reservation Entry |
| Subcontracting BOM | Service item that stands for making a finished good | finished quantity, service quantity | Subcontracting BOM |
| Subcontracting order | Work placed with a job worker | finished goods, service lines, material supplied | Subcontracting Order |
| Subcontracting receipt | Finished goods back from the job worker | accepted, rejected, lost, consumed materials | Subcontracting Receipt |
| Inward order | Work done for a customer on customer material | finished goods, materials, deliveries | Subcontracting Inward Order |
| Ledger line | One signed stock movement | item, warehouse, quantity, value | Stock Ledger Entry |
| Balance | Current figures per item and warehouse | actual, ordered, reserved, requested | Bin |
| Tracking package | Serial numbers and batches of one movement | entries | Serial and Batch Bundle |

~~~mermaid
flowchart LR
  MR[Material request] --> PL[Pick list]
  MR --> SE[Stock entry]
  PL --> DN[Delivery]
  PL --> SE
  RES[Reservation] --- PL
  PR[Goods receipt] --> LCV[Landed cost]
  PR --> QI[Inspection]
  DN --> PS[Packing slip]
  DN --> SH[Shipment and trip]
  SO[Subcontracting order] --> SE
  SO --> SR[Subcontracting receipt]
  SR --> PR
  SE --> LED[Ledger lines and balances]
  PR --> LED
  DN --> LED
  REC[Count] --> LED
  SR --> LED
~~~

## 3. Lifecycles

Every submittable document goes Draft, Submitted, Cancelled. A cancelled document can be amended into a new draft. Derived statuses sit on top of this.

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit checks pass
  Submitted --> Cancelled: cancel checks pass
  Cancelled --> Draft: amend
~~~

### 3.1 Stock entry and transit

| Transition | Trigger | Checks | Effects | Rules |
|---|---|---|---|---|
| Draft to Submitted | submit | purpose, warehouses, quantities, limits | work order, ledger, accounts, repost | STK-R-050 |
| Submitted to Cancelled | cancel | reservation use, asset repair, order closure | reversal of ledger and accounts | STK-R-051 |
| Request: Not Started to In Transit | transit dispatch | transit destination warehouses | request transfer status | STK-R-010 |
| Request: In Transit to Completed | end-of-transit receipt | quantities within dispatch | transferred percentage | STK-R-010, STK-R-011 |

### 3.2 Purchase receipt status

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> ToBill: submit
  ToBill --> PartlyBilled: part invoiced
  PartlyBilled --> Completed: billed 100
  ToBill --> Completed: billed 100
  ToBill --> ReturnIssued: returned 100
  ToBill --> Closed: close
  Closed --> ToBill: reopen
  ToBill --> Cancelled: cancel
~~~

| Status | Condition (first match wins) | Rules |
|---|---|---|
| Closed, then Cancelled | closed by user; cancelled | STK-R-161 |
| Completed | billed at least 100, or zero total and not fully returned | STK-R-161 |
| Return Issued, Return | returned 100; a submitted return with nothing billed | STK-R-161 |
| Partly Billed, To Bill, Draft | by billed percentage | STK-R-161 |

### 3.3 Delivery note status

| Status (first match) | Condition | Rules |
|---|---|---|
| Closed, Cancelled | closed; cancelled | STK-R-154 |
| Return, Return Issued | submitted return billed 0; returned 100 | STK-R-154 |
| Completed, Partially Billed, To Bill, Draft | billed 100; in between; billed 0; otherwise | STK-R-154 |

### 3.4 Material request

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Pending: submit
  Pending --> PartiallyOrdered: ordered under 100
  Pending --> Ordered: ordered 100
  PartiallyOrdered --> Ordered
  Pending --> Stopped: stop
  Stopped --> Pending: reopen
  Pending --> Cancelled: cancel
~~~

Ordered reads Issued or Transferred for issue and transfer requests; Received and Partially Received apply to purchase and customer provision. Guards and order of tests are in STK-R-211.

### 3.5 Pick list

| Status (first match) | Condition | Rules |
|---|---|---|
| Cancelled | cancelled | STK-R-222 |
| Completed, Partly Delivered | delivery list fully or partly delivered | STK-R-222 |
| Partially Transferred, Completed | other purposes with transfer progress | STK-R-222 |
| Open, Draft | submitted; otherwise | STK-R-222 |

### 3.6 Reservation

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> PartiallyReserved: submit, under voucher quantity
  Draft --> Reserved: submit, full
  Reserved --> PartiallyDelivered
  PartiallyReserved --> PartiallyDelivered
  PartiallyDelivered --> Delivered
  Reserved --> PartiallyUsed: transferred or consumed
  PartiallyUsed --> Closed: transfer and consumption reach reserved
  Reserved --> Cancelled
~~~

The exact order of tests is in STK-R-263.

### 3.7 Subcontracting

| Record | Statuses | Trigger and guard | Rules |
|---|---|---|---|
| Subcontracting order | Draft, Open, Partial Material Transferred, Material Transferred, Partially Received, Completed, Closed, Cancelled | submit, material supply, receipt, close or reopen (purchase order not Closed or On Hold) | STK-R-407 |
| Subcontracting receipt | Draft, Completed, Return, Return Issued, Cancelled | submit, return, cancel | STK-R-419 |
| Inward order | Draft, Open, Ongoing, Produced, Delivered, Returned, Closed, Cancelled | material receipt, production, delivery, return | STK-R-431 |

A delivery trip moves Draft, Scheduled, In Transit, Completed, Cancelled (STK-R-116). An inspection is Draft, Submitted or Cancelled (STK-R-102).

## 4. Requirements

Requirement ids are STK-R-001 onwards. Numbers are stable and grouped by capability; gaps between groups are intentional.

"Stock quantity" means the line quantity converted into the item's stock unit. "Precision" means the number of decimals configured for the named field. "Rounded" uses the site rounding method of STK-R-001. How a movement is valued inside the stock ledger (queues, moving average, serial and batch valuation) belongs to the page inventory-core; this page states what each document asks the ledger to do and what it checks.

### 4.1 Arithmetic shared by stock entries

#### STK-R-001 Rounding and tolerance
The system must treat an empty or unreadable numeric input as zero, round only where a precision is given, and use a tolerance of one unit at that precision (1 / 10^precision). ([E-STK-ENTRY-001](/kb/rules/e-stk-entry-1/#e-stk-entry-001))
- Methods: legacy banker's rounding (scale, round to 8 decimals, then nearest integer; an exact half goes to even at zero precision and upward otherwise), modern banker's rounding (scale the magnitude, round to 12 decimals, nearest even), and commercial rounding (ties away from zero). Legacy banker's rounding is the fallback. ([E-STK-ENTRY-001](/kb/rules/e-stk-entry-1/#e-stk-entry-001))
- Refusal: an unknown rounding method stops processing. ([E-STK-ENTRY-001](/kb/rules/e-stk-entry-1/#e-stk-entry-001))
- Setting: System Settings rounding method.

#### STK-R-002 Stock quantity and units
Every movement line must carry entered quantity, entered unit, stock unit and conversion factor, and stock quantity = entered quantity x factor, rounded at the line's stock quantity precision. ([E-STK-ENTRY-038](/kb/rules/e-stk-entry-1/#e-stk-entry-038))
- Refusals: an entered quantity of zero (unless zero quantities are explicitly allowed or the rejected-quantity exception of receipts applies); a missing or zero factor; a stock quantity that rounds to zero. A negative factor is not blocked at this step. ([E-STK-ENTRY-038](/kb/rules/e-stk-entry-1/#e-stk-entry-038))
- A negative entered quantity and an item that does not maintain stock must be refused. ([E-STK-ENTRY-039](/kb/rules/e-stk-entry-1/#e-stk-entry-039))
- A disabled unit must be refused for the entered unit and for the stock unit. A unit flagged whole-number must refuse a non-integer quantity (rounded at the field precision; a zero or empty quantity is skipped). ([E-STK-ENTRY-339](/kb/rules/e-stk-entry-3/#e-stk-entry-339))

#### STK-R-003 Bill quantities and whole units
When component demand is derived from a bill of materials (BOM), it must be the sum of quantity x factor (factor defaulting to 1) per item. For a whole-number stock unit the total is first rounded to 9 decimals and then taken up to the next integer; other quantities are unchanged. ([E-STK-ENTRY-082](/kb/rules/e-stk-entry-1/#e-stk-entry-082)) The unit yield of a secondary output of nested bills is the sum of the nested quantities per bill row for one unit of the finished item, walking every sub-assembly level, adding both paths when one bill is reached twice and covering process loss (a phantom bill ignores its loss). ([E-STK-ENTRY-003](/kb/rules/e-stk-entry-1/#e-stk-entry-003))

### 4.2 Purposes, types and common checks

#### STK-R-004 Purposes
The system must accept exactly these purposes and refuse a missing or other one. ([E-STK-ENTRY-034](/kb/rules/e-stk-entry-1/#e-stk-entry-034))

| Purpose | Required sides of each line | Keeps a link to an inward subcontracting order |
|---|---|---|
| Material Issue | source only | no |
| Material Receipt | target only | no |
| Material Transfer | source and target | no |
| Repack | per output classification (STK-R-012) | no |
| Send to Subcontractor | source and target | no |
| Material Consumption for Manufacture | source only | no |
| Disassemble | per output classification | no |
| Manufacture | per output classification | yes |
| Material Transfer for Manufacture | source and target | yes |
| Receive from Customer | target only | yes |
| Return Raw Material to Customer | source only | yes |
| Subcontracting Delivery | source only | yes |
| Subcontracting Return | target only | yes |

Purposes that require one side only clear the other side on the header and lines; for every purpose, a line with both sides absent is first filled from the header, then each missing mandatory side separately. ([E-STK-ENTRY-034](/kb/rules/e-stk-entry-1/#e-stk-entry-034), [E-STK-ENTRY-047](/kb/rules/e-stk-entry-1/#e-stk-entry-047)) After normalising, a line with source equal to target must be refused unless the purpose is Material Transfer or Material Transfer for Manufacture, and a line with neither warehouse must be refused. ([E-STK-ENTRY-049](/kb/rules/e-stk-entry-1/#e-stk-entry-049)) A line warehouse must belong to the voucher company (an ownerless warehouse is tolerated); this is checked before pricing and again after defaults. ([E-STK-ENTRY-077](/kb/rules/e-stk-entry-1/#e-stk-entry-077))

- Refusal: a line still missing a mandatory source or target after filling must be refused. ([E-STK-ENTRY-047](/kb/rules/e-stk-entry-1/#e-stk-entry-047))

#### STK-R-005 Stock entry types
The system must let users name types that preset a purpose. ([E-STK-ENTRY-270](/kb/rules/e-stk-entry-3/#e-stk-entry-270), [E-STK-ENTRY-271](/kb/rules/e-stk-entry-3/#e-stk-entry-271))
- Only a name from the purpose list may be flagged standard. A standard type must not preset transit. A custom type whose purpose is not Material Transfer has its transit flag cleared. A standard type must not be deleted. ([E-STK-ENTRY-270](/kb/rules/e-stk-entry-3/#e-stk-entry-270), [E-STK-ENTRY-271](/kb/rules/e-stk-entry-3/#e-stk-entry-271), [E-STK-ENTRY-272](/kb/rules/e-stk-entry-3/#e-stk-entry-272))
- Setting: the type's "add to transit" preset.

#### STK-R-006 Cross-document integrity
At validation the system must refuse: a referenced work order, job card, pick list, order, outgoing entry, source entry, material request or line-level against entry of another company ([E-STK-ENTRY-016](/kb/rules/e-stk-entry-1/#e-stk-entry-016)); a referenced pick list line or job card line whose parent is not the header's pick list or job card ([E-STK-ENTRY-017](/kb/rules/e-stk-entry-1/#e-stk-entry-017)); a posting-time instant earlier than the outgoing entry's when one is linked (equal is allowed) ([E-STK-ENTRY-075](/kb/rules/e-stk-entry-1/#e-stk-entry-075)).
- The validation order is: reference company and parentage, load the work order context, warehouse company, duplicate bundle and posting time, then purpose and item checks; disassembly also checks source chronology. ([E-STK-ENTRY-014](/kb/rules/e-stk-entry-1/#e-stk-entry-014)) Customer supplies, stock quantities, bundle warehouses, consumption enablement and order, transfer ceilings, returns, job card requirements, substitutions, source, bill, loss, purchase order and dimension company follow. ([E-STK-ENTRY-014](/kb/rules/e-stk-entry-1/#e-stk-entry-014)) Then: output classification and finished goods (production), warehouse, company and request checks, disassembly quantities, batches, picks, inspection, completion, whole units, output limits, pending card production, difference account, card data, repack, bundle building, pricing, capacity, components, finished tracking, mandatory dimensions, warehouses, subcontract closure and subcontract checks. ([E-STK-ENTRY-015](/kb/rules/e-stk-entry-1/#e-stk-entry-015))
- Dimensions: a project, cost center or other accounting dimension that has an owning company must match the voucher company, on header and lines. ([E-STK-ENTRY-352](/kb/rules/e-stk-entry-3/#e-stk-entry-352)) A mandatory (or conditionally mandatory) inventory dimension must be filled on the source side of a line with a source and on the destination side of a line with a target. ([E-STK-ENTRY-343](/kb/rules/e-stk-entry-3/#e-stk-entry-343))
- Warehouse changes: outside Manufacture, when the header default warehouse changes on a saved entry it is copied to lines only if no matching line changed that warehouse in the same edit, and the header default is cleared when lines hold more than one distinct value. The update is refused if the result fails write permission. ([E-STK-ENTRY-344](/kb/rules/e-stk-entry-3/#e-stk-entry-344))

#### STK-R-007 Common save-time gates
On every save the system must refuse: a posting date inside an enabled accounting period that closes stock entries (both ends inclusive) unless the user holds the period's exempted role ([E-STK-ENTRY-424](/kb/rules/e-stk-entry-4/#e-stk-entry-424)); a referenced master restricted to companies that exclude the voucher company ([E-STK-ENTRY-425](/kb/rules/e-stk-entry-4/#e-stk-entry-425)); saving while a bulk deletion job runs for this record type ([E-STK-ENTRY-426](/kb/rules/e-stk-entry-4/#e-stk-entry-426)).

#### STK-R-008 Manufacturing context gates
When a work order is named, the system must require it to be submitted and not Stopped; a Closed order blocks new (submit-state) Manufacture, consumption and non-return manufacturing transfer entries. A later failing check takes message precedence. ([E-STK-ENTRY-152](/kb/rules/e-stk-entry-2/#e-stk-entry-152))
- The work order link is kept only for Manufacture, manufacturing transfer, manufacturing consumption, Disassemble and Material Transfer. For Manufacture or consumption of an order that does not track semi-finished goods, a non-zero completed quantity is required, then the operation and duplicate checks of STK-R-016. ([E-STK-ENTRY-052](/kb/rules/e-stk-entry-1/#e-stk-entry-052))
- Material Consumption for Manufacture must be refused unless continuous consumption is enabled. ([E-STK-ENTRY-053](/kb/rules/e-stk-entry-1/#e-stk-entry-053)) Cancelling such an entry must be refused when the order is Completed. ([E-STK-ENTRY-033](/kb/rules/e-stk-entry-1/#e-stk-entry-033))
- Manufacture, Repack and Disassemble must have at least one line with a source warehouse, unless continuous consumption is enabled. ([E-STK-ENTRY-021](/kb/rules/e-stk-entry-1/#e-stk-entry-021))
- A return flagged entry against a work order needs a Completed or Closed order, or an explicitly linked draft job card. ([E-STK-ENTRY-056](/kb/rules/e-stk-entry-1/#e-stk-entry-056))
- For an order tracking semi-finished goods, a non-return manufacturing transfer requires a job card that is not subcontracted. ([E-STK-ENTRY-057](/kb/rules/e-stk-entry-1/#e-stk-entry-057))
- A job card entry other than Manufacture requires a card line link on every source line unless excess transfer is enabled. ([E-STK-ENTRY-032](/kb/rules/e-stk-entry-1/#e-stk-entry-032))
- A card's finished item must equal the finished lines' item on Manufacture and Repack. ([E-STK-ENTRY-031](/kb/rules/e-stk-entry-1/#e-stk-entry-031))
- Setting: continuous consumption, excess transfer on job cards.

#### STK-R-009 Subcontract order state
When a subcontracting order (outward, else inward) is linked, validation and cancellation must be refused while it is Closed or On Hold. ([E-STK-ENTRY-128](/kb/rules/e-stk-entry-2/#e-stk-entry-128)) A legacy purchase order may be used for a supplier dispatch only when it is flagged as the old subcontracting flow. ([E-STK-ENTRY-127](/kb/rules/e-stk-entry-2/#e-stk-entry-127))

### 4.3 Transfers, transit and requests

#### STK-R-010 Transit dispatch
With "add to transit" set, every populated header and line destination must be a Transit warehouse of the company. ([E-STK-ENTRY-051](/kb/rules/e-stk-entry-1/#e-stk-entry-051)) Ending transit is a separate receipt that names the dispatch.
- Refusals on the receipt: a line naming a dispatch line must carry the same item ([E-STK-ENTRY-050](/kb/rules/e-stk-entry-1/#e-stk-entry-050)); its source must be the dispatch line's destination ([E-STK-ENTRY-050](/kb/rules/e-stk-entry-1/#e-stk-entry-050)); its posting instant must not precede the dispatch ([E-STK-ENTRY-075](/kb/rules/e-stk-entry-1/#e-stk-entry-075)); the sum of stock quantities of all submitted receipts for a dispatch line must not exceed the dispatched stock quantity (compared unrounded). ([E-STK-ENTRY-222](/kb/rules/e-stk-entry-2/#e-stk-entry-222))
- Effects on submit and cancel: each dispatch line's transferred quantity and each dispatch's percentage transferred are recomputed: 100 x sum of min(|transferred|, |requested|) / sum of |requested|, rounded to 6 decimals, values of at least 99.999999 snapped to 100, zero when the denominator is zero. ([E-STK-ENTRY-223](/kb/rules/e-stk-entry-2/#e-stk-entry-223))

#### STK-R-011 Mapping the remaining transit quantity
The receipt draft must be built only from dispatch lines with a positive stock remainder after rounding. The entered remainder is round(entered quantity - transferred stock / factor) at entered precision, used only when multiplying back and rounding at stock precision reproduces the stock remainder; otherwise the unrounded stock remainder / factor. ([E-STK-ENTRY-233](/kb/rules/e-stk-entry-2/#e-stk-entry-233)) Tracked serial numbers and batch quantities already received must be removed from the draft's tracking package. ([E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398)) The tracking package is copied per STK-R-047, and submission into the destination is checked against later movements per STK-R-048. ([E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398), [E-STK-ENTRY-399](/kb/rules/e-stk-entry-4/#e-stk-entry-399))

### 4.4 Production, repack and output classification

#### STK-R-012 Output classification
On Manufacture and Repack a line is an output when it is marked finished, has a secondary item type or has a valuation mode; outputs lose their source and inputs lose their target. Disassemble reverses these clearings, but only when some line has a BOM link. ([E-STK-ENTRY-048](/kb/rules/e-stk-entry-1/#e-stk-entry-048))
- Refusals: a production output without destination; a production input without source; a disassembly output item without source; a disassembly component without destination. ([E-STK-ENTRY-048](/kb/rules/e-stk-entry-1/#e-stk-entry-048))
- A Manufacture line with a target and no source must be finished or carry a secondary type; a valuation mode alone does not qualify. ([E-STK-ENTRY-129](/kb/rules/e-stk-entry-2/#e-stk-entry-129))
- A finished line carrying a BOM must name an active BOM that is submitted (the submission check is skipped in test mode), and its item (or original item) must appear among that BOM's components, secondary items, product or the item's variant template, compared without case. ([E-STK-ENTRY-126](/kb/rules/e-stk-entry-2/#e-stk-entry-126))

#### STK-R-013 Finished goods lines
Without a job card, Manufacture and Repack must have at least one finished line; each finished code must equal the work order's product when an order is linked; Manufacture allows only one distinct finished code. Repeated lines of one code are accepted. ([E-STK-ENTRY-131](/kb/rules/e-stk-entry-2/#e-stk-entry-131)) On Manufacture with a work order, header completion must also not exceed order quantity x (1 + allowance / 100), without extra rounding. A lookup that returns no order makes every finished line a mismatch. ([E-STK-ENTRY-132](/kb/rules/e-stk-entry-2/#e-stk-entry-132)) A Repack with more than one distinct finished code requires manual pricing on the last line of each code. ([E-STK-ENTRY-020](/kb/rules/e-stk-entry-1/#e-stk-entry-020))
- On Manufacture or Repack with a BOM, the sum (rounded) of finished target-only lines of the BOM item (or its variant) must not exceed the rounded completed quantity. ([E-STK-ENTRY-044](/kb/rules/e-stk-entry-1/#e-stk-entry-044))

#### STK-R-014 Process loss
Process loss and completion must agree.
- For Manufacture in BOM mode: shortfall = rounded completed quantity - rounded total of the first finished item (rounded at stock precision). A positive shortfall replaces process loss. Otherwise, with a non-zero loss retained, rounded completion must equal rounded finished total plus rounded loss, else refuse. The sum of the two rounded figures is not rounded again. ([E-STK-ENTRY-043](/kb/rules/e-stk-entry-1/#e-stk-entry-043))
- Pending loss from job cards: card loss less loss already booked by submitted Manufacture entries for the card, otherwise cumulative upstream operation loss less the order's loss; never below zero. ([E-STK-ENTRY-187](/kb/rules/e-stk-entry-2/#e-stk-entry-187)) On Manufacture and Repack, a positive pending loss replaces the entered loss (compared at loss precision) and the user is told. When percentage, quantity and upstream loss are all empty the BOM percentage applies. Loss = completion x percentage / 100; percentage = loss x 100 / completion (not rounded on the server). ([E-STK-ENTRY-185](/kb/rules/e-stk-entry-2/#e-stk-entry-185))

#### STK-R-015 Default quantities from a work order
The default quantity offered must be, rounded at order quantity precision and not below zero: Disassemble: produced - disassembled; manufacturing transfer: target - transferred coverage; Manufacture: target, capped at transferred coverage when transfer is required and coverage is non-zero, minus produced and loss; other purposes: order quantity - produced. Target = order quantity, plus its process loss when the order completes on manufactured quantity. ([E-STK-ENTRY-238](/kb/rules/e-stk-entry-2/#e-stk-entry-238))

#### STK-R-016 Over-production limits
Four independent checks must apply, each with its own denominator.
1. Transferred coverage (Manufacture, with non-zero transferred coverage, on orders that transfer material, not tracking semi-finished goods, not transferring against job cards): allowance = transferred coverage + order quantity x over-production % / 100 - produced - loss; completion above it (both rounded) is refused. Submitting locks the production plan row, then the work order. ([E-STK-ENTRY-055](/kb/rules/e-stk-entry-1/#e-stk-entry-055))
2. Each operation: coverage = operation completed x (1 + % / 100) + operation loss + upstream loss; new completion + produced + loss must not exceed it (both rounded). Upstream loss is the sum over lower sequence numbers of each sequence's largest loss, each group after the first capped at the positive part of the previous group's minimum completion less the current row's completion; zero when tracking semi-finished goods. The first failing operation in table order stops the check. ([E-STK-ENTRY-073](/kb/rules/e-stk-entry-1/#e-stk-entry-073))
3. Prior entries: when other non-cancelled entries (drafts included) of the same purpose and order exist, the sum of their product quantities on lines without source is refused when it is non-zero and at least order quantity x (1 + % / 100). The current quantity is not added. ([E-STK-ENTRY-074](/kb/rules/e-stk-entry-1/#e-stk-entry-074)) (see Do not copy)
4. Job card capacity: see STK-R-017.
- Setting: over-production percentage for work orders (no declared default).

#### STK-R-017 Job card capacity
For Manufacture against an ordinary job card (not corrective, not subcontracted) the card must be submitted to submit the entry, and finished stock quantity plus loss must not exceed pending = planned - card pending - manufactured - booked loss. Post-submission edits are exempt. ([E-STK-ENTRY-186](/kb/rules/e-stk-entry-2/#e-stk-entry-186))

#### STK-R-018 Card and order progress effects
On submit and cancel of a job card entry:
- Non-Manufacture: card transferred quantity = sum of submitted manufacturing transfer completion (returns negative), and each card line's transferred quantity likewise from stock quantities. Refusals: a card total or line total below zero at 6 decimals; a line total above its requirement unless excess transfer is enabled (not rounded). For orders transferring against job cards (not tracking semi-finished goods, transfer not skipped), order transferred quantity = minimum over operations of (completed + loss + upstream loss) x order quantity / operation quantity, rounded, or zero if any is zero. ([E-STK-ENTRY-153](/kb/rules/e-stk-entry-2/#e-stk-entry-153))
- Manufacture: card line consumed quantities and card manufactured quantity (finished stock of submitted Manufacture entries, or subcontracting receipts for a subcontracted card) are recomputed; the operation and order figures are updated; corrective cards update the order's corrective cost only when that cost is included in finished value. ([E-STK-ENTRY-154](/kb/rules/e-stk-entry-2/#e-stk-entry-154))
- Refusal: the production plan check can refuse the produced quantity written for a semi-finished card. ([E-STK-ENTRY-154](/kb/rules/e-stk-entry-2/#e-stk-entry-154))

#### STK-R-019 Work order effects
On submit and cancel the work order must be refreshed: lock the production plan row; add (submit) or remove (cancel) additional required items; recompute quantities and status; for Manufacture with completion refresh planned quantity, and set actual dates for orders without operations (earliest to latest posting of submitted transfers and Manufacture entries; end only when Completed). A production plan order referencing both a plan item and a sub-assembly row, or neither, is refused. ([E-STK-ENTRY-155](/kb/rules/e-stk-entry-2/#e-stk-entry-155))
- Added requirements: only for a submitted manufacturing transfer with strict BOM component validation off and no corrective job card, lines whose item is not among the order requirements are appended as submitted additional requirements; reversal deletes those matching item and reference. ([E-STK-ENTRY-360](/kb/rules/e-stk-entry-3/#e-stk-entry-360))
- Quantities: loss from submitted Manufacture headers (locking the plan row; a lower loss with a plan is refused when the order quantity after loss exceeds the plan row's remaining allowance: row quantity before loss x (1 + allowance %) less other orders' commitments, rounded up to the unit, then at precision); production from finished stock of submitted ordinary Manufacture entries; transfers from header completion of submitted ordinary and additional transfers (corrective cards excluded), returns not negated. No quantity refresh happens under semi-finished goods tracking, and the transfer totals are skipped when the order has operations and transfers against job cards. ([E-STK-ENTRY-361](/kb/rules/e-stk-entry-4/#e-stk-entry-361))
- Each total must not exceed target + order quantity x applicable percentage / 100 (loss included only for production), both rounded at field precision. A non-zero transfer-extra percentage replaces over-production percentage for transfers and alone supplies the combined allowance. Production below disassembled quantity is refused. Plan, sales order and sub-assembly balances are then updated. ([E-STK-ENTRY-362](/kb/rules/e-stk-entry-4/#e-stk-entry-362))
- Status: Closed is retained. Otherwise Not Started; In Process on positive transferred coverage, on consumption or transfer activity, or on partial production with skipped transfer or on any non-pending operation; Completed when round(round(production) + round(loss)) reaches the rounded target. While Not Started on a reserving order with reserved or subcontracted quantity: Stock Partially Reserved if any requirement remains uncovered, else Stock Reserved. A requirement whose consumed quantity would exceed its reserved quantity is refused. ([E-STK-ENTRY-363](/kb/rules/e-stk-entry-4/#e-stk-entry-363)) Activity = converted non-return transfers that have a pick list or a material request - all returned transfer quantities, or any submitted consumption entry. ([E-STK-ENTRY-364](/kb/rules/e-stk-entry-4/#e-stk-entry-364))
- Disassemble adds completion to the order's disassembled quantity (subtracts on cancel, clamped at zero); a total above production is refused. ([E-STK-ENTRY-156](/kb/rules/e-stk-entry-2/#e-stk-entry-156))

### 4.5 Components of production

#### STK-R-020 Substitutions
For Manufacture, manufacturing transfer and consumption with a work order, a line whose original item differs from its item must be checked: except on a non-return manufacturing transfer, pairs already transferred on a submitted non-return transfer of the order are accepted without quantity test; remaining pairs need the order's substitution permission ([E-STK-ENTRY-062](/kb/rules/e-stk-entry-1/#e-stk-entry-062)) and a recorded alternative pair, forward or (only when two-way) reverse. ([E-STK-ENTRY-063](/kb/rules/e-stk-entry-1/#e-stk-entry-063))
- Offering substitutes: when the order asks for splitting, each requirement is split by the alternative pool; the original keeps its key, substitute rows take the substitute's code, name and units with factor 1 and keep the original code, quantity = share x original factor rounded at entered precision. ([E-STK-ENTRY-193](/kb/rules/e-stk-entry-2/#e-stk-entry-193))
- The pool is built from submitted non-return transfers (by actual and original item), and is reduced by submitted Manufacture, consumption and returned transfers of the exact same pair, without clamping. ([E-STK-ENTRY-243](/kb/rules/e-stk-entry-3/#e-stk-entry-243), [E-STK-ENTRY-244](/kb/rules/e-stk-entry-3/#e-stk-entry-244))
- A split uses non-negative available weights (else transferred weights); each share is round(request x weight / total) capped at the remaining demand; the last weighted material takes the remainder; only positive shares are kept. ([E-STK-ENTRY-245](/kb/rules/e-stk-entry-3/#e-stk-entry-245))

#### STK-R-021 Transfer ceilings for manufacturing transfers
- Pending requirement: a manufacturing transfer asks, per order requirement, desired = completion x required / order quantity; when it fits within (target requirement - transferred), or is positive under transferred-material backflush, or excess is permitted (transferred coverage + completion within target + extra allowance), take desired if positive else pending; otherwise take positive pending or zero; drop zero rows. Extra allowance uses the transfer-extra percentage when non-zero, else the over-production percentage. ([E-STK-ENTRY-207](/kb/rules/e-stk-entry-2/#e-stk-entry-207))
- Requirements are grouped by item and source warehouse, each requirement scaled by target / order quantity. ([E-STK-ENTRY-209](/kb/rules/e-stk-entry-2/#e-stk-entry-209))
- On a non-return manufacturing transfer against a work order, without a completed quantity (and not backflushing transferred material), the sum of source lines per item (by original or actual code) must not exceed pending = max(0, sum of target-scaled requirement (whole-unit ceiling) + original requirement x transfer-extra percentage / 100 - transferred), both rounded. ([E-STK-ENTRY-083](/kb/rules/e-stk-entry-1/#e-stk-entry-083))
- With strict BOM component validation on, a non-return Manufacture or manufacturing transfer with completion must carry exactly the BOM demand per item (stock quantity, rounded, exact equality; extra codes are not tested); skipped when backflush is by transferred material (except Manufacture with skipped transfer). Existing source lines are used for matching if any exist, else submitted consumption entries. ([E-STK-ENTRY-080](/kb/rules/e-stk-entry-1/#e-stk-entry-080), [E-STK-ENTRY-081](/kb/rules/e-stk-entry-1/#e-stk-entry-081))

#### STK-R-022 Material returns to store
A return on a manufacturing transfer must not return more than was returnable.
- Per actual item: balance = submitted transfers - consumption (Manufacture, consumption entries) - earlier returns, restricted to the card first when one is linked, then checked for the whole order; compared at 6 decimals. Substitutes and originals have separate balances; a balance may be negative; drafts do not count. ([E-STK-ENTRY-058](/kb/rules/e-stk-entry-1/#e-stk-entry-058), [E-STK-ENTRY-443](/kb/rules/e-stk-entry-4/#e-stk-entry-443))
- With a job card: return completion must not exceed the card's transferred quantity (6 decimals) ([E-STK-ENTRY-059](/kb/rules/e-stk-entry-1/#e-stk-entry-059)), nor the largest coverage over returned components: card transferred x returned stock quantity / line transferred quantity. ([E-STK-ENTRY-060](/kb/rules/e-stk-entry-1/#e-stk-entry-060))

#### STK-R-023 Return from a subcontractor
A Material Transfer return against a subcontracting order must not return more of a raw item than the supplier's unconsumed balance (STK-R-040): running total per item (all warehouses, in line order) compared rounded; an item with no balance allows zero. ([E-STK-ENTRY-061](/kb/rules/e-stk-entry-1/#e-stk-entry-061))

### 4.6 Building consumption lines

These calculations fill a draft. The user or caller may then change lines, and the save-time checks above apply.

#### STK-R-024 Choice of consumption source
The draft builder must choose by backflush basis (BOM value of the BOM field, else the manufacturing setting): requirement-based consumption when continuous consumption is enabled and basis is BOM, transferred-material consumption when basis is "transferred" and transfer is not skipped, otherwise bill expansion. ([E-STK-ENTRY-175](/kb/rules/e-stk-entry-2/#e-stk-entry-175), [E-STK-ENTRY-275](/kb/rules/e-stk-entry-3/#e-stk-entry-275)) The first two apply to Manufacture or consumption against a work order, and a Manufacture that carries the cost of existing separate consumption entries adds no raw rows. ([E-STK-ENTRY-175](/kb/rules/e-stk-entry-2/#e-stk-entry-175)) Card production takes the card's basis the same way. ([E-STK-ENTRY-275](/kb/rules/e-stk-entry-3/#e-stk-entry-275))
- Requirement-based (continuous consumption): demand = completion x min(available / (outstanding, or 1 when zero), required / ordered), where available = transferred (or requirement) - consumed and outstanding = transferred production coverage (or order quantity) - produced - loss. Demand is not rounded. ([E-STK-ENTRY-199](/kb/rules/e-stk-entry-2/#e-stk-entry-199))
- Card requirement-based: quantity = min(required x min(1, request / (planned incl. pending, or 1 when zero)), max(0, required - consumed)); zero rows removed; unrounded. ([E-STK-ENTRY-276](/kb/rules/e-stk-entry-3/#e-stk-entry-276))
- Card transferred-based (transfer required, basis not BOM): the whole unconsumed remainder = transferred - consumed is taken whatever quantity is produced; a negative remainder (unrounded) is refused. Without a job card this path adds no material. ([E-STK-ENTRY-275](/kb/rules/e-stk-entry-3/#e-stk-entry-275))

#### STK-R-025 Proration of transferred material
For transferred-material backflush, pending production = transfer coverage - produced - loss. Outside returns, nothing is produced when pending rounds to zero or less or completion is zero. Each pool takes available x completion / material pending (rounded to 9 decimals before a whole-unit ceiling), or its whole balance when covered - completion is not positive; returns always take the whole balance. ([E-STK-ENTRY-201](/kb/rules/e-stk-entry-2/#e-stk-entry-201)) Material pending: ordinary orders use transferred coverage - consumption coverage, ready = min(that, overall pending); job card transfers use min(max(order quantity, transferred coverage), item coverage) - consumption coverage counted once per voucher. ([E-STK-ENTRY-202](/kb/rules/e-stk-entry-2/#e-stk-entry-202)) Equivalent output of a transferred material = transferred stock x order quantity / required stock (full order quantity when no requirement). ([E-STK-ENTRY-203](/kb/rules/e-stk-entry-2/#e-stk-entry-203))
- Balances: pools are keyed by item, warehouse and original item; forward transfers add, consumption and returns subtract (only the exact pool when the row names an original item and that pool exists, otherwise the exact pool first, then other pools of the same item and warehouse in order). ([E-STK-ENTRY-255](/kb/rules/e-stk-entry-3/#e-stk-entry-255), [E-STK-ENTRY-256](/kb/rules/e-stk-entry-3/#e-stk-entry-256)) Batches are deducted first (all but the last holder capped at its positive balance, the residue charged to the last), then serial numbers (which reduce quantity only when the row has no batches), then the remaining demand over positive stock. The last holder can go negative. ([E-STK-ENTRY-257](/kb/rules/e-stk-entry-3/#e-stk-entry-257))
- Restriction: with reservation enabled, transferred batches not reserved by others are preferred when they cover the demand, else all transferred batches. ([E-STK-ENTRY-204](/kb/rules/e-stk-entry-2/#e-stk-entry-204))
- Allocation: batches in name order, each up to remaining demand, with serials by creation order. ([E-STK-ENTRY-205](/kb/rules/e-stk-entry-2/#e-stk-entry-205)) A reserved-batch pool splits a line into one line per batch in supplied order and appends an unbatched remainder. ([E-STK-ENTRY-181](/kb/rules/e-stk-entry-2/#e-stk-entry-181)) The pool from submitted reservations of the order adds full child quantities without subtracting deliveries. ([E-STK-ENTRY-183](/kb/rules/e-stk-entry-2/#e-stk-entry-183))
- Card selections: serials up to the integer quantity in pool order, else batches up to demand rounded at tracking precision ([E-STK-ENTRY-277](/kb/rules/e-stk-entry-3/#e-stk-entry-277)); the pool is the signed bundle quantity of submitted card transfers, manufacture and consumption ([E-STK-ENTRY-279](/kb/rules/e-stk-entry-3/#e-stk-entry-279)); an outward bundle is saved and a shortfall against the quantity is refused. ([E-STK-ENTRY-278](/kb/rules/e-stk-entry-3/#e-stk-entry-278))

#### STK-R-026 Operation output used as input
When a material is the finished output of an earlier operation of the order and is tracked, it must be picked only from what that operation produced into the warehouse minus what any submitted line of the order issued from it (bundle data only). ([E-STK-ENTRY-259](/kb/rules/e-stk-entry-3/#e-stk-entry-259)) A card production with skipped transfer uses this pool. ([E-STK-ENTRY-276](/kb/rules/e-stk-entry-3/#e-stk-entry-276), [E-STK-ENTRY-260](/kb/rules/e-stk-entry-3/#e-stk-entry-260)) A short pool stops the operation with an insufficient stock error instead of a partial pick; an empty pool leaves the line unchanged without a message. ([E-STK-ENTRY-259](/kb/rules/e-stk-entry-3/#e-stk-entry-259), [E-STK-ENTRY-260](/kb/rules/e-stk-entry-3/#e-stk-entry-260), [E-STK-ENTRY-278](/kb/rules/e-stk-entry-3/#e-stk-entry-278))

#### STK-R-027 Secondary outputs
- Estimated: from the BOM's non-exploded secondary rows for the quantity, or from child bills when the nested setting is on and the order is multi-level; each net quantity = quantity - process loss quantity, rounded at entered precision; non-positive dropped. ([E-STK-ENTRY-194](/kb/rules/e-stk-entry-2/#e-stk-entry-194)) The nested route walks linked child bills level by level (child quantity = required x child bill quantity / exploded good quantity) and does not query the root bill's own secondary rows. ([E-STK-ENTRY-452](/kb/rules/e-stk-entry-4/#e-stk-entry-452))
- Recorded on job cards: with recorded stock, pending = completion for a specific card, else minimum operation completion - order production + pending loss, nothing when not positive; share = (recorded - used) x min(completion, pending) / pending; whole units taken up. ([E-STK-ENTRY-196](/kb/rules/e-stk-entry-2/#e-stk-entry-196), [E-STK-ENTRY-197](/kb/rules/e-stk-entry-2/#e-stk-entry-197)) Used quantity is the sum of entered quantities of submitted Repack and Manufacture entries of the order (of the card only, when one is given) by secondary identity. ([E-STK-ENTRY-198](/kb/rules/e-stk-entry-2/#e-stk-entry-198))

#### STK-R-028 Generated card production entry
From a submitted job card, completion = round(planned - pending) - manufactured - consumed loss (the last difference not clamped), loss = max(0, card loss - consumed loss). ([E-STK-ENTRY-358](/kb/rules/e-stk-entry-3/#e-stk-entry-358))
- The finished line is added after materials: quantity = completion - loss, no source, target the card's finished goods warehouse; a non-positive quantity adds none. ([E-STK-ENTRY-280](/kb/rules/e-stk-entry-3/#e-stk-entry-280))
- Operating cost is recalculated, card secondary rows appended, secondary rows without destination take the card target, and the entry is submitted only when automatic submission is requested. ([E-STK-ENTRY-359](/kb/rules/e-stk-entry-3/#e-stk-entry-359))
- Refusals: no write right on the card, no create right on stock entries, unsubmitted card. ([E-STK-ENTRY-358](/kb/rules/e-stk-entry-3/#e-stk-entry-358))

### 4.7 Disassembly

#### STK-R-029 Source and basis
A disassembly must use a chosen source Manufacture entry, else the order's submitted Manufacture entries (one result becomes the source; generation is refused if the user cannot read any one of those entries), else the BOM. ([E-STK-ENTRY-067](/kb/rules/e-stk-entry-1/#e-stk-entry-067), [E-STK-ENTRY-169](/kb/rules/e-stk-entry-2/#e-stk-entry-169), [E-STK-ENTRY-171](/kb/rules/e-stk-entry-2/#e-stk-entry-171)) Source output = source completion - process loss, or the order's produced quantity without a source entry. ([E-STK-ENTRY-067](/kb/rules/e-stk-entry-1/#e-stk-entry-067))
- Refusals: the named source output is zero; order production is zero or less; requested quantity is zero or less on the order route. ([E-STK-ENTRY-170](/kb/rules/e-stk-entry-2/#e-stk-entry-170)) Against a source entry, completion must not exceed source completion - loss - submitted disassemblies of that source (result rounded at completion precision); the orders of source and disassembly must agree when both are set. ([E-STK-ENTRY-065](/kb/rules/e-stk-entry-1/#e-stk-entry-065)) Posting earlier than the source entry's instant is refused (equal allowed). ([E-STK-ENTRY-076](/kb/rules/e-stk-entry-1/#e-stk-entry-076), [E-STK-ENTRY-445](/kb/rules/e-stk-entry-4/#e-stk-entry-445))
- The source rows are those of the named entry, or all submitted Manufacture entries of the order grouped by item with stock-weighted average basic rate. ([E-STK-ENTRY-173](/kb/rules/e-stk-entry-2/#e-stk-entry-173))

#### STK-R-030 Cumulative entitlement
Quantities must be computed cumulatively so that partial recoveries add up.
- Share to date = (previous submitted disassembly completion + current) / source output. ([E-STK-ENTRY-068](/kb/rules/e-stk-entry-1/#e-stk-entry-068))
- Line quantity = entitlement to date - quantity already moved by submitted disassemblies (by source line, else item). Fractional units: round(max(source stock quantity x share - moved, 0)). Whole units: max(floor(round(units x share)) - round(moved / step), 0) x step, where the unit step is the stock quantity of one indivisible unit and an exact half of moved / step goes to the even number. ([E-STK-ENTRY-069](/kb/rules/e-stk-entry-1/#e-stk-entry-069))

#### STK-R-031 Disassembly content checks
- Finished lines (flagged finished) summed and rounded must equal completion within one stock precision unit; an entry with no finished line and a completion above one stock precision unit is refused. ([E-STK-ENTRY-066](/kb/rules/e-stk-entry-1/#e-stk-entry-066), [E-STK-ENTRY-444](/kb/rules/e-stk-entry-4/#e-stk-entry-444))
- Every non-finished source row with expected movement above tolerance must be present ([E-STK-ENTRY-070](/kb/rules/e-stk-entry-1/#e-stk-entry-070)); each non-finished line must match its source row quantity: round(expected / factor, entered precision) x factor, within one stock precision unit; an unknown item is refused. Each line is compared alone, not summed. ([E-STK-ENTRY-071](/kb/rules/e-stk-entry-1/#e-stk-entry-071))
- With no source basis but a BOM, each received item (non-finished lines with a target, summed per item) must be in the BOM (expanded as the multi-level choice says) with matching quantity (within one unit); missing components are not reported. ([E-STK-ENTRY-072](/kb/rules/e-stk-entry-1/#e-stk-entry-072))

#### STK-R-032 Disassembly tracking
On submission, serial numbers and batches must be assigned from the source entry's bundles (batches in order, reduced by earlier disassemblies of the same source, serials excluding used ones, up to the integer stock quantity) or, without a source, from material history. ([E-STK-ENTRY-023](/kb/rules/e-stk-entry-1/#e-stk-entry-023), [E-STK-ENTRY-024](/kb/rules/e-stk-entry-1/#e-stk-entry-024), [E-STK-ENTRY-027](/kb/rules/e-stk-entry-1/#e-stk-entry-027)) A new outward or inward tracking package is created and direct fields are disabled. ([E-STK-ENTRY-026](/kb/rules/e-stk-entry-1/#e-stk-entry-026)) History quantities come from submitted bundles grouped by item, warehouse and voucher. ([E-STK-ENTRY-357](/kb/rules/e-stk-entry-3/#e-stk-entry-357))

### 4.8 Pricing the lines

#### STK-R-033 Order of pricing
The system must compute in this order: basic rates, conversion of additional charges, charge distribution, line valuation, totals. By default outgoing rates are reset and a missing rate is an error. A caller may turn off either, but the switches affect basic pricing only: source lines still have amount and valuation rate recomputed. ([E-STK-ENTRY-086](/kb/rules/e-stk-entry-1/#e-stk-entry-086)) Within basic rates: price sources first, then order incoming lines by (not finished first, deducted outputs first, own-cost rows first, nesting depth), keeping ties. Manual and source lines are skipped in the second pass (manual amounts are stock quantity x manual rate, rounded). ([E-STK-ENTRY-087](/kb/rules/e-stk-entry-1/#e-stk-entry-087))

#### STK-R-034 Source line rate
For each line with a source, when resetting, the rate must be the outgoing valuation for the negative stock quantity at the posting instant; only non-negative results replace the old rate; zero is allowed for flagged or customer-supplied items. Amount = stock quantity x rate, rounded at amount precision. Only lines with a source and no target add to consumed cost. ([E-STK-ENTRY-095](/kb/rules/e-stk-entry-1/#e-stk-entry-095))
- Untracked items: moving average rate from the previous ledger entry, or the average of the queue layers that would be consumed (excess demand at the last layer's rate); zero is kept; a missing result falls back to STK-R-036. ([E-STK-ENTRY-097](/kb/rules/e-stk-entry-1/#e-stk-entry-097))
- Serial items priced serial by serial: each serial takes the incoming rate of its latest inward entry before the instant, counted only when that entry is in the line's warehouse; else the serial record's purchase rate (same company; skipped during reposting when configured); else the older ledger row listing it. The line rate is |sum| / line stock quantity, so an unfound serial lowers the average. ([E-STK-ENTRY-447](/kb/rules/e-stk-entry-4/#e-stk-entry-447))
- Batches: a batch valued on its own takes sum(value changes) / sum(quantity) of its entries in the warehouse before the instant (plus older ledger rows, seeded from a stock closing when posting after one); an empty batch takes the latest rate or zero. ([E-STK-ENTRY-448](/kb/rules/e-stk-entry-4/#e-stk-entry-448)) A batch not valued on its own (every batch is such when the item is Moving Average and batch-wise valuation is switched off) is priced from a pooled balance (for Moving Average with batch-wise valuation on, that batch's own summed quantity and value; otherwise the warehouse's latest ledger balance; value / quantity when both positive, then the remainder after individually valued batches, then the plain warehouse ratio, else zero). ([E-STK-ENTRY-449](/kb/rules/e-stk-entry-4/#e-stk-entry-449))

#### STK-R-035 Consumed cost when consumption is recorded separately
Any line with a source establishes a known consumed cost, even zero. Otherwise, with continuous consumption and "take cost from consumption entries" both on, submitted consumption entries of the order establish it. ([E-STK-ENTRY-094](/kb/rules/e-stk-entry-1/#e-stk-entry-094))
- Then for an automatic Manufacture rate: outgoing cost = sum of valuation rate x stock quantity over those entries; ordinary material lines are refused, and so is a second submitted Manufacture for the order. ([E-STK-ENTRY-106](/kb/rules/e-stk-entry-1/#e-stk-entry-106), [E-STK-ENTRY-107](/kb/rules/e-stk-entry-1/#e-stk-entry-107))
- When continuous consumption is on but separate costing does not apply and no cost or consumption exists, outgoing cost is estimated as sum(BOM input quantity x rate) for automatic plus manual finished quantity (stock items only). Otherwise the actual cost, including zero, is used. ([E-STK-ENTRY-108](/kb/rules/e-stk-entry-1/#e-stk-entry-108))

#### STK-R-036 Fallback incoming rate
An automatic incoming line with no rate, no derived cost and no zero permission takes, in order: the batch's ratio of value to quantity (direct batch), the batch bundle valuation, the latest non-negative ledger rate for item and warehouse at or before the instant ([E-STK-ENTRY-092](/kb/rules/e-stk-entry-1/#e-stk-entry-092)); then item valuation rate, standard rate, a buying item price divided by its unit factor. ([E-STK-ENTRY-093](/kb/rules/e-stk-entry-1/#e-stk-entry-093)) If still nothing and zero is disallowed, missing-rate errors are on and perpetual inventory is enabled, the save is refused; on a new (never saved) document this error is switched off for that lookup and the later ones in the same pass. ([E-STK-ENTRY-093](/kb/rules/e-stk-entry-1/#e-stk-entry-093), [E-STK-ENTRY-091](/kb/rules/e-stk-entry-1/#e-stk-entry-091)) A derived zero is kept. Basic amount = stock quantity x rate, rounded. ([E-STK-ENTRY-091](/kb/rules/e-stk-entry-1/#e-stk-entry-091))
- A target-only line that no rule reprices keeps any non-zero rate it has (typed or copied), with only the amount recomputed. ([E-STK-ENTRY-442](/kb/rules/e-stk-entry-4/#e-stk-entry-442))

#### STK-R-037 Output cost of Manufacture and Repack
The finished rate must be derived from the consumed cost after deducting other outputs.
1. Deducted value = basic amounts of own-cost secondary outputs and nested sub-assembly secondary rows, each once. ([E-STK-ENTRY-102](/kb/rules/e-stk-entry-1/#e-stk-entry-102)) Own-cost outputs are priced at the destination valuation on each recalculation. ([E-STK-ENTRY-090](/kb/rules/e-stk-entry-1/#e-stk-entry-090)) A nested row's amount is prorated to the yield of the sub-assembly within the entry. ([E-STK-ENTRY-105](/kb/rules/e-stk-entry-1/#e-stk-entry-105))
2. Typed secondary lines linked to a BOM row: rate = eligible cost x allocation % / 100 / pooled stock quantity of the rows sharing the link; eligible cost = nested component cost for sub-assemblies, else consumed basis minus deducted amounts; manual finished value is subtracted (floor zero) only when automatic finished quantity exists and the balance is positive. ([E-STK-ENTRY-090](/kb/rules/e-stk-entry-1/#e-stk-entry-090)) Nested basis = bill runs x exploded consumption rates - internal secondary costs, floor zero. ([E-STK-ENTRY-103](/kb/rules/e-stk-entry-1/#e-stk-entry-103)) Rate per component = consumed amount / max(consumed, required). ([E-STK-ENTRY-104](/kb/rules/e-stk-entry-1/#e-stk-entry-104))
3. Residual = consumed cost - deducted outputs - manual finished value, clamped at zero only during reposting. Rate = residual / automatic finished stock quantity (zero with no divisor). ([E-STK-ENTRY-100](/kb/rules/e-stk-entry-1/#e-stk-entry-100), [E-STK-ENTRY-108](/kb/rules/e-stk-entry-1/#e-stk-entry-108))
4. Eligible quantity excludes manual and zero-permitted lines; manual value counts only when positive. ([E-STK-ENTRY-098](/kb/rules/e-stk-entry-1/#e-stk-entry-098))
5. Finished percentage = 100 - sum of the allocation percentages of linked secondaries of this BOM. ([E-STK-ENTRY-099](/kb/rules/e-stk-entry-1/#e-stk-entry-099)) Finished rate = residual rate x finished percentage / 100. ([E-STK-ENTRY-089](/kb/rules/e-stk-entry-1/#e-stk-entry-089))
- Manufacture derives the finished rate when consumption is known or manual value is positive; Repack when any source exists. When a BOM is present the percentage is also applied to a finished target line of other purposes, scaling the existing rate. ([E-STK-ENTRY-089](/kb/rules/e-stk-entry-1/#e-stk-entry-089))

#### STK-R-038 Zero-rate lines
Customer-related inward flows: on inward-linked delivery, return and Manufacture, an output line whose valuation rate is zero is flagged to allow zero valuation; on Receive from Customer every valuation rate is set to zero and a separate customer cost = basic rate + additional cost / stock quantity, rounded at basic rate precision, is stored, without recomputing the amount. ([E-STK-ENTRY-375](/kb/rules/e-stk-entry-4/#e-stk-entry-375))

#### STK-R-039 Line valuation and totals
Charge allocation then valuation:
- Amount = basic amount + allocated charge + landed cost, rounded at amount precision. Valuation rate = basic rate + (charge + landed cost) / stock quantity (not rounded). ([E-STK-ENTRY-113](/kb/rules/e-stk-entry-1/#e-stk-entry-113))
- Incoming total = sum of amounts of lines with a target; outgoing total = lines with a source (transfers count in both); difference = incoming - outgoing. The document total is blank for Manufacture and Repack. ([E-STK-ENTRY-114](/kb/rules/e-stk-entry-1/#e-stk-entry-114))
- A landed cost voucher revalues only lines without a source. ([E-STK-ENTRY-113](/kb/rules/e-stk-entry-1/#e-stk-entry-113))

#### STK-R-040 Supplier balance
The unconsumed balance with a subcontractor must be: submitted supplier dispatches minus component returns, per material, finished product and order, with batch and serial detail, in posting order ([E-STK-ENTRY-409](/kb/rules/e-stk-entry-4/#e-stk-entry-409), [E-STK-ENTRY-410](/kb/rules/e-stk-entry-4/#e-stk-entry-410)); less consumption from submitted subcontracting receipts (or legacy purchase receipts and stock-updating invoices) ([E-STK-ENTRY-411](/kb/rules/e-stk-entry-4/#e-stk-entry-411)), deducted first from the matching product's group (serials and batches matched), then from other groups. Utilised = max(0, sent - remaining); quantities rounded at stock precision. ([E-STK-ENTRY-412](/kb/rules/e-stk-entry-4/#e-stk-entry-412))

### 4.9 Additional and operating charges

#### STK-R-041 Charges
Each additional charge: amount rounded at its precision, times exchange rate (1 for company currency; otherwise the rate already entered or, if none, the rate for the posting date), rounded again in company currency. A missing rate is refused. ([E-STK-ENTRY-109](/kb/rules/e-stk-entry-1/#e-stk-entry-109)) Without any target line with an item the charge table is cleared; the header total is the sum of converted charges even when none is allocated. ([E-STK-ENTRY-110](/kb/rules/e-stk-entry-1/#e-stk-entry-110))
- Allocation: across finished lines for Manufacture and Repack, else all target lines; weight by basic amount, or by stock quantity when the basic amount total is zero. ([E-STK-ENTRY-111](/kb/rules/e-stk-entry-1/#e-stk-entry-111))
- Shares: per expense account, cumulative-rounding difference in line order for both the account and company amounts; zero total weight allocates nothing. ([E-STK-ENTRY-112](/kb/rules/e-stk-entry-1/#e-stk-entry-112)) Each line's additional cost accumulates rounded shares. ([E-STK-ENTRY-110](/kb/rules/e-stk-entry-1/#e-stk-entry-110))
- A non-zero charge (including negative) on a perpetual company needs an expense account. ([E-STK-ENTRY-064](/kb/rules/e-stk-entry-1/#e-stk-entry-064))

#### STK-R-042 Operating cost added to finished goods
For an order's manufacture the system must add, in this order:
1. A material-type charge: BOM rows of items (nonstock included), prorated: sum of amounts x completion / BOM quantity, to the company operating cost account. The BOM is the work order's (exploded rows for a multi-level order without a job card; with a card only its operation's direct rows); phantom rows are skipped. ([E-STK-ENTRY-178](/kb/rules/e-stk-entry-2/#e-stk-entry-178))
2. When remaining operating cost is non-zero: component allocation if workstation component rates exist (split of the operation's remaining cost by component rate with cumulative rounding; operations without rates then charged individually) ([E-STK-ENTRY-406](/kb/rules/e-stk-entry-4/#e-stk-entry-406), [E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179)); otherwise per-operation charges, or remaining unit cost x completion. ([E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179), [E-STK-ENTRY-405](/kb/rules/e-stk-entry-4/#e-stk-entry-405))
   - Remaining cost = sum over completed operations of actual cost - already booked, plus planned cost / order quantity for uncompleted ones, with the BOM unit operating cost as fallback when the total is zero. ([E-STK-ENTRY-241](/kb/rules/e-stk-entry-3/#e-stk-entry-241), [E-STK-ENTRY-239](/kb/rules/e-stk-entry-2/#e-stk-entry-239))
   - Completed operation charge = remaining cost / remaining quantity x capped quantity, where remaining quantity = completed - largest already booked component quantity; a completed operation's card process loss is subtracted from the gross quantity. ([E-STK-ENTRY-405](/kb/rules/e-stk-entry-4/#e-stk-entry-405))
3. Nested unit cost = (operating cost + sum of child unit cost x stock quantity) / BOM quantity (with nested costing) ([E-STK-ENTRY-240](/kb/rules/e-stk-entry-2/#e-stk-entry-240)), appended as a rounded charge for the finished-based branch (no job card, multi-level order; the own operation cost of BOMs marked with operations is left out); additional order operating cost = order additional cost / order quantity x completion, unless the card makes another product. ([E-STK-ENTRY-407](/kb/rules/e-stk-entry-4/#e-stk-entry-407))
4. Corrective cost, when enabled and not an intermediate output: (order corrective cost - already charged corrective amounts) x completion / (minimum operation completion of non-corrective cards - order production). No zero guard. ([E-STK-ENTRY-408](/kb/rules/e-stk-entry-4/#e-stk-entry-408), [E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179))

### 4.10 Tracking, inspection and samples

#### STK-R-043 Tracking package on lines
- At validation, tracked items with a source in package mode whose package total differs (exactly) from the stock quantity are re-picked outward for the stock quantity, on non-drafts and regardless of the automatic-creation setting. ([E-STK-ENTRY-116](/kb/rules/e-stk-entry-1/#e-stk-entry-116))
- A tracked outward line without a package gets one only when automatic creation is on; reserved selections are used; a shortfall is refused (compared at package precision). ([E-STK-ENTRY-117](/kb/rules/e-stk-entry-1/#e-stk-entry-117)) Legacy serial or batch fields are turned into a package (outward with a source, else inward), after checking they agree with any existing package (serial count and membership, or batch list). ([E-STK-ENTRY-353](/kb/rules/e-stk-entry-3/#e-stk-entry-353), [E-STK-ENTRY-354](/kb/rules/e-stk-entry-3/#e-stk-entry-354))
- Package checks: company equal to the voucher's and, for existing outward packages, warehouse equal to the row source ([E-STK-ENTRY-042](/kb/rules/e-stk-entry-1/#e-stk-entry-042)); a package already on a submitted ledger row is refused ([E-STK-ENTRY-338](/kb/rules/e-stk-entry-3/#e-stk-entry-338)); reassigning a package of another draft voucher is refused, and after sync the absolute package total must be within 0.01 of the stock quantity ([E-STK-ENTRY-345](/kb/rules/e-stk-entry-3/#e-stk-entry-345)); a submitted source line needs an outward package (cancellation looks up the uncancelled outward one) ([E-STK-ENTRY-137](/kb/rules/e-stk-entry-2/#e-stk-entry-137)).
- Direct batch and serial checks: a serial in stock under another batch, a disabled batch, or a batch expired before the posting date is refused; transfer and issue skip only the expiry check. ([E-STK-ENTRY-341](/kb/rules/e-stk-entry-3/#e-stk-entry-341)) For direct batches on manufacturing transfer, Manufacture, Repack and supplier dispatch, disabled or expired (strictly after expiry) batches are refused. ([E-STK-ENTRY-214](/kb/rules/e-stk-entry-2/#e-stk-entry-214))
- Cancellation clears direct batch and package links on rows and marks the packages cancelled; batch records are not deleted by this step. ([E-STK-ENTRY-356](/kb/rules/e-stk-entry-3/#e-stk-entry-356))
- After posting, batch running balances from the posting instant onward and final balances must not be negative. ([E-STK-ENTRY-346](/kb/rules/e-stk-entry-3/#e-stk-entry-346))

#### STK-R-044 Finished serials and batches from the order
With "serials and batches from work order" on and an order not tracking semi-finished goods, a finished line must use serials or batches belonging to the order; a foreign or missing choice is replaced, and the replacement of an earlier choice is reported. ([E-STK-ENTRY-018](/kb/rules/e-stk-entry-1/#e-stk-entry-018))

#### STK-R-045 Raw-material to finished-good mapping
For Manufacture and Repack the system must be able to record which finished serial or batch each raw serial or batch went into.
- Targets are finished lines' package entries (serials if any, else batches), with summed quantities. ([E-STK-ENTRY-262](/kb/rules/e-stk-entry-3/#e-stk-entry-262))
- A mapping value is matched to one finished target; unknown or ambiguous values are refused; empty clears. ([E-STK-ENTRY-265](/kb/rules/e-stk-entry-3/#e-stk-entry-265)) All entries are checked before writing; on submitted entries only blank links may be filled, once. ([E-STK-ENTRY-266](/kb/rules/e-stk-entry-3/#e-stk-entry-266))
- After posting, existing draft links must point at current outputs ([E-STK-ENTRY-267](/kb/rules/e-stk-entry-3/#e-stk-entry-267)); then, when automatic mapping is on, blanks are filled by quota: share = raw row count x target quantity / total, rounded to 6 decimals and floored to whole rows, extra units to the largest remainders (earlier target wins ties) ([E-STK-ENTRY-268](/kb/rules/e-stk-entry-3/#e-stk-entry-268)); rows are assigned in order to the first target below quota, skipping batch-only rows when several targets exist. ([E-STK-ENTRY-269](/kb/rules/e-stk-entry-3/#e-stk-entry-269))
- The manual dialog preselects a serial target before a batch ([E-STK-ENTRY-312](/kb/rules/e-stk-entry-3/#e-stk-entry-312)); its auto button gives all rows the single target, else equal contiguous blocks only where a serialized item's row count divides evenly. ([E-STK-ENTRY-313](/kb/rules/e-stk-entry-3/#e-stk-entry-313))

#### STK-R-046 Quality inspection on movement lines
When the entry requires inspection, the lines needing one are: finished lines on Manufacture; target lines on Material Receipt, Repack, Receive from Customer and Subcontracting Return; source lines whose target differs on Material Issue, Material Transfer, manufacturing transfer, supplier dispatch, Subcontracting Delivery and Disassemble. Secondary and valuation lines are exempt on Manufacture, Repack and Disassemble. ([E-STK-ENTRY-216](/kb/rules/e-stk-entry-2/#e-stk-entry-216))
- A referenced inspection must name this entry and the line's item. ([E-STK-ENTRY-215](/kb/rules/e-stk-entry-2/#e-stk-entry-215)) A missing one warns on draft and refuses at submit. ([E-STK-ENTRY-216](/kb/rules/e-stk-entry-2/#e-stk-entry-216)) At submit an unsubmitted inspection and a non-accepted one each refuse when their setting is Stop (default), otherwise warn. ([E-STK-ENTRY-217](/kb/rules/e-stk-entry-2/#e-stk-entry-217))
- Effect: submission writes the entry as the inspection's reference; cancellation blanks it. ([E-STK-ENTRY-224](/kb/rules/e-stk-entry-2/#e-stk-entry-224))

#### STK-R-047 Copying a tracking package for onward movement
The copy (draft, or submitted outside outward requests) takes the new company, warehouse and direction (default inward), excludes serials already received, subtracts batch quantities already used, renumbers, signs quantities by direction and refreshes rates. ([E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398))

#### STK-R-048 Later movements block a back-dated package
Submitting such a package (outside cancellation, landed cost and adjustments) must be refused when another submitted package moves the same serials, or (batch items) a later stock reconciliation in the warehouse uses the batches, after the package instant; later reconciliation ledger packages for the item and warehouse also block. ([E-STK-ENTRY-399](/kb/rules/e-stk-entry-4/#e-stk-entry-399))

#### STK-R-049 Sample retention
A sample quantity check must refuse an integer received quantity below the integer sample request, then limit the request: capacity = item maximum - quantity already in the retention warehouse for the batch; if retained is at or above the maximum, warn and set zero; if the request exceeds capacity, set capacity. A batch already above the maximum yields a negative result. ([E-STK-ENTRY-250](/kb/rules/e-stk-entry-3/#e-stk-entry-250)) (see Do not copy) The retention transfer is a Material Transfer to the company's retention warehouse built from copied outward packages keeping up to the allowance. ([E-STK-ENTRY-230](/kb/rules/e-stk-entry-2/#e-stk-entry-230), [E-STK-ENTRY-231](/kb/rules/e-stk-entry-2/#e-stk-entry-231))

### 4.11 Submit, cancel and ledger effects

#### STK-R-050 Submit sequence
After checking additional-charge accounts, submission must run in this order: disassembly tracking; legacy tracking conversion; work order updates; return and reservation adjustments; release of the work order's own hold for material sent to a subcontractor; stock ledger; future batch check; finished serial mapping; new reservations; subcontract supplied items, order status and pick status; general ledger; reposting request; project cost, transferred quantities and inspections; material request transfer status (In Transit for a transit dispatch, then Completed for an end-of-transit receipt); inward order effects. ([E-STK-ENTRY-027](/kb/rules/e-stk-entry-1/#e-stk-entry-027))
- Architecture-neutral requirement: the whole sequence must be atomic; several checks run after writes and must roll everything back. ([E-STK-ENTRY-027](/kb/rules/e-stk-entry-1/#e-stk-entry-027))

#### STK-R-051 Cancel sequence
Cancellation must first confirm that reserved stock it created has not moved on, then: refuse while a linked asset repair is submitted ([E-STK-ENTRY-036](/kb/rules/e-stk-entry-1/#e-stk-entry-036)) (and release repair tracking ([E-STK-ENTRY-037](/kb/rules/e-stk-entry-1/#e-stk-entry-037))); check subcontract order closure; refresh supplied items, consumption, subcontract and pick status; cancel work-in-progress and finished reservations; for a Material Consumption for Manufacture entry with a work order, check the order status; update work order and disassembled quantity; cancel inward and subcontract reservations; reverse stock ledger then general ledger; request reposting; update project, transfers and inspections; restore reservations; delete automatically created batches and legacy linked drafts; reset the request transfer status (Not Started for a transit dispatch, then In Transit for its receipt); reverse inward order effects. Links from ledger, repost, tracking and inspection records do not block. ([E-STK-ENTRY-028](/kb/rules/e-stk-entry-1/#e-stk-entry-028))
- The legacy cleanup of draft receipts applies only to a purpose no longer accepted. ([E-STK-ENTRY-035](/kb/rules/e-stk-entry-1/#e-stk-entry-035)) (see Do not copy)

#### STK-R-052 Stock ledger movements
Each line yields a negative movement at its source and a positive movement at its target, in row order. ([E-STK-ENTRY-133](/kb/rules/e-stk-entry-2/#e-stk-entry-133)) Sources are posted first, rates are recomputed once if automatic picks happened, then targets are posted; cancellation posts the concatenated list reversed with negated quantities. ([E-STK-ENTRY-134](/kb/rules/e-stk-entry-2/#e-stk-entry-134), [E-STK-ENTRY-135](/kb/rules/e-stk-entry-2/#e-stk-entry-135))
- Source movement: zero incoming rate; a two-sided movement depends on its own line, otherwise on the last finished line of Manufacture or Repack (unless same item and warehouse). ([E-STK-ENTRY-136](/kb/rules/e-stk-entry-2/#e-stk-entry-136))
- Target movement: at the line valuation rate; two-sided and finished lines are marked for rate recalculation; transfer, supplier dispatch and manufacturing transfer with packages create an inward package at the destination. ([E-STK-ENTRY-139](/kb/rules/e-stk-entry-2/#e-stk-entry-139))
- A batch quantity becoming negative after this voucher must be refused (except landed cost reposting). ([E-STK-ENTRY-134](/kb/rules/e-stk-entry-2/#e-stk-entry-134))
- Ledger processing: check closing freezes and standard-cost boundary, mark closings outdated, write records, update item-warehouse balances and check future dimensions; non-stock items get a record but no balance. ([E-STK-ENTRY-140](/kb/rules/e-stk-entry-2/#e-stk-entry-140))

#### STK-R-053 Rate of the receiving leg
For a positive movement marked for recalculation the incoming rate must be |stock value change of the matching outgoing movement| + the line's additional cost, divided by the received quantity, even when zero. ([E-STK-ENTRY-419](/kb/rules/e-stk-entry-4/#e-stk-entry-419)) For Manufacture and Repack, the finished line with the largest amount (lowest index on ties, without zero-rate permission) absorbs rounding: rate = max(0, outgoing value consumed + additional and landed charges - other outputs) / quantity; any manual output disables this. ([E-STK-ENTRY-420](/kb/rules/e-stk-entry-4/#e-stk-entry-420))
- With tracking packages (items not on Standard Cost, whose processing takes precedence): an outgoing non-return movement takes outgoing package valuation; otherwise package rates are refreshed; warehouse value snaps to zero below 0.0000001; valuation rate = rounded value / rounded quantity when quantity is non-zero. ([E-STK-ENTRY-421](/kb/rules/e-stk-entry-4/#e-stk-entry-421))
- During replay a negative movement has its outgoing rate recomputed and Repack and finished receipts are repriced; changed outgoing values are written back to the line and the entry is repriced. ([E-STK-ENTRY-418](/kb/rules/e-stk-entry-4/#e-stk-entry-418))

#### STK-R-054 Stock accounting
Under perpetual inventory (or provisional or fixed asset conditions) submission must post general ledger lines from the voucher's stock ledger records. ([E-STK-ENTRY-141](/kb/rules/e-stk-entry-2/#e-stk-entry-141)) Every line needs a difference (expense) account under perpetual inventory; it must not be a Stock-type account, and on opening entries must not be Profit and Loss ([E-STK-ENTRY-045](/kb/rules/e-stk-entry-1/#e-stk-entry-045)); a cost of goods sold account only warns except on issue, delivery and return ([E-STK-ENTRY-046](/kb/rules/e-stk-entry-1/#e-stk-entry-046)). A Profit and Loss account also needs a cost center; a Stock Entry is not required to use one. ([E-STK-ENTRY-450](/kb/rules/e-stk-entry-4/#e-stk-entry-450))

| Posting | Debit | Credit | Amount and notes | Rules |
|---|---|---|---|---|
| Stock movement | inventory account (increase) | line difference account | stock value change rounded at debit precision; negative changes swap sides | ([E-STK-ENTRY-142](/kb/rules/e-stk-entry-2/#e-stk-entry-142)) |
| Additional stock expense (setting) | expenses added to stock | its contra | net signed value per non-opening stock line, zero skipped | ([E-STK-ENTRY-143](/kb/rules/e-stk-entry-2/#e-stk-entry-143)) |
| Additional charge | line difference account | charge account | rounded share, account and company currency; offset on the line account is a debit for Standard Cost, a negative credit otherwise | ([E-STK-ENTRY-144](/kb/rules/e-stk-entry-2/#e-stk-entry-144)) |
| Landed cost (lines without source) | line difference account (negative credit) | charge expense account | share = charge x line basis / total basis, unrounded (the applicable charges when the basis total is not above zero), against the target inventory account | ([E-STK-ENTRY-149](/kb/rules/e-stk-entry-2/#e-stk-entry-149)) |
| Standard Cost variance on finished lines | manufacturing variance | line difference account | amount - booked incoming value, rounded; signed | ([E-STK-ENTRY-145](/kb/rules/e-stk-entry-2/#e-stk-entry-145), [E-STK-ENTRY-147](/kb/rules/e-stk-entry-2/#e-stk-entry-147)) |
| Standard Cost variance on Material Receipt lines (target only; not finished, secondary or valuation) | purchase price variance | line difference account | same | ([E-STK-ENTRY-146](/kb/rules/e-stk-entry-2/#e-stk-entry-146), [E-STK-ENTRY-147](/kb/rules/e-stk-entry-2/#e-stk-entry-147)) |

- Inventory account: by item (when item-wise accounts are on), else by warehouse: its own, nearest ancestor of the company, company default, the only Stock account. ([E-STK-ENTRY-142](/kb/rules/e-stk-entry-2/#e-stk-entry-142), [E-STK-ENTRY-451](/kb/rules/e-stk-entry-4/#e-stk-entry-451)) Missing mapping refuses. ([E-STK-ENTRY-142](/kb/rules/e-stk-entry-2/#e-stk-entry-142))
- The stock expense account pair is taken from the item, else the group, else the brand (chosen on the expense account); either field still missing then comes from the company. ([E-STK-ENTRY-402](/kb/rules/e-stk-entry-4/#e-stk-entry-402)) Variance accounts resolve item, group, brand, company; unresolved refuses. ([E-STK-ENTRY-145](/kb/rules/e-stk-entry-2/#e-stk-entry-145), [E-STK-ENTRY-146](/kb/rules/e-stk-entry-2/#e-stk-entry-146))
- The final map is split by cost center allocation (rounding the running total; budget checked except during reposting), merged, zero lines dropped and negative sides moved across. ([E-STK-ENTRY-150](/kb/rules/e-stk-entry-2/#e-stk-entry-150))
- Cancellation: mutable ledgers mark originals cancelled; immutable ledgers keep them and book inverses on the cancellation date; debit and credit are swapped in every currency; period, freeze and closing restrictions apply. ([E-STK-ENTRY-148](/kb/rules/e-stk-entry-2/#e-stk-entry-148))

#### STK-R-055 Ledger date controls
The system must refuse: a posting date on or before the latest stock closing that precedes a submitted period closing voucher ([E-STK-ENTRY-413](/kb/rules/e-stk-entry-4/#e-stk-entry-413)); for Standard Cost items, a date before the latest cost boundary, or an equal-instant cancellation of an entry created before it ([E-STK-ENTRY-415](/kb/rules/e-stk-entry-4/#e-stk-entry-415)); a date on or before the fixed stock freeze, or whose age in days is at or above the rolling freeze age, unless the user holds the stock authorisation role ([E-STK-ENTRY-417](/kb/rules/e-stk-entry-4/#e-stk-entry-417)). A movement on or before a queued, running or completed closing marks completed closings outdated. ([E-STK-ENTRY-414](/kb/rules/e-stk-entry-4/#e-stk-entry-414))
- A cancellation must first cancel a queued repost request; while one is in progress it is refused; a missing directional rate is recovered as |value change| / |quantity|. ([E-STK-ENTRY-416](/kb/rules/e-stk-entry-4/#e-stk-entry-416))

#### STK-R-056 Reposting request
After submit or cancel a revaluation must be requested when forced (cancellation with ledger history), when later movements exist, or when the voucher took stock twice from a queue that was not empty. ([E-STK-ENTRY-347](/kb/rules/e-stk-entry-3/#e-stk-entry-347)) Per item and warehouse when item-based reposting is on (Standard Cost pairs only with a later qualifying reconciliation) ([E-STK-ENTRY-400](/kb/rules/e-stk-entry-4/#e-stk-entry-400)), otherwise per voucher; a forced submitted entry with no item job gets an accounting-only request. ([E-STK-ENTRY-401](/kb/rules/e-stk-entry-4/#e-stk-entry-401))

#### STK-R-057 Project cost
Each referenced project's material cost, margin and percentage must be refreshed under a lock: value consumed by stock entries (excluding Material Receipt), deliveries and invoices plus additional and landed costs; margin = billed - costing - purchases - material; percentage = margin / billed x 100, zero without billing. ([E-STK-ENTRY-348](/kb/rules/e-stk-entry-3/#e-stk-entry-348))

#### STK-R-058 Concurrency before posting
Before submit or cancel callbacks the system must lock the existing item-warehouse balance rows for every item and warehouse on the document, in a fixed order (name). Missing balance rows are not created. ([E-STK-ENTRY-351](/kb/rules/e-stk-entry-3/#e-stk-entry-351)) Wait timeout (MariaDB only): configured value, else 600.

#### STK-R-059 Pick list and request progress
A linked pick line's transferred quantity = sum of stock quantities of submitted entry lines referencing it; bundle delivery, list status and picked work order quantity follow. ([E-STK-ENTRY-006](/kb/rules/e-stk-entry-1/#e-stk-entry-006), [E-STK-ENTRY-228](/kb/rules/e-stk-entry-2/#e-stk-entry-228)) On non-return lines, picked transfers must match item (except recorded substitutions) and source, and the cumulative stock quantity must not exceed picked quantity (plus the transfer-extra percentage with a work order). ([E-STK-ENTRY-213](/kb/rules/e-stk-entry-2/#e-stk-entry-213))
- A transfer line naming a material request line must carry that line's item. ([E-STK-ENTRY-212](/kb/rules/e-stk-entry-2/#e-stk-entry-212)) For Material Issue, Transfer and Customer Provided requests, completed quantity = sum of submitted entry stock quantities; for Manufacture, submitted order quantities (produced quantity for closed short orders); above requested x (1 + allowance %) is refused. ([E-STK-ENTRY-350](/kb/rules/e-stk-entry-3/#e-stk-entry-350)) The request's transfer status is Completed only when completed movement covers requested movement exactly (unrounded), else In Transit. ([E-STK-ENTRY-225](/kb/rules/e-stk-entry-2/#e-stk-entry-225))

### 4.12 Supplier dispatch and component returns (outward subcontracting)

#### STK-R-060 Dispatch limits
With a supply order linked on Send to Subcontractor, the basis setting decides the check.
- BOM basis (default): net sent = submitted dispatches + running current quantity - submitted returns (subcontracting order only) must not exceed required x (1 + over-transfer allowance %), per effective item (original or actual), rounded at the configured precision (else 3). A zero requirement is refused (after one permitted-alternative retry). ([E-STK-ENTRY-122](/kb/rules/e-stk-entry-2/#e-stk-entry-122), [E-STK-ENTRY-123](/kb/rules/e-stk-entry-2/#e-stk-entry-123))
- Transferred basis: each line must name a finished item of the order; there is no quantity ceiling. ([E-STK-ENTRY-125](/kb/rules/e-stk-entry-2/#e-stk-entry-125))
- Draft building: pending = required - net supplied by material (and finished item except BOM basis on a subcontracting order); each line takes its explicit quantity when it has one, otherwise the smaller of its own and the pooled remainder, rounded. ([E-STK-ENTRY-253](/kb/rules/e-stk-entry-3/#e-stk-entry-253))

#### STK-R-061 Order supply balances
On submit and cancel of a dispatch or return, each order supply line must be rewritten: supplied, returned (from return entries) and net totals from all submitted entries (no purpose filter, unrounded, net may be negative); then the item-warehouse reserved-for-subcontracting quantity = sum over open orders (not Closed, received below 100%) of max(0, required - net supplied). ([E-STK-ENTRY-221](/kb/rules/e-stk-entry-2/#e-stk-entry-221), [E-STK-ENTRY-453](/kb/rules/e-stk-entry-4/#e-stk-entry-453)) The order status is recomputed: Draft becomes Open; receipts at least 100% Completed; partial Partially Received; with none, no supply Open, a shortage Partial Material Transferred, else Material Transferred; Cancelled. A Closed order whose purchase order is Closed or On Hold refuses. ([E-STK-ENTRY-227](/kb/rules/e-stk-entry-2/#e-stk-entry-227))

#### STK-R-062 Cancelling a consumed dispatch
Cancellation must be refused when reservations originating from the entry have positive consumption ([E-STK-ENTRY-218](/kb/rules/e-stk-entry-2/#e-stk-entry-218)) or, for a return or dispatch on a reserving order, transferred quantity ([E-STK-ENTRY-160](/kb/rules/e-stk-entry-2/#e-stk-entry-160)); then consumption per order supply line is recomputed (sent - left) and written ([E-STK-ENTRY-454](/kb/rules/e-stk-entry-4/#e-stk-entry-454)); then for each sent batch with a rounded positive shortage ([E-STK-ENTRY-219](/kb/rules/e-stk-entry-2/#e-stk-entry-219)), and for each item where receipt consumption exceeds net supplied ([E-STK-ENTRY-220](/kb/rules/e-stk-entry-2/#e-stk-entry-220)), refuse. On the legacy purchase order route the item comparison finds no consumption. ([E-STK-ENTRY-457](/kb/rules/e-stk-entry-4/#e-stk-entry-457)) (see Do not copy)

#### STK-R-063 Reservations at dispatch
For a reserving subcontracting order, dispatch and component return lines are grouped by supply line and target warehouse and reserved per warehouse ([E-STK-ENTRY-158](/kb/rules/e-stk-entry-2/#e-stk-entry-158)); a return reserves only min(returned, requirement not already held) (held includes consumed), floored at zero. ([E-STK-ENTRY-159](/kb/rules/e-stk-entry-2/#e-stk-entry-159)) Cancellation cancels the originating reservations not fully delivered. ([E-STK-ENTRY-161](/kb/rules/e-stk-entry-2/#e-stk-entry-161)) A supplier dispatch first releases the owning work order's hold for job cards linked to the order ([E-STK-ENTRY-163](/kb/rules/e-stk-entry-2/#e-stk-entry-163)): sent quantity is allocated to submitted work order reservations (serial and batch ones skipped) in creation order, transferred = max(0, min(remaining sent, reserved - consumed - delivered)). ([E-STK-ENTRY-369](/kb/rules/e-stk-entry-4/#e-stk-entry-369))

#### STK-R-064 Consumption of supplier and delivery reservations
A movement that uses reserved stock (supplier dispatch, inward delivery, component return) must charge it to matching reservations ([E-STK-ENTRY-394](/kb/rules/e-stk-entry-4/#e-stk-entry-394)): serial quantity 1, batch up to open quantity, else min(open, demand); open = reserved - delivered - transferred - consumed. ([E-STK-ENTRY-395](/kb/rules/e-stk-entry-4/#e-stk-entry-395)) Reversal replays earlier submissions and cancellations in time order (submissions first on ties), only on reservations created before the submission, and removes the reversing voucher's shares last. ([E-STK-ENTRY-397](/kb/rules/e-stk-entry-4/#e-stk-entry-397))

### 4.13 Production reservations

#### STK-R-065 Reserving production output and input
For a reserving work order, a manufacturing transfer reserves the moved items at the destination, grouped by item; Manufacture reserves the finished receipt for waiting demand (skipped unless a sales order, job card, sub-assembly plan item or inward order exists). Reservation happens after ledger posting; on cancellation it is released before the order update and ledger reversal. Returns reserve nothing. ([E-STK-ENTRY-157](/kb/rules/e-stk-entry-2/#e-stk-entry-157), [E-STK-ENTRY-365](/kb/rules/e-stk-entry-4/#e-stk-entry-365))
- Demand priority: production plan sub-assembly, inward order, intermediate job card, sales order; a card producing the order product gives none. Gap = need - reserved - delivered x factor, rounded; receipt lines fill it in order. ([E-STK-ENTRY-366](/kb/rules/e-stk-entry-4/#e-stk-entry-366)) Sub-assembly and inward demand use the dependent order requirement or the inward line; card demand = entered quantity - submitted reservations (in the entry unit). ([E-STK-ENTRY-367](/kb/rules/e-stk-entry-4/#e-stk-entry-367))
- Previews of an entry on a reserving order must simulate submitted status and roll back; a consumed quantity above reserved refuses. ([E-STK-ENTRY-162](/kb/rules/e-stk-entry-2/#e-stk-entry-162))

### 4.14 Inward subcontracting movements

The order and receipt records are specified in STK-R-400 onwards; these are the stock entry checks and effects.

#### STK-R-066 Receiving customer material
Each line of Receive from Customer must be customer-provided, unique per inward order material line, match its item, and, when unlinked, name the finished item; duplicates are refused. ([E-STK-ENTRY-370](/kb/rules/e-stk-entry-4/#e-stk-entry-370)) The target must be the order's customer warehouse. ([E-STK-ENTRY-376](/kb/rules/e-stk-entry-4/#e-stk-entry-376))
- Effects: an unlinked line creates and submits an additional material line ([E-STK-ENTRY-383](/kb/rules/e-stk-entry-4/#e-stk-entry-383)); a linked line adds quantity and re-averages cost: new rate = (old rate x old balance + customer cost x quantity) / (old balance + quantity), old balance = received - returned - consumed; the new rate is rounded at the customer cost field precision and is zero when the new balance is not positive; empty additional lines are deleted. ([E-STK-ENTRY-384](/kb/rules/e-stk-entry-4/#e-stk-entry-384)) Each receipt line is reserved for the order, with serials and batches copied. ([E-STK-ENTRY-388](/kb/rules/e-stk-entry-4/#e-stk-entry-388))

#### STK-R-067 Returning material and using it in production
- Return Raw Material to Customer: source is the customer warehouse ([E-STK-ENTRY-376](/kb/rules/e-stk-entry-4/#e-stk-entry-376)); prior returned + current must not exceed received - work order quantity. ([E-STK-ENTRY-371](/kb/rules/e-stk-entry-4/#e-stk-entry-371))
- Manufacturing transfer (customer-provided lines only): source the customer warehouse; every customer input must be on the work order; cumulative transfer must not exceed the larger of required and reserved. ([E-STK-ENTRY-372](/kb/rules/e-stk-entry-4/#e-stk-entry-372), [E-STK-ENTRY-376](/kb/rules/e-stk-entry-4/#e-stk-entry-376))
- Manufacture: finished goods go to the work order's finished warehouse; with skipped transfer, consumption of customer-provided material must not exceed received - returned from the customer warehouse; otherwise not above transferred; customer inputs not on the order or work order are refused. ([E-STK-ENTRY-373](/kb/rules/e-stk-entry-4/#e-stk-entry-373), [E-STK-ENTRY-374](/kb/rules/e-stk-entry-4/#e-stk-entry-374))

#### STK-R-068 Delivering and taking back output
- Subcontracting Delivery: cumulative quantity must not exceed (produced, when below ordered or over-production delivery is allowed, else ordered) - delivered, or for secondary rows produced - delivered. ([E-STK-ENTRY-379](/kb/rules/e-stk-entry-4/#e-stk-entry-379))
- Subcontracting Return: cumulative return not above delivered - already returned ([E-STK-ENTRY-371](/kb/rules/e-stk-entry-4/#e-stk-entry-371)); batch quantities not above the open delivered amount per batch. ([E-STK-ENTRY-378](/kb/rules/e-stk-entry-4/#e-stk-entry-378))
- Serials and batches must come from the order's eligible reservation pool. ([E-STK-ENTRY-377](/kb/rules/e-stk-entry-4/#e-stk-entry-377)) Automatic picking draws from that pool: lines with both entered serial numbers and an entered batch first, then serial numbers only, then batch only, then the rest; quantities already held by correctly sized packages are deducted first. ([E-STK-ENTRY-118](/kb/rules/e-stk-entry-1/#e-stk-entry-118), [E-STK-ENTRY-119](/kb/rules/e-stk-entry-1/#e-stk-entry-119), [E-STK-ENTRY-120](/kb/rules/e-stk-entry-1/#e-stk-entry-120), [E-STK-ENTRY-121](/kb/rules/e-stk-entry-2/#e-stk-entry-121))

#### STK-R-069 Inward order totals
On submit and cancel: produced and loss = sums over submitted work orders; delivered and returned by line type; raw returns added to the material line (negative on cancel). ([E-STK-ENTRY-380](/kb/rules/e-stk-entry-4/#e-stk-entry-380)) Consumption is added to material lines by item and warehouse (exact warehouse first), with additional non-customer lines created and empty ones deleted ([E-STK-ENTRY-385](/kb/rules/e-stk-entry-4/#e-stk-entry-385), [E-STK-ENTRY-386](/kb/rules/e-stk-entry-4/#e-stk-entry-386)); secondary output lines are created, updated or deleted. ([E-STK-ENTRY-387](/kb/rules/e-stk-entry-4/#e-stk-entry-387)) Then the order computes percentages rounded to 2 decimals (usable receipts capped at requirement; returns / receipts; produced / ordered; loss / produced; delivered / ordered; returns / delivered) ([E-STK-ENTRY-392](/kb/rules/e-stk-entry-4/#e-stk-entry-392)) and status: Draft to Open; else Returned, Delivered, Produced at the first percentage of at least 100; else Ongoing with receipts, else Open. ([E-STK-ENTRY-393](/kb/rules/e-stk-entry-4/#e-stk-entry-393))
- Cancellation refusals: production below delivery; delivery below returns; net receipts below work order allocation; secondary delivery above remaining production; billed consumption above what remains. ([E-STK-ENTRY-381](/kb/rules/e-stk-entry-4/#e-stk-entry-381), [E-STK-ENTRY-382](/kb/rules/e-stk-entry-4/#e-stk-entry-382))

#### STK-R-070 Releasing work order holds for the customer's material
When the inward order's own reservation cannot cover a receipt cancellation or raw material return, the shortfall must be released from work order holds beyond need, newest first, never below delivered + transferred + consumed ([E-STK-ENTRY-389](/kb/rules/e-stk-entry-4/#e-stk-entry-389), [E-STK-ENTRY-439](/kb/rules/e-stk-entry-4/#e-stk-entry-439)); then the inward reservations are released (oldest first) ([E-STK-ENTRY-391](/kb/rules/e-stk-entry-4/#e-stk-entry-391)), or, when a raw return is cancelled, restored (newest first) and work order holds given back up to the original amounts. ([E-STK-ENTRY-391](/kb/rules/e-stk-entry-4/#e-stk-entry-391), [E-STK-ENTRY-440](/kb/rules/e-stk-entry-4/#e-stk-entry-440)) Cancelling a raw return must first be refused when a later work order reservation for that batch cannot accept it. ([E-STK-ENTRY-390](/kb/rules/e-stk-entry-4/#e-stk-entry-390))

### 4.15 Draft-time behaviour that changes data

These are behaviours of the current forms and draft helpers. Design decision: the new system should treat each as a draft-preparation service that any client can call, because the source runs them only in the browser and the server does not repeat all of them.

| Behaviour | Rules |
|---|---|
| Rate request on a line: stock quantity = quantity x factor; manual or non-zero Material Receipt rates only recompute the amount; else request the incoming rate (stale replies ignored) | ([E-STK-ENTRY-314](/kb/rules/e-stk-entry-3/#e-stk-entry-314)) |
| Editing quantity, factor, stock quantity or unit: factor = stock quantity / quantity (1 if either is zero) | ([E-STK-ENTRY-322](/kb/rules/e-stk-entry-3/#e-stk-entry-322)) |
| Loss quantity and percentage kept in step, both at loss precision; zero does not resync | ([E-STK-ENTRY-320](/kb/rules/e-stk-entry-3/#e-stk-entry-320)) |
| Charge totals recomputed after amount edits; charge currency and rate taken from the chosen account, base amount = amount x rate rounded | ([E-STK-ENTRY-317](/kb/rules/e-stk-entry-3/#e-stk-entry-317), [E-STK-ENTRY-430](/kb/rules/e-stk-entry-4/#e-stk-entry-430)) |
| Charge account choices limited to tax, chargeable, income, valuation expense, expense and unbilled-stock account types of the company (browser only) | ([E-STK-ENTRY-429](/kb/rules/e-stk-entry-4/#e-stk-entry-429)) |
| Tracking selector: direction, average rate and quantity = package total / factor | ([E-STK-ENTRY-335](/kb/rules/e-stk-entry-3/#e-stk-entry-335)) |
| Type change toggles sides, sample columns, charge table and rate editability; a disabled consumption setting turns consumption into Manufacture | ([E-STK-ENTRY-310](/kb/rules/e-stk-entry-3/#e-stk-entry-310)) |
| Disassembly prompt and outgoing-entry selection rebuild lines | ([E-STK-ENTRY-304](/kb/rules/e-stk-entry-3/#e-stk-entry-304)) |
| Related-party fields cleared by purpose; BOM lines cached; linked order and pick caches dropped after submit or cancel | ([E-STK-ENTRY-334](/kb/rules/e-stk-entry-3/#e-stk-entry-334), [E-STK-ENTRY-336](/kb/rules/e-stk-entry-3/#e-stk-entry-336), [E-STK-ENTRY-331](/kb/rules/e-stk-entry-3/#e-stk-entry-331)) |
| List indicator: manufacturing return orange, draft red, transit dispatch below 100% yellow, cancelled red, else blue | ([E-STK-ENTRY-299](/kb/rules/e-stk-entry-3/#e-stk-entry-299)) |

### 4.16 Remaining stock entry rules

#### STK-R-071 Putaway and capacity on stock entries
When putaway is requested, lines must be split across rules (STK-R-200 onwards): allocate the smaller of remaining demand and vacancy, floor to whole entered units, give each split line its rule's target and renumber; typed serial numbers are shared out by each split line's quantity. If rounded allocations do not add back to the demand, refuse; unplaced demand warns on draft and refuses on submit. ([E-STK-ENTRY-011](/kb/rules/e-stk-entry-1/#e-stk-entry-011)) Independently of allocation, whenever any enabled putaway rule exists, net positive receipts per warehouse and item must not exceed max(0, capacity - current balance) for a matching rule, rounded at capacity precision. ([E-STK-ENTRY-342](/kb/rules/e-stk-entry-3/#e-stk-entry-342), [E-STK-ENTRY-133](/kb/rules/e-stk-entry-2/#e-stk-entry-133))

#### STK-R-072 Historical availability on demand
When availability is refreshed on a submitted line with a source that may not go negative, availability below demand (both rounded) must be refused, line by line; validation and submission do not run this check. ([E-STK-ENTRY-079](/kb/rules/e-stk-entry-1/#e-stk-entry-079))

#### STK-R-073 Same-warehouse movement by dimension
With "validate transfer warehouses" on, a Material Transfer line with equal source and target must differ in at least one inventory dimension where both values are filled; otherwise refused. ([E-STK-ENTRY-084](/kb/rules/e-stk-entry-1/#e-stk-entry-084))

#### STK-R-074 Item selection and unit conversion
Item details must be offered only for items that are not disabled and whose end of life is empty or after today (an end of life of today is refused). ([E-STK-ENTRY-164](/kb/rules/e-stk-entry-2/#e-stk-entry-164)) The unit factor is 1 for a missing or stock unit, else the item (or template) conversion, else the general conversion, defaulting to 1; stock quantity unrounded. ([E-STK-ENTRY-247](/kb/rules/e-stk-entry-3/#e-stk-entry-247))

#### STK-R-075 Draft generation and convenience creation
- Line generation must finish by rebuilding additional costs (Manufacture against a work order), loss and finished lines (Manufacture and Repack), reserved tracking, secondary lines, actual quantities and amounts, with missing-rate errors off. ([E-STK-ENTRY-177](/kb/rules/e-stk-entry-2/#e-stk-entry-177))
- Where tracking bundles are generated for draft lines, serialised quantity is one entry per unit, batches per batch; an empty bundle is not saved. ([E-STK-ENTRY-258](/kb/rules/e-stk-entry-3/#e-stk-entry-258))
- The one-line convenience creator takes factor default 1, computes an unrounded stock quantity, and saves and submits unless told otherwise. ([E-STK-ENTRY-284](/kb/rules/e-stk-entry-3/#e-stk-entry-284))
- A transfer-derived finished rate (sum of outgoing value of manufacturing transfers / transferred coverage) exists in the source but has no production caller. ([E-STK-ENTRY-246](/kb/rules/e-stk-entry-3/#e-stk-entry-246)) (see Do not copy)
