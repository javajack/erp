---
title: "Stock documents (part 2)"
description: "Inspection, dispatch, landed cost, delivery notes and purchase receipts."
sidebar:
  order: 31
---

## 4. Requirements (continued): receipts, deliveries, landed cost, inspection and dispatch

### 4.17 Quality inspection

#### STK-R-100 Templates
A template must refuse a repeated parameter; then, row by row, refuse a formula row with a blank formula and, on non-formula rows, a numeric row with minimum above maximum (equal allowed) or a text row without an acceptance value. ([E-STK-RCPT-DLV-023](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-023), [E-STK-RCPT-DLV-024](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-024), [E-STK-RCPT-DLV-025](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-025)) A numeric row with neither limit set is accepted by the template and then accepts only readings of 0. ([E-STK-RCPT-DLV-024](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-024)) (see Do not copy) Choosing an item without a template loads the template's criteria. ([E-STK-RCPT-DLV-058](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-058))

#### STK-R-101 Evaluating readings
Before any status is derived, every newly typed numeric reading on a non-manual row must parse in the saving user's number format, else refuse. ([E-STK-RCPT-DLV-045](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-045)) For each non-manual reading row:
- Formula row: the formula must be present; it is evaluated as one restricted expression (built-ins removed except a few numeric helpers; no assignment or anonymous functions); truthy is Accepted. Unknown names and errors are refused. Architecture-neutral requirement: user formulas must run in a sandboxed evaluator. ([E-STK-RCPT-DLV-047](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-047))
- Variables: a text row sees only the text reading; a numeric row sees ten reading slots (absent or unreadable = 0) and the mean of the non-blank slots only (0 when none), unrounded. ([E-STK-RCPT-DLV-048](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-048))
- Value row: text rows are Accepted on exact equality (case and space sensitive); numeric rows are Accepted when at least one slot is filled and every filled value is within minimum and maximum, both inclusive; a missing limit is 0. ([E-STK-RCPT-DLV-046](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-046))
- Number parsing: a grouping separator before the decimal separator is valid only in groups (first 1 to 3, middle 2 or 3, last 3 digits); a failed or non-finite conversion counts as 0. ([E-STK-RCPT-DLV-055](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-055)) (see Do not copy)

Unless the header is manual, the header is Accepted and becomes Rejected at the first rejected row; manual rows keep their status; an inspection without readings is not evaluated. ([E-STK-RCPT-DLV-044](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-044))

#### STK-R-102 Submission and links
- Submission requires a positive sample size, then a result on every reading (an empty reading list passes). ([E-STK-RCPT-DLV-036](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-036)) A Cancelled status is refused while the document is not actually cancelled. ([E-STK-RCPT-DLV-030](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-030))
- Link timing follows the "inspection not submitted" setting: blank or Warn links at save, Stop (default) links at submission. ([E-STK-RCPT-DLV-039](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-039)) Discard and cancellation synchronise links and store Cancelled; deletion removes links. ([E-STK-RCPT-DLV-041](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-041))
- Rows updated: the reference's item lines with the same item (matching batch or unbatched), only the assigned row when one is set; writing never overwrites another inspection's link and clearing only clears this one. ([E-STK-RCPT-DLV-043](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-043), [E-STK-RCPT-DLV-034](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-034)) When no row is left and another row already carries an inspection, refuse (rows exhausted). ([E-STK-RCPT-DLV-033](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-033))
- Job card: the link is written or blanked only when the inspection item is the card's produced item, without checking what the card currently names. ([E-STK-RCPT-DLV-042](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-042)) (see Do not copy)
- Validation order: reference access, fill missing readings, job card criteria, number format and results, requirement and status, assignment. ([E-STK-RCPT-DLV-027](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-027))
- Cancelling an inspection must be refused while a submitted reference still names it, unless post-transaction inspection is allowed. ([E-STK-RCPT-DLV-040](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-040))
- A document line naming an inspection must have it belong to this document and item. ([E-STK-RCPT-DLV-056](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-056))

#### STK-R-103 When an item needs inspection
Unless post-transaction inspection is allowed, an inspection may be raised for receipts and purchase invoices only for items flagged "inspection before purchase", and for delivery notes and sales invoices only for items flagged "inspection before delivery". ([E-STK-RCPT-DLV-035](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-035))

#### STK-R-104 Inspection at submission
For non-returns: first check that each named inspection references this document; then receipts, stock-updating purchase invoices and subcontracting receipts use the item's incoming requirement, delivery notes and stock-updating sales invoices its delivery requirement. Non-stock-updating invoices are not checked. ([E-STK-RCPT-DLV-425](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-425))
- The late-inspection setting (default off) skips presence and status checks but not the reference check; it does not apply to stock entries. Secondary-item lines are exempt only on subcontracting receipts. ([E-STK-RCPT-DLV-425](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-425))
- Missing inspection: warning before submission, refusal at submission. ([E-STK-RCPT-DLV-426](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-426))
- Inspection not submitted: "not submitted" action, default Stop, otherwise warning. ([E-STK-RCPT-DLV-427](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-427))
- Decision other than Accepted: "rejected" action, default Stop, otherwise warning. Both checks run independently. ([E-STK-RCPT-DLV-428](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-428))

### 4.18 Shipments (carrier consignments)

#### STK-R-110 Shipment validation
Every save must run, in order and stopping at the first failure: parcels, pickup window and date, parties, delivery notes, goods value and weight; then status Draft on a draft. Cancel or discard stores Cancelled; submission stores Submitted. ([E-STK-RCPT-DLV-001](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-001))
- Parcels: weight above 0; count (truncated to an integer) at least 1; length, width, height not negative. ([E-STK-RCPT-DLV-003](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-003)) Total weight = sum of weight x count over rows with count above 0, unrounded. ([E-STK-RCPT-DLV-004](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-004))
- Pickup: end strictly after start when both set; a new or changed pickup date must not be before today (rechecked on edits after submission). ([E-STK-RCPT-DLV-005](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-005), [E-STK-RCPT-DLV-021](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-021))
- Parties: the chosen type's party field is required on each side and the others cleared; a changed address or contact must be linked to that party. ([E-STK-RCPT-DLV-006](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-006), [E-STK-RCPT-DLV-007](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-007)) A chosen contact needs an email, phone or mobile. ([E-STK-RCPT-DLV-018](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-018))
- Delivery notes: no repeats; each must be submitted; its row value is overwritten with the note's company-currency total; submission locks the note rows. ([E-STK-RCPT-DLV-008](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-008), [E-STK-RCPT-DLV-009](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-009))
- Value of goods: recalculated as the sum of row totals when empty, or when unchanged by the user and previously equal to the calculated sum; otherwise the typed value is kept. ([E-STK-RCPT-DLV-010](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-010)) The form instead adds a picked row's total and rounds to a whole number. ([E-STK-RCPT-DLV-022](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-022)) (see Do not copy)
- Submission also needs at least one parcel and a positive value of goods. ([E-STK-RCPT-DLV-002](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-002))
- A parcel template needs all of length, width, height and weight above zero. ([E-STK-RCPT-DLV-014](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-014))

### 4.19 Delivery trips

#### STK-R-115 Trip submission and stop checks
Every draft save and submit must refuse stops whose delivery note is on another active or draft trip ([E-STK-RCPT-DLV-069](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-069)), lock the notes and refuse one of another company ([E-STK-RCPT-DLV-068](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-068)), and refuse a stop contact not linked to the stop's customer. ([E-STK-RCPT-DLV-065](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-065)) Submission additionally requires a driver ([E-STK-RCPT-DLV-063](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-063)) who is Active with a licence valid on the departure date ([E-STK-RCPT-DLV-066](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-066)) and no draft delivery note among the stops. ([E-STK-RCPT-DLV-067](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-067)) An attachment print format must belong to Delivery Note. ([E-STK-RCPT-DLV-059](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-059)) These checks are not repeated on edits after submission. ([E-STK-RCPT-DLV-063](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-063))

#### STK-R-116 Trip status and note linking
- Status: Draft, Scheduled, In Transit (some stops visited), Completed (all visited, including no stops), Cancelled. ([E-STK-RCPT-DLV-070](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-070))
- Saving links each stop's note to the trip and copies driver, driver name, vehicle, consignment number (the trip number) and date, only over empty values or values that match the current or previous trip values. ([E-STK-RCPT-DLV-072](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-072), [E-STK-RCPT-DLV-073](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-073)) Removed stops, cancellation, discard and deletion release the link and only those matching values; notes of another trip are untouched. ([E-STK-RCPT-DLV-071](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-071), [E-STK-RCPT-DLV-074](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-074)) An amendment starts without a trip link. ([E-STK-RCPT-DLV-186](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-186))

#### STK-R-117 Routing and notification
- Route: driver address, then stops, then home; when optimising, split at locked stops and reorder only within each segment. A missing driver address blocks the calculation. ([E-STK-RCPT-DLV-075](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-075), [E-STK-RCPT-DLV-077](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-077), [E-STK-RCPT-DLV-087](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-087))
- Arrival = previous departure + leg duration; next departure = arrival + stop delay minutes; missing values count as zero. ([E-STK-RCPT-DLV-078](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-078)) Total distance = all returned leg metres including the return home x unit factor; a segment with no route adds nothing. ([E-STK-RCPT-DLV-079](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-079))
- Customer notification: one mail per stop with a contact email, attachments per settings; recipients recorded per stop; stops without email are skipped; repeated sends are not blocked. ([E-STK-RCPT-DLV-083](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-083)) The form warns about stops without a delivery note, asks to confirm, and marks the trip notified after any successful call. ([E-STK-RCPT-DLV-088](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-088)) (see Do not copy)

### 4.20 Packing slips

#### STK-R-120 Packing slip validation
- The delivery note must be a draft. ([E-STK-RCPT-DLV-093](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-093)) Each line needs a positive quantity and a source (delivery line, else packed component) that is a draft row of that note with the same item. ([E-STK-RCPT-DLV-096](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-096))
- A line may not exceed source quantity - already packed, and the running total per source row may not either. ([E-STK-RCPT-DLV-097](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-097), [E-STK-RCPT-DLV-098](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-098))
- Units must be enabled; whole-number units refuse fractions for quantities and weights. ([E-STK-RCPT-DLV-092](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-092))
- Case range: when the end number is given and not below the start, it must not overlap a submitted slip of the note. ([E-STK-RCPT-DLV-095](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-095))
- All weight units must match; net package weight = sum(unit net weight x quantity) rounded to 2; gross defaults to net only when empty or zero. ([E-STK-RCPT-DLV-100](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-100))

#### STK-R-121 Packed quantity
Submit and cancel must recompute the packed quantity of each referenced delivery line and component from submitted slips. ([E-STK-RCPT-DLV-090](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-090)) Once any submitted slip exists, every delivery line and component with a non-zero packed quantity must be fully packed (zero passes). ([E-STK-RCPT-DLV-199](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-199)) A slip cannot be cancelled on its own while its delivery note is submitted; cancelling the note cancels its slips. ([E-STK-RCPT-DLV-091](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-091), [E-STK-RCPT-DLV-205](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-205))

### 4.21 Landed cost vouchers

A landed cost voucher adds later charges (freight, duty) to the value of goods already received.

#### STK-R-130 Sources and validation order
Validation order: required references, source documents, existing item lines, accounts; convert and sum charges; fetch items when the table is empty; allocate; fill vendor claims; total; check claim limits; check dimensions. ([E-STK-RCPT-DLV-104](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-104))
- At least one source; each submitted and of the voucher company. ([E-STK-RCPT-DLV-108](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-108), [E-STK-RCPT-DLV-109](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-109)) A purchase invoice must update stock; a stock entry must be Manufacture or Repack. ([E-STK-RCPT-DLV-110](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-110)) Lines must belong to a listed source and carry a cost center. ([E-STK-RCPT-DLV-111](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-111), [E-STK-RCPT-DLV-107](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-107))
- Eligible lines: finished rows only for stock entries (basic rate and amount); subcontracting receipts without secondary rows; otherwise net rate and amount, with a fixed-asset flag. ([E-STK-RCPT-DLV-135](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-135))
- Charge accounts: not a group, not Stock, Receivable or Payable; company must match under perpetual inventory ([E-STK-RCPT-DLV-112](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-112), [E-STK-RCPT-DLV-113](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-113)); mandatory dimensions must be present on the charge, or on each line, its source row or source header. ([E-STK-RCPT-DLV-115](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-115), [E-STK-RCPT-DLV-116](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-116))

#### STK-R-131 Charges and allocation
1. Account currency defaults from the account; rate 1 for company currency, else the given rate or a lookup; amount rounded, multiplied by rate, rounded again; total = sum without further rounding. ([E-STK-RCPT-DLV-114](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-114))
2. Basis is quantity, amount or manual. Outside manual: denominator = sum of signed basis values rounded at basis precision; zero is refused. ([E-STK-RCPT-DLV-117](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-117), [E-STK-RCPT-DLV-141](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-141)) share = round(line basis x total charges / denominator) ([E-STK-RCPT-DLV-118](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-118), [E-STK-RCPT-DLV-141](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-141)); the rounding residual is applied from the last eligible line backwards: a same-sign residual goes wholly to it, an opposite one reduces each line by at most its own share. ([E-STK-RCPT-DLV-137](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-137))
3. A line is eligible to carry a charge when its basis has the sign of the aggregate basis ([E-STK-RCPT-DLV-121](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-121)); charges must follow the sign of the total charges and basis (zero allowed). ([E-STK-RCPT-DLV-122](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-122))
4. Submission: the basis sum must be non-zero ([E-STK-RCPT-DLV-119](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-119)); |total - sum of shares| below two units of the last decimal is tolerated, otherwise refused. ([E-STK-RCPT-DLV-120](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-120)) (see Do not copy)
- Editing a charge recomputes the total and redistributes; changing basis or removing a line redistributes. ([E-STK-RCPT-DLV-140](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-140))

#### STK-R-132 Supplier invoices claimed by vouchers
Claimable invoices: submitted, same company, with a non-stock item, not subcontracted, not a return, not updating stock, with unclaimed = base total - already claimed above zero. ([E-STK-RCPT-DLV-138](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-138)) The voucher total of claims is the unrounded sum ([E-STK-RCPT-DLV-106](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-106)); per invoice the claim plus other submitted claims must not exceed the invoice total (each side rounded to 2; equal passes), under row locks. ([E-STK-RCPT-DLV-127](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-127)) Submit and cancel rewrite each invoice's claimed amount. ([E-STK-RCPT-DLV-126](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-126))

#### STK-R-133 Effect of submit and cancel
Both must, in order: (submit only, check allocation) recompute landed cost on every source, refresh invoice claims, refresh project costs. ([E-STK-RCPT-DLV-124](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-124))
- For each source: check assets (except on cancel): each fixed asset line needs enough non-cancelled assets and none submitted ([E-STK-RCPT-DLV-130](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-130)); recompute line landed amounts and valuation rates from all submitted vouchers ([E-STK-RCPT-DLV-420](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-420)) and write lines; overwrite serial purchase rates of non-asset lines (not for stock entries or subcontracting receipts). ([E-STK-RCPT-DLV-128](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-128), [E-STK-RCPT-DLV-131](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-131))
- Then reload each source and replay it: reverse stock and general ledger, restore, repost both, allowing negative stock, and queue revaluation. ([E-STK-RCPT-DLV-129](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-129)) Architecture-neutral requirement: revaluation must replace the receipt's movements atomically and be repeatable.
- Project purchase cost is refreshed under a lock when the project update setting is "each transaction". ([E-STK-RCPT-DLV-125](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-125))

### 4.22 Product bundles and packed components

#### STK-R-140 Building the components
Deliveries (and other sales documents that move stock) must expand each enabled bundle line into component lines, except subcontracted documents and post-submit edits. ([E-STK-RCPT-DLV-144](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-144))
- Component stock quantity = component quantity x its stock conversion (factor from the item or template conversion, else general, else 1) ([E-STK-RCPT-DLV-160](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-160)), with the saved order ratio substituted when the order's quantity differs from the definition ([E-STK-RCPT-DLV-159](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-159)), x parent stock quantity, rounded once. ([E-STK-RCPT-DLV-158](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-158), [E-STK-RCPT-DLV-164](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-164))
- One component line per pick location; existing lines are matched by location, serial or batch and reused; the table is rebuilt when the parent item list changed. ([E-STK-RCPT-DLV-145](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-145), [E-STK-RCPT-DLV-149](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-149), [E-STK-RCPT-DLV-150](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-150), [E-STK-RCPT-DLV-152](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-152))
- With picks, location quantity = min(available, remaining), the final remainder added to the last location even beyond availability; location values overwrite quantity, warehouse, batch and serials. ([E-STK-RCPT-DLV-168](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-168), [E-STK-RCPT-DLV-171](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-171)) Unused picked rows of current pick-linked lines are removed. ([E-STK-RCPT-DLV-155](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-155))
- Returns: components are allocated across the original delivered quantities minus earlier returns; leftover goes to the last selected row. ([E-STK-RCPT-DLV-169](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-169), [E-STK-RCPT-DLV-170](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-170))
- Component valuation: the package average rate, except for serial items not valued per serial. ([E-STK-RCPT-DLV-153](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-153))

#### STK-R-141 Bundle price from components
When editable bundle rates are enabled and the line is not a return, the bundle rate = sum of component rate x component quantity / parent transaction quantity; a changed non-zero rate replaces rate and amount, clears margin and discount, and totals are recalculated. ([E-STK-RCPT-DLV-175](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-175), [E-STK-RCPT-DLV-176](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-176)) Delivered component quantity against an order is delivered x factor x component quantity / stock quantity (or 1). ([E-STK-RCPT-DLV-178](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-178))

### 4.23 Delivery notes: validation and submission

#### STK-R-150 Validation
- Posting time check and return destinations first; then reference pairs, status, order and project rules, held or closed orders, warehouses, whole units in both units, reference comparisons, pick rows and bundles, packing, putaway, stock. ([E-STK-RCPT-DLV-188](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-188))
- Order line and order (and invoice line and invoice) must be both present or both absent, invoice pairs excepted on returns. ([E-STK-RCPT-DLV-193](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-193)) Referenced customer, company, project, currency must match; item, unit and factor too (returns skip unit and factor). A missing referenced record is refused. ([E-STK-RCPT-DLV-191](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-191))
- Sales order required on every line when the setting is on (returns exempt). ([E-STK-RCPT-DLV-187](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-187)) Same-rate checks against order and invoice when enabled, except returns and internal transfers (STK-R-172). ([E-STK-RCPT-DLV-192](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-192))
- A project must belong to the customer or be unassigned. ([E-STK-RCPT-DLV-194](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-194)) Every stock line needs a warehouse. ([E-STK-RCPT-DLV-195](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-195))
- Complete packing (STK-R-121). ([E-STK-RCPT-DLV-199](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-199))

#### STK-R-151 Credit exposure
Skip when 100% billed. With the customer's order check bypassed, check when any line lacks an invoice and add exposure only for drafts = base net of qualifying lines / base net total x base grand total (whole grand total when net is zero). Without bypass, check only when some line has neither invoice nor order. ([E-STK-RCPT-DLV-200](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-200))

#### STK-R-152 Submission order and effects
Submission must: check packing and approval authority (document type, company, base grand total), configure returns, update order, invoice and pick figures (including quantity and over-delivery checks), pick status and billing, then check credit (non-returns) or create the requested credit note. ([E-STK-RCPT-DLV-197](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-197)) Then build serial and batch packages (including components), check standalone return customer, update reservations, post stock, check produced serial reservations, post accounts, queue reposting and refresh project consumption. ([E-STK-RCPT-DLV-198](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-198))
- Progress: delivered quantity by order line in order units, with order delivery percentage and status (overflow checked); invoice lines without overflow allowance; pick lines in stock units. ([E-STK-RCPT-DLV-179](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-179), [E-STK-RCPT-DLV-180](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-180)) Returns add negative converted quantity to the order line's returned quantity and the original delivery's percentage returned, counted once. ([E-STK-RCPT-DLV-181](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-181), [E-STK-RCPT-DLV-182](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-182))
- Automatic credit note: only rows with creditable quantity; a failure refuses the delivery submission. ([E-STK-RCPT-DLV-202](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-202))

#### STK-R-153 Cancellation
Refuse while a submitted invoice or installation record refers to the note ([E-STK-RCPT-DLV-204](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-204)), and while the order is held. Then refresh prior quantities, billing and reservations before stock reversal, cancel slips, refresh picks, reverse accounts, repost, refresh project; release batch and serial packages. ([E-STK-RCPT-DLV-203](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-203), [E-STK-RCPT-DLV-205](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-205))

#### STK-R-154 Status
Derived, not typed: Closed (already or requested, not cancelled); Cancelled; Return (submitted return, billed 0); Return Issued (returned 100%); Completed (billed 100%); Partially Billed; To Bill (billed 0); else Draft. A new note is Draft only as an amendment. ([E-STK-RCPT-DLV-206](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-206)) List indicator order: return, closed, return issued, to bill, partially billed (billed rounded to 2), completed. ([E-STK-RCPT-DLV-270](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-270))

#### STK-R-155 Billing distribution
- A line linked to an invoice line but no order line is billed at its full amount. Order-linked lines share the order line's invoiced amount across deliveries. ([E-STK-RCPT-DLV-207](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-207))
- Direct invoice sums are subtracted per order line; unlinked lines, oldest first, absorb the remaining order-billed pool up to their shortfall, in the currency precision; pools floor at zero. ([E-STK-RCPT-DLV-230](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-230), [E-STK-RCPT-DLV-232](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-232), [E-STK-RCPT-DLV-233](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-233), [E-STK-RCPT-DLV-235](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-235))
- Percentage billed = sum over lines of min(|billed| + |amount| x settlement / |qty|, |amount|) / sum |amount| x 100, rounded to 6 (quantities used when all amounts are zero); 0 with no denominator. ([E-STK-RCPT-DLV-228](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-228)) Invoice and return stock quantities are converted into delivery units. ([E-STK-RCPT-DLV-216](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-216), [E-STK-RCPT-DLV-236](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-236), [E-STK-RCPT-DLV-238](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-238), [E-STK-RCPT-DLV-239](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-239))

#### STK-R-156 Creditable returns
The system must compute how much of a return may still be credited so no unit is credited or settled twice.
- Draft credit allocations reserve stock by delivery line; allowance = stock allowance / return factor, rounded. ([E-STK-RCPT-DLV-208](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-208), [E-STK-RCPT-DLV-210](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-210))
- Needed = max(0, returned - settled - already credited), consumed from explicit source rows first, then same-item rows in order. ([E-STK-RCPT-DLV-211](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-211), [E-STK-RCPT-DLV-214](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-214), [E-STK-RCPT-DLV-215](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-215))
- Invoiced-by-order estimate: direct stock, plus order-billed amount / rate (6 decimals) when partial. ([E-STK-RCPT-DLV-217](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-217)) Original uncredited = max(0, returned - credited). ([E-STK-RCPT-DLV-220](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-220))
- Settlement capacity = max(0, settleable - over-billed); invoice-linked originals only allow invoice credit; over-billed = min(billed - delivered, direct order billing), floor 0. ([E-STK-RCPT-DLV-221](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-221), [E-STK-RCPT-DLV-225](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-225)) Returns consume capacity in order ([E-STK-RCPT-DLV-222](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-222)), shares rounded to delivery precision ([E-STK-RCPT-DLV-224](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-224)); settlement is refreshed once for all returns of the originals. ([E-STK-RCPT-DLV-227](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-227)) Credits are absolute summed invoice stock. ([E-STK-RCPT-DLV-226](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-226), [E-STK-RCPT-DLV-231](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-231), [E-STK-RCPT-DLV-237](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-237))
- Credit invoice quantity = -min(|row quantity|, allowance) ([E-STK-RCPT-DLV-229](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-229)); a return invoice exceeding the recomputed cap (rounded at invoice precision) is refused. ([E-STK-RCPT-DLV-213](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-213))

#### STK-R-157 Mapping a delivery to an invoice or return
- Invoice draft pending = quantity - invoiced, then reduced by returns, unrounded. ([E-STK-RCPT-DLV-241](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-241))
- Return draft: negative remaining converted quantity after earlier submitted returns by the same customer; original order, invoice and line references kept. ([E-STK-RCPT-DLV-251](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-251)) When the remainder cannot be expressed in the transaction unit (whole units or stock precision), switch to the stock unit and divide the rates by the old factor. ([E-STK-RCPT-DLV-252](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-252))
- Internal receipt: pending = quantity - returned - already received (components scaled by the retained parent fraction); only positive pending lines. ([E-STK-RCPT-DLV-259](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-259), [E-STK-RCPT-DLV-262](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-262))
- Bulk drafts from the list and trip creation need create permission on the target. ([E-STK-RCPT-DLV-271](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-271))

### 4.24 Purchase receipts: validation and state

A purchase receipt takes goods (or services) from a supplier, or from a transit warehouse for an internal transfer, and may split each line into accepted and rejected quantity.

#### STK-R-160 Receipt validation
Validation must check the posting time and referenced order dates (a later order date refuses), then inherited checks, status, order requirement, inspection, prior documents, units, capital work and provisional accounts, then order hold or closure. ([E-STK-RCPT-DLV-278](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-278))
- Posting after today is refused. Warehouse defaults are propagated only when no matching line changed them in the same edit, with write access rechecked. ([E-STK-RCPT-DLV-280](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-280))
- Quantities: received defaults to accepted + rejected when zero; non-returns refuse negative received, accepted or rejected; round(accepted + rejected) must equal round(received). ([E-STK-RCPT-DLV-1001](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1001))
- Rejection warehouse: defaulted from the header when rejected quantity is non-zero; required; must differ from the accepted warehouse; cleared on returns without rejection. ([E-STK-RCPT-DLV-1002](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1002))
- Item: must exist; a stock item with accepted quantity needs a warehouse unless delivered directly by the supplier; end of life today or earlier and disabled items are refused (also on back-dated receipts). ([E-STK-RCPT-DLV-1003](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1003))
- Repeated item with the same order, receipt, request and quotation references is refused unless multiple items are allowed. ([E-STK-RCPT-DLV-1004](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1004))
- Whole units on quantity, received quantity and stock quantity; disabled units refused. ([E-STK-RCPT-DLV-281](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-281))
- Orders: supplier, company, currency, and per line project, unit and item must match (returns skip unit); same-rate check when enabled. ([E-STK-RCPT-DLV-284](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-284)) Order required when the setting is on, except returns and internal transfers. ([E-STK-RCPT-DLV-285](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-285))
- A named inspection must reference this receipt and the line's item. ([E-STK-RCPT-DLV-286](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-286))
- A subcontracting receipt may have only one non-return service receipt. ([E-STK-RCPT-DLV-279](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-279))
- Cash, capital and provisional account defaults must resolve: asset lines under capital-work accounting need the capital work account (category, then company) and the asset received liability; provisional accounting needs a provisional account. ([E-STK-RCPT-DLV-953](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-953), [E-STK-RCPT-DLV-954](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-954), [E-STK-RCPT-DLV-295](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-295))

#### STK-R-161 Receipt status
Derived on save, billing refresh and close or reopen. First match: Closed; Cancelled; Completed (billed at least 100%, or non-return with zero total and not fully returned); Return Issued (returned 100%); Return (submitted return, billed 0); Partly Billed; To Bill; else Draft. Closing or reopening needs submit permission on a submitted receipt. A new receipt is Draft only as an amendment. ([E-STK-RCPT-DLV-317](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-317), [E-STK-RCPT-DLV-1011](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1011)) List indicator: return, closed, return issued, to bill, partly billed, completed (percentages rounded to 2). ([E-STK-RCPT-DLV-393](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-393))

#### STK-R-162 Submission and cancellation order
Submit: authority check by company base grand total; update order, request, invoice and delivery progress; billing when below 100%, else Completed ([E-STK-RCPT-DLV-288](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-288)); then return and legacy tracking packages; stock ledger; general ledger; repost request; subcontract consumption (legacy flow); reservations. ([E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289))
Cancel: cancel not-fully-delivered reservations sourced from the receipt (refused when one is closed by a work order or consumed) and zero the stored invoice differences ([E-STK-RCPT-DLV-290](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-290)); asset and last-purchase cleanup, refuse held or closed orders, reverse order progress and billing, reverse stock and accounts, repost, release tracking packages, recalculate subcontract consumption. ([E-STK-RCPT-DLV-291](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-291), [E-STK-RCPT-DLV-203](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-203))
- Before stock movements, ordered quantities on referenced orders are refreshed: cancelled orders refuse any receipt, closed ones an ordinary receipt. ([E-STK-RCPT-DLV-951](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-951)) Held or Closed orders refuse validation and cancellation of non-returns. ([E-STK-RCPT-DLV-949](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-949)) Delivery notes refresh reserved quantities on their orders the same way. ([E-STK-RCPT-DLV-950](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-950))

#### STK-R-163 Progress on source documents
- Order line received = sum(received x factor) over submitted receipts and stock-updating invoices / order factor. ([E-STK-RCPT-DLV-272](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-272)) Request progress uses quantity x factor, not capped by refusal. ([E-STK-RCPT-DLV-273](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-273)) Invoice, delivery and component lines record received quantity, with over-receipt limits. ([E-STK-RCPT-DLV-274](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-274))
- Returns: order returned quantity in order units; original receipt returned quantity in stock units and its percentage returned. ([E-STK-RCPT-DLV-275](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-275))
- Lookups of previously received quantity sum submitted rows, returns included. ([E-STK-RCPT-DLV-287](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-287))

### 4.25 Purchase receipts: cost of each line

#### STK-R-165 Valuation rate
The valuation rate of a line must be: (base net amount (or internal incoming value) + capitalised tax share + allocated charges + landed cost + invoice difference) / converted accepted quantity, falling back to rounded rejected quantity and then unrounded accepted quantity. ([E-STK-RCPT-DLV-424](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-424))
- Zero for lines without item, without accepted or rejected quantity, or for services. Under the old subcontracting flow the supplied-material cost replaces the invoice difference. A zero start value with rejected valuation on uses rejected quantity x base net rate. A zero factor is replaced from the item or 1. A regional adjustment runs after all lines. ([E-STK-RCPT-DLV-424](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-424))
- Rejected material price: zero unless there is a source warehouse or rejected valuation is on; then the valuation rate for internal transfers or wholly rejected lines, else base net rate per stock unit. ([E-STK-RCPT-DLV-418](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-418), [E-STK-RCPT-DLV-293](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-293))
- Without a truthy rate the original incoming rate of the returned movement is used for returns. ([E-STK-RCPT-DLV-941](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-941))

#### STK-R-166 Capitalised purchase taxes
Only valuation-category taxes; deductions are negative. A non-zero valuation tax needs a cost center. ([E-STK-RCPT-DLV-421](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-421), [E-STK-RCPT-DLV-312](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-312))
- Net-total pool: per line, rate x base net amount / 100 (or quantity x incoming sales rate); services consume their share; the last table position takes the remainder. ([E-STK-RCPT-DLV-421](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-421))
- Actual charges flagged "all to stock items" spread only over stock and asset lines; quantity-based and item-wise charges use the saved per-item tax amounts; others spread over all coded lines. ([E-STK-RCPT-DLV-422](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-422))
- Spread weights: base net amount, else quantity; on external receipts that value rejects, rejected quantity for wholly rejected lines (with return exceptions); each share rounded, last weighted line takes the remainder. ([E-STK-RCPT-DLV-423](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-423), [E-STK-RCPT-DLV-313](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-313))

#### STK-R-167 Landed cost on receipt lines
Each line's landed amount = sum of submitted voucher shares for that line (stock entries by entry line); its cost center is filled when empty. ([E-STK-RCPT-DLV-420](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-420)) The receipt accounting splits the charges by expense account and dimension combination, proportionally to the line's basis, unrounded; manual distribution uses the stored charges. ([E-STK-RCPT-DLV-971](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-971)) A predicate reporting any landed amount treats unset as non-zero. ([E-STK-RCPT-DLV-311](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-311))

#### STK-R-168 Repricing from the purchase invoice (setting)
With "landed cost from invoice rate" on:
- Billed quantity per receipt line comes from direct invoice lines plus order-only invoiced quantity spread oldest first up to billable quantity ([E-STK-RCPT-DLV-341](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-341), [E-STK-RCPT-DLV-342](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-342), [E-STK-RCPT-DLV-343](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-343)), net of debit notes against returns ([E-STK-RCPT-DLV-346](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-346), [E-STK-RCPT-DLV-347](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-347), [E-STK-RCPT-DLV-348](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-348)).
- Difference = (billed amount / billed quantity) x receipt quantity - base net amount, direct lines first, else consumed share of the order amount; rounded; zero when unqualified. ([E-STK-RCPT-DLV-344](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-344), [E-STK-RCPT-DLV-345](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-345), [E-STK-RCPT-DLV-351](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-351))
- Then valuation is refreshed, lines written, stock entries marked for rate recalculation and a repost forced. ([E-STK-RCPT-DLV-352](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-352), [E-STK-RCPT-DLV-325](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-325), [E-STK-RCPT-DLV-335](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-335)) The same applies to original receipts when a return is made. ([E-STK-RCPT-DLV-349](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-349)) Lines received at the invoice net rate are identified for exchange differences. ([E-STK-RCPT-DLV-326](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-326))

### 4.26 Purchase receipts: billing

#### STK-R-170 Billed amounts
- A line linked to an invoice line has billed amount = its full amount; order-linked lines take part in the redistribution. ([E-STK-RCPT-DLV-318](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-318))
- Sum of submitted invoice amounts by receipt line and by order line (order-only). ([E-STK-RCPT-DLV-333](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-333), [E-STK-RCPT-DLV-334](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-334))
- Receipts of an order line are processed oldest first: when nothing is directly billed and the remaining billed quantity exceeds the line's quantity, take remaining amount x line quantity / remaining quantity (not capped) ([E-STK-RCPT-DLV-328](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-328)); otherwise add min(remaining amount, shortfall to net amount) and shrink the quantity pool proportionally. ([E-STK-RCPT-DLV-329](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-329)) Only changed values are written. ([E-STK-RCPT-DLV-330](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-330))

#### STK-R-171 Percentage billed and over-billing
Two methods, chosen by the landed-cost-from-invoice setting. ([E-STK-RCPT-DLV-336](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-336))
- Amount method: pending = amount - returns x rate (or amount + rejected x rate when rejects are billed); sum |billed| / sum of weights x 100, rounded to 6, not capped. ([E-STK-RCPT-DLV-331](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-331), [E-STK-RCPT-DLV-337](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-337))
  Over-billing is refused when billed exceeds original + rejected amount by more than the allowance % (rounded to 2), unless the over-bill role is held. ([E-STK-RCPT-DLV-338](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-338))
- Quantity method: weights |quantity x rate| (quantity when all rates are zero), times min(1, invoiced / billable) ([E-STK-RCPT-DLV-339](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-339)); billable = accepted - returned, or accepted + rejected when rejects are billed ([E-STK-RCPT-DLV-340](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-340)). This method never refuses over-billing. ([E-STK-RCPT-DLV-336](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-336))
- The percentage is always written; status is recalculated only when timestamps are updated. ([E-STK-RCPT-DLV-335](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-335))

#### STK-R-172 Delivery billing percentage
Reference = sum of amounts; subtract returned quantity / factor x rate per line only when the rounded-quantity version of that total is below the amount total. A linked return requests its own settlement percentage. ([E-STK-RCPT-DLV-399](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-399)) Generic percentage = sum of each absolute billed amount capped at its own absolute reference / sum of absolute references x 100, rounded half-even to 6; at least 99.999999 becomes 100; zero reference gives 0; status is derived from the new values. ([E-STK-RCPT-DLV-400](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-400))

### 4.27 Purchase receipts and returns: stock movements

#### STK-R-175 Movement quantities
- Accepted stock = accepted quantity x factor at stock precision; a linked return without a tracking package takes the remaining balance; on cancellation of such returns the posted quantity is reversed. ([E-STK-RCPT-DLV-410](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-410))
- Linked returns must be capped by what the original actually posted: sum the original and earlier returns per warehouse (absent original: no cap), replay earlier lines of this return, and when the unrounded balance rounds to zero take the whole posted remainder; otherwise the larger of the rounded conversion and minus the posted balance. ([E-STK-RCPT-DLV-411](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-411), [E-STK-RCPT-DLV-412](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-412))
- Internal receipts without tracking packages are capped to the quantity in transit: cancellation and replay reuse the posted quantity; otherwise ceilings from dispatched less other receipts (a genuine over-receipt is allowed). ([E-STK-RCPT-DLV-413](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-413), [E-STK-RCPT-DLV-414](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-414), [E-STK-RCPT-DLV-415](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-415))
- Return and internal mapping and remaining quantities are computed per warehouse, switching to the stock unit (and dividing prices by the old factor) when the remainder cannot be expressed in the transaction unit. ([E-STK-RCPT-DLV-353](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-353), [E-STK-RCPT-DLV-363](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-363), [E-STK-RCPT-DLV-382](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-382))

#### STK-R-176 Movement order
Ordered and reserved quantities are refreshed first; only stock items move. For each line: ([E-STK-RCPT-DLV-416](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-416))
1. With a source (transit or supplier) warehouse, post the outgoing leg first on submission and return cancellation; otherwise after the rejection leg. ([E-STK-RCPT-DLV-416](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-416))
2. Accepted leg into the accepted warehouse at the valuation rate (returns use the returned movement's rate, or zero when serials are not valued individually). ([E-STK-RCPT-DLV-417](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-417))
3. Rejected leg: rejected quantity x factor at the rejected price, even when the accepted leg was skipped. ([E-STK-RCPT-DLV-419](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-419))
After all lines, supplier-warehouse consumption for the old subcontracting flow, then one batch post. ([E-STK-RCPT-DLV-419](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-419))

#### STK-R-177 Delivery movements
Only stock items with non-zero stock quantity; bundle components are processed as their own lines. Ordinary submission and return cancellation post the source before the target; ordinary cancellation and return submission the reverse. ([E-STK-RCPT-DLV-402](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-402))
- Source leg: negated stock quantity; returns carry the original incoming rate and request recalculation; internal returns use an inward package. ([E-STK-RCPT-DLV-403](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-403)) A return's rate for a bundle = component rates weighted by returned quantities. ([E-STK-RCPT-DLV-942](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-942))
- Target leg: the same quantity into the target warehouse with incoming rate recalculation and an inward transfer package; a submitted return uses it as outgoing rate. ([E-STK-RCPT-DLV-404](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-404))

#### STK-R-178 Revaluation requests
Cancellation forces a repost when stock ledger rows exist; otherwise only when forced, when later movements exist (checked under lock, ties by creation), or when a repeated item and warehouse consumed from a non-empty queue. ([E-STK-RCPT-DLV-408](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-408), [E-STK-RCPT-DLV-936](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-936), [E-STK-RCPT-DLV-937](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-937)) Item mode creates one request per item and warehouse (Standard Cost only with a later qualifying reconciliation) ([E-STK-RCPT-DLV-939](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-939), [E-STK-RCPT-DLV-940](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-940)); voucher mode one request; a forced document with none gets an accounting-only request. ([E-STK-RCPT-DLV-938](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-938))

### 4.28 Accounting for receipts and deliveries

Entries are posted only for submitted documents with perpetual inventory and stock or packed lines, provisional accounting, or a fixed asset line. Cancellation reverses them. ([E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405))

#### STK-R-180 Delivery accounting
For each line and stock movement: an expense account of Profit and Loss type is required (also when a target warehouse account replaces it as offset), with a cost center. Debit inventory by the signed value change (rounded), credit the offset. ([E-STK-RCPT-DLV-406](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-406)) Internal transfers post any residual above one precision unit between the default expense account and inventory; unmapped company warehouses refuse; optional added-stock-expense pairs follow. ([E-STK-RCPT-DLV-407](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-407))

#### STK-R-181 Receipt accounting
Per line, when the quantity is non-zero and there is a valuation rate, value change or return, and it is a perpetual stock line or a fixed asset without invoice, post in this order: inward, offset, landed, expense pair, invoice difference, subcontract, residual. ([E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297), [E-STK-RCPT-DLV-296](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-296))

| Step | Debit | Credit | Amount and notes | Rules |
|---|---|---|---|---|
| Inward | asset expense account, or item or warehouse inventory account | (offset) | signed stock value change; assets: base net + tax + landed | ([E-STK-RCPT-DLV-299](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-299)) |
| Offset | (inventory) | asset or stock received-but-not-billed, or source inventory | base net amount; internal: source value change; rejected returns by quantity x rate / factor | ([E-STK-RCPT-DLV-300](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-300), [E-STK-RCPT-DLV-302](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-302)) |
| Rejected part of offset | as above | as above | adds rejected value; subtracts item tax when nothing accepted | ([E-STK-RCPT-DLV-301](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-301)) |
| Exchange difference | exchange gain or loss | offset account | quantity x net rate x (invoice rate - receipt rate), rounded | ([E-STK-RCPT-DLV-303](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-303)) |
| Landed cost | inward | charge expense accounts | per account and dimensions | ([E-STK-RCPT-DLV-304](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-304)) |
| Added stock expense (setting) | expenses added to stock | contra | landed amount of stock lines | ([E-STK-RCPT-DLV-305](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-305)) |
| Invoice difference | inward | unbilled account | signed | ([E-STK-RCPT-DLV-306](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-306)) |
| Residual | variance (Standard Cost) or company expense or unbilled account | inward counterpart | rounded (outgoing + landed + supplied + tax + difference - value change - rejected value) | ([E-STK-RCPT-DLV-307](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-307), [E-STK-RCPT-DLV-308](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-308)) |
| Supplied material | inward | supplier warehouse | material cost; skipped when accounts coincide and amounts match | ([E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298)) |
| Rejected stock | rejected warehouse | received-but-not-billed | value change | ([E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310)) |
| Capitalised tax | (inside stock value) | tax accounts | item tax x charge share; remainder to last | ([E-STK-RCPT-DLV-314](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-314)) |
| Purchase expense (setting) | purchase expense | contra | valuation rate x stock quantity - landed, rounded | ([E-STK-RCPT-DLV-315](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-315)) |

- Lines that qualify for none of this but have stock in unmapped warehouses raise an informational notice; assets with landed cost are revalued. ([E-STK-RCPT-DLV-309](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-309), [E-STK-RCPT-DLV-316](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-316))
- Stock value by line and warehouse is read from the stock ledger. ([E-STK-RCPT-DLV-327](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-327))

#### STK-R-182 Provisional accounting for services
When enabled, a non-stock line with a provisional account credits the provision and debits the expense at base amount, instead of normal receipt accounting. ([E-STK-RCPT-DLV-296](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-296), [E-STK-RCPT-DLV-370](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-370))
- Invoicing reverses it: direct lines min(invoiced, received) x receipt rate x exchange rate; order-only invoices consume open receipt quantity oldest first and releases are restored newest first; debit notes restore. ([E-STK-RCPT-DLV-370](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-370), [E-STK-RCPT-DLV-371](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-371), [E-STK-RCPT-DLV-384](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-384), [E-STK-RCPT-DLV-385](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-385))
- Posted versus replayed values are reconciled with ratios to 9 decimals (zero when not positive). ([E-STK-RCPT-DLV-372](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-372), [E-STK-RCPT-DLV-373](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-373), [E-STK-RCPT-DLV-374](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-374)) Open balances = received + returns - direct billed, less other order-only invoicing. ([E-STK-RCPT-DLV-375](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-375), [E-STK-RCPT-DLV-376](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-376), [E-STK-RCPT-DLV-378](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-378), [E-STK-RCPT-DLV-381](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-381), [E-STK-RCPT-DLV-383](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-383))

#### STK-R-183 Normalising ledger lines
Before posting: split by the cost center allocation effective on the date (cumulative rounding per currency; budget checked except during reposting; rounding account not split) ([E-STK-RCPT-DLV-976](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-976), [E-STK-RCPT-DLV-977](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-977)); merge lines with equal keys and drop those whose company amounts round to zero ([E-STK-RCPT-DLV-978](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-978)); then, per currency, move negative amounts to the other side. ([E-STK-RCPT-DLV-979](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-979))

#### STK-R-184 Project consumption and purchase cost
Deliveries refresh consumed material cost once per distinct project. ([E-STK-RCPT-DLV-409](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-409))

### 4.29 Cross-document checks on both sides

#### STK-R-190 Reference and rate comparison
Referenced header and line fields must be equal (empty source values ignored; returns skip unit and factor); unresolved references stop processing. ([E-STK-RCPT-DLV-947](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-947)) Rate check: round(rate - source rate) then absolute value must be below 0.01; with action Stop all mismatches are refused together unless the override role is held, else warnings. ([E-STK-RCPT-DLV-948](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-948))

#### STK-R-191 Over-delivery and sign checks
After progress is written: returns must not have positive quantity and others must not have negative quantity; negative rates are refused unless allowed. Against invoice lines any excess above 0.01 is refused; otherwise excess % = (accumulated - reference) / reference x 100 may not exceed the item's allowance (else the global one) by more than 0.01 points unless the override role is held (then a warning). ([E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034))

- The excess test covers only stock items and active product bundle parents and skips rows with a zero reference quantity; the override role does not apply to pick list or return progress. ([E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034))

#### STK-R-192 Reserved, picked and serial checks on delivery
- A line's warehouse must be one with open reservations for its order line; an empty one is filled from the oldest reservation. ([E-STK-RCPT-DLV-1035](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1035))
- Line item must equal the pick line's item. ([E-STK-RCPT-DLV-1038](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1038))
- A standalone return must not include serials recorded for another customer. ([E-STK-RCPT-DLV-1041](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1041))
- Order lines demanding produced-serial delivery need reserved serials and only those may be delivered. ([E-STK-RCPT-DLV-1043](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1043))
- Package and typed serial or batch text must agree; missing packages are created (picked automatically when the setting is on) before posting ([E-STK-RCPT-DLV-1046](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1046)); lines from a pick list copy its package less what earlier deliveries took ([E-STK-RCPT-DLV-1039](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1039)); remaining packed lines get one and are checked for disabled or expired batches ([E-STK-RCPT-DLV-1042](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1042)); returns get an inward package from what is still returnable, refusing when nothing is available. ([E-STK-RCPT-DLV-1044](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1044))

#### STK-R-193 Reservation consumption by delivery
Submission consumes open reservations for the order line and warehouse (serial or batch first, then by creation), marking serials delivered and taking batch or quantity balances ([E-STK-RCPT-DLV-1036](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1036)); cancellation gives back what other submitted deliveries and invoices do not hold. ([E-STK-RCPT-DLV-1037](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1037)) Pick lists of the note are recalculated. ([E-STK-RCPT-DLV-1040](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1040)) Cancellation releases batch and serial packages (batch records are not deleted). ([E-STK-RCPT-DLV-1045](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1045))

#### STK-R-194 Tracking package checks on receipts and deliveries
- A package already posted is refused ([E-STK-RCPT-DLV-989](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-989)); package company must match; outward package warehouse must match ([E-STK-RCPT-DLV-990](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-990)); changed serialized packages must have serials in that warehouse. ([E-STK-RCPT-DLV-991](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-991))
- A typed serial in stock must belong to the typed batch; text is normalised. ([E-STK-RCPT-DLV-992](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-992))
- Disabled batches and batches expired before posting are refused (expiry on the day passes; returns, cancellations and consolidated documents skip). ([E-STK-RCPT-DLV-993](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-993), [E-STK-RCPT-DLV-994](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-994))
- Customer-provided items are zero-valued; same-unit factor is reset to 1. ([E-STK-RCPT-DLV-995](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-995)) Zero valuation without permission only warns. ([E-STK-RCPT-DLV-996](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-996))
- Mandatory inventory dimensions on stock lines (all three line tables), except cancellation. ([E-STK-RCPT-DLV-988](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-988))

#### STK-R-195 Internal transfers
An internal transfer needs an internal party representing the same company, company currency and a destination (delivery) or source (receipt) warehouse per line; otherwise transfer warehouses are cleared. ([E-STK-RCPT-DLV-997](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-997))
- A receipt may share but not precede the delivery's posting instant. ([E-STK-RCPT-DLV-998](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-998))
- Received totals per delivery line and component (returns netted, replaced bundle parents) plus the separately rounded allowance must not be exceeded. ([E-STK-RCPT-DLV-999](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-999), [E-STK-RCPT-DLV-1000](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1000))
- A price list must be valid for both buying and selling except internally; a counterparty is required. ([E-STK-RCPT-DLV-969](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-969))

#### STK-R-196 Approval and credit
Approval: skip when no rules exist; both documents use company base grand total; delivery supplies line discounts (average discount = 100 - 100 x discounted / list; item-based discount is the larger of entered and implicit discount). ([E-STK-RCPT-DLV-955](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-955), [E-STK-RCPT-DLV-956](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-956))
Credit exposure = ledger balance + unbilled part of open orders (or delivered-not-billed when the order check is bypassed) + standalone deliveries not yet billed or returned, prorated to base gross. ([E-STK-RCPT-DLV-959](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-959), [E-STK-RCPT-DLV-960](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-960))

#### STK-R-197 Capacity check
Whenever an enabled putaway rule exists, net positive movement per item and warehouse (accepted and rejected in; source out; for internal receipts accepted plus rejected out; bundle components in place of parents, with target legs) must not exceed free capacity = max(0, capacity - today's balance). ([E-STK-RCPT-DLV-1005](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1005), [E-STK-RCPT-DLV-1006](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1006), [E-STK-RCPT-DLV-1007](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1007))

#### STK-R-198 Putaway on receipts
With putaway on (not on returns), lines are split across rules by priority then free space; space is shared across lines; share = min(demand, free) / factor, floored for whole units; rejected quantity stays on the first share; unplaced demand warns on draft and refuses on submit; rounding loss refuses. ([E-STK-RCPT-DLV-276](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-276), [E-STK-RCPT-DLV-277](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-277)) Tracking packages are sliced sequentially across the split lines, reusing the original only for the first line. ([E-STK-RCPT-DLV-974](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-974), [E-STK-RCPT-DLV-975](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-975))

### 4.30 Side effects of purchase receipts

#### STK-R-185 Reservations from a receipt
With reservation and automatic reservation on (non-return), order-linked lines reserve for their sales orders, skipping future-dated receipts with a warning. ([E-STK-RCPT-DLV-319](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-319)) Production plan demand is reserved after that (outside returns, with reservation enabled, only for plans that opted in): required BOM quantity - already reserved, shared across lines, then transferred on to work orders. ([E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289), [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320), [E-STK-RCPT-DLV-321](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-321), [E-STK-RCPT-DLV-322](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-322))

#### STK-R-186 Assets and prices
On submission of an ordinary receipt, automatic-asset items create draft assets (one grouped or one per whole unit), requiring a naming series and line location; purchase value = valuation rate x factor x quantity. ([E-STK-RCPT-DLV-961](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-961), [E-STK-RCPT-DLV-962](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-962)) Cancellation deletes automatic assets and movements; a submitted manual asset blocks. ([E-STK-RCPT-DLV-963](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-963)) The last purchase rate comes from the latest submitted external order, receipt or invoice line (ties favour order, then receipt). ([E-STK-RCPT-DLV-965](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-965))

#### STK-R-187 Mapping receipts onward
- Invoice draft: pending = accepted (or received when rejects are billed) - invoiced - returned; rejects cleared. ([E-STK-RCPT-DLV-356](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-356))
- Merging taxes on mapping combines charges of equal account and cost center, otherwise appends them as actual amounts with their item details. ([E-STK-RCPT-DLV-966](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-966), [E-STK-RCPT-DLV-967](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-967))
- Payment terms of the invoice: an order shared by all lines may supply them ([E-STK-RCPT-DLV-981](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-981)); amounts exclude write-off and advances ([E-STK-RCPT-DLV-982](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-982)); portions round separately and earlier payments are deducted ([E-STK-RCPT-DLV-984](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-984), [E-STK-RCPT-DLV-985](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-985)); template dates from the effective date ([E-STK-RCPT-DLV-986](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-986)). These belong to the invoicing pages and are listed here because the source mapping computes them.
- Invoice links of an internal receipt are matched back from the purchase invoice. ([E-STK-RCPT-DLV-358](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-358)) Invoiced quantity per receipt line excludes returns unless receipt billing updates are on. ([E-STK-RCPT-DLV-360](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-360))

#### STK-R-188 Receipt and delivery form actions
The forms offer downstream documents by status (return, stock entry, invoice, retention, debit note, landed cost, internal receipt), close and reopen, ledger views, a sample retention transfer, putaway, trip stops and bulk creation. ([E-STK-RCPT-DLV-389](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-389), [E-STK-RCPT-DLV-1009](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1009), [E-STK-RCPT-DLV-1012](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1012), [E-STK-RCPT-DLV-1013](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1013), [E-STK-RCPT-DLV-1014](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1014), [E-STK-RCPT-DLV-1017](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1017), [E-STK-RCPT-DLV-1022](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1022), [E-STK-RCPT-DLV-1049](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1049)) Bulk drafts are inserted without validation. ([E-STK-RCPT-DLV-1049](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1049)) (see Do not copy) Selecting an item copies its sample maximum and checks it (STK-R-049). ([E-STK-RCPT-DLV-392](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-392)) Product bundle picking offers enabled bundles. ([E-STK-RCPT-DLV-1051](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1051)) Company-side shipment contacts need the user's name, email and a phone. ([E-STK-RCPT-DLV-1020](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1020)) Charge currency and rate are set from the account. ([E-STK-RCPT-DLV-1025](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1025)) Readings are re-parsed with the saving user's format. ([E-STK-RCPT-DLV-1055](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1055)) Inspection link writes stamp and notify the referenced document. ([E-STK-RCPT-DLV-1053](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1053))

#### STK-R-173 Numeric precision and rounding
- Decimal places: field precision first; currency fields then the configured currency precision (zero allowed) or number-format precision; other fields the float precision, else 3. ([E-STK-RCPT-DLV-394](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-394))
- Conversion: null is zero, thousands separators removed, rounding only when a precision is given; method = override, else system setting, else legacy banker's. An unknown method refuses. ([E-STK-RCPT-DLV-395](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-395))
- Legacy: scaled value rounded to 8 places; exact half goes to even at zero precision, otherwise toward positive infinity. ([E-STK-RCPT-DLV-396](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-396)) Modern banker's: ties to even with a binary tolerance. ([E-STK-RCPT-DLV-397](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-397)) Commercial: ties away from zero for large magnitudes, otherwise nudge by one spacing then ties to even. ([E-STK-RCPT-DLV-398](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-398))

#### STK-R-174 Serial exclusions for installation
When source serial text exists, serials returned by submitted returns of the delivery line are removed from it; a serial repeated in the original text refuses; order is kept; no count check. ([E-STK-RCPT-DLV-980](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-980))
