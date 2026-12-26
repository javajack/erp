# Serial numbers, batches and serial-batch bundles

## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. Rule numbers below belong to E-STK-SERIAL. The evidence is source and test inspection only.

An item can track individual units by serial number, quantities by batch, or both together. A voucher row delegates the assignment of those identifiers to a bundle. The stock ledger records movement. Serial and batch masters retain selected consequences of those movements. A picking decision also has to account for commitments that have yet to move stock. Those distinctions explain why a batch master, a historical stock inquiry and an order picker can give three different quantities.

For example, the test `TestBatch.test_backdated_delivery_takes_only_what_is_left_in_a_batch_after_its_posting_date` starts with five units, then issues four. A stock-level inquiry between the two movements sees five. A delivery entered for that intervening date can pick only one from this batch, even if the batch has expired by the time the operator enters the delivery. The expiry comparison uses the earlier posting day. The picker checks how much stock later movements leave. See E-STK-SERIAL-253, E-STK-SERIAL-256 and E-STK-SERIAL-258.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Batch | A lot of a single item, potentially distributed across warehouses | `batch_id`, `manufacturing_date`, `expiry_date`, `batch_qty`, `stock_uom`, production quantities | Item, supplier, parent lot and dynamic source reference | Nonsubmittable. `disabled` is explicit. Expiry and emptiness are derived. The valuation flag is set once. The record is named from `batch_id`. E-STK-SERIAL-001–002, E-STK-SERIAL-017–020, E-STK-SERIAL-329 |
| Serial No | The current master for one identified unit | `serial_no`, `item_code`, company, warehouse, customer, status, purchase rate and coverage dates | Optional Batch, asset, employee, work order and originating voucher | Nonsubmittable. Stock status and maintenance status are independent. Named from `serial_no`, with change history. E-STK-SERIAL-003–004, E-STK-SERIAL-031–035, E-STK-SERIAL-330 |
| Serial and Batch Bundle | An allocation for one item and transaction direction | Company, warehouse, tracking flags, `posting_datetime`, signed totals, average rate, `returned_against` and `is_packed` | Voucher type, number and detail, optional return and amendment links, child entries | Submittable. Draft, submitted and cancelled have document statuses zero, one and two. Cancellation marker, packing and rejection are separate. No field is editable after submission and no change history is kept. E-STK-SERIAL-005–006, E-STK-SERIAL-124, E-STK-SERIAL-331 |
| Serial and Batch Entry | One serial assignment or one quantity of a batch | Serial, batch, signed quantity, rates, value change, valuation layer queue (maintained only for items without serial numbers) and delivered quantity | Bundle or reservation parent, copied voucher data and optional finished-good identifiers | Child table without independent role grants. Has its own document status, cancellation and outward markers. E-STK-SERIAL-007–010, E-STK-SERIAL-139, E-STK-SERIAL-198 |

The parent and detail references play different roles. A packed component may refer to the packed row itself or its parent voucher detail. A rejected allocation can coexist with an accepted one. The stock controller passes `qty`, `current_qty` and `rejected_qty` for ordinary, current and rejected links respectively. Then the bundle resolves the actual stock-unit field. See E-STK-SERIAL-072, E-STK-SERIAL-143–147, E-STK-SERIAL-160, E-STK-SERIAL-170 and E-STK-SERIAL-318.

Indexes on entries, bundles and serial masters are requested at schema update (E-STK-SERIAL-008). Pick List and POS Invoice bundles only reserve units; they are not stock movements (E-STK-SERIAL-332).

## Lifecycle and states

**Identity.** A Batch takes a supplied `batch_id` as it is. Otherwise the Item must allow automatic creation. The item series comes first, then the global series when `use_naming_series` is on, then an uppercase seven-character hash. Generated names are retried until unused. Deleting the latest batch of the global series can give its number back. A Serial No takes its name from `serial_no`. A bundle uses its `naming_series` when the naming setting is on (a pattern without a number placeholder gets a suffix only in a local variable, so the suffix is lost), otherwise a twenty-character hash. A framework amendment suffix can take precedence, and a new amendment has its rejection, cancellation and detail fields reset. See E-STK-SERIAL-011–014, E-STK-SERIAL-123, E-STK-SERIAL-129, E-STK-SERIAL-319–323 and E-STK-SERIAL-331.

**Draft.** An allocation may be prepared without a voucher number. A different draft voucher cannot take it over, and a bundle already named by a submitted ledger row cannot be reused by a draft voucher. The selector may replace draft children but refuses to replace submitted ones. On refresh the form forces serialized rows to a quantity of one. The server also turns magnitudes above one into one, but keeps fractions below one. See E-STK-SERIAL-149, E-STK-SERIAL-162, E-STK-SERIAL-230, E-STK-SERIAL-280 and E-STK-SERIAL-312.

**Submission.** A bundle moves with its voucher. The form blocks direct submission. The server requires a voucher number, an existing and normally submitted voucher, and for an already submitted voucher a matching ledger row. The `ignore_voucher_validation` flag used by internal posting skips the submitted-voucher and ledger tests but not the voucher number. Before submission the server checks returned identifiers and allowances, copies header data to the children and records the source on the masters. On submission it checks child statuses, serial inventory and batch stock. Bundles of type Maintenance stop early in validation but still pass the submission steps. See E-STK-SERIAL-124, E-STK-SERIAL-127, E-STK-SERIAL-163, E-STK-SERIAL-195–199, E-STK-SERIAL-201 and E-STK-SERIAL-278.

**Unit state.** A positive movement with a warehouse makes a serial Active. Otherwise the status starts as Inactive. An issue outside Purchase Invoice and Purchase Receipt makes it Delivered, or Consumed for a Stock Entry with purpose Manufacture, Material Issue, Repack or Material Consumption for Manufacture. A Stock Entry issue for Disassemble or Material Receipt leaves it Inactive. On cancellation, a negative reconciliation or consumed issue also becomes Inactive, as does a unit without warehouse whose source reference is the cancelled voucher. A positive Stock Reconciliation recovers status and location from the latest live ledger row of each serial. Serial location and status updates are skipped for positive movements whose bundle the ledger created automatically, because the masters were already created for them. Expired is selectable in the schema, but nothing in this package assigns it. See E-STK-SERIAL-058–059, E-STK-SERIAL-077–081.

**Cancellation and deletion.** Ledger quantities are reversed (E-STK-SERIAL-303). Outside the shared POS and asset repair cases, the voucher row links are cleared and every bundle of the same voucher type and number is marked cancelled with its entries. The Packed Item link is never cleared by this step. A linked bundle then has its inventory rechecked. Cancelling a bundle first clears its ledger links, is refused while its submitted voucher row still exists, checks batch stock and releases matching source references (serials also need the same posting date). A Stock Entry also clears links on its own rows. Deleting a bundle detaches draft voucher rows and Batch sources. Deleting a serial is refused only when the serial text of an uncancelled stock ledger row names it; bundles are not searched. See E-STK-SERIAL-035, E-STK-SERIAL-074–075, E-STK-SERIAL-191–194, E-STK-SERIAL-200–202, E-STK-SERIAL-209 and E-STK-SERIAL-328.

## Main flows

### Receive stock

1. Resolve the company and tracking policy. A missing manufacture date of a batch comes from the source posting date, else today. Manufacture and supplied expiry dates are compared first; a missing expiry is then derived from the shelf life. See E-STK-SERIAL-015–019.
2. Resolve creation inputs. The bundle creation object reads the item's tracking settings and fills the timestamp and quantity. Supplied identifiers stop automatic creation. A rejected receipt can reuse the batch of the submitted accepted bundle. With one batch and no serials, a jointly tracked item gets serials generated for that batch. See E-STK-SERIAL-101–106, E-STK-SERIAL-111 and E-STK-SERIAL-115.
3. Create masters. Typed numbers (with `use_serial_batch_fields`) and generated series numbers are bulk inserted as Active; import from a file or typed text on the bundle form creates Inactive serials, and both import and barcode scanning can create masters before any bundle is saved. See E-STK-SERIAL-112, E-STK-SERIAL-116–118, E-STK-SERIAL-210, E-STK-SERIAL-213–219, E-STK-SERIAL-269 and E-STK-SERIAL-341–342.
4. Assemble the bundle, value it at the standard cost when the item uses Standard Cost, and save or submit it. A selection that yields no entry saves nothing and raises no error. See E-STK-SERIAL-104–105 and E-STK-SERIAL-113–114.
5. Validate identity, ownership and quantities, price the entries, then copy header data to the children. A bundle that the ledger created for an inward movement can skip the duplicate-stock check outside tests; the later-movement check still runs. See E-STK-SERIAL-124–135, E-STK-SERIAL-155–158 and E-STK-SERIAL-180–185.
6. Process the ledger row: create or check the bundle, attach it to the ledger and voucher row, mirror identifiers onto the row, update serial masters and batch assignment, and require a bundle for every tracked item. The voucher then adds its batch quantities to each batch total. See E-STK-SERIAL-060–081, E-STK-SERIAL-120–121 and E-STK-SERIAL-300.

### Pick and issue stock

1. Check access to the item and warehouse. A user who cannot see every warehouse is served only from visible ones, filtered before quantities are allocated. See E-STK-SERIAL-232–235.
A new outward bundle fills missing serials or batches from stock by these filters, and Stock Entry can re-pick an existing bundle whose total differs from the row (E-STK-SERIAL-107, E-STK-SERIAL-109–110). Reservations for an inward order detail have their own serial query (E-STK-SERIAL-242).
2. For serials, first return units reserved for the current document, exclude units reserved for others and units held by unconsolidated POS invoices, then restrict by batch and warehouse. Candidates are ordered by the picking order and locked. See E-STK-SERIAL-236–241 and E-STK-SERIAL-245–250.
3. With a posting timestamp, count the appearances of each serial in the ledger history up to it: one is added for a positive movement and one subtracted otherwise, and only a positive final count qualifies. Serial masters are read in growing pages until the demand is met. See E-STK-SERIAL-239, E-STK-SERIAL-243–244 and E-STK-SERIAL-266–267.
4. For batches, merge bundled and direct balances, apply POS, reservation and pick list holds and held quantities of the same voucher, sort, cap by what later movements leave, drop non-positive balances and allocate the demand across rows. Holds never add a batch that has no balance row. See E-STK-SERIAL-251–263.
5. Refuse the result when it does not cover the demand, when a serial is not in the warehouse or is reserved, or when a batch would go negative. See E-STK-SERIAL-108, E-STK-SERIAL-131, E-STK-SERIAL-154 and E-STK-SERIAL-203–208.

### Transfer, split and produce

1. A transfer copies the allocation of the source to the destination and aligns signs: the Stock Entry Detail bundle for a material transfer, or the newest live outward ledger bundle of the same row for a sales transit. The receiving leg of a material transfer still has to pass the item prerequisite check. An automated outward transfer also writes basic and valuation rates on the row. See E-STK-SERIAL-062–064, E-STK-SERIAL-068 and E-STK-SERIAL-070.
2. Rates are carried by serial and batch pair, with qualifying charges added per stock unit. See E-STK-SERIAL-172–175 and E-STK-SERIAL-306.
3. A split creates a child batch, builds one outward and one inward bundle and submits a Repack with equal quantities in one warehouse. A serialized split picks serial numbers of the source batch and moves those same numbers. The split test moves two of four units, then splits one of the moved units again and still finds four active serials. See E-STK-SERIAL-023–025, E-STK-SERIAL-081, E-STK-SERIAL-307 and E-STK-SERIAL-326–328.
4. For work orders, the remaining quantity per batch target is the planned quantity less submitted manufactured quantities. A finished row that has both a bundle and a direct batch is deducted twice, and a batch that is not a target causes an unhandled error. See E-STK-SERIAL-100 and E-STK-SERIAL-338.

### Return, amend or backdate

1. Find the original voucher line (accepted and rejected warehouses, packed components and supplied raw material have their own paths) and read its bundle prices, else rebuild them from unbundled ledger rows. See E-STK-SERIAL-136–148 and E-STK-SERIAL-224. For the POS Invoice quirk see E-STK-SERIAL-324.
2. Trim the draft allocation of a new return to the row quantity. Check that serials belong to the original row; check batches against positive original quantities, which in practice restricts purchase returns but not sales returns with a bundle; separately limit sales batch returns to what is left to return. See E-STK-SERIAL-161, E-STK-SERIAL-169–171 and E-STK-SERIAL-186–189.
3. Price each entry at the original rate, unless a batch has a current average that overrides it. Queue layers are maintained for FIFO and LIFO batches that are not valued batch by batch. See E-STK-SERIAL-137–142.
4. A backdated or cancelled movement is checked against later use of the same identifiers. Stock Reconciliation skips unchanged identifiers. Batch balances are replayed from the posting time, so an intermediate shortage refuses even if the final balance is positive. Stock Entry and Stock Reconciliation run this replay after their ledger is written. See E-STK-SERIAL-164–168, E-STK-SERIAL-204–208, E-STK-SERIAL-334 and E-STK-SERIAL-336.

### Shared helpers

| Helper behaviour | Rules |
|---|---|
| Generate unused serial names, parse serial text typed or stored, and look up the batch of each serial. | E-STK-SERIAL-036–037, E-STK-SERIAL-335, E-STK-SERIAL-343 |
| Read the serials or batch quantities of bundles. A batch map used for valuation or returns sums signed quantities; the simple map keeps only the last line of a repeated batch. | E-STK-SERIAL-038, E-STK-SERIAL-082–083, E-STK-SERIAL-030, E-STK-SERIAL-339 |
| Collect automatic batch selections, return serial names to callers, and extract identifiers from voucher rows. | E-STK-SERIAL-029, E-STK-SERIAL-042, E-STK-SERIAL-122 |
| Find which voucher rows carry tracked items, and build the input for outward valuation. | E-STK-SERIAL-119, E-STK-SERIAL-151 |
| Save child rows of a bundle in grouped updates when the set of rows is unchanged, otherwise row by row. | E-STK-SERIAL-009–010, E-STK-SERIAL-190 |

## Calculations

| Quantity | How to reproduce it | Rules |
|---|---|---|
| Bundle units and amount | Start at zero. Use positive receipt magnitudes and negative issue magnitudes. Cap serialized quantities above unit magnitude. Sum signed quantity times incoming rate. Divide amount by signed quantity for the average, retaining zero with no net units. | E-STK-SERIAL-149, E-STK-SERIAL-176–178 |
| Voucher demand | Prefer the correct stock, consumed or transfer field. Convert rejected units with the conversion factor or one. The row comparison allows an absolute gap through 0.01 after field rounding. The dialog confirms discrepancies at six places. Ledger submission instead compares signed totals at bundle precision. | E-STK-SERIAL-067, E-STK-SERIAL-170–171, E-STK-SERIAL-297 |
| Serial cost | Take the most recent eligible inward rate for that unit in this warehouse. Preserve a known zero. Resolve missing history from compatible master or legacy ledger data. The serial valuation accumulator and signed child amount are separate calculations. | E-STK-SERIAL-044–046, E-STK-SERIAL-085–089, E-STK-SERIAL-152 |
| Lot cost | Seed eligible closed periods, sum value and units and divide unless quantity is zero. Use the last nonzero-quantity row rate for depleted lots. Mixed historical pools have separate positive-balance safeguards. | E-STK-SERIAL-043–057, E-STK-SERIAL-090–099 |
| Layer cost | For FIFO or LIFO issues take the absolute difference in queue value divided by quantity magnitude. Purchase returns, and FIFO removals with an outgoing rate above zero, first seek a matching rate rounded commercially to nine places. Keep the remaining queue per entry. | E-STK-SERIAL-139–140, E-STK-SERIAL-153, E-STK-SERIAL-158, E-STK-SERIAL-311 |
| Picking balance | Add signed adjustments by lot and warehouse at ledger quantity precision. A historical pick can take at most the later remainder. Allocate whole rows then the final partial amount. Stop once rounded remaining demand is nonpositive. | E-STK-SERIAL-251–261 |
| Batch total and recount | The voucher's signed batch quantities are rounded at `batch_qty` precision and added to the locked total (subtracted when the voucher is cancelled). A manual recount replaces the total with the sum of stock levels. | E-STK-SERIAL-020, E-STK-SERIAL-120–121 |
| Dates | Batch expiry is manufacture date plus shelf life. Serial warranty expiry is the delivery date plus the warranty days. A series can use fiscal year and calendar parts. | E-STK-SERIAL-019, E-STK-SERIAL-079, E-STK-SERIAL-342 |
| Receipt rate | Start from the voucher row or the receipt table, apply rejected, transit, transfer and subcontracting rules, or the standard cost. Entries without a usable row reference can have a typed rate overwritten by zero. | E-STK-SERIAL-113, E-STK-SERIAL-155–157, E-STK-SERIAL-333 |
| Return rate | Serial rate is the last one seen. A batch rate is the quantity-weighted average of its lines in the last bundle holding it; a single line or zero total quantity takes the last line's rate. A current batch average overrides it for eligible outward returns. | E-STK-SERIAL-141, E-STK-SERIAL-146, E-STK-SERIAL-337 |
| Transfer and production | Transfer rate is the source rate plus added cost per unit. The absorbing finished good of a manufacture or repack takes consumed value plus additional and landed costs less other outputs, floored at zero. | E-STK-SERIAL-172–175, E-STK-SERIAL-306–307 |
| Batch split cost | Source transfer quantity times its rate, rounded per row, is divided over the finished units, and the extended amount is rounded again. | E-STK-SERIAL-326–327 |
| Batch rate of a ledger row | Absolute value change divided by movement quantity; with no movement quantity, the sum of the available batch quantities is used. | E-STK-SERIAL-099, E-STK-SERIAL-340 |
| Warehouse value on replay | Add the movement value to stock value, add the ledger quantity, divide to get the rate and round value at currency precision. | E-STK-SERIAL-304–305, E-STK-SERIAL-308 |
| Precision and currency | Server conversion and rounding depend on field metadata, system settings and explicit overrides. Stock ledger value changes use company currency. Fallback buying prices are converted to stock units. No exchange rate is applied within the bundle calculation. | E-STK-SERIAL-301–302, E-STK-SERIAL-308–311 |

The equal-time valuation example comes from the tests cited in E-STK-SERIAL-087 and E-STK-SERIAL-095. Ten units at 100 plus twenty at 250 yield a rate of 200. Issues of two, three and four leave a value of 4,200. Inserting another ten units at 100 earlier changes the rate to 175 and the remaining value to 5,425. Ledger creation determines which equal-time movements entered this calculation.

## Ledger postings

The stock ledger owns physical posting. A bundle holds the allocation and signed valuation detail. Its controller does not create a separate general ledger journal. Debit and credit below describe stock direction. The company currency applies to stock value, while the master counter is a quantity.

| Operation | Increase or debit | Decrease or credit | Amount and cancellation | Rules |
|---|---|---|---|---|
| Receipt or issue | Receiving warehouse | Issuing warehouse | Use the priced allocation amount, with transfer and production overrides. The ledger quantity remains the recorded movement. Round value at currency precision and force zero at zero rounded stock. Reverse the movement sign on cancellation. | E-STK-SERIAL-303–308 |
| Transfer | Destination stock | Source stock | Preserve the paired issue value, adding eligible charges. Reverse each stock leg through voucher cancellation. | E-STK-SERIAL-063, E-STK-SERIAL-070, E-STK-SERIAL-172–175, E-STK-SERIAL-306 |
| Batch split | Destination lot | Original lot | Equal quantities within one warehouse. Repack output pricing applies. Cancel through the Stock Entry. | E-STK-SERIAL-025, E-STK-SERIAL-303, E-STK-SERIAL-307, E-STK-SERIAL-326–328 |
| Manufacture or repack | Finished goods warehouse | Source warehouse of consumed items | The absorbing output takes the residual value; its entries are rewritten to that rate. Cancel through the Stock Entry. | E-STK-SERIAL-307 |
| Cancellation | Reverses the original issue | Reverses the original receipt | Quantities are negated; a missing rate for the new sign is taken from the latest matching ledger row. | E-STK-SERIAL-303 |
| Master total | Positive voucher batch delta | Negative voucher batch delta | Quantity only, not a ledger posting. Lock the batch and add the precision-rounded signed total. Subtract it for document status two. Landed cost processing bypasses the negative-result check. | E-STK-SERIAL-120–121 |

## Validations by document

| Document | Refusal boundaries and exceptions | Rules |
|---|---|---|
| Batch | The item must be tracked by batch. An identifier is needed when automatic creation is off. Expiry may not precede manufacture and is required for items with expiry. Quantity lookups, recount and splitting have their own access paths. A split is refused when the stock found is less than requested. | E-STK-SERIAL-011–028 |
| Serial No | A new record with a warehouse is refused unless the ledger sets it. Ordinary edits cannot change item, warehouse, batch, status, company, customer or incoming rate. Legacy ledger use prevents deletion. | E-STK-SERIAL-031–035 |
| Serial and Batch Bundle, header | Tracking must be activated, the item must be tracked, and series naming needs a series. The voucher must exist and be submitted (bypass flag aside), a submitted voucher must have a matching ledger or packed row, and a different draft cannot take the bundle over. | E-STK-SERIAL-123, E-STK-SERIAL-125, E-STK-SERIAL-127, E-STK-SERIAL-162–163, E-STK-SERIAL-180, E-STK-SERIAL-195–196, E-STK-SERIAL-331 |
| Serial and Batch Entry | Require the identifiers that apply to the item, and a quantity for batch-only rows (inward reconciliation rows without one are skipped). Identifiers must belong to the item and the serial's batch. No repeated serial and no repeated batch-only row. Children of a submitted bundle must be submitted. | E-STK-SERIAL-181–185, E-STK-SERIAL-197 |
| Stock availability | A draft issue checks serial location; submission checks that serials are in the warehouse and not reserved, that received serials are not already in stock or delivered (manufacture and repack), that issued serials are not received again, and that the two bundles of one row do not share a serial. | E-STK-SERIAL-126, E-STK-SERIAL-128, E-STK-SERIAL-131–134 |
| Later movements and batch stock | A movement that conflicts with later use is refused. Batch stock may not go negative on replay, at valuation time, on delinking, or in the batch total. | E-STK-SERIAL-121, E-STK-SERIAL-154, E-STK-SERIAL-164–166, E-STK-SERIAL-200–204, E-STK-SERIAL-334 |
| Returns | Identifiers must be in the original pricing, serials in the original row, batches within the rules above, and sales batch quantity within the allowance. | E-STK-SERIAL-142, E-STK-SERIAL-186–189 |
| Voucher and Stock Ledger Entry | Direction must match the sign, bundle total must equal ledger and row quantity, the bundle must belong to the item, warehouse, voucher number and company, serials and batches must be in the row's warehouse, and drafts must not remain. Disabled batches fail; expired ones too, except for Material Issue and Material Transfer. Invoices that do not update stock and consolidated processing skip that check, and the bundled check also skips returns. A tracked item needs a bundle, an untracked one must not have one, and the item must be a stock item without variants. | E-STK-SERIAL-066–068, E-STK-SERIAL-073, E-STK-SERIAL-076, E-STK-SERIAL-171, E-STK-SERIAL-300, E-STK-SERIAL-312–317 |
| Selection and reservation requests | Item and warehouse selection rights; bundle write rights for edits; reserved serials of another document are refused when priority picking asks for them. | E-STK-SERIAL-039–040, E-STK-SERIAL-221, E-STK-SERIAL-225–226, E-STK-SERIAL-230, E-STK-SERIAL-232, E-STK-SERIAL-248, E-STK-SERIAL-269, E-STK-SERIAL-293 |
| Browser only | The bundle form refuses manual submission and checks its import prompt. The dialog rejects a serial scanned twice, an empty selection, a missing warehouse and a rejected warehouse equal to the accepted one, and asks to confirm a quantity difference. | E-STK-SERIAL-278–279, E-STK-SERIAL-294, E-STK-SERIAL-296–297 |

There are several independent negative checks and they do not share one switch. The batch shortage permission of E-STK-SERIAL-203 applies to the running and final replay. E-STK-SERIAL-154 uses a caller flag and a reconciliation exception. The delinking check of E-STK-SERIAL-200 consults no setting. The batch total of E-STK-SERIAL-121 is skipped only for landed cost vouchers. Preserve each decision separately.

## Configuration switches

| Setting or input | Effect | Rules |
|---|---|---|
| Stock Settings `enable_serial_and_batch_no_for_item` | Required for bundle validation. | E-STK-SERIAL-125 |
| Item `has_serial_no` and `has_batch_no` | Select single or joint tracking. Serial processing has priority. | E-STK-SERIAL-060–061, E-STK-SERIAL-180–185 |
| Item `create_new_batch`, `batch_number_series` and `serial_no_series` | Permit or supply automatic identifiers. | E-STK-SERIAL-011–012, E-STK-SERIAL-061, E-STK-SERIAL-068, E-STK-SERIAL-116–118 |
| Stock Settings `use_naming_series` and `naming_series_prefix` | Control the global batch pattern when Item has no series. The prefix also satisfies the receipt batch series check. | E-STK-SERIAL-012–014, E-STK-SERIAL-068 |
| Stock Settings `set_serial_and_batch_bundle_naming_based_on_naming_series` | Select bundle series naming. The form makes the series required from the user default of the same name. | E-STK-SERIAL-123, E-STK-SERIAL-280, E-STK-SERIAL-331 |
| Amended Document Naming Settings `action` and Document Naming Settings `default_amend_naming` | Choose ordinary numbering or an amendment suffix. | E-STK-SERIAL-323 |
| Item `has_expiry_date` and `shelf_life_in_days` | Control expiry requirements and date calculation. | E-STK-SERIAL-019, E-STK-SERIAL-272 |
| Stock Settings `allow_existing_serial_no` | Bypass the issued-serial reuse check. Duplicate inventory checks remain separate. | E-STK-SERIAL-128, E-STK-SERIAL-132–134 |
| Stock Settings `auto_create_serial_and_batch_bundle_for_outward` | Enable automatic issue allocation. A serial-tracked issue without a bundle is refused when it is off. | E-STK-SERIAL-061, E-STK-SERIAL-068 |
| Stock Settings `do_not_update_serial_batch_on_creation_of_auto_bundle` | Suppress copying direct identifiers to voucher rows. | E-STK-SERIAL-071 |
| Stock Settings `pick_serial_and_batch_based_on` | Choose creation order, reverse creation order or expiry. | E-STK-SERIAL-021, E-STK-SERIAL-024, E-STK-SERIAL-109, E-STK-SERIAL-241, E-STK-SERIAL-253, E-STK-SERIAL-284 |
| Batch and Stock Settings `allow_negative_stock_for_batch` | A true batch setting permits a deficit at the replay gate. Otherwise consult Stock Settings. | E-STK-SERIAL-203 |
| Item, Company or Stock Settings `valuation_method` | Determine standard, layer or average valuation. The company lookup has different fallback behavior from the company-absent path. | E-STK-SERIAL-017, E-STK-SERIAL-049, E-STK-SERIAL-113, E-STK-SERIAL-304 |
| Batch `use_batchwise_valuation` and Stock Settings `do_not_use_batchwise_valuation` | Partition lots and control pooled Moving Average. | E-STK-SERIAL-017, E-STK-SERIAL-049–057, E-STK-SERIAL-091, E-STK-SERIAL-141 |
| Item `use_serial_no_wise_valuation` | Turning this off for serialized items suppresses individual issue and return repricing and transfer rate overrides. Receipt pricing still writes entry rates. | E-STK-SERIAL-137, E-STK-SERIAL-152, E-STK-SERIAL-157, E-STK-SERIAL-172, E-STK-SERIAL-304 |
| Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` | During repost bypass master purchase rate for unresolved serials. | E-STK-SERIAL-045 |
| Buying Settings `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` | Control value of rejected purchases with distinct transit and subcontracting behavior. | E-STK-SERIAL-156 |
| Item `warranty_period` | Delivered units receive dated warranty coverage when a period exists. | E-STK-SERIAL-079 |
| Global Defaults `default_company` and Company `enable_perpetual_inventory` | Supply the final company fallback and control missing-price refusal respectively. | E-STK-SERIAL-016, E-STK-SERIAL-301 |
| Manufacturing Settings `make_serial_no_batch_from_work_order` (with `track_semi_finished_goods` for re-filled rows) | Enables allocation of finished goods to work order batch targets. | E-STK-SERIAL-100 |
| Global Defaults `use_posting_datetime_for_naming_documents` | Calendar parts of serial series, and so the counter period, follow the voucher posting date. | E-STK-SERIAL-342 |
| System Settings `rounding_method` and `float_precision` | Supply numeric policy unless the calculation uses a more specific precision or method. | E-STK-SERIAL-308–311 |

A scan that creates a serial depends on the session's Company permissions and defaults. An applicable permission marked as the default or a single applicable permission when it is the only permission takes priority. Otherwise the user default overrides the global default, subject to the allowed list. An unresolved mandatory company prevents an ordinary insert. See E-STK-SERIAL-325.

## Scheduled and background work

The application registers `update_maintenance_status` for `daily_maintenance`. It finds elapsed warranty or service dates on serials outside the two elapsed statuses, recalculates each and writes the result directly. Warranty still valid today overrides contract status. Otherwise a current contract wins, then an elapsed contract, then an elapsed warranty. See E-STK-SERIAL-033–034.

The application also exposes `get_serial_or_batch_nos` to Jinja and registers Serial No and Batch for default global search at indices 23 and 24. These are lookup hooks. No separate package queue producer or scheduled stock posting appears in the checklist. Reposting enters from the stock ledger. See E-STK-SERIAL-002, E-STK-SERIAL-004, E-STK-SERIAL-084 and E-STK-SERIAL-304–308.

The hooks also list `FY`, `TFY`, `ABBR`, `MM`, `DD`, `YY`, `YYYY`, `JJJ` and `WW` as naming series variables handled by the application (E-STK-SERIAL-342). Indexes are created on schema update (E-STK-SERIAL-008).


## Callable methods

The following methods are exposed by the package. The module prefixes are `erpnext.stock.doctype.batch.batch` for Batch, `erpnext.stock.doctype.serial_no.serial_no` for Serial No and `erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle` for Bundle. The class-qualified calls operate on a document.

| Module and method | Purpose | Rules |
|---|---|---|
| Batch `Batch.recalculate_batch_qty` | Recount the lot across warehouses with write permission and tell the operator the new total. | E-STK-SERIAL-020 |
| Batch `get_batch_qty` | Return one figure for a batch and warehouse, otherwise permission-filtered rows. Stock levels, reservations and future checks are independent inputs. | E-STK-SERIAL-021, E-STK-SERIAL-251–261 |
| Batch `get_batches_by_oldest` | Order the warehouse's available lots by expiry with undated lots last. | E-STK-SERIAL-022 |
| Batch `split_batch` | Create a destination batch and submit a repack via POST. The method itself checks no permission and no positive quantity. | E-STK-SERIAL-023–025 |
| Batch `get_pos_reserved_batch_qty` | Total submitted, unconsolidated direct POS quantities for an item, lot and warehouse. No caller found. | E-STK-SERIAL-028 |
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
| Bundle `get_batch_no_from_serial_no` | Read the serial master's cached lot, with no permission check. | E-STK-SERIAL-268 |
| Bundle `is_serial_batch_no_exists` | Check supplied names and create missing inward masters if authorized. | E-STK-SERIAL-269, E-STK-SERIAL-325 |
| Bundle `is_duplicate_serial_no` | Check for this serial under this parent, including the current row and any status. No permission check and no caller found. | E-STK-SERIAL-270 |

The browser selector prepares these requests, keeps accepted and rejected links distinct and asks for confirmation when quantities differ. Its events and voucher writeback are detailed in E-STK-SERIAL-278–299. The dashboard's move command calls a Stock Entry helper outside the package, as described in E-STK-SERIAL-274.

## India-specific behaviour

No rule in this package branches on India, an Indian jurisdiction or an India-specific tax setting.

## Reports

The package defines no standalone query or script report. The Serial and Batch Summary report lives outside it; it leaves out Pick List and POS Invoice bundles unless a voucher type is chosen (E-STK-SERIAL-332). The package supplies the following views and report inputs.

* **Warehouse stock on a saved Batch.** It answers where the lot is. Columns are warehouse and nonzero quantity, negatives included and stock reservations ignored. For disabled or already expired lots (by the site date) stock levels are requested; otherwise the ordinary quantity path is used. Superseded responses are discarded and an empty state is shown when nothing is nonzero. Move is removed for disabled lots and split for disabled or expired lots. The script tries to sort by quantity, but its comparison function returns nothing, so no order is guaranteed. See E-STK-SERIAL-021, E-STK-SERIAL-251–261 and E-STK-SERIAL-271–275.
* **Batch list.** Rows are shown as disabled, expired before today, empty or active, in that priority. The expired filter requires enabled positive stock; the empty and active filters select enabled zero and enabled positive balances and do not exclude expired lots, so indicator and filter can disagree. See E-STK-SERIAL-276.
* **Ledger navigation.** A saved batch opens Stock Ledger filtered by `batch_no`. A serial opens Serial No Ledger for its item and serial at the current date and time. The target reports own their columns and calculations. See E-STK-SERIAL-271 and E-STK-SERIAL-277.
* **Printed allocations.** The template helper renders serial-only bundles as a comma separated list, and batch-tracked ones as a table of batch, serial where present and absolute quantity. See E-STK-SERIAL-084.
* **History inputs.** Voucher allocation history and grouping by voucher feed other features such as disassembly and subcontracting. See E-STK-SERIAL-264–265.

## Porting notes

* Keep voucher, stock ledger, bundle, entry and master updates in one recoverable transaction. Some paths insert masters or delete persisted children before saving the replacement allocation. Preserve the distinction between a direct database update and a document save with permission and validation events. See E-STK-SERIAL-117, E-STK-SERIAL-159, E-STK-SERIAL-210–219 and E-STK-SERIAL-225–230.
* Use a stable time representation and retain creation order separately from posting time. Earlier ledger creation can decide which same-time history qualifies. Replay can replace entry creation with ledger creation. A comparison by posting date alone cannot reproduce these decisions. See E-STK-SERIAL-051, E-STK-SERIAL-087 and E-STK-SERIAL-205–208.
* Preserve locks on candidates, valuation inputs, ledger reads and batch totals through the dependent writes. Opening aggregate locking varies by database. Coordinate first use of a naming prefix and reserve a whole serial range with the counter write. A prior existence check alone cannot serialize concurrent insertions. See E-STK-SERIAL-051, E-STK-SERIAL-053, E-STK-SERIAL-117, E-STK-SERIAL-121, E-STK-SERIAL-205–208, E-STK-SERIAL-241 and E-STK-SERIAL-321–322.
* Keep direct ledger identifiers readable alongside bundles. Even a cancelled direct row can cause an extra history lookup. The existence probe is cached within a request. Preserve complete escaped serial matches and the byte limit when grouping alternatives. See E-STK-SERIAL-043, E-STK-SERIAL-085–099 and E-STK-SERIAL-266–267.
* Preserve the composite indexes in E-STK-SERIAL-008. Serial price lookups group names in batches of 500. Historical selection starts at a minimum page size of 500 and doubles. Batch adjustments scan available rows for each key. Size historical workloads accordingly. See E-STK-SERIAL-086, E-STK-SERIAL-239 and E-STK-SERIAL-255.
* Group updates only when the saved and proposed child name sets agree. Keep the status and modification metadata even in groups with no field differences. The valuation writer separately groups price, value and queue changes. Both writers limit groups per statement to 1,000 names. See E-STK-SERIAL-009–010 and E-STK-SERIAL-159.
* Retain the difference between absent and zero rates, legacy and current identifiers, and original versus amended references. Test mixed valuation batches, a zero balance followed by a return, stock that temporarily goes negative, and accepted and rejected rows on the same voucher. See E-STK-SERIAL-085, E-STK-SERIAL-097, E-STK-SERIAL-129, E-STK-SERIAL-137–148 and E-STK-SERIAL-203–208.

### Fragile behaviour to decide on before porting

These follow from the code as read. A new implementation should either reproduce each one or change it deliberately.

| Behaviour | Rules |
|---|---|
| Some steps are never reached: no caller passes warehouse data to the serial or batch valuation classes, and no caller sets the pick list hold switch. | E-STK-SERIAL-088, E-STK-SERIAL-098, E-STK-SERIAL-255, E-STK-SERIAL-301 |
| The batch incoming rate is always a number, so the ledger's fallback for a missing rate never runs. | E-STK-SERIAL-099 |
| Clearing links: the Packed Item link survives ledger cancellation, and trashing one bundle of a row can clear links to its other bundles. | E-STK-SERIAL-075, E-STK-SERIAL-193 |
| Results that depend on unordered reads: rebuilt return prices, duplicate transfer pairs, reused rejected batch, fallback buying price, reservation shown in an error, stand-in reconciliation bundle. | E-STK-SERIAL-115, E-STK-SERIAL-148, E-STK-SERIAL-172, E-STK-SERIAL-250, E-STK-SERIAL-302, E-STK-SERIAL-336 |
| Holds and history ignore things a reader might expect them to test: closed reservations still reduce batch stock, POS holds have no date cutoff, disabled batches with direct ledger rows can still be picked, and the later-stock cap ignores the lowest balance in between. | E-STK-SERIAL-251–252, E-STK-SERIAL-258, E-STK-SERIAL-261 |
| Unhandled failures or odd results: missing positional rate on repost, batch return against a row without batch, a work order batch that is not a target, short return trimming, a serial range with a reversed end. | E-STK-SERIAL-138, E-STK-SERIAL-169, E-STK-SERIAL-187, E-STK-SERIAL-288, E-STK-SERIAL-338 |
| Naming: the batch counter release can hit the unnamed series, a series without a placeholder repeats one serial name, and serial deletion compares upper-cased name with unchanged ledger text. | E-STK-SERIAL-014, E-STK-SERIAL-035, E-STK-SERIAL-341 |
| The browser dialog clears typed serial and batch fields as soon as it opens, and always shows the range input in manual mode. | E-STK-SERIAL-285, E-STK-SERIAL-287 |
| A generated or imported master can survive an abandoned or refused selection. | E-STK-SERIAL-210, E-STK-SERIAL-269, E-STK-SERIAL-289 |

## Open questions

* Is the difference between POS Invoice valuation and selection deliberate? Preserve the distinction between the current row name and the original row reference pending a product decision. See E-STK-SERIAL-143, E-STK-SERIAL-224 and E-STK-SERIAL-324.
* Which company does each user receive when a scan creates an individual serial? The precedence is known, but the result depends on the site's permission and default records. Bulk import has a separate insert path. See E-STK-SERIAL-218, E-STK-SERIAL-269 and E-STK-SERIAL-325.
* Which extra naming component parsers are registered by installed site applications? See E-STK-SERIAL-320.
* What the framework does with an empty target name, filter value or table: no unlinked Packed Item row (E-STK-SERIAL-069), an empty original detail filter (E-STK-SERIAL-143) and a Job Card bundle being trashed (E-STK-SERIAL-193).
* Does the inequality filter of the draft location check also return serials with an empty warehouse? (E-STK-SERIAL-126)
* Does a midnight posting time count as missing when voucher references are synchronized? (E-STK-SERIAL-160)
* Can one ledger row carry both a direct batch and a bundle for the same quantity, which would count it twice? (E-STK-SERIAL-255)
* Which date does the browser date helper assume for a missing manufacture date (E-STK-SERIAL-272), and does blank serial text reach the dialog handler (E-STK-SERIAL-289)?
* Does another application pass `returned_serial_nos` to the bundle copy? (E-STK-SERIAL-103)
* Several methods have no caller in the searched sources; decide whether to port them (E-STK-SERIAL-150, E-STK-SERIAL-179, E-STK-SERIAL-211, E-STK-SERIAL-231).
