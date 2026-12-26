# Stock ledger, valuation, bins, reposting and stock closing

## Purpose and scope

A stock movement changes two histories at once. It changes the number of stock units held for an item in a warehouse and the monetary value carried for those units. A receipt posted yesterday can change the cost of an issue posted today. A transfer can carry that change into another warehouse, and a manufacturing transaction can carry it into another item. The system records the immediate movement, maintains balances for quick reads and schedules work to bring subsequent valuations and accounting up to date.

This chapter describes ERPNext at revision `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`. The companion rules identify the evidence, guards, calculations and failure paths. In particular, distinguish the current voucher update (E-STK-LEDGER-244–E-STK-LEDGER-250), forward valuation (E-STK-LEDGER-259–E-STK-LEDGER-282), independent reconstruction for comparisons (E-STK-LEDGER-173–E-STK-LEDGER-208) and weekly consistency checks (E-STK-LEDGER-060–E-STK-LEDGER-065). They answer different questions and have different rounding and stopping rules.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Stock Ledger Entry | A dated movement and its resulting position | Signed stock quantity, running quantity, incoming and outgoing rates, valuation rate, value change, remaining value, queue, posting instant and creation | Item, Warehouse, Company, fiscal year, project, voucher and detail, linked detail, serial and batch bundle | Hash name, cancellation, adjustment, tracking, recalculation and bundle flags. The writer submits records even though metadata does not declare a submittable form. E-STK-LEDGER-033–E-STK-LEDGER-034, E-STK-LEDGER-250, E-STK-LEDGER-385–E-STK-LEDGER-387 |
| Bin | Current balances and commitments for one unique pair | Actual, planned, ordered, requested, reserved and projected units, value and rate | Item, Warehouse, stock UOM and warehouse company | Hash name, calculated read-only balances, unique pair. E-STK-LEDGER-005–E-STK-LEDGER-017, E-STK-LEDGER-376–E-STK-LEDGER-377 |
| Repost Item Valuation | A durable request to reprice a voucher or positions from a point in time | Basis, date and time, options, status, saved work, indices, progress counters and failure detail | Dynamic voucher or item and warehouse, company, parent request and private file | Submittable, hash name. Processing state is separate from document status. E-STK-LEDGER-094–E-STK-LEDGER-113, E-STK-LEDGER-378–E-STK-LEDGER-380 |
| Stock Reposting Settings | Site-wide scheduler policy | Basis, concurrency, accounting split, permitted hours, exempt weekday, weekly check, serial pricing and notification role | Role and scheduled jobs | Single change-tracked record. E-STK-LEDGER-029–E-STK-LEDGER-032, E-STK-LEDGER-388–E-STK-LEDGER-389 |
| Stock Closing Entry | A company interval for producing reusable openings | Required company and end, derived start, status, amendment link | Company, previous closing by date, linked balance rows | Submittable and renamable with series `CBAL-.#####`. Separately tracks generation and staleness. E-STK-LEDGER-068–E-STK-LEDGER-081, E-STK-LEDGER-383–E-STK-LEDGER-384 |
| Stock Closing Balance | One snapshot at a particular grouping level | Quantity, cumulative value change, value, rate, effective date and time, dimension key and ageing data | Closing, company, item, warehouse, item group, stock UOM and optional batch | Read-only snapshot. Its usefulness as an opening depends on the header. E-STK-LEDGER-082–E-STK-LEDGER-093, E-STK-LEDGER-381–E-STK-LEDGER-382 |

Stock Reconciliation supplies count details and comparison adjustments. Serial and Batch Bundle supplies signed tracked movements. Work orders, sales, purchase and subcontracting orders, material requests, plans and explicit reservations supply commitments. These documents have their own controllers. The rules here follow the parts used for stock valuation and balances.

### Rights and form defaults

- The module declares install documents: the stock roles and the item groups All Item Groups and Default (E-STK-LEDGER-001).
- Ledger rows are deliberately left out of the framework lookup of documents linked to a record (E-STK-LEDGER-502).
- Bin grants reporting and reading to Sales, Purchase and Stock users and managers. The user roles also have print and email. Stock Ledger Entry and Stock Closing Balance grant Stock User and Accounts Manager reading, export and reporting, with print for Stock User. None of those grants allows direct balance editing. Bin recalculation checks write permission on the repost request type (E-STK-LEDGER-005, E-STK-LEDGER-366, E-STK-LEDGER-377, E-STK-LEDGER-382, E-STK-LEDGER-387).
- System Manager, Stock Manager and Accounts Manager can create, read, write, delete and submit requests and use email, export, print, reporting and sharing. Only the first two can cancel. The grants omit amendment. A new request defaults to Transaction with negative stock allowed. Company and linked posting fields come from the selected source. The progress attachment, counters, error and status do not carry over on copy (E-STK-LEDGER-378–E-STK-LEDGER-380).
- System Manager, Stock Manager and Stock User receive the closing operations including submission, cancellation, amendment, deletion and sharing. Start and amendment source are read-only and do not copy. Only System Manager has settings grants (E-STK-LEDGER-383–E-STK-LEDGER-384, E-STK-LEDGER-388).
- The browser limits voucher types and warehouses, clears incompatible selectors on basis changes and requests company resolution when both voucher fields exist. The submitted voucher filter depends on company already being set at setup. Server validation is still required. Progress redraws for matching active requests and ignores falsy counter updates. The list and form expose different restart actions. Ledger refresh hides the secondary action (E-STK-LEDGER-366–E-STK-LEDGER-375).

### Field reference

The following tables describe stored fields, excluding visual section and column breaks. An empty constraint cell means the schema imposes none of the listed constraints. A controller can impose additional requirements during posting. A link names its target, and a dynamic link names the field that supplies the target type.

#### Bin (E-STK-LEDGER-376–E-STK-LEDGER-377, E-STK-LEDGER-497–E-STK-LEDGER-498)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `item_code` | Link → `Item` |  | Required · Read-only |
| `warehouse` | Link → `Warehouse` |  | Required · Read-only |
| `actual_qty` | Float | `0.00` | Read-only |
| `planned_qty` | Float |  | Read-only |
| `indented_qty` | Float | `0.00` | Read-only |
| `ordered_qty` | Float | `0.00` | Read-only |
| `reserved_qty` | Float | `0.00` | Read-only |
| `reserved_qty_for_production` | Float |  | Read-only |
| `reserved_qty_for_sub_contract` | Float |  | Read-only |
| `reserved_qty_for_production_plan` | Float |  | Read-only |
| `projected_qty` | Float |  | Read-only |
| `reserved_stock` | Float | `0` | Read-only |
| `stock_uom` | Link → `UOM` |  | Read-only |
| `company` | Link → `Company` | From `warehouse.company` | Read-only |
| `valuation_rate` | Float |  | Read-only |
| `stock_value` | Float |  | Read-only |

#### Repost Item Valuation (E-STK-LEDGER-378–E-STK-LEDGER-380)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `based_on` | Select → `Transaction`, `Item and Warehouse` | `Transaction` | Required |
| `voucher_type` | Link → `DocType` |  | Shown and required for transactions |
| `voucher_no` | Dynamic Link → `voucher_type` |  | Shown and required for transactions |
| `item_code` | Link → `Item` |  | Shown and required for item and warehouse requests |
| `warehouse` | Link → `Warehouse` |  | Shown and required for item and warehouse requests |
| `posting_date` | Date | From `voucher_no.posting_date` | Required · Read-only for transactions |
| `posting_time` | Time | From `voucher_no.posting_time` | Read-only for transactions |
| `status` | Select → `Queued`, `In Progress`, `Completed`, `Skipped`, `Failed`, `Cancelled` | `Queued` | Read-only · Excluded on copy |
| `company` | Link → `Company` | From `warehouse.company` |  |
| `reposting_reference` | Data |  | Read-only · Shown when `repost_only_accounting_ledgers` is set |
| `repost_only_accounting_ledgers` | Check | `0` | Shown for transactions |
| `allow_negative_stock` | Check | `1` |  |
| `via_landed_cost_voucher` | Check | `0` |  |
| `allow_zero_rate` | Check | `0` |  |
| `recreate_stock_ledgers` | Check | `0` | Shown for transactions |
| `recalculate_valuation_rate` | Check | `0` | Hidden |
| `skip_unchanged_entries` | Check | `0` | Hidden |
| `created_by_scheduler` | Check | `0` | Read-only · Excluded on copy · Shown when `created_by_scheduler` is set |
| `error_log` | Long Text |  | Read-only · Excluded on copy · In the Failed section |
| `items_to_be_repost` | Code |  | Read-only · Hidden · Excluded on copy · Omitted from print |
| `total_reposting_count` | Int |  | Read-only · Excluded on copy |
| `current_index` | Int |  | Read-only · Hidden · Excluded on copy · Omitted from print |
| `gl_reposting_index` | Int | `0` | Read-only · Hidden · Excluded on copy |
| `reposting_data_file` | Attach |  | Read-only · Excluded on copy |
| `amended_from` | Link → `Repost Item Valuation` |  | Read-only · Excluded on copy · Omitted from print |
| `total_vouchers` | Int |  | Read-only · Excluded on copy · In a hidden section |
| `vouchers_posted` | Int |  | Read-only · Excluded on copy · In a hidden section |

#### Stock Closing Balance (E-STK-LEDGER-381–E-STK-LEDGER-382)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `item_code` | Link → `Item` |  | Read-only |
| `warehouse` | Link → `Warehouse` |  | Read-only |
| `batch_no` | Link → `Batch` |  | Read-only |
| `posting_date` | Date |  | Read-only |
| `posting_time` | Time |  | Read-only |
| `posting_datetime` | Datetime |  | Read-only |
| `actual_qty` | Float |  | Read-only |
| `valuation_rate` | Currency → Company default currency |  | Read-only |
| `stock_value` | Currency → Company default currency |  | Read-only |
| `stock_value_difference` | Currency |  | Read-only |
| `company` | Link → `Company` |  | Read-only |
| `stock_closing_entry` | Link → `Stock Closing Entry` |  | Read-only |
| `item_name` | Data |  | Read-only |
| `item_group` | Link → `Item Group` |  | Read-only |
| `stock_uom` | Link → `UOM` |  | Read-only |
| `inventory_dimension_key` | Small Text |  | Read-only |
| `fifo_queue` | Long Text |  | Read-only |

#### Stock Closing Entry (E-STK-LEDGER-383–E-STK-LEDGER-384, E-STK-LEDGER-501)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `naming_series` | Select → `CBAL-.#####` |  |  |
| `company` | Link → `Company` |  | Required |
| `status` | Select → `Draft`, `Queued`, `In Progress`, `Completed`, `Outdated`, `Failed`, `Cancelled` | `Draft` | Read-only |
| `from_date` | Date | Day after latest submitted company close, otherwise earliest active submitted stock date capped at the end, or the end if history is absent | Read-only · Excluded on copy |
| `to_date` | Date |  | Required |
| `amended_from` | Link → `Stock Closing Entry` |  | Read-only · Excluded on copy · Omitted from print |

#### Stock Ledger Entry (E-STK-LEDGER-385–E-STK-LEDGER-387, E-STK-LEDGER-499–E-STK-LEDGER-500)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `item_code` | Link → `Item` |  | Read-only |
| `warehouse` | Link → `Warehouse` |  | Read-only |
| `posting_date` | Date |  | Read-only |
| `posting_time` | Time |  | Read-only |
| `posting_datetime` | Datetime |  |  |
| `is_adjustment_entry` | Check | `0` |  |
| `auto_created_serial_and_batch_bundle` | Check | `0` | Shown when `serial_and_batch_bundle` is set |
| `voucher_type` | Link → `DocType` |  | Read-only |
| `voucher_no` | Dynamic Link → `voucher_type` |  | Read-only |
| `voucher_detail_no` | Data |  | Read-only |
| `serial_and_batch_bundle` | Link → `Serial and Batch Bundle` |  |  |
| `dependant_sle_voucher_detail_no` | Data |  |  |
| `recalculate_rate` | Check | `0` | Read-only · Excluded on copy |
| `actual_qty` | Float |  | Read-only |
| `qty_after_transaction` | Float |  | Read-only |
| `incoming_rate` | Currency → Company default currency |  | Read-only |
| `outgoing_rate` | Currency → Company default currency |  | Read-only |
| `valuation_rate` | Currency → Company default currency |  | Read-only |
| `stock_value` | Currency → Company default currency |  | Read-only |
| `stock_value_difference` | Currency → Company default currency |  | Read-only |
| `stock_queue` | Long Text |  | Read-only · Omitted from print |
| `company` | Link → `Company` |  | Read-only |
| `stock_uom` | Link → `UOM` |  | Read-only |
| `project` | Link → `Project` |  |  |
| `fiscal_year` | Data |  | Read-only |
| `has_batch_no` | Check | `0` · From `item_code.has_batch_no` |  |
| `has_serial_no` | Check | `0` · From `item_code.has_serial_no` |  |
| `is_cancelled` | Check | `0` | Omitted from reports |
| `serial_no` | Long Text |  | Read-only |
| `batch_no` | Data |  | Read-only |

#### Stock Reposting Settings (E-STK-LEDGER-388–E-STK-LEDGER-389)

| Field | Type and options | Default or fetched value | Constraints |
|---|---|---|---|
| `limit_reposting_timeslot` | Check | `0` |  |
| `start_time` | Time |  | Shown and required when `limit_reposting_timeslot` is set |
| `end_time` | Time |  | Shown and required when `limit_reposting_timeslot` is set |
| `limits_dont_apply_on` | Select → blank, `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday` |  | Shown when `limit_reposting_timeslot` is set |
| `item_based_reposting` | Check | `1` |  |
| `do_not_fetch_incoming_rate_from_serial_no` | Check | `0` |  |
| `enable_parallel_reposting` | Check | `0` | Shown for item-based processing |
| `no_of_parallel_reposting` | Int | `4` | Shown when item and parallel processing both equal 1 |
| `enable_separate_reposting_for_gl` | Check | `0` | Shown when `item_based_reposting` is set |
| `notify_reposting_error_to_role` | Link → `Role` |  |  |
| `repost_incorrect_valuation_entries` | Check | `0` |  |

## Lifecycle and states

**Movements.** The source voucher owns cancellation. Posting submits a ledger document with caller controls. Cancellation first marks active originals cancelled and submits sign-reversed data with the cancellation flag. Active-history readers filter that flag. A direct cancellation of the ledger document is refused. A zero movement can be meaningful for reconciliation (E-STK-LEDGER-036, E-STK-LEDGER-050, E-STK-LEDGER-244–E-STK-LEDGER-250).

**Reposts.** A submitted request can be Queued, In Progress, Completed, Skipped or Failed. A supplied or existing status takes precedence over the default Queued. Discard sets Cancelled. Cancellation checks the processing status and blocks Queued and In Progress. Cancellation and deletion clear saved work attachments. Restart reloads a submitted Failed request, resets both indices and its progress and returns it to Queued. Completed and Skipped requests alone qualify for age-based pruning. The application registers 60 days with the framework log cleanup; the 90-day default applies only when the cleanup passes no number (E-STK-LEDGER-094, E-STK-LEDGER-108–E-STK-LEDGER-113). Covering or combining jobs can produce Skipped without running another pass (E-STK-LEDGER-114–E-STK-LEDGER-118, E-STK-LEDGER-253). Submission marks lockable submitted Completed company closings ending on or after the posting date Outdated. It skips locked rows. That invalidation precedes the test-only immediate processing checks (E-STK-LEDGER-110).

**Closings.** Draft, submitted and cancelled document states initially produce Draft, Queued and Cancelled respectively. A worker that finds reposts still pending records Failed before building anything (E-STK-LEDGER-080). Submission immediately attempts to queue generation, persisting In Progress before the worker starts. The worker may publish Completed, flag Outdated, fail or discover cancellation. Backdated activity can invalidate a previously Completed interval. Only a submitted Completed closing can provide the next opening. After permission, submission, period and later-closing checks, regeneration removes old rows and reuses the enqueue checks. Cancel later closings first. Cancellation deletes linked snapshots, and discard records Cancelled (E-STK-LEDGER-066–E-STK-LEDGER-085). The amendment link records provenance. The package defines no independent valuation algorithm for amended documents.

## Main flows

### Post or reverse a voucher

1. Ignore an empty batch. Use its first row for company resolution and voucher context. Check the protected closing, coordinate invalidation from the earliest supplied date, then enforce the effective standard revaluation boundary. At equal times a cancellation can conflict on creation order (E-STK-LEDGER-240–E-STK-LEDGER-244).
2. On cancellation look up one submitted request for this voucher with recreation disabled. In Progress blocks reversal. A Queued request is marked Skipped in memory and cancelled. Mark active originals cancelled, clear the future-entry cache and probe for later movements. Negate each movement and recover a missing rate from the newest matching voucher, item and detail by creation, without filtering warehouse or cancellation. The current-entry lookup saves the resolved posting instant in its arguments. It locks complete active pair rows at that instant, restricting creation to the current row’s creation except on cancellation, which includes all siblings (E-STK-LEDGER-164, E-STK-LEDGER-244–E-STK-LEDGER-249, E-STK-LEDGER-331, E-STK-LEDGER-417).
3. Submit each eligible movement, postponing later dimension checks. A zero-quantity row is skipped unless it is a Stock Reconciliation, and a non-stock item gets a ledger record but no bin or valuation work. Resolve the unique bin, capture explicit reservations and calculate current valuation. Even a landed-cost cancellation that bypasses current repricing enters the future quantity update. Update the bin and complete the grouped dimension checks when deferral ends (E-STK-LEDGER-147–E-STK-LEDGER-148, E-STK-LEDGER-246–E-STK-LEDGER-250).
4. Propagate provisional changes until the applicable reconciliation boundary, check future shortages, and schedule dependent work where required. During the interval before full replay, reports can warn users of pending valuations (E-STK-LEDGER-165, E-STK-LEDGER-346–E-STK-LEDGER-359, E-STK-LEDGER-418–E-STK-LEDGER-419). Find the earliest active count for the pair with another voucher number, strictly later in posting and creation order or at or after the instant without a creation anchor. If it carries a batch flag or batch number, search again for an unbatched reset or a count covering a current direct or bundled batch. A bundle match needs a reconciliation child in the warehouse. No match leaves the shift unbounded (E-STK-LEDGER-351–E-STK-LEDGER-352).

### Refresh availability

1. Reload saved bin data and read the latest active movement by posting instant then creation descending. Missing history yields zero quantity, rate and value. Standard Cost refresh replaces the value using today's effective cost while keeping the copied rate (E-STK-LEDGER-005–E-STK-LEDGER-007, E-STK-LEDGER-390).
2. Gather commitments separately. A sales reservation scales stock or packed quantity by the undelivered share. A material issue request reduces net requested units. Purchase and subcontracting shortfalls add converted units. Work order output contributes only positive pending units (E-STK-LEDGER-020–E-STK-LEDGER-025). Convert each positive order shortfall before summation. For whole-number stock units round each conversion in the database at ordered quantity precision, including zero places. The caller treats a null sum as zero. Planned output excludes Stopped, Completed and Closed work orders and deducts process loss unless completion uses Manufactured Qty.
3. Compute input demand from work orders after transfer or consumption and subcontracting. Deduct matching work order demand from each plan by warehouse, then spread unmatched demand across the remaining positive shares. Floor subcontract shortages per order before summing. Keep the separate explicit reservation balance available to posting controls (E-STK-LEDGER-008, E-STK-LEDGER-010–E-STK-LEDGER-013, E-STK-LEDGER-391–E-STK-LEDGER-392).
4. Recompute projection from the supplied fields and current stored values in the same database update. A targeted rebuild writes only changed values. Unless limited to the bin, a full rebuild of a pair works through a repost request dated 1900-01-01, so a closed period, protected closing or freeze can refuse it (E-STK-LEDGER-506). The all-pairs rebuild takes the union of bins and ledger pairs, commits successes outside tests and rolls back failures individually. Manual alignment to serial counts can insert a correction even for a zero difference (E-STK-LEDGER-015–E-STK-LEDGER-019, E-STK-LEDGER-026–E-STK-LEDGER-028). Forward replay writes every cached pair through the projection updater. Null rates leave stored rates unchanged. If both original keys exist, that pair is absent from the cache and no active history remains, reset its existing bin’s quantity, value and rate to zero and recompute projection. This last step creates no bin (E-STK-LEDGER-329–E-STK-LEDGER-330).

### Reprice later transactions

1. In serial mode a fresh pair request without saved work, progress file, landed cost or accounting-only mode can combine up to 500 other submitted Queued requests for different pairs in its company. A submitted Failed pair request with multiple saved rows blocks merging. Match negative, zero-rate and skip-unchanged choices. Exclude landed cost, recalculation, recreation and accounting-only candidates. Use creation through the run start and order by posting instant then creation, keeping the initiating request first. Preserve run start across resumptions (E-STK-LEDGER-115–E-STK-LEDGER-118, E-STK-LEDGER-122).
2. Recalculate eligible purchase valuations first when requested. Recreation writes the source status as cancelled and then submitted, invoking its stock writer with shortages allowed after each change. Each source determines its own movements. These steps precede the accounting-only branch. For stock replay, resolve an empty work list from request JSON then grouped voucher ledger rows, including cancelled entries. Only then read a referenced checkpoint, even when no work remains. Missing or corrupt data requires restart (E-STK-LEDGER-119–E-STK-LEDGER-126, E-STK-LEDGER-259–E-STK-LEDGER-262, E-STK-LEDGER-448).
3. For each pair seed the preceding balance and policy. Sort movements by posting timestamp, creation and insertion sequence. Introduce pending pairs when their time arrives. Load details in a window of up to 500 identities. Ignore rows that disappeared or became inactive. Follow dependent voucher details, manufacturing outputs and secondary subcontract receipts (E-STK-LEDGER-239, E-STK-LEDGER-263–E-STK-LEDGER-271, E-STK-LEDGER-277–E-STK-LEDGER-280). Each current row needs item, warehouse, date and time. Only merged pair work uses saved pending pairs, including an explicitly empty list. Negative permission defaults to unspecified and a false override still allows item or global policy. Zero-rate and landed-cost flags are independent and default off (E-STK-LEDGER-252, E-STK-LEDGER-258, E-STK-LEDGER-263–E-STK-LEDGER-264, E-STK-LEDGER-452).
4. Recalculate each movement and write only to active rows. A movement is valued from its bundle only if it names one and serial-wise valuation is not disabled for the item; a named bundle record that no longer exists leaves the running balance unchanged without an error (E-STK-LEDGER-508–E-STK-LEDGER-509). A fallback rate requested here uses history and item-level prices only, with no batch or bundle (E-STK-LEDGER-511). Update source amounts and movement rates as applicable. With unchanged-entry skipping enabled, a qualifying balance reset after the walk start can stop ordinary processing. Other rows must match stored quantity, value, rate and every queue component, with no outstanding shift. Pause until another linked rate can matter. A reopened pair needs its predecessor again (E-STK-LEDGER-272–E-STK-LEDGER-276, E-STK-LEDGER-284–E-STK-LEDGER-318). Compare quantity at float precision, value at currency precision, and rate and ordered queue components at nine places. Inline serials and serial- or batch-tracked rows with tracking valuation enabled prevent this equality shortcut (E-STK-LEDGER-274).
5. Intermediate checkpoints carry pair cursors and pending work. At the end of each pass clear both while preserving affected vouchers, coverage and run start. Mark other submitted Queued dependent pair requests Skipped for posting at or after the dependent start and creation by the run start. With a coverage end, require unchanged skipping and posting strictly before that end. The completed root pair instead requires strictly later posting. With perpetual inventory, replay accounting or queue separate requests. Refresh consumption and margins for affected projects on the full path (E-STK-LEDGER-115, E-STK-LEDGER-123–E-STK-LEDGER-127, E-STK-LEDGER-137, E-STK-LEDGER-281–E-STK-LEDGER-282, E-STK-LEDGER-399–E-STK-LEDGER-403, E-STK-LEDGER-252–E-STK-LEDGER-253).

### Correct a discrepancy through Stock Reconciliation

1. Read histories in groups of 100 pairs through the requested instant, excluding the adjustment being checked. Reconstruct holdings in order. Omit pairs without history. If both quantity and value errors are strictly below their respective tolerances, the pair needs no action. A short tracked position or negative surviving layer can make reconstruction ineligible (E-STK-LEDGER-185–E-STK-LEDGER-194, E-STK-LEDGER-205–E-STK-LEDGER-210).
2. Produce sorted serial groups at common rates, individual batch rows and pooled layers. Allocate tracked labels across pooled layers in order. Emit a zero row when only a count-out is required. Insert a comparison-origin Adjustment Entry only when there are actionable rows (E-STK-LEDGER-211–E-STK-LEDGER-217).
3. Rebuild the proposed plan during validation. Match the complete row set by batch, sorted serials, quantity rounded to six places and rate at the first supplied row's precision. The first original row carries the prior balance. Every row contributes its rounded difference (E-STK-LEDGER-218–E-STK-LEDGER-221).
4. Bring short positions to the required starting quantities at zero rate. Count out positive labelled holdings and the unlabelled remainder. Restore every nonzero desired row at its planned rate. Post each leg separately and verify each pair before proceeding. Absolute quantity error may not exceed 0.000001 and absolute value error may not exceed 0.01 times the row count plus one such increment (E-STK-LEDGER-222–E-STK-LEDGER-227).
5. Update batch quantities, post accounting and request future replay. The adjustment's own bundles skip the later serial and batch check (E-STK-LEDGER-515). Cancellation traverses active legs in reverse order, then cancels accounting and requests replay. A later adjustment limits earlier changes even across warehouses if serials or batches overlap (E-STK-LEDGER-228–E-STK-LEDGER-231, E-STK-LEDGER-236–E-STK-LEDGER-238). The batch update sums signed children of voucher bundles with positive document status, rounds the change at batch quantity precision and locks the existing quantity before saving. Cancellation reverses the sign in this updater (E-STK-LEDGER-447).

### Generate a stock closing

1. Require an end through today. Start the day after the latest other submitted company closing. For the first interval use the earliest submitted active movement date, capped at the requested end, defaulting to that end. Test for overlapping ranges using the actual endpoint predicates in E-STK-LEDGER-071. Refuse pending reposts through the end (E-STK-LEDGER-069–E-STK-LEDGER-071, E-STK-LEDGER-076–E-STK-LEDGER-079).
2. Start from the latest submitted Completed company closing strictly before the requested start. Load its balances at their saved granularity and read active activity from the following day through the new end. Without an opening read from 1900-01-01. This can include days before the header's nominal start (E-STK-LEDGER-085–E-STK-LEDGER-087).
3. Accumulate a plain pair, applicable batches, individual populated dimensions and the full populated dimension combination. Do not add the results at these different levels together. When one entry expands into several bundle children, count its named parent value once for the plain pair. Other groups prefer the child's non-null value. A zero movement with a supplied balance can reset quantity (E-STK-LEDGER-088–E-STK-LEDGER-091).
4. Round quantity at snapshot precision. Skip rows only if both quantity and value are zero. At zero units retain residual value and set the rate to zero. Only plain pairs can receive ageing data. Save at the closing end date and the current clock time (E-STK-LEDGER-082–E-STK-LEDGER-084, E-STK-LEDGER-404).
5. Under lock verify submission again, clean up if cancelled and check for changes during generation. An intervening modification through the end or a pending request makes the new result Outdated. Otherwise publish Completed. Failure is recorded and logged. The dashboard links to the generated balances (E-STK-LEDGER-080–E-STK-LEDGER-081, E-STK-LEDGER-093).

## Calculations

### Quantity and availability

Projected stock equals actual plus ordered, net requested and planned stock, less reservations for sales, production, subcontracting and production plans. Explicit `reserved_stock` is tracked separately. For example, receiving ten units and issuing four leaves six actual. A further five on order with no other commitments makes eleven projected (E-STK-LEDGER-009, E-STK-LEDGER-015–E-STK-LEDGER-017). During historical replay the reservation snapshot uses submitted entries created by the replay instant and deducts delivered, transferred and consumed units. The bin provider also requires delivered units below reserved units (E-STK-LEDGER-265, E-STK-LEDGER-013).

For production demand, a positive process loss can increase input requirements for orders completed by manufactured quantity. Scale by the ratio of target plus loss to target and round up for integral stock units. For planned output, that completion basis excludes loss from the deduction. Other completion bases subtract it (E-STK-LEDGER-391, E-STK-LEDGER-025).

**Reserved identities.** No caller of the separate serial and batch reservation validators exists at this revision. They read submitted Serial and Batch reservations with undelivered units. The batch validator exits on an empty reservation map. Otherwise it combines current direct and bundled stock, applies point-of-sale and reservation adjustments, caps positive balances by matching later availability and drops balances that round nonpositive at movement precision. It takes the last quantity per batch, defaulting a missing quantity to zero. It then subtracts outstanding reservations again and rejects only a rounded shortfall above 0.0001. Keep this distinct from the ordinary future balance checks (E-STK-LEDGER-353–E-STK-LEDGER-358, E-STK-LEDGER-462–E-STK-LEDGER-466).

### Live cost of stock

Use the item policy first. With a company, the ordinary method lookup returns its policy even when blank. Without a company it tries stock settings and finally FIFO. The independent expected-cost reader continues past a blank company method to the global method and then FIFO (E-STK-LEDGER-156, E-STK-LEDGER-196). Standard Cost takes priority over tracking in the live path. Moving Average and queue processing follow any applicable tracked or absolute-count treatment (E-STK-LEDGER-286–E-STK-LEDGER-293).

| Basis | Receipt or positive count | Withdrawal and remaining balance |
|---|---|---|
| Standard Cost | Take the latest submitted item and company cost effective by the posting day. A missing cost stops live valuation. A numeric zero qualifies. | Multiply remaining units by that cost. Replace the queue with a single balance layer. An unbundled nonadjustment reconciliation supplies absolute units when its balance is non-null. The provisional future shift treats an absent cost as zero (E-STK-LEDGER-286–E-STK-LEDGER-287, E-STK-LEDGER-347, E-STK-LEDGER-390). |
| Moving Average | For positive prior stock, divide prior units times rate plus receipt units times rate by new units. From nonpositive stock, a receipt reaching at least zero adopts its incoming rate. | With a supplied nonzero exit rate and positive resulting stock, divide the remaining value floored at zero by remaining units. Without that rate retain the prior rate. Shortage fallback and depletion follow E-STK-LEDGER-320–E-STK-LEDGER-321. Recompute the average using rounded value and rounded nonzero units (E-STK-LEDGER-292). |
| FIFO and LIFO | Merge identical rates at the tail. Offset a nonpositive tail before opening another layer. A newly positive tail takes the receipt rate. | FIFO normally consumes oldest, LIFO newest. FIFO attempts an outgoing price match for a positive rate or purchase return. LIFO searches only for a purchase return. Compare commercially rounded rates at nine places. Unfilled demand becomes a negative lot. Apply the raw queue value change to running value (E-STK-LEDGER-054–E-STK-LEDGER-059, E-STK-LEDGER-322–E-STK-LEDGER-323). |
| Tracked stock | Decide whether to value the bundle, serial or batch individually or use the pool. The presence of an individually valued batch can change provider selection. | Use signed child values and update bundle totals. Legacy serial and direct batch replay have separate paths. Individual batch rates use available value and units and can include prior closings and legacy activity. Pooled and individual queries have different boundaries (E-STK-LEDGER-151–E-STK-LEDGER-155, E-STK-LEDGER-297–E-STK-LEDGER-303, E-STK-LEDGER-319, E-STK-LEDGER-324, E-STK-LEDGER-406–E-STK-LEDGER-412, E-STK-LEDGER-420–E-STK-LEDGER-421). |

For a queue with ten units at 100 and eight at 135, total value is 2,080. The displayed balance rate comes from dividing by eighteen. The cost of the next ordinary FIFO issue of one unit is 100. Using the displayed average to issue it would destroy the remaining layer values (E-STK-LEDGER-054–E-STK-LEDGER-059, E-STK-LEDGER-157, E-STK-LEDGER-323).

**Fallback pricing.** An individually valued direct batch with a warehouse takes precedence. Divide active pair and batch value changes by signed units. Exclude the exact voucher only when its number is supplied. At a supplied posting instant admit earlier rows and ties created earlier, or all ties without a creation anchor. A zero answer wins. On a miss a supplied warehouse and bundle use an issue of the absolute bundle units at the bundle instant. Zero units use summed availability, then yield zero if still empty. Otherwise the ordinary search takes the latest eligible nonnegative ledger rate. Enabled master fallbacks try item valuation, standard rate, then a buying price in the requested currency converted to stock units, using global unit conversions when the item has none (E-STK-LEDGER-340–E-STK-LEDGER-345, E-STK-LEDGER-411, E-STK-LEDGER-467, E-STK-LEDGER-511).

**Tracked pricing.** The incoming-rate calculator reaches legacy serials only outside Standard Cost, with nonblank text, no bundle and serial pricing enabled. Positive movements use the bundle amount. For other movements zero is a known rate. Only missing or null rates need legacy recovery. For pooled batches under Moving Average, keep separate unflagged balances only when global pooling is off. Warehouse mode can overwrite even zero availability keys. Named children can receive rates and signed changes, whereas grouped data normally omits names (E-STK-LEDGER-406–E-STK-LEDGER-412, E-STK-LEDGER-420–E-STK-LEDGER-421).

**Returns and transfers.** Forward replay can replace the transaction's stored rate. A transfer into stock carries the absolute value of the matching outward leg plus applicable additional cost divided by incoming units. For manufacture or repack the chosen eligible finished output receives the nonnegative residual of consumed value plus additional and output landed costs less other output amounts. Manual basic rates can suppress redistribution. Returns can select the running average, the original receipt, matching packed components or a fallback. Rejections and internal purchases follow their own source fields (E-STK-LEDGER-289, E-STK-LEDGER-304–E-STK-LEDGER-318, E-STK-LEDGER-360–E-STK-LEDGER-365, E-STK-LEDGER-414–E-STK-LEDGER-416). Before ordinary return handling, a positive Subcontracting Receipt movement with a dependent detail uses supplied-material pricing. For linked nonstandard returns use zero for qualifying rejected returns, then matching consumed identities, then the original consumption average. Standard Cost uses the incoming-rate calculator. Return bundles and transfers can also restore prices by serial and batch (E-STK-LEDGER-468–E-STK-LEDGER-469, E-STK-LEDGER-488–E-STK-LEDGER-496).

### Source document updates during replay

- **Stock Entry** retains source basic rates when ledger replay recalculates its amounts. Round each additional charge before currency conversion, round the converted amount again and split by expense account using differences of rounded cumulative shares. Recompute valuation rates without a final rate rounding step. Production can use work order consumption, deduct secondary outputs and reserve manual finished costs before dividing the remaining amount (E-STK-LEDGER-314, E-STK-LEDGER-471–E-STK-LEDGER-477).
- **Purchases and subcontracting** use separate tax shares and a final rounding remainder. An internal receipt that is not a return takes the transit leg's outgoing rate plus landed cost per accepted stock unit; a ledger detail that matches no item row updates the supplied-material rate instead (E-STK-LEDGER-316, E-STK-LEDGER-512). Billing rejected quantities can add separately rounded stock units to the invoice denominator. Old subcontracting can add material cost. A Subcontracting Receipt supplied return writes a negative amount for a positive movement. The receipt refresh recalculates secondary allocations and saves item and document totals (E-STK-LEDGER-119, E-STK-LEDGER-316–E-STK-LEDGER-317, E-STK-LEDGER-478–E-STK-LEDGER-487).
- **Stock Reconciliation** is locked for forward refresh. An Adjustment Entry saves the rounded sum of active voucher changes on the header alone. Otherwise refresh the selected detail, or every row for a null identifier. Ordinary rows receive counted amount, current quantity, rate and amount and both differences. Value-only adjustments retain current amount and have zero quantity difference. Sum all row differences at header precision without advancing modification times (E-STK-LEDGER-318, E-STK-LEDGER-457–E-STK-LEDGER-459).
- **Asset Capitalization** stops without writes when the cost difference rounds to zero. A submitted target asset blocks a material change. Save the updated stock detail and header otherwise, adding the difference to the purchase and asset costs of a draft target (E-STK-LEDGER-470).

### Rounding and comparisons

**Rounding and residuals.** Live valuation uses ledger currency precision for balance value and float precision for quantity. If rounded units are zero, live value becomes zero. Issues clear incoming rate. The signed change is closing value less previous value. Advance the baseline and write rounded quantity, value, running rate and serialized queue. An adjustment with a zero rounded change can still need a residual write-off. A closing snapshot instead preserves a nonzero accumulated change even at zero rounded units (E-STK-LEDGER-082, E-STK-LEDGER-293–E-STK-LEDGER-294, E-STK-LEDGER-362). Use a truthy field precision, then configured currency precision including zero, then format precision. This stock value lookup has no document or currency to resolve the company currency option. An explicit rounding method overrides the system choice. Legacy and current banker rounding differ at ties. Commercial rounding rounds halves away from zero in exact decimal for very large magnitudes and otherwise nudges by one unit in the last place before rounding, a separate path near floating precision limits (E-STK-LEDGER-422–E-STK-LEDGER-425, E-STK-LEDGER-507).

**Independent comparison.** Rebuild the pool, separately valued batch amounts and held or short serials. For ordinary incremental entries round the previous carried value plus the change in raw holdings. For ordinary count resets and pooled Moving Average entries round the entire new value. Quantity and value tolerances each equal ten raised to the negative of the relevant precision. A quantity below tolerance in absolute value clears residual carrying value. Clear the pool and only batch lots below 1e-9 units in magnitude, retaining serial maps. Add a write-off explanation when the unrounded residual reaches value tolerance in magnitude. Use raw layer value per unit for a wholly pooled FIFO or LIFO balance with nonzero units, otherwise rounded carried value per unit. Keep the last rate at zero quantity. For adjustment sequences, accept the intermediate recorded figures and reconstruct the count on the last leg (E-STK-LEDGER-173–E-STK-LEDGER-208, E-STK-LEDGER-437–E-STK-LEDGER-442, E-STK-LEDGER-504).

## Ledger postings

| Event and ledger | Debit or increase | Credit or decrease | Basis and currency | Reversal or replacement |
|---|---|---|---|---|
| Voucher movement, stock | Positive signed units add stock | Negative units remove stock | Stock UOM, with signed change in company-currency carrying value. Reconciliation can reset the balance with no movement. | Cancel originals and submit the opposite movement. Reconstruct missing rates from absolute value change per unit (E-STK-LEDGER-244–E-STK-LEDGER-250, E-STK-LEDGER-293). |
| Adjustment, stock | Zero-rate priming and restored counted layers | Count-out at the applicable issue valuation | Separate legs, with tracked bundles where required. Check final units and value against the proposed rows. | Reverse the active sequence from last to first. Sum active signed changes to refresh the reconciliation difference after replay (E-STK-LEDGER-222–E-STK-LEDGER-229). |
| Perpetual inventory adjustment, general | Inventory for a gain, offset account for a loss | Offset account for a gain, inventory for a loss | Signed stock value change rounded at debit precision. The offset defaults to the difference account. A target warehouse can supply the offset inventory account. Inventory carries its account currency. | Request reversal of existing voucher accounting on cancellation (E-STK-LEDGER-230–E-STK-LEDGER-231). |
| Expenses added to stock on an adjustment, general | Expenses-added account | Expenses-added contra account | Only with Accounts Settings `book_stock_expense_gl_entries`, for stock items, per non-opening voucher detail group: the sum of value changes rounded at debit precision, skipped when zero (E-STK-LEDGER-514). | Cancelled with the voucher accounting. |
| Accounting replay, general and payment | Use the normalized voucher builder's debit roles | Use its normalized credit roles | Normalize negative and two-sided expected rows, then compare account counts and amounts at debit precision for applicable cost centers. The comparison ignores project (E-STK-LEDGER-434). | Leave equal entries and nonsubmitted sources alone. Delete both sets of voucher entries for divergent results and regenerate when expected postings exist. Empty expectations cause deletion alone (E-STK-LEDGER-399–E-STK-LEDGER-402). |

Resolve inventory accounts from the warehouse, the applicable parent or ancestor, company default, then a single eligible stock account. A prefetched map and an on-demand ancestor lookup differ in how far they search. Unresolved mappings can be omitted when building a cache and still cause a refusal when posting (E-STK-LEDGER-002–E-STK-LEDGER-004, E-STK-LEDGER-231). Repricing also recomputes project material consumption from negated eligible stock changes plus detail additional and landed costs. Material receipts are excluded (E-STK-LEDGER-403).

## Validations by document

### Stock Ledger Entry

- Require warehouse, posting date, voucher type and number, and company. Require nonzero movement except for Stock Reconciliation. Validate batch expiry except for Stock Entry, negative purchase receipt or invoice movements and positive delivery or sales invoice movements. Expiry day itself passes. Resolve the enabled fiscal year for company and posting date even if supplied. Prefer assigned over unrestricted years and then newer starts. Replace a conflicting supplied year. Warehouses must be enabled leaves and cannot belong to a different company (E-STK-LEDGER-034–E-STK-LEDGER-038, E-STK-LEDGER-159–E-STK-LEDGER-161, E-STK-LEDGER-038).
- Compare posting time with the pair's latest submitted active time for users outside a populated backdating role. Check inclusive absolute and rolling stock freezes at submission. Enforce protected stock closing, standard revaluation and later adjustment restrictions independently (E-STK-LEDGER-039, E-STK-LEDGER-052–E-STK-LEDGER-053, E-STK-LEDGER-236–E-STK-LEDGER-243).
- Check selected dimensions together, including company. Round the through-time balance plus the issue, then roll later groups in timestamp and earliest-creation order. Deferred checks start from the already posted total. Compare serial dimension values to each serial's latest eligible inward record. Reject duplicate inline serials or a count different from a supplied nonzero absolute quantity (E-STK-LEDGER-040–E-STK-LEDGER-045, E-STK-LEDGER-158, E-STK-LEDGER-247).
- Unless a documented bypass applies, require a stock item without variants and exactly the appropriate presence of a tracking bundle. Validate its link, quantity and submission state. Landed cost skips bundle processing but still goes through tracking validation. Cancellation has specific exceptions for consolidated or POS sales and asset repair links (E-STK-LEDGER-047–E-STK-LEDGER-049, E-STK-LEDGER-396–E-STK-LEDGER-397). For a positive automatic bundle or absent serials skip serial status writes. For a positive reconciliation use the latest eligible active history per serial. An unprotected cancellation clears applicable source links and marks voucher bundles and children cancelled (E-STK-LEDGER-426–E-STK-LEDGER-430).
- Check movement availability after protected reservations. A failed current movement can advance running quantity while accumulating failures by warehouse. Later validation examines the first raw negative warehouse balance and a separate direct-batch running total. Explicit caller permission, global permission and item permission have different reservation consequences. For the separate identity validators, reserved serials require release and a rounded batch shortfall passes through 0.0001 inclusive; these two validators have no caller (E-STK-LEDGER-288, E-STK-LEDGER-302, E-STK-LEDGER-327–E-STK-LEDGER-328, E-STK-LEDGER-353–E-STK-LEDGER-359).

### Repost Item Valuation

Require a date and default only a null time to now. Clear accounting-only mode outside Transaction and reject accounting-only GL Entry before the write and company checks. Outside accounting-only mode, purchase and sales invoice requests require stock updates. Recalculation requires a Transaction request for Purchase Receipt or a stock-updating Purchase Invoice. After the period checks prepare status, clear pair fields on Transaction and force negative stock permission on. Apply the account freeze and then the stock freeze, which also covers accounting-only requests (E-STK-LEDGER-503), before disabling recreation outside Transaction and rejecting tracked recreation, including active submitted bundles (E-STK-LEDGER-095–E-STK-LEDGER-108, E-STK-LEDGER-503).

Check the latest submitted period end, applicable closed accounting periods and protected stock closing. For perpetual inventory stock replay, also search the affected pairs for later closed vouchers, respecting exempt roles and the source-number exclusion. A permitted account-freeze exception produces a warning. The stock freeze still applies (E-STK-LEDGER-101–E-STK-LEDGER-105, E-STK-LEDGER-398). Recheck eligibility for cancellation and restart against the relevant stored state (E-STK-LEDGER-111–E-STK-LEDGER-113).

### Stock Closing Entry and Stock Closing Balance

The header requires company and end. Reject future ends, ends at or before the prior submitted end, conflicting ranges and generation on unsubmitted records. A later submitted header prevents earlier cancellation and regeneration. A submitted Period Closing Voucher ending on or after the stock close locks those operations. Pending requests block both queueing and the worker's second check. The balance document carries the generated result and has no direct editing grant (E-STK-LEDGER-069–E-STK-LEDGER-081, E-STK-LEDGER-381–E-STK-LEDGER-384).

### Bin and Stock Reposting Settings

The pair must be unique. If another writer wins creation, undo only the attempted insertion before reading the winning record. Recalculation reloads the saved record to discard untrusted form edits. Settings disable parallel mode outside item-based processing, supply a missing worker count and widen enabled windows shorter than ten hours, including equal endpoints (E-STK-LEDGER-005, E-STK-LEDGER-014–E-STK-LEDGER-015, E-STK-LEDGER-029–E-STK-LEDGER-030, E-STK-LEDGER-147).

### Stock Reconciliation adjustments

Require comparison origin, a valid account and time, an actionable plan for every submitted pair and exact reconstructed row contents. Validate reserved stock on submission and before reversal. Perpetual inventory requires a difference account outside the Stock type. For opening conditions reject Profit and Loss accounts. Require a cost center when generating the accounting entries. Exceeding either post-count tolerance stops the adjustment (E-STK-LEDGER-218–E-STK-LEDGER-231). For net unit changes exceeding 1e-9 in magnitude, check submitted outstanding reservations outside Closed and Delivered. Item and warehouse filters apply independently. Even a returned group with zero net reserved units blocks the action (E-STK-LEDGER-446).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Stock Settings `stock_frozen_upto`, `stock_frozen_upto_days`, `stock_auth_role` | Freeze through an absolute date or from a nonzero age inclusive. Holders of the authorization role are exempt. Pending work can prevent a freeze. | E-STK-LEDGER-052–E-STK-LEDGER-053, E-STK-LEDGER-166, E-STK-LEDGER-503 |
| Accounts Settings `book_stock_expense_gl_entries` | Add the expenses-added-to-stock pair of entries to adjustment accounting. | E-STK-LEDGER-514 |
| Item `has_serial_no` with `use_serial_no_wise_valuation` off | The entry is not valued from its bundle. | E-STK-LEDGER-509 |
| Stock Settings `role_allowed_to_create_edit_back_dated_transactions` | A populated user list restricts earlier postings for the pair. | E-STK-LEDGER-039 |
| Stock Settings and Item `allow_negative_stock` | Either can allow shortages. The future reservation exemption depends on the precise path. | E-STK-LEDGER-018, E-STK-LEDGER-264, E-STK-LEDGER-353–E-STK-LEDGER-359 |
| Inventory Dimension `validate_negative_stock` | Include populated enabled fields in the compound dimension check. | E-STK-LEDGER-040–E-STK-LEDGER-043 |
| Item, Company and Stock Settings `valuation_method` | Choose the applicable cost model. An item can override its company during dependency replay. | E-STK-LEDGER-156, E-STK-LEDGER-196, E-STK-LEDGER-264 |
| Item `use_serial_no_wise_valuation`, Batch `use_batchwise_valuation`, Stock Settings `do_not_use_batchwise_valuation` | Select individual valuation or pooled stock. Check the method and batch override in each provider. | E-STK-LEDGER-151–E-STK-LEDGER-153, E-STK-LEDGER-197, E-STK-LEDGER-224, E-STK-LEDGER-408–E-STK-LEDGER-412, E-STK-LEDGER-420–E-STK-LEDGER-421 |
| Item `create_new_batch` and Stock Settings `auto_create_serial_and_batch_bundle_for_outward` | Enable the corresponding automatic tracking paths. | E-STK-LEDGER-396 |
| Stock Settings `do_not_update_serial_batch_on_creation_of_auto_bundle` | Suppress copying automatically created serial or single-batch identities into inline fields. | E-STK-LEDGER-428 |
| Stock Settings `stock_uom` and UOM `must_be_whole_number` | Select the default unit and govern per-line rounding or upward scaling for whole units. | E-STK-LEDGER-022–E-STK-LEDGER-024, E-STK-LEDGER-171, E-STK-LEDGER-391 |
| Selling Settings `dont_reserve_sales_order_qty_on_sales_return`, `set_zero_rate_for_expired_batch` | Deduct returned units from sales demand or allow the expired batch return price override. | E-STK-LEDGER-020, E-STK-LEDGER-415 |
| Buying Settings `set_landed_cost_based_on_purchase_invoice_rate`, `set_valuation_rate_for_rejected_materials` | Trigger purchase receipt repricing or allow a rejected purchase receipt quantity to carry value. | E-STK-LEDGER-305, E-STK-LEDGER-312 |
| Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` | With rejected valuation enabled, include rejected stock units on eligible stock-updating purchase invoices outside internal transfers. | E-STK-LEDGER-486, E-STK-LEDGER-494 |
| Manufacturing Settings `material_consumption`, `get_rm_cost_from_consumption_entry` | Use eligible submitted consumption entries to reprice work order production. | E-STK-LEDGER-475–E-STK-LEDGER-477 |
| Company `default_inventory_account`, `stock_adjustment_account`, `cost_center` | Supply missing warehouse and adjustment accounting defaults. | E-STK-LEDGER-004, E-STK-LEDGER-216, E-STK-LEDGER-230–E-STK-LEDGER-231 |
| Company perpetual inventory, `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Control accounting replay, downstream period checks and freeze exceptions. | E-STK-LEDGER-103–E-STK-LEDGER-105, E-STK-LEDGER-126, E-STK-LEDGER-344 |
| Stock Reposting Settings `item_based_reposting`, `enable_parallel_reposting`, `no_of_parallel_reposting` | Item scope starts enabled. Parallel mode requires it and defaults a falsy worker count to four when enabled. Parallel work disables merging. | E-STK-LEDGER-029, E-STK-LEDGER-116, E-STK-LEDGER-129–E-STK-LEDGER-132, E-STK-LEDGER-389 |
| Stock Reposting Settings `limit_reposting_timeslot`, `start_time`, `end_time`, `limits_dont_apply_on` | Limits default off. The exempt day and disabled limits permit any time. Active windows include both endpoints, wrap overnight and admit all times at equal endpoints. | E-STK-LEDGER-030, E-STK-LEDGER-135–E-STK-LEDGER-136, E-STK-LEDGER-388 |
| Stock Reposting Settings `enable_separate_reposting_for_gl` | Permit accounting children for eligible stock replay by pair. | E-STK-LEDGER-126, E-STK-LEDGER-137 |
| Stock Reposting Settings `repost_incorrect_valuation_entries`, `notify_reposting_error_to_role` | Enable the weekly audit and choose failure recipients. Blank role falls back to Stock Manager. | E-STK-LEDGER-060, E-STK-LEDGER-124, E-STK-LEDGER-128 |
| Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` | Select inward history for legacy serial cost during replay. | E-STK-LEDGER-406–E-STK-LEDGER-407 |
| Request `skip_unchanged_entries`, `allow_zero_rate` | Permit settlement at a safe boundary or pass zero-rate permission to fallback valuation. | E-STK-LEDGER-125, E-STK-LEDGER-253, E-STK-LEDGER-268–E-STK-LEDGER-276, E-STK-LEDGER-325 |
| System Settings `float_precision`, `currency_precision`, `rounding_method`, `use_number_format_from_currency` | Select precision and rounding. Some live checks default to two decimal places while the audit and comparison default to three for quantities. | E-STK-LEDGER-041, E-STK-LEDGER-061, E-STK-LEDGER-425, E-STK-LEDGER-194, E-STK-LEDGER-263, E-STK-LEDGER-422–E-STK-LEDGER-425 |
| Site `bin_lock_wait_timeout` | Set the statement-level MariaDB wait for ordered bin locking. Falsy values select 600. | E-STK-LEDGER-148 |

## Scheduled and background work

The extracted application hooks point into this package through three scheduler entries, and the application also registers Repost Item Valuation for framework log cleanup with a retention of 60 days. No separate document-event or override entry points into the package. Document controller methods, client calls and jobs spawned by those methods supply the other triggers.

| Trigger and target | Work | Rules |
|---|---|---|
| Weekly, `audit_stock_ledger_entries` | When enabled, enqueue a deduplicated long job per company with a 3,600-second timeout. Scan active pairs from the current fiscal year start. Skip missing fiscal years and pending stock repairs. Submit a request at the first inconsistent entry unless a scheduler request already covers that instant. Roll back a failed validation to its savepoint and log it. | E-STK-LEDGER-060–E-STK-LEDGER-065 |
| Cron `0/15 * * * *`, `run_parallel_reposting` | Every fifteen minutes in parallel mode during permitted times, inspect up to 100 times the worker count. Run nonpair and accounting-only requests inline. Avoid concurrently dispatching the same item even at different warehouses. Continue from the worker finalizer with deduplicated long jobs and 1,800-second timeouts. | E-STK-LEDGER-129–E-STK-LEDGER-131 |
| Hourly maintenance, `repost_entries` | In serial mode during permitted times, walk all eligible requests by combined posting time, creation then status. Reload each and check its status and any accounting prerequisite again. | E-STK-LEDGER-132–E-STK-LEDGER-135 |
| Framework log cleanup of Repost Item Valuation | Delete old Completed and Skipped requests, their files and linked records directly, without running deletion hooks. | E-STK-LEDGER-094 |
| Closing submission or manual generation | Start a long job after commit with a 1,500-second timeout. A second pending check and a final locked publication check protect against intervening changes. | E-STK-LEDGER-078–E-STK-LEDGER-081 |
| Stock replay with separate accounting | Submit missing accounting-only requests by voucher identity and parent reference. Log creation failures together. Children wait for a Completed or Skipped parent. | E-STK-LEDGER-126, E-STK-LEDGER-133, E-STK-LEDGER-137 |

Timeouts, deadlocks and qualifying error text leave work In Progress for resumption. A job timeout is rethrown after recording retry state. Other errors leave Failed and may notify the configured role if a default outgoing account is enabled. The worker rolls back before persisting failure details, commits in its finalizer outside tests and propagates exceptions directly in tests (E-STK-LEDGER-122–E-STK-LEDGER-124, E-STK-LEDGER-128). A completed run alone permits post-run deduplication (E-STK-LEDGER-133). The accounting-only completion check skips a submitted Queued accounting-only transaction for the same voucher only if its reference is populated and points to a Completed request. The execution prerequisite also accepts a Skipped reference (E-STK-LEDGER-115, E-STK-LEDGER-133).

## Callable methods

These are the exposed methods. Document calls act on the named record unless the operation explicitly dispatches site-wide work. The full module paths appear in the rule triggers.

| Method | Purpose and access | Rules |
|---|---|---|
| `Bin.recalculate_values` | POST. Require repost write permission, reload and recompute the saved pair. | E-STK-LEDGER-005–E-STK-LEDGER-008, E-STK-LEDGER-366 |
| `StockRepostingSettings.convert_to_item_wh_reposting` | POST with settings write access. Convert pending transaction requests to earliest-day pair requests, mark originals Skipped and enable item scope. | E-STK-LEDGER-031–E-STK-LEDGER-032, E-STK-LEDGER-375 |
| `StockClosingEntry.enqueue_job` | POST with write access. Require submission and no pending repost through the closing end. | E-STK-LEDGER-076–E-STK-LEDGER-078, E-STK-LEDGER-373 |
| `StockClosingEntry.regenerate_closing_balance` | POST with write access. Check locks and later closes, delete old balances and queue generation again. | E-STK-LEDGER-073–E-STK-LEDGER-079, E-STK-LEDGER-373 |
| `RepostItemValuation.set_company` | Require write access and derive the company from the voucher or warehouse. | E-STK-LEDGER-107, E-STK-LEDGER-368 |
| `RepostItemValuation.restart_reposting` | POST. Reload, verify write access and restart only a submitted failure. | E-STK-LEDGER-112, E-STK-LEDGER-370 |
| `bulk_restart_reposting` | POST. Authorize before reading names and restart selected failures. | E-STK-LEDGER-113, E-STK-LEDGER-372 |
| `execute_repost_item_valuation` | POST with write permission. Request the site's configured dispatcher within the permitted window. A true result can occur even if the scheduled job is missing. | E-STK-LEDGER-135–E-STK-LEDGER-136, E-STK-LEDGER-370 |
| `fix_uncancelled_entries` | Called from the Stock Ledger Entries of Cancelled Vouchers report, limited to Stock Manager and System Manager with user permissions checked. For vouchers already cancelled, mark their still-active ledger rows cancelled, cancel their bundles and queue reposting. | E-STK-LEDGER-505 |
| `get_stock_balance` | Require Item read and item and warehouse permissions. Return historical units with optional rate and, only with rate requested, serials. Validate dimension names. | E-STK-LEDGER-141–E-STK-LEDGER-143 |
| `get_latest_stock_qty` | Require Item read and permission for a supplied warehouse. Sum live bin quantities across all warehouses, a leaf or a group subtree. A missing sum can be null. | E-STK-LEDGER-144 |
| `get_incoming_rate` | Require Item select and check the unscoped warehouse list. Test supplied and warehouse companies independently against applicable Company grants for Item. Missing companies and empty restrictions pass. Error reporting and fallback pricing both default on. | E-STK-LEDGER-140, E-STK-LEDGER-149–E-STK-LEDGER-157, E-STK-LEDGER-436 |
| `scan_barcode` | Check Item select before consulting the 120-second cache and on resolved items. Try barcode, serial, batch and enabled warehouse in order. Reject batch scans for serialized items. Refresh tracking flags and contextual warehouse even on a cache hit. | E-STK-LEDGER-167–E-STK-LEDGER-169, E-STK-LEDGER-405 |

## India-specific behaviour

The package has no identified India-specific branch. Purchase valuation calls a regional hook whose default does nothing (E-STK-LEDGER-484). Its warehouse, fiscal period, currency precision and stock restrictions are driven by document data and settings (E-STK-LEDGER-034–E-STK-LEDGER-053, E-STK-LEDGER-425).

## Reports

The package defines no standalone report. It supplies these inputs and transformations to other reports.

- **Current and historical value.** The live total sums enabled items' bin values with optional item and warehouse subtree filters. The historical total sums active changes through an inclusive date, optionally by item, company and expanded warehouse selection. The quantity helper groups by requested warehouse and item. A further bin value total and a map of bin stock values have no caller (E-STK-LEDGER-138, E-STK-LEDGER-513). Missing aggregates are handled differently by the individual APIs (E-STK-LEDGER-138–E-STK-LEDGER-146).
- **Consistency checks.** Start from the last active position before the interval. Add signed quantities and changes in timestamp and creation order, overriding quantity from the count detail or recorded balance for Stock Reconciliation without batch, bundle or adjustment marker. Compare recorded quantity, value and implied rate to these expectations. Outside Moving Average, unless bundled, serialized inline or carrying an individually valued batch, also compare lot sums and the difference of consecutive rounded queue values. Return the first failure. Both quantity gaps and all three monetary gaps must round to zero. The rate error multiplied by units must be strictly smaller in magnitude than one currency precision increment (E-STK-LEDGER-061–E-STK-LEDGER-065).
- **Expected valuation and correction.** For each requested pair show reconstructed quantity, change, value, rate and the pricing basis. A point-in-time comparison can exclude its own voucher. Use the latest actual quantity and value against expected totals to propose adjustment rows or explain exclusion (E-STK-LEDGER-185–E-STK-LEDGER-215).
- **Adjustment presentation.** Combine only adjacent recognized reset legs sharing voucher and grouping fields. Sum signed movement and value change and retain the last closing position. Lot-aware output nets children by serial or batch, emits departing then arriving serials, ordered batches and any material unlabelled residual. This avoids reporting an unchanged lot as newly received (E-STK-LEDGER-232–E-STK-LEDGER-235).
- **Opening balances and units.** Without a predecessor return an empty list. Otherwise return complete dictionary rows for that closing. Only lists and tuples request membership for ordinary filters. Only the unset tuple filters dimension keys, accepting null or blank. Batch mode defaults off and adds non-null batch and null or blank dimension key checks. Plain nonserial ageing can reuse a valid saved queue. For an alternate unit, multiply rates by the factor and divide quantities by it. A missing or zero factor yields an empty figure. Pending reposts can produce an accuracy warning (E-STK-LEDGER-092, E-STK-LEDGER-162–E-STK-LEDGER-165, E-STK-LEDGER-404).

## Porting notes

- Retain separate document submission, processing state and movement cancellation indicators. Closing input deliberately includes active rows without a submission filter. Some history queries exclude a voucher number across types, while others match type and number. Preserve those differences (E-STK-LEDGER-085, E-STK-LEDGER-104, E-STK-LEDGER-333, E-STK-LEDGER-343).
- Use the stored posting instant where specified. Creation order resolves many same-time ties. Combining a posting date and time does not supply a missing value (E-STK-LEDGER-170). Earlier posting dates still qualify when created later. The closing reader orders by posting timestamp alone. The replay heap adds insertion order as a final tie-breaker. Cancellation can process all active siblings at an instant (E-STK-LEDGER-086, E-STK-LEDGER-239, E-STK-LEDGER-331–E-STK-LEDGER-340).
- Preserve database uniqueness, savepoint recovery, ordered row locks and atomic projection updates. Replacing a whole cached bin after a concurrent movement risks losing the movement. Invalidate the document cache after direct column updates. Narrow locking reads to the indexed pair and time range, including the MariaDB index hints where appropriate (E-STK-LEDGER-014–E-STK-LEDGER-015, E-STK-LEDGER-051, E-STK-LEDGER-121, E-STK-LEDGER-147–E-STK-LEDGER-148, E-STK-LEDGER-331, E-STK-LEDGER-351, E-STK-LEDGER-417).
- The company lock coordinates postings and publication. Invalidation skips locked closing rows. A completed snapshot must still survive the worker's final checks. The active-only ledger update avoids reviving an entry cancelled during replay (E-STK-LEDGER-067, E-STK-LEDGER-081, E-STK-LEDGER-241, E-STK-LEDGER-295).
- Treat a progress record and its attachment as a recovery unit. Rotate compressed private files without overwriting the currently referenced one. Preserve the original start and voucher order. Missing or corrupt data requires a restart. A commit releases locks, so discard prefetched details before reuse. The replay checkpoints when an active entry falls on a multiple of 2,000 attempts, and accounting advances in groups of 100 (E-STK-LEDGER-254–E-STK-LEDGER-262, E-STK-LEDGER-270, E-STK-LEDGER-282, E-STK-LEDGER-400).
- Cache policy, tracking and future-entry lookups only at their specified scope. A locking future check bypasses the cache. The scan cache is keyed by text for 120 seconds, so recheck item access and contextual warehouse selection on hits. A full rebuild can temporarily change a global negative-stock setting and commit pair by pair, which other requests may observe (E-STK-LEDGER-018, E-STK-LEDGER-156, E-STK-LEDGER-167–E-STK-LEDGER-169, E-STK-LEDGER-405, E-STK-LEDGER-417).
- Several updates are direct writes with no document events, and stock shortages collected during a replay are raised only at its end, relying on the transaction to roll writes back (E-STK-LEDGER-328, E-STK-LEDGER-505).
- Unused code at this revision includes the reservation validators, several rate helpers, a direct bin writer and fixed-time correction helpers; check before porting (E-STK-LEDGER-283, E-STK-LEDGER-303, E-STK-LEDGER-319, E-STK-LEDGER-326, E-STK-LEDGER-510, E-STK-LEDGER-513).
- A serial and batch gathering helper returns both legacy and bundle identities as two sorted lists (E-STK-LEDGER-516).
- Keep legacy inline tracking and modern bundles readable together. Avoid double counting parent changes after expanding children. Preserve null versus numeric zero in rate and value selection. Treat the manual serial correction writer and temporary source-status changes for recreation as privileged operations (E-STK-LEDGER-027–E-STK-LEDGER-028, E-STK-LEDGER-089–E-STK-LEDGER-091, E-STK-LEDGER-120, E-STK-LEDGER-154, E-STK-LEDGER-214–E-STK-LEDGER-215, E-STK-LEDGER-407–E-STK-LEDGER-412).

## Open questions

1. Which detailed account roles, conversion rates and row-merging rules does each source voucher's accounting builder apply? The stock offsets, comparison and replacement boundary are established in E-STK-LEDGER-126, E-STK-LEDGER-231 and E-STK-LEDGER-399–E-STK-LEDGER-402.
2. Which available serials or batches will the independent bundle creator select when a voucher provides no identities? The stock-side creation conditions, serial status updates and source links are covered by E-STK-LEDGER-396–E-STK-LEDGER-397 and E-STK-LEDGER-426–E-STK-LEDGER-430.
3. How does the external ageing processor transfer individual receipt dates between warehouse slots? E-STK-LEDGER-082 and E-STK-LEDGER-404 cover opening selection, reuse and snapshot serialization.
4. Which external source supplies a missing exchange rate for a particular posting date? E-STK-LEDGER-471 follows the account lookup, fallback and rounding through to company-currency cost.
5. With the global option that disables batch-wise valuation on, batch pricing is skipped even for FIFO and LIFO batches not marked for it (E-STK-LEDGER-152). Is that intended for methods other than Moving Average?
6. Merged requests start the direct accounting dependency query at the parent's posting date although a member can be dated earlier; whether the replayed transaction list always covers the gap was not established (E-STK-LEDGER-117, E-STK-LEDGER-127).
7. The supplied-material component lookup for purchase and subcontracting vouchers filters on columns the child types appear not to declare (E-STK-LEDGER-312).
8. What the framework returns for the total of a bundle that is not supplied on the positive-quantity tracked pricing paths was not established (E-STK-LEDGER-406–E-STK-LEDGER-408).
