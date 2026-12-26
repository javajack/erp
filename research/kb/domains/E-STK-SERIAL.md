# Serial numbers, batches and serial-batch bundles

## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. Rule numbers below belong to E-STK-SERIAL. The evidence is source and test inspection only.

An item can track individual units by serial number, quantities by batch, or both together. A voucher row delegates the assignment of those identifiers to a bundle. The stock ledger records movement. Serial and batch masters retain selected consequences of those movements. A picking decision also has to account for commitments that have yet to move stock. Those distinctions explain why a batch master, a historical stock inquiry and an order picker can give three different quantities.

For example, the test `TestBatch.test_backdated_delivery_takes_only_what_is_left_in_a_batch_after_its_posting_date` starts with five units, then issues four. A stock-level inquiry between the two movements sees five. A delivery entered for that intervening date can pick only one from this batch, even if the batch has expired by the time the operator enters the delivery. The expiry comparison uses the earlier posting day. The picker checks how much stock later movements leave. See E-STK-SERIAL-253, E-STK-SERIAL-256 and E-STK-SERIAL-258.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Batch | A lot of a single item, potentially distributed across warehouses | `batch_id`, `manufacturing_date`, `expiry_date`, `batch_qty`, `stock_uom`, production quantities | Item, supplier, parent lot and dynamic source reference | Nonsubmittable. `disabled` is explicit. Expiry and emptiness are derived. The valuation flag is set once. E-STK-SERIAL-001–002, E-STK-SERIAL-017–020 |
| Serial No | The current master for one identified unit | `serial_no`, `item_code`, company, warehouse, customer, status, purchase rate and coverage dates | Optional Batch, asset, employee, work order and originating voucher | Nonsubmittable. Stock status and maintenance status are independent. E-STK-SERIAL-003–004, E-STK-SERIAL-031–035 |
| Serial and Batch Bundle | An allocation for one item and transaction direction | Company, warehouse, tracking flags, `posting_datetime`, signed totals and average rate | Voucher type, number and detail, optional return and amendment links, child entries | Submittable. Draft, submitted and cancelled have document statuses zero, one and two. Cancellation marker, packing and rejection are separate. E-STK-SERIAL-005–006, E-STK-SERIAL-124 |
| Serial and Batch Entry | One serial assignment or one quantity of a batch | Serial, batch, signed quantity, rates, value change, serialized valuation queue and delivered quantity | Bundle or reservation parent, copied voucher data and optional finished-good identifiers | Child table without independent role grants. Has its own document status, cancellation and outward markers. E-STK-SERIAL-007–010, E-STK-SERIAL-198 |

The parent and detail references play different roles. A packed component may refer to the packed row itself or its parent voucher detail. A rejected allocation can coexist with an accepted one. The stock controller passes `qty`, `current_qty` and `rejected_qty` for ordinary, current and rejected links respectively. Then the bundle resolves the actual stock-unit field. See E-STK-SERIAL-072, E-STK-SERIAL-143–147, E-STK-SERIAL-160, E-STK-SERIAL-170 and E-STK-SERIAL-318.

## Lifecycle and states

**Identity.** Batch accepts a supplied name. Otherwise Item must permit creation. Prioritize its series over the stock series and use an uppercase seven-character hash when neither applies. Retry collisions. Deletion can release the most recent global number. A Serial No normally uses the serial itself. Bundle naming can use a series or a twenty-character generated identifier. A framework amendment suffix can take precedence. Reset the new amendment's rejection, cancellation and detail fields during validation. See E-STK-SERIAL-011–014, E-STK-SERIAL-123, E-STK-SERIAL-129 and E-STK-SERIAL-319–323.

**Draft.** An allocation may be prepared without a voucher number. A different draft cannot take it over. The selector may replace draft children, but refuses to replace submitted rows. On refresh the form can force serialized rows to unit magnitude. The server preserves fractions below one in its quantity normalization. See E-STK-SERIAL-149, E-STK-SERIAL-162, E-STK-SERIAL-190, E-STK-SERIAL-230 and E-STK-SERIAL-280.

**Submission.** A bundle moves with its voucher. The browser blocks direct submission. The server separately checks the voucher, detail and posting relationship. Internal paths can authorize submission while posting is underway. The voucher-number requirement survives that bypass. Before submission, validate returns and populate children and source references. On submission, check child statuses and inventory. Maintenance stops early during ordinary validation. Its exemption does not remove the separate submission requirements. See E-STK-SERIAL-124–127, E-STK-SERIAL-163, E-STK-SERIAL-195–201 and E-STK-SERIAL-278.

**Unit state.** A receipt into a warehouse normally makes the serial Active. Negative purchase movements leave it Inactive. Other issues usually set Delivered. Manufacture, Material Issue, Repack and Material Consumption for Manufacture set Consumed. Disassemble and Material Receipt issues set Inactive. Cancellation can instead mark a unit Inactive based on purpose, reconciliation or a matching original reference. Positive reconciliation uses the latest live ledger row for each serial. Expired is selectable in the schema, but the status calculation in this package has no rule assigning it. See E-STK-SERIAL-058–059 and E-STK-SERIAL-077–081.

**Cancellation and deletion.** Reverse the movement signs. Outside shared POS and repair cases, delink voucher rows, mark the voucher's bundles and entries cancelled and recheck later activity. Before cancelling the bundle clear links from its stock ledgers. Protect submitted voucher details and clear matching original sources on positive bundles. Serial source removal additionally checks the date. Deleting an eligible bundle detaches draft voucher references and Batch sources. Deleting a serial checks direct noncancelled ledger text for exact use. See E-STK-SERIAL-035, E-STK-SERIAL-074–077, E-STK-SERIAL-191–194, E-STK-SERIAL-200–209 and E-STK-SERIAL-303.

## Main flows

### Receive stock

1. Resolve company and tracking policy. For a batch use the source posting day when available, otherwise today, unless manufacture was supplied. Compare existing dates before calculating a missing expiry on save. See E-STK-SERIAL-015–019.
2. Resolve creation inputs and direction. Directly supplied identifiers can bypass automatic generation. A rejected receipt can share the accepted batch. When only one batch is supplied for joint tracking, generate serials for that batch if needed. See E-STK-SERIAL-101–106 and E-STK-SERIAL-111–118.
3. Distinguish automatically generated Active masters from Inactive import masters. Import can create masters before the allocation itself is finally saved. Preserve this ordering when modeling failures and transaction rollback. See E-STK-SERIAL-112, E-STK-SERIAL-116–118 and E-STK-SERIAL-210–219 and E-STK-SERIAL-325.
4. Validate identity, ownership and quantities, then apply incoming prices and synchronize header and child information. A ledger-created inward allocation can skip the serial duplicate pass outside tests. See E-STK-SERIAL-124–135 and E-STK-SERIAL-155–162.
5. Attach the bundle to the ledger and voucher. Post stock and update master quantities. Positive joint receipts assign the batch to the serial masters. See E-STK-SERIAL-060–081, E-STK-SERIAL-120–121 and E-STK-SERIAL-300.

### Pick and issue stock

1. Resolve permissions on the item, parent allocation, identifier masters and warehouses for the actual endpoint used. With constrained warehouses, allocate from visible results. Restricting visibility after consuming the demand can produce false shortages. See E-STK-SERIAL-021, E-STK-SERIAL-221–226 and E-STK-SERIAL-232–234.
2. For serials, resolve reservations held for the voucher, exclude other claims and net unconsolidated POS sales against returns. Retain original selections in the dialog until its filters change. See E-STK-SERIAL-236–250 and E-STK-SERIAL-284–291.
3. At a historical cutoff, query live ledger rows with creation breaking posting ties. Count each identified unit once per movement sign. Intersect ordered master pages with positive historical balances. A unit that left before it came back can have a zero net count. See E-STK-SERIAL-239, E-STK-SERIAL-243–244 and E-STK-SERIAL-266–267.
4. For batches, merge bundled and direct balances, then POS, reservation, pick list and existing allocations. Hold adjustments cannot add absent batches. Apply expiry ordering and the later-stock cap, then fill demand across available batches. See E-STK-SERIAL-251–263.
5. Validate direction, demand and serial availability. Check eligible batches against both current and later stock. Compute signed values and update serial location, customer, warranty and status. See E-STK-SERIAL-066–068, E-STK-SERIAL-078–081, E-STK-SERIAL-108, E-STK-SERIAL-131 and E-STK-SERIAL-203–208.

### Transfer, split and produce

1. On a paired transfer identify the source issue by voucher and detail. Copy its allocations to the destination and align signs. A positive sales transit movement can reuse the newest live outbound package. See E-STK-SERIAL-062–064.
2. Carry forward rates by serial and batch pair. Allocate qualifying charges per stock unit and handle transit rejects separately. See E-STK-SERIAL-156, E-STK-SERIAL-172–175 and E-STK-SERIAL-306.
3. A split creates a child batch and submits a Repack with equal outgoing and incoming units in one warehouse. When serialized, keep the picked identifiers. The split test moves two of four units, then splits one of the moved units again and still finds four active serials. See E-STK-SERIAL-023–025, E-STK-SERIAL-081, E-STK-SERIAL-307 and E-STK-SERIAL-326–328.
4. Before final ledger pricing, the ordinary split takes the source transfer units times the basic rate rounded at amount precision. Divide this cost by the automatically priced finished units. Round the extended destination amount, retaining the unrounded unit rate. If the voucher is cancelled, the Stock Entry cleanup marks the linked allocation and entries cancelled and removes the links. The cleanup leaves the lot master in place. See E-STK-SERIAL-326–328.
5. For work orders subtract completed quantities from planned quantities, including direct historical batches. For manufacture and repack outputs the eligible finished good with the largest amount absorbs the residual after other outputs. See E-STK-SERIAL-100 and E-STK-SERIAL-307.

### Return, amend or backdate

1. Resolve the original row, accounting for accepted and rejected warehouses, packed components and supplied material. If no bundled detail is found, recover the original direct ledger rate. See E-STK-SERIAL-136–148 and E-STK-SERIAL-224. For POS Invoice valuation the unmapped field resolves to the current detail's own name. The selector instead uses `pos_invoice_item`. See E-STK-SERIAL-324.
2. Resize a new draft return to the requested stock units. Check original membership and remaining sales batch allowance. The sales allowance deducts other submitted returns and excludes the current detail. See E-STK-SERIAL-161, E-STK-SERIAL-169–171 and E-STK-SERIAL-186–189.
3. Reuse the original price unless a current batchwise average overrides it. Reposting distinguishes missing from zero. Reverse consumption of non-batchwise queue layers in the applicable rate order. See E-STK-SERIAL-137–142.
4. Check strictly later identifier use independently of running batch balance. Reconciliation skips certain unchanged identifiers. Replay movement balances from the posting boundary, including that boundary, and check intermediate shortages even when final stock is positive. See E-STK-SERIAL-164–168 and E-STK-SERIAL-203–208.

## Calculations

| Quantity | How to reproduce it | Rules |
|---|---|---|
| Bundle units and amount | Start at zero. Use positive receipt magnitudes and negative issue magnitudes. Cap serialized quantities above unit magnitude. Sum signed quantity times incoming rate. Divide amount by signed quantity for the average, retaining zero with no net units. | E-STK-SERIAL-149, E-STK-SERIAL-176–178 |
| Voucher demand | Prefer the correct stock, consumed or transfer field. Convert rejected units with the conversion factor or one. The row comparison allows an absolute gap through 0.01 after field rounding. The dialog confirms discrepancies at six places. Ledger submission instead compares signed totals at bundle precision. | E-STK-SERIAL-067, E-STK-SERIAL-170–171, E-STK-SERIAL-297 |
| Serial cost | Take the most recent eligible inward rate for that unit in this warehouse. Preserve a known zero. Resolve missing history from compatible master or legacy ledger data. The serial valuation accumulator and signed child amount are separate calculations. | E-STK-SERIAL-044–046, E-STK-SERIAL-085–089, E-STK-SERIAL-152 |
| Lot cost | Seed eligible closed periods, sum value and units and divide unless quantity is zero. Use the last nonzero-quantity row rate for depleted lots. Mixed historical pools have separate positive-balance safeguards. | E-STK-SERIAL-043–057, E-STK-SERIAL-090–099 |
| Layer cost | For FIFO or LIFO issues take the absolute difference in queue value divided by quantity magnitude. Purchase returns first seek a matching rate rounded commercially to nine places. Keep the remaining queue per entry. | E-STK-SERIAL-139–140, E-STK-SERIAL-153, E-STK-SERIAL-158, E-STK-SERIAL-311 |
| Picking balance | Add signed adjustments by lot and warehouse at ledger quantity precision. A historical pick can take at most the later remainder. Allocate whole rows then the final partial amount. Stop once rounded remaining demand is nonpositive. | E-STK-SERIAL-251–261 |
| Precision and currency | Server conversion and rounding depend on field metadata, system settings and explicit overrides. Stock ledger value changes use company currency. Fallback buying prices are converted to stock units. No exchange rate is applied within the bundle calculation. | E-STK-SERIAL-301–302, E-STK-SERIAL-308–311 |

The equal-time valuation example comes from the tests cited in E-STK-SERIAL-087 and E-STK-SERIAL-095. Ten units at 100 plus twenty at 250 yield a rate of 200. Issues of two, three and four leave a value of 4,200. Inserting another ten units at 100 earlier changes the rate to 175 and the remaining value to 5,425. Ledger creation determines which equal-time movements entered this calculation.

## Ledger postings

The stock ledger owns physical posting. A bundle holds the allocation and signed valuation detail. Its controller does not create a separate general ledger journal. Debit and credit below describe stock direction. The company currency applies to stock value, while the master counter is a quantity.

| Operation | Increase or debit | Decrease or credit | Amount and cancellation | Rules |
|---|---|---|---|---|
| Receipt or issue | Receiving warehouse | Issuing warehouse | Use the priced allocation amount, with transfer and production overrides. The ledger quantity remains the recorded movement. Round value at currency precision and force zero at zero rounded stock. Reverse the movement sign on cancellation. | E-STK-SERIAL-303–308 |
| Transfer | Destination stock | Source stock | Preserve the paired issue value, adding eligible charges. Reverse each stock leg through voucher cancellation. | E-STK-SERIAL-063, E-STK-SERIAL-070, E-STK-SERIAL-172–175, E-STK-SERIAL-306 |
| Batch split | Destination lot | Original lot | Equal quantities within one warehouse. Repack output pricing applies. Cancel through the Stock Entry. | E-STK-SERIAL-025, E-STK-SERIAL-303, E-STK-SERIAL-307, E-STK-SERIAL-326–328 |
| Master total | Positive voucher batch delta | Negative voucher batch delta | Lock the batch and add the precision-rounded signed total. Subtract it for document status two. Landed cost processing bypasses this negative-result check. | E-STK-SERIAL-120–121 |

## Validations by document

| Document | Refusal boundaries and exceptions | Rules |
|---|---|---|
| Batch | Require a tracked item and identifier or eligible creation policy. Check date order after defaulting manufacture. Require expiry when tracked. Selection, splitting and recount have distinct access paths. | E-STK-SERIAL-011–028 |
| Serial No | Direct creation with a warehouse requires the ledger bypass. Protect identity, location, ownership, status and purchase rate on ordinary edits. Exact legacy use prevents deletion. | E-STK-SERIAL-031–035 |
| Serial and Batch Bundle | Require activation, voucher ownership, eligible status and submission timing. Check identifiers, historical use, receipt duplication, return details and quantities. Reject later conflicts and prohibited deficits. | E-STK-SERIAL-124–135, E-STK-SERIAL-162–171, E-STK-SERIAL-180–209 |
| Serial and Batch Entry | Require the identifiers that apply to the item and prevent repeated serials or repeated batch-only rows. Require quantity for batch-only rows except inward reconciliation. Submitted parents require submitted children. | E-STK-SERIAL-181–185, E-STK-SERIAL-197 |
| Voucher and Stock Ledger Entry | Enforce company, outward location, draft reuse and tracking requirements. A material issue or transfer may use expired stock through the purpose-specific check, but disabled stock still fails. Sales and purchase invoices without stock update and consolidated processing skip the voucher batch usability check. | E-STK-SERIAL-066–073, E-STK-SERIAL-300, E-STK-SERIAL-312–318 |

There are several independent negative checks. The batch-specific exception in E-STK-SERIAL-203 applies to the running and final replay tests. E-STK-SERIAL-154 uses a caller flag and a reconciliation exception. The master total in E-STK-SERIAL-121 checks the landed-cost flag. Preserve each decision separately.

## Configuration switches

| Setting or input | Effect | Rules |
|---|---|---|
| Stock Settings `enable_serial_and_batch_no_for_item` | Required for bundle validation. | E-STK-SERIAL-125 |
| Item `has_serial_no` and `has_batch_no` | Select single or joint tracking. Serial processing has priority. | E-STK-SERIAL-060–061, E-STK-SERIAL-180–185 |
| Item `create_new_batch`, `batch_number_series` and `serial_no_series` | Permit or supply automatic identifiers. | E-STK-SERIAL-011–012, E-STK-SERIAL-061, E-STK-SERIAL-068, E-STK-SERIAL-116–118 |
| Stock Settings `use_naming_series` and `naming_series_prefix` | Control the global batch pattern when Item has no series. | E-STK-SERIAL-012–014 |
| Stock Settings `set_serial_and_batch_bundle_naming_based_on_naming_series` | Select bundle series naming. Browser visibility also depends on local state. | E-STK-SERIAL-123, E-STK-SERIAL-280 |
| Amended Document Naming Settings `action` and Document Naming Settings `default_amend_naming` | Choose ordinary numbering or an amendment suffix. | E-STK-SERIAL-323 |
| Item `has_expiry_date` and `shelf_life_in_days` | Control expiry requirements and date calculation. | E-STK-SERIAL-019, E-STK-SERIAL-272 |
| Stock Settings `allow_existing_serial_no` | Bypass the issued-serial reuse check. Duplicate inventory checks remain separate. | E-STK-SERIAL-128, E-STK-SERIAL-132–134 |
| Stock Settings `auto_create_serial_and_batch_bundle_for_outward` | Enable automatic issue allocation. | E-STK-SERIAL-061, E-STK-SERIAL-068 |
| Stock Settings `do_not_update_serial_batch_on_creation_of_auto_bundle` | Suppress copying direct identifiers to voucher rows. | E-STK-SERIAL-071 |
| Stock Settings `pick_serial_and_batch_based_on` | Choose creation order, reverse creation order or expiry. | E-STK-SERIAL-109, E-STK-SERIAL-241, E-STK-SERIAL-253, E-STK-SERIAL-284 |
| Batch and Stock Settings `allow_negative_stock_for_batch` | A true batch setting permits a deficit at the replay gate. Otherwise consult Stock Settings. | E-STK-SERIAL-203 |
| Item, Company or Stock Settings `valuation_method` | Determine standard, layer or average valuation. The company lookup has different fallback behavior from the company-absent path. | E-STK-SERIAL-017, E-STK-SERIAL-113, E-STK-SERIAL-304 |
| Batch `use_batchwise_valuation` and Stock Settings `do_not_use_batchwise_valuation` | Partition lots and control pooled Moving Average. | E-STK-SERIAL-017, E-STK-SERIAL-049–057, E-STK-SERIAL-091, E-STK-SERIAL-141 |
| Item `use_serial_no_wise_valuation` | Turning this off for serialized items suppresses individual issue and return repricing. | E-STK-SERIAL-137, E-STK-SERIAL-152, E-STK-SERIAL-172, E-STK-SERIAL-304 |
| Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` | During repost bypass master purchase rate for unresolved serials. | E-STK-SERIAL-045 |
| Buying Settings `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` | Control value of rejected purchases with distinct transit and subcontracting behavior. | E-STK-SERIAL-156 |
| Item `warranty_period` | Delivered units receive dated warranty coverage when a period exists. | E-STK-SERIAL-079 |
| Global Defaults `default_company` and Company `enable_perpetual_inventory` | Supply the final company fallback and control missing-price refusal respectively. | E-STK-SERIAL-016, E-STK-SERIAL-301 |
| System Settings `rounding_method` and `float_precision` | Supply numeric policy unless the calculation uses a more specific precision or method. | E-STK-SERIAL-308–311 |

A scan that creates a serial depends on the session's Company permissions and defaults. An applicable permission marked as the default or a single applicable permission when it is the only permission takes priority. Otherwise the user default overrides the global default, subject to the allowed list. An unresolved mandatory company prevents an ordinary insert. See E-STK-SERIAL-325.

## Scheduled and background work

The application registers `update_maintenance_status` for `daily_maintenance`. It finds elapsed warranty or service dates on serials outside the two elapsed statuses, recalculates each and writes the result directly. Warranty still valid today overrides contract status. Otherwise a current contract wins, then an elapsed contract, then an elapsed warranty. See E-STK-SERIAL-033–034.

The application also exposes `get_serial_or_batch_nos` to Jinja and registers Serial No and Batch for default global search at indices 23 and 24. These are lookup hooks. No separate package queue producer or scheduled stock posting appears in the checklist. Reposting enters from the stock ledger. See E-STK-SERIAL-002, E-STK-SERIAL-004, E-STK-SERIAL-084 and E-STK-SERIAL-304–308.


## Callable methods

The following methods are exposed by the package. The module prefixes are `erpnext.stock.doctype.batch.batch` for Batch, `erpnext.stock.doctype.serial_no.serial_no` for Serial No and `erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle` for Bundle. The class-qualified calls operate on a document.

| Module and method | Purpose | Rules |
|---|---|---|
| Batch `Batch.recalculate_batch_qty` | Recount the lot across warehouses with write permission and tell the operator the new total. | E-STK-SERIAL-020 |
| Batch `get_batch_qty` | Return a warehouse balance or permission-filtered balances. Stock levels, reservations and future checks are independent inputs. | E-STK-SERIAL-021, E-STK-SERIAL-251–261 |
| Batch `get_batches_by_oldest` | Order the warehouse's available lots by expiry with undated lots last. | E-STK-SERIAL-022 |
| Batch `split_batch` | Create a destination batch and submit a repack via POST. | E-STK-SERIAL-023–025 |
| Batch `get_pos_reserved_batch_qty` | Total submitted, unconsolidated direct POS quantities for an item, lot and warehouse. | E-STK-SERIAL-028 |
| Serial No `auto_fetch_serial_number` | Find eligible serials by creation order, apply exclusions and return the chosen names in ascending order. | E-STK-SERIAL-039, E-STK-SERIAL-041 |
| Serial No `get_pos_reserved_serial_nos` | Net submitted direct POS serial text against return occurrences. This lookup has no consolidation test. | E-STK-SERIAL-040 |
| Bundle `SerialandBatchBundle.set_warehouse` | Copy the header warehouse to differing child rows in memory. | E-STK-SERIAL-177 |
| Bundle `SerialandBatchBundle.add_serial_batch` | Load a file or manual input and replace children when populated. Serial rows take precedence. | E-STK-SERIAL-210–211, E-STK-SERIAL-214–219 |
| Bundle `download_blank_csv_template` | Download a supplied header and two blank rows. | E-STK-SERIAL-212 |
| Bundle `upload_csv_file` | Check Item access, parse a downloadable CSV and create missing identifiers. | E-STK-SERIAL-213–215, E-STK-SERIAL-218–219 |
| Bundle `create_serial_nos` | Process manual serial input and return serial rows only. | E-STK-SERIAL-216–218 |
| Bundle `item_query` | Search visible enabled tracked items by name. | E-STK-SERIAL-220 |
| Bundle `get_serial_batch_ledgers` | Retrieve entries in row order, resolving original links for returns and applying parent and identifier permissions. | E-STK-SERIAL-221–224 |
| Bundle `add_serial_batch_ledgers` | Create or replace an allocation from a voucher row. The `do_not_save` path also saves the allocation and can write the voucher link. | E-STK-SERIAL-225–230 |
| Bundle `get_auto_data` | Choose serials or batches with warehouse restrictions and reservation context. | E-STK-SERIAL-232–234 |
| Bundle `get_batch_no_from_serial_no` | Read the serial master's cached lot. | E-STK-SERIAL-268 |
| Bundle `is_serial_batch_no_exists` | Check supplied names and create missing inward masters if authorized. | E-STK-SERIAL-269, E-STK-SERIAL-325 |
| Bundle `is_duplicate_serial_no` | Check for this serial under this parent, including the current row and any status. | E-STK-SERIAL-270 |

The browser selector prepares these requests, keeps accepted and rejected links distinct and asks for confirmation when quantities differ. Its events and voucher writeback are detailed in E-STK-SERIAL-278–299. The dashboard's move command calls a Stock Entry helper outside the package, as described in E-STK-SERIAL-274.

## India-specific behaviour

No rule in this package branches on India, an Indian jurisdiction or an India-specific tax setting.

## Reports

The package defines no standalone query or script report. It supplies the following views and report inputs.

* **Warehouse stock on a saved Batch.** The columns identify the warehouse and its nonzero quantity for the current item and lot. Include negatives and ignore reservations. For disabled or already expired lots, request stock levels. For others use the ordinary quantity path. The browser discards superseded results. When no nonzero quantity survives, show an empty state. Offer moves only for enabled lots and splits only for enabled, unexpired lots. No reliable quantity sort follows from the browser comparator. See E-STK-SERIAL-021, E-STK-SERIAL-251–261 and E-STK-SERIAL-271–275.
* **Batch list.** Classify the row in priority order as disabled, expired before today, empty or active. The expired filter additionally requires enabled positive stock. The empty and active filters select enabled zero and enabled positive balances respectively. This means a displayed indicator and its filter can describe different sets. See E-STK-SERIAL-276.
* **Ledger navigation.** A saved batch opens Stock Ledger filtered by `batch_no`. A serial opens Serial No Ledger for its item and serial with the current date and time. The target reports own their columns and calculations. See E-STK-SERIAL-271 and E-STK-SERIAL-277.
* **Printed allocations.** The Jinja lookup renders serial-only names as a list. For a batch-tracked item it renders a table with batch, serial where available and the absolute row quantity. See E-STK-SERIAL-084.

## Porting notes

* Keep voucher, stock ledger, bundle, entry and master updates in one recoverable transaction. Some paths insert masters or delete persisted children before saving the replacement allocation. Preserve the distinction between a direct database update and a document save with permission and validation events. See E-STK-SERIAL-117, E-STK-SERIAL-159, E-STK-SERIAL-210–219 and E-STK-SERIAL-225–230.
* Use a stable time representation and retain creation order separately from posting time. Earlier ledger creation can decide which same-time history qualifies. Replay can replace entry creation with ledger creation. A comparison by posting date alone cannot reproduce these decisions. See E-STK-SERIAL-051, E-STK-SERIAL-087 and E-STK-SERIAL-205–208.
* Preserve locks on candidates, valuation inputs, ledger reads and batch totals through the dependent writes. Opening aggregate locking varies by database. Coordinate first use of a naming prefix and reserve a whole serial range with the counter write. A prior existence check alone cannot serialize concurrent insertions. See E-STK-SERIAL-051, E-STK-SERIAL-053, E-STK-SERIAL-117, E-STK-SERIAL-121, E-STK-SERIAL-205–208, E-STK-SERIAL-241 and E-STK-SERIAL-321–322.
* Keep direct ledger identifiers readable alongside bundles. Even a cancelled direct row can cause an extra history lookup. The existence probe is cached within a request. Preserve complete escaped serial matches and the byte limit when grouping alternatives. See E-STK-SERIAL-043, E-STK-SERIAL-085–099 and E-STK-SERIAL-266–267.
* Preserve the composite indexes in E-STK-SERIAL-008. Serial price lookups group names in batches of 500. Historical selection starts at a minimum page size of 500 and doubles. Batch adjustments scan available rows for each key. Size historical workloads accordingly. See E-STK-SERIAL-086, E-STK-SERIAL-239 and E-STK-SERIAL-255.
* Group updates only when the saved and proposed child name sets agree. Keep the status and modification metadata even in groups with no field differences. The valuation writer separately groups price, value and queue changes. Both writers limit groups per statement to 1,000 names. See E-STK-SERIAL-009–010 and E-STK-SERIAL-159.
* Retain the difference between absent and zero rates, legacy and current identifiers, and original versus amended references. Test mixed valuation batches, a zero balance followed by a return, stock that temporarily goes negative, and accepted and rejected rows on the same voucher. See E-STK-SERIAL-085, E-STK-SERIAL-097, E-STK-SERIAL-129, E-STK-SERIAL-137–148 and E-STK-SERIAL-203–208.

## Open questions

* Is the difference between POS Invoice valuation and selection deliberate? Preserve the observed distinction between the current row name and the original row reference pending a product decision. See E-STK-SERIAL-143, E-STK-SERIAL-224 and E-STK-SERIAL-324.
* Which company does each user receive when a scan creates an individual serial? The precedence is known, but the result depends on the site's permission and default records. Bulk import has a separate insert path. See E-STK-SERIAL-003, E-STK-SERIAL-218, E-STK-SERIAL-269 and E-STK-SERIAL-325.
* Which extra naming component parsers are registered by installed site applications? The pinned parser's precedence is documented in E-STK-SERIAL-320.
