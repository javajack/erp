# E-STK-PLAN · Stock planning, picking and physical counts

## Purpose and scope

A Material Request records demand. A Pick List tells a worker where to find it. A Stock Reservation Entry gives a particular voucher a claim on stock. A Putaway Rule chooses where incoming units can fit. A Stock Reconciliation changes the book balance to reflect a count or valuation. These records interact even if no user opens all five forms.

This chapter follows ERPNext version 16 at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed 26 December 2026. The rules contain the field contracts, source ranges, test references and failure conditions. In particular, preserve three separate quantities for a pick location. Required stock drives allocation, picked stock records work, and delivered or transferred stock consumes that work. Combining these quantities would lose partial picking and cause repeated allocation (E-STK-PLAN-079, E-STK-PLAN-085, E-STK-PLAN-115).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Material Request | Demand for procurement, issue, transfer, manufacture, subcontracting or customer supply | Company, dates, purpose, buying list, ordered and received percentages | Order, plan, job card and work order through header or details | Submitted, stoppable, amendable. E-STK-PLAN-333 through E-STK-PLAN-338 |
| Material Request Item | One dated requirement | Quantity, units, factor, stock, rates and completion counters | Request, source and destination, sales or packed detail, plan and job detail | Random child identifier. E-STK-PLAN-339 through E-STK-PLAN-345 |
| Pick List | Warehouse collection instructions | Company, purpose, warehouse scope, manual and scanning controls | Customer, work order, request, locations | Submitted, amendable, change tracked. E-STK-PLAN-346 through E-STK-PLAN-349 |
| Pick List Item | One allocation | Warehouse, batch, serials, units, picked, reserved, transferred and delivered stock | Sales, packed or request detail and tracking bundle | Child, warehouse required for manual picking. E-STK-PLAN-350 through E-STK-PLAN-354 |
| Putaway Rule | Storage limit and priority for one item and warehouse | Company, entered capacity, units, normalized capacity and priority | Warehouse and Item | Saved master with disable flag. E-STK-PLAN-355 through E-STK-PLAN-357 |
| Stock Reconciliation | Dated count, opening balance or report-generated adjustment | Company, posting instant, purpose, difference account and cost center | Count rows, ledger entries and optional standard costs | Submitted, amendable, large actions queued. E-STK-PLAN-358 through E-STK-PLAN-361 |
| Stock Reconciliation Item | Proposed and previous stock | Quantities, valuations, amounts and differences | Item, warehouse, previous and new bundles | Child with optional zero valuation and full tracking mode. E-STK-PLAN-362 through E-STK-PLAN-366 |
| Stock Reservation Entry | Commitment of stock at one location | Stock unit, available, required, reserved, delivered, transferred and consumed quantities | Target voucher detail, optional source voucher detail, serial and batch children | Submitted and cancellable, amendment refused. E-STK-PLAN-367 through E-STK-PLAN-371 |

## Lifecycle and states

Document status distinguishes draft, submitted and cancelled. The business status can change independently while the document remains submitted. Child aggregates read persisted statuses, so event ordering matters.

* **Requests.** New amendments start Draft. A submitted request starts Pending at zero progress. A partial order takes priority over partial receipt for qualifying purchases. Transfer and customer supply use partial receipt for partial ordering. Full progress leads to Ordered, Transferred, Issued or Received by type. A stop suppresses normal progress until reopening supplies Submitted as candidate and progress is recalculated. Cancellation takes precedence. Discarding a draft writes Cancelled directly (E-STK-PLAN-438). Cancelling refuses a Closed or On Hold request, which normal request statuses never produce, so a Stopped request can be cancelled (E-STK-PLAN-041). Deleting a cancelled request is refused under an immutable ledger (E-STK-PLAN-439). The input validator's list omits Partially Received even though the status calculator can produce it (E-STK-PLAN-027, E-STK-PLAN-037, E-STK-PLAN-042, E-STK-PLAN-306).
* **Picks.** Submission usually produces Open. Delivery progress can yield Partly Delivered or Completed. Movement progress requires positive total transfer and nonzero picks. A surplus on one row cannot complete a different row. Cancellation releases open list reservations, refreshes reference counters and then detaches submitted bundles. Deletion requests removal of linked bundles (E-STK-PLAN-075, E-STK-PLAN-091 through E-STK-PLAN-094).
* **Reservations.** Insert resets all usage counters. Draft and Cancelled follow document state. Transfer usage takes precedence and can yield Partially Used or Closed. Otherwise combined delivery and consumption can yield Delivered, then partial delivery precedes partial consumption, then the reservation is Reserved or Partially Reserved. Submitted changes and cancellation have separate protections (E-STK-PLAN-219, E-STK-PLAN-223 through E-STK-PLAN-225, E-STK-PLAN-239, E-STK-PLAN-240).
* **Counts and storage.** A count is a proposal until submission posts it. Cancellation reverses stock and accounting, then revisits future valuation. A disabled storage rule still owns its unique item and warehouse pair (E-STK-PLAN-001, E-STK-PLAN-158, E-STK-PLAN-161).

## Main flows

### Request to movement

While a draft is filled in, header warehouses flow into rows (E-STK-PLAN-422), a product bundle can be expanded into rows (E-STK-PLAN-423) and the grid colours ordered and overdue rows (E-STK-PLAN-424). On save the item master fills empty row fields (E-STK-PLAN-429), a same-unit factor is reset to one (E-STK-PLAN-430), default terms and letter head are taken (E-STK-PLAN-435, E-STK-PLAN-437).

1. Load buying terms and refresh part numbers where eligible (E-STK-PLAN-420, E-STK-PLAN-421). Normalize fields for purpose, enforce the schedule, recalculate amounts and validate plan references. Aggregate each plan detail separately and check individual quantities as well as the running sum (E-STK-PLAN-025 through E-STK-PLAN-036).
2. Before submitting, lock the job card when present. Otherwise a transfer to a work order locks that order and tests demand by item. Existing picks covered by a live request count through the request (E-STK-PLAN-038, E-STK-PLAN-039, E-STK-PLAN-048, E-STK-PLAN-381).
3. Submit to refresh plans, bins, manufacturing and sales references. The updater rebuilds child totals from stored rows, checks quantity signs and applies the sales reference ceilings. A covered plan can become Material Requested, though an ordered production row takes priority (E-STK-PLAN-411 through E-STK-PLAN-416). For purchase, check applicable budgets. Supplier splitting validates every selected detail first and inserts one draft per supplier. Subcontracting can substitute a BOM service for the finished item. Manufacturing deducts draft orders before raising further work orders (E-STK-PLAN-040, E-STK-PLAN-051, E-STK-PLAN-056 through E-STK-PLAN-062, E-STK-PLAN-071, E-STK-PLAN-072, E-STK-PLAN-442). All create actions share the framework mapper behaviour, and only the Purchase Order mapping notices rows already placed in the target draft (E-STK-PLAN-440, E-STK-PLAN-441). The declared purpose lists for purchase and stock entry mappings are not enforced on the server (E-STK-PLAN-058, E-STK-PLAN-069).
4. For transfers choose direct, transit or pick mapping. With ten requested units, four already transferred and five picked but still awaiting transfer, only one remains to pick. Once the five move, nine count as ordered and no open pick remains. The result stays one (E-STK-PLAN-073).
5. The application document hook calls `update_completed_and_requested_qty` for Stock Entry on both submission and cancellation. Rebuild completed quantities before updating outstanding demand for the affected request rows. A stopped or cancelled request blocks this hook (E-STK-PLAN-053).

### Picking to delivery

1. Allocation runs on every ordinary save unless picking is manual, and on demand (E-STK-PLAN-443). Preserve existing nonzero picks, group remaining demand, lock competing pick rows and remove settled references. Unpicked rows that cannot be filled are dropped, and a partly filled requirement leaves no remainder row (E-STK-PLAN-444). Cap a single-location sales hold at remaining need plus allowance. Keep ambiguous multi-location holds intact (E-STK-PLAN-101 through E-STK-PLAN-104, E-STK-PLAN-113 through E-STK-PLAN-117).
2. Build candidates by tracking type; batch quantities already net of POS invoices and open reservations, including those of the list's own orders (E-STK-PLAN-445). Deduct holds across matching locations, remove serials reserved by other vouchers, prioritize preferred warehouses and trim supply unless whole units require further candidates. Preserve serial order when taking a prefix. With two five-unit candidates under one warehouse and batch key and a seven-unit hold, only three units survive (E-STK-PLAN-118 through E-STK-PLAN-128).
3. Check stock, tracking, previous orders and production demand. Outside scanning, empty picks become required stock at submission. A manual short pick keeps its smaller amount. Rebuild packed and ordinary order counters and locked order percentages (E-STK-PLAN-081 through E-STK-PLAN-089, E-STK-PLAN-096, E-STK-PLAN-383).
4. For deliveries, group orders with compatible customer, address, price, tax, discount and terms data. Keep fixed discounts or actual charges order-specific. Separate unordered rows. Use remaining serials from earlier outward movements. A bundle requires complete components on this list even when pooled sales progress is higher (E-STK-PLAN-107 through E-STK-PLAN-111, E-STK-PLAN-130 through E-STK-PLAN-140). Pulling a list into an open Delivery Note skips the header compatibility grouping, and the last order processed supplies the customer (E-STK-PLAN-446).
5. For transfers, use job card before work order before request. Copy pending picked stock and derive transaction units. The destination can be intentionally blank for standalone transfers (E-STK-PLAN-141, E-STK-PLAN-146 through E-STK-PLAN-149). Stock quantities are then recomputed from the rounded transaction quantities before the draft is returned (E-STK-PLAN-447).

### Reservation and release

A Sales Order reserves on submission when flagged, on request from the order or a Pick List, and on purchase receipt when enabled (E-STK-PLAN-459). The routine gates on settings and voucher type, skips rows that cannot be reserved, takes the smaller of unreserved demand and free stock, and submits one entry per row (E-STK-PLAN-279 through E-STK-PLAN-287). Rows repeated within one request see a stale reserved figure (E-STK-PLAN-460). Automatic selection takes only unexpired, enabled, unreserved batches (E-STK-PLAN-457). Order forms offer chosen reservations for cancellation (E-STK-PLAN-288, E-STK-PLAN-462).

1. Validate the voucher, location and units. Sales rows with undelivered picks must reserve through the pick. Route packed components through their own references (E-STK-PLAN-220, E-STK-PLAN-281, E-STK-PLAN-293).
2. Limit by physical availability and remaining voucher entitlement. A sales row shares its limit across warehouses. Stock Entry and Production Plan origins additionally have a source-detail limit (E-STK-PLAN-241 through E-STK-PLAN-245).
3. For tracking mode match serials or batches, apply partial policy and record child quantities. Persist counters on voucher, pick and Bin according to event. Gross pick coverage and net voucher coverage diverge after use (E-STK-PLAN-231 through E-STK-PLAN-238).
4. Transfer commitments by matching target item and warehouse. Charge source reservations before creating successors. On release, restore child quantities newest reservation first, recount tracked parents from their locked open quantities and distribute residual use oldest first (E-STK-PLAN-226 through E-STK-PLAN-230, E-STK-PLAN-272 through E-STK-PLAN-278, E-STK-PLAN-290 through E-STK-PLAN-292, E-STK-PLAN-458). Caller row lists narrow a transfer, and as read the receipt-to-Work-Order transfer matches nothing (E-STK-PLAN-461).

### Receiving and counting

1. Allocate incoming stock by priority, then largest available space. Exclude source warehouse and spend shared capacity across rows. Preserve rejects only on the first split, repartition bundles and reject losses caused by independent row rounding (E-STK-PLAN-010 through E-STK-PLAN-018).
2. Separately check positive net movements by item and warehouse. A transfer within a warehouse offsets itself. A count consumes only its positive increase (E-STK-PLAN-019, E-STK-PLAN-183). Each voucher type supplies its own signed movements (E-STK-PLAN-448).
3. Load balances at posting time. Build current tracking before new tracking, distinguishing a full count from a selected subset. Preserve explicit zero valuation. Remove unchanged rows before final validation and require at least one surviving change (E-STK-PLAN-165 through E-STK-PLAN-181). The balance lookup rates an issued batch by valuation method and derives serial numbers in stock from ledger movements (E-STK-PLAN-451, E-STK-PLAN-452). Customer-provided rows are zeroed after unchanged rows are dropped (E-STK-PLAN-454).
4. Check reservations, post stock, validate future batch availability, post accounts and arrange future valuation. Report adjustments instead verify a complete expected reset, prime deficient lots, remove old holdings and count in replacement layers individually (E-STK-PLAN-154, E-STK-PLAN-158, E-STK-PLAN-182, E-STK-PLAN-214 through E-STK-PLAN-218).

### Cross-document checks and timing

1. Before a stock action, lock matching existing Bins in name order. The lock does not create missing Bins (E-STK-PLAN-407). At validation, ordinary counts check all item names, and both count paths establish posting time. Unit checks first reject disabled units and then compare rounded quantities with integers. Requests screen order status before comparing references (E-STK-PLAN-386 through E-STK-PLAN-388, E-STK-PLAN-395, E-STK-PLAN-396).
2. For standard valuation distinguish any submitted cost from the latest effective cost. Preserve cost records used by other stock activity after cancellation. Clear item tracking links and mark the associated selected bundles cancelled (E-STK-PLAN-389 through E-STK-PLAN-391).
3. Read the balance at the posting instant. Trace batch balances through subsequent transactions and check every intermediate balance. Reposting refreshes the affected count under a document lock (E-STK-PLAN-392 through E-STK-PLAN-394, E-STK-PLAN-408).
4. For a report reset compare expected and recorded stock, partition the expected holdings by rate and lot, and distribute pooled stock across layers. For a selected serial count determine membership from historical ledger movements (E-STK-PLAN-397 through E-STK-PLAN-401).
5. Manufacturing forms offer reservation actions independently for open requirements and held quantities. Serial selection excludes outstanding claims and point of sale holds (E-STK-PLAN-402 through E-STK-PLAN-406). A new delivery copies only the unused selection. Posting or cancelling a downstream document refreshes linked picks (E-STK-PLAN-409, E-STK-PLAN-410).

## Calculations

| Quantity | Computation | Rules |
|---|---|---|
| Stock units | Multiply transaction units by conversion factor. Respect the source document’s factor on ordinary linked picks. Round where each row specifies. | E-STK-PLAN-003, E-STK-PLAN-079 |
| Request progress | Sum absolute completed units capped separately at absolute requested units, divide by total absolute requested stock, multiply by 100, round to six places and snap at 99.999999. Zero denominator gives zero. | E-STK-PLAN-047 |
| Pick progress | Order picking uses uncapped picked stock over eligible ordered stock. Delivery caps each delivered quantity at its pick and classifies the result without snapping the stored value. | E-STK-PLAN-111, E-STK-PLAN-383 |
| Bundle fit | Round component occurrences individually at packed precision for a trial whole bundle count. Adjust count until the next bundle no longer fits and take the smallest supported component count. | E-STK-PLAN-108, E-STK-PLAN-109 |
| Available reservation | Ledger balance of the warehouse less the net open quantity (reserved less delivered, transferred and consumed) of submitted reservations not yet fully delivered. For whole sales units of twelve and twenty-five available, only twenty-four fit. | E-STK-PLAN-248, E-STK-PLAN-265 |
| Tracking quantities | Difference successive rounded cumulative quantities. At two decimals, 0.006, 0.006 and 0.988 become 0.01 and 0.99 after removing zero. | E-STK-PLAN-263 |
| Count difference | Round each quantity and its valuation product independently, then subtract current from entered. Reposted value comes from uncancelled stock movements. | E-STK-PLAN-178, E-STK-PLAN-196 through E-STK-PLAN-200 |

Use E-STK-PLAN-009 for numeric conversion and system rounding. Preserve deliberate differences between a blank value, a zero, and a value small enough to round to zero. Keep the raw sign until the negative count check.

## Ledger postings

| Event | Stock or debit | Counterpart and amount | Cancellation | Rules |
|---|---|---|---|---|
| Ordinary count | Replace ledger quantity and rate. Dimensioned receipts use actual movement. | Stock units and company valuation at posting instant. | Restore prior quantities and values in reversed row order. | E-STK-PLAN-185, E-STK-PLAN-189, E-STK-PLAN-190 |
| Tracked count | Remove current bundle at current valuation. | Add nonzero counted bundle at incoming rate. | Reverse both legs when both bundles exist. | E-STK-PLAN-188, E-STK-PLAN-190 |
| Stranded value | Preserve quantity and running valuation. | Negate residual warehouse value when no stock remains. | Mirror balances with zero movement. | E-STK-PLAN-187, E-STK-PLAN-199 |
| Report adjustment | Prime deficient lots, remove and restore stock in sequence. | Check final quantity and value against group totals. | Reverse each ledger entry last first. | E-STK-PLAN-214 through E-STK-PLAN-216 |
| Posting gate and cancel | Lines are built on submission only for the companies and documents of E-STK-PLAN-192; reconciliation ledger entries also carry inventory dimensions (E-STK-PLAN-450). | A company warehouse without an account is refused. | Existing voucher accounting is reversed. | E-STK-PLAN-453 |
| Inventory accounting | Debit inventory on increases. | Credit difference account by each rounded ledger change, reversing directions on decreases. | Reverse existing voucher accounting. | E-STK-PLAN-192, E-STK-PLAN-376 through E-STK-PLAN-379 |
| Optional expense pair | Debit expenses added to stock for positive net detail change. | Credit configured contra, reversing signs for reductions. Skip openings. | Reverse with voucher. | E-STK-PLAN-378 |

Requests, picks and reservations update commitments. Their movement mappers create downstream documents that have their own posting lifecycles. Capacity allocation changes destination rows before posting.

## Validations by document

| Document | Refusal boundaries | Rules |
|---|---|---|
| Material Request | Invalid schedule, order mismatches, fractional whole units, customer or subcontract eligibility, repeated plan excess and manufacturing ceilings. Also zero quantities, disabled or frozen customers and party item limits, dates outside a fiscal year, dimensions of another company or missing mandatory dimensions, invalid terms templates, company restrictions and a running deletion record (E-STK-PLAN-428, E-STK-PLAN-431 through E-STK-PLAN-436). The local order total check is dormant. The shared updater still enforces a sales allowance on submitted targets. | E-STK-PLAN-023 through E-STK-PLAN-028, E-STK-PLAN-033 through E-STK-PLAN-039, E-STK-PLAN-413 through E-STK-PLAN-419 |
| Pick List | Missing or cross-company warehouse, stock shortfall on checked quantities, unavailable serial, expired batch, mismatched selected quantity, reserved sales order or excess picks. Allocation shortage alone can be a warning. These checks run before save-time reallocation and test rows one by one (E-STK-PLAN-078, E-STK-PLAN-081). A submitted list with reserved stock is frozen (E-STK-PLAN-090). | E-STK-PLAN-080 through E-STK-PLAN-090, E-STK-PLAN-100, E-STK-PLAN-121 |
| Putaway Rule | Duplicate pair, invalid stock item or warehouse, inadequate capacity and priority below one. Submission rejects shortages that preview can display. | E-STK-PLAN-001 through E-STK-PLAN-005, E-STK-PLAN-013, E-STK-PLAN-014 |
| Stock Reconciliation | Invalid tracked selections, duplicate locations, negative inputs, invalid opening history or accounts, inadequate reservation or capacity coverage and incomplete standard revaluation. | E-STK-PLAN-163 through E-STK-PLAN-165, E-STK-PLAN-179 through E-STK-PLAN-183, E-STK-PLAN-193, E-STK-PLAN-194 |
| Stock Reservation Entry | Amendment, missing truthy values, invalid sales detail, unsuitable warehouse, quantity ceiling or tracking failure, protected changes and used order cancellation. Cancellation is also blocked by Closed receipt reservations of the same originating number (E-STK-PLAN-224, E-STK-PLAN-225, E-STK-PLAN-240). | E-STK-PLAN-219 through E-STK-PLAN-225, E-STK-PLAN-233 through E-STK-PLAN-242 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings `rounding_method` | Selects legacy, modern bankers or commercial rounding. Missing configuration falls back to legacy. | E-STK-PLAN-009 |
| System Settings `float_precision` | Sets the reset quantity tolerance, with three places as fallback. Value tolerance follows stock ledger field precision. | E-STK-PLAN-397 |
| Stock Settings and Batch `allow_negative_stock_for_batch` | A batch override or global permission suppresses the future batch deficit refusal. The global switch defaults off. | E-STK-PLAN-394 |
| Site `bin_lock_wait_timeout` | Changes the MariaDB wait setting for a Bin lock statement. A falsy value falls back to 600. | E-STK-PLAN-407 |
| Stock Settings `mr_qty_allowance`, `over_picking_allowance` | Independent percentages for completion and picking. Neither has an explicit initial percentage. | E-STK-PLAN-045, E-STK-PLAN-100, E-STK-PLAN-385 |
| Stock Settings `enable_stock_reservation` | Off by default. Controls sales reservation, pick flags and reserved batch protection. | E-STK-PLAN-076, E-STK-PLAN-218, E-STK-PLAN-384 |
| Stock Settings `allow_partial_reservation`, `auto_reserve_serial_and_batch` | Both default on. Permit partial allocation and automatic selection under their separate guards. | E-STK-PLAN-231, E-STK-PLAN-234, E-STK-PLAN-283, E-STK-PLAN-384 |
| Stock Settings `pick_serial_and_batch_based_on`, `use_serial_batch_fields` | Default FIFO and legacy fields enabled. Row preference may override. | E-STK-PLAN-126, E-STK-PLAN-211, E-STK-PLAN-384, E-STK-PLAN-385 |
| Stock Settings `allow_negative_stock`, `do_not_use_batchwise_valuation` | Both default off. Affect stock writer fallback and moving-average reset priming. | E-STK-PLAN-186, E-STK-PLAN-214, E-STK-PLAN-385 |
| Manufacturing Settings `job_card_excess_transfer`, `transfer_extra_materials_percentage` | Bypass card ceiling or add a percentage of original requirement. | E-STK-PLAN-038, E-STK-PLAN-381 |
| Buying Settings `allow_multiple_items` and Price List `price_not_uom_dependent` | Permit repeated reference tuples or suppress fallback unit multiplication respectively. | E-STK-PLAN-028, E-STK-PLAN-032 |
| Company perpetual inventory and `enable_item_wise_inventory_account` | Control account validation and selection by item or warehouse. | E-STK-PLAN-193, E-STK-PLAN-377 |
| Accounts Settings `use_legacy_budget_controller`, `book_stock_expense_gl_entries` | Choose budget routing and enable extra nonopening expenses. | E-STK-PLAN-382, E-STK-PLAN-378 |
| Stock Reposting Settings `item_based_reposting` | Split future revaluation work by item. | E-STK-PLAN-217 |
| Stock Settings `over_delivery_receipt_allowance` | Supplies the percentage when the item override is falsy. A further 0.01 percentage point tolerance applies. | E-STK-PLAN-415 |
| Stock Settings `auto_reserve_stock_for_sales_order_on_purchase` | Reserves for Sales Orders from Purchase Receipts; also needs reservation enabled. | E-STK-PLAN-459 |
| Accounts Settings `enable_immutable_ledger` | Refuses deletion of a cancelled request. | E-STK-PLAN-439 |
| User default `enable_serial_and_batch_no_for_item` | Zero or unset hides tracking fields on picks and counts. | E-STK-PLAN-425 |
| Company `role_allowed_for_frozen_entries`, `default_letter_head` and default buying terms | Frozen customer override and request defaults. | E-STK-PLAN-431, E-STK-PLAN-435, E-STK-PLAN-437 |
| Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` and `allow_uom_with_conversion_rate_defined_in_item` | Both default off. The former activates stock precision rounding and the latter restricts units to configured conversions. | E-STK-PLAN-417, E-STK-PLAN-418 |
| Buying Settings `backflush_raw_materials_of_subcontract_based_on` | Supplies the buying form's backflush preference. | E-STK-PLAN-421 |
| Document flags | Manual picking, scanning, rejected locations, whole units, zero valuation, full tracking, allocation and disable flags alter individual documents. | E-STK-PLAN-008, E-STK-PLAN-085, E-STK-PLAN-118, E-STK-PLAN-166, E-STK-PLAN-307 |

## Scheduled and background work

There is no direct scheduled job into these modules in the extracted hooks. The Stock Entry event is synchronous (E-STK-PLAN-053). Reconciliations above 100 rows queue submission with timeout 4600 or cancellation with timeout 2000. Submission first checks permission and saves the current draft so the worker reads the latest edits. At 100 rows or fewer the action is synchronous. Future valuation jobs are a separate consequence of posting (E-STK-PLAN-201, E-STK-PLAN-202, E-STK-PLAN-217).

## Callable methods

The table lists the whitelisted entry points. Methods prefixed by a class operate on the form document. The rules give module paths, access checks, input selection and persistence details.

| Method | Purpose | Rule IDs |
|---|---|---|
| `cancel_stock_reservation_entries` (order documents) | Cancel chosen or voucher-wide reservations | E-STK-PLAN-288, E-STK-PLAN-462 |
| Sales Order reservation method | Reserve order rows on request | E-STK-PLAN-459 |
| `update_status` | Manual status write | E-STK-PLAN-042 |
| `make_purchase_order` | Purchase mapping eligibility and Purchase order fields | E-STK-PLAN-058, E-STK-PLAN-059 |
| `get_item_default_suppliers` | Supplier suggestions | E-STK-PLAN-060 |
| `make_purchase_orders_by_supplier` | Supplier split input and Insert supplier drafts | E-STK-PLAN-061, E-STK-PLAN-062 |
| `make_request_for_quotation` | Quotation invitation | E-STK-PLAN-063 |
| `make_purchase_order_based_on_supplier` | Supplier-specific mapping | E-STK-PLAN-064 |
| `get_items_based_on_default_supplier` | Permitted supplier items | E-STK-PLAN-065 |
| `get_material_requests_based_on_supplier` | Request search eligibility and Page supplier matches | E-STK-PLAN-066, E-STK-PLAN-067 |
| `make_supplier_quotation` | Supplier quotation | E-STK-PLAN-068 |
| `make_stock_entry` | Stock movement mapping and Stock movement header | E-STK-PLAN-069, E-STK-PLAN-070 |
| `raise_work_orders` | Work order availability and Save production drafts | E-STK-PLAN-071, E-STK-PLAN-072 |
| `create_pick_list` | Transfer pick remainder | E-STK-PLAN-073 |
| `make_in_transit_stock_entry` | Transit destination | E-STK-PLAN-074 |
| `PickList.create_stock_reservation_entries` | Reserve picked stock | E-STK-PLAN-098 |
| `PickList.cancel_stock_reservation_entries` | Unreserve list | E-STK-PLAN-099 |
| `PickList.set_item_locations` | Location scope and Reuse item availability and Merge location results | E-STK-PLAN-101, E-STK-PLAN-102, E-STK-PLAN-103 |
| `create_delivery_note` | Generate outbound drafts | E-STK-PLAN-130 |
| `get_existing_drafts` | Find existing drafts | E-STK-PLAN-131 |
| `create_delivery` | Generate outbound drafts | E-STK-PLAN-130 |
| `create_dn_for_pick_lists` | Collect multiple lists | E-STK-PLAN-134 |
| `create_stock_entry` | Create transfer draft | E-STK-PLAN-141 |
| `get_pending_work_orders` | Pending work order lookup | E-STK-PLAN-142 |
| `get_item_details` | Item stock preview | E-STK-PLAN-143 |
| `get_pick_list_query` | Delivery list selector | E-STK-PLAN-151 |
| `get_available_putaway_capacity` | Available capacity | E-STK-PLAN-006 |
| `apply_putaway_rule` | Preview authorization | E-STK-PLAN-007 |
| `get_items` | Count sheet access and Populate count rows | E-STK-PLAN-203, E-STK-PLAN-204 |
| `get_stock_balance_for` | Balance endpoint | E-STK-PLAN-208 |
| `get_difference_account` | Difference account lookup | E-STK-PLAN-212 |
| `get_stock_reservation_entries_for_voucher` | Reservation lookup | E-STK-PLAN-289 |

Saving a Material Request also runs application-wide company restriction and deletion guards (E-STK-PLAN-436). Sales Order submission and Purchase Receipts can create reservations as event consequences (E-STK-PLAN-459).

Form helpers without a server method of their own: count date lock and shared stock helpers (E-STK-PLAN-426, E-STK-PLAN-427), part number refresh on requests (E-STK-PLAN-420).

## India-specific behaviour

No country-specific branch appears in the package. The shared accounting constructor accepts regional extensions. Their effects remain outside these document rules (E-STK-PLAN-379).

## Reports

No report implementation belongs to this package. The list and form actions open Warehouse Capacity Summary and Reserved Stock. For the latter, the list of vouchers is constrained by company and origin or voucher identity and a window ending at the most recently changed row (E-STK-PLAN-021, E-STK-PLAN-309, E-STK-PLAN-326). Count import consumes Batch Wise Balance History by column position with an optional time cutoff (E-STK-PLAN-207). The Stock Valuation Comparison report supplies reset plans (E-STK-PLAN-154).

## Porting notes

* Preserve transactions around demand locks, reservation transfer and reversal. Some queries request locks on aggregates, and permission-filtered searches use a second query for sorting. Test these semantics on the target database. The independent warehouse capacity check and draft work order lookup do not themselves serialize competing writers (E-STK-PLAN-019, E-STK-PLAN-067, E-STK-PLAN-072, E-STK-PLAN-248).
* Respect the order in which lists are mutated. Split allocation shares capacity across rows, serial deduction consumes a queue, and tracking delivery uses a limited pool across reservations. Reordering or parallelizing can change the assigned lot (E-STK-PLAN-012, E-STK-PLAN-118, E-STK-PLAN-291).
* Keep a distinction between direct field writes, bulk writes with preserved timestamps and full document saves. Request-local caches are important for warehouse filtering, adjustment detection and currency precision. Per-batch serial lookups and per-item historical balance calls can dominate large forms (E-STK-PLAN-096, E-STK-PLAN-124, E-STK-PLAN-128, E-STK-PLAN-199, E-STK-PLAN-376).
* Preserve observed edge behavior until product owners decide otherwise. Selection invalidation compares only newly added identifiers. A submitted list's fallback rows may share the original collection. The dormant serial consolidation path has a potential zero divisor (E-STK-PLAN-103, E-STK-PLAN-169, E-STK-PLAN-191).
* Ordering hazards to keep visible: work order creation raises its error without committing the orders already saved (E-STK-PLAN-072); the reserved figure for repeated order rows goes stale within one call (E-STK-PLAN-460); the reservation barrier filters items and warehouses independently (E-STK-PLAN-182); the 100 percent picked test is an equality (E-STK-PLAN-080); the standard cost coverage check looks at present stock, not stock on the posting date (E-STK-PLAN-164).
* Use the access matrices in E-STK-PLAN-334, E-STK-PLAN-347, E-STK-PLAN-356, E-STK-PLAN-359 and E-STK-PLAN-368 alongside endpoint checks. Separate a caller's write authorization from permission bypass on internal child operations.

## Open questions

* E-STK-PLAN-054 — Which prices and tax rows are supplied by each external target controller?
* E-STK-PLAN-145 — What external pricing adjustments occur at save?
* E-STK-PLAN-154 — Which historical valuation exceptions in the external replay engine affect the input holdings for E-STK-PLAN-397 through E-STK-PLAN-400?
* E-STK-PLAN-324 — Do any custom clients rely on the Sales Order dialogue branch? The in-tree calls identified in E-STK-PLAN-405 and E-STK-PLAN-406 use manufacturing documents.
* E-STK-PLAN-382 — Which fiscal and cumulative limits apply in the external budget controller?
* E-STK-PLAN-058, E-STK-PLAN-069 — Is it intended that the purpose lists are not enforced?
* E-STK-PLAN-461 — Is it intended that the receipt-triggered transfer to Work Order moves nothing? Established by reading only.
* E-STK-PLAN-103 — The restore of rows on an emptied submitted list appears ineffective; established by reading only.
