---
title: "Subcontracting"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 11
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (4,653 lines of logic in 39 files). **309 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **27 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below are written in full as E-SUBCON-nnn; a range such as [E-SUBCON-107](/kb/rules/e-subcon-1/#e-subcon-107) to [E-SUBCON-112](/kb/rules/e-subcon-1/#e-subcon-112) means every rule between the two.

## Purpose and scope

The area covers two mirror-image businesses.

| Flow | Who does the work | Documents |
|---|---|---|
| Outward subcontracting: the company buys a processing service | A supplier (job worker) makes finished goods from the company's material | Purchase Order, then Subcontracting Order, then Subcontracting Receipt, then a Purchase Receipt for the service |
| Inward subcontracting: the company sells a processing service | The company makes finished goods from the customer's material | Sales Order, then Subcontracting Inward Order, then stock entries and work orders |

A Subcontracting BOM links a finished good to the non-stock service item that is bought or sold for it. The building of the raw material list, material transfers, stock entry side effects, stock ledger valuation, reservations and tax calculation are shared routines that live partly outside this package; the rules here cover what the subcontracting documents do and how they call those routines.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Subcontracting BOM | Active recipe tying a finished good to a service item | `finished_good`, `finished_good_qty`, `finished_good_bom`, `service_item`, `service_item_qty`, `conversion_factor`, `is_active` | Item, BOM | Not submittable; named `SB-####`; renameable | [E-SUBCON-001](/kb/rules/e-subcon-1/#e-subcon-001) to [E-SUBCON-003](/kb/rules/e-subcon-1/#e-subcon-003) |
| Subcontracting Inward Order | A customer's job-work order | `sales_order`, `customer`, `customer_warehouse`, status and percentages | Sales Order, Work Order, Stock Entry | Submittable | [E-SUBCON-004](/kb/rules/e-subcon-1/#e-subcon-004) to [E-SUBCON-009](/kb/rules/e-subcon-1/#e-subcon-009) |
| Subcontracting Inward Order Item | A finished good to produce | `item_code`, `qty`, `bom`, produced, loss, delivered and returned quantities | Sales Order row | Child of the inward order | [E-SUBCON-010](/kb/rules/e-subcon-1/#e-subcon-010) to [E-SUBCON-012](/kb/rules/e-subcon-1/#e-subcon-012) |
| Subcontracting Inward Order Received Item | A raw material of one finished good | required, received, consumed, returned and work order quantities; `is_customer_provided_item`, `rate` | Finished good row (`reference_name`) | Child | [E-SUBCON-013](/kb/rules/e-subcon-1/#e-subcon-013) to [E-SUBCON-016](/kb/rules/e-subcon-1/#e-subcon-016) |
| Subcontracting Inward Order Secondary Item | A co-product, by-product, scrap or extra finished good produced | `produced_qty`, `delivered_qty`, `warehouse`, `secondary_item_type` | Finished good row | Child | [E-SUBCON-017](/kb/rules/e-subcon-1/#e-subcon-017), [E-SUBCON-018](/kb/rules/e-subcon-1/#e-subcon-018) |
| Subcontracting Inward Order Service Item | The service being sold | `item_code`, `qty`, `rate`, `fg_item`, `fg_item_qty` | Sales Order row | Child | [E-SUBCON-019](/kb/rules/e-subcon-1/#e-subcon-019) to [E-SUBCON-022](/kb/rules/e-subcon-1/#e-subcon-022) |
| Subcontracting Order | Order placed on a job worker | `purchase_order`, `supplier`, `supplier_warehouse`, costs, `per_received`, `reserve_stock` | Purchase Order | Submittable | [E-SUBCON-023](/kb/rules/e-subcon-1/#e-subcon-023) to [E-SUBCON-029](/kb/rules/e-subcon-1/#e-subcon-029) |
| Subcontracting Order Item | Finished good ordered | `qty`, `bom`, `rm_cost_per_qty`, `service_cost_per_qty`, `additional_cost_per_qty`, `rate` | Purchase Order row, Material Request, Job Card | Child | [E-SUBCON-030](/kb/rules/e-subcon-1/#e-subcon-030) to [E-SUBCON-033](/kb/rules/e-subcon-1/#e-subcon-033) |
| Subcontracting Order Service Item | Service being bought | `qty`, `rate` in supplier currency, base values, `fg_item` | Purchase Order row | Child | [E-SUBCON-034](/kb/rules/e-subcon-1/#e-subcon-034), [E-SUBCON-035](/kb/rules/e-subcon-1/#e-subcon-035) |
| Subcontracting Order Supplied Item | Material to send to the supplier | `required_qty`, `supplied_qty`, `consumed_qty`, `returned_qty`, `stock_reserved_qty`, `reserve_warehouse` | Order line | Child | [E-SUBCON-036](/kb/rules/e-subcon-1/#e-subcon-036) to [E-SUBCON-038](/kb/rules/e-subcon-1/#e-subcon-038) |
| Subcontracting Receipt | Receipt of processed goods, or a return of them | `supplier_warehouse`, `is_return`, `return_against`, additional costs | Subcontracting Order, Purchase Receipt | Submittable | [E-SUBCON-039](/kb/rules/e-subcon-1/#e-subcon-039) to [E-SUBCON-047](/kb/rules/e-subcon-1/#e-subcon-047), [E-SUBCON-076](/kb/rules/e-subcon-1/#e-subcon-076), [E-SUBCON-294](/kb/rules/e-subcon-3/#e-subcon-294) |
| Subcontracting Receipt Item | Finished good or secondary item received | accepted, rejected and process loss quantities, cost per unit fields, `rate`, `amount` | Order row, Job Card | Child | [E-SUBCON-048](/kb/rules/e-subcon-1/#e-subcon-048) to [E-SUBCON-054](/kb/rules/e-subcon-1/#e-subcon-054) |
| Subcontracting Receipt Supplied Item | Raw material consumed | `consumed_qty`, `rate`, `amount`, batch or serial data | Receipt line (`reference_name`) | Child | [E-SUBCON-055](/kb/rules/e-subcon-1/#e-subcon-055) to [E-SUBCON-058](/kb/rules/e-subcon-1/#e-subcon-058) |

## Lifecycle and states

| Document | Statuses | How the status is derived | Rules |
|---|---|---|---|
| Subcontracting Order | Draft, Open, Partial Material Transferred, Material Transferred, Partially Received, Completed, Closed, Cancelled | `per_received` first, then material transfer totals per raw material | [E-SUBCON-172](/kb/rules/e-subcon-2/#e-subcon-172) to [E-SUBCON-174](/kb/rules/e-subcon-2/#e-subcon-174), [E-SUBCON-310](/kb/rules/e-subcon-3/#e-subcon-310), [E-SUBCON-318](/kb/rules/e-subcon-3/#e-subcon-318) |
| Subcontracting Receipt | Draft, Completed, Return, Return Issued, Cancelled | Return flag and `per_returned` | [E-SUBCON-273](/kb/rules/e-subcon-3/#e-subcon-273) |
| Subcontracting Inward Order | Draft, Open, Ongoing, Produced, Delivered, Returned, Closed, Cancelled | Returned, then delivered, then produced percentage, then whether material arrived | [E-SUBCON-131](/kb/rules/e-subcon-2/#e-subcon-131), [E-SUBCON-132](/kb/rules/e-subcon-2/#e-subcon-132), [E-SUBCON-306](/kb/rules/e-subcon-3/#e-subcon-306) |

Points to note:
- Only Closed can be set by hand (or an empty status to re-derive it). This needs write permission on a submitted order ([E-SUBCON-306](/kb/rules/e-subcon-3/#e-subcon-306), [E-SUBCON-318](/kb/rules/e-subcon-3/#e-subcon-318)). A recalculation without an explicit status can move an order out of Closed ([E-SUBCON-132](/kb/rules/e-subcon-2/#e-subcon-132), [E-SUBCON-172](/kb/rules/e-subcon-2/#e-subcon-172)).
- A return receipt re-derives the order status but leaves a Closed order Closed ([E-SUBCON-310](/kb/rules/e-subcon-3/#e-subcon-310)). Closing a sales order closes its submitted inward orders ([E-SUBCON-150](/kb/rules/e-subcon-2/#e-subcon-150)), and closing a subcontracted purchase order closes its subcontracting orders ([E-SUBCON-190](/kb/rules/e-subcon-2/#e-subcon-190)).
- Cancelling a Subcontracting Order does not itself cancel its reservation entries ([E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175)), whereas cancelling an inward order does ([E-SUBCON-130](/kb/rules/e-subcon-2/#e-subcon-130)).
- A Closed order cannot be changed while its sales order or purchase order is Closed or On Hold ([E-SUBCON-132](/kb/rules/e-subcon-2/#e-subcon-132), [E-SUBCON-172](/kb/rules/e-subcon-2/#e-subcon-172)).
- Closing a Subcontracting Order releases its reservations ([E-SUBCON-173](/kb/rules/e-subcon-2/#e-subcon-173), [E-SUBCON-182](/kb/rules/e-subcon-2/#e-subcon-182), [E-SUBCON-183](/kb/rules/e-subcon-2/#e-subcon-183)). A Closed or On Hold order also blocks submitting and cancelling non-return receipts ([E-SUBCON-209](/kb/rules/e-subcon-2/#e-subcon-209)).

## Main flows

### Outward

1. Define the Subcontracting BOM ([E-SUBCON-107](/kb/rules/e-subcon-1/#e-subcon-107) to [E-SUBCON-112](/kb/rules/e-subcon-1/#e-subcon-112)). On a subcontracted purchase or sales order, its ratio keeps service quantity and finished good quantity in step ([E-SUBCON-118](/kb/rules/e-subcon-1/#e-subcon-118), [E-SUBCON-119](/kb/rules/e-subcon-1/#e-subcon-119)).
2. Create the Subcontracting Order from a submitted subcontracted purchase order. Lines are built from the service rows using the open quantity ([E-SUBCON-064](/kb/rules/e-subcon-1/#e-subcon-064), [E-SUBCON-171](/kb/rules/e-subcon-2/#e-subcon-171)), then validated ([E-SUBCON-155](/kb/rules/e-subcon-2/#e-subcon-155) to [E-SUBCON-162](/kb/rules/e-subcon-2/#e-subcon-162)) and costed ([E-SUBCON-163](/kb/rules/e-subcon-2/#e-subcon-163) to [E-SUBCON-167](/kb/rules/e-subcon-2/#e-subcon-167)).
3. Submit. Status, the purchase order's `subcontracted_qty` and reservations are updated ([E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175), [E-SUBCON-176](/kb/rules/e-subcon-2/#e-subcon-176), [E-SUBCON-179](/kb/rules/e-subcon-2/#e-subcon-179), [E-SUBCON-180](/kb/rules/e-subcon-2/#e-subcon-180)).
4. Send material to the supplier with a stock entry, allowed up to the transfer allowance ([E-SUBCON-072](/kb/rules/e-subcon-1/#e-subcon-072), [E-SUBCON-073](/kb/rules/e-subcon-1/#e-subcon-073), [E-SUBCON-075](/kb/rules/e-subcon-1/#e-subcon-075)). Unused material can be brought back ([E-SUBCON-071](/kb/rules/e-subcon-1/#e-subcon-071)).
5. Make the Subcontracting Receipt from the order ([E-SUBCON-070](/kb/rules/e-subcon-1/#e-subcon-070), [E-SUBCON-079](/kb/rules/e-subcon-1/#e-subcon-079), [E-SUBCON-186](/kb/rules/e-subcon-2/#e-subcon-186) to [E-SUBCON-189](/kb/rules/e-subcon-2/#e-subcon-189), [E-SUBCON-317](/kb/rules/e-subcon-3/#e-subcon-317)).
6. Validate and submit the receipt ([E-SUBCON-196](/kb/rules/e-subcon-2/#e-subcon-196) to [E-SUBCON-206](/kb/rules/e-subcon-2/#e-subcon-206), [E-SUBCON-240](/kb/rules/e-subcon-2/#e-subcon-240), [E-SUBCON-268](/kb/rules/e-subcon-3/#e-subcon-268) to [E-SUBCON-271](/kb/rules/e-subcon-3/#e-subcon-271)).
7. Make the service Purchase Receipt, by hand or automatically ([E-SUBCON-281](/kb/rules/e-subcon-3/#e-subcon-281), [E-SUBCON-285](/kb/rules/e-subcon-3/#e-subcon-285) to [E-SUBCON-293](/kb/rules/e-subcon-3/#e-subcon-293)).
8. Return goods if needed: a normal return, or a return of rejected goods ([E-SUBCON-078](/kb/rules/e-subcon-1/#e-subcon-078), [E-SUBCON-283](/kb/rules/e-subcon-3/#e-subcon-283), [E-SUBCON-284](/kb/rules/e-subcon-3/#e-subcon-284)).

### Inward

1. Map a submitted subcontracted Sales Order into a Subcontracting Inward Order ([E-SUBCON-094](/kb/rules/e-subcon-1/#e-subcon-094), [E-SUBCON-128](/kb/rules/e-subcon-2/#e-subcon-128), [E-SUBCON-129](/kb/rules/e-subcon-2/#e-subcon-129)).
2. Validate: sales order not Closed or On Hold, at least one customer material per finished good, warehouse belongs to the customer ([E-SUBCON-121](/kb/rules/e-subcon-2/#e-subcon-121) to [E-SUBCON-127](/kb/rules/e-subcon-2/#e-subcon-127)).
3. Submit ([E-SUBCON-130](/kb/rules/e-subcon-2/#e-subcon-130), [E-SUBCON-133](/kb/rules/e-subcon-2/#e-subcon-133)).
4. Receive the customer's material by stock entry ([E-SUBCON-139](/kb/rules/e-subcon-2/#e-subcon-139) to [E-SUBCON-141](/kb/rules/e-subcon-2/#e-subcon-141)).
5. Create work orders for the producible quantity ([E-SUBCON-134](/kb/rules/e-subcon-2/#e-subcon-134) to [E-SUBCON-137](/kb/rules/e-subcon-2/#e-subcon-137)).
6. Deliver finished goods, and optionally secondary items ([E-SUBCON-144](/kb/rules/e-subcon-2/#e-subcon-144) to [E-SUBCON-146](/kb/rules/e-subcon-2/#e-subcon-146), [E-SUBCON-307](/kb/rules/e-subcon-3/#e-subcon-307)).
7. Take customer returns of finished goods, or send unused material back ([E-SUBCON-142](/kb/rules/e-subcon-2/#e-subcon-142), [E-SUBCON-143](/kb/rules/e-subcon-2/#e-subcon-143), [E-SUBCON-147](/kb/rules/e-subcon-2/#e-subcon-147) to [E-SUBCON-149](/kb/rules/e-subcon-2/#e-subcon-149)).

### Order of processing on receipt submit and cancel

Submit ([E-SUBCON-204](/kb/rules/e-subcon-2/#e-subcon-204)): refuse closed orders (non-returns), check quantities against the BOM, update order received quantity and status, make return or legacy bundles, validate returned serials, update reservations, post the stock ledger, set consumed quantities on the order, check consumed batches, post the general ledger, queue reposting, update status, auto-create the Purchase Receipt, update job cards and production plan. Before submission, validation rebuilds supplied rows, applies the posting time rule, computes costs and rebuilds secondary rows of new documents ([E-SUBCON-196](/kb/rules/e-subcon-2/#e-subcon-196), [E-SUBCON-198](/kb/rules/e-subcon-2/#e-subcon-198), [E-SUBCON-199](/kb/rules/e-subcon-2/#e-subcon-199)). The linked order statuses are re-derived once, without bin or work order refresh ([E-SUBCON-310](/kb/rules/e-subcon-3/#e-subcon-310)).

Cancel ([E-SUBCON-207](/kb/rules/e-subcon-2/#e-subcon-207)): refuse closed orders (non-returns), recompute order figures and status, reverse the stock ledger and reservations, cancel and repost ledger entries, set status, delete automatic batches, update job cards and production plan.

## Calculations

### Order and purchase order quantities

| Figure | How it is computed | Rules |
|---|---|---|
| BOM ratio | `service_item_qty` / `finished_good_qty`; only the side the user changed drives the other | [E-SUBCON-107](/kb/rules/e-subcon-1/#e-subcon-107), [E-SUBCON-119](/kb/rules/e-subcon-1/#e-subcon-119) |
| Order conversion factor | purchase order `qty` / `fg_item_qty` | [E-SUBCON-155](/kb/rules/e-subcon-2/#e-subcon-155) |
| Line quantity from a service row | open quantity (`qty` less `subcontracted_qty`) / factor | [E-SUBCON-171](/kb/rules/e-subcon-2/#e-subcon-171) |
| Client-side edit | service quantity and amounts follow the line quantity | [E-SUBCON-059](/kb/rules/e-subcon-1/#e-subcon-059), [E-SUBCON-060](/kb/rules/e-subcon-1/#e-subcon-060), [E-SUBCON-091](/kb/rules/e-subcon-1/#e-subcon-091) |
| Inward factor and service rows | `stock_qty` / `fg_item_qty`; service rows rebuilt from the sales order | [E-SUBCON-121](/kb/rules/e-subcon-2/#e-subcon-121), [E-SUBCON-127](/kb/rules/e-subcon-2/#e-subcon-127) |

### Order costing

The sequence is in [E-SUBCON-163](/kb/rules/e-subcon-2/#e-subcon-163). Service amounts are converted to company currency ([E-SUBCON-164](/kb/rules/e-subcon-2/#e-subcon-164)), service cost per unit is matched to the line by purchase order row ([E-SUBCON-165](/kb/rules/e-subcon-2/#e-subcon-165)), material cost per unit comes from BOM base rates ([E-SUBCON-166](/kb/rules/e-subcon-2/#e-subcon-166)), and the line rate is material plus service plus additional cost per unit ([E-SUBCON-167](/kb/rules/e-subcon-2/#e-subcon-167)).

### Receipt quantities

- Mapped quantity is the chosen quantity or ordered less received, with process loss taken off the accepted part; the mapped `amount` is nevertheless the whole outstanding quantity times rate ([E-SUBCON-188](/kb/rules/e-subcon-2/#e-subcon-188)).
- Process loss on whole-number units is rounded on the cumulative quantity, so partial receipts add up ([E-SUBCON-189](/kb/rules/e-subcon-2/#e-subcon-189)).
- `received_qty` = accepted + rejected + process loss ([E-SUBCON-217](/kb/rules/e-subcon-2/#e-subcon-217)).

### Receipt costing

Sequence: [E-SUBCON-240](/kb/rules/e-subcon-2/#e-subcon-240) and [E-SUBCON-241](/kb/rules/e-subcon-2/#e-subcon-241).

| Step | Summary | Rules |
|---|---|---|
| Material cost | `consumed_qty` x `rate`, summed per finished good, divided by `received_qty` or `qty` | [E-SUBCON-259](/kb/rules/e-subcon-3/#e-subcon-259), [E-SUBCON-260](/kb/rules/e-subcon-3/#e-subcon-260) |
| Work order costs | Additional and corrective operation cost for final operations; rows rebuilt each time, chosen account kept | [E-SUBCON-244](/kb/rules/e-subcon-2/#e-subcon-244) to [E-SUBCON-247](/kb/rules/e-subcon-3/#e-subcon-247) |
| Order cost share | What each order cost row has left, times the share of pending quantity this receipt takes, never reversing sign | [E-SUBCON-248](/kb/rules/e-subcon-3/#e-subcon-248) to [E-SUBCON-252](/kb/rules/e-subcon-3/#e-subcon-252) |
| Spread over rows | Targeted rows first; the rest by quantity or amount with running-total rounding | [E-SUBCON-242](/kb/rules/e-subcon-2/#e-subcon-242), [E-SUBCON-243](/kb/rules/e-subcon-2/#e-subcon-243), [E-SUBCON-257](/kb/rules/e-subcon-3/#e-subcon-257), [E-SUBCON-258](/kb/rules/e-subcon-3/#e-subcon-258) |
| Unit rate | material + service + additional + landed - secondary | [E-SUBCON-264](/kb/rules/e-subcon-3/#e-subcon-264) |
| Final amount | gross on `received_qty`, reduced by the percentage given to secondary rows | [E-SUBCON-265](/kb/rules/e-subcon-3/#e-subcon-265), [E-SUBCON-267](/kb/rules/e-subcon-3/#e-subcon-267) |

### Secondary items

- Rows are removed and rebuilt from the BOM of each finished good row; manual edits to them are lost ([E-SUBCON-222](/kb/rules/e-subcon-2/#e-subcon-222), [E-SUBCON-233](/kb/rules/e-subcon-2/#e-subcon-233), [E-SUBCON-239](/kb/rules/e-subcon-2/#e-subcon-239)).
- Quantities are differences of rounded running totals ([E-SUBCON-234](/kb/rules/e-subcon-2/#e-subcon-234), [E-SUBCON-235](/kb/rules/e-subcon-2/#e-subcon-235)).
- Three pricing methods: `Manual` (BOM cost per unit, [E-SUBCON-236](/kb/rules/e-subcon-2/#e-subcon-236)), `Valuation Rate` (warehouse valuation with BOM fallback, [E-SUBCON-232](/kb/rules/e-subcon-2/#e-subcon-232), [E-SUBCON-237](/kb/rules/e-subcon-2/#e-subcon-237), [E-SUBCON-261](/kb/rules/e-subcon-3/#e-subcon-261)) and percentage of finished good cost ([E-SUBCON-229](/kb/rules/e-subcon-2/#e-subcon-229), [E-SUBCON-231](/kb/rules/e-subcon-2/#e-subcon-231), [E-SUBCON-238](/kb/rules/e-subcon-2/#e-subcon-238)).

### Returns

| Topic | Rules |
|---|---|
| Original rows are loaded; secondary rows are linked to them, including pre-version-16 rows | [E-SUBCON-223](/kb/rules/e-subcon-2/#e-subcon-223) to [E-SUBCON-225](/kb/rules/e-subcon-2/#e-subcon-225) |
| The last finished goods take the secondary remainder; rows that round to nothing are dropped | [E-SUBCON-226](/kb/rules/e-subcon-2/#e-subcon-226), [E-SUBCON-228](/kb/rules/e-subcon-2/#e-subcon-228), [E-SUBCON-315](/kb/rules/e-subcon-3/#e-subcon-315) |
| The cost share moved to secondary items comes from the returned receipt | [E-SUBCON-230](/kb/rules/e-subcon-2/#e-subcon-230) |
| Secondary rate comes from the returned stock ledger | [E-SUBCON-261](/kb/rules/e-subcon-3/#e-subcon-261), [E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262) |
| Additional cost per unit and cost rows are derived from the returned receipt, scaled negatively; some order costs stay behind | [E-SUBCON-253](/kb/rules/e-subcon-3/#e-subcon-253) to [E-SUBCON-256](/kb/rules/e-subcon-3/#e-subcon-256) |
| Service and secondary cost per unit are copied; accepted rows are scaled by the received ratio | [E-SUBCON-263](/kb/rules/e-subcon-3/#e-subcon-263), [E-SUBCON-266](/kb/rules/e-subcon-3/#e-subcon-266) |

### Inward quantities

| Figure | How | Rules |
|---|---|---|
| Producible quantity | Limited by the scarcest customer material and by open work orders | [E-SUBCON-135](/kb/rules/e-subcon-2/#e-subcon-135), [E-SUBCON-136](/kb/rules/e-subcon-2/#e-subcon-136) |
| Material still to receive | required - received + returned + process loss share, not below zero | [E-SUBCON-140](/kb/rules/e-subcon-2/#e-subcon-140) |
| Material returnable | received - work order - returned | [E-SUBCON-143](/kb/rules/e-subcon-2/#e-subcon-143) |
| Finished goods deliverable | produced (capped at ordered unless over-delivery is allowed) - delivered | [E-SUBCON-145](/kb/rules/e-subcon-2/#e-subcon-145) |
| Secondary deliverable | produced - delivered | [E-SUBCON-146](/kb/rules/e-subcon-2/#e-subcon-146) |
| Returnable finished goods | delivered - returned | [E-SUBCON-148](/kb/rules/e-subcon-2/#e-subcon-148) |
| Produced and loss | Summed from submitted work orders | [E-SUBCON-153](/kb/rules/e-subcon-2/#e-subcon-153) |
| Percentages | Rounded to 2 decimals | [E-SUBCON-131](/kb/rules/e-subcon-2/#e-subcon-131) |

### Other quantity roll-ups

- Purchase order `subcontracted_qty`, snapped to the full quantity when complete ([E-SUBCON-176](/kb/rules/e-subcon-2/#e-subcon-176)); sales order `subcontracted_qty` ([E-SUBCON-133](/kb/rules/e-subcon-2/#e-subcon-133)).
- Order `received_qty` and `per_received`, and return roll-ups ([E-SUBCON-193](/kb/rules/e-subcon-2/#e-subcon-193), [E-SUBCON-272](/kb/rules/e-subcon-3/#e-subcon-272)).
- Bin ordered and reserved quantities ([E-SUBCON-168](/kb/rules/e-subcon-2/#e-subcon-168), [E-SUBCON-169](/kb/rules/e-subcon-2/#e-subcon-169)), work order material quantities ([E-SUBCON-170](/kb/rules/e-subcon-2/#e-subcon-170), [E-SUBCON-185](/kb/rules/e-subcon-2/#e-subcon-185)), job cards and production plan ([E-SUBCON-210](/kb/rules/e-subcon-2/#e-subcon-210), [E-SUBCON-211](/kb/rules/e-subcon-2/#e-subcon-211), [E-SUBCON-214](/kb/rules/e-subcon-2/#e-subcon-214)).
- Reservation quantities ([E-SUBCON-181](/kb/rules/e-subcon-2/#e-subcon-181), [E-SUBCON-183](/kb/rules/e-subcon-2/#e-subcon-183)), and material still at the supplier for one order ([E-SUBCON-177](/kb/rules/e-subcon-2/#e-subcon-177)).
- On a receipt that draws on reserved stock, the reservation usage is updated from `consumed_qty` ([E-SUBCON-282](/kb/rules/e-subcon-3/#e-subcon-282)). The form also learns whether rejected quantity is still to be returned ([E-SUBCON-195](/kb/rules/e-subcon-2/#e-subcon-195)).

## Ledger postings

Within this package only the receipt posts to the general ledger, and only under perpetual inventory ([E-SUBCON-274](/kb/rules/e-subcon-3/#e-subcon-274)). Cancellation reverses ([E-SUBCON-207](/kb/rules/e-subcon-2/#e-subcon-207)).

| Event | Debit | Credit | Amount | Rules |
|---|---|---|---|---|
| Finished good into stock | Warehouse inventory account | Row expense account | Stock value difference (the expense credit is net of service cost) | [E-SUBCON-275](/kb/rules/e-subcon-3/#e-subcon-275) |
| Service cost | (part of the stock debit) | Service expense account, else expense account | service cost per unit x service quantity | [E-SUBCON-275](/kb/rules/e-subcon-3/#e-subcon-275) |
| Unstocked difference | Company `stock_adjustment_account` | Row expense account | row amount - stock value difference, signed | [E-SUBCON-276](/kb/rules/e-subcon-3/#e-subcon-276) |
| Additional costs | Row expense account | Each cost row's account | cost per unit x `received_qty`; cost row amount | [E-SUBCON-278](/kb/rules/e-subcon-3/#e-subcon-278) |
| Material consumed | Material or row expense account | Supplier warehouse inventory account | material row amount | [E-SUBCON-279](/kb/rules/e-subcon-3/#e-subcon-279) |
| Landed cost | Item expense account, as a negative credit | Charge account | voucher charge entry amount | [E-SUBCON-280](/kb/rules/e-subcon-3/#e-subcon-280) |

A non-group warehouse for which no inventory account can be found (own, ancestor, company default or only stock account) refuses the operation; only a row for which no account results without a refusal, such as one without a warehouse, skips its finished good lines and is listed in a message ([E-SUBCON-277](/kb/rules/e-subcon-3/#e-subcon-277)). Stock ledger movements: material leaves the supplier warehouse, accepted and rejected goods enter their warehouses ([E-SUBCON-200](/kb/rules/e-subcon-2/#e-subcon-200)).

## Validations by document

| Document | Check | Rules |
|---|---|---|
| Subcontracting BOM | Finished good enabled, stock, subcontracted, with BOM; BOM of the item or template, active and submitted while the record is active | [E-SUBCON-108](/kb/rules/e-subcon-1/#e-subcon-108), [E-SUBCON-109](/kb/rules/e-subcon-1/#e-subcon-109) |
| Subcontracting BOM | Service item enabled and non-stock; positive quantities; one active record per finished good | [E-SUBCON-110](/kb/rules/e-subcon-1/#e-subcon-110) to [E-SUBCON-112](/kb/rules/e-subcon-1/#e-subcon-112) |
| Subcontracting Order | Purchase order usable; header and rows agree with it; project matches | [E-SUBCON-157](/kb/rules/e-subcon-2/#e-subcon-157), [E-SUBCON-158](/kb/rules/e-subcon-2/#e-subcon-158), [E-SUBCON-160](/kb/rules/e-subcon-2/#e-subcon-160), [E-SUBCON-161](/kb/rules/e-subcon-2/#e-subcon-161) |
| Subcontracting Order | Whole units, enabled units, service rows present and non-stock; the reservation switch is cleared, not refused, when reservation is off | [E-SUBCON-156](/kb/rules/e-subcon-2/#e-subcon-156), [E-SUBCON-159](/kb/rules/e-subcon-2/#e-subcon-159) |
| Subcontracting Order | Reserve warehouse differs from supplier warehouse | [E-SUBCON-162](/kb/rules/e-subcon-2/#e-subcon-162) |
| Subcontracting Order | Manual status: only Closed or empty, write permission, submitted | [E-SUBCON-318](/kb/rules/e-subcon-3/#e-subcon-318) |
| Subcontracting Inward Order | Sales order state, customer material, warehouse, row links | [E-SUBCON-122](/kb/rules/e-subcon-2/#e-subcon-122) to [E-SUBCON-126](/kb/rules/e-subcon-2/#e-subcon-126) |
| Subcontracting Inward Order | Manual status: write permission, submitted, only Closed or empty | [E-SUBCON-306](/kb/rules/e-subcon-3/#e-subcon-306) |
| Subcontracting Receipt | Dates, shared terms, return warehouse, row links, quantities present | [E-SUBCON-198](/kb/rules/e-subcon-2/#e-subcon-198), [E-SUBCON-201](/kb/rules/e-subcon-2/#e-subcon-201) to [E-SUBCON-203](/kb/rules/e-subcon-2/#e-subcon-203), [E-SUBCON-215](/kb/rules/e-subcon-2/#e-subcon-215) |
| Subcontracting Receipt | Secondary rows complete; accepted warehouse rules; consumption covers BOM; consumed batches | [E-SUBCON-205](/kb/rules/e-subcon-2/#e-subcon-205), [E-SUBCON-268](/kb/rules/e-subcon-3/#e-subcon-268) to [E-SUBCON-271](/kb/rules/e-subcon-3/#e-subcon-271) |
| Subcontracting Receipt | Posting date not after today; additional cost accounts in company currency; whole units | [E-SUBCON-198](/kb/rules/e-subcon-2/#e-subcon-198), [E-SUBCON-199](/kb/rules/e-subcon-2/#e-subcon-199) |
| Subcontracting Receipt | Received quantity within the allowance (a named role gets only a warning); sign of quantities matches receipt or return; lines keep the project of their source rows | [E-SUBCON-193](/kb/rules/e-subcon-2/#e-subcon-193), [E-SUBCON-203](/kb/rules/e-subcon-2/#e-subcon-203) |
| Subcontracting Receipt | Putaway capacity; serial and batch bundle not held by another draft; no disabled batch consumed | [E-SUBCON-200](/kb/rules/e-subcon-2/#e-subcon-200), [E-SUBCON-205](/kb/rules/e-subcon-2/#e-subcon-205), [E-SUBCON-206](/kb/rules/e-subcon-2/#e-subcon-206) |
| Subcontracting Receipt | Order cost row used once; targeted cost rows name a finished good | [E-SUBCON-243](/kb/rules/e-subcon-2/#e-subcon-243), [E-SUBCON-248](/kb/rules/e-subcon-3/#e-subcon-248) |
| Purchase Receipt | One non-return receipt per Subcontracting Receipt; preconditions and shared terms | [E-SUBCON-285](/kb/rules/e-subcon-3/#e-subcon-285), [E-SUBCON-286](/kb/rules/e-subcon-3/#e-subcon-286), [E-SUBCON-292](/kb/rules/e-subcon-3/#e-subcon-292), [E-SUBCON-293](/kb/rules/e-subcon-3/#e-subcon-293), [E-SUBCON-106](/kb/rules/e-subcon-1/#e-subcon-106) |

Permissions: role rights are in [E-SUBCON-003](/kb/rules/e-subcon-1/#e-subcon-003), [E-SUBCON-009](/kb/rules/e-subcon-1/#e-subcon-009), [E-SUBCON-029](/kb/rules/e-subcon-1/#e-subcon-029) and [E-SUBCON-047](/kb/rules/e-subcon-1/#e-subcon-047). BOM lookups need read access to Purchase Order or Sales Order ([E-SUBCON-115](/kb/rules/e-subcon-1/#e-subcon-115)). Reserving and unreserving need write permission ([E-SUBCON-308](/kb/rules/e-subcon-3/#e-subcon-308), [E-SUBCON-316](/kb/rules/e-subcon-3/#e-subcon-316)). Internal status updates make no permission check of their own ([E-SUBCON-150](/kb/rules/e-subcon-2/#e-subcon-150), [E-SUBCON-190](/kb/rules/e-subcon-2/#e-subcon-190)). Work order creation makes no explicit permission check ([E-SUBCON-137](/kb/rules/e-subcon-2/#e-subcon-137)), while the stock entry mappings check read on the order and create on the entry ([E-SUBCON-139](/kb/rules/e-subcon-2/#e-subcon-139), [E-SUBCON-142](/kb/rules/e-subcon-2/#e-subcon-142), [E-SUBCON-307](/kb/rules/e-subcon-3/#e-subcon-307)).

Defaults set on the server: BOM choice ([E-SUBCON-113](/kb/rules/e-subcon-1/#e-subcon-113)), receipt expense accounts, cost centres and BOM ([E-SUBCON-197](/kb/rules/e-subcon-2/#e-subcon-197), [E-SUBCON-212](/kb/rules/e-subcon-2/#e-subcon-212), [E-SUBCON-213](/kb/rules/e-subcon-2/#e-subcon-213), [E-SUBCON-216](/kb/rules/e-subcon-2/#e-subcon-216), [E-SUBCON-218](/kb/rules/e-subcon-2/#e-subcon-218), [E-SUBCON-219](/kb/rules/e-subcon-2/#e-subcon-219), [E-SUBCON-309](/kb/rules/e-subcon-3/#e-subcon-309)). Current stock at the supplier is filled on supplied rows ([E-SUBCON-301](/kb/rules/e-subcon-3/#e-subcon-301)), header warehouses are cleared when rows differ ([E-SUBCON-303](/kb/rules/e-subcon-3/#e-subcon-303), [E-SUBCON-312](/kb/rules/e-subcon-3/#e-subcon-312)), and inventory dimensions survive material rebuilding ([E-SUBCON-220](/kb/rules/e-subcon-2/#e-subcon-220)). Under BOM consumption the supplied rows are rebuilt, or only re-rated when they carry batch or serial data ([E-SUBCON-221](/kb/rules/e-subcon-2/#e-subcon-221)).

Browser-only behaviour (pickers, buttons, grid rules, list colours) is in [E-SUBCON-059](/kb/rules/e-subcon-1/#e-subcon-059) to [E-SUBCON-104](/kb/rules/e-subcon-1/#e-subcon-104). A new server must decide which of these checks to enforce itself.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Buying Settings `backflush_raw_materials_of_subcontract_based_on` | BOM mode rebuilds material rows and locks consumed quantity; affects the consumption check | [E-SUBCON-080](/kb/rules/e-subcon-1/#e-subcon-080), [E-SUBCON-221](/kb/rules/e-subcon-2/#e-subcon-221), [E-SUBCON-270](/kb/rules/e-subcon-3/#e-subcon-270) |
| Buying Settings `validate_consumed_qty` | Turns the BOM coverage check on in transfer-based mode | [E-SUBCON-270](/kb/rules/e-subcon-3/#e-subcon-270) |
| Buying Settings `over_transfer_allowance` | Extra material that may be sent | [E-SUBCON-073](/kb/rules/e-subcon-1/#e-subcon-073), [E-SUBCON-154](/kb/rules/e-subcon-2/#e-subcon-154) |
| Buying Settings `auto_create_purchase_receipt` | Saves a draft service Purchase Receipt on submit | [E-SUBCON-281](/kb/rules/e-subcon-3/#e-subcon-281) |
| Stock Settings `over_delivery_receipt_allowance` | How far past 100 percent the receipt button stays available | [E-SUBCON-072](/kb/rules/e-subcon-1/#e-subcon-072), [E-SUBCON-154](/kb/rules/e-subcon-2/#e-subcon-154) |
| Stock Settings `enable_stock_reservation` | Clears `reserve_stock` when off | [E-SUBCON-156](/kb/rules/e-subcon-2/#e-subcon-156) |
| Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` | Inspection after submission | [E-SUBCON-080](/kb/rules/e-subcon-1/#e-subcon-080), [E-SUBCON-194](/kb/rules/e-subcon-2/#e-subcon-194) |
| Selling Settings `allow_delivery_of_overproduced_qty` | Deliver all produced quantity | [E-SUBCON-097](/kb/rules/e-subcon-1/#e-subcon-097), [E-SUBCON-120](/kb/rules/e-subcon-1/#e-subcon-120), [E-SUBCON-145](/kb/rules/e-subcon-2/#e-subcon-145) |
| Selling Settings `deliver_secondary_items` | Include secondary items in deliveries | [E-SUBCON-146](/kb/rules/e-subcon-2/#e-subcon-146) |
| Manufacturing Settings corrective cost switch | Adds corrective operation cost to valuation | [E-SUBCON-247](/kb/rules/e-subcon-3/#e-subcon-247) |
| Company perpetual inventory | Whether the receipt posts to the general ledger | [E-SUBCON-274](/kb/rules/e-subcon-3/#e-subcon-274) |
| Company inventory accounts per item | Takes stock accounts from the item instead of the warehouse | [E-SUBCON-277](/kb/rules/e-subcon-3/#e-subcon-277), [E-SUBCON-279](/kb/rules/e-subcon-3/#e-subcon-279) |
| Company default accounts (`default_expense_account`, `stock_adjustment_account`, `default_operating_cost_account`) | Fallback expense account, loss account and work order cost account | [E-SUBCON-212](/kb/rules/e-subcon-2/#e-subcon-212), [E-SUBCON-213](/kb/rules/e-subcon-2/#e-subcon-213), [E-SUBCON-246](/kb/rules/e-subcon-3/#e-subcon-246), [E-SUBCON-276](/kb/rules/e-subcon-3/#e-subcon-276) |
| Putaway Rule records | When any is enabled, the receipt is checked against warehouse capacity | [E-SUBCON-200](/kb/rules/e-subcon-2/#e-subcon-200) |
| User default `enable_serial_and_batch_no_for_item` | Off hides serial and batch columns on the receipt form | [E-SUBCON-302](/kb/rules/e-subcon-3/#e-subcon-302) |
| Order flag `reserve_stock` | Reserve raw materials | [E-SUBCON-066](/kb/rules/e-subcon-1/#e-subcon-066), [E-SUBCON-179](/kb/rules/e-subcon-2/#e-subcon-179) |
| Receipt `distribute_additional_costs_based_on` | Cost spread by quantity or amount | [E-SUBCON-241](/kb/rules/e-subcon-2/#e-subcon-241), [E-SUBCON-243](/kb/rules/e-subcon-2/#e-subcon-243) |

## Scheduled and background work

The application hooks define no scheduled job for this package. They register the two order and receipt document types and their item rows for accounting dimensions, and Subcontracting Receipt for period closing. The receipt queues stock reposting ([E-SUBCON-204](/kb/rules/e-subcon-2/#e-subcon-204)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `finished_good_bom_query` | BOM search for a finished good | [E-SUBCON-114](/kb/rules/e-subcon-1/#e-subcon-114) |
| `get_subcontracting_boms_for_finished_goods`, `get_subcontracting_boms_for_service_item` | Active recipe lookups | [E-SUBCON-105](/kb/rules/e-subcon-1/#e-subcon-105), [E-SUBCON-115](/kb/rules/e-subcon-1/#e-subcon-115) to [E-SUBCON-117](/kb/rules/e-subcon-1/#e-subcon-117) |
| `make_subcontracting_receipt` | Order to receipt | [E-SUBCON-186](/kb/rules/e-subcon-2/#e-subcon-186) to [E-SUBCON-189](/kb/rules/e-subcon-2/#e-subcon-189), [E-SUBCON-317](/kb/rules/e-subcon-3/#e-subcon-317) |
| `update_subcontracting_order_status` | Close or re-open | [E-SUBCON-190](/kb/rules/e-subcon-2/#e-subcon-190), [E-SUBCON-318](/kb/rules/e-subcon-3/#e-subcon-318) |
| `reserve_raw_materials`, `cancel_stock_reservation_entries` | Reservations | [E-SUBCON-179](/kb/rules/e-subcon-2/#e-subcon-179), [E-SUBCON-308](/kb/rules/e-subcon-3/#e-subcon-308), [E-SUBCON-316](/kb/rules/e-subcon-3/#e-subcon-316) |
| `make_work_order` | Work orders for an inward order | [E-SUBCON-134](/kb/rules/e-subcon-2/#e-subcon-134) to [E-SUBCON-138](/kb/rules/e-subcon-2/#e-subcon-138) |
| `make_rm_stock_entry_inward`, `make_rm_return` | Receive or return customer material | [E-SUBCON-139](/kb/rules/e-subcon-2/#e-subcon-139) to [E-SUBCON-143](/kb/rules/e-subcon-2/#e-subcon-143) |
| `make_subcontracting_delivery`, `make_subcontracting_return` | Deliver or take back finished goods | [E-SUBCON-144](/kb/rules/e-subcon-2/#e-subcon-144) to [E-SUBCON-149](/kb/rules/e-subcon-2/#e-subcon-149), [E-SUBCON-307](/kb/rules/e-subcon-3/#e-subcon-307) |
| `update_subcontracting_inward_order_status` | Close or re-open | [E-SUBCON-150](/kb/rules/e-subcon-2/#e-subcon-150), [E-SUBCON-306](/kb/rules/e-subcon-3/#e-subcon-306) |
| `reset_raw_materials` | Rebuild material rows | [E-SUBCON-085](/kb/rules/e-subcon-1/#e-subcon-085), [E-SUBCON-208](/kb/rules/e-subcon-2/#e-subcon-208), [E-SUBCON-313](/kb/rules/e-subcon-3/#e-subcon-313) |
| `get_current_stock` | Refresh stock at the supplier on supplied rows | [E-SUBCON-301](/kb/rules/e-subcon-3/#e-subcon-301) |
| `get_secondary_items` | Rebuild secondary rows | [E-SUBCON-081](/kb/rules/e-subcon-1/#e-subcon-081), [E-SUBCON-222](/kb/rules/e-subcon-2/#e-subcon-222) |
| `set_missing_values` | Recalculate quantities and costs | [E-SUBCON-240](/kb/rules/e-subcon-2/#e-subcon-240) |
| `make_subcontract_return`, `make_subcontract_return_against_rejected_warehouse` | Returns | [E-SUBCON-283](/kb/rules/e-subcon-3/#e-subcon-283), [E-SUBCON-284](/kb/rules/e-subcon-3/#e-subcon-284) |
| `make_purchase_receipt` (POST only) | Service Purchase Receipt | [E-SUBCON-285](/kb/rules/e-subcon-3/#e-subcon-285) to [E-SUBCON-291](/kb/rules/e-subcon-3/#e-subcon-291) |

## India-specific behaviour

None was found in this package: no rule is flagged as India-specific.

## Reports

All three inward reports list submitted inward orders of one company in a date range, optionally for one customer; a from date after the to date is refused and user permissions apply ([E-SUBCON-103](/kb/rules/e-subcon-1/#e-subcon-103), [E-SUBCON-295](/kb/rules/e-subcon-3/#e-subcon-295)). Each is open to the roles Stock User, Sales Manager and Sales User.

| Report | Question | Rows and columns | Figures | Rules |
|---|---|---|---|---|
| Items To Be Delivered | Which finished goods are still owed to customers | Finished good, name, unit, ordered, produced, delivered, pending; Closed orders excluded | pending = ordered - delivered, only above zero | [E-SUBCON-297](/kb/rules/e-subcon-3/#e-subcon-297) |
| Raw Materials To Be Received | Which customer materials are still expected | Finished good, material, unit, required, received, returned, loss, pending; Closed and fully produced excluded | required - received + returned + loss share | [E-SUBCON-298](/kb/rules/e-subcon-3/#e-subcon-298) |
| Inward order summary | Full picture per order; extra single-order filter | Finished good figures, with customer materials on following rows; all statuses | Stored values only | [E-SUBCON-104](/kb/rules/e-subcon-1/#e-subcon-104), [E-SUBCON-299](/kb/rules/e-subcon-3/#e-subcon-299) |

Other views: list colours ([E-SUBCON-100](/kb/rules/e-subcon-1/#e-subcon-100) to [E-SUBCON-102](/kb/rules/e-subcon-1/#e-subcon-102)), order line colour ([E-SUBCON-061](/kb/rules/e-subcon-1/#e-subcon-061)), reserved stock ([E-SUBCON-069](/kb/rules/e-subcon-1/#e-subcon-069)), ledger views on the receipt ([E-SUBCON-077](/kb/rules/e-subcon-1/#e-subcon-077)) and connection panels ([E-SUBCON-152](/kb/rules/e-subcon-2/#e-subcon-152), [E-SUBCON-192](/kb/rules/e-subcon-2/#e-subcon-192), [E-SUBCON-294](/kb/rules/e-subcon-3/#e-subcon-294)).

## Porting notes

- Submit and cancel write to several other documents and ledgers in a fixed order ([E-SUBCON-204](/kb/rules/e-subcon-2/#e-subcon-204), [E-SUBCON-207](/kb/rules/e-subcon-2/#e-subcon-207)); reproduce them in one transaction.
- Roll-ups are recomputed from submitted rows and written directly to other records ([E-SUBCON-133](/kb/rules/e-subcon-2/#e-subcon-133), [E-SUBCON-153](/kb/rules/e-subcon-2/#e-subcon-153), [E-SUBCON-176](/kb/rules/e-subcon-2/#e-subcon-176), [E-SUBCON-185](/kb/rules/e-subcon-2/#e-subcon-185)). Concurrent submissions against the same order need locking; no rule here shows an explicit lock.
- Running-total rounding ([E-SUBCON-189](/kb/rules/e-subcon-2/#e-subcon-189), [E-SUBCON-234](/kb/rules/e-subcon-2/#e-subcon-234), [E-SUBCON-243](/kb/rules/e-subcon-2/#e-subcon-243), [E-SUBCON-246](/kb/rules/e-subcon-3/#e-subcon-246)) must be copied exactly, or totals drift across partial receipts and returns.
- Cost allocation percentages are read from the BOM at calculation time, so editing a BOM record changes later recalculations ([E-SUBCON-231](/kb/rules/e-subcon-2/#e-subcon-231)).
- Much recalculation is triggered by the browser ([E-SUBCON-086](/kb/rules/e-subcon-1/#e-subcon-086), [E-SUBCON-240](/kb/rules/e-subcon-2/#e-subcon-240)), and the server runs it again during validation.
- Possible hazards: matching by row position between inward lines and service lines in the browser ([E-SUBCON-091](/kb/rules/e-subcon-1/#e-subcon-091), [E-SUBCON-092](/kb/rules/e-subcon-1/#e-subcon-092)), while the server order costing matches by key and keeps only the last duplicate ([E-SUBCON-165](/kb/rules/e-subcon-2/#e-subcon-165)).
- Unguarded divisions: some inward percentages ([E-SUBCON-131](/kb/rules/e-subcon-2/#e-subcon-131)), and a finished good row with both accepted and rejected quantity zero ([E-SUBCON-265](/kb/rules/e-subcon-3/#e-subcon-265)). A sales order row with a zero `fg_item_qty` also fails the inward calculations ([E-SUBCON-127](/kb/rules/e-subcon-2/#e-subcon-127)), and a finished good with no customer material that has a required quantity makes the whole work order call fail ([E-SUBCON-135](/kb/rules/e-subcon-2/#e-subcon-135)).
- A failed automatic submit of the Purchase Receipt becomes a comment, not an error ([E-SUBCON-291](/kb/rules/e-subcon-3/#e-subcon-291)).
- Pairing of old secondary rows searches combinations and exists only for documents made before version 16 ([E-SUBCON-225](/kb/rules/e-subcon-2/#e-subcon-225), [E-SUBCON-314](/kb/rules/e-subcon-3/#e-subcon-314)).
- Item group and brand defaults for the service and item expense accounts are never reached ([E-SUBCON-212](/kb/rules/e-subcon-2/#e-subcon-212), [E-SUBCON-213](/kb/rules/e-subcon-2/#e-subcon-213)), and the cost center of a supplied row needs all three default lookups to return data ([E-SUBCON-309](/kb/rules/e-subcon-3/#e-subcon-309)). Decide whether to copy either behaviour.
- Listed reservation entries are not checked against the order being unreserved ([E-SUBCON-316](/kb/rules/e-subcon-3/#e-subcon-316)).
- Fallback Purchase Receipt lines are added after totals are calculated ([E-SUBCON-290](/kb/rules/e-subcon-3/#e-subcon-290)).
- The receipt status routine relies on the list of orders having been collected earlier in the same run ([E-SUBCON-310](/kb/rules/e-subcon-3/#e-subcon-310)).
- A work order over-production error is swallowed silently for that item ([E-SUBCON-137](/kb/rules/e-subcon-2/#e-subcon-137)).

## Open questions

- The exact stock ledger filters used for the return rate of a secondary item are built by a shared helper that was not traced ([E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262)).
- How fallback Purchase Receipt lines treat receipt rows without a purchase order was not established ([E-SUBCON-290](/kb/rules/e-subcon-3/#e-subcon-290)).
- A row with zero accepted and zero rejected quantity would divide by zero in the final rate step ([E-SUBCON-265](/kb/rules/e-subcon-3/#e-subcon-265)); whether it can reach that step is not settled.
- The mapped receipt `amount` ignores a smaller chosen quantity and process loss; later recalculation probably replaces it ([E-SUBCON-188](/kb/rules/e-subcon-2/#e-subcon-188)).
- Which currency the service rows use on the inward and subcontracting orders is resolved by the framework and not shown here ([E-SUBCON-019](/kb/rules/e-subcon-1/#e-subcon-019), [E-SUBCON-034](/kb/rules/e-subcon-1/#e-subcon-034)).
- The date used for the exchange rate lookup on the order form, which has no posting date, is not shown ([E-SUBCON-300](/kb/rules/e-subcon-3/#e-subcon-300)).
- What happens to reservation entries still linked to a cancelled Subcontracting Order is not established ([E-SUBCON-175](/kb/rules/e-subcon-2/#e-subcon-175)).
- No caller was found for the job card received quantity function ([E-SUBCON-214](/kb/rules/e-subcon-2/#e-subcon-214)).
- [E-SUBCON-262](/kb/rules/e-subcon-3/#e-subcon-262) (Return rate of a secondary item comes from the returned stock ledger) is rated medium confidence.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-subcon-1/) | E-SUBCON-001 to E-SUBCON-120 |
| [Part 2](/kb/rules/e-subcon-2/) | E-SUBCON-121 to E-SUBCON-245 |
| [Part 3](/kb/rules/e-subcon-3/) | E-SUBCON-246 to E-SUBCON-318 |
