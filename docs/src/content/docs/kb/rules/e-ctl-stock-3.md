---
title: "E-CTL-STOCK: rules 241 to 361"
description: "Rule catalogue for Stock and subcontracting controllers, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Stock and subcontracting controllers](/kb/inventory/e-ctl-stock/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-stock-241"></a>

### E-CTL-STOCK-241 · Eligible transfer order

`data-model` · trigger `called-by:SubcontractingController.get_transfer_keys` · applies to Subcontracting transactions · confidence high

Take available keys sharing raw material and order. Put the exact finished good key first when present, followed by all other matching keys in map order.

**Conditions**

- Material and order must both match. Exact finished item matching determines priority.

**Evidence** [subcontracting_controller.py L930–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L930-L934) `SubcontractingController.get_transfer_keys`

---

<a id="e-ctl-stock-242"></a>

### E-CTL-STOCK-242 · Allocate prior consumption to order lines

`calculation` · trigger `called-by:SubcontractingController.set_qty_left_on_order_rows` · applies to Subcontracting transactions · confidence high

Use the positive part of original transfer less remaining balance as consumption. In map order take at most each detail's positive sent quantity and subtract it from that detail and remaining consumption. Negative sent balances remain negative. Round overall and batch balances at Stock Entry Detail transfer precision after allocation.

**Formula**

Line balance = sent − min(remaining consumption, max(sent, zero)).

**Evidence** [subcontracting_controller.py L936–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L936-L950) `SubcontractingController.set_qty_left_on_order_rows`

---

<a id="e-ctl-stock-243"></a>

### E-CTL-STOCK-243 · Build supplier availability

`calculation` · trigger `called-by:SubcontractingController.get_available_materials` · applies to Subcontracting transactions · confidence high

Read transfers and, when voucher numbers exist, inward tracking data with subcontracted item identification. Group by raw material, main item and mapped order. Retain first transfer details and initialize serials and batch balances. Sum signed quantity both overall and by mapped raw material detail. Join submitted uncancelled Inward or Outward bundles with children by bundle name for these voucher numbers, requiring the child outward flag to be zero. Order by bundle posting timestamp. Group by bundle item, subcontracted item read from Stock Entry Detail, warehouse and voucher number, appending serials and summing quantities by batch. Each serial also replaces the first retained row quantity with the signed serial count, negative for Outward.

**Conditions**

- At least one subcontracting order was collected.

**Formula**

Available before consumption = sum of signed transfers for each key.

**Evidence** [subcontracting_controller.py L960–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L960-L998) `SubcontractingController.get_available_materials`; [serial_and_batch_bundle.py L4110–4142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4110-L4142) `get_voucher_wise_serial_batch_from_bundle`; [serial_and_batch_bundle.py L4239–4290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4239-L4290) `get_ledgers_from_serial_batch_bundle`

---

<a id="e-ctl-stock-244"></a>

### E-CTL-STOCK-244 · Apply transfer tracking

`state` · trigger `called-by:SubcontractingController.get_available_materials` · applies to Subcontracting transactions · confidence high

While supplier availability is built, each transfer row adds its tracking to its group. Serial text is split and matched to stored Serial No names; a normal transfer appends the serials not already listed, keeping order, and a return removes them. A row batch number adds the signed row quantity to that batch. Only when the row has neither serial nor batch text is the bundle data used, looked up by raw material, main item, target warehouse and voucher. Its serials are applied the same way and then cleared so they are applied once. For each batch, the absolute bundle quantity is added for a transfer or subtracted for a return, and is subtracted from the cached bundle figure. A row with an original item is recorded as a substitution.

**Conditions**

- A bundle contributes only if direct serial and batch fields are both absent and bundle data exists.

**Edge cases**

- An initially negative cached batch value becomes more negative after that subtraction.

**Evidence** [subcontracting_controller.py L1000–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1000-L1023) `SubcontractingController.get_available_materials`; [subcontracting_controller.py L1980–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1980-L1988) `update_serial_nos_at_supplier`

---

<a id="e-ctl-stock-245"></a>

### E-CTL-STOCK-245 · Snapshot transfers before consumption

`state` · trigger `called-by:SubcontractingController.get_available_materials, from the material rebuild, the order consumption refresh, the return-of-materials mapping and SubcontractingOrder.get_raw_material_qty_at_supplier` · applies to Subcontracting transactions · confidence high

Deep-copy availability before deducting receipt usage. In the old flow apply Purchase Receipt then Purchase Invoice usage, otherwise Subcontracting Receipt. Finally distribute remaining quantities to order rows. Without linked orders exit before loading transfers. Otherwise for each transfer group start with the positive part of sent less available. In detail map order subtract the lesser of that remainder and positive sent units from both. Round the final overall and each batch balance at Stock Entry Detail transfer quantity precision. Leave the detail remainders unrounded.

**Conditions**

- The old subcontracting flag selects purchase receipts and invoices. Otherwise use subcontracting receipts.
- At least one linked order is required.

**Settings**

- The `is_old_subcontracting_flow` flag selects the two-document path.

**Edge cases**

- With no linked orders nothing is loaded and every balance stays empty.

**Evidence** [subcontracting_controller.py L1025–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1025-L1031) `SubcontractingController.get_available_materials`; [subcontracting_controller.py L952–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L952-L963) `SubcontractingController.get_available_materials`; [subcontracting_controller.py L936–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L936-L950) `SubcontractingController.set_qty_left_on_order_rows`; [subcontracting_controller.py L2292–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2292-L2295) `get_materials_from_supplier`; [subcontracting_order.py L510–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L510-L518) `SubcontractingOrder.get_raw_material_qty_at_supplier`; [subcontracting_controller.py L1733–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1733-L1734) `SubcontractingController.set_consumed_qty_in_subcontract_order`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-246"></a>

### E-CTL-STOCK-246 · Rebuild unchanged materials

`state` · trigger `called-by:SubcontractingController.__remove_changed_rows` · applies to Subcontracting transactions · confidence high

Empty the working material table and scan previous supplied items. Force-delete any linked bundle for changed references and omit those rows. Skip references no longer current. Append surviving rows to supplied items with consecutive indices from one. Without changes preserve the table.

**Conditions**

- Changed reference names exist.

**Steps**

1. Empty the working table only after identifying changes.
2. Delete bundles for changed references and drop obsolete rows.
3. Renumber and append the retained supplied rows.

**Evidence** [subcontracting_controller.py L1033–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1033-L1050) `SubcontractingController.__remove_changed_rows`; [subcontracting_controller.py L1052–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1052-L1054) `SubcontractingController.__remove_serial_and_batch_bundle`

---

<a id="e-ctl-stock-247"></a>

### E-CTL-STOCK-247 · Read bill components

`calculation` · trigger `called-by:material rebuild, phantom expansion and Subcontracting Receipt required raw material calculation` · applies to Subcontracting transactions · confidence high

The raw materials of a finished row come from its bill of materials: BOM Item rows, or BOM Explosion Item rows when exploded items are requested. Only submitted rows of that bill that are not supplier sourced are read, in index order, and only if the bill item is the row item or, for a variant, its template. The per-unit requirement is the row stock quantity divided by the bill quantity, and each row carries item code, bill detail name, stock unit, source warehouse as reserve warehouse, description and item name. Ordinary rows take base rate divided by conversion factor as rate and also carry the phantom flag, child bill and operation links; exploded rows take their stored rate. Only ordinary rows with a Job Card are narrowed to the materials of that card, and only when the bill is the one of the card Work Order ([E-CTL-STOCK-249](/kb/rules/e-ctl-stock-3/#e-ctl-stock-249)).

**Conditions**

- Select submitted children of the specified applicable BOM that are not supplier sourced.
- Operation filtering requires ordinary rows, a Job Card and its Work Order BOM matching the selected bill.

**Formula**

Consumption per unit = stock quantity / BOM quantity. Ordinary rate = base rate / conversion factor.

**Evidence** [subcontracting_controller.py L1056–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1056-L1100) `SubcontractingController._get_materials_from_bom`; [subcontracting_bom.py L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L122-L125) `get_applicable_bom_items`; [subcontracting_controller.py L1119–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1119-L1125) `SubcontractingController.get_job_card_materials`; [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard.is_own_material`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-248"></a>

### E-CTL-STOCK-248 · Expand phantom components

`calculation` · trigger `called-by:SubcontractingController._get_materials_from_bom` · applies to Subcontracting transactions · confidence high

Recursively read its bill with the same explosion choice but without passing the job card. Multiply each child requirement by the phantom's per-unit requirement, append the children and remove the phantom rows after traversal. Preserve other rows.

**Conditions**

- A material is marked phantom.

**Porting notes**

- No local cycle check protects recursive expansion.

**Formula**

Effective child requirement = child requirement × phantom requirement.

**Evidence** [subcontracting_controller.py L1102–1117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1102-L1117) `SubcontractingController._get_materials_from_bom`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-249"></a>

### E-CTL-STOCK-249 · Job Card material scope

`data-model` · trigger `called-by:SubcontractingController.get_job_card_materials` · applies to Subcontracting transactions · confidence high

Load the cached card. If its Work Order BOM differs, retain all materials. With a matching bill keep only rows the card classifies as its own. When both operation row identifiers are populated compare them as integers, otherwise compare operation names.

**Conditions**

- The caller supplies a Job Card.

**Evidence** [subcontracting_controller.py L1119–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1119-L1125) `SubcontractingController.get_job_card_materials`; [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard.is_own_material`

---

<a id="e-ctl-stock-250"></a>

### E-CTL-STOCK-250 · Material warehouse hierarchy

`defaulting` · trigger `called-by:SubcontractingController.__update_reserve_warehouse` · applies to Subcontracting transactions · confidence high

On such orders prefer header reserve warehouse, then the job card and raw item mapping, then the finished item warehouse. Otherwise assign the customer warehouse only for a customer-provided raw material and a populated customer warehouse. Leave other rows alone.

**Conditions**

- The voucher is the mapped order type other than Subcontracting Inward Order, or the alternative customer material branch qualifies.

**Evidence** [subcontracting_controller.py L1127–1140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1127-L1140) `SubcontractingController.__update_reserve_warehouse`

---

<a id="e-ctl-stock-251"></a>

### E-CTL-STOCK-251 · Apply alternative transfer data

`defaulting` · trigger `called-by:SubcontractingController.__set_alternative_item` · applies to Subcontracting transactions · confidence high

When a bill material code has a recorded substitution, the whole recorded Stock Entry transfer row is copied over the bill row. This replaces the material code with the substitute and also brings the transfer values such as name, units, quantity, rate, serial and batch data, bundle and warehouses. It happens after the main item and warehouse defaults are set. A code with no substitution keeps its bill values.

**Conditions**

- Alternative details exist for this bill material code.

**Edge cases**

- Substitutions are recorded only when the transfer query selects the original item, which it does under BOM backflushing.
- The conversion factor is afterwards reset from the finished row when the material row is added.

**Evidence** [subcontracting_controller.py L1142–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1142-L1144) `SubcontractingController.__set_alternative_item`; [subcontracting_controller.py L747–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L747-L794) `SubcontractingController.__get_transferred_items`; [subcontracting_controller.py L1525–1528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1525-L1528) `SubcontractingController.__set_supplied_or_received_items`; [subcontracting_controller.py L1216–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1216-L1216) `SubcontractingController.__add_supplied_or_received_item`

---

<a id="e-ctl-stock-252"></a>

### E-CTL-STOCK-252 · Prepare a material bundle

`defaulting` · trigger `called-by:SubcontractingController.__set_serial_and_batch_bundle` · applies to Subcontracting transactions · confidence high

Prefer serial picks over batch picks. Request an unsubmitted Subcontracting Receipt bundle for the company, raw material, supplier warehouse, signed quantity and combined posting time. Positive quantity means Outward and everything else Inward. Return the name or no value when eligibility fails.

**Conditions**

- Availability for the raw material, finished item and order exists and contains serials or batches.

**Evidence** [subcontracting_controller.py L1146–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1146-L1180) `SubcontractingController.__set_serial_and_batch_bundle`

---

<a id="e-ctl-stock-253"></a>

### E-CTL-STOCK-253 · Select supplier batches

`calculation` · trigger `called-by:SubcontractingController.__get_batch_nos_for_bundle` · applies to Subcontracting transactions · confidence high

Walk available batches in map order. Take up to the remaining requirement from each and reduce both demand and available batch balance by the unrounded take. Return only positive allocations without requiring full coverage.

**Conditions**

- Requested quantity is positive and a batch rounds positive at supplied consumption precision.

**Formula**

Batch take = min(remaining demand, available batch quantity).

**Evidence** [subcontracting_controller.py L1182–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1182-L1202) `SubcontractingController.__get_batch_nos_for_bundle`

---

<a id="e-ctl-stock-254"></a>

### E-CTL-STOCK-254 · Select bundle serials

`defaulting` · trigger `called-by:SubcontractingController.__get_serial_nos_for_bundle` · applies to Subcontracting transactions · confidence high

Sort available serial identifiers and take the prefix ending before the integer quantity index. Remove each selected identifier from availability and return them in sorted order. A negative end index counts back from the end.

**Conditions**

- The caller supplies a material availability key with a serial list.

**Evidence** [subcontracting_controller.py L1204–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1204-L1213) `SubcontractingController.__get_serial_nos_for_bundle`

---

<a id="e-ctl-stock-255"></a>

### E-CTL-STOCK-255 · Merge inward requirements

`calculation` · trigger `called-by:SubcontractingController.__add_supplied_or_received_item` · applies to Subcontracting transactions · confidence high

Copy the finished row conversion factor into material details and remove rate for the inward model. Add quantity to the first matching inward requirement at its required quantity precision and stop. Without a match proceed to row creation.

**Conditions**

- For an inward order an existing material row has the same finished row reference and raw material code.

**Formula**

Requirement = round(previous required quantity + quantity, required precision).

**Evidence** [subcontracting_controller.py L1215–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1215-L1233) `SubcontractingController.__add_supplied_or_received_item`

---

<a id="e-ctl-stock-256"></a>

### E-CTL-STOCK-256 · New order material

`calculation` · trigger `called-by:SubcontractingController.__add_supplied_or_received_item` · applies to Subcontracting transactions · confidence high

Clear a truthy generic quantity to zero and link the finished row. Round required quantity to its field precision. Except on inward orders compute amount from rounded requirement and original rate, rounding to amount precision, then round rate at rate precision.

**Conditions**

- A new material is appended and the voucher matches its mapped order type.

**Formula**

Amount = round(rounded required quantity × unrounded rate, amount precision).

**Evidence** [subcontracting_controller.py L1234–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1234-L1247) `SubcontractingController.__add_supplied_or_received_item`

---

<a id="e-ctl-stock-257"></a>

### E-CTL-STOCK-257 · New receipt material

`defaulting` · trigger `called-by:SubcontractingController.__add_supplied_or_received_item` · applies to Subcontracting transactions · confidence high

Clear any truthy generic quantity and reference the finished row. Round consumption and bill requirement or fallback quantity at their respective precisions. Clear the bundle and copy the order link. If the original receipt row and material key occurs in return identities, split it through return allocation and exit. Otherwise when direct fields are enabled set the flag and populate batches unless `reset_raw_materials` is set. Direct fields default on. Return identity membership takes precedence even with an empty list, so the material can be removed without replacement.

**Conditions**

- A newly appended material belongs to a nonorder document.

**Steps**

1. Link the output and set both quantities at their respective precisions.
2. Reset the bundle and assign the order link.
3. Process return identities before direct field defaults.

**Settings**

- Stock Settings `use_serial_batch_fields` enables direct allocation.

**Evidence** [subcontracting_controller.py L1234–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1234-L1243) `SubcontractingController.__add_supplied_or_received_item`; [subcontracting_controller.py L1248–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1248-L1264) `SubcontractingController.__add_supplied_or_received_item`; [stock_settings.json L411–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L415) `<module>`; [subcontracting_controller.py L458–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L458-L471) `SubcontractingController.set_serial_batch_for_return`; [subcontracting_controller.py L443–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L443-L445) `SubcontractingController.set_serial_batch_for_return`

---

<a id="e-ctl-stock-258"></a>

### E-CTL-STOCK-258 · Receipt material pricing route

`automation` · trigger `called-by:SubcontractingController.__add_supplied_or_received_item` · applies to Subcontracting transactions · confidence high

With direct fields off create a bundle from consumed quantity and set the row's incoming rate. With direct fields on and BOM backflushing update supplied rates then select tracking across the table. Direct transfer mode skips both branches here. A linked return identity allocation exits before this branch. Rate selection and table tracking themselves skip returns.

**Conditions**

- Processing reaches the Subcontracting Receipt branch after material creation.

**Steps**

1. In bundle mode prepare tracking before assigning the rate.
2. In direct BOM mode refresh rates before selecting tracking across the table.

**Settings**

- Stock Settings `use_serial_batch_fields` selects direct tracking.

**Evidence** [subcontracting_controller.py L1241–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1241-L1241) `SubcontractingController.__add_supplied_or_received_item`; [subcontracting_controller.py L1266–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1266-L1275) `SubcontractingController.__add_supplied_or_received_item`; [subcontracting_controller.py L1256–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1256-L1264) `SubcontractingController.__add_supplied_or_received_item`; [subcontracting_controller.py L1281–1282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1281-L1282) `SubcontractingController.set_batch_for_supplied_items`; [subcontracting_controller.py L1365–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1365-L1368) `SubcontractingController.set_rate_for_supplied_items`

---

<a id="e-ctl-stock-259"></a>

### E-CTL-STOCK-259 · Automatic supplier serials

`defaulting` · trigger `called-by:SubcontractingController.set_batch_for_supplied_items` · applies to Subcontracting transactions · confidence high

Request available serials by material, supplier warehouse, posting date and time and consumed quantity, excluding serials already used in supplied items. Join results in returned order with newlines. An empty result leaves the field unchanged. Build exclusions from the set of parsed direct serial fields in all supplied rows. Search by item and supplier warehouse (any populated warehouse if missing) in creation order with reservation and point of sale exclusions. With a posting timestamp and nonzero integer demand request the first such units in stock at that time. No ledgers yields an empty selection in this path. Page from the larger of 500 or integer demand, doubling page size until enough eligible serials or no page remains, then truncate to demand.

**Conditions**

- This is not a return. A tracked supplied item uses direct fields, has serial tracking and lacks both bundle and serial text.

**Evidence** [subcontracting_controller.py L1277–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1277-L1310) `SubcontractingController.set_batch_for_supplied_items`; [get_item_details.py L519–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L519-L529) `get_used_serial_nos`; [serial_and_batch_bundle.py L3140–3236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3236) `get_available_serial_nos`; [serial_and_batch_bundle.py L3243–3248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3243-L3248) `get_serial_nos_in_stock_on`; [serial_and_batch_bundle.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L50-L50) `<module>`; [serial_and_batch_bundle.py L3243–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3243-L3264) `get_serial_nos_in_stock_on`

---

<a id="e-ctl-stock-260"></a>

### E-CTL-STOCK-260 · Automatic supplier batch split

`calculation` · trigger `called-by:SubcontractingController.set_batch_for_supplied_items` · applies to Subcontracting transactions · confidence high

Request automatic batches with raw material, supplier warehouse, posting date and time and consumption. Until demand becomes nonpositive, assign the first batch and its full quantity to the original and append copies for later batches with the same rate. Subtract each offered quantity without a last-row cap. No result leaves the row unchanged. The batch provider does cap its final offer for nonzero requested demand. It stops at a nonpositive remainder rounded at ledger quantity precision, otherwise offers the lesser of available units and unrounded remainder.

**Conditions**

- On a nonreturn tracked row using direct fields the serial selection branch did not run. Batch tracking applies, there is no bundle and the batch is missing or insufficient.

**Edge cases**

- The first row's amount is not recalculated in this branch.
- The batch request states no picking basis, so batches are taken oldest created first whatever Stock Settings says, and batches already assigned to other rows of the same receipt are not excluded.
- When all batches together hold less than the demand, the consumed quantity is reduced to what was offered and the shortfall is lost without an error.

**Formula**

Additional row amount = offered quantity × original rate.

**Evidence** [subcontracting_controller.py L1281–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1281-L1305) `SubcontractingController.set_batch_for_supplied_items`; [subcontracting_controller.py L1312–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1312-L1339) `SubcontractingController.set_batch_for_supplied_items`; [serial_and_batch_bundle.py L3904–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3987–4018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3987-L4018) `get_qty_based_available_batches`; [serial_and_batch_bundle.py L4094–4099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4094-L4099) `get_available_batches`

---

<a id="e-ctl-stock-261"></a>

### E-CTL-STOCK-261 · Batch shortage

`validation` · trigger `called-by:SubcontractingController.batch_has_not_available` · applies to Subcontracting transactions · confidence high

Fetch supplier warehouse stock for the batch including negative batches. Report shortage only when that balance is strictly below the required quantity. Equality is sufficient. The call does not supply a posting timestamp or an item filter, so ledger entries of any time count and expiry is judged as of today. It uses availability including the expiry and bundle disabling restrictions in [E-CTL-STOCK-186](/kb/rules/e-ctl-stock-2/#e-ctl-stock-186).

**Conditions**

- A balance strictly below demand is insufficient.

**Evidence** [subcontracting_controller.py L1341–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1341-L1344) `SubcontractingController.batch_has_not_available`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

---

<a id="e-ctl-stock-262"></a>

### E-CTL-STOCK-262 · Refresh referenced supplied rows

`automation` · trigger `called-by:SubcontractingController.update_rate_for_supplied_items` · applies to Subcontracting transactions · confidence high

For each supplied material resolve a populated reference against the finished items. Invoke rate selection only with a matching row. Other types and unmatched references are skipped.

**Conditions**

- The document is Subcontracting Receipt.

**Steps**

1. Find each supplied row's referenced finished detail.
2. Request rate selection only for successfully matched rows.

**Evidence** [subcontracting_controller.py L1346–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1346-L1358) `SubcontractingController.update_rate_for_supplied_items`

---

<a id="e-ctl-stock-263"></a>

### E-CTL-STOCK-263 · Resolve material parent

`data-model` · trigger `called-by:SubcontractingController.get_item_row` · applies to Subcontracting transactions · confidence high

Scan finished rows in table order and return the first row named by the reference. Return no row when no name matches.

**Conditions**

- The first matching item name terminates the lookup.

**Evidence** [subcontracting_controller.py L1360–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1360-L1363) `SubcontractingController.get_item_row`

---

<a id="e-ctl-stock-264"></a>

### E-CTL-STOCK-264 · Provisional material rate

`calculation` · trigger `called-by:SubcontractingController.set_rate_for_supplied_items` · applies to Subcontracting transactions · confidence high

Request an incoming rate for the raw item at supplier warehouse and posting time with voucher, finished detail, company and zero valuation allowed. Include the bundle when present and direct batch and serial when enabled. Store the result as rate and leave returns alone.

**Conditions**

- The transaction is not a return.

**Formula**

Both lookup quantity and actual quantity = −numeric consumption.

**Evidence** [subcontracting_controller.py L1365–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1365-L1393) `SubcontractingController.set_rate_for_supplied_items`

---

<a id="e-ctl-stock-265"></a>

### E-CTL-STOCK-265 · Use a single available batch

`state` · trigger `called-by:SubcontractingController.__set_batch_nos` · applies to Subcontracting transactions · confidence high

For the material, output and order, take a batch covering remaining demand. A sole batch may fall short only for BOM backflushing with zero consumption. Only with zero consumption first initialize consumption at field precision and default required quantity to zero. Then overwrite both quantities with unrounded demand, set batch and order reference, store the unsorted serial prefix up to integer consumption separated by newlines and remove selected serials from availability when present. Subtract demand from that batch even into deficit and return immediately.

**Conditions**

- The material, main item and order have batch data. A batch covers remaining quantity or consumption is zero under BOM backflushing with only one batch.
- Direct fields are enabled and the raw material reset flag is off.

**Edge cases**

- Consumption has already been set to the rounded requirement before this step, so it is zero, and a sole insufficient batch may be overdrawn, only when the requirement rounds to zero at field precision. Otherwise an insufficient sole batch goes to the splitting path.

**Evidence** [subcontracting_controller.py L1395–1411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1395-L1411) `SubcontractingController.__set_batch_nos`; [subcontracting_controller.py L1431–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1431-L1433) `SubcontractingController.__set_consumed_qty`; [subcontracting_controller.py L1435–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1435-L1443) `SubcontractingController.__set_serial_nos`; [subcontracting_controller.py L1445–1455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1445-L1455) `SubcontractingController.__set_batch_no_as_per_qty`; [subcontracting_controller.py L1261–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1261-L1264) `SubcontractingController.__add_supplied_or_received_item`; [subcontracting_controller.py L1249–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1249-L1250) `SubcontractingController.__add_supplied_or_received_item`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-266"></a>

### E-CTL-STOCK-266 · Split partial batch availability

`state` · trigger `called-by:SubcontractingController.__set_batch_nos` · applies to Subcontracting transactions · confidence high

When no batch covers the remaining demand, each batch with a positive balance, while demand is positive, gets its own new material row built from the bill data: direct batch fields on, no bundle, linked to the finished row, with consumed and required quantity equal to the whole batch balance, the order link and serials, and the batch is set to zero. If a later batch covers the remainder, it is written on the original row and the step ends, keeping both. If the batches run out after at least one split, the original row is removed, so any demand not covered by batches disappears from the table. If nothing was split and demand is nonzero, the original row gets the demand as consumption and a required quantity of zero. When there is no batch data at all, the original row gets the demand as consumption, the bill required quantity (or the demand) as requirement, and serials.

**Conditions**

- No full allocation condition matched for the current batch. A split requires positive demand and positive batch availability.

**Evidence** [subcontracting_controller.py L1395–1405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1395-L1405) `SubcontractingController.__set_batch_nos`; [subcontracting_controller.py L1413–1429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1413-L1429) `SubcontractingController.__set_batch_nos`; [subcontracting_controller.py L1406–1411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1406-L1411) `SubcontractingController.__set_batch_nos`; [subcontracting_controller.py L1431–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1431-L1433) `SubcontractingController.__set_consumed_qty`; [subcontracting_controller.py L1435–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1435-L1443) `SubcontractingController.__set_serial_nos`; [subcontracting_controller.py L1445–1455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1445-L1455) `SubcontractingController.__set_batch_no_as_per_qty`

---

<a id="e-ctl-stock-267"></a>

### E-CTL-STOCK-267 · Round direct requirements

`calculation` · trigger `called-by:SubcontractingController.__set_consumed_qty` · applies to Subcontracting transactions · confidence high

Round required and consumed amounts separately using the target row's respective field precisions. Omitted requirement defaults to zero.

**Formula**

Stored amounts = each input rounded at its own field precision.

**Evidence** [subcontracting_controller.py L1431–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1431-L1433) `SubcontractingController.__set_consumed_qty`

---

<a id="e-ctl-stock-268"></a>

### E-CTL-STOCK-268 · Direct serial order

`defaulting` · trigger `called-by:SubcontractingController.__set_serial_nos` · applies to Subcontracting transactions · confidence high

Take the prefix ending before the integer consumption index without sorting. Store the chosen serials separated by newlines and remove each from availability. Missing candidates leave existing text unchanged. A negative slice endpoint counts back from the end.

**Conditions**

- The transfer key for material, output and order has serials.

**Evidence** [subcontracting_controller.py L1435–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1435-L1443) `SubcontractingController.__set_serial_nos`

---

<a id="e-ctl-stock-269"></a>

### E-CTL-STOCK-269 · Apply a direct batch share

`state` · trigger `called-by:SubcontractingController.__set_batch_no_as_per_qty` · applies to Subcontracting transactions · confidence high

Set consumed and required quantities to the same supplied share with no explicit rounding. Assign batch and finished row order reference, then populate serials.

**Evidence** [subcontracting_controller.py L1445–1455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1445-L1455) `SubcontractingController.__set_batch_no_as_per_qty`

---

<a id="e-ctl-stock-270"></a>

### E-CTL-STOCK-270 · Transfer proportional demand

`calculation` · trigger `called-by:SubcontractingController.__get_qty_based_on_material_transfer` · applies to Subcontracting transactions · confidence high

In transfer based backflushing the share of a supplier balance taken by a finished row is its costing quantity (accepted plus rejected plus process loss) times the remaining balance, divided by the pending finished quantity for that item, order and bill. The required quantity of the material is set to the whole remaining balance. The share is rounded up to a whole number when serials remain or the stock unit must be whole. When there is no nonzero pending quantity for the key, no share is returned and the caller reads it as zero. An intended shortcut that would give the whole balance compares the entire pending map with a number and therefore never applies.

**Conditions**

- The shortcut compares the whole `qty_to_be_received` object to row quantity. Otherwise a truthy pending amount must exist for item, order and BOM.

**Settings**

- UOM `must_be_whole_number` forces upward rounding.

**Porting notes**

- The full-balance shortcut is dead code because a map never equals a number; reproduce the proportional rule.

**Formula**

Demand = costing quantity × transfer quantity / keyed pending quantity.

**Evidence** [subcontracting_controller.py L1457–1478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1457-L1478) `SubcontractingController.__get_qty_based_on_material_transfer`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

---

<a id="e-ctl-stock-271"></a>

### E-CTL-STOCK-271 · Job Card warehouse map

`data-model` · trigger `called-by:SubcontractingController.get_job_card_source_warehouses` · applies to Subcontracting transactions · confidence high

Fetch Job Card Item records for distinct linked cards. Map each card and material to its source warehouse, with later rows replacing duplicates. Otherwise return an empty map.

**Conditions**

- This is the mapped order type and at least one finished row links to a Job Card.

**Evidence** [subcontracting_controller.py L1480–1491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1480-L1491) `SubcontractingController.get_job_card_source_warehouses`

---

<a id="e-ctl-stock-272"></a>

### E-CTL-STOCK-272 · Preserve existing material rows

`state` · trigger `called-by:SubcontractingController.__set_supplied_or_received_items` · applies to Subcontracting transactions · confidence high

Reset bill working data and read job card warehouses. Keep unchanged rows if a changed list exists, or all rows when material data exists without changes. Account for kept returns before skipping those rows. For remaining linked receipt returns use original receipt materials first.

**Conditions**

- Only nonorder rows are eligible for preservation.

**Edge cases**

- Only the item code and received quantity mark a saved row as changed, so editing the bill or conversion factor of an unchanged row does not rebuild its materials.

**Evidence** [subcontracting_controller.py L1493–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1493-L1513) `SubcontractingController.__set_supplied_or_received_items`; [subcontracting_controller.py L686–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L686-L690) `SubcontractingController.__identify_change_in_item_table`

---

<a id="e-ctl-stock-273"></a>

### E-CTL-STOCK-273 · Generate bill requirements

`calculation` · trigger `called-by:SubcontractingController.__set_supplied_or_received_items` · applies to Subcontracting transactions · confidence high

Fetch bill materials using the row's explosion and Job Card choices. Prefer nonzero received quantity, otherwise use quantity plus rejected quantity defaulting rejection to zero. Multiply by per-unit requirement and conversion factor. Set main item, apply warehouse defaults then substitutions and append using the calculated quantity.

**Conditions**

- The row needs rebuilding outside the linked receipt return branch and this is the mapped order, BOM mode or another return.

**Steps**

1. Fetch eligible components and scale them by finished units and conversion.
2. Set the finished code and warehouse defaults.
3. Apply any substitution before appending the calculated requirement.

**Formula**

Requirement = per-unit consumption × selected finished quantity × conversion factor.

**Evidence** [subcontracting_controller.py L1512–1528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1512-L1528) `SubcontractingController.__set_supplied_or_received_items`

---

<a id="e-ctl-stock-274"></a>

### E-CTL-STOCK-274 · Consume transfer balances

`calculation` · trigger `called-by:SubcontractingController.__set_supplied_or_received_items` · applies to Subcontracting transactions · confidence high

Convert each proportional take to numeric, reduce the transfer balance and append using its details. After processing transfers reduce pending finished quantity by costing quantity for the item, order and BOM if the pending map is populated, even if no transfer qualified. Costing quantity sums numeric accepted, rejected and process loss quantities without rounding. An absent proportional result converts to zero but still reaches material insertion.

**Conditions**

- A rebuilt row uses transfer backflushing outside the order and return branches. Only positive balances matching finished item and order qualify.

**Formula**

New material balance = old balance − proportional take. New pending = previous pending − costing quantity.

**Evidence** [subcontracting_controller.py L1512–1516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1512-L1516) `SubcontractingController.__set_supplied_or_received_items`; [subcontracting_controller.py L1530–1547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1530-L1547) `SubcontractingController.__set_supplied_or_received_items`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`; [subcontracting_controller.py L1457–1478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1457-L1478) `SubcontractingController.__get_qty_based_on_material_transfer`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

---

<a id="e-ctl-stock-275"></a>

### E-CTL-STOCK-275 · Bundle average rate

`defaulting` · trigger `called-by:SubcontractingController.__set_rate_for_serial_and_batch_bundle` · applies to Subcontracting transactions · confidence high

Assign the cached bundle average as material rate. Skip unbundled rows and all other voucher types.

**Conditions**

- The voucher is a Subcontracting Receipt and a working material row has a bundle.

**Evidence** [subcontracting_controller.py L1549–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1549-L1559) `SubcontractingController.__set_rate_for_serial_and_batch_bundle`

---

<a id="e-ctl-stock-276"></a>

### E-CTL-STOCK-276 · Resize a retained bundle

`state` · trigger `called-by:SubcontractingController.__modify_serial_and_batch_bundle` · applies to Subcontracting transactions · confidence high

Look up availability by raw material, finished item and order. Select serials first or batches second, retaining empty selections when neither exists. Request an outward update on that bundle for the raw material at supplier warehouse using negated consumption. The updater clears the loaded bundle entries, sets direction, attempts outward selection and rebuilds the entries. With no replacement entries it returns empty without saving. Otherwise it saves the changed bundle.

**Conditions**

- The Subcontracting Receipt is existing, is not a return and its finished row is not marked changed. A mismatched bundle row exists.

**Edge cases**

- Only the first mismatched supplied row of each finished row is resized in one pass, and the quantity comparison applies no rounding.

**Evidence** [subcontracting_controller.py L1561–1598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1561-L1598) `SubcontractingController.__modify_serial_and_batch_bundle`; [serial_batch_bundle.py L1392–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1392-L1413) `SerialBatchCreation.update_serial_and_batch_entries`; [subcontracting_controller.py L1601–1608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1601-L1608) `SubcontractingController.__get_bundle_to_modify`

---

<a id="e-ctl-stock-277"></a>

### E-CTL-STOCK-277 · First quantity mismatch

`data-model` · trigger `called-by:SubcontractingController.__get_bundle_to_modify` · applies to Subcontracting transactions · confidence high

Scan supplied rows matching the finished reference and carrying a bundle. Return the first whose consumption differs directly from the absolute cached bundle total. Return no row when all agree.

**Conditions**

- A matching reference, populated bundle and unequal absolute bundle quantity are required.

**Evidence** [subcontracting_controller.py L1600–1608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1600-L1608) `SubcontractingController.__get_bundle_to_modify`

---

<a id="e-ctl-stock-278"></a>

### E-CTL-STOCK-278 · Material preparation order

`automation` · trigger `called-by:SubcontractingController.__prepare_supplied_or_received_items` · applies to Subcontracting transactions · confidence high

Refresh transfer and return balances before rebuilding rows and repricing their bundles.

**Steps**

1. Reset state and collect orders, pending finished quantities and available materials.
2. Build returnable identity and material maps, then remove changed rows.
3. Generate material rows, adjust retained bundles and finally take bundle rates.

**Evidence** [subcontracting_controller.py L1610–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1610-L1620) `SubcontractingController.__prepare_supplied_or_received_items`

---

<a id="e-ctl-stock-279"></a>

### E-CTL-STOCK-279 · Batch supplied against order

`validation` · trigger `called-by:SubcontractingController.__validate_batch_no` · applies to Subcontracting transactions · confidence high

Subtract original transfer batch keys from the gathered set. This verifies membership without comparing quantities. Empty differences pass.

**Conditions**

- A transferred group is being checked. Add direct batch if present, and bundle batches only when the original transfer batch map is nonempty.

**Refused when**

- If any batches remain, reject and list those never supplied against the linked order.

**Edge cases**

- A direct batch number is refused when nothing was transferred in batches for the key.

**Evidence** [subcontracting_controller.py L1622–1634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1622-L1634) `SubcontractingController.__validate_batch_no`

---

<a id="e-ctl-stock-280"></a>

### E-CTL-STOCK-280 · Serial supplied against order

`validation` · trigger `called-by:SubcontractingController.__validate_serial_no` · applies to Subcontracting transactions · confidence high

Union populated bundle serial identifiers with stored identifiers for parsed direct serials. Remove all transferred serials from the set. Duplicate references have no effect.

**Conditions**

- The caller has matched a transfer group.

**Refused when**

- Unknown serials stop consumption with their identifiers and the linked order.

**Evidence** [subcontracting_controller.py L1636–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1636-L1647) `SubcontractingController.__validate_serial_no`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-281"></a>

### E-CTL-STOCK-281 · Gate transfer identity checks

`validation` · trigger `called-by:SubcontractingController.__validate_supplied_or_received_items` · applies to Subcontracting transactions · confidence high

Load bundle entries and stored serials for the working material table. For each material, main item and order key present in original transfers, validate batches then serials. Skip absent transfer keys entirely. The buying preference defaults to BOM.

**Conditions**

- Purchase Invoice, Purchase Receipt or Subcontracting Receipt is being checked and the buying backflush setting differs from BOM.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` equal to BOM skips both checks.

**Edge cases**

- The gate reads the global buying setting, so an old flow document, whose backflush basis is forced to transferred materials, still skips the checks when the setting is BOM.

**Evidence** [subcontracting_controller.py L1649–1668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1649-L1668) `SubcontractingController.__validate_supplied_or_received_items`; [buying_settings.json L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L115) `<module>`; [subcontracting_controller.py L698–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L698-L705) `SubcontractingController.__get_backflush_based_on`

---

<a id="e-ctl-stock-282"></a>

### E-CTL-STOCK-282 · Group bundle entries

`data-model` · trigger `called-by:SubcontractingController.get_bundle_entries` · applies to Subcontracting transactions · confidence high

Collect populated row bundle links and fetch parent, serial, batch and quantity for all their entries without status filtering. Group lists by parent. Return an empty map when there are no links.

**Conditions**

- Only populated bundle links participate.

**Evidence** [subcontracting_controller.py L1670–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1670-L1683) `SubcontractingController.get_bundle_entries`

---

<a id="e-ctl-stock-283"></a>

### E-CTL-STOCK-283 · Material processing gate

`automation` · trigger `called-by:SubcontractingController.set_materials_for_subcontracted_items` · applies to Subcontracting transactions · confidence high

Set the working table, identify item changes, prepare material rows and validate them in that order. The return value from change detection does not independently stop processing.

**Conditions**

- Skip Purchase Invoice when stock updating is disabled.

**Steps**

1. Select the material table.
2. Compare current items with the saved snapshot.
3. Prepare and then validate the resulting rows.

**Evidence** [subcontracting_controller.py L1685–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1685-L1692) `SubcontractingController.set_materials_for_subcontracted_items`

---

<a id="e-ctl-stock-284"></a>

### E-CTL-STOCK-284 · Reset supplied costs

`state` · trigger `called-by:SubcontractingController.validate, BuyingController.validate and PurchaseOrder.validate in the old flow, update of items on an old-flow order, and SubcontractingReceipt.reset_raw_materials` · applies to Subcontracting transactions · confidence high

Validate any supplier warehouse against company, then process the chosen material table defaulting to supplied items. On Subcontracting Receipt, Purchase Receipt and Purchase Invoice reset every main row's `rm_supp_cost` to zero afterward. No stock update condition guards the reset.

**Conditions**

- Supplier warehouse validation needs a populated link. Cost reset applies only to Subcontracting Receipt, Purchase Receipt and Purchase Invoice.

**Refused when**

- When the warehouse has a company different from the document company, refuse and identify the warehouse and expected company.

**Evidence** [subcontracting_controller.py L1694–1702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1694-L1702) `SubcontractingController.create_raw_materials_supplied_or_received`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [buying_controller.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L92-L93) `BuyingController.validate`; [purchase_order.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L239-L241) `PurchaseOrder.validate`; [accounts_controller.py L5429–5433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5429-L5433) `update_child_qty_rate`; [subcontracting_receipt.py L357–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L357-L360) `SubcontractingReceipt.reset_raw_materials`

---

<a id="e-ctl-stock-285"></a>

### E-CTL-STOCK-285 · Persist order consumption

`calculation` · trigger `called-by:SubcontractingController.__update_consumed_qty_in_subcontract_order` · applies to Subcontracting transactions · confidence high

Accumulate original sent quantity less remaining quantity by mapped order detail across transfer groups. Default unrepresented details to zero. Round at the mapped supplied type's consumption precision and bulk update only changed quantities.

**Conditions**

- Consider submitted supplied rows of the linked orders.

**Formula**

Order detail consumed = round(sum(sent − left), consumption precision).

**Evidence** [subcontracting_controller.py L1704–1722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1704-L1722) `SubcontractingController.__update_consumed_qty_in_subcontract_order`

---

<a id="e-ctl-stock-286"></a>

### E-CTL-STOCK-286 · Refresh subcontract order consumption

`state` · trigger `called-by:Subcontracting Receipt submit and cancel, Purchase Receipt and Purchase Invoice submit and cancel in the old flow, and StockEntry.update_consumed_qty_in_order for a Send to Subcontractor entry linked to an order` · applies to Subcontracting transactions · confidence high

Collect order references, substituting the document's own name for Subcontracting Order. Reset state and recompute availability, then write consumed quantities to order lines. Other documents bypass the refresh.

**Conditions**

- The voucher is Subcontracting Order or Subcontracting Receipt, or uses the old subcontracting flow.

**Evidence** [subcontracting_controller.py L1724–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1735) `SubcontractingController.set_consumed_qty_in_subcontract_order`; [subcontracting_receipt.py L304–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L304-L304) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L345–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L345-L345) `SubcontractingReceipt.on_cancel`; [purchase_invoice.py L2125–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2125-L2125) `PurchaseInvoice.on_cancel`; [purchase_receipt.py L443–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L443-L443) `PurchaseReceipt.on_cancel`; [stock_entry.py L5859–5869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5859-L5869) `StockEntry.update_consumed_qty_in_order`

---

<a id="e-ctl-stock-287"></a>

### E-CTL-STOCK-287 · Refresh order commitments

`validation` · trigger `called-by:SubcontractingController.update_ordered_and_reserved_qty` · applies to Subcontracting Receipt · confidence high

Group linked item detail references by order. Load each order, check status, update ordered quantity first then reserved quantity for the collected details. Closed orders allow returns. Unlinked rows do not participate. For the selected details refresh ordered quantities once per distinct stocked item and populated warehouse. Then for supplied rows referencing those details with raw material codes refresh subcontracting reservations on the material and reserve warehouse bins. Apply [E-CTL-STOCK-433](/kb/rules/e-ctl-stock-4/#e-ctl-stock-433) and [E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434) to recalculate the two bin balances.

**Conditions**

- A Subcontracting Receipt has item links to Subcontracting Orders.

**Refused when**

- A cancelled order always blocks processing and a closed order blocks nonreturns. Identify the unavailable order and status problem.

**Evidence** [subcontracting_controller.py L1737–1756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1737-L1756) `SubcontractingController.update_ordered_and_reserved_qty`; [subcontracting_order.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L325-L336) `SubcontractingOrder.update_ordered_qty_for_subcontracting`; [subcontracting_order.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L338-L345) `SubcontractingOrder.update_reserved_qty_for_subcontracting`

---

<a id="e-ctl-stock-288"></a>

### E-CTL-STOCK-288 · Supplier material movement

`posting` · trigger `called-by:SubcontractingController.update_stock_ledger and, for the old flow, BuyingController stock ledger posting` · applies to Subcontracting Receipt, Purchase Receipt, Purchase Invoice · confidence high

For every supplied row create a movement for the raw material at supplier warehouse, linking its dependent finished detail and taking that detail's project or the header project. Set incoming rate to material rate and enable recalculation on returns, otherwise set both to zero. Explicit quantity overrides the movement builder's default sign.

**Conditions**

- The document has a supplied items table.
- Buying documents call it only when `is_old_subcontracting_flow` is set.

**Formula**

Actual movement = −round(consumed quantity, supplied consumption precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Supplier warehouse for negative consumption | Supplier warehouse for positive consumption | Rounded stock units with return rate on returns | The stock posting service negates the explicit movement on cancellation under E-CTL-STOCK-384. |

**Evidence** [subcontracting_controller.py L1758–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1758-L1777) `SubcontractingController.make_sl_entries_for_supplier_warehouse`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [buying_controller.py L1813–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1813-L1814) `BuyingController.update_stock_ledger`; [subcontracting_controller.py L1785–1786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1785-L1786) `SubcontractingController.update_stock_ledger`

---

<a id="e-ctl-stock-289"></a>

### E-CTL-STOCK-289 · Accepted finished goods movement

`posting` · trigger `on_submit and on_cancel of Subcontracting Receipt; called-by: LandedCostVoucher repost of the receipt and RepostItemValuation.recreate_stock_ledger_entries` · applies to Subcontracting Receipt · confidence high

`update_stock_ledger` first refreshes the order commitments, then builds the supplier-warehouse consumption rows, and only then the finished goods rows, so that a repost revalues consumed materials before the goods made from them. For each row of `items` whose item is a stock item and that has a `warehouse`, the accepted quantity `qty` times `conversion_factor` (both read as numbers) is moved when nonzero, with rate recalculation requested. When the document is not a return, the incoming rate is the row `rate` rounded to 6 places if the rate field precision is 6 or less, and to 9 places otherwise. On a return the outgoing rate comes from `get_rate_for_return` (rule [E-CTL-STOCK-389](/kb/rules/e-ctl-stock-4/#e-ctl-stock-389)), unless the item is serialised with serial-wise valuation turned off, in which case no outgoing rate is set. All rows are then passed to the stock ledger together with the flags `allow_negative_stock` and `via_landed_cost_voucher`, both off by default (rule [E-CTL-STOCK-446](/kb/rules/e-ctl-stock-4/#e-ctl-stock-446)).

**Conditions**

- The finished item is a stock item and the row has a `warehouse`.
- The converted accepted quantity is nonzero.
- The outgoing rate override applies only to returns of items that are not serialised with `use_serial_no_wise_valuation` off.

**Edge cases**

- A row without a `warehouse` moves neither its accepted nor its rejected quantity.
- A non-stock finished item produces no finished goods movement, but supplier consumption rows are still built.
- On cancellation the same rows are built and the stock ledger service negates them.

**Formula**

Accepted movement = qty × conversion_factor.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Ordinary warehouse for positive movement | Ordinary warehouse for negative movement | Converted quantity at receipt or delegated return rate | Validate and mark the batch, negate quantities, replace falsy directional rates and clear opposite rates on replacement under E-CTL-STOCK-384. |

**Evidence** [subcontracting_controller.py L1779–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1779-L1801) `SubcontractingController.update_stock_ledger`; [subcontracting_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1816-L1820) `SubcontractingController.update_stock_ledger`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [subcontracting_receipt.py L302–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L302-L302) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L347–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L347-L347) `SubcontractingReceipt.on_cancel`; [landed_cost_voucher.py L539–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L539-L545) `LandedCostVoucher.update_landed_cost`; [repost_item_valuation.py L575–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L575-L578) `RepostItemValuation.recreate_stock_ledger_entries`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-290"></a>

### E-CTL-STOCK-290 · Rejected finished movement

`posting` · trigger `called-by:SubcontractingController.update_stock_ledger` · applies to Subcontracting Receipt · confidence high

Append a separate movement using rejected warehouse and rejected bundle with zero incoming rate. The guard does not require a nonzero accepted movement. The conversion is numeric without explicit rounding. A zero product may enter the list but the posting service skips it.

**Conditions**

- The stock item has an ordinary warehouse and nonzero rejected quantity.

**Edge cases**

- The rejected entry does not request rate recalculation and uses a zero incoming rate on returns too.

**Formula**

Rejected actual movement = rejected quantity × conversion factor.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Rejected warehouse on positive movement | Rejected warehouse on negative movement | Converted units with zero incoming rate | The stock posting service negates the explicit movement on cancellation under E-CTL-STOCK-384. |

**Evidence** [subcontracting_controller.py L1788–1789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1788-L1789) `SubcontractingController.update_stock_ledger`; [subcontracting_controller.py L1803–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1803-L1814) `SubcontractingController.update_stock_ledger`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`

---

<a id="e-ctl-stock-291"></a>

### E-CTL-STOCK-291 · Supplied cost per output

`calculation` · trigger `called-by: BuyingController.update_valuation_rate (old subcontracting flow only)` · applies to Subcontracting transactions · confidence high

For rows referencing the finished detail, only the old flow with reset enabled (the default) and a stocked raw material looks up negated consumption at the supplier warehouse and posting instant. Pass detail name, bundle, direct serials and batch without company, voucher identity or permission for zero valuation. An absent item method uses Stock Settings or FIFO. For a missing general rate use the warehouse company for the perpetual inventory test and apply [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388) without voucher exclusion. If lookup succeeds replace the rate only for a positive result. Unless processing stopped, write each matching numeric consumption times effective rate rounded at row amount precision and sum from zero.

**Conditions**

- Only supplied rows referencing the requested finished detail count.
- Only the old flow with outgoing rate reset enabled and a stocked raw material attempts rate replacement. Only a positive result replaces the existing rate.

**Refused when**

- If no valuation survives fallback under perpetual inventory, stop before the amount write and ask for valuation, incoming stock or zero valuation permission.

**Edge cases**

- Rows of the new flow, or runs with `reset_outgoing_rate` off (as used by reposting), keep the stored rate; the amount is still rewritten and summed.
- The new rate and amount are set on the supplied rows in memory; the returned sum of rounded row amounts is not rounded again.
- The caller stores the sum as `rm_supp_cost` of the received item and includes it in that item valuation rate.

**Formula**

Cost = sum of round(consumption × effective rate, amount precision).

**Evidence** [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`; [utils.py L415–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L540) `_get_incoming_rate`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [stock_ledger.py L3065–3069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3065-L3069) `get_valuation_rate`; [stock_ledger.py L3115–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3190) `get_valuation_rate`; [buying_controller.py L970–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L970-L978) `BuyingController.update_valuation_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-292"></a>

### E-CTL-STOCK-292 · Which orders have their status refreshed

`state` · trigger `on_submit and on_cancel of Subcontracting Receipt` · applies to Subcontracting transactions · confidence high

`set_subcontracting_order_status` acts only for two document types. For a Subcontracting Order it calls that order's `update_status` with all defaults, ignoring the caller's `update_bin`. For a Subcontracting Receipt it loads each distinct order in the receipt's `subcontract_orders` list and calls `update_status` with the caller's `update_bin`; the status passed is `Closed` when the receipt is a return and the order is already `Closed`, so a return never reopens a closed order, and no status otherwise (automatic evaluation, rule [E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)). Both receipt callers, submission and cancellation, pass `update_bin` as off.

**Conditions**

- The document is a Subcontracting Order or a Subcontracting Receipt.
- For a receipt, the list of linked orders is not empty.

**Edge cases**

- The receipt branch names the order-collecting method without calling it, so it relies on the list already filled earlier on the same document object (during validation, or by the consumed-quantity update on cancel).
- No caller of the Subcontracting Order branch was found; the order submit and cancel handlers call `update_status` directly.

**Porting notes**

- The receipt branch references the order collection method without invoking it. It relies on earlier initialization.

**Evidence** [subcontracting_controller.py L1853–1864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1853-L1864) `SubcontractingController.set_subcontracting_order_status`; [subcontracting_order.py L423–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L423-L450) `SubcontractingOrder.update_status`; [subcontracting_receipt.py L294–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L294-L294) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L346–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L346-L346) `SubcontractingReceipt.on_cancel`; [subcontracting_controller.py L1610–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1610-L1612) `SubcontractingController.__prepare_supplied_or_received_items`; [subcontracting_controller.py L1724–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1734) `SubcontractingController.set_consumed_qty_in_subcontract_order`

---

<a id="e-ctl-stock-293"></a>

### E-CTL-STOCK-293 · Allocate additional cost per unit

`calculation` · trigger `validate of Subcontracting Order (set_missing_values) and of Subcontracting Receipt (set_additional_costs, when not a return against an original)` · applies to Subcontracting transactions · confidence high

Sum all additional cost amounts numerically. Exclude secondary and valuation-marked items. Subtract targeted amounts from total at total cost precision and spread only a nonzero remainder. Combine direct and spread amounts in strict row order. A zero costing quantity yields zero unit cost. Costing quantity sums numeric accepted, rejected and process loss quantities without rounding.

**Conditions**

- Only unmarked primary rows participate. Spread only a nonzero rounded residual and divide only by nonzero costing quantity.

**Steps**

1. Compute the total and allocate named targets.
2. Round and distribute any residual over primary outputs.
3. Convert total assigned cost into a unit amount for each output.

**Refused when**

- A row of the additional costs whose `expense_account` has an account currency other than the company currency (`company_currency`) is refused by `validate_additional_cost_accounts`; the user is told the row and account and asked to choose a company-currency account.

**Edge cases**

- The total is built from the `amount` of each additional cost row, not from a base amount; the additional cost accounts must be in company currency.
- The per-unit cost is stored unrounded in `additional_cost_per_qty`; secondary and valuation-marked rows are not rewritten by this function.

**Formula**

Additional cost per unit = (targeted cost + spread share) / costing quantity when nonzero.

**Evidence** [subcontracting_controller.py L1866–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1866-L1882) `SubcontractingController.calculate_additional_costs`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`; [subcontracting_order.py L279–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L279-L287) `SubcontractingOrder.set_missing_values`; [subcontracting_receipt.py L869–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L869-L877) `SubcontractingReceipt.set_additional_costs`; [subcontracting_controller.py L94–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L94-L103) `SubcontractingController.validate_additional_cost_accounts`

---

<a id="e-ctl-stock-294"></a>

### E-CTL-STOCK-294 · Targeted charges

`validation` · trigger `called-by:SubcontractingController.get_targeted_additional_costs` · applies to Subcontracting transactions · confidence high

Index finished goods by detail name and sum each numeric charge into its matching position. Untargeted charges are skipped and untouched positions remain zero.

**Conditions**

- An additional cost row names a target item row.

**Refused when**

- Reject any named target outside the finished goods and identify the offending cost row.

**Evidence** [subcontracting_controller.py L1884–1898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1884-L1898) `SubcontractingController.get_targeted_additional_costs`

---

<a id="e-ctl-stock-295"></a>

### E-CTL-STOCK-295 · Spread by cumulative weights

`calculation` · trigger `called-by:SubcontractingController.spread_additional_cost` · applies to Subcontracting transactions · confidence high

Spread only a nonzero residual rounded at total additional cost precision over unmarked primary outputs. Costing quantity sums accepted, rejected and process loss units numerically. In Amount mode orders use numeric row amount. A Subcontracting Receipt subtracts costing quantity times the previous unit additional cost times the BOM cost allocation percentage divided by 100, using a fraction of one without a BOM. Other modes use costing quantity. For a nonzero total weight accumulate weights in row order, round the proportional cumulative cost at total additional cost precision, then round its difference from the previous rounded cumulative amount at that same precision, starting from zero. Orders and receipts both default to Qty.

**Conditions**

- The caller requests a spread over finished rows. The sum of weights must be nonzero.
- The normal receipt spread path excludes returns linked to an original receipt.

**Steps**

1. Build the weight vector and reject zero total weight.
2. Accumulate weights in finished row order.
3. Subtract the previous rounded allocation from the new rounded cumulative amount and round that difference.

**Settings**

- Document `distribute_additional_costs_based_on` selects Amount or the quantity fallback.

**Refused when**

- If total weight is zero, refuse to spread and identify the unusable distribution basis.

**Edge cases**

- On a Subcontracting Order the row amount used in Amount mode is first reset to quantity times the sum of material and service cost per unit, so it excludes additional costs.
- On a receipt in Amount mode with additional cost rows, quantities and amounts are recalculated once before the split and again after it.

**Formula**

Receipt amount weight = amount − costing quantity × prior unit additional cost × allocation fraction. Cumulative cost = round(cost × cumulative weight / total weight, total cost precision). Share = round(cumulative cost − prior cumulative cost, total cost precision).

**Evidence** [subcontracting_controller.py L1900–1923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1900-L1923) `SubcontractingController.spread_additional_cost`; [subcontracting_controller.py L1925–1927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1925-L1927) `SubcontractingController.get_amount_for_costing`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`; [subcontracting_controller.py L1866–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1866-L1882) `SubcontractingController.calculate_additional_costs`; [subcontracting_receipt.py L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L39-L39) `SubcontractingReceipt`; [subcontracting_receipt.py L870–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L870-L877) `SubcontractingReceipt.set_additional_costs`; [subcontracting_receipt.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1178-L1183) `SubcontractingReceipt.get_amount_for_costing`; [subcontracting_order.json L427–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L427-L430) `<module>`; [subcontracting_receipt.json L605–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L605-L608) `<module>`; [subcontracting_order.py L279–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L279-L287) `SubcontractingOrder.set_missing_values`; [subcontracting_receipt.py L863–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L863-L867) `SubcontractingReceipt.set_additional_costs_and_amounts`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-ctl-stock-296"></a>

### E-CTL-STOCK-296 · Show supplier warehouse stock

`defaulting` · trigger `validate of Purchase Receipt and Subcontracting Receipt, and the Get Current Stock button (method get_current_stock) on those forms` · applies to Purchase Receipt, Subcontracting Receipt · confidence high

On a Purchase Receipt or Subcontracting Receipt that has a supplier warehouse (`supplier_warehouse`) and supplied items, the warehouse company is first checked against the document company. For each supplied row the current actual quantity (`actual_qty`) of the raw material (`rm_item_code`) in the supplier warehouse is read from Bin and stored in the row field `current_stock`. A missing Bin gives 0. The quantity is the present Bin balance, not the balance as of the posting date, and no precision is applied.

**Conditions**

- The document type is Purchase Receipt or Subcontracting Receipt.
- Without a supplier warehouse no row is changed, and other document types are left untouched.
- The Purchase Receipt button is shown when the document has supplied items; the Subcontracting Receipt button also requires a saved draft.

**Steps**

1. Check that the supplier warehouse belongs to the document company.
2. Read the Bin actual quantity for each supplied row.
3. Store the numeric result in `current_stock`.

**Refused when**

- The operation is refused when the supplier warehouse has a company that differs from the document company, and the message names the warehouse and the company.

**Edge cases**

- A warehouse without a company passes the company check.

**Evidence** [subcontracting_controller.py L1933–1946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1933-L1946) `SubcontractingController.get_current_stock`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [purchase_receipt.py L310–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L310-L310) `PurchaseReceipt.validate`; [subcontracting_receipt.py L228–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L228-L228) `SubcontractingReceipt.validate`; [purchase_receipt.json L522–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L522-L527) `<module>`; [subcontracting_receipt.json L295–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L295-L299) `<module>`

---

<a id="e-ctl-stock-297"></a>

### E-CTL-STOCK-297 · Cache subcontracted item names

`data-model` · trigger `called-by: BuyingController.validate_for_subcontracting` · applies to Subcontracting transactions · confidence high

On first access deduplicate main item codes and fetch matching Item names flagged for subcontracting. Cache even an empty result on the document. Later changes do not invalidate this attribute here.

**Conditions**

- The item query needs a missing controller cache and at least one item code.

**Edge cases**

- The only consumer found tests a whole item row for membership in this list of item codes, which cannot match, so its refusal asking for a BOM on a subcontracted item of an old-flow purchase does not fire.

**Evidence** [subcontracting_controller.py L1949–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1949-L1959) `SubcontractingController.sub_contracted_items`; [buying_controller.py L1316–1318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1316-L1318) `BuyingController.validate_for_subcontracting`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-298"></a>

### E-CTL-STOCK-298 · Refresh material requests

`validation` · trigger `on_submit, on_cancel, status change and item update of Purchase Order; on_submit, on_cancel and every status refresh of Subcontracting Order` · applies to Subcontracting transactions · confidence high

Load each linked Material Request and update requested quantity for its collected detail references. Check for blocked status only during submission. Other actions still refresh quantities. For each loaded request take distinct selected item and populated warehouse pairs, keep stocked Item codes only and refresh each Bin’s indented quantity. No pairs means no update. For that pair count only submitted requests outside Stopped with stock units above ordered units. Sum the difference for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, subtract the Material Issue difference and use zero for absent totals.

**Conditions**

- Collect rows with Material Request detail references and process nonempty parent groups.

**Refused when**

- On submit refuse a Stopped or Cancelled request and identify it as unavailable.

**Evidence** [subcontracting_controller.py L1961–1977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1961-L1977) `SubcontractingController.update_requested_qty`; [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `MaterialRequest.update_requested_qty`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `get_indented_qty`; [purchase_order.py L562–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L562-L564) `PurchaseOrder.update_status`; [purchase_order.py L583–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L583-L585) `PurchaseOrder.on_submit`; [purchase_order.py L628–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L628-L632) `PurchaseOrder.on_cancel`; [accounts_controller.py L5423–5423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5423-L5423) `update_child_qty_rate`; [subcontracting_order.py L446–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L446-L446) `SubcontractingOrder.update_status`

---

<a id="e-ctl-stock-299"></a>

### E-CTL-STOCK-299 · Supplier serial membership

`state` · trigger `called-by: SubcontractingController.get_available_materials` · applies to Subcontracting transactions · confidence high

On an ordinary transfer append incoming serials to existing serials and deduplicate in first occurrence order. For returns remove every occurrence of each offered serial and preserve the order of survivors.

**Conditions**

- The return flag selects removal instead of addition.

**Evidence** [subcontracting_controller.py L1980–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1980-L1988) `update_serial_nos_at_supplier`

---

<a id="e-ctl-stock-300"></a>

### E-CTL-STOCK-300 · Resolve entered serial spellings

`data-model` · trigger `called-by:get_stored_serial_nos` · applies to Subcontracting transactions · confidence high

Collect distinct parsed serials and query Serial No names by membership, skipping an empty set. Prefer exact stored spelling, then a case-folded match among returned names and finally the typed value.

**Conditions**

- Only nonempty sets of parsed serials trigger a database lookup.

**Porting notes**

- Database collation controls which spellings are returned before in-memory matching.

**Evidence** [subcontracting_controller.py L1991–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1991-L2003) `get_stored_serial_nos`

---

<a id="e-ctl-stock-301"></a>

### E-CTL-STOCK-301 · Reconstruct tracking movements

`calculation` · trigger `called-by:get_entries_from_fields` · applies to Subcontracting transactions · confidence high

For direct serials emit one entry per parsed serial with stored identifier and row batch. Without serials emit a single batch entry for a populated batch, otherwise none. Positive consumption gives each serial negative unit quantity and nonpositive consumption gives positive unit quantity.

**Conditions**

- Serial text takes priority over batch. Without either field return no entries.

**Formula**

Batch-only quantity = −consumed quantity.

**Evidence** [subcontracting_controller.py L2006–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2006-L2018) `get_entries_from_fields`

---

<a id="e-ctl-stock-302"></a>

### E-CTL-STOCK-302 · Transfer item metadata

`data-model` · trigger `called-by:get_item_details` · applies to Subcontracting transactions · confidence high

Fetch Item records whose names are in the requested set. Index by item code with name, description and alternative permission. Missing records produce no map entry.

**Conditions**

- Only requested Item names qualify.

**Evidence** [subcontracting_controller.py L2021–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2021-L2034) `get_item_details`

---

<a id="e-ctl-stock-303"></a>

### E-CTL-STOCK-303 · Pending subcontractable quantity

`calculation` · trigger `validate of Subcontracting Order and Subcontracting Inward Order (validate_items)` · applies to Subcontracting transactions · confidence high

For every item row of the parent Purchase Order (when validating a Subcontracting Order) or Sales Order (when validating a Subcontracting Inward Order), without any status filter, the pending quantity is the row quantity less `subcontracted_qty`, returned as a map by row name. The quantity is `qty` for Purchase Order Item and `stock_qty` for other detail types. Negative results are not floored.

**Conditions**

- The parent matches the requested order. Purchase Order Item uses transaction units and other detail types use stock units.

**Formula**

Pending = selected quantity − `subcontracted_qty`.

**Evidence** [subcontracting_controller.py L2037–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2037-L2045) `get_pending_subcontracted_quantity`; [subcontracting_controller.py L573–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L573-L579) `SubcontractingController.validate_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-304"></a>

### E-CTL-STOCK-304 · Start component dispatch

`automation` · trigger `api:erpnext.controllers.subcontracting_controller.make_rm_stock_entry (order form buttons; Stock Entry form through get_items_from_subcontract_order)` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Load the order and use selected materials or all supplied rows if selection is falsy. Build unique finished codes preferring main code to item code and fetch distinct material metadata. Clear any existing target items. Use `sco_rm_detail` normally and `po_detail` for Purchase Order. No order yields no result.

**Conditions**

- A subcontract order identifier was supplied. The order type defaults to Subcontracting Order.

**Steps**

1. Load the requested order and determine the selected materials.
2. Identify finished codes and read raw material metadata.
3. Choose the detail field and clear any preexisting target lines.

**Refused when**

- Without selected or supplied rows, refuse because nothing can be transferred.
- If the resulting finished code list is empty, refuse because there is no selection.

**Edge cases**

- Supplied rows passed by a caller in `rm_items` are used as given and are not decoded from text.

**Evidence** [subcontracting_controller.py L2048–2075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2048-L2075) `make_rm_stock_entry`; [subcontracting_controller.py L2166–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2166-L2171) `make_rm_stock_entry`

---

<a id="e-ctl-stock-305"></a>

### E-CTL-STOCK-305 · Configure component dispatch

`defaulting` · trigger `api:erpnext.controllers.subcontracting_controller.make_rm_stock_entry` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Set purpose Send to Subcontractor, link the source as Purchase Order for that type or Subcontracting Order otherwise and derive stock entry type. Compute pending balances over the entire order. Pool across finished goods only for Subcontracting Order in BOM mode, separating by output otherwise. The buying preference defaults to BOM. Read the cached name of the standard Stock Entry Type matching the purpose.

**Conditions**

- Pool across finished goods only for Subcontracting Order with BOM selected.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` equal to BOM enables pooling for Subcontracting Order.

**Evidence** [subcontracting_controller.py L2076–2094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2076-L2094) `make_rm_stock_entry.post_process`; [buying_settings.json L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L115) `<module>`; [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`

---

<a id="e-ctl-stock-306"></a>

### E-CTL-STOCK-306 · Choose dispatch quantity

`calculation` · trigger `api:erpnext.controllers.subcontracting_controller.make_rm_stock_entry` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Use a truthy explicit quantity unchanged. Otherwise round the lesser of required less total supplied and remaining material pool at target item quantity precision. Skip nonpositive results. Subtract each accepted quantity from the pool, even for explicit requests exceeding it. Finished code iteration comes from a set without a stable order. Missing pool entries start at zero. Explicit zero requests use the calculated default.

**Conditions**

- An input row matches the current finished code through either main or ordinary code.

**Edge cases**

- The over-transfer allowance is not added: a fully supplied requirement yields no line even when a further allowance exists.
- When every row is skipped, the draft Stock Entry is returned with no item lines and no message.

**Formula**

Default quantity = round(min(required − supplied, pending pool), target quantity precision).

**Evidence** [subcontracting_controller.py L2093–2113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2093-L2113) `make_rm_stock_entry.post_process`; [subcontracting_controller.py L2061–2063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2061-L2063) `make_rm_stock_entry`; [subcontracting_controller.py L2174–2181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2174-L2181) `get_pending_qty_by_material`

---

<a id="e-ctl-stock-307"></a>

### E-CTL-STOCK-307 · Populate dispatch details

`defaulting` · trigger `api:erpnext.controllers.subcontracting_controller.make_rm_stock_entry` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Pass material detail name, item name or master fallback, master description, quantity, source warehouse or reserve fallback, supplier destination, stock unit, bundle, finished code and master alternative flag to stock detail creation. Copy direct tracking mode and include serial and batch values only when that mode is on. The detail builder rounds quantity at Stock Entry Detail quantity precision and keeps even a rounded zero for this purpose. Use the Item stock unit if absent and set both units alike. Fall back to header warehouses only for null values. Use factor one and round transfer quantity independently from the offered quantity at child quantity precision. Copy truthy tracking and descriptive fields and set order detail and subcontracted output. The supplied dispatch dictionary has no project, cost center or item code field for the default cost center resolver. It uses the company cost center when company is populated.

**Conditions**

- The selected material quantity is positive.

**Evidence** [subcontracting_controller.py L2115–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2115-L2141) `make_rm_stock_entry.post_process`; [stock_entry.py L5678–5747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5678-L5747) `StockEntry.add_to_stock_entry_detail`; [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `get_default_cost_center`

---

<a id="e-ctl-stock-308"></a>

### E-CTL-STOCK-308 · Map the order header to the stock entry

`automation` · trigger `api:erpnext.controllers.subcontracting_controller.make_rm_stock_entry` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

The draft Stock Entry is built from the order header with the standard same-name field mapping, excluding child tables and the opposite order link (`purchase_order` for a Subcontracting Order source, `subcontracting_order` for a Purchase Order source); `supplier`, `supplier_name` and `supplier_address` are also listed explicitly. The listed mapping from `to_warehouse` to `supplier_warehouse` copies only a non-empty source value, and no such field was found on either order type, so it has no effect; the supplier warehouse reaches the entry as the target warehouse of each material line (rule [E-CTL-STOCK-307](/kb/rules/e-ctl-stock-3/#e-ctl-stock-307)). The dispatch post-processor then runs. The caller gets the document itself when it passed a target document, and its dictionary form otherwise.

**Conditions**

- The source order is submitted.

**Steps**

1. Map the submitted header without its child tables.
2. Run the dispatch postprocessor and select the result representation based on the target argument.

**Refused when**

- A source order that is not submitted (`docstatus` other than 1) is rejected by the mapper.

**Edge cases**

- The framework mapper also requires read permission on the order and, unless strict user permissions apply, create permission for the Stock Entry.

**Open questions**

- The absence of a `to_warehouse` field on the two order types was established by searching their JSON definitions; custom fields could change that.

**Evidence** [subcontracting_controller.py L2143–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2143-L2169) `make_rm_stock_entry`; [subcontracting_controller.py L2069–2071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2069-L2071) `make_rm_stock_entry`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L219–232](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L219-L232) `map_fields`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-309"></a>

### E-CTL-STOCK-309 · Remaining send pool

`calculation` · trigger `called-by:get_pending_qty_by_material` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

For each supplied row aggregate requirement less total supplied by raw material and optionally by finished code. Without per-output allocation use a null second key. Start absent pools at zero and preserve negative contributions.

**Conditions**

- The per-finished-good flag determines whether the main code enters the key.

**Formula**

Pending pool = sum(required quantity − total supplied quantity).

**Evidence** [subcontracting_controller.py L2174–2181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2174-L2181) `get_pending_qty_by_material`

---

<a id="e-ctl-stock-310"></a>

### E-CTL-STOCK-310 · Reverse component transfer detail

`defaulting` · trigger `called-by:add_items_in_ste` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Append stored transfer details with requested quantity, stock unit, factor one, batch, original basic rate, raw and finished codes. Swap source and destination. Use the first element of the set intersection of detail keys and requested references, or blank, defaulting the detail field to `sco_rm_detail`. Enable direct fields and store newline-separated serials or blank.

**Conditions**

- One return line is requested with a quantity, the material balance entry and the selected order detail names.

**Edge cases**

- The line starts from the stored transfer row, so its source and target warehouses are the reverse of that transfer; its rate is the transfer `basic_rate`.

**Porting notes**

- Multiple intersection matches have no stable order.

**Evidence** [subcontracting_controller.py L2184–2203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2184-L2203) `add_items_in_ste`

---

<a id="e-ctl-stock-311"></a>

### E-CTL-STOCK-311 · Split component returns

`calculation` · trigger `called-by:add_return_items` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Keep requested order details in balance map order. Without a match append one unsplit row. Otherwise round each take at Stock Entry Detail quantity precision and skip nonpositive amounts. Reduce the row and total balances, slice off the integer take of serials and append one row per accepted detail. The final detail absorbs any excess. The serial slice advances only within this call. Separate batch calls restart from the original serial list while sharing the reduced order row quantities.

**Conditions**

- Split only when requested references intersect the order balance keys. Emit only positive rounded shares in that branch.

**Steps**

1. Determine matching order details in their existing order.
2. Use the unsplit fallback if no detail matches.
3. Otherwise take each rounded share, reduce balances, split the serial list and emit its movement.

**Formula**

Take = round(min(remaining, detail balance), precision) except last takes rounded remaining.

**Evidence** [subcontracting_controller.py L2206–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2206-L2231) `add_return_items`; [subcontracting_controller.py L2256–2261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2256-L2261) `make_return_stock_entry_for_subcontract.post_process`

---

<a id="e-ctl-stock-312"></a>

### E-CTL-STOCK-312 · Map supplier returns

`automation` · trigger `called-by:make_return_stock_entry_for_subcontract` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Choose Purchase Order detail `po_detail` for Purchase Order and `sco_rm_detail` otherwise. Map the order to Stock Entry suppressing both order links and original children. Run the return postprocessor and return the mapped document.

**Conditions**

- Purchase Order uses its own detail field. Other calls use the subcontracting detail field.

**Steps**

1. Identify the correct order detail link.
2. Map the header while suppressing order references and children, then run return postprocessing.

**Edge cases**

- Unlike the dispatch mapping, no submitted-status rule is given to the mapper here; only the transfers it returns are filtered on submitted status elsewhere.

**Evidence** [subcontracting_controller.py L2234–2237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2234-L2237) `make_return_stock_entry_for_subcontract`; [subcontracting_controller.py L2265–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2265-L2278) `make_return_stock_entry_for_subcontract`

---

<a id="e-ctl-stock-313"></a>

### E-CTL-STOCK-313 · Build supplier return lines

`state` · trigger `called-by:make_return_stock_entry_for_subcontract.post_process` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Set Material Transfer purpose, correct order link, source company and return flag. Ignore nonpositive material balances and clear any retained bundle from the item details. With batch data split only positive batch quantities by selected order details, otherwise split the full material balance. Derive stock entry type last. Read the cached name of the standard Stock Entry Type matching the purpose.

**Conditions**

- The material balance must be positive. When batches exist each emitted batch must also be positive.

**Edge cases**

- When a material has batch entries but none with a positive quantity, no line is produced even though its total balance is positive.

**Evidence** [subcontracting_controller.py L2239–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2239-L2263) `make_return_stock_entry_for_subcontract.post_process`; [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`

---

<a id="e-ctl-stock-314"></a>

### E-CTL-STOCK-314 · Retrieve materials from supplier

`automation` · trigger `api:erpnext.controllers.subcontracting_controller.get_materials_from_supplier (client: Return of Components)` · applies to Purchase Order, Subcontracting Order, Stock Entry · confidence high

Use request arguments for order override, selected raw material details and order type defaulting to Subcontracting Order. Otherwise use the source name. Decode text details as JSON, load the cached order, reset state and compute availability for only that order. Return the generated return transfer. The optional target document is unused. The selection has no default list. A positive balance reaching detail membership with a null selection can fail.

**Conditions**

- Request arguments may override order name and type. Generation requires a nonempty availability map.

**Steps**

1. Resolve request overrides and decode selected detail names.
2. Reset the cached order's working state and compute supplier balances.
3. Require an availability map and create a return transfer.

**Refused when**

- An empty availability map stops generation and tells the user the order's materials have already been received.

**Edge cases**

- A nonempty map with no positive balances passes this guard.
- No permission check precedes loading the order and computing balances; the mapper that builds the entry afterwards checks read permission.

**Evidence** [subcontracting_controller.py L2281–2302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2281-L2302) `get_materials_from_supplier`; [subcontracting_controller.py L2206–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2206-L2212) `add_return_items`; [subcontracting_controller.py L2249–2261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2249-L2261) `make_return_stock_entry_for_subcontract.post_process`

---

<a id="e-ctl-stock-315"></a>

### E-CTL-STOCK-315 · Inward validation order

`automation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Stock Entry first checks same-warehouse transfers, then the linked order status (Subcontracting Order before inward order), subcontract dispatch quantities and links, and raw material presence. Only then validate the inward order, set zero valuation permission, check warehouses, tracking membership, batch return balances and delivery and finally update customer material cost. The separate purpose dispatcher needs an inward link, but delivery and customer cost checks depend on purpose alone.

**Conditions**

- The Stock Entry validation handler reaches inward validation.
- Stock Entry must pass the preceding validation gates described in [E-CTL-STOCK-428](/kb/rules/e-ctl-stock-4/#e-ctl-stock-428) through [E-CTL-STOCK-430](/kb/rules/e-ctl-stock-4/#e-ctl-stock-430).

**Steps**

1. Run purpose checks and assign zero valuation permission.
2. Check warehouse, serial and batch membership and batch return quantities.
3. Validate delivery and calculate customer costs.

**Refused when**

- A Closed or On Hold linked order stops validation with its type, name and status.
- Manufacture, Repack or Disassemble without separate material consumption requires at least one source warehouse row.

**Evidence** [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`; [stock_entry.py L456–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L456-L461) `StockEntry.validate`; [stock_entry.py L3256–3262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3256-L3262) `StockEntry.validate_closed_subcontracting_order`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [stock_entry.py L2207–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2207-L2214) `StockEntry.validate_same_source_target_warehouse_during_material_transfer`; [stock_entry.py L3035–3048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3035-L3048) `StockEntry.validate_subcontract_order`; [stock_entry.py L622–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L622-L640) `StockEntry.validate_raw_materials_exists`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L543–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L547) `SubcontractingInwardController.validate_delivery`; [subcontracting_inward_controller.py L633–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L633-L639) `SubcontractingInwardController.update_customer_provided_item_cost`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-316"></a>

### E-CTL-STOCK-316 · Inward submission order

`automation` · trigger `on_submit` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Update finished, received and secondary inward order details in that sequence. Create reservations before refreshing the order's status.

**Conditions**

- The Stock Entry submission handler reaches the inward update.

**Steps**

1. Update finished, received and secondary rows.
2. Create inward reservations where applicable.
3. Refresh order status.

**Evidence** [subcontracting_inward_controller.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L34) `SubcontractingInwardController.on_submit_subcontracting_inward`; [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`

---

<a id="e-ctl-stock-317"></a>

### E-CTL-STOCK-317 · Inward cancellation order

`automation` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Update the finished item before checking manufacture, delivery and receipt cancellation limits. Then update received and secondary items, remove extra references and refresh order status.

**Conditions**

- The Stock Entry cancellation handler reaches the inward update.

**Steps**

1. Refresh finished quantities before testing cancellation limits.
2. Apply received and secondary changes.
3. Remove obsolete references and refresh order status.

**Porting notes**

- Order quantities change before cancellation checks and depend on transaction rollback on failure.

**Evidence** [subcontracting_inward_controller.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L36-L44) `SubcontractingInwardController.on_cancel_subcontracting_inward`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`

---

<a id="e-ctl-stock-318"></a>

### E-CTL-STOCK-318 · Clear irrelevant inward order

`state` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Retain it only for Receive from Customer, Return Raw Material to Customer, Manufacture, Subcontracting Delivery, Subcontracting Return or Material Transfer for Manufacture. Clear it for any other purpose.

**Conditions**

- An inward order is set.

**Evidence** [subcontracting_inward_controller.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L46-L55) `SubcontractingInwardController.validate_purpose`; [stock_entry.py L969–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L969-L969) `StockEntry.validate_purpose`

---

<a id="e-ctl-stock-319"></a>

### E-CTL-STOCK-319 · Route inward order checks

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Receive from Customer uses material receipt checks. Return Raw Material to Customer and Subcontracting Return use return checks. Material Transfer for Manufacture uses transfer checks and Manufacture uses manufacturing checks. Other purposes get no check in this dispatcher.

**Conditions**

- An inward order is linked.

**Evidence** [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-320"></a>

### E-CTL-STOCK-320 · Customer ownership on receipt

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Resolve receipt detail links before examining each row. Require the cached Item to be customer provided, including extra materials.

**Conditions**

- The material receipt validation path runs.
- The inward order is linked and the purpose is Receive from Customer.

**Refused when**

- Refuse an item without the customer-provided flag and identify the row and Item.

**Evidence** [subcontracting_inward_controller.py L69–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L69-L80) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-321"></a>

### E-CTL-STOCK-321 · Unique receipt references

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Record each populated detail once in this transaction. Empty references do not enter the seen list.

**Conditions**

- An item has a populated inward order detail.
- The inward order is linked and the purpose is Receive from Customer.

**Refused when**

- A repeated detail blocks receipt and identifies the duplicate row and customer item.

**Evidence** [subcontracting_inward_controller.py L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L82-L89) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-322"></a>

### E-CTL-STOCK-322 · Immutable receipt material

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Compare its cached raw material code to the row's item code. Equal codes pass and unlinked rows skip this comparison.

**Conditions**

- An inward received detail is populated.
- The inward order is linked and the purpose is Receive from Customer.

**Refused when**

- Reject replacement of the linked material and direct the user to add a separate row.

**Evidence** [subcontracting_inward_controller.py L91–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L91-L102) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-323"></a>

### E-CTL-STOCK-323 · Unique additional material

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Track each material code and finished detail pair once. The same material against another finished detail remains eligible.

**Conditions**

- An unlinked additional item has a finished good reference.
- The inward order is linked and the purpose is Receive from Customer.

**Refused when**

- A repeated pair stops receipt and identifies the row, material and finished order detail.

**Evidence** [subcontracting_inward_controller.py L104–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L104-L123) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-324"></a>

### E-CTL-STOCK-324 · Assign additional material

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Require the intended finished good reference on each additional material. Existing linked rows bypass this requirement.

**Conditions**

- The receipt row has no inward detail.
- The inward order is linked and the purpose is Receive from Customer.

**Refused when**

- Without a finished reference refuse and request the output that will use the material.

**Evidence** [subcontracting_inward_controller.py L104–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L104-L105) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L124–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L124-L129) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-325"></a>

### E-CTL-STOCK-325 · Resolve existing customer materials

`defaulting` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Find submitted received lines of this order for the indicated finished references. Index by raw material and finished reference with later matches winning. Assign the matching detail name to each unlinked row or leave it empty. Preserve existing links.

**Conditions**

- One or more rows have no inward detail.
- The inward order is linked and the purpose is Receive from Customer.

**Edge cases**

- The lookup is not limited to customer-provided received lines.
- The query states no ordering, so which duplicate wins depends on the default result order.
- Two extra rows for the same item and finished good both resolve to one detail and are then refused as duplicates (rule [E-CTL-STOCK-321](/kb/rules/e-ctl-stock-3/#e-ctl-stock-321)).

**Evidence** [subcontracting_inward_controller.py L131–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L131-L148) `SubcontractingInwardController.set_scio_detail_for_received_items`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-326"></a>

### E-CTL-STOCK-326 · Return detail identity

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Look up the referenced received material code first, falling back to the finished detail code. Compare directly to the returned item without changing the reference. The lookup uses detail name alone without filtering by order or submission state.

**Conditions**

- Each inward return row must reference an order detail.
- The inward order is linked and the purpose is Return Raw Material to Customer or Subcontracting Return.

**Refused when**

- Reject a missing detail and identify the item and linked order it must belong to.
- Reject a different item code and explain that the referenced item cannot be changed.

**Edge cases**

- A detail name that belongs to a secondary item is in neither lookup table, so the compared code is empty and a row for a secondary item is refused as an item mismatch.

**Open questions**

- Whether returning delivered secondary items from a customer is meant to be blocked; the delivery and return totals do have a secondary item branch.

**Evidence** [subcontracting_inward_controller.py L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L150-L171) `SubcontractingInwardController.validate_returns`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-327"></a>

### E-CTL-STOCK-327 · Return only uncommitted materials

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Accumulate transfer quantity by detail across current rows. Compare prior returned plus cumulative quantity to received less Work Order quantity, rounding both sides at the current transfer precision. Equality passes.

**Conditions**

- The purpose is Return Raw Material to Customer.
- The inward order is linked and the purpose is Return Raw Material to Customer.

**Refused when**

- Reject an excess and identify the row and material exceeding available stock.

**Edge cases**

- A detail name that is a finished good rather than a received material passes the identity check but has no received row here, and processing fails with a system error.

**Evidence** [subcontracting_inward_controller.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L173-L189) `SubcontractingInwardController.validate_returns`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-328"></a>

### E-CTL-STOCK-328 · Finished returns within deliveries

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Compare cumulative transfer quantity by detail with delivered less already returned on the inward finished detail. Round both sides at row transfer precision. Equality passes.

**Conditions**

- The purpose is Subcontracting Return.
- The inward order is linked and the purpose is Subcontracting Return.

**Refused when**

- If cumulative returns exceed the remainder, reject and identify the item and row with insufficient returnable quantity.

**Evidence** [subcontracting_inward_controller.py L173–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L173-L175) `SubcontractingInwardController.validate_returns`; [subcontracting_inward_controller.py L190–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L190-L204) `SubcontractingInwardController.validate_returns`; [subcontracting_inward_controller.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L62-L63) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-329"></a>

### E-CTL-STOCK-329 · Source for customer transfers

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Require its source to match the cached inward order customer warehouse. Ignore items without the customer-provided flag.

**Conditions**

- A transfer for manufacture includes a customer-provided item.
- The inward order is linked and the purpose is Material Transfer for Manufacture.

**Refused when**

- A mismatch stops transfer and identifies the row, item and required source warehouse.

**Evidence** [subcontracting_inward_controller.py L206–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L206-L221) `SubcontractingInwardController.validate_material_transfer`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-330"></a>

### E-CTL-STOCK-330 · Customer transfer capacity

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Index submitted customer-provided Work Order items by item code, retaining the last occurrence. Add the current running transfer total for that code to prior transfers. Compare with the greater of required and reserved stock at row transfer precision on both sides. Allow equality.

**Conditions**

- The row is customer provided and has the correct source.
- The inward order is linked and the purpose is Material Transfer for Manufacture.

**Refused when**

- Refuse excess usage with the row, customer item and Work Order.
- If no matching Work Order item exists, refuse and identify the missing membership.

**Porting notes**

- The Work Order query repeats inside the item loop.

**Evidence** [subcontracting_inward_controller.py L223–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L223-L262) `SubcontractingInwardController.validate_material_transfer`; [subcontracting_inward_controller.py L211–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L211-L214) `SubcontractingInwardController.validate_material_transfer`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-331"></a>

### E-CTL-STOCK-331 · Manufacturing output location

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence medium

On a Manufacture entry linked to an inward order, the target warehouse of the first finished item row must equal `fg_warehouse` of the Work Order; other finished rows are not checked. The refusal message refers to three placeholders but is given only two values, so on a mismatch the formatting itself raises a system error instead of showing the intended text; the entry is still blocked. With no finished item row, the first-row lookup raises before the comparison.

**Conditions**

- Manufacture validation expects at least one finished row.
- The inward order is linked and the purpose is Manufacture.

**Refused when**

- A first finished row whose target warehouse differs from the Work Order finished goods warehouse blocks the save, surfacing as a formatting failure rather than the intended instruction.

**Porting notes**

- There is no empty iterator fallback and the diagnostic uses a positional index beyond the arguments supplied.

**Evidence** [subcontracting_inward_controller.py L264–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L264-L275) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-332"></a>

### E-CTL-STOCK-332 · Direct manufacturing material scope

`data-model` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Read submitted received items on this inward order matching the Work Order's finished detail and the selected codes. Index by raw material code with last occurrence winning. Retain name, consumed quantity and received less returned as available total. The Work Order defaults to requiring transfer.

**Conditions**

- The Work Order skips transfer. Include only customer-provided rows without finished, secondary or valuation markers.
- The inward order is linked and the purpose is Manufacture.

**Settings**

- Work Order `skip_transfer` selects inward order balances.

**Evidence** [subcontracting_inward_controller.py L277–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L277-L318) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [work_order.json L194–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L194-L198) `<module>`

---

<a id="e-ctl-stock-333"></a>

### E-CTL-STOCK-333 · Direct manufacturing ceiling

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Sum current transfer quantities by item. Compare already consumed plus running quantity to received less returned. Round both sides at row transfer precision and accept equality.

**Conditions**

- The Work Order skips transfer and a customer-provided ordinary component matches a received material.
- The inward order is linked and the purpose is Manufacture.

**Refused when**

- On excess stop and identify the row and material exceeding inward order availability.

**Evidence** [subcontracting_inward_controller.py L320–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L320-L330) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L277–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L277-L289) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L294–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L294-L296) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-334"></a>

### E-CTL-STOCK-334 · Direct manufacturing origin

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Require membership in the inward received material map. For a matching component within quantity limits require its source to equal the customer warehouse.

**Conditions**

- The Work Order skips transfer and a customer-provided component is neither finished nor secondary or valuation-marked.
- The inward order is linked and the purpose is Manufacture.

**Refused when**

- Reject an incorrect source and identify the row, item and required warehouse.
- Reject a missing material and identify the item and inward order.

**Evidence** [subcontracting_inward_controller.py L320–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L320-L325) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L331–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L331-L350) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L277–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L277-L289) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

---

<a id="e-ctl-stock-335"></a>

### E-CTL-STOCK-335 · Manufacture from transferred materials

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Index submitted customer-provided Work Order lines by code, last match winning. Add cumulative row transfer quantities by item to existing consumption and compare with transferred quantity, rounding both at row transfer precision. Equality passes.

**Conditions**

- The Work Order does not skip transfer. Only ordinary customer-provided components qualify.
- The inward order is linked and the purpose is Manufacture.

**Settings**

- Work Order `skip_transfer` disabled selects Work Order balances.

**Refused when**

- Reject consumption exceeding transfers and identify the row, item and Work Order.
- Reject a customer component absent from the Work Order and identify it.

**Evidence** [subcontracting_inward_controller.py L351–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L351-L388) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L277–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L277-L289) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-336"></a>

### E-CTL-STOCK-336 · Zero value inward outputs

`defaulting` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Enable zero valuation for finished, secondary or valuation-marked rows with valuation rate exactly zero. Do not clear permissions on other rows.

**Conditions**

- An inward order is linked and purpose is Subcontracting Delivery, Subcontracting Return or Manufacture.

**Edge cases**

- Stock Entry validation computes rates before it reaches this step, so the permission set here does not influence that earlier calculation in the same run.

**Evidence** [subcontracting_inward_controller.py L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L391-L398) `SubcontractingInwardController.set_allow_zero_valuation_rate`; [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`

---

<a id="e-ctl-stock-337"></a>

### E-CTL-STOCK-337 · Customer warehouse agreement

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Compare source, falling back to target, to the order's customer warehouse. The diagnostic selects the target role whenever a target exists, even if source was compared.

**Conditions**

- An inward order is linked for Receive from Customer, Return Raw Material to Customer or Material Transfer for Manufacture. Skip noncustomer items for the transfer purpose.

**Refused when**

- If different with target populated, require the named customer warehouse as target for the row.
- If different without a target, require the named customer warehouse as source.

**Evidence** [subcontracting_inward_controller.py L400–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L400-L427) `SubcontractingInwardController.validate_warehouse_`

---

<a id="e-ctl-stock-338"></a>

### E-CTL-STOCK-338 · Reserved serial membership

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Load reservation identities by detail in pending mode except for Subcontracting Return, which uses delivered mode. Compare every serial extracted from the row with this list. No serials means no serial refusal. When the row has a `serial_and_batch_bundle`, read all bundle children by parent without status or ordering constraints, collecting distinct populated serials and batches separately. Otherwise split direct serial text at commas and newlines, trim and discard empty tokens and take the single populated direct batch.

**Conditions**

- An inward order is linked for raw material return to customer, Subcontracting Delivery or Subcontracting Return.

**Refused when**

- Reject any serial outside the eligible list and identify the row and invalid serials.

**Evidence** [subcontracting_inward_controller.py L429–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L429-L451) `SubcontractingInwardController.validate_serial_batch_for_return_or_delivery`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-stock-339"></a>

### E-CTL-STOCK-339 · Reserved batch membership

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Compare extracted batches against the detail's reservation batch keys in pending mode except for Subcontracting Return, which uses delivered mode. Check membership only and skip an empty list. When the row has a `serial_and_batch_bundle`, read all bundle children by parent without status or ordering constraints, collecting distinct populated serials and batches separately. Otherwise split direct serial text at commas and newlines, trim and discard empty tokens and take the single populated direct batch.

**Conditions**

- An inward order is linked for Return Raw Material to Customer, Subcontracting Delivery or Subcontracting Return.

**Refused when**

- Block invalid batches and identify the row and batches needing replacement.

**Evidence** [subcontracting_inward_controller.py L429–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L429-L439) `SubcontractingInwardController.validate_serial_batch_for_return_or_delivery`; [subcontracting_inward_controller.py L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L452-L462) `SubcontractingInwardController.validate_serial_batch_for_return_or_delivery`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-stock-340"></a>

### E-CTL-STOCK-340 · Cumulative batch return cap

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Load unreturned amounts by detail and batch. In row order round each remaining allowance at transfer precision, subtract the current unrounded quantity from that rounded allowance for subsequent rows and compare the rounded request to the pre-deduction allowance. Missing allowances start at numeric zero. Equality passes.

**Conditions**

- An inward Subcontracting Return has at least one batch allocation.

**Refused when**

- If the rounded request is larger, reject and show the remaining batch quantity, row and inward order.

**Edge cases**

- A row with a bundle takes each batch quantity as the absolute value of the summed bundle entries of that batch; a row without a bundle but with `batch_no` uses its whole `transfer_qty`; a row with neither is not checked.

**Evidence** [subcontracting_inward_controller.py L464–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L464-L493) `SubcontractingInwardController.validate_returned_batch_qty`; [subcontracting_inward_controller.py L1342–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1342-L1347) `get_batch_qty_of_row`

---

<a id="e-ctl-stock-341"></a>

### E-CTL-STOCK-341 · Outstanding batch deliveries

`calculation` · trigger `called-by:SubcontractingInwardController.validate_returned_batch_qty` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Group signed bundle quantities by detail and batch. Negate the sum to expose the remaining amount deliverable back as a return. There is no separate inward parent filter.

**Conditions**

- Submitted Subcontracting Delivery or Subcontracting Return details match the requested inward references and link to bundle entries.

**Edge cases**

- A submitted delivery or return row without a `serial_and_batch_bundle` does not contribute to the total.

**Formula**

Unreturned = −sum of signed batch entry quantities.

**Evidence** [subcontracting_inward_controller.py L495–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L495-L514) `SubcontractingInwardController.get_unreturned_batch_qty`

---

<a id="e-ctl-stock-342"></a>

### E-CTL-STOCK-342 · Reservation identity modes

`calculation` · trigger `called-by:SubcontractingInwardController.validate_serial_batch_for_return_or_delivery` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Join tracking children by parent. Pending mode, the default, keeps unequal quantity and delivery even for overdelivery. Delivered mode requires positive delivery. Collect unique populated serials in query order and accumulate batch amounts using the full child quantity in delivered mode.

**Conditions**

- Reservations are submitted and match the supplied voucher detail.

**Formula**

Batch contribution = quantity − delivered in pending mode, otherwise full quantity.

**Evidence** [subcontracting_inward_controller.py L516–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L516-L541) `SubcontractingInwardController.get_serial_nos_and_batches_from_sres`

---

<a id="e-ctl-stock-343"></a>

### E-CTL-STOCK-343 · Delivery action split

`validation` · trigger `called-by:SubcontractingInwardController.validate_delivery` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Run delivery availability checks on save or submit. On all other actions compare stored returned and delivered quantities for rows with neither secondary nor valuation marker. Equality passes without rounding here.

**Conditions**

- The purpose is Subcontracting Delivery.

**Refused when**

- If returned exceeds delivered, block cancellation and identify the row and item whose delivery is still needed.

**Edge cases**

- On cancellation this comparison runs after the delivered quantity has already been reduced for this entry (rule [E-CTL-STOCK-317](/kb/rules/e-ctl-stock-3/#e-ctl-stock-317)).

**Evidence** [subcontracting_inward_controller.py L543–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L560) `SubcontractingInwardController.validate_delivery`

---

<a id="e-ctl-stock-344"></a>

### E-CTL-STOCK-344 · Require delivery detail

`validation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Every row must name an inward order detail before quantity allocation, including secondary rows. This check only tests presence.

**Conditions**

- Subcontracting Delivery is saved or submitted.

**Refused when**

- An absent detail blocks delivery and identifies the row, item and order.

**Evidence** [subcontracting_inward_controller.py L562–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L562-L576) `SubcontractingInwardController.validate_delivery_on_save`; [subcontracting_inward_controller.py L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L546) `SubcontractingInwardController.validate_delivery`

---

<a id="e-ctl-stock-345"></a>

### E-CTL-STOCK-345 · Delivery ceiling per inward order row

`calculation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

For primary goods start from produced quantity if below ordered quantity or overproduction delivery is permitted. Otherwise start from ordered quantity. Subtract delivered quantity. For secondary goods always subtract delivered from produced without an order ceiling. On save or submit of Subcontracting Delivery start a zero balance per detail and add every row’s transfer quantity before selecting its allowance. Query by submitted detail name alone, preferring the primary result even when its value is zero. Compare the running quantity and limit rounded at current transfer precision, refusing only strict excess. The overproduction setting defaults off. The refusal message names the stock unit, read from the Subcontracting Inward Order Secondary Item when the row has a secondary item type or valuation type and from the Subcontracting Inward Order Item otherwise.

**Conditions**

- The delivery row references a detail. Use a submitted primary detail if found, otherwise query a submitted secondary detail.
- The action is save or submit for Subcontracting Delivery.

**Settings**

- Selling Settings `allow_delivery_of_overproduced_qty` removes the ordered ceiling.

**Refused when**

- If the rounded cumulative delivery exceeds the rounded ceiling, report the row, item, limit, stock unit and order.

**Edge cases**

- The fallback indexes the first secondary result without an empty check.
- Quantities already returned by the customer are not added back to the allowance.
- The message shows the unrounded allowance.

**Formula**

Primary allowance = (produced if enabled, otherwise min(produced, ordered)) − delivered. Secondary allowance = produced − delivered.

**Evidence** [subcontracting_inward_controller.py L578–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L578-L609) `SubcontractingInwardController.validate_delivery_on_save`; [subcontracting_inward_controller.py L562–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L562-L567) `SubcontractingInwardController.validate_delivery_on_save`; [subcontracting_inward_controller.py L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L546) `SubcontractingInwardController.validate_delivery`; [subcontracting_inward_controller.py L611–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L611-L631) `SubcontractingInwardController.validate_delivery_on_save`; [selling_settings.json L277–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L277-L283) `<module>`; [subcontracting_inward_controller.py L611–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L611-L631) `SubcontractingInwardController.validate_delivery_on_save`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-347"></a>

### E-CTL-STOCK-347 · Customer-owned cost

`calculation` · trigger `validate` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Set every row valuation rate to zero. Separately store customer-provided unit cost at basic rate precision. Other purposes leave these fields alone.

**Conditions**

- Purpose is Receive from Customer.

**Edge cases**

- Zero transfer quantity has no local division guard.
- This runs after the rate calculation of Stock Entry validation and overrides it; the stock ledger takes its incoming rate from `valuation_rate`, so customer-owned stock is received at zero value.

**Formula**

Customer cost = round(basic rate + additional cost / transfer quantity, basic rate precision).

**Evidence** [subcontracting_inward_controller.py L633–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L633-L639) `SubcontractingInwardController.update_customer_provided_item_cost`; [stock_entry.py L3536–3546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3536-L3546) `StockEntry.get_sle_for_target_warehouse`

---

<a id="e-ctl-stock-348"></a>

### E-CTL-STOCK-348 · Receipt cancellation capacity

`validation` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

For each linked received detail compare received less returned less the row transfer quantity against quantity committed to Work Orders. Equality passes and there is no explicit rounding.

**Conditions**

- The purpose is Receive from Customer during cancellation.

**Refused when**

- When the remaining quantity is smaller, refuse and explain that a Work Order uses some or all of that item.

**Evidence** [subcontracting_inward_controller.py L641–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L641-L657) `SubcontractingInwardController.validate_receive_from_customer_cancel`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-349"></a>

### E-CTL-STOCK-349 · Cancel manufactured output

`validation` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Read the finished detail from the Work Order and compare its refreshed production with delivery. No rounding or deduction of returns occurs here.

**Conditions**

- An inward order is linked and the purpose is Manufacture.

**Refused when**

- If production is below delivery, stop cancellation because the order would lack produced goods for existing deliveries.

**Evidence** [subcontracting_inward_controller.py L659–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L659-L672) `SubcontractingInwardController.validate_manufacture_entry_cancel`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-350"></a>

### E-CTL-STOCK-350 · Cancel secondary production

`validation` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Sum marked quantities by code and target across this entry. Find the secondary detail by item, target and Work Order finished reference. Compare delivery with production less the grouped amount, rounding both at transfer precision. Missing matches and equality pass.

**Conditions**

- Linked Manufacture cancellation checks nonfinished secondary or valuation-marked items with a matching submitted secondary record.

**Refused when**

- If delivery exceeds the remainder, block cancellation and identify the affected secondary item and row.

**Edge cases**

- The secondary item lookup filters by item, warehouse, finished detail and submitted status, not by inward order.

**Evidence** [subcontracting_inward_controller.py L674–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L674-L678) `SubcontractingInwardController.validate_manufacture_entry_cancel`; [subcontracting_inward_controller.py L702–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L702-L724) `SubcontractingInwardController.validate_manufacture_entry_cancel`; [subcontracting_inward_controller.py L659–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L659-L663) `SubcontractingInwardController.validate_manufacture_entry_cancel`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-351"></a>

### E-CTL-STOCK-351 · Cancel billed own consumption

`validation` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Index additional own rows by material and warehouse, other rows by material and null. Prefer source-specific matches, otherwise use the null key. Accumulate transfer by resolved key. At received consumption precision compare billed less returned to the greater of required and consumed less cumulative reversal. Skip missing rows and allow equality.

**Conditions**

- Linked Manufacture cancellation has an ordinary nonfinished input matching a submitted noncustomer received row on the order and Work Order finished reference.

**Refused when**

- Reject cancellation if net billed exceeds that maximum and identify the row and item whose billing cannot be supported.

**Evidence** [subcontracting_inward_controller.py L679–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L679-L702) `SubcontractingInwardController.validate_manufacture_entry_cancel`; [subcontracting_inward_controller.py L725–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L725-L742) `SubcontractingInwardController.validate_manufacture_entry_cancel`; [subcontracting_inward_controller.py L659–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L659-L663) `SubcontractingInwardController.validate_manufacture_entry_cancel`

---

<a id="e-ctl-stock-352"></a>

### E-CTL-STOCK-352 · Refresh manufactured output

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_item` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Load that inward detail and invoke its manufacturing quantity refresh. With no linked detail this branch changes nothing. Persist the sums of produced quantity and process loss across all submitted Work Orders linked to the finished detail.

**Conditions**

- Manufacture has a Work Order with a populated inward finished item reference.

**Edge cases**

- This runs for any Manufacture entry whose Work Order names an inward finished detail, without testing the inward order field of the entry.
- With no submitted Work Order for the detail the sums are empty values and are stored as such.

**Evidence** [subcontracting_inward_controller.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L744-L753) `SubcontractingInwardController.update_inward_order_item`; [subcontracting_inward_order_item.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L39-L52) `SubcontractingInwardOrderItem.update_manufacturing_qty_fields`

---

<a id="e-ctl-stock-353"></a>

### E-CTL-STOCK-353 · Record finished or secondary deliveries and returns

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_item` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Choose delivered quantity for delivery and returned quantity for return. Route marked secondary or valuation rows to the secondary table and the rest to finished items. Sum signed transfers by type and detail and bulk increment the existing field once per type with a chunk spanning the updates.

**Conditions**

- The purpose is Subcontracting Delivery or Subcontracting Return.

**Formula**

Delta = sum of transfer quantities on submission or their negatives otherwise.

**Evidence** [subcontracting_inward_controller.py L754–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L754-L773) `SubcontractingInwardController.update_inward_order_item`

---

<a id="e-ctl-stock-354"></a>

### E-CTL-STOCK-354 · Update received material totals

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Route customer receipt and manufacture to their respective detail updates. For Return Raw Material to Customer aggregate transfers by detail and bulk increment returned quantity, preserving modification time. Other purposes do nothing here.

**Conditions**

- The document has an inward order.

**Formula**

Return increment = sum of signed transfer quantities, positive on submission and negative otherwise.

**Evidence** [subcontracting_inward_controller.py L775–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L799) `SubcontractingInwardController.update_inward_order_received_items`

---

<a id="e-ctl-stock-355"></a>

### E-CTL-STOCK-355 · Add an extra customer material

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Create a received child under the order with index equal to existing count plus one. Set raw code, stock unit, target warehouse, received transfer quantity, customer cost rate, customer and additional flags, finished reference and its cached main item. Initialize consumption, Work Order and returned amounts to zero. Insert bypassing permissions, submit and persist its name on the receipt row.

**Conditions**

- The receipt row has no linked inward detail.
- The inward order is linked and the purpose is Receive from Customer.

**Edge cases**

- The new row is not part of the weighted rate recalculation and has no required quantity, so cancelling the receipt removes it once its received quantity returns to zero (rule [E-CTL-STOCK-357](/kb/rules/e-ctl-stock-3/#e-ctl-stock-357)).
- This insertion has no test of whether the entry is being submitted or cancelled; it relies on the row detail stored at submission.

**Porting notes**

- Index generation by count can race or collide after deletions.

**Evidence** [subcontracting_inward_controller.py L801–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L801-L836) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`

---

<a id="e-ctl-stock-356"></a>

### E-CTL-STOCK-356 · Reweight customer materials

`calculation` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Use received less returned less consumed as old balance. Add transfer quantity on submission and subtract otherwise, adjusting received quantity by the same delta. If new balance is positive round the weighted result at customer-provided item cost precision. Otherwise reset rate to zero.

**Conditions**

- A submitted received row belongs to this order and has matching current detail data. Last input per detail wins.
- The inward order is linked and the purpose is Receive from Customer.

**Steps**

1. Compute existing on-hand quantity and value.
2. Apply the signed receipt movement to both balance and total receipts.
3. Recalculate the weighted rate or reset it to zero.

**Edge cases**

- Cancellation removes value at the customer cost rate stored on the receipt row and weighs it against the current on-hand balance, so after intervening consumption the earlier average is not restored exactly.

**Formula**

New rate = round((old rate × old balance + customer cost × signed transfer) / new balance, customer cost precision) for positive balance.

**Evidence** [subcontracting_inward_controller.py L801–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L801-L807) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`; [subcontracting_inward_controller.py L838–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L838-L873) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-357"></a>

### E-CTL-STOCK-357 · Delete empty receipt details

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt` · applies to Stock Entry, Subcontracting Inward Order · confidence high

When both required and updated received quantities are falsy delete the received detail bypassing permissions. Otherwise bulk persist received quantity and rate with modification timestamps unchanged. Skip an empty update map.

**Conditions**

- An existing received detail was recalculated.
- The inward order is linked and the purpose is Receive from Customer.

**Evidence** [subcontracting_inward_controller.py L875–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L875-L888) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`

---

<a id="e-ctl-stock-358"></a>

### E-CTL-STOCK-358 · Manufacturing consumption keys

`calculation` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_manufacture` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Aggregate by item and customer warehouse for customer materials or actual source warehouse otherwise. Select submitted received rows matching the order and Work Order finished detail with a participating material and a participating or null warehouse. Item and warehouse filters are independent.

**Conditions**

- Exclude finished rows and rows carrying a secondary or valuation marker.
- The inward order is linked and the purpose is Manufacture.

**Edge cases**

- Unpacking the key pairs assumes at least one input material.
- A Manufacture entry linked to an inward order whose rows are all finished, secondary or valuation-marked makes the unpacking fail with a system error.

**Porting notes**

- Unpacking an empty collection of material pairs into separate item and warehouse lists can fail before any row update.

**Formula**

Delta by pair = sum of transfer quantities on submission, negated otherwise.

**Evidence** [subcontracting_inward_controller.py L890–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L890-L936) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-359"></a>

### E-CTL-STOCK-359 · Assign and retire consumed materials

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_manufacture` · applies to Stock Entry, Subcontracting Inward Order · confidence high

For a warehouse-specific row take the matching signed movement. For a blank warehouse sum movements of the same code without their own warehouse row and not assigned previously. Round prior consumption plus movement at received consumption precision. Delete a zero result only for additional noncustomer rows, bypassing permissions. Bulk write all other consumption changes without touching modification time. No result skips both consumption changes and new own-material row creation. The first blank row for a material absorbs all otherwise unassigned pairs.

**Conditions**

- The manufacture query found received rows.
- The inward order is linked and the purpose is Manufacture.

**Edge cases**

- Because items and warehouses are matched independently, a returned warehouse row whose own pair is not in the entry gets zero movement; it is rewritten, or deleted if it is an additional non-customer row with zero consumption.

**Evidence** [subcontracting_inward_controller.py L938–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L938-L970) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`; [subcontracting_inward_controller.py L972–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L972-L978) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`

---

<a id="e-ctl-stock-360"></a>

### E-CTL-STOCK-360 · Append own additional consumption

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_received_items_for_manufacture` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Insert a received child with count plus one index, first finished code, material, cached stock unit, Work Order finished reference, zero requirement, signed quantity rounded at consumption precision, warehouse and additional flag. Bypass insert permissions and submit. There is no separate submit-action guard.

**Conditions**

- At least one received row was found. The item and warehouse pair is neither explicitly present nor absorbed by an unassigned row and the material is not customer provided.
- The inward order is linked and the purpose is Manufacture.

**Evidence** [subcontracting_inward_controller.py L938–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L938-L941) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`; [subcontracting_inward_controller.py L972–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L972-L1002) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`

---

<a id="e-ctl-stock-361"></a>

### E-CTL-STOCK-361 · Collect secondary production

`calculation` · trigger `called-by:SubcontractingInwardController.update_inward_order_secondary_items` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Group by item and target. Round each signed total at secondary produced quantity precision. Query submitted secondary rows for the Work Order finished reference using the sets of codes and warehouses independently.

**Conditions**

- Manufacture has a linked inward order and at least one secondary or valuation-marked item.

**Edge cases**

- The existing-row query is not filtered by inward order.

**Formula**

Production change = round(sum of transfer quantities with positive sign on submit and negative otherwise, production precision).

**Evidence** [subcontracting_inward_controller.py L1004–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1004-L1034) `SubcontractingInwardController.update_inward_order_secondary_items`

---
