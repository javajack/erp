# E-CTL-STOCK independent audit

26 December 2026 · Round 1 · ERPNext 3eb2a9435466b6b12667f37d0ef8318ba4f0ca35

The sample contains 70 of 412 rules, 123 cited ranges, six whole functions and no dispositions. I inspected the pinned source as text, including callers, overrides and helpers. I used no web sources and did not import or run ERPNext. Counts describe this sample only.

## Rule verdicts

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 48 | 48 |
| incomplete | 10 | 11 | 0 | 0 | 21 |
| inaccurate | 1 | 0 | 0 | 0 | 1 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 11 | 11 | 0 | 48 | 70 |

Disposition verdicts were 0 agree and 0 disagree. The input contained no dispositions.

Each verdict applies to one record, including its conditions, steps, formula, settings, errors and ledger effects. I counted a material omission even when a separate rule supplied the detail. Severity reflects the impact of implementing the sampled record on its own. The function review compares the listed rules together.

## Recurring issues

- **The same field can represent different quantities.** Rule 371 leaves delivered quantities out of the explanation of available reservations. With ten reserved, seven delivered and five demanded, the service receives a shortage of two. Subtracting the gross reservation would suppress the release.
- **Helper calls hide changes to stock records.** Rule 265 omits serial removal during batch assignment. Rule 374 describes the signed adjustment without distinguishing child delivery from parent reserved quantity.
- **Document-specific behavior changes costing.** Rule 295 gives the base amount for every document. A receipt removes its prior allocated additional cost before recalculating weights. Rule 397 also leaves the choice between raw material and warehouse accounting implicit.
- **Several details are split across records.** For example, 025 supplies the submission flag for 026, 072 supplies warehouse selection for 073 and 384 supplies reversal details for 289. These omissions need clearer connections when the records are used separately.

## Function coverage

The JSONL notes enumerate the checks, decisions, calculations, defaults and effects counted in each function. The gaps below are relative to the rule IDs supplied for that function.

| Function | Rules | Behaviours | Missing |
|---|---|---:|---:|
| repost_required_for_queue | 153 | 7 | 0 |
| SubcontractingController.get_qty_taken_back_by_earlier_returns | 201 | 10 | 0 |
| StockController.get_inventory_account_dict | 013, 014 | 14 | 1 |
| StockController.update_inventory_dimensions | 086, 087, 088 | 16 | 2 |
| get_stock_ledger_preview | 148 | 13 | 4 |
| SubcontractingInwardController.validate_returns | 326, 327, 328 | 12 | 0 |
| **Total** | | **72** | **7** |

### StockController.get_inventory_account_dict

- 332–333 accept plain dictionaries by converting them before attribute lookup. Rules 013 and 014 cover the empty result but leave this input handling implicit.

### StockController.update_inventory_dimensions

- 1753–1759 embedded-row selection, dimension evaluation and empty-definition skipping apply to every document type. Rule 086 places them under a rejected-purchase condition.
- 1805–1813 add the directional prefix even if present in the source name, so a repeated prefix is possible before plain-field fallback. Only the positive Stock Entry target branch prevents duplication.

### get_stock_ledger_preview

- 2997 obtain the source column definitions from the stock ledger report using the supplied filters.
- 2998–3005 get the mask from Stock Ledger Entry metadata and pass it to both result masking and column construction.
- 2968–2978 and 2999–3001 query by voucher type and name and include signed actual quantity as the input to inward and outward columns.
- 3003–3005 take the currency from the company in the preview filters, which can be supplied independently of the document.

## High-severity findings

Line numbers without a filename refer to the controller named under each finding. Additional source filenames identify the relevant helper or override.

### E-CTL-STOCK-026 · Create transfer or ordinary bundles

**Incomplete · High** · erpnext/controllers/stock_controller.py

552–566 also choose the raw material first and set submission suppression from the landed cost flag. 568–582 describe the branches correctly. Rule 025 covers the setup separately. stock/serial_batch_bundle.py 1351–1372 uses these flags.

**Corrected statement**

For eligible legacy rows without either bundle, prefer the raw material code, attach posting, company, voucher and row details, initialize rejection from the rejected warehouse and suppress submission unless processing landed cost. For nonreturn internal transfers with a source, create only an outward source bundle using stock quantity or row quantity. Otherwise call the picking helper for any nonzero ordinary, consumed or stock quantity and separately create for nonzero rejected stock units.

### E-CTL-STOCK-073 · Reconstruct return balances

**Incomplete · High** · erpnext/controllers/stock_controller.py

1512–1518 restrict receipts to the requested warehouse but deliveries use ordinary warehouses from fetched and earlier matching rows. buying_controller.py 2262–2273 excludes cancelled movements and groups by detail. The rule leaves the selection implicit. Rule 072 supplies it separately.

**Corrected statement**

For Purchase Receipts and stock-updating Purchase Invoices use only the requested warehouse. Otherwise use all ordinary warehouses from fetched rows and lower-index current rows with the same reference. Sum uncancelled actual movements by fetched detail there, returning no balance without the original key. Keep the receipt sum and negate the sum for other documents, round at stock quantity precision and floor at zero. Separately add unrounded ordinary and rejected quantities times each row factor for matching warehouses on stock-updating rows, defaulting the flag on.

### E-CTL-STOCK-135 · Persist reservation usage

**Incomplete · High** · erpnext/controllers/stock_controller.py

2631–2635 initialize a shared remainder from transfer quantity with consumed quantity as the missing-field default, and read tracking once per row. The rule starts with an unspecified remainder. 2616–2623 divert cancellations before the incremental branch at 2675–2696. The open-quantity helper at 3629–3636 nets all three usage fields.

**Corrected statement**

On cancellation replay usage and exit. Otherwise start each matched row with transfer quantity if the field exists, otherwise consumed quantity. Share delivered tracking across reservations and stop at nonpositive remainder. Open quantity is reserved less delivered, transferred and consumed. For tracked reservations use the matched total. For quantity reservations cap the remainder by open quantity on submit or by existing usage otherwise. Add on submit and subtract otherwise at field precision, persist even zero, refresh voucher, status and bin in order and subtract the working quantity from the remainder.

### E-CTL-STOCK-265 · Use a single available batch

**Incomplete · High** · erpnext/controllers/subcontracting_controller.py

1401–1411 allow the stated single-batch overdraft. The assignment at 1409 also copies the order reference and consumes available serials (1431–1455). Omitting that mutation permits reuse. Rules 268–269 describe the helpers.

**Corrected statement**

For the material, finished item and order, use a batch covering remaining demand or allow the only batch to fall short under BOM backflushing when consumption is zero. Only when consumption is zero, first initialize it from demand at row precision with required quantity defaulting to zero. Then overwrite both quantities with the unrounded demand, copy batch and order link, assign the available serial prefix up to the integer consumption count and remove selected serials. Deduct the full demand from that batch and return.

### E-CTL-STOCK-289 · Accepted finished movement

**Incomplete · High** · erpnext/controllers/subcontracting_controller.py

1779–1801 and 1816–1820 support the accepted movement and rate rules, including stock/utils.py 571–576. The reversal field mentions negation but stock/stock_ledger.py 279–306 also validates, marks cancellation, refreshes future-entry state and replaces missing directional rates. Rule 384 explains these separately.

**Corrected statement**

Refresh commitments and prepare supplier movements first. For stocked items with a warehouse and nonzero quantity times conversion factor, request recalculation. Round nonreturn incoming rate to six places for precision up to six and nine otherwise. On return request the outgoing rate unless the item is serialized with individual valuation disabled. Pass negative-stock and landed-cost flags, both off by default. For a nonempty list use the first entry's cancellation flag, check Standard Cost dates, validate and mark cancellations and refresh future movement state. On cancellation negate each movement and, when its new directional rate is falsy, fetch the cancellation rate by item, voucher and detail and clear the opposite rate. Skip zero movements except Stock Reconciliation.

### E-CTL-STOCK-291 · Supplied cost per output

**Incomplete · High** · erpnext/controllers/subcontracting_controller.py

1822–1851 give the stated arithmetic but the lookup at 1831–1843 omits company and zero-rate permission. stock/utils.py 415, 443–452, 524–539 and 580–589 use the no-company valuation fallback. stock/stock_ledger.py 3067–3068 and 3154–3191 can reject missing valuation under perpetual inventory. If the lookup raises, amount recalculation never runs for that row.

**Corrected statement**

For matching supplied rows, only the old flow with reset enabled by default and a stock material requests a rate for negated consumption using supplier warehouse, posting date and time, detail and tracking. Pass no company, voucher number or zero-rate permission. Without an item valuation method, use the Stock Settings method or FIFO. A missing valuation after fallback can stop processing under perpetual inventory. Otherwise replace only with a positive result, round each consumption times effective rate at row amount precision and sum from zero.

### E-CTL-STOCK-295 · Spread by cumulative weights

**Inaccurate · High** · erpnext/controllers/subcontracting_controller.py

1902–1905 dispatch the weight calculation to the document. 1925–1927 give only the base implementation. The receipt override in subcontracting_receipt.py 39, 869–877 and 1178–1183 subtracts the prior allocated additional cost. Using the gross receipt amount changes repeat allocations.

**Corrected statement**

Costing quantity includes accepted, rejected and process loss units. In Amount mode use the numeric item amount on orders. For receipts, first calculate the prior cost allocated to the row by multiplying costing quantity by previous additional cost per unit and the BOM allocation fraction. The fraction is the allocation percentage divided by 100, or one without a BOM. Subtract that prior cost from the receipt item amount to obtain its weight. Other modes use costing quantity as weight. Reject zero total weight. Round cost times cumulative weight divided by total weight at total additional cost precision, then round the difference from the previous rounded cumulative allocation, initially zero.

### E-CTL-STOCK-371 · Release unused Work Order capacity

**Incomplete · High** · erpnext/controllers/subcontracting_inward_controller.py

1219–1242 subtract the result of stock_reservation_entry.py 1066–1085. It totals reserved less delivered for submitted entries with positive remaining capacity. The rule's unspecified reserved quantity can overstate availability and suppress a required release.

**Corrected statement**

Sum transfer demand per inward detail. For the same inward order count only submitted reservations with delivered below reserved, summing reserved less delivered per detail and defaulting missing balances to zero. Send only positive demand shortfalls to the Work Order release service, skipping an empty request. Request voucher quantity reduction only for Receive from Customer.

### E-CTL-STOCK-374 · Adjust batched reservations

**Incomplete · High** · erpnext/controllers/subcontracting_inward_controller.py

The rule captures the take and sign at 1271–1273 and 1279–1299 but leaves the parent balance unspecified. 1326–1331 update reserved quantity, then status and bin. 1262–1269 order submitted matches oldest first on release and newest first on restoration. Rules 372 and 376 detail these operations.

**Corrected statement**

For batch-only rows, process matching submitted reservations by creation ascending on release and descending on restoration. For each child take the lesser of undelivered capacity on release or delivered capacity on restoration and a single matching bundle entry's absolute quantity less prior takes for that batch on the item. Apply no floor or rounding. Increase child delivery on release and decrease it on restoration. Subtract each parent's total from reserved quantity on release or add it on restoration, then update status and bin.

### E-CTL-STOCK-390 · Subcontract order status priority

**Incomplete · High** · erpnext/controllers/subcontracting_controller.py

1853–1864 call orders with default options but iterate already available distinct receipt links and force Closed on returns against closed orders. The order collector at 1857 is referenced without invocation. subcontracting_order.py 423–450 and 625–653 preserve used reservations. The rule omits the return override and the difference in bin handling, also addressed in 292.

**Corrected statement**

An order updates itself with default bin updates. A receipt uses distinct existing order links, forwards its bin flag and explicitly keeps closed orders Closed on returns. When the current status is Closed and the requested status differs, including an omitted request, refuse the refresh if the Purchase Order is Closed or On Hold. Without an explicit status select Open from submitted Draft, then Completed at 100% or more, Partially Received above zero, otherwise transfer status. Cancelled documents select Cancelled. Write changed statuses, for Closed reduce reservations with transfers or consumption to their used quantity and cancel the rest, always refresh requested quantities and refresh ordered, reserved and Work Order subcontracted quantities when bin updates are enabled.

### E-CTL-STOCK-397 · Supplier material accounting

**Incomplete · High** · erpnext/controllers/stock_controller.py

subcontracting_receipt.py 1560–1571 and 1727 pass the raw material code into account resolution. Lines 335–368 of stock_controller.py use that code in item-wise mode, bypassing supplier warehouse and throwing on a missing mapping. The helper in stock_controller.py 2500–2518 discards the supplied currency argument. Lines 1717–1766 of accounts_controller.py supply project fallback and currency resolution.

**Corrected statement**

Under perpetual inventory group supplied rows by finished reference and post each nonzero signed amount even without accepted output. Credit inventory resolved by raw material when item-wise accounting is enabled, failing on a missing mapping, otherwise by supplier warehouse. Debit material expense or finished expense. Use reciprocal against accounts, material then finished cost center, finished project or header fallback and finished item dimensions. Let the GL builder derive currencies and balances before landed-cost inclusion and map processing.
