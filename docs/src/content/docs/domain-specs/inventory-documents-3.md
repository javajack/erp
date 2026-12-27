---
title: "Stock documents (part 3)"
description: "Putaway, material requests, pick lists, reconciliation, reservation, stock views and subcontracting."
sidebar:
  order: 32
---

## 4. Requirements (continued): putaway, material requests and pick lists

### 4.31 Putaway rules and allocation

A putaway rule gives a warehouse a capacity and a priority for one item.

#### STK-R-200 Rule validation
- One rule per item and warehouse, whether enabled or not; company is not part of the test. ([E-STK-PLAN-001](/kb/rules/e-stk-plan-1/#e-stk-plan-001))
- An enabled rule needs an active leaf warehouse and a stock item; the warehouse company must match even for disabled rules. ([E-STK-PLAN-002](/kb/rules/e-stk-plan-1/#e-stk-plan-002))
- Priority must be at least 1, also for disabled rules. ([E-STK-PLAN-005](/kb/rules/e-stk-plan-1/#e-stk-plan-005))
- On an enabled rule, stock capacity must not be below today's stock balance (equality allowed), and the entered capacity must be non-zero. A disabled rule skips both. There is no separate negative check. ([E-STK-PLAN-004](/kb/rules/e-stk-plan-1/#e-stk-plan-004))

#### STK-R-201 Capacity arithmetic
- Stock capacity = capacity x conversion factor, not rounded, recomputed on every save. The factor is 1 for the stock unit; otherwise the item (or template) conversion row, else the general unit conversion, else 1. ([E-STK-PLAN-003](/kb/rules/e-stk-plan-1/#e-stk-plan-003))
- Free space = max(stock capacity - stock balance today, 0), computed even for disabled rules. ([E-STK-PLAN-006](/kb/rules/e-stk-plan-1/#e-stk-plan-006))

#### STK-R-202 When allocation runs
With putaway switched on, allocation runs on non-return purchase receipts and on material receipt and material transfer stock entries. Only submission treats unplaced quantity as an error. ([E-STK-PLAN-008](/kb/rules/e-stk-plan-1/#e-stk-plan-008))

#### STK-R-203 Allocation algorithm
1. Numbers are read by removing separators (missing = 0); rounding uses the configured method, default legacy banker's. ([E-STK-PLAN-009](/kb/rules/e-stk-plan-1/#e-stk-plan-009))
2. A line is pending when its quantity (at line precision) or its stock equivalent (at stock precision) is positive; other lines, and lines without an item code, are copied unchanged. ([E-STK-PLAN-010](/kb/rules/e-stk-plan-1/#e-stk-plan-010))
3. Enabled rules of the item and company are read by priority ascending then capacity descending with free space; the line's source warehouse is excluded (stock entries; on purchase receipts the source warehouse is not excluded, [E-STK-RCPT-DLV-276](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-276)). No rule: keep the line. Only full rules: the whole quantity is unplaced. Else use priority ascending, then free space descending. ([E-STK-PLAN-011](/kb/rules/e-stk-plan-1/#e-stk-plan-011))
4. Take min(pending stock, free space) / factor per rule; floor for whole units (zero skips the rule); rejected quantity stays on the first piece; space is reduced for later lines of the same item; the remainder is unplaced. ([E-STK-PLAN-012](/kb/rules/e-stk-plan-1/#e-stk-plan-012))
5. When a line was fully placed, the rounded sum of pieces must cover the rounded original, else refuse (draft and submit). ([E-STK-PLAN-013](/kb/rules/e-stk-plan-1/#e-stk-plan-013))
6. Unplaced quantity: warning on a draft, refusal on submit. The table is replaced only when pieces exist and differ (by row count, then item, destination, stock amount, serial text and, outside stock entries, received amount). The unplaced quantity gets no row, so a replaced draft table holds less than before. ([E-STK-PLAN-012](/kb/rules/e-stk-plan-1/#e-stk-plan-012), [E-STK-PLAN-014](/kb/rules/e-stk-plan-1/#e-stk-plan-014), [E-STK-PLAN-015](/kb/rules/e-stk-plan-1/#e-stk-plan-015))
7. Each new line takes warehouse, quantities, rule link and a prefix of the remaining serials; rejects are zeroed except where retained; tracking packages are sliced in line order, reusing the original for the first (client-side calls copy it instead); an outward package, or one already at the destination, with a single share of the same quantity is kept. ([E-STK-PLAN-016](/kb/rules/e-stk-plan-1/#e-stk-plan-016), [E-STK-PLAN-017](/kb/rules/e-stk-plan-1/#e-stk-plan-017), [E-STK-PLAN-018](/kb/rules/e-stk-plan-1/#e-stk-plan-018))

#### STK-R-204 Capacity check at posting
Skip when no enabled rule exists anywhere. Net the voucher's movements per item and warehouse; only positive nets count. Refuse when a net exceeds the rule's free space (today's balance), rounded at the capacity precision. Stock leaving and re-entering a warehouse cancels out. ([E-STK-PLAN-019](/kb/rules/e-stk-plan-1/#e-stk-plan-019))
Movements by document: purchases add accepted and rejected and subtract the transfer source; sales subtract the line warehouse and add the target; stock entries subtract source and add target; subcontracting receipts consume supplier stock and add output; reconciliation supplies counted - current. Invoices only when stock-updating (sales invoices also only when not consolidated); adjustment-entry reconciliations are not checked. ([E-STK-PLAN-448](/kb/rules/e-stk-plan-4/#e-stk-plan-448), [E-STK-PLAN-183](/kb/rules/e-stk-plan-2/#e-stk-plan-183), [E-ACC-PINV-JE-325](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-325))

### 4.32 Material requests

A material request asks for stock: purchase, material transfer, material issue, manufacture, subcontracting or customer provided.

#### STK-R-210 Validation order and line rules
Order: type cleanup and purpose check; common party checks; required dates, amounts, held or closed sales orders, agreement with sales lines, whole units; status; line checks; title, warehouses, plan ceiling, price list. ([E-STK-PLAN-023](/kb/rules/e-stk-plan-1/#e-stk-plan-023))
- Projected quantity is refreshed; ordered and received are reset to 0; item must exist and be active and not past end of life; a stock item with quantity needs a warehouse unless supplier-delivered; duplicate item lines are refused unless allowed (item code only, even with different warehouses or dates). ([E-STK-PLAN-028](/kb/rules/e-stk-plan-1/#e-stk-plan-028))
- Quantity must not be zero or blank, unless code flags the document to allow zero (negatives are caught at submit: non-returns positive or zero). ([E-STK-PLAN-428](/kb/rules/e-stk-plan-4/#e-stk-plan-428), [E-STK-PLAN-413](/kb/rules/e-stk-plan-4/#e-stk-plan-413))
- Factor is reset to 1 when the units match; stock quantity = quantity x factor, rounded only when stock-quantity editing is enabled or the stock unit is whole; a coded line needs a factor. ([E-STK-PLAN-430](/kb/rules/e-stk-plan-4/#e-stk-plan-430), [E-STK-PLAN-417](/kb/rules/e-stk-plan-4/#e-stk-plan-417))
- Amount = round(quantity x rate) on each line. ([E-STK-PLAN-025](/kb/rules/e-stk-plan-1/#e-stk-plan-025), [E-STK-PLAN-305](/kb/rules/e-stk-plan-3/#e-stk-plan-305))
- Transaction date must lie in a fiscal year of the company ([E-STK-PLAN-432](/kb/rules/e-stk-plan-4/#e-stk-plan-432)); project, cost center and company dimensions must belong to the company ([E-STK-PLAN-433](/kb/rules/e-stk-plan-4/#e-stk-plan-433)); mandatory inventory dimensions on stock lines ([E-STK-PLAN-434](/kb/rules/e-stk-plan-4/#e-stk-plan-434)); restricted masters and deletion jobs block saving ([E-STK-PLAN-436](/kb/rules/e-stk-plan-4/#e-stk-plan-436)); for customer-provided requests the customer must be active, not frozen (without the role) and items must satisfy party-specific rules ([E-STK-PLAN-431](/kb/rules/e-stk-plan-4/#e-stk-plan-431)); only customer-provided items allowed for that type ([E-STK-PLAN-035](/kb/rules/e-stk-plan-1/#e-stk-plan-035)); subcontracting items need both stock and subcontract flags ([E-STK-PLAN-036](/kb/rules/e-stk-plan-1/#e-stk-plan-036)).
- Unit restriction (setting, default off): units must be the stock unit or have a positive conversion on the item or template. ([E-STK-PLAN-418](/kb/rules/e-stk-plan-4/#e-stk-plan-418))
- Whole-number units: disabled units refuse; non-zero quantities must be integers after field rounding (request: quantity and stock quantity). ([E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388))
- Linked sales orders must not be Closed or On Hold, and company, item, unit and factor must match (returns skip unit and factor). ([E-STK-PLAN-395](/kb/rules/e-stk-plan-4/#e-stk-plan-395), [E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396))
- Production-plan lines: quantity in plan units (stock / factor, accumulated) must not exceed planned - requested at line precision. ([E-STK-PLAN-033](/kb/rules/e-stk-plan-1/#e-stk-plan-033))
- Warehouses must be enabled leaf warehouses of the company; source must differ from destination. ([E-STK-PLAN-419](/kb/rules/e-stk-plan-4/#e-stk-plan-419)) Source warehouses are cleared on every type except material transfer. ([E-STK-PLAN-034](/kb/rules/e-stk-plan-1/#e-stk-plan-034))
- A check of request totals against sales order quantity exists but is switched off. ([E-STK-PLAN-024](/kb/rules/e-stk-plan-1/#e-stk-plan-024))

#### STK-R-211 Status
Allowed values: Draft, Submitted, Stopped, Cancelled, Pending, Partially Ordered, Ordered, Issued, Transferred, Received; validation does not accept Partially Received, although the computation below can produce it. ([E-STK-PLAN-027](/kb/rules/e-stk-plan-1/#e-stk-plan-027))
- Computed on save, submit, cancel and manual change (not on new records; amendments start Draft). For submitted not-Stopped requests: Partially Ordered (0 &lt; ordered &lt; 100, received &lt; 100, not transfer or customer provision); Partially Received (those two with partial ordering, or purchase with partial receipt); Received (purchase fully received, customer provision fully ordered); at exactly 100 ordered: Issued, Transferred or Ordered by purpose; 0: Pending; else Cancelled, Stopped, Draft. ([E-STK-PLAN-037](/kb/rules/e-stk-plan-1/#e-stk-plan-037))
- The conditions above are in priority order: the first that applies wins (the source evaluates its table from the end); an unchanged result writes nothing; history comment except for some states. ([E-STK-PLAN-411](/kb/rules/e-stk-plan-4/#e-stk-plan-411))
- A cancelled request only stays Cancelled; a draft accepts only Pending. ([E-STK-PLAN-043](/kb/rules/e-stk-plan-1/#e-stk-plan-043)) Cancellation refuses Closed or On Hold saved status (never reached in practice); Stopped can be cancelled. ([E-STK-PLAN-041](/kb/rules/e-stk-plan-1/#e-stk-plan-041)) Discarding a draft writes Cancelled without refresh. ([E-STK-PLAN-438](/kb/rules/e-stk-plan-4/#e-stk-plan-438)) Deletion of cancelled requests is refused with the immutable ledger. ([E-STK-PLAN-439](/kb/rules/e-stk-plan-4/#e-stk-plan-439))
- Re-open and Stop, and create actions, depend on type and percentage. ([E-STK-PLAN-298](/kb/rules/e-stk-plan-3/#e-stk-plan-298)) List indicator colors and labels follow status and percentage. ([E-STK-PLAN-306](/kb/rules/e-stk-plan-3/#e-stk-plan-306))

#### STK-R-212 Submission and cancellation effects
Refresh, in order, production plans, stock balances, job card, work order and previous document progress; submitting a purchase request also checks budgets when any submitted budget applies to requests. ([E-STK-PLAN-040](/kb/rules/e-stk-plan-1/#e-stk-plan-040))
- Requested stock in the stock balance = sum of unordered stock of submitted, unstopped requests (material issue negative, others positive), only stock items and only lines with stock above ordered. ([E-STK-PLAN-050](/kb/rules/e-stk-plan-1/#e-stk-plan-050))
- Sales order (or component) requested quantity = sum of submitted request stock quantity. ([E-STK-PLAN-022](/kb/rules/e-stk-plan-1/#e-stk-plan-022), [E-STK-PLAN-412](/kb/rules/e-stk-plan-4/#e-stk-plan-412))
- Production plan lines: requested = submitted request stock / plan factor, status recomputed. ([E-STK-PLAN-051](/kb/rules/e-stk-plan-1/#e-stk-plan-051)) A Closed plan is left unchanged; otherwise status is Draft, Submitted or Cancelled, then In Process once anything is produced, Completed (every output short by less than 0.000001 and every submitted linked work order not Closed or Stopped completed); unless Completed, Material Requested when there is at least one positive material requirement and every one is covered, then In Process if anything is ordered on a production or subassembly line. ([E-STK-PLAN-416](/kb/rules/e-stk-plan-4/#e-stk-plan-416))
- Work order line counters for transfer requests: unordered requested stock (requests without a job card), and picked - transferred (submitted pick lists not covered by a live request). ([E-STK-PLAN-048](/kb/rules/e-stk-plan-1/#e-stk-plan-048))
- Job card requested quantity = minimum over components of requested / required x card quantity (not capped). ([E-STK-PLAN-049](/kb/rules/e-stk-plan-1/#e-stk-plan-049))
- Budget: document budget validation, or row checks under the legacy setting. ([E-STK-PLAN-382](/kb/rules/e-stk-plan-4/#e-stk-plan-382))

#### STK-R-213 Ceilings at submission
- Job card: unless excess transfer is allowed, stock per card line must not exceed required - already requested (row lock on the card). ([E-STK-PLAN-038](/kb/rules/e-stk-plan-1/#e-stk-plan-038))
- Work order transfer (no job card): incoming stock per item must not exceed the transfer allowance less transferred, requested and picked (row lock on the order). ([E-STK-PLAN-039](/kb/rules/e-stk-plan-1/#e-stk-plan-039)) Allowance = raw requirement (when the target differs from the ordered output, scaled to it, whole units taking the ceiling after rounding to 9 places; process loss is added to the target under manufactured-quantity completion) + extra % of the original requirement. ([E-STK-PLAN-381](/kb/rules/e-stk-plan-4/#e-stk-plan-381))
- Sales order lines: requested quantity above ordered stock is refused beyond the item's allowance (else the global one) by more than 0.01 percentage points; only stock items or enabled bundles with a non-zero reference. ([E-STK-PLAN-414](/kb/rules/e-stk-plan-4/#e-stk-plan-414), [E-STK-PLAN-415](/kb/rules/e-stk-plan-4/#e-stk-plan-415))
- Returns must be negative or zero, others positive or zero. ([E-STK-PLAN-413](/kb/rules/e-stk-plan-4/#e-stk-plan-413))

#### STK-R-214 Fulfilment progress
- Stock entry events group lines by request; a Stopped or Cancelled request refuses the entry; completed quantity is recalculated (not for purchases) and the balance rebuilt. A Stopped request also refuses building a purchase order, request for quotation, supplier quotation, stock entry or pick list from it (the supplier-based purchase order mapping has no such check). ([E-STK-PLAN-053](/kb/rules/e-stk-plan-1/#e-stk-plan-053), [E-STK-PLAN-052](/kb/rules/e-stk-plan-1/#e-stk-plan-052))
- Completed quantity by type: transfer, issue, customer provision = stock entry quantities; manufacture = work order quantities (produced for short-closed). ([E-STK-PLAN-044](/kb/rules/e-stk-plan-1/#e-stk-plan-044)) Ordered above stock x (1 + allowance) is refused; without allowance above stock. ([E-STK-PLAN-045](/kb/rules/e-stk-plan-1/#e-stk-plan-045))
- Manufacture requests: an increase of ordered quantity is refused on a Stopped request or above stock x (1 + allowance); decreases are not tested. ([E-STK-PLAN-046](/kb/rules/e-stk-plan-1/#e-stk-plan-046))
- Percentage ordered = sum min(ordered, requested) / sum requested, rounded to 6, at least 99.999999 is 100. ([E-STK-PLAN-047](/kb/rules/e-stk-plan-1/#e-stk-plan-047))

#### STK-R-215 Creating documents from a request
- Refused when Stopped (not for supplier-based purchase orders). ([E-STK-PLAN-052](/kb/rules/e-stk-plan-1/#e-stk-plan-052))
- Explicit purchase-order units: replace stock by units x factor and recompute remaining; past dates cleared. ([E-STK-PLAN-055](/kb/rules/e-stk-plan-1/#e-stk-plan-055))
- Subcontracted finished goods: finished quantity = target stock; service item from the subcontracting BOM, service quantity = finished stock x BOM factor; warn once for items lacking one. ([E-STK-PLAN-056](/kb/rules/e-stk-plan-1/#e-stk-plan-056))
- Supplier-selection flow: list pending lines with default supplier (item, group, brand) ([E-STK-PLAN-060](/kb/rules/e-stk-plan-1/#e-stk-plan-060)); require selection, one order per supplier, refuse repeated line, missing supplier, non-positive or excessive quantity ([E-STK-PLAN-061](/kb/rules/e-stk-plan-1/#e-stk-plan-061)); set missing dates to today and insert drafts. ([E-STK-PLAN-062](/kb/rules/e-stk-plan-1/#e-stk-plan-062), [E-STK-PLAN-303](/kb/rules/e-stk-plan-3/#e-stk-plan-303))
- Work orders: submitted manufacture request not Stopped; pending = stock - ordered - draft work orders, rounded; an active default BOM required, and the BOM placed on the order must be a submitted default ([E-STK-PLAN-442](/kb/rules/e-stk-plan-4/#e-stk-plan-442)); orders saved bypassing validation, and a missing-BOM error is raised after the others were saved (a normal web request would be expected to roll them back). ([E-STK-PLAN-071](/kb/rules/e-stk-plan-1/#e-stk-plan-071), [E-STK-PLAN-072](/kb/rules/e-stk-plan-1/#e-stk-plan-072), [E-STK-PLAN-442](/kb/rules/e-stk-plan-4/#e-stk-plan-442))
- Pick list from transfer requests: stock - ordered - open picks, divided by factor and rounded. ([E-STK-PLAN-073](/kb/rules/e-stk-plan-1/#e-stk-plan-073))
- Price-list change on a saved request reprices lines from item prices for the date (unit match, batch, latest validity, packing unit), converted by factor unless the list is unit independent. ([E-STK-PLAN-032](/kb/rules/e-stk-plan-1/#e-stk-plan-032))
- Line form behaviour: item selection sets stock unit and factor 1 and stock figures; factor lookup on unit change; stock quantity = quantity x factor. ([E-STK-PLAN-313](/kb/rules/e-stk-plan-3/#e-stk-plan-313))

### 4.33 Pick lists

A pick list says where stock is picked from for a delivery, a manufacture or a transfer.

#### STK-R-220 Validation order and checks
Save or submit: derive stock quantities, whole units, expired batches, output quantity, stock sufficiency, serial warehouses, sales order company; checks see rows before reallocation. ([E-STK-PLAN-078](/kb/rules/e-stk-plan-1/#e-stk-plan-078))
- Drafts and submission: stock unit from item, factor 1 when units equal, else the sales or material request line factor (not for bundle components; item and unit must still match), else the item conversion, else the existing factor; stock quantity = quantity x factor rounded. ([E-STK-PLAN-079](/kb/rules/e-stk-plan-1/#e-stk-plan-079))
- Batches expiring before today refuse (manual picking: every batch row; otherwise rows with picked quantity). ([E-STK-PLAN-088](/kb/rules/e-stk-plan-1/#e-stk-plan-088))
- Material Transfer for Manufacture requires a non-zero output quantity (negatives pass). ([E-STK-PLAN-105](/kb/rules/e-stk-plan-1/#e-stk-plan-105))
- Availability: picked quantity (at submission with scan mode off and no picked quantity, the required stock quantity) must not exceed the batch's available quantity (excluding disabled and expired, less reservations) or the bin stock (no reservation deduction); rows are not added together. ([E-STK-PLAN-081](/kb/rules/e-stk-plan-1/#e-stk-plan-081))
- Serial text must name serials in the row warehouse. ([E-STK-PLAN-083](/kb/rules/e-stk-plan-1/#e-stk-plan-083))
- Delivery lists are refused at submission (and at creation from a sales order) when the sales order has open reservations. ([E-STK-PLAN-084](/kb/rules/e-stk-plan-1/#e-stk-plan-084))
- Ordinary save only: recompute status, reallocate unless manual, refuse orders showing exactly 100% picked, then warehouse company check (not on submit). ([E-STK-PLAN-080](/kb/rules/e-stk-plan-1/#e-stk-plan-080), [E-STK-PLAN-082](/kb/rules/e-stk-plan-1/#e-stk-plan-082))
- With linked work order (locked): transfer demand is checked against request lines still to be ordered (6-place test), else against work order demand. ([E-STK-PLAN-087](/kb/rules/e-stk-plan-1/#e-stk-plan-087), [E-STK-PLAN-039](/kb/rules/e-stk-plan-1/#e-stk-plan-039))
- Whole units as in STK-R-210, here for quantity, stock quantity and picked quantity. ([E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388))

#### STK-R-221 Submission, cancellation and later updates
- Scan mode refuses picked below required; otherwise empty picked quantity is filled with required. ([E-STK-PLAN-085](/kb/rules/e-stk-plan-1/#e-stk-plan-085))
- A non-zero tracking selection (package total or serial count) must equal the picked quantity. ([E-STK-PLAN-086](/kb/rules/e-stk-plan-1/#e-stk-plan-086))
- Submission: submit draft packages, require the legacy-field flag for serial or batch text and build outward packages ([E-STK-PLAN-089](/kb/rules/e-stk-plan-1/#e-stk-plan-089)); then status, sales order picked quantities, package totals, picking status, work order picks and request picked quantities. ([E-STK-PLAN-075](/kb/rules/e-stk-plan-1/#e-stk-plan-075), [E-STK-PLAN-096](/kb/rules/e-stk-plan-1/#e-stk-plan-096), [E-STK-PLAN-097](/kb/rules/e-stk-plan-1/#e-stk-plan-097), [E-STK-PLAN-412](/kb/rules/e-stk-plan-4/#e-stk-plan-412))
- Cancellation: ignore links from packages, reservations and delivery notes; cancel open reservations of the list; refresh as above; cancel the row packages. ([E-STK-PLAN-075](/kb/rules/e-stk-plan-1/#e-stk-plan-075), [E-STK-PLAN-091](/kb/rules/e-stk-plan-1/#e-stk-plan-091))
- Updates of a submitted list are refused while delivery rows hold reserved stock. ([E-STK-PLAN-090](/kb/rules/e-stk-plan-1/#e-stk-plan-090)) Deleting the list deletes its packages regardless of state. ([E-STK-PLAN-093](/kb/rules/e-stk-plan-1/#e-stk-plan-093))
- Creating documents requires at least one location row. ([E-STK-PLAN-129](/kb/rules/e-stk-plan-2/#e-stk-plan-129))

#### STK-R-222 Status
First match: Cancelled; Completed (delivery list fully delivered); Partly Delivered; Partially Transferred; Completed (fully transferred); Open (submitted); else Draft. Transfer progress applies only to non-delivery lists with a non-zero picked total and a positive transferred total. ([E-STK-PLAN-094](/kb/rules/e-stk-plan-1/#e-stk-plan-094))
- A helper that finds any stock entry for the list exists but nothing uses it. ([E-STK-PLAN-095](/kb/rules/e-stk-plan-1/#e-stk-plan-095)) Delivery, stock-updating invoice and stock entry events recalculate component deliveries, status and work order picks for each list once. ([E-STK-PLAN-112](/kb/rules/e-stk-plan-1/#e-stk-plan-112), [E-STK-PLAN-409](/kb/rules/e-stk-plan-4/#e-stk-plan-409))
- Over-picking: picked totals per order line or component are summed from submitted rows; per order the percentage is picked over stock of stock and bundle lines; the allowance raises the ceiling and excess is refused, both per referenced line (compared to 6 places) and per order. ([E-STK-PLAN-096](/kb/rules/e-stk-plan-1/#e-stk-plan-096), [E-STK-PLAN-383](/kb/rules/e-stk-plan-4/#e-stk-plan-383), [E-STK-PLAN-100](/kb/rules/e-stk-plan-1/#e-stk-plan-100))

#### STK-R-223 Finding locations (allocation)
1. Rows with no picked quantity are removed and renumbered; demand is grouped per item with each stock quantity rounded; non-stock items without bundle are skipped, so their rows disappear. A requirement with no stock also disappears, and a partly filled one keeps only the filled quantity. ([E-STK-PLAN-444](/kb/rules/e-stk-plan-4/#e-stk-plan-444), [E-STK-PLAN-102](/kb/rules/e-stk-plan-1/#e-stk-plan-102), [E-STK-PLAN-104](/kb/rules/e-stk-plan-1/#e-stk-plan-104), [E-STK-PLAN-444](/kb/rules/e-stk-plan-4/#e-stk-plan-444))
2. Candidates depend on tracking: batch (balance per warehouse and batch, ordered by the picking rule), serial (serial records by creation grouped by warehouse), both (batch candidates with serial counts), neither (bin balances above zero by creation). Excluded and rejected warehouses are removed. ([E-STK-PLAN-119](/kb/rules/e-stk-plan-1/#e-stk-plan-119), [E-STK-PLAN-124](/kb/rules/e-stk-plan-2/#e-stk-plan-124), [E-STK-PLAN-125](/kb/rules/e-stk-plan-2/#e-stk-plan-125), [E-STK-PLAN-126](/kb/rules/e-stk-plan-2/#e-stk-plan-126), [E-STK-PLAN-127](/kb/rules/e-stk-plan-2/#e-stk-plan-127), [E-STK-PLAN-445](/kb/rules/e-stk-plan-4/#e-stk-plan-445), [E-STK-PLAN-457](/kb/rules/e-stk-plan-4/#e-stk-plan-457))
3. Holds of other pick lists (draft and submitted, open; submitted hold picked - delivered - transferred) are, for non-component sales lines held in a single warehouse and batch, capped to the order's ceiling (pending stock + ordered x over-picking %), oldest first, then this list's own picked rows are added to them, and the total is deducted from candidates (a hold without a batch does not reduce batch candidates). ([E-STK-PLAN-113](/kb/rules/e-stk-plan-1/#e-stk-plan-113), [E-STK-PLAN-114](/kb/rules/e-stk-plan-1/#e-stk-plan-114), [E-STK-PLAN-115](/kb/rules/e-stk-plan-1/#e-stk-plan-115), [E-STK-PLAN-116](/kb/rules/e-stk-plan-1/#e-stk-plan-116), [E-STK-PLAN-117](/kb/rules/e-stk-plan-1/#e-stk-plan-117), [E-STK-PLAN-122](/kb/rules/e-stk-plan-2/#e-stk-plan-122))
4. Serials reserved for other vouchers are removed. ([E-STK-PLAN-123](/kb/rules/e-stk-plan-2/#e-stk-plan-123)) Priority warehouses move to the front; unless all are kept, cut at the demand. ([E-STK-PLAN-120](/kb/rules/e-stk-plan-1/#e-stk-plan-120)) A shortage only warns (negative candidates removed). ([E-STK-PLAN-121](/kb/rules/e-stk-plan-2/#e-stk-plan-121))
5. Allocate from candidates in order: quantity = stock / factor, floored for whole units (unplaceable locations dropped); serials are taken from the front; unused stock returns for later rows. ([E-STK-PLAN-118](/kb/rules/e-stk-plan-1/#e-stk-plan-118))
6. Pieces with equal attributes are merged, picked capped at stock; the list is saved only on request. An emptied submitted list is meant to be restored but is not. ([E-STK-PLAN-103](/kb/rules/e-stk-plan-1/#e-stk-plan-103))
- Reallocation runs on ordinary saves unless manual, when built from sources, and on explicit refresh. ([E-STK-PLAN-443](/kb/rules/e-stk-plan-4/#e-stk-plan-443)) Work order lists take source warehouses and descendants. ([E-STK-PLAN-102](/kb/rules/e-stk-plan-1/#e-stk-plan-102))

#### STK-R-224 Bundle components
- Component quantity per bundle = component units x factor, keeping the recorded ratio when the product differs; stock components only. ([E-STK-PLAN-107](/kb/rules/e-stk-plan-1/#e-stk-plan-107))
- Whole bundles = largest count whose per-line rounded requirements fit, minimum over components. ([E-STK-PLAN-108](/kb/rules/e-stk-plan-1/#e-stk-plan-108), [E-STK-PLAN-109](/kb/rules/e-stk-plan-1/#e-stk-plan-109))
- Delivered quantity is spread over component rows, serial matches first; the list percentage = sum of delivered, capped per row, / total picked: below 0.001 Not Delivered, at least 99.999999 Fully Delivered, else Partly. ([E-STK-PLAN-110](/kb/rules/e-stk-plan-1/#e-stk-plan-110), [E-STK-PLAN-111](/kb/rules/e-stk-plan-1/#e-stk-plan-111))

#### STK-R-225 Mapping to delivery, invoice and stock entry
- One target per compatible group; empty groups save nothing. Invoices update stock. ([E-STK-PLAN-135](/kb/rules/e-stk-plan-2/#e-stk-plan-135))
- Line quantity = (picked - delivered) / factor, not rounded; components skipped; serials not yet moved are offered in order. ([E-STK-PLAN-137](/kb/rules/e-stk-plan-2/#e-stk-plan-137), [E-STK-PLAN-138](/kb/rules/e-stk-plan-2/#e-stk-plan-138))
- Bundle parent rows are computed from whole undelivered bundles. ([E-STK-PLAN-140](/kb/rules/e-stk-plan-2/#e-stk-plan-140)) Delivered component totals come from packed rows of submitted deliveries and stock-updating invoices. ([E-STK-PLAN-152](/kb/rules/e-stk-plan-2/#e-stk-plan-152))
- Package copy: the package is copied outward and serials and batch amounts already moved are removed from the copy. ([E-STK-PLAN-410](/kb/rules/e-stk-plan-4/#e-stk-plan-410))
- Job card transfer: finished quantity = max(card quantity - transferred, 0). ([E-STK-PLAN-146](/kb/rules/e-stk-plan-2/#e-stk-plan-146))
- Transfer rows: quantity = (picked - transferred) / factor rounded; before returning, stock quantity is recomputed = quantity x factor rounded, with zero quantity, factor or stock refusing. ([E-STK-PLAN-149](/kb/rules/e-stk-plan-2/#e-stk-plan-149), [E-STK-PLAN-447](/kb/rules/e-stk-plan-4/#e-stk-plan-447))
- Reservation action: rows with order links request picked - reserved; needs write access; reservation rules decide (ordinary rows need stock reservation enabled). ([E-STK-PLAN-098](/kb/rules/e-stk-plan-1/#e-stk-plan-098))

#### STK-R-226 Form behaviour
Open delivery lists offer reserve and release actions according to two flags (picked above reserved, only with reservation on; anything reserved). ([E-STK-PLAN-076](/kb/rules/e-stk-plan-1/#e-stk-plan-076), [E-STK-PLAN-309](/kb/rules/e-stk-plan-3/#e-stk-plan-309)) Warehouse is editable only in manual mode; submitted incomplete lists offer refresh and downstream documents. ([E-STK-PLAN-308](/kb/rules/e-stk-plan-3/#e-stk-plan-308)) Work order selection asks for the quantity and refuses above the remaining amount but leaves it stored. ([E-STK-PLAN-310](/kb/rules/e-stk-plan-3/#e-stk-plan-310)) Existing drafts are warned before creating a delivery or invoice. ([E-STK-PLAN-311](/kb/rules/e-stk-plan-3/#e-stk-plan-311)) List indicator colours: Draft and Cancelled red, Open and Partly Delivered orange, Partially Transferred yellow, Completed green. ([E-STK-PLAN-315](/kb/rules/e-stk-plan-3/#e-stk-plan-315)) Serial and batch fields are hidden when the user default is off. ([E-STK-PLAN-425](/kb/rules/e-stk-plan-4/#e-stk-plan-425))

## 4. Requirements (continued): stock reconciliation

A stock reconciliation states counted quantity and valuation rate (ordinary or opening stock), or is an "Adjustment Entry" generated from a valuation comparison report.

### 4.34 Stock reconciliation

#### STK-R-240 Validation order
Adjustment entries take their own path. Otherwise: standard cost and item existence checks; default difference account and cost center; posting time and quantity rounding; tracking packages (current then new), duplicate check, pruning of unchanged rows, package and data validation; renumbering; difference account; customer goods and serial normalising; totals; capacity, dimensions, whole units; reservation check only on submit. ([E-STK-PLAN-153](/kb/rules/e-stk-plan-2/#e-stk-plan-153))
- Quantity strings are kept when blank; positive values round at precision (small negatives stay refusable). ([E-STK-PLAN-171](/kb/rules/e-stk-plan-2/#e-stk-plan-171))
- Item codes must exist. ([E-STK-PLAN-386](/kb/rules/e-stk-plan-4/#e-stk-plan-386)) Expired or disabled items, non-stock items and cancelled items refuse. ([E-STK-PLAN-380](/kb/rules/e-stk-plan-4/#e-stk-plan-380))
- Duplicates (item, warehouse, serial, batch, dimensions) refuse; serial text with zero quantity, both quantity and rate blank, and negative values refuse. ([E-STK-PLAN-179](/kb/rules/e-stk-plan-2/#e-stk-plan-179))
- Per row: active item; tracked items need batch number and serial text in legacy mode. ([E-STK-PLAN-181](/kb/rules/e-stk-plan-2/#e-stk-plan-181))
- Tracked rows must choose a mode (legacy text, full reconciliation or selected package); some cases are deferred until after pruning. ([E-STK-PLAN-165](/kb/rules/e-stk-plan-2/#e-stk-plan-165))
- Rows whose tracking package (selected or rejected) is already on a submitted ledger entry are refused. ([E-STK-PLAN-372](/kb/rules/e-stk-plan-4/#e-stk-plan-372)) Serial text is normalised; mandatory dimensions apply outside cancellation. ([E-STK-PLAN-373](/kb/rules/e-stk-plan-4/#e-stk-plan-373))
- Difference account (checked only under perpetual inventory): required, not a Stock account; for opening entries (or a company with no ledger) not Profit and Loss. ([E-STK-PLAN-193](/kb/rules/e-stk-plan-2/#e-stk-plan-193))
- Opening stock: refuse rows matching existing ledger combinations up to the posting time (earlier openings ignored unless dimensioned). ([E-STK-PLAN-194](/kb/rules/e-stk-plan-2/#e-stk-plan-194))
- A row that fills a dimension field while it has a current balance and no batch is refused. ([E-STK-PLAN-157](/kb/rules/e-stk-plan-2/#e-stk-plan-157))
- Capacity: movement = counted - current. ([E-STK-PLAN-183](/kb/rules/e-stk-plan-2/#e-stk-plan-183))

#### STK-R-241 Current balance and rate
- Balance and rate come from the last ledger entry to the posting instant; batch items use the batch balance including disabled and expired; serial items return the serials in stock; a batch item with no batch given returns zero. ([E-STK-PLAN-209](/kb/rules/e-stk-plan-2/#e-stk-plan-209), [E-STK-PLAN-210](/kb/rules/e-stk-plan-2/#e-stk-plan-210), [E-STK-PLAN-452](/kb/rules/e-stk-plan-4/#e-stk-plan-452), [E-STK-PLAN-401](/kb/rules/e-stk-plan-4/#e-stk-plan-401))
- Batch rate: Standard Cost rate, else batch ledger rate, or running balance when batch or serial valuation is off; with no rate, the general valuation-rate fallback applies and may refuse. ([E-STK-PLAN-451](/kb/rules/e-stk-plan-4/#e-stk-plan-451))

#### STK-R-242 Current tracking package
- In the specific-selection path the resolved current package sets the current rate and (when non-zero) current quantity; blank rates default from current unless an explicit zero with zero allowed; saving with no current quantity refuses. ([E-STK-PLAN-166](/kb/rules/e-stk-plan-2/#e-stk-plan-166))
- Otherwise a current package is built from stock at the instant (serial -1 each, batch negative balances); serial selections keep only those present; batches use the full balance; legacy rows build one from current serial or batch text. ([E-STK-PLAN-162](/kb/rules/e-stk-plan-2/#e-stk-plan-162), [E-STK-PLAN-167](/kb/rules/e-stk-plan-2/#e-stk-plan-167), [E-STK-PLAN-170](/kb/rules/e-stk-plan-2/#e-stk-plan-170))
- Empty current packages are not saved; from a saved one the row takes its current quantity (absolute total) and current rate (average). ([E-STK-PLAN-168](/kb/rules/e-stk-plan-2/#e-stk-plan-168))
- A new selection that adds no identifiers reuses the current package (removals and quantity changes are ignored); adding one deletes the current link. ([E-STK-PLAN-169](/kb/rules/e-stk-plan-2/#e-stk-plan-169))
- When the row has a current package and quantity but no new one, copy it inward at the entered rate (original rates when blank; a blank quantity is filled from current); a quantity different from the absolute current stock refuses. ([E-STK-PLAN-172](/kb/rules/e-stk-plan-2/#e-stk-plan-172)) A sole batch entry is updated to the row quantity. ([E-STK-PLAN-173](/kb/rules/e-stk-plan-2/#e-stk-plan-173))
- Link repair and magnitude check: difference above 0.01 refused. ([E-STK-PLAN-374](/kb/rules/e-stk-plan-4/#e-stk-plan-374)) Automatic legacy and package creation, with text mismatch refused. ([E-STK-PLAN-375](/kb/rules/e-stk-plan-4/#e-stk-plan-375)) Packages are synchronised with the ledger. ([E-STK-PLAN-156](/kb/rules/e-stk-plan-2/#e-stk-plan-156))

#### STK-R-243 Unchanged rows and difference amount
- Rows with a current package are retained; with only a new package (specific selection outside full mode) the current values are zeroed and compared against zero. ([E-STK-PLAN-174](/kb/rules/e-stk-plan-2/#e-stk-plan-174))
- Without identifiers, look up the balance (with dimensions); when balance, entered quantity, rate and current quantity are all empty, keep a row with value stranded, otherwise drop a standard-cost row without history. ([E-STK-PLAN-175](/kb/rules/e-stk-plan-2/#e-stk-plan-175))
- Such a row is unchanged, and dropped, when the quantity is null or equal to the balance, the rate blank or equal at rate precision (zero is an explicit rate) and the serial text absent or identical; in a changed row a null quantity takes the balance, and a null rate the balance rate when that rate or the stock is non-zero. ([E-STK-PLAN-176](/kb/rules/e-stk-plan-2/#e-stk-plan-176))
- If nothing changed the document is refused; survivors are renumbered. ([E-STK-PLAN-177](/kb/rules/e-stk-plan-2/#e-stk-plan-177))
- Draft difference = sum of round(quantity x rate) - round(current quantity x current rate), using the entered rate including zero or the balance rate when blank. ([E-STK-PLAN-178](/kb/rules/e-stk-plan-2/#e-stk-plan-178))
- On a row with a quantity, a blank rate takes ledger valuation, else a default-currency buying item price divided by factor (no list or date filter), else the item valuation rate. ([E-STK-PLAN-180](/kb/rules/e-stk-plan-2/#e-stk-plan-180))
- Each row: amount = round(quantity x rate); current amount = round(current quantity x current rate); quantity difference rounded at quantity precision; amount difference = amount - current amount, rounded. ([E-STK-PLAN-196](/kb/rules/e-stk-plan-2/#e-stk-plan-196))

#### STK-R-244 Standard cost interaction
- A standard-cost item without a company cost needs a positive opening rate; unequal non-zero rates for one item refuse. ([E-STK-PLAN-163](/kb/rules/e-stk-plan-2/#e-stk-plan-163))
- Where a submitted standard cost exists, a changed rate requires every warehouse with non-zero stock today to be listed. ([E-STK-PLAN-164](/kb/rules/e-stk-plan-2/#e-stk-plan-164))
- Submission inserts a standard cost record per item when the rate differs from the effective one. ([E-STK-PLAN-159](/kb/rules/e-stk-plan-2/#e-stk-plan-159))
- Cancellation cancels records created by this reconciliation with no later stock activity; ones with activity stay. ([E-STK-PLAN-160](/kb/rules/e-stk-plan-2/#e-stk-plan-160), [E-STK-PLAN-390](/kb/rules/e-stk-plan-4/#e-stk-plan-390))

#### STK-R-245 Posting
- Ordinary rows: read the previous entry; blank quantity or rate take its values; skip unchanged (exact comparison); a non-zero quantity needs a rate unless zero is allowed. ([E-STK-PLAN-184](/kb/rules/e-stk-plan-2/#e-stk-plan-184), [E-STK-PLAN-185](/kb/rules/e-stk-plan-2/#e-stk-plan-185))
- Untracked-row entries carry movement 0 with balance after = rounded counted quantity unless batch or dimension conditions apply. ([E-STK-PLAN-189](/kb/rules/e-stk-plan-2/#e-stk-plan-189), [E-STK-PLAN-450](/kb/rules/e-stk-plan-4/#e-stk-plan-450))
- Tracked rows: remove current holding at current rate, then receive the counted quantity at entered rate; zero count only removes. ([E-STK-PLAN-188](/kb/rules/e-stk-plan-2/#e-stk-plan-188))
- All-empty rows: write off stranded value only when the balance quantity is zero and the rounded value is non-zero. ([E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187))
- Negative stock follows the caller flag or the setting; no entry produced on submit refuses. ([E-STK-PLAN-186](/kb/rules/e-stk-plan-2/#e-stk-plan-186))
- Submission then checks batch shortages, posts accounts and requests reposting. ([E-STK-PLAN-158](/kb/rules/e-stk-plan-2/#e-stk-plan-158))
- Cancellation builds reversal entries for every row (write-off rows with no movement) and reverses them. ([E-STK-PLAN-190](/kb/rules/e-stk-plan-2/#e-stk-plan-190), [E-STK-PLAN-161](/kb/rules/e-stk-plan-2/#e-stk-plan-161)) A serial merge helper exists but is never switched on. ([E-STK-PLAN-191](/kb/rules/e-stk-plan-2/#e-stk-plan-191))
- Reservations block submit and cancel when a changed row's item and warehouse have open reservations (items and warehouses filtered independently; any change above 1e-9 for adjustment entries). ([E-STK-PLAN-182](/kb/rules/e-stk-plan-2/#e-stk-plan-182)) With stock reservation enabled, a batch the voucher nets outward may not drop below its reserved quantity at any later moment. ([E-STK-PLAN-218](/kb/rules/e-stk-plan-2/#e-stk-plan-218))
- An untracked item row carrying a tracking package is refused. ([E-STK-PLAN-184](/kb/rules/e-stk-plan-2/#e-stk-plan-184))
- After posting, bundle links and batch numbers are cleared on cancel; packages are marked cancelled. ([E-STK-PLAN-391](/kb/rules/e-stk-plan-4/#e-stk-plan-391))

#### STK-R-246 Batch replay check
On submit, after stock is posted, replay batch history around each current package instant; any rounded negative balance refuses unless the batch or the setting allows negative batch stock. ([E-STK-PLAN-393](/kb/rules/e-stk-plan-4/#e-stk-plan-393), [E-STK-PLAN-394](/kb/rules/e-stk-plan-4/#e-stk-plan-394))

#### STK-R-247 Accounting
- Accounting rows come from the ledger per row: inventory debit = round(value change) against the difference account, opening flag only for opening stock; cost center required (under perpetual inventory). ([E-STK-PLAN-376](/kb/rules/e-stk-plan-4/#e-stk-plan-376), [E-STK-PLAN-192](/kb/rules/e-stk-plan-2/#e-stk-plan-192))
- Item-wise or warehouse inventory account resolution, with parent and company fallbacks; no resolvable account refuses. ([E-STK-PLAN-377](/kb/rules/e-stk-plan-4/#e-stk-plan-377))
- Added stock expense pair when the setting is on, outside opening. ([E-STK-PLAN-378](/kb/rules/e-stk-plan-4/#e-stk-plan-378))
- Line currency, fiscal year and dimensions; the reconciliation carries no document currency, so a foreign-currency inventory or difference account fails the account currency check. ([E-STK-PLAN-379](/kb/rules/e-stk-plan-4/#e-stk-plan-379))
- Cancellation cancels the exchange journal outside reposting and rebuilds reversal. ([E-STK-PLAN-453](/kb/rules/e-stk-plan-4/#e-stk-plan-453), [E-STK-PLAN-192](/kb/rules/e-stk-plan-2/#e-stk-plan-192))
- Reposting recomputes each row's amounts from the ledger (amount - ledger value change = current amount); write-off rows use stock value before their entry; header difference = sum of ledger value changes. ([E-STK-PLAN-197](/kb/rules/e-stk-plan-2/#e-stk-plan-197), [E-STK-PLAN-198](/kb/rules/e-stk-plan-2/#e-stk-plan-198), [E-STK-PLAN-199](/kb/rules/e-stk-plan-2/#e-stk-plan-199))
- A ledger entry without id refreshes reconciliation figures before rating. ([E-STK-PLAN-408](/kb/rules/e-stk-plan-4/#e-stk-plan-408)) Repost request granularity follows the item-based setting. ([E-STK-PLAN-217](/kb/rules/e-stk-plan-2/#e-stk-plan-217))

#### STK-R-248 Adjustment entries (from valuation comparison)
- Require a comparison origin and expense account; compare the expected plan (sorted batches, serials, quantity to 6 places, rates at first row precision), regenerate on difference; reservations are checked only on submit. ([E-STK-PLAN-154](/kb/rules/e-stk-plan-2/#e-stk-plan-154))
- Plan: replay ledger per item and warehouse; already correct (and then refused) when both quantity and value gaps are strictly below tolerance (10^-precision) ([E-STK-PLAN-397](/kb/rules/e-stk-plan-4/#e-stk-plan-397)); layers from standard rate, queue or pool rate; identified serials and batches listed; negative layers, serials issued before receipt or batches below minus the tolerance invalidate. ([E-STK-PLAN-398](/kb/rules/e-stk-plan-4/#e-stk-plan-398), [E-STK-PLAN-399](/kb/rules/e-stk-plan-4/#e-stk-plan-399))
- Consume lots into rows per layer. ([E-STK-PLAN-400](/kb/rules/e-stk-plan-4/#e-stk-plan-400))
- Display: previous quantity, amount and rate on the first row of each group only; differences rounded. ([E-STK-PLAN-155](/kb/rules/e-stk-plan-2/#e-stk-plan-155))
- Posting: prime negative and value-carrying lots (value-carrying ones not under Moving Average with batch valuation disabled), remove prior holdings, rebuild at entered rates; verify balance within 0.000001 quantity and 0.01 x (rows + 1) value. ([E-STK-PLAN-214](/kb/rules/e-stk-plan-2/#e-stk-plan-214), [E-STK-PLAN-215](/kb/rules/e-stk-plan-2/#e-stk-plan-215))
- Cancellation reverses the entries in reverse order. ([E-STK-PLAN-216](/kb/rules/e-stk-plan-2/#e-stk-plan-216))

#### STK-R-249 Large documents
More than 100 rows: submission is queued after a permission check and draft save; cancellation is queued without them. ([E-STK-PLAN-201](/kb/rules/e-stk-plan-2/#e-stk-plan-201), [E-STK-PLAN-202](/kb/rules/e-stk-plan-2/#e-stk-plan-202))

On the form, blank inputs take current values; amounts and differences round as above; serial text sets quantity to the line count. ([E-STK-PLAN-320](/kb/rules/e-stk-plan-3/#e-stk-plan-320))

## 4. Requirements (continued): stock reservation

A reservation sets stock aside for a voucher line (sales order, work order, production plan, subcontracting order or subcontracting inward order). The reservation record carries reserved, delivered, transferred and consumed quantities.

### 4.35 Stock reservation

#### STK-R-260 Entry validation
- Delivered, consumed and transferred start at 0; amendments are refused; mandatory fields in fixed order (zero counts as missing). ([E-STK-PLAN-219](/kb/rules/e-stk-plan-2/#e-stk-plan-219))
- Every voucher must be submitted; sales order reservations also require the setting and a line or component of that order for the item. ([E-STK-PLAN-220](/kb/rules/e-stk-plan-2/#e-stk-plan-220))
- Warehouse must be a leaf, enabled, of the company; whole-number units. ([E-STK-PLAN-221](/kb/rules/e-stk-plan-2/#e-stk-plan-221))
- Submit, cancel and edit effects: voucher line total, pick list row total (not on edit), status, warehouse reserved stock; cancellation also returns used quantity to the source reservations. ([E-STK-PLAN-223](/kb/rules/e-stk-plan-2/#e-stk-plan-223), [E-STK-PLAN-236](/kb/rules/e-stk-plan-2/#e-stk-plan-236), [E-STK-PLAN-237](/kb/rules/e-stk-plan-2/#e-stk-plan-237), [E-STK-PLAN-238](/kb/rules/e-stk-plan-2/#e-stk-plan-238))
- Cancellation is refused while a Closed reservation sourced from a purchase receipt has the same source document number ([E-STK-PLAN-224](/kb/rules/e-stk-plan-2/#e-stk-plan-224)) and for used work order or subcontracting reservations unless the order is cancelled, a work order is closed, or the source stock entry is cancelled. ([E-STK-PLAN-225](/kb/rules/e-stk-plan-2/#e-stk-plan-225))
- Edit after submit refused when partly or fully delivered, from a pick list, or tracking rows changed after use. ([E-STK-PLAN-240](/kb/rules/e-stk-plan-2/#e-stk-plan-240))

#### STK-R-261 Availability and allowed quantity
- Free = ledger balance - open reservations of the item and warehouse (only when balance non-zero; may be negative). ([E-STK-PLAN-248](/kb/rules/e-stk-plan-3/#e-stk-plan-248))
- Allowed = min(free, voucher quantity - delivered - held by others), each rounded; packed components scale deliveries; work order usage and source caps apply. ([E-STK-PLAN-241](/kb/rules/e-stk-plan-3/#e-stk-plan-241), [E-STK-PLAN-243](/kb/rules/e-stk-plan-3/#e-stk-plan-243), [E-STK-PLAN-244](/kb/rules/e-stk-plan-3/#e-stk-plan-244), [E-STK-PLAN-245](/kb/rules/e-stk-plan-3/#e-stk-plan-245), [E-STK-PLAN-256](/kb/rules/e-stk-plan-3/#e-stk-plan-256))
- Sales orders, outside submission: allowed at or below zero cancels an existing entry or refuses a new one; a quantity above allowed or at or below delivered refuses. ([E-STK-PLAN-242](/kb/rules/e-stk-plan-3/#e-stk-plan-242))

#### STK-R-262 Serial and batch reservations
- Without source, production reservations check the quantity ceiling even without tracking rows; those with a source skip tracking validation. ([E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232))
- Serial-and-batch mode, serialised: serials must be free, unique, quantity 1. ([E-STK-PLAN-233](/kb/rules/e-stk-plan-2/#e-stk-plan-233), [E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250))
- Batch: disabled or empty batches refuse; over-ask is cut when partial reservation is allowed; no repeats. ([E-STK-PLAN-234](/kb/rules/e-stk-plan-2/#e-stk-plan-234), [E-STK-PLAN-249](/kb/rules/e-stk-plan-3/#e-stk-plan-249), [E-STK-PLAN-457](/kb/rules/e-stk-plan-4/#e-stk-plan-457))
- Sum of rows must be non-zero; for work and subcontracting orders validation then ends; otherwise it is checked against allowed (not for inward orders) and becomes the reserved quantity. ([E-STK-PLAN-235](/kb/rules/e-stk-plan-2/#e-stk-plan-235))

#### STK-R-263 Status
Explicit status kept; Cancelled; Draft; with transfer: Partially Used or Closed; delivered + consumed reaching reserved: Delivered; partial delivery or consumption: Partially Delivered or Partially Used; reserved >= voucher: Reserved; else Partially Reserved. ([E-STK-PLAN-239](/kb/rules/e-stk-plan-2/#e-stk-plan-239))

#### STK-R-264 Creating reservations for sales orders
1. A group header warehouse on submission creates nothing; else refuse when disabled or not a sales order. ([E-STK-PLAN-279](/kb/rules/e-stk-plan-3/#e-stk-plan-279))
2. Explicit selections copy the line with warehouse and requested quantity (converted unless from pick list or receipt); foreign lines refuse. ([E-STK-PLAN-280](/kb/rules/e-stk-plan-3/#e-stk-plan-280))
3. Skip rows without the reserve flag; refuse if picked and undelivered quantity exists (unless from the pick list); non-stock items are unflagged. ([E-STK-PLAN-281](/kb/rules/e-stk-plan-3/#e-stk-plan-281), [E-STK-PLAN-253](/kb/rules/e-stk-plan-3/#e-stk-plan-253), [E-STK-PLAN-252](/kb/rules/e-stk-plan-3/#e-stk-plan-252))
4. Unreserved = stock quantity - delivered x factor - reserved (components scaled); skip group warehouses and non-positive values; cap by free stock and request; cut to whole sales units (receipts may round up within limits); partial only when enabled. Repeated order rows in one request do not see each other's entries; an excess is refused at submission. ([E-STK-PLAN-282](/kb/rules/e-stk-plan-3/#e-stk-plan-282), [E-STK-PLAN-283](/kb/rules/e-stk-plan-3/#e-stk-plan-283), [E-STK-PLAN-265](/kb/rules/e-stk-plan-3/#e-stk-plan-265), [E-STK-PLAN-460](/kb/rules/e-stk-plan-4/#e-stk-plan-460))
5. One entry per row, saved and submitted; any refusal aborts the call. ([E-STK-PLAN-284](/kb/rules/e-stk-plan-3/#e-stk-plan-284))
6. Supplied packages fill tracking rows in order, topping up with available serials (no guaranteed order) or batches (batch creation order). ([E-STK-PLAN-285](/kb/rules/e-stk-plan-3/#e-stk-plan-285), [E-STK-PLAN-286](/kb/rules/e-stk-plan-3/#e-stk-plan-286), [E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250), [E-STK-PLAN-287](/kb/rules/e-stk-plan-3/#e-stk-plan-287))

#### STK-R-265 Creating reservations from other documents
- Rows from the document or selection; skip rows without quantity or free stock; reserve min(requirement, free), skipping a short row when partial reservation is off; a work order row needs a warehouse unless transfer is skipped and material comes from work in progress. ([E-STK-PLAN-269](/kb/rules/e-stk-plan-3/#e-stk-plan-269))
- Each accepted row creates a reservation with item, voucher and origin fields; rows with packages use tracking rows. ([E-STK-PLAN-270](/kb/rules/e-stk-plan-3/#e-stk-plan-270), [E-STK-PLAN-271](/kb/rules/e-stk-plan-3/#e-stk-plan-271))
- Destination demand = required - transferred (work order) or required (subcontracting) minus reserved. ([E-STK-PLAN-278](/kb/rules/e-stk-plan-3/#e-stk-plan-278))

#### STK-R-266 Transfer of reservations
When stock moves from one reserving voucher to another (nothing happens unless the source has open reservations), source quantity not yet delivered is offered to destination rows of the same item and warehouse ([E-STK-PLAN-272](/kb/rules/e-stk-plan-3/#e-stk-plan-272), [E-STK-PLAN-273](/kb/rules/e-stk-plan-3/#e-stk-plan-273)); new entries copy destination and origin, quantities equal the take; serial or batch child rows follow ([E-STK-PLAN-276](/kb/rules/e-stk-plan-3/#e-stk-plan-276)); source delivered quantity is raised with status Closed or Reserved ([E-STK-PLAN-275](/kb/rules/e-stk-plan-3/#e-stk-plan-275)); uncovered destination pairs are reserved from free stock (a partly covered pair is not topped up). ([E-STK-PLAN-274](/kb/rules/e-stk-plan-3/#e-stk-plan-274))

#### STK-R-267 Delivery, release and return of quantities
- Delivery and return move quantity on tracking rows: delivering oldest first, releasing newest first; serial rows move whole; batch rows take the minimum of open, remaining batch and parent limit. ([E-STK-PLAN-290](/kb/rules/e-stk-plan-3/#e-stk-plan-290), [E-STK-PLAN-291](/kb/rules/e-stk-plan-3/#e-stk-plan-291), [E-STK-PLAN-292](/kb/rules/e-stk-plan-3/#e-stk-plan-292), [E-STK-PLAN-263](/kb/rules/e-stk-plan-3/#e-stk-plan-263), [E-STK-PLAN-264](/kb/rules/e-stk-plan-3/#e-stk-plan-264), [E-STK-PLAN-458](/kb/rules/e-stk-plan-4/#e-stk-plan-458))
- Cancel or release: collect undelivered serials and batch amounts and return them to the source reservations ([E-STK-PLAN-226](/kb/rules/e-stk-plan-2/#e-stk-plan-226), [E-STK-PLAN-230](/kb/rules/e-stk-plan-2/#e-stk-plan-230)); sources are recounted, tracked first, the rest spread oldest first ([E-STK-PLAN-227](/kb/rules/e-stk-plan-2/#e-stk-plan-227), [E-STK-PLAN-228](/kb/rules/e-stk-plan-2/#e-stk-plan-228)); cancelled usage rematches rows. ([E-STK-PLAN-229](/kb/rules/e-stk-plan-2/#e-stk-plan-229), [E-STK-PLAN-246](/kb/rules/e-stk-plan-3/#e-stk-plan-246))
- Bulk cancellation by document, origin or explicit list; refusals stop the whole request. ([E-STK-PLAN-288](/kb/rules/e-stk-plan-3/#e-stk-plan-288), [E-STK-PLAN-268](/kb/rules/e-stk-plan-3/#e-stk-plan-268))
- Open quantities per voucher or detail: reserved - delivered - transferred - consumed (some variants omit consumption, or both transfers and consumption). ([E-STK-PLAN-251](/kb/rules/e-stk-plan-3/#e-stk-plan-251), [E-STK-PLAN-252](/kb/rules/e-stk-plan-3/#e-stk-plan-252), [E-STK-PLAN-255](/kb/rules/e-stk-plan-3/#e-stk-plan-255), [E-STK-PLAN-256](/kb/rules/e-stk-plan-3/#e-stk-plan-256), [E-STK-PLAN-261](/kb/rules/e-stk-plan-3/#e-stk-plan-261), [E-STK-PLAN-266](/kb/rules/e-stk-plan-3/#e-stk-plan-266), [E-STK-PLAN-259](/kb/rules/e-stk-plan-3/#e-stk-plan-259))

#### STK-R-268 Reserved stock in other flows
The sales order, plan, work order and subcontracting order forms list open reservations and release selected ones; the reserve dialogues precheck positive remaining quantities. ([E-STK-PLAN-323](/kb/rules/e-stk-plan-3/#e-stk-plan-323), [E-STK-PLAN-325](/kb/rules/e-stk-plan-3/#e-stk-plan-325), [E-STK-PLAN-328](/kb/rules/e-stk-plan-3/#e-stk-plan-328), [E-STK-PLAN-329](/kb/rules/e-stk-plan-3/#e-stk-plan-329), [E-STK-PLAN-462](/kb/rules/e-stk-plan-4/#e-stk-plan-462))

### 4.36 Shared behaviour used by these documents

#### STK-R-269 Common stock controls
- Before processing, submission and cancellation of stock-updating documents (point-of-sale invoices exempt) lock the stock balances of all item and warehouse pairs, in name order (wait limit configurable, default 600 s). ([E-STK-PLAN-407](/kb/rules/e-stk-plan-4/#e-stk-plan-407))
- Automatic batch selection: positive, enabled, unexpired, net of reservations and POS holds, by picking rule, summed per batch. ([E-STK-PLAN-457](/kb/rules/e-stk-plan-4/#e-stk-plan-457), [E-STK-PLAN-445](/kb/rules/e-stk-plan-4/#e-stk-plan-445))
- Point-of-sale holds: unconsolidated invoices' serials less returns (none at all when no row has a tracking package). ([E-STK-PLAN-404](/kb/rules/e-stk-plan-4/#e-stk-plan-404))
- Cumulative progress targets are recomputed from submitted rows without rounding. ([E-STK-PLAN-412](/kb/rules/e-stk-plan-4/#e-stk-plan-412))

## 4. Requirements (continued): stock views and return charges

Most of these rules describe read-only screens (item stock dashboard, capacity dashboard, valuation explorer); they are included so the figures shown can be rebuilt.

### 4.37 Stock dashboards and quick moves

#### STK-R-300 Item lookup form
Warehouse and date are required before an item or barcode lookup ([E-STK-REST-005](/kb/rules/e-stk-rest-1/#e-stk-rest-005), [E-STK-REST-006](/kb/rules/e-stk-rest-1/#e-stk-rest-006)); a barcode takes precedence, unknown barcodes and items outside permissions refuse ([E-STK-REST-075](/kb/rules/e-stk-rest-1/#e-stk-rest-075)); stock is summed over leaf warehouses, each taken as the balance after its latest entry on or before the date ([E-STK-REST-077](/kb/rules/e-stk-rest-1/#e-stk-rest-077)); a group warehouse expands to its leaves ([E-STK-REST-078](/kb/rules/e-stk-rest-1/#e-stk-rest-078)); the form is never saved and offers the balance report. ([E-STK-REST-007](/kb/rules/e-stk-rest-1/#e-stk-rest-007))

#### STK-R-301 Item stock dashboard
- Sort field and direction are whitelisted (default actual quantity, descending). ([E-STK-REST-062](/kb/rules/e-stk-rest-1/#e-stk-rest-062))
- Quantities rounded to float precision (valuation rate and reserved stock not rounded); batch or serial items cannot use quick entry. ([E-STK-REST-065](/kb/rules/e-stk-rest-1/#e-stk-rest-065))
- Pending = max(projected + reserved + reserved for production + reserved for subcontract - actual, 0); total reserved and bar scale as defined. ([E-STK-REST-011](/kb/rules/e-stk-rest-1/#e-stk-rest-011))
- Quick move or add: quantity above zero, a move limited to available quantity, source differs from target; creates a stock entry. ([E-STK-REST-013](/kb/rules/e-stk-rest-1/#e-stk-rest-013))
- Reserved stock = reserved - delivered - transferred - consumed, summed over submitted reservation entries not Closed or Delivered whose delivered quantity is below the reserved one. With no float precision set, quantities round to whole numbers. ([E-STK-REST-065](/kb/rules/e-stk-rest-1/#e-stk-rest-065))

#### STK-R-302 Capacity dashboard
Pages of rules; occupancy = balance / capacity x 100 rounded to 0, not capped; a zero capacity is not guarded. ([E-STK-REST-070](/kb/rules/e-stk-rest-1/#e-stk-rest-070))
- Balance = quantity after the latest uncancelled ledger entry of the item and warehouse posted up to now, else 0. ([E-STK-REST-070](/kb/rules/e-stk-rest-1/#e-stk-rest-070))

### 4.38 Return charges and reposting actions

#### STK-R-303 Actual valuation charges on returns
For a purchase receipt, or a document that updates stock, that is a return (with a return-against document) and has an Actual charge in a valuation category, recompute only when every line links to its original. ([E-STK-REST-079](/kb/rules/e-stk-rest-1/#e-stk-rest-079)) Take original charges by account and description, spread each base charge by net amount (by chargeable quantity when the net amounts total 0) over original rows (all coded rows, or only stock and asset items when full allocation to stock items is set); charges match in row order, each used once, and a return charge with no match is unchanged ([E-STK-REST-080](/kb/rules/e-stk-rest-1/#e-stk-rest-080), [E-STK-REST-082](/kb/rules/e-stk-rest-1/#e-stk-rest-082)), collect returned quantities per original row (accepted and rejected apart) ([E-STK-REST-081](/kb/rules/e-stk-rest-1/#e-stk-rest-081)), share = row charge x returned / carried (returned includes rejected only when rejected quantity is billed; rejected-only rows use rejected quantities) ([E-STK-REST-083](/kb/rules/e-stk-rest-1/#e-stk-rest-083)); new charge = minus the share / conversion rate, rounded. ([E-STK-REST-080](/kb/rules/e-stk-rest-1/#e-stk-rest-080))
- The recalculation runs on every validation except an update after submit, so a matched amount typed by the user is overwritten. ([E-STK-REST-079](/kb/rules/e-stk-rest-1/#e-stk-rest-079))
- Original shares are rounded, the last row with a basis taking the remainder; fixed-asset rows count with stock items only on purchase orders, receipts and invoices. ([E-STK-REST-082](/kb/rules/e-stk-rest-1/#e-stk-rest-082))
- Wherever an Actual valuation charge is spread by net amount (receipt or invoice rows, the capitalised amount in the ledger, the original rows here) and the net amounts total 0, rows are weighted by quantity. On a purchase receipt that is not an internal transfer, with valuation of rejected material switched on, a row with no accepted quantity is weighted by rejected quantity; when the spread document is itself a return, such a row gets no weight if its original row accepted quantity or carried no item charge. ([E-STK-REST-159](/kb/rules/e-stk-rest-2/#e-stk-rest-159))

#### STK-R-304 Repost from a ledger entry
Refuse missing or cancelled entries; need read access and create permission; submit an item and warehouse repost from that entry. ([E-STK-REST-087](/kb/rules/e-stk-rest-1/#e-stk-rest-087))
- Read access covers the ledger, item and warehouse, and the repost also needs write permission on the warehouse to set its company. It does not check that the entry has a problem or that a repost is already queued. ([E-STK-REST-087](/kb/rules/e-stk-rest-1/#e-stk-rest-087))

### 4.39 Valuation explorer (read-only)

#### STK-R-310 Inputs and focus
Without batch or serial there is no focus; batch wins; it must belong to the item and be readable; ignored if the item is not valued that way. ([E-STK-REST-091](/kb/rules/e-stk-rest-1/#e-stk-rest-091)) Bounding entry names must belong to the pair (a cancelled entry is accepted). ([E-STK-REST-094](/kb/rules/e-stk-rest-1/#e-stk-rest-094)) Loads discard stale answers and show retry on failure. ([E-STK-REST-026](/kb/rules/e-stk-rest-1/#e-stk-rest-026))

#### STK-R-311 Entries and balances
- Balance after a row: quantity, value, rate; lots parsed only for FIFO and LIFO; empty lots dropped. ([E-STK-REST-097](/kb/rules/e-stk-rest-1/#e-stk-rest-097))
- Each entry: before and after balances; rate = incoming rate, or |value change| / quantity outward. ([E-STK-REST-098](/kb/rules/e-stk-rest-1/#e-stk-rest-098))
- Type: reconciliation (not an adjustment entry), revaluation (no quantity), in or out. ([E-STK-REST-099](/kb/rules/e-stk-rest-1/#e-stk-rest-099))
- Rates used and added are netted per rate. ([E-STK-REST-100](/kb/rules/e-stk-rest-1/#e-stk-rest-100))
- Original rate = total value / total quantity per voucher and direction. ([E-STK-REST-102](/kb/rules/e-stk-rest-1/#e-stk-rest-102))
- Replay method is the item method for pooled items only. ([E-STK-REST-090](/kb/rules/e-stk-rest-1/#e-stk-rest-090))
- Per unit flags: difference below 0.005 is equal. ([E-STK-REST-039](/kb/rules/e-stk-rest-1/#e-stk-rest-039), [E-STK-REST-040](/kb/rules/e-stk-rest-1/#e-stk-rest-040), [E-STK-REST-046](/kb/rules/e-stk-rest-1/#e-stk-rest-046), [E-STK-REST-056](/kb/rules/e-stk-rest-1/#e-stk-rest-056))

#### STK-R-312 Repost status and late entries
Pending if a repost is queued or running, failed if the latest finished one failed. ([E-STK-REST-103](/kb/rules/e-stk-rest-1/#e-stk-rest-103)) Window entries record entry time and how many later entries existed; candidates are added or cancelled changes with earlier posting times ([E-STK-REST-106](/kb/rules/e-stk-rest-1/#e-stk-rest-106), [E-STK-REST-108](/kb/rules/e-stk-rest-1/#e-stk-rest-108), [E-STK-REST-110](/kb/rules/e-stk-rest-1/#e-stk-rest-110)); changed entries await recalculation while modified before the latest change; replay for Moving Average, FIFO and LIFO only. ([E-STK-REST-107](/kb/rules/e-stk-rest-1/#e-stk-rest-107)) Nothing is replayed when the span exceeds 2000 rows ([E-STK-REST-111](/kb/rules/e-stk-rest-1/#e-stk-rest-111)), using rows that existed then ([E-STK-REST-113](/kb/rules/e-stk-rest-1/#e-stk-rest-113), [E-STK-REST-114](/kb/rules/e-stk-rest-1/#e-stk-rest-114)); reconciliations (other than adjustment entries) reset, value-only rows spread value over held quantity (moving average; the queue methods ignore them), receipts add, issues remove, returns use the return rate. ([E-STK-REST-116](/kb/rules/e-stk-rest-1/#e-stk-rest-116), [E-STK-REST-117](/kb/rules/e-stk-rest-1/#e-stk-rest-117), [E-STK-REST-118](/kb/rules/e-stk-rest-1/#e-stk-rest-118), [E-STK-REST-119](/kb/rules/e-stk-rest-1/#e-stk-rest-119))
- In the replay, uncancelled rows not modified after the target entry was created only resynchronise to their stored balance; other rows are re-applied, and earlier returns among them leave at the book rate. ([E-STK-REST-114](/kb/rules/e-stk-rest-1/#e-stk-rest-114))

#### STK-R-313 Ledger consistency checks
On views without a batch or serial focus, each row is compared with the previous one. Quantity checks use float precision (else 3); money checks flag a difference of 1 or more ([E-STK-REST-121](/kb/rules/e-stk-rest-2/#e-stk-rest-121), [E-STK-REST-120](/kb/rules/e-stk-rest-1/#e-stk-rest-120)); quantity balance ([E-STK-REST-122](/kb/rules/e-stk-rest-2/#e-stk-rest-122)); value and rate x quantity ([E-STK-REST-123](/kb/rules/e-stk-rest-2/#e-stk-rest-123)); pooled queue totals ([E-STK-REST-124](/kb/rules/e-stk-rest-2/#e-stk-rest-124)); moving average outgoing rate ([E-STK-REST-125](/kb/rules/e-stk-rest-2/#e-stk-rest-125)); rows awaiting recalculation are skipped; only the first bad row of the window is proposed for reposting, and when it is the first row of the window and the row before already fails the rate or lot check, the start moves back over that unbroken run of failing rows. ([E-STK-REST-126](/kb/rules/e-stk-rest-2/#e-stk-rest-126))
- Exempt: reconciliations without a tracking package that are not adjustment entries (quantity check); returns, quantity resets, adjustment entries and rows with no stock before them (outgoing rate check). Lot totals are checked only for FIFO and LIFO rows without a package; lot and outgoing rate checks apply only to items not valued by batch or serial number. ([E-STK-REST-122](/kb/rules/e-stk-rest-2/#e-stk-rest-122), [E-STK-REST-124](/kb/rules/e-stk-rest-2/#e-stk-rest-124), [E-STK-REST-125](/kb/rules/e-stk-rest-2/#e-stk-rest-125))

#### STK-R-314 Parts by batch and serial
- Per entry under focus, figures come from its first part ([E-STK-REST-104](/kb/rules/e-stk-rest-1/#e-stk-rest-104)); opening balance from the first entry and focus totals from the last ([E-STK-REST-105](/kb/rules/e-stk-rest-1/#e-stk-rest-105)).
- Old-style lines split by serial with equal value share; consulted only if the earliest-created ledger row of the item and warehouse is old style. ([E-STK-REST-129](/kb/rules/e-stk-rest-2/#e-stk-rest-129), [E-STK-REST-130](/kb/rules/e-stk-rest-2/#e-stk-rest-130))
- Totals per batch and serial from new and old sources; without a name list, near-zero groups of the new-style totals are dropped. ([E-STK-REST-132](/kb/rules/e-stk-rest-2/#e-stk-rest-132), [E-STK-REST-137](/kb/rules/e-stk-rest-2/#e-stk-rest-137), [E-STK-REST-141](/kb/rules/e-stk-rest-2/#e-stk-rest-141))
- Serial rates traced through history for serials with several moves and for up to 200 with no quantity but value left; rate mismatches of at least 0.005 recorded. ([E-STK-REST-142](/kb/rules/e-stk-rest-2/#e-stk-rest-142), [E-STK-REST-144](/kb/rules/e-stk-rest-2/#e-stk-rest-144), [E-STK-REST-145](/kb/rules/e-stk-rest-2/#e-stk-rest-145))
- Batch parts keep running balances and per unit rates. ([E-STK-REST-146](/kb/rules/e-stk-rest-2/#e-stk-rest-146), [E-STK-REST-147](/kb/rules/e-stk-rest-2/#e-stk-rest-147))
- Item kind: shared, own or mixed batch valuation ([E-STK-REST-150](/kb/rules/e-stk-rest-2/#e-stk-rest-150)); a gap between ledger value and parts of at least 1 is reported with the top 5 causes ([E-STK-REST-152](/kb/rules/e-stk-rest-2/#e-stk-rest-152)); returns are flagged (purchase receipt and invoice, delivery note and sales invoice sources only). ([E-STK-REST-154](/kb/rules/e-stk-rest-2/#e-stk-rest-154))
- A serial with one move and positive quantity is held at its total value; reported rate mismatches come only from the history trace. ([E-STK-REST-142](/kb/rules/e-stk-rest-2/#e-stk-rest-142))

## 4. Requirements (continued): subcontracting

A job worker processes material the company supplies (outward subcontracting), or the company processes material a customer supplies (inward subcontracting).

### 4.40 Subcontracting bills of materials and service conversion

#### STK-R-400 Subcontracting BOM
Save checks in order: finished good (enabled stock item flagged subcontracted with default BOM), BOM (for the item or template, active and submitted while active), service item (enabled non-stock), both quantities above zero, one active record per finished good; conversion factor = service quantity / finished quantity, unrounded. ([E-SUBCON-107](/kb/rules/e-subcon-1/#e-subcon-107), [E-SUBCON-108](/kb/rules/e-subcon-1/#e-subcon-108), [E-SUBCON-109](/kb/rules/e-subcon-1/#e-subcon-109), [E-SUBCON-110](/kb/rules/e-subcon-1/#e-subcon-110), [E-SUBCON-111](/kb/rules/e-subcon-1/#e-subcon-111), [E-SUBCON-112](/kb/rules/e-subcon-1/#e-subcon-112)) BOM search is limited to the finished good and template ([E-SUBCON-114](/kb/rules/e-subcon-1/#e-subcon-114)); the pickers filter accordingly. ([E-SUBCON-099](/kb/rules/e-subcon-1/#e-subcon-099))

#### STK-R-401 Service and finished-good quantity conversion
On subcontracted documents, for rows whose item is the service item of the finished good's active subcontracting BOM, when exactly one of service quantity and finished quantity changed, recompute the other from the BOM ratio (rounded at field precision first); both or neither changed: keep. A changed finished good with unchanged service quantity counts as a finished-side change. Rows in another unit than the service unit are untouched. ([E-SUBCON-118](/kb/rules/e-subcon-1/#e-subcon-118), [E-SUBCON-119](/kb/rules/e-subcon-1/#e-subcon-119)) Line-quantity changes and removals are mirrored to the service line: order ([E-SUBCON-059](/kb/rules/e-subcon-1/#e-subcon-059), [E-SUBCON-060](/kb/rules/e-subcon-1/#e-subcon-060)), inward order by position ([E-SUBCON-091](/kb/rules/e-subcon-1/#e-subcon-091), [E-SUBCON-092](/kb/rules/e-subcon-1/#e-subcon-092)).
- The inward order mirroring sets the service finished quantity and quantity (line quantity x sales row quantity / sales finished quantity) but does not recompute the service amount. ([E-SUBCON-091](/kb/rules/e-subcon-1/#e-subcon-091))

### 4.41 Outward subcontracting order

#### STK-R-405 Order validation
Before validation the line factor = purchase order quantity / finished quantity ([E-SUBCON-155](/kb/rules/e-subcon-2/#e-subcon-155)); shared subcontracting checks, then whole units (disabled units refused), purchase order (subcontracted, current flow, submitted, open, not exactly 100% received) ([E-SUBCON-158](/kb/rules/e-subcon-2/#e-subcon-158)), service rows, supplier and company, row references and equal service rates ([E-SUBCON-160](/kb/rules/e-subcon-2/#e-subcon-160), [E-SUBCON-161](/kb/rules/e-subcon-2/#e-subcon-161)), supplied warehouses (never the supplier warehouse) ([E-SUBCON-162](/kb/rules/e-subcon-2/#e-subcon-162)), costs (account currency); values computed; previous documents (project equal to a non-empty purchase row project, two lines on one purchase row or a missing row refused, [E-SUBCON-157](/kb/rules/e-subcon-2/#e-subcon-157)) and default warehouses; reservation cleared when stock reservation is off in settings. ([E-SUBCON-156](/kb/rules/e-subcon-2/#e-subcon-156))

#### STK-R-406 Costing of order lines
1. Service rows: keyed by purchase order row; quantity = line quantity x factor, amount = quantity x rate; every line needs one; service items are non-stock. ([E-SUBCON-159](/kb/rules/e-subcon-2/#e-subcon-159))
2. Base values x conversion rate, rounded. ([E-SUBCON-164](/kb/rules/e-subcon-2/#e-subcon-164))
3. Service cost per unit = service base amount / line quantity (0 when zero; the last row wins on duplicates). ([E-SUBCON-165](/kb/rules/e-subcon-2/#e-subcon-165))
4. Material cost per unit = sum(BOM base rate x quantity) / BOM quantity, rounded. ([E-SUBCON-166](/kb/rules/e-subcon-2/#e-subcon-166))
5. Provisional amount = quantity x (material + service), then additional costs, then rate = material + service + additional, amount = quantity x rate, totals. ([E-SUBCON-163](/kb/rules/e-subcon-2/#e-subcon-163), [E-SUBCON-167](/kb/rules/e-subcon-2/#e-subcon-167))
- Material cost always uses the BOM item rows, even when the line includes exploded items. The service quantity, service amount, line rate and line amount are not rounded in these steps. ([E-SUBCON-159](/kb/rules/e-subcon-2/#e-subcon-159), [E-SUBCON-166](/kb/rules/e-subcon-2/#e-subcon-166), [E-SUBCON-167](/kb/rules/e-subcon-2/#e-subcon-167))

#### STK-R-407 Order effects, status and reservations
- Submit and cancel update status and the purchase order subcontracted quantity; submit reserves material. ([E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175)) Subcontracted quantity: full row quantity once finished goods reach it, else the sum of service quantities. ([E-SUBCON-176](/kb/rules/e-subcon-2/#e-subcon-176))
- Status: Cancelled; Open (submitted draft); Completed (received 100 or more) or Partially Received (above 0); else the transfer status Open, Partial Material Transferred or Material Transferred; a Closed order changes status only if the purchase order is not Closed or On Hold, and closing a purchase order closes its submitted subcontracting orders. ([E-SUBCON-172](/kb/rules/e-subcon-2/#e-subcon-172), [E-SUBCON-174](/kb/rules/e-subcon-2/#e-subcon-174))
- Status updates refresh requested, ordered and reserved quantities and release reservations on Closed; stopped or cancelled material requests refuse. ([E-SUBCON-173](/kb/rules/e-subcon-2/#e-subcon-173)) Ordered and subcontract-reserved bin quantities are recalculated. ([E-SUBCON-168](/kb/rules/e-subcon-2/#e-subcon-168), [E-SUBCON-169](/kb/rules/e-subcon-2/#e-subcon-169))
- Reservations (setting): created from reserve warehouses or a transfer entry; without a stock entry source, transferred from the production plan for a line with a sub assembly item when the plan holds more; required - total supplied - held by reservations not made from a stock entry = unreserved; on close, unused ones are cancelled and used ones trimmed to delivered + transferred + consumed. ([E-SUBCON-179](/kb/rules/e-subcon-2/#e-subcon-179), [E-SUBCON-180](/kb/rules/e-subcon-2/#e-subcon-180), [E-SUBCON-181](/kb/rules/e-subcon-2/#e-subcon-181), [E-SUBCON-182](/kb/rules/e-subcon-2/#e-subcon-182), [E-SUBCON-183](/kb/rules/e-subcon-2/#e-subcon-183), [E-SUBCON-177](/kb/rules/e-subcon-2/#e-subcon-177))
- Work orders on job cards receive subcontracted quantity in proportion to required quantity (the amount shared is required material, or total supplied for Closed orders). ([E-SUBCON-185](/kb/rules/e-subcon-2/#e-subcon-185))
- Material request lines and sub assembly items carry into the order; service quantity = purchase row quantity less subcontracted, line quantity = that / factor. ([E-SUBCON-171](/kb/rules/e-subcon-2/#e-subcon-171))
- Form actions: close (below 100% received) and reopen (when Closed), with submit permission, reserve, unreserve, view; transfer material, receive, return components and create receipt depending on status and allowances. ([E-SUBCON-065](/kb/rules/e-subcon-1/#e-subcon-065), [E-SUBCON-066](/kb/rules/e-subcon-1/#e-subcon-066), [E-SUBCON-070](/kb/rules/e-subcon-1/#e-subcon-070), [E-SUBCON-071](/kb/rules/e-subcon-1/#e-subcon-071), [E-SUBCON-072](/kb/rules/e-subcon-1/#e-subcon-072), [E-SUBCON-073](/kb/rules/e-subcon-1/#e-subcon-073))
- Cancelling the order does not by itself cancel its reservation entries. ([E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175))
- The material transfer status does not subtract returned quantities. ([E-SUBCON-174](/kb/rules/e-subcon-2/#e-subcon-174))
- Entries are created only when the order reserves stock. Cancelling them on close needs write permission on the order, also when closing the purchase order triggered it. ([E-SUBCON-179](/kb/rules/e-subcon-2/#e-subcon-179), [E-SUBCON-182](/kb/rules/e-subcon-2/#e-subcon-182))
- Unreserving needs write permission on the order: with no list all its submitted reservation entries are cancelled; with a list exactly the named ones, which the source does not check belong to the order (Design decision: refuse entries of other documents). ([E-SUBCON-316](/kb/rules/e-subcon-3/#e-subcon-316))

### 4.42 Subcontracting receipt: validation

#### STK-R-410 Receipt checks and order of work
Reset supplied rows, posting time; non-returns: inspection, shared purchase order terms (currency, tax, discount) ([E-SUBCON-201](/kb/rules/e-subcon-2/#e-subcon-201), [E-SUBCON-292](/kb/rules/e-subcon-3/#e-subcon-292), [E-SUBCON-293](/kb/rules/e-subcon-3/#e-subcon-293)), cost accounts and repeated order costs; posting date not in the future. ([E-SUBCON-198](/kb/rules/e-subcon-2/#e-subcon-198))
Then: shared item checks, material rows, warehouse company and material valuation, whole units (not secondary), values, secondary items for new documents, previous documents and returns; at submission only, returned material, secondary items and accepted and rejected warehouses. ([E-SUBCON-199](/kb/rules/e-subcon-2/#e-subcon-199)) Every validation, not only submission, also refreshes supplied rows' current stock and expense account defaults, restores their inventory dimensions and checks putaway capacity. ([E-SUBCON-301](/kb/rules/e-subcon-3/#e-subcon-301), [E-SUBCON-219](/kb/rules/e-subcon-2/#e-subcon-219), [E-SUBCON-220](/kb/rules/e-subcon-2/#e-subcon-220), [E-SUBCON-200](/kb/rules/e-subcon-2/#e-subcon-200))
- Closed or On Hold orders refuse non-returns (also cancellation). ([E-SUBCON-204](/kb/rules/e-subcon-2/#e-subcon-204), [E-SUBCON-207](/kb/rules/e-subcon-2/#e-subcon-207), [E-SUBCON-209](/kb/rules/e-subcon-2/#e-subcon-209))
- Accepted and rejected both zero refused (except secondary rows). ([E-SUBCON-215](/kb/rules/e-subcon-2/#e-subcon-215)) At submission, accepted warehouse required for accepted quantity (header fill) and different from rejected. ([E-SUBCON-269](/kb/rules/e-subcon-3/#e-subcon-269))
- Returns need the original supplier warehouse. ([E-SUBCON-202](/kb/rules/e-subcon-2/#e-subcon-202)) Project must match a non-empty project on the order and purchase order rows; a link to a missing row is refused. ([E-SUBCON-203](/kb/rules/e-subcon-2/#e-subcon-203))
- At submission, secondary rows need quantity, no rejected, a finished good row on the receipt. ([E-SUBCON-268](/kb/rules/e-subcon-3/#e-subcon-268))
- Consumed material must be at least the BOM requirement per material across the document (BOM materials x (accepted + rejected + lost) x factor, rounded, skipping alternative-item rows; exploded materials when the line includes them, supplier-sourced ones excluded), checked at submission, unless a return, or consumption is based on transferred material with consumed-quantity validation off. ([E-SUBCON-270](/kb/rules/e-subcon-3/#e-subcon-270), [E-SUBCON-271](/kb/rules/e-subcon-3/#e-subcon-271))
- Pickers restrict warehouses, cost centers, batches, packages. ([E-SUBCON-082](/kb/rules/e-subcon-1/#e-subcon-082), [E-SUBCON-083](/kb/rules/e-subcon-1/#e-subcon-083))
- At submission, rejected quantity needs a rejected warehouse (filled from the header). ([E-SUBCON-199](/kb/rules/e-subcon-2/#e-subcon-199))
- Phantom materials are replaced by their own materials; without exploded items, a job card line counts only the card's materials when its work order uses that BOM. Sufficiency is judged per material across the whole document. ([E-SUBCON-271](/kb/rules/e-subcon-3/#e-subcon-271))

### 4.43 Receipt: quantities, secondary items and costs

#### STK-R-412 Quantities
received = accepted + rejected + process loss on lines with a BOM ([E-SUBCON-217](/kb/rules/e-subcon-2/#e-subcon-217)). Mapping from an order: chosen quantity or ordered - received; BOM process loss deducted (whole units use differences of rounded cumulative loss); amount = whole outstanding x rate. ([E-SUBCON-187](/kb/rules/e-subcon-2/#e-subcon-187), [E-SUBCON-188](/kb/rules/e-subcon-2/#e-subcon-188), [E-SUBCON-189](/kb/rules/e-subcon-2/#e-subcon-189)) Receipt form line reset and dimension retention. ([E-SUBCON-085](/kb/rules/e-subcon-1/#e-subcon-085), [E-SUBCON-086](/kb/rules/e-subcon-1/#e-subcon-086), [E-SUBCON-087](/kb/rules/e-subcon-1/#e-subcon-087), [E-SUBCON-208](/kb/rules/e-subcon-2/#e-subcon-208), [E-SUBCON-220](/kb/rules/e-subcon-2/#e-subcon-220)) Consumption basis BOM with rows present: if any has tracking, keep the rows and refresh rates (non-returns only), else rebuild. ([E-SUBCON-221](/kb/rules/e-subcon-2/#e-subcon-221)) Tracked selection sets quantity = |bundle| / factor, signed on returns. ([E-SUBCON-088](/kb/rules/e-subcon-1/#e-subcon-088), [E-SUBCON-089](/kb/rules/e-subcon-1/#e-subcon-089), [E-SUBCON-090](/kb/rules/e-subcon-1/#e-subcon-090))
- The order must be submitted. Without a chosen list, only lines not fully received are mapped; a Closed order is refused only when the receipt is submitted. ([E-SUBCON-187](/kb/rules/e-subcon-2/#e-subcon-187))
- A rebuilt supplied row keeps its inventory dimensions only if line, materials, batch and serial are unchanged. ([E-SUBCON-220](/kb/rules/e-subcon-2/#e-subcon-220))
- Resetting raw materials also requires the supplier warehouse to belong to the company, zeroes the lines' supplied material cost and assigns no batches automatically to tracked rows. ([E-SUBCON-313](/kb/rules/e-subcon-3/#e-subcon-313))

#### STK-R-413 Secondary items
- Remove old secondary rows and reset the lines' secondary cost; they are rebuilt for lines with a BOM, not for return lines that send back rejected goods. ([E-SUBCON-222](/kb/rules/e-subcon-2/#e-subcon-222), [E-SUBCON-239](/kb/rules/e-subcon-2/#e-subcon-239))
- Quantity = difference of rounded cumulative quantities using handled quantity (minus returned quantity on returns). ([E-SUBCON-234](/kb/rules/e-subcon-2/#e-subcon-234))
- Valuation Rate and Manual rows are priced first and form own cost ([E-SUBCON-233](/kb/rules/e-subcon-2/#e-subcon-233)): manual = base cost / stock quantity ([E-SUBCON-236](/kb/rules/e-subcon-2/#e-subcon-236)); valuation = the item valuation rate in the line or header warehouse as of posting, with item and price fallbacks (refused under perpetual inventory if none; a zero result keeps the stored rate); a new row for which the lookup gives nothing takes base cost / net quantity. ([E-SUBCON-232](/kb/rules/e-subcon-2/#e-subcon-232), [E-SUBCON-237](/kb/rules/e-subcon-2/#e-subcon-237))
- Others take a percentage (non-returns with a net quantity, a BOM and a percentage; else the earlier rate is kept): (material + additional + landed + service) per unit x received - own cost, x allocation % / 100 / quantity. ([E-SUBCON-229](/kb/rules/e-subcon-2/#e-subcon-229), [E-SUBCON-238](/kb/rules/e-subcon-2/#e-subcon-238))
- Returns: matched to original rows; last finished goods take the remainder; rows rounding to nothing are removed; rate is the ledger return rate; cost share taken from the returned receipt including products not returned. ([E-SUBCON-224](/kb/rules/e-subcon-2/#e-subcon-224), [E-SUBCON-225](/kb/rules/e-subcon-2/#e-subcon-225), [E-SUBCON-226](/kb/rules/e-subcon-2/#e-subcon-226), [E-SUBCON-315](/kb/rules/e-subcon-3/#e-subcon-315), [E-SUBCON-228](/kb/rules/e-subcon-2/#e-subcon-228), [E-SUBCON-230](/kb/rules/e-subcon-2/#e-subcon-230), [E-SUBCON-231](/kb/rules/e-subcon-2/#e-subcon-231), [E-SUBCON-261](/kb/rules/e-subcon-3/#e-subcon-261), [E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262))
- A return's secondary rate is 0 when no ledger entry of the returned receipt is found. ([E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262))
- Original rows without a BOM secondary reference are paired by quantity per item; with unequal counts the surplus receipt rows stay unpaired, and BOM rows left without an original are removed from the return. ([E-SUBCON-225](/kb/rules/e-subcon-2/#e-subcon-225), [E-SUBCON-314](/kb/rules/e-subcon-3/#e-subcon-314))

#### STK-R-414 Additional costs
1. Returns derive cost rows from the returned receipt; else rebuild work order rows, share order rows, convert to company currency (rate missing = 1) and spread. ([E-SUBCON-242](/kb/rules/e-subcon-2/#e-subcon-242), [E-SUBCON-258](/kb/rules/e-subcon-3/#e-subcon-258))
2. Spread by quantity or amount with running-total rounding; targeted rows go to their line; refuse non-finished targets, and a zero basis when there is cost to spread; per unit = cost / (accepted + rejected + lost). Amount weights exclude the previous cost share. ([E-SUBCON-241](/kb/rules/e-subcon-2/#e-subcon-241), [E-SUBCON-243](/kb/rules/e-subcon-2/#e-subcon-243), [E-SUBCON-257](/kb/rules/e-subcon-3/#e-subcon-257))
3. Work order costs: rows rebuilt each recalculation keeping chosen accounts ([E-SUBCON-244](/kb/rules/e-subcon-2/#e-subcon-244)); final-operation job cards only ([E-SUBCON-245](/kb/rules/e-subcon-2/#e-subcon-245)); per unit = work order additional cost / work order quantity (rejected quantity excluded), running-total rounding ([E-SUBCON-246](/kb/rules/e-subcon-3/#e-subcon-246)); corrective cost when enabled, amount = corrective cost not yet booked, divisor = larger of pending and this receipt. ([E-SUBCON-247](/kb/rules/e-subcon-3/#e-subcon-247))
4. Order rows: one mapping each ([E-SUBCON-248](/kb/rules/e-subcon-3/#e-subcon-248)); amount = amount left x share ([E-SUBCON-249](/kb/rules/e-subcon-3/#e-subcon-249)); left = order amount - linked receipts - share of unlinked receipts, same sign else 0 ([E-SUBCON-250](/kb/rules/e-subcon-3/#e-subcon-250), [E-SUBCON-251](/kb/rules/e-subcon-3/#e-subcon-251)); share = weighted receipt / weighted pending, at most 1. ([E-SUBCON-252](/kb/rules/e-subcon-3/#e-subcon-252))
5. Returns: returned cost per line proportional to return / original quantity and costing quantity, none from rejected warehouse ([E-SUBCON-253](/kb/rules/e-subcon-3/#e-subcon-253)); shared rows reversed by ratio; rows of unreturned orders stay with the receipt (if other rows can absorb the returned cost); cost rows rebuilt and rounded. ([E-SUBCON-254](/kb/rules/e-subcon-3/#e-subcon-254), [E-SUBCON-255](/kb/rules/e-subcon-3/#e-subcon-255), [E-SUBCON-256](/kb/rules/e-subcon-3/#e-subcon-256))
- On a cost row, the account's currency sets the exchange rate (1 for company currency; otherwise fetched for the posting date when empty or 1, a typed rate is kept) and base amount = amount x rate, rounded. ([E-SUBCON-300](/kb/rules/e-subcon-3/#e-subcon-300))

#### STK-R-415 Line rates and totals
- Consumed rows: amount = consumed x rate (unrounded), material cost per unit = sum / (received or qty). ([E-SUBCON-259](/kb/rules/e-subcon-3/#e-subcon-259), [E-SUBCON-260](/kb/rules/e-subcon-3/#e-subcon-260))
- Line rate = material + service + additional + landed - secondary. ([E-SUBCON-264](/kb/rules/e-subcon-3/#e-subcon-264), [E-SUBCON-265](/kb/rules/e-subcon-3/#e-subcon-265)); on lines with a BOM, gross = received x rate, amount = gross x (100 - percentage) / 100, rate = amount / (qty or rejected). ([E-SUBCON-265](/kb/rules/e-subcon-3/#e-subcon-265))
- Returns inherit service cost (none for returned rejects) and secondary cost ([E-SUBCON-263](/kb/rules/e-subcon-3/#e-subcon-263)); gross restores the load of rejects and losses on accepted goods. ([E-SUBCON-266](/kb/rules/e-subcon-3/#e-subcon-266))
- Total quantity = accepted + rejected; total = sum of amounts. ([E-SUBCON-267](/kb/rules/e-subcon-3/#e-subcon-267))
- Material cost per unit is recalculated only for lines with accepted quantity and consumption; others keep their previous value. ([E-SUBCON-260](/kb/rules/e-subcon-3/#e-subcon-260))

### 4.44 Receipt: posting

#### STK-R-417 Submission and cancellation
Submit: closed-order refusal (non-returns), BOM quantities, order received quantities and status (without bin refresh), return and legacy packages, returned serials, reservations, stock ledger, consumed quantities and batches, accounts, repost, status, automatic purchase receipt, job cards and production plan. ([E-SUBCON-204](/kb/rules/e-subcon-2/#e-subcon-204))
Cancel: closed-order refusal (non-returns), links ignored, orders recalculated, ledger and reservations reversed, repost, status, automatic batches deleted, job cards and plan. ([E-SUBCON-207](/kb/rules/e-subcon-2/#e-subcon-207))
- Stock: supplied materials leave the supplier warehouse; accepted and rejected output x factor enters the warehouses. ([E-SUBCON-200](/kb/rules/e-subcon-2/#e-subcon-200)) Tracking packages and batch consumption checks (disabled consumed batches refused, not on returns; no expiry check). ([E-SUBCON-205](/kb/rules/e-subcon-2/#e-subcon-205), [E-SUBCON-206](/kb/rules/e-subcon-2/#e-subcon-206))
- Saving is refused when a row's tracking package belongs to another draft document. ([E-SUBCON-206](/kb/rules/e-subcon-2/#e-subcon-206))

#### STK-R-418 Accounting
Entries only with perpetual inventory; item lines then landed cost, through the shared mapping. ([E-SUBCON-274](/kb/rules/e-subcon-3/#e-subcon-274))

| Debit | Credit | Amount | Rules |
|---|---|---|---|
| warehouse inventory account | expense account; service expense account | stock value change (lines with non-zero rate and quantity), split: service cost = service per unit x service quantity, rounded; the rest to the expense account | ([E-SUBCON-275](/kb/rules/e-subcon-3/#e-subcon-275)) |
| stock adjustment account | line expense account | line amount - stock value change, rounded (signed) | ([E-SUBCON-276](/kb/rules/e-subcon-3/#e-subcon-276)) |
| line expense account | each additional cost account | received x additional per unit; cost rows use base amount (amount when base is zero in company currency) | ([E-SUBCON-278](/kb/rules/e-subcon-3/#e-subcon-278)) |
| raw material or line expense account | supplier warehouse inventory account | consumed amount | ([E-SUBCON-279](/kb/rules/e-subcon-3/#e-subcon-279)) |
| item expense account (entered as a negative credit) | landed charge account | landed voucher charge | ([E-SUBCON-280](/kb/rules/e-subcon-3/#e-subcon-280)) |

A warehouse (or, with item-wise accounts, an item) with no inventory account by any fallback refuses the posting. Only a line that yields no account without a refusal, such as one with no warehouse, gets no finished-goods lines and is listed. ([E-SUBCON-277](/kb/rules/e-subcon-3/#e-subcon-277))
- Consumption is posted for every line, also one with no accepted quantity. ([E-SUBCON-279](/kb/rules/e-subcon-3/#e-subcon-279))

#### STK-R-419 Status and roll-ups
Draft, Cancelled, Return, Return Issued (returned exactly 100), Completed; return also recomputes the original. ([E-SUBCON-273](/kb/rules/e-subcon-3/#e-subcon-273)) Returns add returned quantities on order rows (quantity) and original rows (received quantity, against received - process loss). ([E-SUBCON-272](/kb/rules/e-subcon-3/#e-subcon-272))
The form offers a return (asking, when there is rejected quantity, whether from the rejected warehouse) while less than 100% returned. ([E-SUBCON-078](/kb/rules/e-subcon-1/#e-subcon-078))
- Submit and cancel re-derive the status of each linked order once, without updating bin or work order figures; a return leaves a Closed order Closed. ([E-SUBCON-310](/kb/rules/e-subcon-3/#e-subcon-310))

### 4.45 Service purchase receipt

#### STK-R-420 Creating the purchase receipt
Only for submitted non-return receipts without an existing draft or submitted purchase receipt, with a purchase order and compatible terms. ([E-SUBCON-285](/kb/rules/e-subcon-3/#e-subcon-285), [E-SUBCON-286](/kb/rules/e-subcon-3/#e-subcon-286), [E-SUBCON-292](/kb/rules/e-subcon-3/#e-subcon-292)) One receipt over all orders: quantity = (order qty / finished qty) x (accepted + lost), rejected likewise, first warehouse; lines built from orders when empty; Actual charges of later orders merge into matching rows. ([E-SUBCON-287](/kb/rules/e-subcon-3/#e-subcon-287), [E-SUBCON-289](/kb/rules/e-subcon-3/#e-subcon-289), [E-SUBCON-290](/kb/rules/e-subcon-3/#e-subcon-290))
- Auto creation (setting) saves only; on request it saves or submits, a failed submit leaves a comment. ([E-SUBCON-281](/kb/rules/e-subcon-3/#e-subcon-281), [E-SUBCON-291](/kb/rules/e-subcon-3/#e-subcon-291))
- A helper summing receipt quantities for a job card has no caller. ([E-SUBCON-214](/kb/rules/e-subcon-2/#e-subcon-214)) It can be detected whether a receipt still has rejected quantity to return. ([E-SUBCON-195](/kb/rules/e-subcon-2/#e-subcon-195))
- Automatic creation saves only if the user may create purchase receipts; a refusal from creating or saving (no purchase order, incompatible terms, existing receipt) stops the subcontracting receipt's submission. ([E-SUBCON-281](/kb/rules/e-subcon-3/#e-subcon-281))
- Lines built from orders take (ordered stock quantity - received) x receipt finished quantity / order finished quantity, and are added after totals, so totals exclude them until recalculated. ([E-SUBCON-290](/kb/rules/e-subcon-3/#e-subcon-290))
- A purchase receipt naming the subcontracting receipt repeats the one-only check when validated. ([E-SUBCON-286](/kb/rules/e-subcon-3/#e-subcon-286))

### 4.46 Inward subcontracting order

#### STK-R-430 Validation and service rows
The sales order must not be Closed or On Hold; each finished good needs a customer-provided material; customer warehouse belongs to the customer (the pickers offer only enabled leaf non-rejected warehouses, delivery ones without a customer); line links checked. ([E-SUBCON-122](/kb/rules/e-subcon-2/#e-subcon-122), [E-SUBCON-124](/kb/rules/e-subcon-2/#e-subcon-124), [E-SUBCON-125](/kb/rules/e-subcon-2/#e-subcon-125), [E-SUBCON-126](/kb/rules/e-subcon-2/#e-subcon-126), [E-SUBCON-093](/kb/rules/e-subcon-1/#e-subcon-093))
- Line factor = sales row stock quantity / finished quantity. ([E-SUBCON-121](/kb/rules/e-subcon-2/#e-subcon-121))
- Service rows: unlinked are dropped; quantity = line quantity x sales quantity / sales finished quantity (rounded), amount from unrounded quantity. ([E-SUBCON-127](/kb/rules/e-subcon-2/#e-subcon-127), [E-SUBCON-091](/kb/rules/e-subcon-1/#e-subcon-091))
- From a sales order: open = stock quantity - subcontracted (0 skipped), finished = open / factor rounded. ([E-SUBCON-128](/kb/rules/e-subcon-2/#e-subcon-128))
- Materials are matched to lines by finished item, so two lines of one item share them. Two lines on one sales order row, or a missing row, are refused. ([E-SUBCON-124](/kb/rules/e-subcon-2/#e-subcon-124), [E-SUBCON-126](/kb/rules/e-subcon-2/#e-subcon-126))
- Service rows take unit and rate from the sales order row. ([E-SUBCON-127](/kb/rules/e-subcon-2/#e-subcon-127))
- From a sales order, service quantity = open quantity x sales quantity / sales stock quantity; a negative open quantity is not skipped. ([E-SUBCON-128](/kb/rules/e-subcon-2/#e-subcon-128))

#### STK-R-431 Effects, progress and status
- Submit and cancel recompute progress, status and sales subcontracted quantity (submitted lines converted back to stock units); cancel cancels reservations. ([E-SUBCON-130](/kb/rules/e-subcon-2/#e-subcon-130), [E-SUBCON-133](/kb/rules/e-subcon-2/#e-subcon-133))
- Material percentages use customer materials only, usable received capped at required, 2 decimals; loss and return ratios 0 on zero denominators. ([E-SUBCON-131](/kb/rules/e-subcon-2/#e-subcon-131))
- Status: Cancelled; Open; Returned; Delivered; Produced; Ongoing; Open (Returned, Delivered and Produced at 100% or more; Ongoing once any customer material is received); a Closed order can leave Closed after sales order checks. ([E-SUBCON-132](/kb/rules/e-subcon-2/#e-subcon-132))
- Line produced and loss = submitted work orders. ([E-SUBCON-153](/kb/rules/e-subcon-2/#e-subcon-153))
- Offered actions depend on percentages. ([E-SUBCON-095](/kb/rules/e-subcon-1/#e-subcon-095), [E-SUBCON-096](/kb/rules/e-subcon-1/#e-subcon-096), [E-SUBCON-097](/kb/rules/e-subcon-1/#e-subcon-097))
- In the source, the received, produced and delivered percentages fail on a zero denominator (Design decision: show 0). ([E-SUBCON-131](/kb/rules/e-subcon-2/#e-subcon-131))
- A Closed order offers no material, work order, delivery or return actions. ([E-SUBCON-096](/kb/rules/e-subcon-1/#e-subcon-096), [E-SUBCON-097](/kb/rules/e-subcon-1/#e-subcon-097))

#### STK-R-432 Work orders and material movements
- Work orders: skip fully produced lines; producible = minimum over customer provided materials with a required quantity of (received - returned - in work orders) x line qty / required, rounded (floored for whole units), capped at qty - produced - pending; draft, over production skipped. ([E-SUBCON-135](/kb/rules/e-subcon-2/#e-subcon-135), [E-SUBCON-136](/kb/rules/e-subcon-2/#e-subcon-136), [E-SUBCON-137](/kb/rules/e-subcon-2/#e-subcon-137), [E-SUBCON-134](/kb/rules/e-subcon-2/#e-subcon-134))
- Receive from customer: max(required - received + returned + required x loss / (qty x factor), 0), rows with no required quantity or not customer provided skipped. ([E-SUBCON-140](/kb/rules/e-subcon-2/#e-subcon-140), [E-SUBCON-141](/kb/rules/e-subcon-2/#e-subcon-141))
- Return raw material: customer provided rows only, received - work order - returned (positive). ([E-SUBCON-143](/kb/rules/e-subcon-2/#e-subcon-143))
- Deliver: (produced if overproduction is allowed, else min(ordered, produced)) - delivered, negatives excluded; secondary items when enabled. ([E-SUBCON-145](/kb/rules/e-subcon-2/#e-subcon-145), [E-SUBCON-146](/kb/rules/e-subcon-2/#e-subcon-146))
- Finished goods return: delivered - returned. ([E-SUBCON-148](/kb/rules/e-subcon-2/#e-subcon-148))
- In the source, a line with no customer provided material with a required quantity makes the whole work order creation fail. ([E-SUBCON-135](/kb/rules/e-subcon-2/#e-subcon-135))
- The finished goods return carries the delivery expense account when all deliveries used one. ([E-SUBCON-148](/kb/rules/e-subcon-2/#e-subcon-148))
