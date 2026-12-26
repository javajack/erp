---
title: "Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (9,010 lines of logic in 50 files). **1053 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **done**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter follows goods from a supplier or transit warehouse into stock and from a selling warehouse to a customer. It also covers inspection decisions, product bundles, physical cases, dispatch routes, carrier shipments and retrospective changes to receipt cost. The source is the ERPNext snapshot pinned at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026.

Three balances often move independently. The quantity promised on an order can be expressed in a different unit from the ledger movement. An invoice can bill an order without identifying the particular receipt or delivery. Finally, subsequent freight or price adjustments can change stock value while preserving the original movement. Keep the row identifiers all the way through those operations. For example, two identical items on a delivery can have different component ratios and different uncredited returns ([E-STK-RCPT-DLV-159](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-159), [E-STK-RCPT-DLV-211](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-211)).

Rule references in this chapter use package prefix **E-STK-RCPT-DLV-**. A short reference such as **206** means [E-STK-RCPT-DLV-206](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-206). The entity table points to the start of each document's schema rules. They include role grants, default values, editable fields after submission, links and conditional form behaviour.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and schema |
|---|---|---|---|---|
| Delivery Note | Dispatch or sales return | Customer, posting instant, billing and return percentages | Sales order, invoice, original delivery, trip | Submittable, return and amendment flags · 429 |
| Delivery Note Item | One delivered line | Quantity, unit factor, rate, warehouse, billed amount | Order and invoice details, original row, inspection | Child, random name · 494 |
| Delivery Settings | Dispatch preferences | Stop delay, mail template, print attachment | Delivery Trip and Delivery Note | Singleton · 538 |
| Delivery Stop | One visit | Customer, address, contact, distance, arrival | Trip and optional note | Child, locked and visited flags · 546 |
| Delivery Trip | A driver's route | Departure, driver, vehicle, distance, status | Stops and linked deliveries | Submittable, visit changes after submission · 564 |
| Landed Cost Item | A share of additional cost | Quantity, amount, applicable charges, cost center | Receipt detail or stock entry detail | Child, fixed asset flag · 584 |
| Landed Cost Purchase Receipt | A document being revalued | Source type, name, supplier, total | Receipt, stock invoice, manufacture or repack entry, subcontracting receipt | Child · 600 |
| Landed Cost Taxes and Charges | A charge to capitalize | Account, currency, exchange rate, amount, dimensions | Voucher and expense account | Child · 608 |
| Landed Cost Vendor Invoice | A supplier cost claim | Invoice and amount | Voucher and purchase invoice | Child · 625 |
| Landed Cost Voucher | Cost allocation and source replay | Company, date, distribution method, totals | References, charges, claims and item shares | Submittable, cancellation replays sources · 629 |
| Packed Item | Stock component of a bundle | Component quantity, location, rate, tracking bundle | Parent detail, pick and original packed row | Child shared by sales flows · 643 |
| Packing Slip | Numbered physical cases | Inclusive case bounds, net and gross weights | Draft delivery and case contents | Submittable, linked cancellation · 668 |
| Packing Slip Item | Quantity assigned to cases | Code, quantity, unit, net weight | Ordinary delivery line or packed component | Child, random name · 681 |
| Purchase Receipt | Goods or services received or returned | Supplier, company, date, currency, billing | Order, invoice, delivery, original receipt | Submittable, return and amendment flags · 694 |
| Purchase Receipt Item | Acceptance, rejection and valuation unit | Received, accepted and rejected quantities, cost, warehouses | Order line, original row, material request, inspection | Child, rejected return flag · 754 |
| Quality Inspection | Sampling record and decision | Reference, item, sample size, inspector, result | Transaction row, Job Card, BOM, template | Submittable, manual override · 804 |
| Quality Inspection Parameter | A named characteristic | Parameter and group | Parameter group and template criteria | Renamable master · 834 |
| Quality Inspection Parameter Group | Classification of characteristics | Unique group name | Parameters and readings | Master named from group · 841 |
| Quality Inspection Reading | Observations and acceptance criteria | Text, ten numeric slots, bounds, formula, result | Inspection and parameter | Child, numeric, formula and manual flags · 846 |
| Quality Inspection Template | Reusable set of criteria | Template name and ordered specifications | Item, BOM and inspection | Renamable master · 864 |
| Shipment | Carrier consignment | Pickup, destination, window, declared value, weight | Notes, contacts, addresses and parcels | Submittable, separate tracking status · 870 |
| Shipment Delivery Note | Value contributed by a dispatch | Note and base total | Shipment and submitted delivery | Child · 917 |
| Shipment Parcel | Physical parcel group | Dimensions, weight and count | Shipment | Child, count defaults to one · 922 |
| Shipment Parcel Template | Reusable dimensions | Name, length, width, height and weight | Shipment form | Master named from template · 928 |

## Lifecycle and states

The framework distinguishes draft (0), submitted (1) and cancelled (2). Business status is a separate value. A newly amended receipt or delivery starts as Draft. An amended delivery loses the trip link. For other new records the status calculation exits early. A saved Closed record stays closed until cancellation or a requested change. The two status APIs require submit rights and a submitted record (186, 206, 254, 317, 364).

* **Delivery Note.** After cancellation takes precedence, a submitted unbilled return is Return. Exactly full return progress yields Return Issued before exactly full billing yields Completed. A positive percentage below full gives Partially Billed, zero gives To Bill. Other cases fall back to Draft. Recomputing a related return can reopen its billing even after an earlier settlement (206–228, 399–400).
* **Purchase Receipt.** On a submitted receipt billing at or above full, or a zero total ordinary receipt that is not fully returned, selects Completed first. Full return progress then selects Return Issued, an unbilled return selects Return, partial billing selects Partly Billed and zero billing selects To Bill. Changed statuses can write a label comment, notify observers and clear notifications. The billing refresh can deliberately preserve modification time and omit the status write (317–318, 335).
* **Trip and shipment.** Submitted trips with no visited stops are Scheduled, some visited means In Transit, and all visited means Completed. An empty list satisfies the all-visited test. Submitted edits recalculate this. Removing a stop, deleting, discarding or cancelling a trip releases appropriate links. Shipment validation establishes Draft, submission sets Submitted, and discard or cancellation persists Cancelled. The shipment schema offers additional carrier states without a corresponding local transition routine (001–010, 070–074, 870–916).
* **Inspection.** Header and reading decisions can be manual independently. Automatic header acceptance ends at the first rejected reading. A user cannot label an active inspection Cancelled. Discard and cancellation synchronize references and persist cancellation. Deletion removes links. For an already submitted reference check whether it still uses the inspection before permitting cancellation (027–044). Item rows that name another inspection are left alone, but a Job Card link is overwritten or blanked whichever inspection it names. After an item row update the referenced document takes the inspection's modification time (042, 043, 1053).
* **Slips and costs.** Submitting or cancelling a slip refreshes packed quantities. A submitted delivery owns slip cancellation. A landed voucher validates distributions on submission and revalues the sources on both submission and cancellation (090–091, 119–131, 205).

## Main flows

### Receive, post and bill

1. Before validating an opted-in ordinary receipt, allocate available storage by putaway priority and then free capacity. Split row quantities and tracking data, keeping rejection on the first split. Demand that fits no rule only produces a message on a draft save and is refused on submit; when the split table replaces the original, that unplaced quantity is dropped from the saved rows. Check dates, prior references, warehouse defaults, inspection, units, capital accounts, order state and provisional accounts (276–287).
2. On submission check approval against the company base grand total. Update orders, requests, invoice and delivery rows before changing ordered or reserved bin quantities. Use received units for order progress and accepted units for request progress. Add return contributions when appropriate (272–275, 288–289).
3. Build tracking bundles. Move source, accepted and rejected stock in the order in 410–419. Assemble accounting entries and schedule any necessary later valuation work. Update subcontract consumption and then reserve sales and production demand. Production plans share a decreasing quantity by plan and item (292–325).
4. Distinguish direct invoice billing, order-only billing and receipt lines already linked to invoice details. Recompute affected parents and invoice differences using the separate populations in 326–353. Map pending quantities to invoice lines, apply internal links and payment terms, then calculate totals and the payment schedule (354–360).
5. A return can specifically draw from the rejected warehouse. A regular return reconciles each warehouse in stock units and may change the transaction unit to preserve the exact remainder. Before cancellation clear in-memory invoice differences and cancel the source reservations that are not fully delivered. On cancellation refresh prior documents and billing, reverse stock and accounts, reconsider later movements, clear the batch and serial package references on the rows and mark those packages cancelled (no Batch record is deleted), and refresh subcontract consumption (290–291, 361–363).

### Deliver, pack and settle

1. Validate the sales references, customer, project, warehouse and units. Reconstruct bundle components from enabled definitions, orders and picks. Keep component identity across duplicate products, distributed picks and partial returns. Reprice the parent only when eligible (143–178, 187–196).
2. A slip selects unpacked ordinary rows and components of a draft delivery. Validate both individual capacity and accumulated demand against each source row. Once any submitted slip exists the delivery's nonzero packed quantities must be complete. Zero packed quantities pass that particular test (090–102, 183, 199, 247).
3. Submit after approval, prior-document updates, billing and credit checks. Requested automatic credit on a return uses the remaining creditable stock. Build tracking bundles and update reservations before the ledger. Refresh project consumption afterwards (197–202, 401–409). Along the way rows linked to a Pick List take over its serial and batch package, return rows without a package get one from the original delivery, remaining packed rows get one, and the Pick Lists concerned are recalculated (1039, 1040, 1042, 1044, 1046). Reservations are consumed on submission and given back on cancellation (1036, 1037).
4. Distribute order billing in posting date, time, note and row order. Protect invoice-linked amounts from being consumed again. Direct credits, previously settled returns and quantities reserved on a target draft reduce available credit. Recheck the cap at invoice validation. Recompute related returns when a sibling delivery changes the allocation (207–244).
5. Cancellation checks submitted invoices and installations, reverses prior quantities and reservations, unwinds stock, cancels slips, refreshes picking, accounts, repost requests and projects, and releases the serial and batch packages on the rows (1045). An internal transaction can instead produce a corresponding receipt or delivery with reversed warehouse roles and only positive outstanding quantities (203–205, 255–262, 367).

### Capitalize later costs

1. Identify submitted sources belonging to the company and check access. Select eligible stock and asset lines in row order. A stock entry must be Manufacture or Repack and contributes finished lines. An invoice must update stock. Exclude secondary subcontracting outputs (103–113, 133–136).
2. Establish account currency, convert charges, choose quantity, amount or manual shares, and reconcile the remainder. Check mandatory dimensions on the charge, voucher item, source row and source header. Aggregate vendor claims per invoice and lock competing claims before checking available value (114–127, 137–139).
3. Rebuild all affected details from submitted landed rows. Update missing centers, valuation, asset eligibility and serial purchase rates. In a second pass reload each source, simulate cancellation, restore submitted state and rebuild the ledgers with landed cost context. Refresh submitted vendor totals and, when configured, project purchase costs (124–131, 420–424).

### Inspect and dispatch

1. Resolve template criteria in index order. Bind an inspection to an available reference row, preferring an exact batch. Changed numeric inputs must parse in the saving user's number format. Every evaluation reads all stored readings in that format again, so another user's save or submission can change a decision (045, 055, 1055). Then apply manual, ordinary or formula criteria. Link on save or submission according to policy (023–058).
2. For a trip validate company, driver, contact and exclusive assignment. Partition optimization at locked stops. Each successful segment supplies waypoint order, travel time and leg distances. Return travel contributes to total distance. A missing route advances the stop offset without adding time or distance (061–081).
3. The dispatch action checks trip and note access before rendering mail for each eligible stop. It can attach a print of the note, records each destination and sets the trip's sent flag when recipients exist. The browser ticks that flag after any successful call, whatever was sent. Repeat recipients can receive separate messages (059–060, 082–089).
4. A shipment maps a submitted nonreturn delivery to pickup and delivery parties. Validate party ownership, parcel counts and times, then fetch current delivery totals. Preserve a manually overridden goods value. The form also supports inserting saved parcel dimensions (001–022, 248–249).

### Behaviour that lives in the forms

These actions, filters and defaults run in the browser. A new implementation has to decide which of them the server should also enforce.

| Form | What the form does | Rules |
|---|---|---|
| Purchase Receipt | Offers sources (order, invoice), downstream documents, close and reopen, previews, sample retention and putaway; narrows link choices; defaults new rows from the first row or header; checks sample quantity; makes `supplier_warehouse` mandatory for the old subcontracting flow | 386–393, 1008–1015, 1052 |
| Delivery Note | Offers sources (order, pick list), downstream documents, close and reopen, credit note and internal receipt; controls print and column visibility; list actions create several documents at once | 263–271, 1016–1018, 1049, 1050 |
| Delivery Trip | Adds stops from delivery notes, fills stop address and contact, runs route and notification actions | 086–089, 1022 |
| Landed Cost Voucher | Filters sources and accounts, sets charge currency and rate, redistributes charges as they change | 140–142, 1023–1025 |
| Shipment | Filters parties, fills addresses and contacts, adds parcels, adjusts the value of goods | 015–022, 1019–1021 |
| Quality Inspection, Packing Slip | Filters references and items and loads templates or note rows | 057–058, 102 |

## Calculations

**Precision.** Explicit field precision wins. Currency precision may explicitly be zero. Without it, use number-format precision. Other numeric fields use the configured floating precision or three places. The default legacy rounding treats an exact half at nonzero precision as the higher signed neighbour. The modern even and commercial choices have distinct floating-point corrections. Native nearest-even rounding on percentages and slip weights is separate (394–398).

**Stock units.** Multiply transaction quantity by the row factor, rounding at stock quantity precision where specified. Keep both unrounded physical quantities and posted stock balances for linked partial returns. When the unrounded balance rounds down to zero, consume the exact posted remainder. The receipt test for seven boxes at 0.004 stock units each returns three, three and one boxes with postings of −0.01, −0.02 and zero. A delivery return can move into a different warehouse. Transit caps protect against rounding drift but deliberately allow genuine overreceipt (410–415).

**Receipt cost.** For a normal receipt, add signed valuation tax, landed shares and the invoice value difference to the base net value. In the old subcontract path use supplied materials cost instead of the invoice difference. Divide by rounded accepted stock, then rounded rejected stock if necessary, then unrounded accepted stock. Transit uses its incoming rate and rounded converted quantity. The separate rejected price can be zero, the receipt valuation rate or the converted base net rate (418, 420–424).

**Billing.** For receipt amount mode apply the row denominator and allowance checks in 337–338. Quantity mode weights the fraction invoiced by absolute value, falling back to quantity if all rates vanish (339–343). The receipt billing test leaves a directly invoiced two-unit receipt fully billed and assigns four order-invoiced units to an earlier five-unit receipt, yielding 80 percent. Delivery progress caps each absolute billed contribution at its own absolute reference and snaps values at least 99.999999 percent to full. For returns count settlement only once and use units when all amounts are zero (219–228, 399–400).

**Charges and provisions.** Round charge amount before multiplying by exchange rate and round again in company currency. For automatic distribution divide total base charges by the rounded basis total before multiplying each row basis. Round shares and repair residuals from the end without reversing an eligible share's sign. A submission discrepancy of at least two last-place units fails; a smaller one is moved onto rows in memory only, and the receipts are revalued from the stored rows (114–122, 137). A missing exchange rate is looked up from stored records and then an external source, and a lookup that finds nothing gives 1 rather than a refusal (114). For service provisions consume open quantities oldest first, restore newest first, and scale the replay by posted balances with ratios protected at nine decimals (370–385).

**Physical and inspection measures.** A component's stock demand is its converted per-parent ratio times parent stock quantity. A slip's net weight is the sum of line unit weight times quantity rounded once to two places. The shipment sums weight times positive count without final rounding. Each stop's arrival adds travel seconds to the prior departure, then its delay adds minutes before the next leg. Numeric inspection averages exclude blank slots and use zero when none are filled (004, 045–048, 078–079, 099–100, 158–159).

**Approval and credit.** The posting clock, comparison of prior values and order status checks are shared (946–949). For rate checks, round the difference before comparing its absolute value to 0.01. An override role can allow a stopped rate change. For approval, work through user, role and global rules by basis, using the company fallback and maximum eligible threshold in 955–958. A delivery supplies item discounts to the approval calculation. A receipt supplies the company total. Credit exposure combines ledger balances with open orders and eligible standalone deliveries. Bypassing the order check still counts delivered value above billing (959–960).

**Partial allocations.** Putaway first consumes legacy serials in row order. It splits bundle entries sequentially, so two rows can receive parts of the same batch. Reuse of the original package depends on whether the operation is a preview (973–975). Installation separately excludes serials from submitted returns (980). Capacity checks sum signed warehouse movements before comparing them to available space (1005–1007).

**Invoice terms.** A single order must cover all items for automatic order terms. Deduct write-offs in both currencies and advances in the party account currency before splitting. Calculate installments from portions or retain fixed transaction payments. A copied schedule can be replaced if the template requires term allocation. The header deadline can accumulate successive terms, while each schedule term measures from its effective date (981–987). When combining tax rows, matching account and cost center determine which amounts to accumulate and which item tax details can be retained (966–967).

## Ledger postings

Amounts below are signed. A negative debit offsets a positive debit. Cancellation reverses the voucher's entries. Landed cost replay first reverses then rebuilds the source. The shared general ledger gate requires a submitted voucher plus perpetual stock or packed rows, company provisioning, or a fixed asset line (405).

| Event | Debit or inward side | Credit or outward side | Measure and reversal | Rules |
|---|---|---|---|---|
| Delivery | Target stock if present | Source stock | Signed ledger units. Return or cancellation changes movement order | 401–404 |
| Receipt | Accepted and rejected warehouses separately | Transit or supplier warehouse when applicable | Converted units with separate tracking packages. Cancellation reuses prior transit movement | 410–419 |
| Delivery accounting | Inventory for a positive change | Expense or target inventory | Signed stock value change rounded at account debit precision. A normal issue decreases inventory | 406 |
| Internal difference | Default expense | Transfer inventory | Signed residual above one precision unit in absolute value | 407 |
| Ordinary receipt | Warehouse inventory or capital account | Stock or asset received but not billed, or source inventory | Stock value change or asset base net value plus tax and landed cost. The inventory account follows the item when Company `enable_item_wise_inventory_account` is on. Rejections in transit have a separate gate | 293–302, 310 |
| Subcontract consumption | Included in received cost | Supplier warehouse stock | Supplied materials value, subject to the same-account exclusion | 298 |
| Invoice exchange | Company `exchange_gain_loss_account` | Receipt offset | Quantity times net rate times the invoice minus receipt exchange rate, rounded at base net amount precision | 303 |
| Landed cost | Included in inward value | Allocated expense accounts | Base and account-currency amounts with charge dimensions. Replay on cancellation | 124–131, 304, 420 |
| Invoice adjustment | Included in receipt valuation | Unbilled account | Signed invoice value difference | 306, 344–352 |
| Residual | Variance or expense account | Difference remaining from receipt pair | Rounded expected cost less posted value, adjusted for separate rejects | 307–308 |
| Valuation tax | Included in stock or asset value | Capitalized tax accounts | Signed share of item taxes with remainder to the final qualifying position. A nonzero valuation tax row without a cost center is refused | 312–314 |
| Optional expense pairs | Expense added to stock or purchase expense | Corresponding contra account | Rounded landed cost and separately rounded valuation excluding landed cost | 305, 315 |
| Nonstock service | Item expense | Provisional account | Base amount on receipt. Invoicing reverses eligible receipt quantities at receipt rate and exchange | 296, 370–385 |

Before posting receipt accounts, allocate landed charges separately by expense account and dimension combination (971–972). Distribute ledger amounts across effective cost centers using differences between rounded cumulative targets. Merge matching entries, filter company-currency zeros, then normalize debit and credit signs independently for each currency (976–979). For example, a negative debit normally increases credit. Equal negative sides first become equal positive amounts.

## Validations by document

**Shared controls.** Both transactions refresh linked orders before ledger movement (950–951). Check mandatory dimensions on stock rows, prior ledger use of draft packages, bundle company and source location, serial membership and batch eligibility (988–994). An expiry on the posting date is allowed. Equal transaction and stock units reset the factor to one. An unpermitted zero rate can produce a warning during update (995–996).

**Receipts.** Separate rejection from acceptance even if the rejection destination came from the header. A zero received quantity defaults to the sum of accepted and rejected quantities. Compare both sides at received quantity precision. Reject negative components outside returns, disabled or expired items and disallowed repeated reference combinations (1001–1004). Capture supplied stock, verify capital and provisional accounts and create any automatic assets before approval. Cancellation may delete automatic assets and movements. Purchases can also change the item's last purchase rate, including clearing it on cancellation without history (952–954, 961–965).

**Internal movement.** Resolve the represented company and counterpart before choosing the destination. A link on a company address can determine the party when multiple candidates exist (968–970). The same-company transfer path requires company currency. An internal receipt may share the source timestamp but cannot precede it. Compare total accepted units by source detail and code, replacing bundle parents by component references and rounding the allowance separately (997–1000).

* **Purchase Receipt (276–287, 338, 425–428).** A receipt cannot predate its referenced orders or post in the future. Enforce required orders except on returns and internal transfers, compare supplier, company, currency, project, unit and item, and reject disabled or fractional whole units. Check subcontracting receipt reuse, approvals, warehouse accounts, inspection identity and overbilling.
* **Delivery Note (187–204, 213).** Check complete reference pairs and prior values before delivery. Enforce configured order and rate requirements on nonreturns. Require stock warehouses, compatible projects and the original internal return destination. Check exposure and any override role before posting. A credit request above the rounded available balance fails. Refuse wrong quantity signs, negative rates unless allowed, and delivery above the linked quantity plus allowance (1034); a warehouse that differs from the reserved one (1035); an item that differs from the pick list row (1038); returned serial numbers recorded for another customer (1041); and, when reservation is enabled, serial numbers not reserved for an order line that requires them (1043).
* **Packing Slip (090–098, 943).** Require a draft note, positive quantities and matching draft source rows on that note. Reject inclusive case overlaps when the end is supplied. A falsy end becomes the start without that overlap query. Accumulated row quantities must stay within what is still unpacked. Restrict access by the company of the linked delivery.
* **Landed Cost Voucher (107–122, 127, 130).** Require references, matching child ownership, valid source status, company and cost centers, eligible accounts, required dimensions, consistent directions, adequate linked unsubmitted assets and sufficient unclaimed invoice value.
* **Quality Inspection and template (023–056, 425–428).** Enforce unique criteria, valid bounds or a formula, reference access, row compatibility, positive sample size and a result on every reading. Missing mandatory inspections warn on draft and block submission. Unsubmitted and unaccepted inspections have distinct policies. The later-inspection option skips the presence and status checks for purchase and sales documents but still checks the identity of links on nonreturns. A template acceptance range must be possible to satisfy and a formula row needs a formula (023–025).
* **Delivery Trip and Delivery Settings (059–069).** An attachment format must belong to Delivery Note. At trip submission require an active driver with licence valid through departure and reject draft notes. Check contacts, company and conflicting trip assignment even before submission.
* **Shipment and parcel template (001–014).** Require the selected party on each side and verify changed links. Reject repeated notes or unsubmitted notes. The end of the pickup window must be later than the start when both exist. Check the date against today on creation or change. Require positive weight, count at least one and nonnegative dimensions, while a parcel template needs every dimension and the weight above zero (014). Submission also requires parcels and positive goods value.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` | Defaults off and bypasses both requirements. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled. | [E-STK-RCPT-DLV-035](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-035) |
| Stock Settings `action_if_quality_inspection_is_not_submitted` | Defaults to Stop and controls link timing. The schema defaults `action_if_quality_inspection_is_not_submitted` to Stop. | [E-STK-RCPT-DLV-039](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-039) |
| Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` | Bypasses this restriction. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled. | [E-STK-RCPT-DLV-040](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-040) |
| Global Defaults `default_distance_unit` | Determines trip and leg distance units. The schema declares no explicit default for `default_distance_unit`. | [E-STK-RCPT-DLV-061](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-061) |
| Google Settings `api_key` | Enables directions. The schema declares no explicit default for `api_key`. | [E-STK-RCPT-DLV-076](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-076) |
| Delivery Settings `stop_delay` | Adds minutes after each stop. The schema declares no explicit default for `stop_delay`. | [E-STK-RCPT-DLV-078](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-078) |
| Delivery Settings `dispatch_template` | Chooses the email template. The schema declares no explicit default for `dispatch_template`. | [E-STK-RCPT-DLV-082](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-082) |
| Delivery Settings `send_with_attachment` | Enables the print and `dispatch_attachment` selects its format. The schema defaults `send_with_attachment` to disabled. The schema declares no explicit default for `dispatch_attachment`. | [E-STK-RCPT-DLV-084](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-084) |
| UOM `must_be_whole_number` | Forbids fractions. The schema defaults `must_be_whole_number` to disabled. | [E-STK-RCPT-DLV-092](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-092) |
| Company `enable_perpetual_inventory` | Defaults to off in the lookup for a missing flag. The schema defaults `enable_perpetual_inventory` to enabled. | [E-STK-RCPT-DLV-112](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-112) |
| Buying Settings `project_update_frequency` | Gates immediate refresh. The schema defaults `project_update_frequency` to Each Transaction. | [E-STK-RCPT-DLV-125](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-125) |
| Selling Settings `editable_bundle_item_rates` | Permits pricing from children. The schema defaults `editable_bundle_item_rates` to disabled. | [E-STK-RCPT-DLV-144](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-144) |
| Item `use_serial_no_wise_valuation` | Controls individual rates on serialized items. The schema defaults `use_serial_no_wise_valuation` to enabled. | [E-STK-RCPT-DLV-153](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-153) |
| Stock Settings `use_serial_batch_fields` | Selects legacy entry fields. The schema defaults `use_serial_batch_fields` to enabled. | [E-STK-RCPT-DLV-162](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-162) |
| Stock Settings `allow_to_edit_stock_uom_qty_for_sales` | Requests target precision. The schema defaults `allow_to_edit_stock_uom_qty_for_sales` to disabled. | [E-STK-RCPT-DLV-182](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-182) |
| Selling Settings `so_required` | Activates the order requirement. The schema declares no explicit default for `so_required`. | [E-STK-RCPT-DLV-187](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-187) |
| Selling Settings `maintain_same_sales_rate` | Requests price checks. The schema defaults `maintain_same_sales_rate` to disabled. | [E-STK-RCPT-DLV-192](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-192) |
| Customer Credit Limit `bypass_credit_limit_check` | Moves order exposure checks to delivery. The schema defaults `bypass_credit_limit_check` to disabled. | [E-STK-RCPT-DLV-200](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-200) |
| Accounts Settings `credit_controller` | Authorizes excess. The schema declares no explicit default for `credit_controller`. | [E-STK-RCPT-DLV-201](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-201) |
| Accounts Settings `automatically_fetch_payment_terms` | Selects automatic scheduling. The schema defaults `automatically_fetch_payment_terms` to disabled. | [E-STK-RCPT-DLV-244](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-244) |
| Company `default_warehouse_for_sales_return` | Supplies return warehouse. The schema declares no explicit default for `default_warehouse_for_sales_return`. | [E-STK-RCPT-DLV-250](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-250) |
| Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` | Requests rounding. The schema defaults `allow_to_edit_stock_uom_qty_for_purchase` to disabled. | [E-STK-RCPT-DLV-273](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-273) |
| Company `enable_provisional_accounting_for_non_stock_items` | Enables defaulting. The schema defaults `enable_provisional_accounting_for_non_stock_items` to disabled. | [E-STK-RCPT-DLV-283](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-283) |
| Buying Settings `maintain_same_rate` | Requests rate comparison. The schema defaults `maintain_same_rate` to disabled. | [E-STK-RCPT-DLV-284](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-284) |
| Buying Settings `po_required` | Gates the requirement. The schema declares no explicit default for `po_required`. | [E-STK-RCPT-DLV-285](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-285) |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Enables external rejection valuation. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled. | [E-STK-RCPT-DLV-293](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-293) |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Enables adjustment. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled. | [E-STK-RCPT-DLV-301](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-301) |
| Accounts Settings `book_stock_expense_gl_entries` | Enables stock expenses. The schema defaults `book_stock_expense_gl_entries` to disabled. | [E-STK-RCPT-DLV-305](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-305) |
| Accounts Settings `book_stock_expense_gl_entries` | Controls the pair. The schema defaults `book_stock_expense_gl_entries` to disabled. | [E-STK-RCPT-DLV-315](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-315) |
| Stock Settings `enable_stock_reservation` | And `auto_reserve_stock_for_sales_order_on_purchase` must both be enabled. The schema defaults `enable_stock_reservation` to disabled. The schema defaults `auto_reserve_stock_for_sales_order_on_purchase` to disabled. | [E-STK-RCPT-DLV-319](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-319) |
| Stock Settings `enable_stock_reservation` | Gates plan allocation. The schema defaults `enable_stock_reservation` to disabled. | [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320) |
| Production Plan `reserve_stock` | Opts into reservation. The schema defaults `reserve_stock` to disabled. | [E-STK-RCPT-DLV-323](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-323) |
| Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` | Suppresses this netting. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled. | [E-STK-RCPT-DLV-331](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-331) |
| Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` | Selects quantity mode. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled. | [E-STK-RCPT-DLV-336](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-336) |
| Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` | Includes rejects. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled. | [E-STK-RCPT-DLV-336](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-336) |
| Accounts Settings `over_billing_allowance` | Sets threshold and `role_allowed_to_over_bill` permits exceptions. The schema declares no explicit default for `over_billing_allowance`. The schema declares no explicit default for `role_allowed_to_over_bill`. | [E-STK-RCPT-DLV-338](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-338) |
| Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` | Activates repricing. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled. | [E-STK-RCPT-DLV-349](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-349) |
| Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` | Switches basis. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled. | [E-STK-RCPT-DLV-356](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-356) |
| Buying Settings `maintain_same_rate` | Controls draft rate editing. The schema defaults `maintain_same_rate` to disabled. | [E-STK-RCPT-DLV-387](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-387) |
| Company `sample_retention_warehouse` | Determines retained stock. The schema declares no explicit default for `sample_retention_warehouse`. | [E-STK-RCPT-DLV-392](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-392) |
| System Settings `currency_precision` | And `use_number_format_from_currency` control monetary decimal places. The `float_precision` default governs other numeric fields. The schema declares no explicit default for `currency_precision`. The schema defaults `use_number_format_from_currency` to disabled. The schema declares no explicit default for `float_precision`. | [E-STK-RCPT-DLV-394](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-394) |
| System Settings `rounding_method` | Selects the algorithm when no override is passed. The schema defaults `rounding_method` to Banker's Rounding (legacy). | [E-STK-RCPT-DLV-395](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-395) |
| Company `enable_provisional_accounting_for_non_stock_items` | Allows accounting even without a stock map. The schema defaults `enable_provisional_accounting_for_non_stock_items` to disabled. | [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405) |
| Company `default_expense_account` | Absorbs internal transfer rounding differences. The schema declares no explicit default for `default_expense_account`. | [E-STK-RCPT-DLV-407](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-407) |
| Stock Reposting Settings `item_based_reposting` | Switches from voucher to item scheduling. The schema defaults `item_based_reposting` to enabled. | [E-STK-RCPT-DLV-408](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-408) |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Enables value outside transit. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled. | [E-STK-RCPT-DLV-418](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-418) |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Can enable rejected quantity as the fallback weight. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled. | [E-STK-RCPT-DLV-423](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-423) |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Controls the rejected base fallback. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled. | [E-STK-RCPT-DLV-424](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-424) |
| Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` | Permits later inspection. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled. | [E-STK-RCPT-DLV-425](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-425) |
| Stock Settings `action_if_quality_inspection_is_not_submitted` | Chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_not_submitted` to Stop. | [E-STK-RCPT-DLV-427](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-427) |
| Stock Settings `action_if_quality_inspection_is_rejected` | Chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_rejected` to Stop. | [E-STK-RCPT-DLV-428](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-428) |
| Buying Settings and Selling Settings `maintain_same_rate_action` | And `role_to_override_stop_action` govern the respective purchase and sale checks. The schema defaults `maintain_same_rate_action` to Stop. The schema declares no explicit default for `role_to_override_stop_action`. | [E-STK-RCPT-DLV-948](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-948) |
| Asset Category `enable_cwip_accounting` | Activates the capital work account check. The schema defaults `enable_cwip_accounting` to disabled. | [E-STK-RCPT-DLV-953](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-953) |
| Item `auto_create_assets` | And `is_grouped_asset` decide whether and how to create assets. The schema defaults `auto_create_assets` to disabled. The schema defaults `is_grouped_asset` to disabled. | [E-STK-RCPT-DLV-961](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-961) |
| Buying Settings `disable_last_purchase_rate` | Suppresses the item price write. The schema defaults `disable_last_purchase_rate` to disabled. | [E-STK-RCPT-DLV-964](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-964) |
| Accounts Settings `automatically_fetch_payment_terms` | Allows order schedules to take priority. The schema defaults `automatically_fetch_payment_terms` to disabled. | [E-STK-RCPT-DLV-983](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-983) |
| Stock Settings `over_delivery_receipt_allowance` | Extends the limit when nonzero. The schema declares no explicit default for `over_delivery_receipt_allowance`. | [E-STK-RCPT-DLV-1000](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1000) |
| Buying Settings `allow_multiple_items` | Permits repeated combinations when enabled. The schema defaults `allow_multiple_items` to disabled. | [E-STK-RCPT-DLV-1004](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-1004) |

| Selling Settings `allow_negative_rates_for_items` | When off, a Delivery Note row with a negative rate is refused. | [E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034) |
| Stock Settings `role_allowed_to_over_deliver_receive` | Holders get a warning instead of a refusal when delivering above the allowance. | [E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034) |
| Stock Settings `over_delivery_receipt_allowance` and the Item field of the same name | Percentage a delivery may exceed the linked quantity; the Item value wins when nonzero. | [E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034) |
| Stock Settings `enable_stock_reservation` | Turns on the reserved serial number check on Delivery Note submission. | [E-STK-RCPT-DLV-1043](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1043) |
| Stock Settings `auto_create_serial_and_batch_bundle_for_outward` | Picks a serial and batch package automatically for rows without serial or batch text. | [E-STK-RCPT-DLV-1046](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1046) |
| Company `enable_item_wise_inventory_account` | Takes the inventory account from the item instead of the warehouse. | [E-STK-RCPT-DLV-299](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-299) |
| System setting `apply_strict_user_permissions` | Moves the mapper's create permission check from before mapping to the finished document. | [E-STK-RCPT-DLV-1048](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1048) |
| Accounts Settings `allow_stale` and `stale_days`; Currency Exchange Settings `disabled` | Limit the age of a stored exchange rate and turn off the external source. | [E-STK-RCPT-DLV-114](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-114) |

## Scheduled and background work

The extracted hooks register no scheduled method, document callback or override implemented inside this package. The framework invokes document controllers and the explicit form actions. Hooks outside the package add the terms validation step after the receipt and delivery controllers (945), company restrictions on Packing Slip (943), and the customer Shipments routes and website permission for Delivery Note (944). The portal name can otherwise be confused with the carrier Shipment document.

Future reposts are event-driven. Cancellation without voucher stock history exits early. Otherwise cancellation forces work. Other requests test for later stock movements or repeated withdrawals using queues. Item mode can skip standard-cost items without a later qualifying reconciliation. A forced submission with no eligible pair can still require accounting. Repost records bypass permission and link checks (408, 936–940). Route optimization and customer notification require explicit calls (077–089).

Bulk creation from the Delivery Note list runs as bulk transaction processing. Each draft is inserted with validation and mandatory checks switched off, and one failure is logged and rolled back without stopping the others (271, 1049).

## Callable methods

The table uses the callable's local name. Each API rule's trigger supplies the full module path. A mapping that returns a draft does not imply that the target has been submitted.

| Method | Purpose | Rules |
|---|---|---|
| `make_sales_invoice` | Create a draft invoice for selected quantities still billable and consider reservations in the target draft. | [E-STK-RCPT-DLV-240](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-240), [E-STK-RCPT-DLV-242](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-242), [E-STK-RCPT-DLV-244](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-244), [E-STK-RCPT-DLV-981](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-981), [E-STK-RCPT-DLV-982](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-982), [E-STK-RCPT-DLV-983](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-983), [E-STK-RCPT-DLV-984](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-984), [E-STK-RCPT-DLV-985](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-985), [E-STK-RCPT-DLV-986](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-986), [E-STK-RCPT-DLV-987](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-987) |
| `make_delivery_trip` | Append a stop to a trip, preferring the shipping address. | [E-STK-RCPT-DLV-245](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-245) |
| `make_installation_note` | Map uninstalled quantities and serials after returns. | [E-STK-RCPT-DLV-246](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-246) |
| `make_packing_slip` | Populate remaining ordinary and component quantities on a draft slip. | [E-STK-RCPT-DLV-247](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-247) |
| `make_shipment` | Build shipment parties and declared value from a submitted ordinary note. | [E-STK-RCPT-DLV-248](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-248), [E-STK-RCPT-DLV-249](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-249) |
| `make_sales_return` | Create a linked delivery return, preserving stock unit precision and remaining tracking data. | [E-STK-RCPT-DLV-250](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-250), [E-STK-RCPT-DLV-251](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-251), [E-STK-RCPT-DLV-252](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-252), [E-STK-RCPT-DLV-253](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-253) |
| `update_delivery_note_status` | Apply a status change with submit permission. | [E-STK-RCPT-DLV-254](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-254) |
| `make_inter_company_purchase_receipt` | Map the outstanding internal delivery to a purchase receipt. | [E-STK-RCPT-DLV-255](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-255) |
| `DeliveryTrip.process_route` | Calculate directions, optionally reorder unlocked stops, assign arrival estimates and save. | [E-STK-RCPT-DLV-077](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-077), [E-STK-RCPT-DLV-078](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-078), [E-STK-RCPT-DLV-079](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-079) |
| `get_contact_and_address` | Find a customer's preferred linked contact and address. | [E-STK-RCPT-DLV-080](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-080) |
| `get_contact_display` | Resolve a stop's contact display. | [E-STK-RCPT-DLV-081](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-081) |
| `notify_customers` | Check access and submission, send rendered messages and report recipients. | [E-STK-RCPT-DLV-082](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-082), [E-STK-RCPT-DLV-083](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-083) |
| `get_driver_email` | Resolve the driver's user or a permitted employee email. | [E-STK-RCPT-DLV-085](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-085) |
| `LandedCostVoucher.get_items_from_purchase_receipts` | Replace landed items from eligible referenced documents. | [E-STK-RCPT-DLV-103](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-103) |
| `LandedCostVoucher.get_receipt_document_details` | Fetch a permitted source summary and value. | [E-STK-RCPT-DLV-123](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-123) |
| `LandedCostVoucher.get_vendor_invoice_amount` | Read remaining eligible vendor invoice value. | [E-STK-RCPT-DLV-132](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-132) |
| `get_vendor_invoices` | Search permission-visible eligible vendor invoices. | [E-STK-RCPT-DLV-136](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-136) |
| `get_items_from_product_bundle` | Expand a product into component item details using the requested quantity. | [E-STK-RCPT-DLV-177](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-177) |
| `item_details` | Search permitted item details restricted to a delivery. | [E-STK-RCPT-DLV-101](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-101) |
| `make_purchase_invoice` | Create a draft purchase invoice from remaining selected receipt quantities. | [E-STK-RCPT-DLV-354](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-354), [E-STK-RCPT-DLV-357](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-357) |
| `make_purchase_return_against_rejected_warehouse` | Return remaining rejected stock as ordinary negative quantity from its warehouse. | [E-STK-RCPT-DLV-361](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-361) |
| `make_purchase_return` | Return outstanding quantities with warehouse-aware unit handling. | [E-STK-RCPT-DLV-362](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-362), [E-STK-RCPT-DLV-363](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-363) |
| `update_purchase_receipt_status` | Change a submitted receipt's status with submit permission. | [E-STK-RCPT-DLV-364](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-364) |
| `make_stock_entry` | Build a material transfer and recover batch and serial information. | [E-STK-RCPT-DLV-365](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-365) |
| `make_inter_company_delivery_note` | Create an internal delivery from receipt quantities after accepted returns. | [E-STK-RCPT-DLV-367](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-367) |
| `make_lcv` | Initialize an unsaved landed cost voucher from a receipt or invoice. | [E-STK-RCPT-DLV-369](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-369) |
| `QualityInspection.get_item_specification_details` | Load inspection criteria and parameter groups. | [E-STK-RCPT-DLV-037](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-037) |
| `QualityInspection.get_quality_inspection_template` | Resolve a BOM or item template and populate readings. | [E-STK-RCPT-DLV-038](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-038) |
| `item_query` | Find eligible transaction, stock entry or job card items. | [E-STK-RCPT-DLV-049](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-049), [E-STK-RCPT-DLV-050](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-050), [E-STK-RCPT-DLV-051](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-051) |
| `quality_inspection_query` | Find inspections by item and compatible reference and row. | [E-STK-RCPT-DLV-052](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-052) |
| `make_quality_inspection` | Map a submitted bill of materials to an inspection. | [E-STK-RCPT-DLV-053](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-053) |
| `get_address_name` | Select a shipping address for a permitted party. | [E-STK-RCPT-DLV-011](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-011) |
| `get_contact_name` | Select a primary or first linked contact. | [E-STK-RCPT-DLV-012](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-012) |
| `get_company_contact` | Read user contact data with shipment write rights. | [E-STK-RCPT-DLV-013](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-013) |

## India-specific behaviour

The receipt's regional accounting hook leaves the ledger list unchanged by default. The separate India Compliance application overrides it with its handling of ineligible input tax credit; that behaviour is described by rule [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) (292, 368). Cancellation also runs a regional e-invoice hook that does nothing by default (290), and the valuation flow has a regional extension point (424). No India-only computation is implemented inside this package.

## Reports

There is no standalone report definition in the checklist. The receipt and delivery lists use transaction status indicators and filters, while form dashboards navigate to related documents. The Shipments portal lists Delivery Notes. These views do not introduce a separate report calculation (270–271, 393, 944).

## Porting notes

* Make validation, approval, row writebacks and ledger creation one consistent operation. Preserve previous snapshots for manual goods value detection, changed links, field propagation, edited readings and charge claims. A direct database update can bypass normal validation and leave a loaded object stale (007–010, 045, 071–074, 105, 126, 189, 280, 330).
* Keep the locks on shipment notes at submission, on trip assignment, on competing vendor claims and on later stock activity. The future lookup bypasses request caching and uses a database-specific lock. Preserve timestamp and creation tie breaks. Grouped stock queries, per-row lookups and re-reading vouchers during replay are performance-sensitive (009, 068, 127, 129, 937–940).
* Preserve null versus empty references. For example, order-only amount and quantity pools have different receipt link filters (334, 343, 351). Treat returned units, direct credits and order-only billing as different sets. An invoice that moves stock has different eligibility across those queries.
* Treat browser search filters, list actions and inherited server validation separately. The form can suppress a button even though the mapped service has a different gate. Keep role-based access, company permission filters and portal user checks independent (015–022, 057–060, 086–089, 102, 140–142, 263–271, 386–393, 943–944).
* Preserve legacy serial fields alongside package links. Revaluing or cancelling an internal transfer can require historical packages and exact original quantities. Avoid deriving them from today's rounded balances (190, 250–253, 366, 410–419, 941–942).
* Formula evaluation, template rendering, notification delivery and map directions cross trust or service boundaries. Preserve the restricted expression context, separate permission checks and failure handling. Do not infer success from the presence of an address or an email field (047–048, 076–085, 945).
* Decide which framework behaviours to keep. Mapping checks read on the source and create on the target (1048). Bulk drafts skip validation (1049). The status method does not restrict the status text (254). The Job Card inspection link is written without checking its owner (042). Over-delivery is checked after the linked rows were updated, so it depends on the transaction rolling back (1034).

## Open questions

- [E-STK-RCPT-DLV-022](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-022) — The row `grand_total` is read-only with no fetch expression, so which action sets it in the browser and fires this handler is not shown here.
- [E-STK-RCPT-DLV-140](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-140) — The voucher handler for `amount` and the row handler that refreshes `base_amount` react to the same change; their order is decided by the framework, so the total may be computed before the new base amount is written.
- [E-STK-RCPT-DLV-174](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-174) — Which price-list record wins competing external pricing rules?
- [E-STK-RCPT-DLV-177](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-177) — Which additional fields are populated by the shared item detail service?
- [E-STK-RCPT-DLV-188](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-188) — Which additional constraints do inherited selling, reservation and capacity handlers impose?
- [E-STK-RCPT-DLV-198](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-198) — How do shared stock and selling controllers allocate valuation differences and negative stock?
- [E-STK-RCPT-DLV-287](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-287) — Whether an application outside the repository calls these two methods.
- [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289) — How do inherited stock routines apportion serial and batch movements on backdating?
- [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310) — Whether a row with accepted quantity, no accepted value and a valued rejection can occur and leave the voucher unbalanced.
- [E-STK-RCPT-DLV-311](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-311) — Whether an application outside the repository calls this method.
- [E-STK-RCPT-DLV-325](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-325) — If rows without a rejected warehouse store a database null, a NOT IN list containing null would match no rows in standard SQL; whether empty values are stored as null or empty text, and how the query builder renders them, was not established.
- [E-STK-RCPT-DLV-387](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-387) — Whether the framework applies this grid property per row or per column beyond what this call shows is not established from these sources.
- [E-STK-RCPT-DLV-489](/kb/rules/e-stk-rcpt-dlv-5/#e-stk-rcpt-dlv-489), 490, 491, 492, 493, 537, 751, 752, 753, 803 — How the framework applies a true or false collapsible-section expression is not part of these sources.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-stk-rcpt-dlv-1/) | E-STK-RCPT-DLV-001 to E-STK-RCPT-DLV-1018 |
| [Part 2](/kb/rules/e-stk-rcpt-dlv-2/) | E-STK-RCPT-DLV-1019 to E-STK-RCPT-DLV-185 |
| [Part 3](/kb/rules/e-stk-rcpt-dlv-3/) | E-STK-RCPT-DLV-186 to E-STK-RCPT-DLV-306 |
| [Part 4](/kb/rules/e-stk-rcpt-dlv-4/) | E-STK-RCPT-DLV-307 to E-STK-RCPT-DLV-426 |
| [Part 5](/kb/rules/e-stk-rcpt-dlv-5/) | E-STK-RCPT-DLV-427 to E-STK-RCPT-DLV-546 |
| [Part 6](/kb/rules/e-stk-rcpt-dlv-6/) | E-STK-RCPT-DLV-547 to E-STK-RCPT-DLV-666 |
| [Part 7](/kb/rules/e-stk-rcpt-dlv-7/) | E-STK-RCPT-DLV-667 to E-STK-RCPT-DLV-786 |
| [Part 8](/kb/rules/e-stk-rcpt-dlv-8/) | E-STK-RCPT-DLV-787 to E-STK-RCPT-DLV-906 |
| [Part 9](/kb/rules/e-stk-rcpt-dlv-9/) | E-STK-RCPT-DLV-907 to E-STK-RCPT-DLV-999 |
