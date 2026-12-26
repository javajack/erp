# Stock entry

## Purpose and scope

A Stock Entry records where stock leaves, where it arrives, what it costs and which other documents can claim it. One line can represent an issue, a receipt or both sides of a transfer. Production joins many issue lines to one or more receipts. The posting instant, the order in which the lines are processed and the identity of each line can all affect the result.

This chapter covers ERPNext at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`. References point to the companion rule file. Read ranges inclusively. Business purpose and the user-facing type are separate. A custom type can give a familiar operation a new name or make a transfer use transit by default, which then cannot be switched off on a draft (E-STK-ENTRY-034, E-STK-ENTRY-115, E-STK-ENTRY-270 through E-STK-ENTRY-272). The framework replaces the purpose with the type's purpose on every save of a new or draft entry, before validation; validation itself only fills an empty purpose. Setting a type from a purpose is a separate path used by code that creates entries (E-STK-ENTRY-115). A type is named by the user, its purpose is set once and its transit default shows only for Material Transfer (E-STK-ENTRY-287).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Stock Entry | One company’s movement voucher | Series, purpose, posting instant, warehouse defaults, completion and loss, item and charge tables, value totals | Type, bill of materials (BOM), Work Order, Job Card, outgoing or source entry, pick and supplier documents | Submittable. Return, opening, transit, amendment, inspection, bill and putaway flags. See E-STK-ENTRY-289 through E-STK-ENTRY-294. |
| Stock Entry Detail | An individual movement, keyed by its own hash | Item, entered and stock units, factor, quantities, warehouses, basic and loaded costs | Header, demand and source detail identifiers, serial and batch bundle, inspection, accounting dimensions | Child status follows parent. Finished, secondary, manual pricing, direct tracking and zero-rate flags affect processing. See E-STK-ENTRY-295 through E-STK-ENTRY-298. |
| Stock Entry Type | User-named purpose preset | Purpose, standard designation and transit default | Selected by Stock Entry. Standard names are drawn from the purpose list. | Quick creation, no submit cycle, standard deletion protected. See E-STK-ENTRY-270 through E-STK-ENTRY-272 and E-STK-ENTRY-287 through E-STK-ENTRY-288. |

The entry needs a series, company, type and item table. Each line needs item, quantity, entered unit, stock unit and conversion factor. The name of a supplied-material detail depends on the owning order. Purchase orders take precedence over inward orders, followed by the ordinary subcontracting route. Pick progress uses the child reference, even when several lines refer to the same pick (E-STK-ENTRY-006 and E-STK-ENTRY-007). The dashboard looks up reservations by their originating voucher (E-STK-ENTRY-286).

Stock User, Manufacturing User, Manufacturing Manager and Stock Manager hold the full voucher rights including submit, cancel and amend, and only Stock Manager also imports and exports (E-STK-ENTRY-290). On Stock Entry Type, System Manager, Manufacturing Manager and Stock Manager maintain records and Stock User only reads (E-STK-ENTRY-288). Both voucher tables take accounting dimensions, with company defaults filled in by the browser (E-STK-ENTRY-427). The remaining header and line fields are listed in E-STK-ENTRY-422 and E-STK-ENTRY-423.

## Lifecycle and states

1. **Create a draft.** Initialize the posting instant from the current date and time. An explicit time switch controls whether validation replaces it. Read current bin totals on load and before printing. Before insert, consider reserved inputs for a reserving subcontract order (E-STK-ENTRY-008, E-STK-ENTRY-009, E-STK-ENTRY-337). On a draft the posting date and time stay read-only until `set_posting_time` is ticked (E-STK-ENTRY-431). Every save also runs the generic checks for closed accounting periods, company-restricted masters and running deletion jobs (E-STK-ENTRY-424 through E-STK-ENTRY-426).
2. **Prepare and validate.** Putaway may replace lines. Fill blank accounting dimensions and set the order’s substitution permissions. Check references before pricing. Derive stock quantities before verifying the quantities of a disassembly. Classify outputs before resetting warehouse directions. The controller locks existing bins by name before submit or cancel validation. Dimension links must belong to the voucher company when they have an owner (E-STK-ENTRY-351 and E-STK-ENTRY-352). The full sequence is in E-STK-ENTRY-010 through E-STK-ENTRY-015. Saving also associates tracking bundles with the voucher and its lines (E-STK-ENTRY-029 and E-STK-ENTRY-345).
3. **Submit.** Check additional expense accounts. Complete tracking using E-STK-ENTRY-353 and E-STK-ENTRY-354, update the order and release competing reservations before posting issues. Post receipts after issues. Check future batch balances, finish serial mapping, reserve the new stock, refresh supplier and pick progress, post accounting, request reposting and recalculate dependent records (E-STK-ENTRY-027, E-STK-ENTRY-064, E-STK-ENTRY-134 through E-STK-ENTRY-163).
4. **Edit after submission.** The print heading and line availability have explicit metadata allowances. The pending card production check exempts a post-submission edit. Submitted raw tracking links can be filled once with write and submit rights. Rows already assigned cannot be edited or cleared (E-STK-ENTRY-186, E-STK-ENTRY-261 through E-STK-ENTRY-266, E-STK-ENTRY-291, E-STK-ENTRY-296).
5. **Cancel.** Check downstream reservations and repair ownership before reversing. Recompute order balances from surviving submissions. Reverse destination legs before sources, then accounting. Recalculate future costs, project totals, receipt progress, inspections and reservations. A cancelled dispatch returns the request to Not Started and a cancelled linked receipt returns it to In Transit. Batches created automatically are deleted, and links from ledger, repost, bundle and inspection records do not block the cancellation (E-STK-ENTRY-028). The base regional callback is empty. Tracking cleanup flags the bundle and children as cancelled and removes links (E-STK-ENTRY-355 and E-STK-ENTRY-356). The special removal of linked draft receipts uses historical purpose names outside the accepted set (E-STK-ENTRY-028, E-STK-ENTRY-033 through E-STK-ENTRY-037, E-STK-ENTRY-160, E-STK-ENTRY-218 through E-STK-ENTRY-225).
6. **Amend or delete.** Keep the predecessor in `amended_from` on the replacement. Respect the exclusions on copying, particularly source row links, tracking and inspection. The new-form company reset skips amendments. The explicit delete veto is on standard type records (E-STK-ENTRY-272, E-STK-ENTRY-291, E-STK-ENTRY-298, E-STK-ENTRY-329, E-STK-ENTRY-403, E-STK-ENTRY-404).

The list indicator is a presentation decision. A manufacturing return can outrank draft or cancelled state, and a submitted transit dispatch remains pending below full receipt. Do not infer document status from its color (E-STK-ENTRY-299). The application also calls the Material Request completion and requested-quantity handler on both submission and cancellation. That handler counts submitted rows by request detail. Its balances are distinct from transit state (E-STK-ENTRY-225, E-STK-ENTRY-349 and E-STK-ENTRY-350).

## Main flows

### Move stock and receive it in parts

1. Choose Material Issue to remove stock, Material Receipt to add it or Material Transfer to move it. Normalize the permitted sides of every line using E-STK-ENTRY-047 through E-STK-ENTRY-049. Automatic putaway uses vacant capacity in priority order. Capacity validation can also run without automatic placement (E-STK-ENTRY-342).
2. For transit, send to a company Transit warehouse. The browser can derive that warehouse from the source or company. The server checks membership independently (E-STK-ENTRY-051, E-STK-ENTRY-318).
3. To end transit, map only the positive remainder of each dispatch line. Preserve the original stock quantity through a round trip between units. Move destination dimensions into the new source. Exclude tracked units already received. The new outward draft drops earlier selections. On submission the destination gets a signed inward copy and later tracked movements can block a backdated transfer (E-STK-ENTRY-398 and E-STK-ENTRY-399). The simpler form population method uses the full quantity (E-STK-ENTRY-138, E-STK-ENTRY-168, E-STK-ENTRY-232 through E-STK-ENTRY-235).
4. Validate original item, warehouse and chronology, then aggregate submitted receipts by source detail and enforce the cumulative cap. Update the original lines and the weighted percentage on each dispatch. A partially received request stays in transit, and the comparison is unrounded, so any shortfall at all keeps it there (E-STK-ENTRY-050, E-STK-ENTRY-075, E-STK-ENTRY-222 through E-STK-ENTRY-225).

### Supply and complete production

1. Start with a work order or a bill. Resolve the order’s bill, transfer route and remaining production. A pick list suppresses regeneration. Job Card output uses its own builder (E-STK-ENTRY-052 through E-STK-ENTRY-057, E-STK-ENTRY-174, E-STK-ENTRY-237, E-STK-ENTRY-238, E-STK-ENTRY-273 through E-STK-ENTRY-280, E-STK-ENTRY-358 and E-STK-ENTRY-359).
2. Transfer materials to work in progress by requirement and source. Filter by card and operation where relevant. Aggregate target-adjusted requirements before deciding what is still pending (E-STK-ENTRY-207 through E-STK-ENTRY-209).
3. Choose the source of consumption. Backflush means deriving consumed inputs from the bill or from the quantities transferred. A separate consumption entry may already carry the entire material cost. With transfers, track remaining balances by actual item, warehouse and original code. Deduct matching batches and serials first (E-STK-ENTRY-175 through E-STK-ENTRY-183, E-STK-ENTRY-199 through E-STK-ENTRY-206, E-STK-ENTRY-254 through E-STK-ENTRY-258). Output of an earlier operation is picked from its own pool, and a short pool stops the operation instead of picking part (E-STK-ENTRY-259, E-STK-ENTRY-260).
4. Split permitted substitutions in proportion to remaining materials, using historical transfers if no positive balance remains. Preserve both identities. A prior transferred pair can remain usable after a permission change (E-STK-ENTRY-062, E-STK-ENTRY-063, E-STK-ENTRY-193, E-STK-ENTRY-243 through E-STK-ENTRY-245).
5. Receive finished quantity net of loss and classify secondary products. Actual card records can displace estimates. Keep separate bill row identities even when the same item is produced more than once (E-STK-ENTRY-004, E-STK-ENTRY-184 through E-STK-ENTRY-198). For Repack, multiple distinct finished codes require manual pricing on each retained code (E-STK-ENTRY-020). On the nested route the secondary rows come only from child bills, not from the entry's own bill (E-STK-ENTRY-452). Materials read from a job card always take the company adjustment account and cost center, a stock or card unit with factor 1 and no alternative permission (E-STK-ENTRY-274, E-STK-ENTRY-460, E-STK-ENTRY-461).
6. For a return of production inputs, test card and order availability separately. Balances are held per actual item, can be negative and ignore other drafts (E-STK-ENTRY-443). The card’s maximum supported finished quantity uses the largest returned component proportion. The normal order window is Completed or Closed, with a draft card exception (E-STK-ENTRY-056, E-STK-ENTRY-058 through E-STK-ENTRY-060).
7. After posting Manufacture or Repack, validate existing tracking links before filling gaps. Automatic allocation uses the largest fractional remainders by input item. With several targets, batch-only inputs remain unassigned. The browser’s manual dialog uses equal blocks for divisible serial groups (E-STK-ENTRY-261 through E-STK-ENTRY-269, E-STK-ENTRY-311 through E-STK-ENTRY-313).

Work order status comes from a fresh calculation. Production plus loss reaching target completes an active order. Transfers, consumption and operation activity can put an unfinished order in process. A reserving order that has yet to start can show full or partial reservation. Quantity recalculation handles additional transfers separately and cannot reduce production below disassembly (E-STK-ENTRY-360 through E-STK-ENTRY-364).

Reserve unfinished materials by actual item. For finished receipts choose dependent subassemblies, inward orders, intermediate cards or sales demand in that precedence. Allocate each receipt only once up to remaining demand and release by originating voucher and detail on cancellation (E-STK-ENTRY-365 through E-STK-ENTRY-369).

### Recover components by disassembly

1. Prefer a specific manufacture entry. A unique submitted production voucher for the order becomes that source. Several results require read access to every result and use the order aggregate. Without either, use the bill (E-STK-ENTRY-169 through E-STK-ENTRY-173).
2. Consume the finished product. Receive the original inputs and issue the original secondary outputs. For partial recoveries, compute entitlement on cumulative progress and subtract movements already recorded. This lets the final recovery pick up the rounding remainder (E-STK-ENTRY-065 through E-STK-ENTRY-072).
3. Reject stale component omissions and altered stock quantities. Check recovery time against source time. Assign remaining source serials and batches at submission, or use work order history. Update the order’s recovered quantity and undo it on cancellation (E-STK-ENTRY-022 through E-STK-ENTRY-026, E-STK-ENTRY-076, E-STK-ENTRY-156, E-STK-ENTRY-357). A disassembly with a completion quantity above tolerance but no finished row is refused (E-STK-ENTRY-444). The time check reads the source entry's posting instant without testing its status or purpose (E-STK-ENTRY-445).

### Supply a subcontractor or process customer materials

1. Build a supplier dispatch from outstanding supplied materials. Use Purchase Order only for the legacy route. Bill-based dispatch enforces net requirements plus allowance. Transfer-based dispatch instead requires attribution to a valid finished item (E-STK-ENTRY-122 through E-STK-ENTRY-128, E-STK-ENTRY-252, E-STK-ENTRY-253).
2. Release the linked work order reservation, post the movement and reserve by supplied row and destination. A component return is limited by remaining supplier stock. Reserve only the uncovered requirement after the return (E-STK-ENTRY-061, E-STK-ENTRY-158 through E-STK-ENTRY-163).
3. Rebuild supplied and returned amounts, bins and supplier status. Cancellation must leave enough material by batch and by item for prior consumption (E-STK-ENTRY-218 through E-STK-ENTRY-221, E-STK-ENTRY-227). Reserved quantity in the bin and consumed quantity on the order are recalculated as E-STK-ENTRY-453 and E-STK-ENTRY-454 state. Bin recalculation reads Subcontracting Order tables even for a purchase order, and on the purchase order route the consumption lookup behind the cancellation check finds nothing (E-STK-ENTRY-457).
4. For inward subcontracting distinguish receipts of customer inputs, sending unused material back, delivering output and receiving a return. Preserve unchanged bundle claims before allocating manually selected or remaining reservations (E-STK-ENTRY-034, E-STK-ENTRY-118 through E-STK-ENTRY-121, E-STK-ENTRY-328).

The supplier balance begins with dispatches less returns. Deduct consumption from the matching finished product’s transfers first and then from other transfers on the order. Keep unsupplied batch amounts for cancellation checks (E-STK-ENTRY-409 through E-STK-ENTRY-412). Supplier reservation reversal reconstructs the order of submits and cancellations from ledger creation times. It removes the reversing voucher’s shares after replay (E-STK-ENTRY-394 through E-STK-ENTRY-397).

Customer receipts have their own cost treatment. The ledger unit valuation is set to zero. The customer cost includes additional cost per stock unit and is averaged over the remaining material. An extra material can create a new submitted order child. Product delivery, raw return and product return each have different ceilings and tracking requirements (E-STK-ENTRY-370 through E-STK-ENTRY-384). Production updates consumption by item and warehouse and records secondary output separately. Receipt reservations and later work order claims constrain reversal. The inward order derives progress and status from the revised totals (E-STK-ENTRY-385 through E-STK-ENTRY-393). When the order's own reservation is too small, unused work order holds are released, and cancelling a raw material return gives them back within stated caps (E-STK-ENTRY-439, E-STK-ENTRY-440).

### Set samples aside

1. Check the company’s retention warehouse and compare integer quantities to the received and remaining sample allowance per batch.
2. Duplicate outward tracking, retain eligible selections and save the resulting bundles. Return an unsaved transfer only if it has lines. A caller abandoning this form may already have created tracking records (E-STK-ENTRY-230, E-STK-ENTRY-231, E-STK-ENTRY-250, E-STK-ENTRY-251, E-STK-ENTRY-309). A batch that already holds more than the sample maximum makes the allowance negative, not zero (E-STK-ENTRY-250).

## Calculations

**Units and precision.** Multiply entered quantity by its conversion factor, then round at the line’s stock quantity precision. Generated lines temporarily use entered precision. The server rejects a zero stock result unless the caller allows zero quantities or the rejected-quantity exception applies; a negative factor is not blocked at this step (E-STK-ENTRY-038). Whole-unit bill totals first remove noise at nine decimal places before taking the ceiling. A disassembly instead floors cumulative entitlement in the coarser indivisible unit. Use the site rounding method at each specified stage. Native rounding and explicit tolerances are identified separately (E-STK-ENTRY-001, E-STK-ENTRY-005, E-STK-ENTRY-038, E-STK-ENTRY-069, E-STK-ENTRY-082, E-STK-ENTRY-210, E-STK-ENTRY-339).

**Production limits.** Keep the header’s gross completion separate from the quantity of good units. Pending card or operation loss can replace entered loss. Actual finished stock can then imply a shortfall. Check transferred coverage, operation coverage, prior vouchers including drafts, this voucher’s own limit and card capacity independently. Their denominators and status filters differ (E-STK-ENTRY-043, E-STK-ENTRY-044, E-STK-ENTRY-055, E-STK-ENTRY-073, E-STK-ENTRY-074, E-STK-ENTRY-132, E-STK-ENTRY-185 through E-STK-ENTRY-187).

**Cost of output.** Price issues first. A two-sided transfer contributes no source-only material cost. A known zero consumption value must survive fallback pricing. Establish manual and individually valued secondary costs before the percentage-based rows. A nested bill’s share uses actual consumed rates and subtracts its own internal outputs. Reduce the finished pool by deducted outputs and manual finished value, divide by automatic finished stock and apply the residual bill percentage. Reposting can clamp a negative remainder. See E-STK-ENTRY-086 through E-STK-ENTRY-108 and E-STK-ENTRY-151. A target-only row that no rule reprices keeps a non-zero rate it already holds (E-STK-ENTRY-442). The switch that keeps outgoing rates affects only basic pricing; source rows still have amount and valuation rate recomputed (E-STK-ENTRY-086).

**Tracked source cost.** Serial-numbered issues average each serial's own inward rate, with fallbacks to the serial record and old ledger rows. Batches are valued individually or from a pooled balance, depending on the batch flag, the valuation method and `do_not_use_batchwise_valuation` (E-STK-ENTRY-447 through E-STK-ENTRY-449).

**Charges.** Without any target row carrying an item code the charge table is cleared (E-STK-ENTRY-110). Round a charge in account currency, multiply by its exchange rate and round again in company currency. Group by expense account. Allocate across finished rows for Manufacture and Repack, otherwise across destinations. Weight by basic amount, switching to stock quantity when the aggregate basic amount is zero. Difference successive rounded cumulative shares so the posting and valuation use the same allocation (E-STK-ENTRY-109 through E-STK-ENTRY-112). Manufacturing charges include eligible nonstock materials and operation costs (E-STK-ENTRY-178, E-STK-ENTRY-179, E-STK-ENTRY-239 through E-STK-ENTRY-241). An operation with components uses the largest already booked component quantity and the sum of booked component amounts. Split the remaining prorated cost by component rate using rounded cumulative amounts. Additional and corrective charges have separate eligibility checks (E-STK-ENTRY-405 through E-STK-ENTRY-408).

**Completion quantity.** An entry with neither bill mode nor a work order has its completion quantity reset to zero late in validation (E-STK-ENTRY-441).

**Totals.** Add allocated and landed charges to the rounded basic amount and round at line amount precision. Independently add charges divided by stock quantity to the basic rate. A transfer contributes its full amount to both directional totals. Their difference is incoming less outgoing. The separate document amount is blank for Manufacture and Repack (E-STK-ENTRY-113 and E-STK-ENTRY-114).

## Ledger postings

| Event | Debit or receipt | Credit or issue | Basis and cancellation | Rules |
|---|---|---|---|---|
| Stock movement | Destination, if present | Source, if present | Signed stock units. Issue first, reprice once after automatic picks, then receive. Reverse the concatenated legs and negate quantities on cancellation. | E-STK-ENTRY-134 through E-STK-ENTRY-140 |
| Inventory increase | Warehouse or item inventory | Line difference account | Stock ledger value change in company currency at debit precision. Decreases exchange the roles. | E-STK-ENTRY-141, E-STK-ENTRY-142 |
| Optional stock expense | Expenses added to stock | Its contra account | Net signed movement per nonopening stock line. Skip zero. | E-STK-ENTRY-143 |
| Additional charge | Line expense | Charge expense | Rounded base share with account-currency credit. Standard cost uses a debit, other methods start with a negative credit. | E-STK-ENTRY-144 |
| Landed cost | Line expense | Landed expense | Use the allocation’s company amount and original account amount, applying allocation dimensions to the charge side. | E-STK-ENTRY-149 |
| Standard cost variance | Manufacturing variance or purchase price variance | Line expense | Full computed line amount less positive incoming ledger value. Reverse roles for a negative difference. | E-STK-ENTRY-145 through E-STK-ENTRY-147 |
| General reversal | Original credit | Original debit | Swap sides in company, account and transaction currency. Immutable accounting retains originals and posts active inverses on the cancellation date. | E-STK-ENTRY-148, E-STK-ENTRY-150 |

Posting requires an expense account on each tracked-in-ledger line, and a cost center when that account is Profit and Loss (E-STK-ENTRY-450). A warehouse with no mapped inventory account falls back through its ancestors and company defaults (E-STK-ENTRY-451). The finished map is split by cost center allocation, merged and sign-normalised (E-STK-ENTRY-150).

Before posting, check closed periods and the latest standard cost boundary. Coordinate affected closings, stop cancellation during an active repost and enforce both role-controlled stock freezes (E-STK-ENTRY-413 through E-STK-ENTRY-417). Resolve the inventory and optional expense account pairs separately (E-STK-ENTRY-402).

The final receipt value can differ from quantity times the displayed rate. A transfer uses the magnitude of the actual source value change plus the line’s additional cost. For automatic production the largest eligible finished line absorbs the rounding remainder, with earlier row index breaking ties. Any manual output suppresses that adjustment. Keep bundle children and warehouse totals consistent with the resulting ledger amount (E-STK-ENTRY-418 through E-STK-ENTRY-421).

Project material cost is refreshed separately. The calculation negates eligible stock ledger changes and adds capitalized additional and landed charges. It excludes Material Receipt. Recompute both gross margin and its percentage under the same project lock (E-STK-ENTRY-348).

## Validations by document

| Document | What must be checked | Rules |
|---|---|---|
| Stock Entry | Approved purpose, referenced companies, parentage of child references, chronology, account restrictions, applicable order status and the required movement directions. | E-STK-ENTRY-016, E-STK-ENTRY-017, E-STK-ENTRY-034, E-STK-ENTRY-045 through E-STK-ENTRY-057, E-STK-ENTRY-075 through E-STK-ENTRY-077 |
| Stock Entry | For production, verify the input route, bill, substitution, order, operation, card and output constraints. A valuation mode alone cannot classify a Manufacture receipt. | E-STK-ENTRY-020, E-STK-ENTRY-021, E-STK-ENTRY-030 through E-STK-ENTRY-033, E-STK-ENTRY-062 through E-STK-ENTRY-074, E-STK-ENTRY-080 through E-STK-ENTRY-084, E-STK-ENTRY-126 through E-STK-ENTRY-132, E-STK-ENTRY-186 |
| Stock Entry Detail | Require an active stock item and valid nonzero converted quantities. Check source availability at the posting instant when refreshing availability. Check request and pick identity, warehouse, cumulative quantities, inspection, serial ownership and batch expiry. | E-STK-ENTRY-038 through E-STK-ENTRY-042, E-STK-ENTRY-078, E-STK-ENTRY-079, E-STK-ENTRY-164 through E-STK-ENTRY-167, E-STK-ENTRY-212 through E-STK-ENTRY-217 |
| Stock Entry Detail | Reject ledger bundle reuse. Enforce enabled and integer units, mandatory inventory dimensions, capacity, and valid outward tracking. Direct batch checks and the shared batch checks have different exemptions. | E-STK-ENTRY-137, E-STK-ENTRY-338 through E-STK-ENTRY-346 |
| Stock Entry Type | Restrict standard names, prohibit standard transit presets and clear transit on nontransfer custom types. | E-STK-ENTRY-270 through E-STK-ENTRY-272 |
| Stock Entry (every save) | Posting date outside closed accounting periods unless the user holds the exempted role; referenced masters allowed for the company; no running deletion job for this document type. | E-STK-ENTRY-424 through E-STK-ENTRY-426 |

The server and form do different work. The form restricts order, item, unit and warehouse searches, can clear and refill the entire grid, and can overwrite accounting defaults after a company change. It protects certain manually entered rates against late replies. It counts serial lines before the server trims them. Use E-STK-ENTRY-300 through E-STK-ENTRY-336 for these interaction rules. Warehouse lookup also checks user permissions on the server (E-STK-ENTRY-249).

Other browser-only behaviour includes the compact grid colours and amounts (E-STK-ENTRY-428), allowed additional cost accounts and their currency conversion (E-STK-ENTRY-429, E-STK-ENTRY-430), row barcode and quick-create prefill (E-STK-ENTRY-432), refresh conveniences (E-STK-ENTRY-433), hiding serial and batch fields by user default (E-STK-ENTRY-434), creating quality inspections (E-STK-ENTRY-436), choosing alternate items (E-STK-ENTRY-437) and putaway allocation, which rebuilds the whole grid (E-STK-ENTRY-438). The additional cost account filter is enforced only in the browser.

## Configuration switches

Unspecified means that the field definition gives no explicit default. For a numeric setting, the rule identifies where a missing input becomes zero.

| Setting | Declared default | Effect | Rule ids |
|---|---|---|---|
| Stock Settings `action_if_quality_inspection_is_not_submitted` | Stop | Choose warning or refusal for an unsubmitted inspection. | E-STK-ENTRY-217 |
| Stock Settings `allow_negative_stock` | Off | Allow negative stock globally. An item can allow it individually. | E-STK-ENTRY-079 |
| Stock Settings `disable_serial_no_and_batch_selector` | Off | Hide the tracking selector. | E-STK-ENTRY-300 |
| Stock Settings `action_if_quality_inspection_is_rejected` | Stop | Choose warning or refusal for an unaccepted inspection. | E-STK-ENTRY-217 |
| Stock Settings `mr_qty_allowance` | Unspecified | Extend Material Request quantities by a percentage. | E-STK-ENTRY-350 |
| Stock Settings `enable_stock_reservation` | Off | Prefer unreserved transferred batches when they cover demand. | E-STK-ENTRY-204 |
| Stock Settings `auto_create_serial_and_batch_bundle_for_outward` | On | Create outward tracking where no bundle exists. | E-STK-ENTRY-117 |
| Stock Settings `allow_to_edit_stock_uom_qty_for_stock_entry` | Off | Allow stock quantity edits on the form. | E-STK-ENTRY-300 |
| Stock Settings `use_serial_batch_fields` | On | Prefer direct fields in consumption and transit mapping. | E-STK-ENTRY-206, E-STK-ENTRY-235 |
| Stock Settings `do_not_use_batchwise_valuation` | Off | Pool batch pricing subject to individual batch exceptions. | E-STK-ENTRY-096, E-STK-ENTRY-448, E-STK-ENTRY-449 |
| Stock Settings `validate_material_transfer_warehouses` | Off | Require distinct warehouses or a qualifying dimension change. | E-STK-ENTRY-084 |
| Stock Settings `auto_map_raw_materials_to_finished_goods` | Off | Allocate outstanding raw tracking links on submission. | E-STK-ENTRY-269 |
| Manufacturing Settings `overproduction_percentage_for_work_order` | Unspecified | Relax order and operation production ceilings. | E-STK-ENTRY-055, E-STK-ENTRY-073, E-STK-ENTRY-074, E-STK-ENTRY-132, E-STK-ENTRY-207 |
| Manufacturing Settings `backflush_raw_materials_based_on` | BOM | Choose bill requirements or actual transfers. A bill can override this. | E-STK-ENTRY-175, E-STK-ENTRY-182, E-STK-ENTRY-275 |
| Manufacturing Settings `material_consumption` | Off | Permit separate consumption and relax the source-line requirement. | E-STK-ENTRY-021, E-STK-ENTRY-053, E-STK-ENTRY-094, E-STK-ENTRY-106, E-STK-ENTRY-107, E-STK-ENTRY-175 |
| Manufacturing Settings `make_serial_no_batch_from_work_order` | Off | Use order tracking for finished stock. | E-STK-ENTRY-018, E-STK-ENTRY-191, E-STK-ENTRY-226 |
| Manufacturing Settings `job_card_excess_transfer` | Off | Allow excess transfer and relax card detail requirements. | E-STK-ENTRY-032, E-STK-ENTRY-153 |
| Manufacturing Settings `get_rm_cost_from_consumption_entry` | Off | Use separate consumption costs when continuous consumption is enabled. | E-STK-ENTRY-094, E-STK-ENTRY-106, E-STK-ENTRY-107 |
| Manufacturing Settings `validate_components_quantities_per_bom` | Off | Enforce bill quantities when the backflush path qualifies. | E-STK-ENTRY-080 |
| Manufacturing Settings `transfer_extra_materials_percentage` | Unspecified | Extend production transfers and work order picks. | E-STK-ENTRY-083, E-STK-ENTRY-207, E-STK-ENTRY-213 |
| Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` | Off | Include nested secondary outputs and operation costs. | E-STK-ENTRY-194, E-STK-ENTRY-240 |
| Buying Settings `backflush_raw_materials_of_subcontract_based_on` | BOM | Choose supply ceilings or finished item attribution. | E-STK-ENTRY-122, E-STK-ENTRY-125, E-STK-ENTRY-253 |
| Buying Settings `over_transfer_allowance` | Unspecified | Increase bill-based dispatch limits. | E-STK-ENTRY-122 |
| Stock Reposting Settings `item_based_reposting` | On | Request item-based valuation reposts. | E-STK-ENTRY-347 |
| Company `enable_perpetual_inventory` | On | Require difference and charge accounts and activate stock accounting. | E-STK-ENTRY-045, E-STK-ENTRY-064, E-STK-ENTRY-141 |
| Company `enable_item_wise_inventory_account` | Off | Use item inventory mapping in place of warehouse mapping. | E-STK-ENTRY-142 |
| Accounts Settings `book_stock_expense_gl_entries` | Off | Post the additional stock expense pair. | E-STK-ENTRY-143 |
| Selling Settings `allow_delivery_of_overproduced_qty` | Off | Allow delivery up to produced quantity even above the inward order quantity. | E-STK-ENTRY-379 |
| Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation` | Off | Prorate remaining corrective cost into eligible production. | E-STK-ENTRY-408 |
| Stock Settings `stock_frozen_upto`, `stock_frozen_upto_days`, `stock_auth_role` | Unspecified | Freeze through a fixed date or at a rolling age, with a role exemption. | E-STK-ENTRY-417 |
| Site `bin_lock_wait_timeout` | 600 when absent or zero | Set the MariaDB wait for the ordered bin lock statement. | E-STK-ENTRY-351 |
| Database `reserved_components_return_cutoff` | Optional | Omit earlier and equal-time component returns from replay. | E-STK-ENTRY-396 |
| System Settings `rounding_method` | Legacy fallback | Select how floating values round at supplied precision. | E-STK-ENTRY-001 |
| Database `float_precision` | Fallback of three places | Round the dispatch balance and limit. | E-STK-ENTRY-123 |
| UOM `must_be_whole_number` | Per unit | Enforce whole quantities and control splits, ceilings and recovery steps. | E-STK-ENTRY-005, E-STK-ENTRY-069, E-STK-ENTRY-082, E-STK-ENTRY-339 |
| Work Order and Item `allow_alternative_item` | Per record | Control whether new substitutions are offered. | E-STK-ENTRY-013, E-STK-ENTRY-062, E-STK-ENTRY-165 |
| Order `reserve_stock` | Per order | Select reserved inputs, release them and reserve output where eligible. | E-STK-ENTRY-009, E-STK-ENTRY-157 through E-STK-ENTRY-163 |
| Company `sample_retention_warehouse` | Per company | Required for retention and excluded from ordinary form source searches. | E-STK-ENTRY-251, E-STK-ENTRY-326 |
| Warehouse and Company `default_in_transit_warehouse` | Per record | Look up warehouse first, then company. | E-STK-ENTRY-318 |
| Company expense, adjustment, operating and variance defaults | Per company | Supply accounting fallbacks at the stages indicated. | E-STK-ENTRY-064, E-STK-ENTRY-145, E-STK-ENTRY-146, E-STK-ENTRY-166, E-STK-ENTRY-178 |
| Work Order or bill setting `complete_work_order_based_on` | Unspecified | With Manufactured Qty, add process loss to the target quantity. | E-STK-ENTRY-207, E-STK-ENTRY-238 |
| User default `enable_serial_and_batch_no_for_item` | Unset | When off, hide serial and batch fields in the grid. | E-STK-ENTRY-434 |
| Form field `set_posting_time` | Off | Make posting date and time editable. | E-STK-ENTRY-431 |
| Accounting Period `disabled`, closed documents and `exempted_role` | Per period | Block saving in a closed period. | E-STK-ENTRY-424 |
| Master `restrict_to_companies` | Per record | Limit which companies may reference it. | E-STK-ENTRY-425 |
| User default `use_serial_batch_fields` | Per user | Enable direct serial and batch fields on newly added or unbundled new rows. | E-STK-ENTRY-330 |

## Scheduled and background work

The extracted event registry contains no periodic job, override or inbound event handler targeting this package. The external Material Request event is described in E-STK-ENTRY-349 and E-STK-ENTRY-350. Submission can request future stock and accounting revaluation. Cancellation forces that request when historical ledger rows exist. A repeated consuming queue can trigger work even without a later voucher. For item-based requests, Standard Cost skips the full job unless a qualifying later reconciliation exists. A forced submission without any item jobs can request accounting alone. Reposting itself runs outside this package (E-STK-ENTRY-347, E-STK-ENTRY-400, E-STK-ENTRY-401).

## Callable methods

The server module is `erpnext.stock.doctype.stock_entry.stock_entry` except for the last row, which uses the adjacent `stock_entry_utils` module. Document methods act on the supplied entry. The endpoints below are the whitelisted surface. The production builder is also called from Job Card (E-STK-ENTRY-273 through E-STK-ENTRY-280).

| Method | Purpose | Rule ids |
|---|---|---|
| `StockEntry.get_stock_and_rate` | Check source access and refresh quantities, posting-time availability and prices. | E-STK-ENTRY-085, E-STK-ENTRY-188 |
| `StockEntry.get_item_details` | Return item, conversion, stock and accounting defaults for one row. | E-STK-ENTRY-164 through E-STK-ENTRY-167 |
| `StockEntry.set_items_for_stock_in` | Replace the grid with full dispatch rows. | E-STK-ENTRY-168 |
| `StockEntry.get_items` | Generate a bill, order, subcontract or disassembly grid. | E-STK-ENTRY-169 through E-STK-ENTRY-177 |
| `move_sample_to_retention_warehouse` | Prepare a transfer and save selected tracking bundles. | E-STK-ENTRY-230, E-STK-ENTRY-231 |
| `make_stock_in_entry` | Map only remaining quantities from a submitted transit dispatch. | E-STK-ENTRY-232 through E-STK-ENTRY-235 |
| `get_pending_work_orders` | Page permitted open production or recovery balances. | E-STK-ENTRY-236 |
| `get_work_order_details` | Return bill, warehouses and purpose-specific quantity defaults. | E-STK-ENTRY-237, E-STK-ENTRY-238 |
| `get_uom_details` | Resolve a conversion factor and unrounded stock quantity. | E-STK-ENTRY-247 |
| `get_expired_batch_items` | List enabled expired batches at readable locations. | E-STK-ENTRY-248 |
| `get_warehouse_details` | Authorize and price the selected item at a location and time. | E-STK-ENTRY-249 |
| `validate_sample_quantity` | Enforce receipt and retention limits. | E-STK-ENTRY-250, E-STK-ENTRY-251 |
| `get_items_from_subcontract_order` | Map outstanding supplier materials into a target entry. | E-STK-ENTRY-252, E-STK-ENTRY-253 |
| `get_fg_mapping` | Read finished identities and raw tracking links. | E-STK-ENTRY-261 through E-STK-ENTRY-263 |
| `set_fg_mapping` | Store validated tracking assignments under draft or submitted restrictions. | E-STK-ENTRY-264 through E-STK-ENTRY-266 |
| `stock_entry_utils.make_stock_entry` | Create a one-line entry with explicit save and submission opt-outs. | E-STK-ENTRY-281 through E-STK-ENTRY-285 |

## India-specific behaviour

The form defines an India-only helper for opening an excise Journal Entry. No call to that helper was found in these scripts. The helper creates a local document and does not post a tax or ledger entry (E-STK-ENTRY-333).

## Reports

No standalone report is defined in these files. The form provides stock and accounting ledger actions and previews (E-STK-ENTRY-435). Both previews can temporarily write submitted status to release production reservations. Run them inside a transaction that rolls back (E-STK-ENTRY-162 and E-STK-ENTRY-329).

## Porting notes

- Keep stock, accounting, order, reservation, inspection and project updates in the same transaction. Several checks occur after database writes. A late failure must roll back earlier changes. Preserve the production plan before work order lock order and the submitted traceability lock with a second blank-field condition (E-STK-ENTRY-055, E-STK-ENTRY-155, E-STK-ENTRY-218, E-STK-ENTRY-266).
- Preserve the distinction between no value and a known zero. Avoid replacing field-specific rounding with a single currency scale. A derived zero and an absent rate can take different branches (E-STK-ENTRY-091 through E-STK-ENTRY-098).
- Preserve stable line order, especially for weighted splits and tracking. An order-wide disassembly groups by code while selecting additional ungrouped attributes. Mixed units or warehouses can yield database-dependent representative values (E-STK-ENTRY-112, E-STK-ENTRY-173, E-STK-ENTRY-245, E-STK-ENTRY-268).
- Scope cached lookups to the same request or document lifetime. Batch reads for large bills, nested secondary costs and card history where possible. Preserve the attempt order and avoid collapsing repeated source details (E-STK-ENTRY-003, E-STK-ENTRY-094, E-STK-ENTRY-103 through E-STK-ENTRY-105, E-STK-ENTRY-203, E-STK-ENTRY-279).
- A reset of batch-only finished tracking passes a different warehouse key from ordinary generation. The card output mismatch diagnostic also reads a misspelled field. Treat these as compatibility cases (E-STK-ENTRY-019, E-STK-ENTRY-031, E-STK-ENTRY-191).
- The alternative lookup in E-STK-ENTRY-242 interpolates the selected order field and value. Restrict the field to valid order links and bind values. No production caller was found for that lookup or the transfer valuation helper in E-STK-ENTRY-246. E-STK-ENTRY-285 describes a local serial-normalization helper that the convenience endpoint never invokes.
- The card material account branch that keeps same-company values is dead because the query omits those fields; port the observed behaviour (E-STK-ENTRY-460).

## Open questions

The outstanding integration questions are listed below. Most concern behavior delegated outside the Stock Entry files.

- E-STK-ENTRY-096 — How do the external serial and batch valuation engines resolve incomplete history?
- E-STK-ENTRY-140 — How does the separate stock ledger engine reconcile future negative balances across all dimensions and reservation states during a full historical replay?
- E-STK-ENTRY-173 — When several production details of one item disagree on units or warehouses, which representative nonaggregated values will the target database return for the order-wide grouping?
- E-STK-ENTRY-074 — Does the deployed database driver merge adjacent placeholders and so disable the duplicate production check once two other entries exist?
- E-STK-ENTRY-079 — Can any interface invoke the availability refresh on a submitted entry?
- E-STK-ENTRY-192 — What does the framework return for the order alternative permission when no work order is named?
- E-STK-ENTRY-452 — Are the root bill's own secondary rows meant to be left out on the nested route?
- E-STK-ENTRY-457 — Is the purchase order route meant to be protected against cancelling consumed dispatches?
