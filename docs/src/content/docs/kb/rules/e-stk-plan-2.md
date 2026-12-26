---
title: "E-STK-PLAN: rules 121 to 240"
description: "Rule catalogue for Pick lists, reservation, reconciliation, material requests and putaway, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Pick lists, reservation, reconciliation, material requests and putaway](/kb/inventory/e-stk-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-plan-121"></a>

### E-STK-PLAN-121 · Short supply warning

`validation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Unless the caller switches validation off, candidate locations with a negative quantity are removed from the result, the remaining quantities are added up, and if the required quantity exceeds that total the user is shown a non-blocking warning naming the item and the missing quantity. The warning is worded differently when hold details of other picks were passed in, saying that other Pick Lists exist for the item.

**Conditions**

- `ignore_validation` is not set.
- When validation is switched off, negative locations are not removed by this step either.

**Edge cases**

- The comparison is unrounded, so a floating-point residue can raise the warning.
- Zero-quantity locations are kept.
- Allocation continues after the warning.

**Formula**

missing quantity = required quantity - sum of non-negative location quantities

**Evidence** [pick_list.py L1563–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1563-L1585) `validate_picked_materials`; [pick_list.py L1533–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1533-L1536) `get_available_item_locations`

**Tests cited** `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`

---

<a id="e-stk-plan-122"></a>

### E-STK-PLAN-122 · Deduct prior holds

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Holds of other picks are deducted from candidates. A candidate is matched by warehouse, or by warehouse and batch when it has a batch; an unmatched candidate is kept as it is. A matched candidate absorbs as much of the remaining held quantity as it has: if the hold is larger, the candidate is emptied and the rest of the hold carries on; otherwise the hold is deducted and becomes zero. In the second case, serial numbers held by those picks are also removed from the candidate, and its quantity is capped at the number of serial numbers left.

**Conditions**

- Runs only when the caller passes non-empty hold details.
- Serial removal and the cap apply only to a candidate that has serial numbers and is not fully consumed by the hold; this happens even when the remaining held quantity is zero.
- A matched candidate is kept only when its quantity, rounded to the precision of the Pick List Item `qty` field, is positive; the stored quantity itself is not rounded.

**Steps**

1. Build the key from warehouse and, if present, `batch_no`.
2. Consume the hold in `picked_item_details`, which is changed in place.
3. Filter held serial numbers keeping the original order and cap the quantity.
4. Drop matched candidates that are no longer positive.

**Edge cases**

- A hold recorded for a warehouse without a batch does not reduce batch candidates, because their key includes the batch.

**Formula**

new quantity = min(quantity - held quantity, count of serial numbers not held) for serial candidates

**Evidence** [pick_list.py L1588–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1588-L1619) `filter_locations_by_picked_materials`

**Tests cited** `TestPickList.test_filter_locations_consumes_picked_qty_across_rows`, `TestPickList.test_filter_locations_preserves_serial_order`, `TestPickList.test_filter_locations_offers_no_more_qty_than_free_serial_nos`, `TestPickList.test_reduced_hold_keeps_its_picked_serials_away_from_other_picks`

---

<a id="e-stk-plan-123"></a>

### E-STK-PLAN-123 · Exclude reserved serials

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

For an item with serial numbers, serial numbers reserved by Stock Reservation Entries of other vouchers are removed from every candidate, and each candidate quantity is reduced by the number removed. Candidates that end with a quantity of zero or less are dropped. The Pick List's own vouchers, whose reservations it may pick, are the Sales Orders on its rows and its work order. How reserved serial numbers are read is stated in [E-STK-PLAN-402](/kb/rules/e-stk-plan-4/#e-stk-plan-402).

**Conditions**

- The item has `has_serial_no` set.
- If no serial number is reserved for another voucher, the candidates are returned unchanged, including any with zero quantity.
- A caller that passes no own vouchers has every reserved serial number excluded.

**Steps**

1. Collect reserved serial numbers of the item (all warehouses) whose reservation voucher is not an own voucher.
2. Remove them from each candidate and subtract the number removed from its quantity.
3. Keep candidates with a quantity above zero.

**Edge cases**

- It runs after the hold deduction, so a serial number that is both picked and reserved is not deducted twice.

**Formula**

new quantity = old quantity - number of serial numbers removed

**Evidence** [pick_list.py L1622–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1622-L1636) `remove_serial_nos_reserved_for_others`; [pick_list.py L932–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L932-L938) `PickList.get_own_vouchers`; [pick_list.py L1524–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1524-L1526) `get_available_item_locations`

**Tests cited** `TestPickList.test_pick_skips_serial_nos_reserved_for_other_orders`, `TestPickList.test_work_order_pick_uses_serials_reserved_for_it`, `TestPickList.test_pick_counts_serial_nos_reserved_by_other_pick_list_once`

---

<a id="e-stk-plan-124"></a>

### E-STK-PLAN-124 · Dual tracking

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

For an item that has both serial and batch numbers, candidates start from the batch candidates ([E-STK-PLAN-126](/kb/rules/e-stk-plan-2/#e-stk-plan-126)). For each warehouse and batch, all Serial No records of the item, company, batch and warehouse are listed oldest first, and the candidate quantity becomes the number of those serial numbers. The batch ledger quantity, even after being capped at the required quantity, is overwritten and has no effect on the result.

**Conditions**

- The item has both `has_batch_no` and `has_serial_no`.

**Edge cases**

- A batch with no matching serial number stays in the list with quantity zero until a later step removes it.
- The candidate can be larger than the required quantity; trimming happens afterwards.
- Rejected warehouses are excluded only through the batch candidates.

**Formula**

candidate quantity = number of matching serial numbers

**Evidence** [pick_list.py L1639–1676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1639-L1676) `get_available_item_locations_for_serial_and_batched_item`; [pick_list.py L1485–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1485-L1488) `get_available_item_locations`

**Tests cited** `TestPickList.test_pick_list_for_batched_and_serialised_item`

---

<a id="e-stk-plan-125"></a>

### E-STK-PLAN-125 · Serial candidates

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

For an item with serial numbers only, candidates are its Serial No records ordered by creation, grouped by warehouse in the order each warehouse first appears; each candidate lists its serial numbers and has their count as quantity. When source warehouses are given, only those are searched and the company is not checked. Without them, the serial number must have a warehouse and belong to the company.

**Conditions**

- Rejected warehouses are excluded unless `consider_rejected_warehouses` is set.

**Formula**

candidate quantity = number of serial numbers in the warehouse

**Evidence** [pick_list.py L1679–1725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1679-L1725) `get_available_item_locations_for_serialized_item`

**Tests cited** `TestPickList.test_pick_list_shows_serial_no_for_serialized_item`, `TestPickList.test_rows_of_the_same_serialized_item_get_different_serial_nos`

---

<a id="e-stk-plan-126"></a>

### E-STK-PLAN-126 · Batch candidates

`calculation` · trigger `called-by:get_available_item_locations; called-by:get_available_item_locations_for_serial_and_batched_item` · applies to Pick List · confidence high

For a batch item, the available batches are requested from the batch availability engine ([E-STK-PLAN-445](/kb/rules/e-stk-plan-4/#e-stk-plan-445)) with the item, the source warehouses, the company and the configured picking order, and without a demand quantity. Batches in rejected warehouses are dropped unless the Pick List considers them. Quantities are summed per warehouse and batch. The result is listed warehouse by warehouse, in the order each warehouse first appears, and by batch within a warehouse.

**Conditions**

- Rejected warehouses are skipped unless `consider_rejected_warehouses` is set.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` sets the batch order.

**Edge cases**

- Because results are regrouped by warehouse, the picking order is not strictly first-in or first-expiry across warehouses: all batches of the first warehouse come before any batch of the next.

**Formula**

candidate quantity = sum of returned quantities for (warehouse, batch)

**Evidence** [pick_list.py L1728–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1728-L1771) `get_available_item_locations_for_batched_item`

**Tests cited** `TestPickList.test_pick_list_shows_batch_no_for_batched_item`, `TestPickList.test_pick_list_warehouse_for_batched_item`

---

<a id="e-stk-plan-127"></a>

### E-STK-PLAN-127 · Untracked candidates

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

For an item with neither serial nor batch numbers, candidates are the Bin records of the item with `actual_qty` above zero, ordered by the Bin creation time. When source warehouses are given, only those are used; otherwise the Bin warehouse must belong to the company. Rejected warehouses are excluded unless considered.

**Conditions**

- `consider_rejected_warehouses` removes the rejected-warehouse filter.

**Edge cases**

- Reserved quantities are not subtracted by this query.
- With explicit source warehouses the company is not checked here.

**Formula**

candidate quantity = `actual_qty`

**Evidence** [pick_list.py L1774–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1774-L1800) `get_available_item_locations_for_other_item`

**Tests cited** `TestPickList.test_pick_list_picks_warehouse_for_each_item`, `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`

---

<a id="e-stk-plan-128"></a>

### E-STK-PLAN-128 · Rejected warehouse cache

`defaulting` · trigger `called-by:get_available_item_locations_for_other_item` · applies to Pick List · confidence high

Cache every warehouse flagged `is_rejected_warehouse` in request-local storage without company filter. Query again whenever the cached list is empty.

**Conditions**

- Cache every warehouse flagged `is_rejected_warehouse` in request-local storage without company filter.

**Evidence** [pick_list.py L2516–2525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2516-L2525) `get_rejected_warehouses`

---

<a id="e-stk-plan-129"></a>

### E-STK-PLAN-129 · Require locations

`validation` · trigger `called-by:create_delivery` · applies to Pick List · confidence high

Creating delivery documents from a Pick List, either directly or for several lists into a Delivery Note, and creating a Stock Entry from a list, first require at least one location row. No quantity check is made here.

**Conditions**

- An empty list prompts for location rows.

**Refused when**

- An empty list prompts for location rows.

**Edge cases**

- No quantity check occurs here.

**Evidence** [pick_list.py L1265–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1265-L1267) `validate_item_locations`; [pick_list.py L1828–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1828-L1831) `create_delivery`; [pick_list.py L1982–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1982-L1984) `create_dn_for_pick_lists`; [pick_list.py L2249–2252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2249-L2252) `create_stock_entry`

---

<a id="e-stk-plan-130"></a>

### E-STK-PLAN-130 · Generate outbound drafts

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_delivery; api:erpnext.stock.doctype.pick_list.pick_list.create_delivery_note; client (Create Delivery Note or Sales Invoice on a submitted Delivery Pick List)` · applies to Pick List, Delivery Note, Sales Invoice · confidence high

Creating deliveries from a Pick List saves draft documents. The target type is the given `target`, else the request argument, else Delivery Note; the Delivery Note shortcut always fixes it to Delivery Note. The user needs read permission on the Pick List, which must have locations. Rows with a Sales Order are grouped by compatible order headers ([E-STK-PLAN-132](/kb/rules/e-stk-plan-2/#e-stk-plan-132)), one document per group ([E-STK-PLAN-135](/kb/rules/e-stk-plan-2/#e-stk-plan-135)). One more document is created for rows without a Sales Order if any of them has picked quantity above delivered quantity.

**Conditions**

- A supplied `target_doc` is used only for the document of rows without a Sales Order.
- The test for rows without order compares `picked_qty` and `delivered_qty` without rounding.

**Steps**

1. Check permission and locations.
2. Fetch headers of the linked orders, sort and group them by the header key.
3. Create the order documents.
4. Map and save the document for rows without order when needed.
5. If exactly one document results, return it; if several, show links to them and return nothing.

**Refused when**

- No read permission on the Pick List: permission error.
- The Pick List has no location rows: the user is told to add items.
- No document results: the user is told nothing picked is left to deliver.

**Edge cases**

- The server does not look for existing drafts; the warning is browser-only ([E-STK-PLAN-311](/kb/rules/e-stk-plan-3/#e-stk-plan-311)).

**Evidence** [pick_list.py L1803–1805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1803-L1805) `create_delivery_note`; [pick_list.py L1824–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1824-L1856) `create_delivery`; [pick_list.py L1265–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1265-L1267) `validate_item_locations`; [pick_list.js L240–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L240-L252) `<module>`

**Tests cited** `TestPickList.test_multiple_dn_creation`, `TestPickList.test_delivery_from_pick_list_whose_rows_without_so_are_delivered`, `TestPickList.test_delivery_mapping_requires_pick_list_read_permission`

---

<a id="e-stk-plan-131"></a>

### E-STK-PLAN-131 · Find existing drafts

`permission` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_existing_drafts; client (before creating a delivery)` · applies to Delivery Note, Sales Invoice · confidence medium

The draft lookup accepts only Delivery Note or Sales Invoice as target type, checks that the user can read the Pick List, and returns the names of target documents the user can list that are drafts (`docstatus` 0) and match `against_pick_list` equal to the Pick List, ordered by name. No page length is passed.

**Refused when**

- Another target type: refused as unsupported.
- No read permission on the Pick List: permission error.

**Open questions**

- `against_pick_list` is a field of the item rows, not of the parent document; whether the framework resolves this filter through the child table, and how many names it returns without a page length, is framework behaviour not visible here. The browser ignores a failing lookup.

**Evidence** [pick_list.py L1808–1821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1808-L1821) `get_existing_drafts`

---

<a id="e-stk-plan-132"></a>

### E-STK-PLAN-132 · Compatible delivery groups

`integration` · trigger `called-by:create_delivery` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

Sales Orders linked on the Pick List may share one delivery document only when their header keys are equal. The key compares, as text: customer, company address, dispatch, shipping and customer addresses, currency, selling price list, tax template, discount basis, discount percentage and amount, terms template and terms text, and payment terms template, plus the ordered tax rows (charge type, account, rate, reference row, inclusive flag, cost center). An order with a fixed discount amount and no discount percentage, or with any tax row of charge type `Actual`, adds its own name to the key and so is never merged.

**Conditions**

- Empty order links are ignored; with no linked order there is no group.

**Steps**

1. Read the header fields of the linked orders, without a document status filter.
2. Attach Sales Taxes and Charges rows of those orders ordered by parent and row index; an order without rows gets an empty list.
3. Append the order name for order-specific amounts.

**Evidence** [pick_list.py L1859–1883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1859-L1883) `<module>`; [pick_list.py L1886–1896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1886-L1896) `get_header_key`; [pick_list.py L1899–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1899-L1903) `has_order_specific_amounts`; [pick_list.py L1906–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1906-L1920) `get_sales_order_headers`; [pick_list.py L1923–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1923-L1937) `get_sales_order_taxes`

**Tests cited** `TestPickList.test_orders_with_different_discounts_get_their_own_delivery_note`, `TestPickList.test_orders_with_different_taxes_or_terms_get_their_own_delivery_note`, `TestPickList.test_discounted_orders_with_different_tax_rows_get_their_own_delivery_note`

---

<a id="e-stk-plan-133"></a>

### E-STK-PLAN-133 · Deliver without order

`integration` · trigger `called-by:create_delivery; called-by:create_dn_for_pick_lists; called-by:create_dn_wo_so (no caller found)` · applies to Delivery Note, Sales Invoice · confidence high

Rows of a Pick List without a Sales Order are mapped to a delivery document. A new document is started with no currency unless one is supplied. Its company is set from the Pick List, and an empty customer is filled from the Pick List. Rows are mapped with [E-STK-PLAN-137](/kb/rules/e-stk-plan-2/#e-stk-plan-137), keeping the rate, mapping the location row name to the target row name and blanking the parent. Mandatory field checks are switched off, and a Sales Invoice is set to update stock. The function does not save; `create_delivery` and the unused wrapper `create_dn_wo_so` save the result.

**Conditions**

- A selected-rows set, when non-empty, limits which location rows are mapped.

**Edge cases**

- A supplied document that already has a customer keeps it at this step.
- No product bundle parent rows are added for rows without a Sales Order.

**Evidence** [pick_list.py L1940–1941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1940-L1941) `create_dn_wo_so`; [pick_list.py L1944–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1944-L1969) `create_delivery_wo_so`

**Tests cited** `TestPickList.test_sales_invoice_from_pick_list_without_so_takes_company_currency`, `TestPickList.test_pick_list_with_and_without_so`

---

<a id="e-stk-plan-134"></a>

### E-STK-PLAN-134 · Collect multiple lists

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_dn_for_pick_lists; client (Delivery Note, Get Items From Pick List)` · applies to Pick List, Delivery Note · confidence high

A Pick List can be pulled into a Delivery Note being edited. The user needs read permission and the Pick List must have locations. The orders used are the explicit `sales_order` argument, or else the distinct orders on the rows, limited to the given customer's orders when a customer is given. Rows without an order are added only when no explicit order was given, the given customer does not differ from a non-empty Pick List customer, and at least one row has no order. The document is returned unsaved.

**Conditions**

- The browser offers the action on a draft Delivery Note to users who can read Pick List, requires a customer, lets the user pick an order and child rows, and filters lists by company.
- The chosen child rows (`filtered_children`) restrict both the order rows and the rows without order; an empty choice means all rows.

**Steps**

1. Decode `kwargs` when it is text.
2. Choose the orders.
3. Map the order rows into the target ([E-STK-PLAN-136](/kb/rules/e-stk-plan-2/#e-stk-plan-136)).
4. If rows without order qualify, parse a text or dictionary target into a document and map them ([E-STK-PLAN-133](/kb/rules/e-stk-plan-2/#e-stk-plan-133)).

**Refused when**

- No read permission on the Pick List: permission error.
- No location rows: the user is told to add items.

**Edge cases**

- An explicit `sales_order` is not checked against the customer argument or the Pick List rows.
- If the customer has none of the listed orders, no order rows are mapped and the supplied target is passed on.

**Evidence** [pick_list.py L1972–2019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1972-L2019) `create_dn_for_pick_lists`; [pick_list.py L1265–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1265-L1267) `validate_item_locations`; [delivery_note.js L195–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L195-L238) `<module>`

**Tests cited** `TestPickList.test_delivery_note_maps_only_the_selected_pick_list_rows`, `TestPickList.test_delivery_note_leaves_out_unselected_bundles_and_rows_without_order`

---

<a id="e-stk-plan-135"></a>

### E-STK-PLAN-135 · Save order groups

`automation` · trigger `called-by:create_delivery; called-by:create_dn_with_so (no caller found)` · applies to Delivery Note, Sales Invoice · confidence high

For each group of compatible Sales Orders one target document is mapped. A group whose result is empty or has no item rows is skipped and nothing is saved for it. Otherwise mandatory field checks are switched off, a Sales Invoice is set to update stock, and the draft is saved before it is added to the result list.

**Edge cases**

- A group can be empty when, for example, less than one whole product bundle is picked.
- Saving each document separately allows several customers from one Pick List.

**Evidence** [pick_list.py L2022–2023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2022-L2023) `create_dn_with_so`; [pick_list.py L2026–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2026-L2042) `create_delivery_with_so`

**Tests cited** `TestPickList.test_multiple_dn_creation`, `TestPickList.test_no_delivery_note_when_less_than_one_bundle_is_picked`

---

<a id="e-stk-plan-136"></a>

### E-STK-PLAN-136 · Initialize ordered delivery

`integration` · trigger `called-by:create_delivery_with_so; called-by:create_dn_for_pick_lists; called-by:create_dn_from_so (no caller found)` · applies to Delivery Note, Sales Invoice · confidence high

Given a list of Sales Orders, the target document is first initialised from one of them through the standard Sales Order mapper (Delivery Note or Sales Invoice), with item rows switched off and the Pick List's `ignore_pricing_rule` passed on. Then the Pick List rows of each order are mapped ([E-STK-PLAN-137](/kb/rules/e-stk-plan-2/#e-stk-plan-137)). The order row mapping links the order row and order (`against_sales_order` on a Delivery Note, `sales_order` on a Sales Invoice), keeps the rate, and admits only rows whose absolute delivered quantity is below the absolute ordered quantity and which the supplier does not deliver.

**Conditions**

- An empty order list returns the supplied target unchanged.
- If the order mapper returns no document, nothing is returned.
- For a Delivery Note the order mapper requires the Sales Order to be submitted (`docstatus` 1) and copies taxes and sales team.

**Refused when**

- The initialising Sales Order is not submitted: the framework mapper refuses it (Delivery Note).

**Porting notes**

- The order list is a set, so which order initialises the header is not deterministic.

**Evidence** [pick_list.py L2045–2048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2045-L2048) `create_dn_from_so`; [pick_list.py L2051–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2051-L2085) `create_delivery_from_so`; [sales_order.py L1497–1501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1497-L1501) `make_delivery_note`

**Tests cited** `TestPickList.test_pick_list_skips_drop_ship_bundle_rows`, `TestPickList.test_sales_invoice_from_sales_order_pick_list_updates_sales_order`, `TestPickList.test_ignore_pricing_rule_in_pick_list`

---

<a id="e-stk-plan-137"></a>

### E-STK-PLAN-137 · Map pending locations

`calculation` · trigger `called-by:create_delivery_from_so; called-by:create_delivery_wo_so` · applies to Delivery Note, Sales Invoice · confidence high

For one Sales Order, or for the rows without an order, each matching Pick List row with something left to deliver becomes a target item row. Its quantity is the picked less delivered stock quantity divided by the target row conversion factor (one if empty); it is not rounded here. It carries the Pick List and row links, the row warehouse, batch, remaining serial numbers ([E-STK-PLAN-138](/kb/rules/e-stk-plan-2/#e-stk-plan-138)), the `use_serial_batch_fields` flag and a cost center ([E-STK-PLAN-144](/kb/rules/e-stk-plan-2/#e-stk-plan-144)).

**Conditions**

- A row matches when its order link equals the order being processed; an empty link counts as no order.
- Skipped: product bundle components (`product_bundle_item`), rows with picked minus delivered of zero or less, rows outside a non-empty selection, and rows whose found order row fails the mapper condition.

**Steps**

1. Map from the Sales Order row when it is found, otherwise from the Pick List row.
2. Set links, warehouse, quantity and tracking fields; remove the target row if the quantity is zero.
3. For an order, add product bundle parent rows ([E-STK-PLAN-140](/kb/rules/e-stk-plan-2/#e-stk-plan-140)).
4. Fill target defaults ([E-STK-PLAN-145](/kb/rules/e-stk-plan-2/#e-stk-plan-145)), then set company from the Pick List and, for an order, customer from that order.

**Formula**

target quantity = (`picked_qty` - `delivered_qty`) / `conversion_factor`

**Evidence** [pick_list.py L2088–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2088-L2139) `map_pl_locations`

**Tests cited** `TestPickList.test_pick_list_with_and_without_so`, `TestPickList.test_create_second_delivery_note_with_fully_delivered_location`

---

<a id="e-stk-plan-138"></a>

### E-STK-PLAN-138 · Remaining serial text

`calculation` · trigger `called-by:map_pl_locations; called-by:update_common_item_properties; called-by:get_packed_serial_nos` · applies to Delivery Note, Sales Invoice, Stock Entry · confidence high

The serial numbers offered for a Pick List row are its full serial text when nothing of it has moved yet. For a partly moved row, the serial numbers already taken by submitted vouchers ([E-STK-PLAN-139](/kb/rules/e-stk-plan-2/#e-stk-plan-139)) are removed, ignoring letter case, and the first remaining ones are joined by line breaks, at most as many as the integer part of picked minus moved quantity (not below zero). Deliveries measure movement by `delivered_qty`, transfers by `transferred_qty`.

**Conditions**

- Moved serial numbers are looked up only for rows that have serial text and a non-zero moved quantity.
- Bundle component rows use a moved set taken from packed rows of submitted deliveries instead (`get_delivered_component_serial_nos`).

**Edge cases**

- A partly moved row without serial text yields an empty text.

**Formula**

limit = max(integer(`picked_qty` - moved quantity), 0)

**Evidence** [pick_list.py L2142–2148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2142-L2148) `get_moved_serial_nos`; [pick_list.py L2151–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2151-L2161) `get_pending_serial_nos`; [pick_list.py L2509–2509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2509-L2509) `update_common_item_properties`; [packed_item.py L719–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L719-L727) `get_packed_serial_nos`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_gets_only_undelivered_serial_nos`, `TestPickList.test_next_delivery_from_pick_list_after_an_unpicked_serial_no_gets_its_pending_qty`, `TestPickList.test_next_stock_entry_from_pick_list_gets_only_untransferred_serial_nos`

---

<a id="e-stk-plan-139"></a>

### E-STK-PLAN-139 · Identify consumed entries

`integration` · trigger `called-by:get_moved_serial_nos; called-by:remove_delivered_entries` · applies to Delivery Note, Sales Invoice, Stock Entry · confidence high

What has already moved for a Pick List row is read from the serial and batch bundles of submitted vouchers. Submitted Delivery Note Item, Sales Invoice Item and Stock Entry Detail rows that carry the row in `pick_list_item` are collected. The serial number, batch and quantity entries of their submitted, uncancelled `Outward` bundles are then grouped under the Pick List row.

**Conditions**

- No requested rows, or no matching voucher rows, gives an empty result.

**Edge cases**

- Inward bundles, such as returns, are not netted against what was taken.

**Evidence** [pick_list.py L2164–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2164-L2201) `get_moved_entries`; [selling_controller.py L1446–1448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1446-L1448) `remove_delivered_entries`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_skips_a_returned_serial_no`, `TestPickList.test_next_stock_entry_from_pick_list_skips_a_serial_no_moved_back_to_its_warehouse`

---

<a id="e-stk-plan-140"></a>

### E-STK-PLAN-140 · Map whole bundle parents

`calculation` · trigger `called-by:map_pl_locations; called-by:add_product_bundles_to_delivery_note (no caller found)` · applies to Delivery Note, Sales Invoice · confidence high

Bundle parent rows are not Pick List rows, so they are added from the Sales Order. For each bundle order row of the list that belongs to the order being mapped, the number of whole bundles still undelivered is computed from the components: picked minus delivered stock per component, fitted as whole bundles ([E-STK-PLAN-108](/kb/rules/e-stk-plan-1/#e-stk-plan-108)), taking the smallest result. A non-zero count is mapped from the Sales Order Item, divided by the target conversion factor (one if empty) and rounded at the target `qty` precision, linked to the Pick List and given a cost center.

**Conditions**

- With a non-empty row selection, only bundles having a selected component row are used.
- Bundles of other orders and bundles with a zero count are skipped.
- Only order rows that still exist are considered; quantities per bundle cover stock components only ([E-STK-PLAN-107](/kb/rules/e-stk-plan-1/#e-stk-plan-107)).

**Edge cases**

- The order row condition on delivered quantity and supplier delivery is not applied to bundle parent rows.
- All component rows of the bundle count toward the quantity, including unselected ones.
- A bundle with no stock component counts as zero.

**Formula**

target quantity = round(whole pending bundles / `conversion_factor`, `qty` precision)

**Evidence** [pick_list.py L2204–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2204-L2207) `add_product_bundles_to_delivery_note`; [pick_list.py L2210–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2210-L2245) `add_product_bundles_to_target`; [pick_list.py L1098–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1098-L1110) `PickList._compute_picked_qty_for_bundle`; [pick_list.py L1054–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1054-L1065) `PickList._get_product_bundles`

**Tests cited** `TestPickList.test_delivery_from_a_pick_list_skips_bundles_it_does_not_complete`, `TestPickList.test_second_delivery_note_maps_only_undelivered_bundles`

---

<a id="e-stk-plan-141"></a>

### E-STK-PLAN-141 · Create transfer draft

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_stock_entry; client (Create Stock Entry on a submitted non-Delivery Pick List)` · applies to Pick List, Stock Entry · confidence high

A draft Stock Entry is built from the Pick List data sent by the caller, not from a reload of the saved record; the user needs read permission on it and it must have locations. The entry takes the list name, purpose and company. The first matching source decides the content: the job card of the linked material request ([E-STK-PLAN-146](/kb/rules/e-stk-plan-2/#e-stk-plan-146)), else the work order ([E-STK-PLAN-147](/kb/rules/e-stk-plan-2/#e-stk-plan-147)), else the material request, else plain lines ([E-STK-PLAN-148](/kb/rules/e-stk-plan-2/#e-stk-plan-148)). The entry type is set to the standard type of the purpose. The result is returned without being saved.

**Conditions**

- The job card is read from the saved Material Request.

**Steps**

1. Build the entry and its rows.
2. Set the stock entry type.
3. If no rows were added, show a message that everything picked is already transferred and return nothing.
4. Otherwise fill missing values ([E-STK-PLAN-447](/kb/rules/e-stk-plan-4/#e-stk-plan-447)) and return the document data.

**Refused when**

- No read permission on the Pick List: permission error.
- No location rows: the user is told to add items.

**Edge cases**

- When nothing is left, the browser receives no document although its handler expects one.

**Evidence** [pick_list.py L2248–2279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2248-L2279) `create_stock_entry`; [pick_list.py L1265–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1265-L1267) `validate_item_locations`; [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`; [pick_list.js L253–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L253-L262) `<module>`

**Tests cited** `TestPickList.test_stock_entry_moves_only_the_picked_item`, `TestPickList.test_pick_list_partial_transfer_status`

---

<a id="e-stk-plan-142"></a>

### E-STK-PLAN-142 · Pending work order lookup

`report` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_pending_work_orders; client (work order field of Pick List)` · applies to Work Order, Pick List · confidence high

The work order selector requires permission on Pick List (not on Work Order) and passes the company check of [E-STK-PLAN-150](/kb/rules/e-stk-plan-2/#e-stk-plan-150). It returns name, company and planned start date of submitted work orders of that company whose status is neither `Completed` nor `Stopped`, whose `qty` exceeds `material_transferred_for_manufacturing`, and whose name contains the search text. Orders matching earlier in the name come first (no position counts as 99999), then by name, paged by the offset and integer page length.

**Refused when**

- No Pick List permission: permission error.
- Company check fails: refused as in [E-STK-PLAN-150](/kb/rules/e-stk-plan-2/#e-stk-plan-150).

**Edge cases**

- Without a company in the filters, the company condition matches no work order that has a company.

**Evidence** [pick_list.py L2282–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2282-L2303) `get_pending_work_orders`; [pick_list.js L43–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L43-L50) `<module>`

---

<a id="e-stk-plan-143"></a>

### E-STK-PLAN-143 · Item stock preview

`defaulting` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_item_details; client (item, unit and warehouse changes); called-by:PickList.onload (drafts)` · applies to Pick List · confidence high

The item detail lookup requires Pick List permission and returns the item stock unit and a row unit (the given `uom`, else the stock unit). A conversion factor is added only when a unit was given. With a warehouse it adds the Bin actual quantity of that warehouse (zero without a Bin). With a company it adds the sum of Bin actual quantities over that company's warehouses. When a draft Pick List is opened, these values are copied onto each row except the conversion factor.

**Conditions**

- The copy on open applies only to a draft with no pending action.

**Refused when**

- No Pick List permission: permission error.

**Edge cases**

- The company total is not coerced to zero and is empty without any Bin.
- Permission on the item itself is not checked.

**Evidence** [pick_list.py L2306–2320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2306-L2320) `get_item_details`; [pick_list.py L2323–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2323-L2328) `get_actual_qty`; [get_item_details.py L1974–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1974-L1984) `get_company_total_stock`; [pick_list.py L119–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L119-L126) `PickList.onload`

**Tests cited** `TestPickList.test_draft_pick_list_loads_with_the_ordered_conversion_factor`

---

<a id="e-stk-plan-144"></a>

### E-STK-PLAN-144 · Cost center selection

`defaulting` · trigger `called-by:map_pl_locations; called-by:add_product_bundles_to_target` · applies to Delivery Note, Sales Invoice · confidence high

Each row mapped from a Pick List gets a cost center: the cost center of the target document's project; else the buying cost center from the Item Default of the item for the target company; else the buying cost center from the Item Default of the source row's item group for that company. The value is always written, so it is left empty when none is found, replacing whatever the row had.

**Conditions**

- The company is the target document's company at the time of mapping.

**Edge cases**

- Only the row's own item group is checked; parent groups are not searched.
- The buying cost center is used although the target is a sales document.

**Evidence** [pick_list.py L2331–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2331-L2332) `update_delivery_note_item`; [pick_list.py L2335–2343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2335-L2343) `update_child_item`; [pick_list.py L2346–2352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2346-L2352) `get_cost_center`

---

<a id="e-stk-plan-145"></a>

### E-STK-PLAN-145 · Finish outbound target

`integration` · trigger `called-by:map_pl_locations; called-by:set_delivery_note_missing_values (no caller found)` · applies to Delivery Note, Sales Invoice · confidence medium

After the rows of one order (or of the rows without order) are mapped, the target document fills its missing values, then collects the customer purchase order numbers, then recalculates taxes and totals, in that order. This runs once per order processed, before the company and customer are written.

**Open questions**

- Which prices or defaults the framework-level missing value routine of each target type changes is not covered here.

**Evidence** [pick_list.py L2355–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2355-L2356) `set_delivery_note_missing_values`; [pick_list.py L2359–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2359-L2362) `set_target_missing_values`; [pick_list.py L2135–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2135-L2139) `map_pl_locations`

---

<a id="e-stk-plan-146"></a>

### E-STK-PLAN-146 · Card transfer

`calculation` · trigger `called-by:create_stock_entry` · applies to Stock Entry, Job Card · confidence high

When the Pick List's material request belongs to a job card, the entry becomes a `Material Transfer for Manufacture` linked to the job card and its work order, based on a BOM (the semi-finished BOM if set, else the BOM number), with the job card project and work-in-progress warehouse. The finished quantity is the job card quantity less the quantity already transferred, not below zero. Each Pick List row with picked stock not yet transferred becomes an item row into that warehouse, carrying the job card item of its material request row.

**Conditions**

- Rows with `picked_qty` minus `transferred_qty` of zero or less are skipped.
- A row without a material request row, or whose row has no job card item, gets an empty job card item.

**Formula**

`fg_completed_qty` = max(`for_quantity` - `transferred_qty`, 0)

**Evidence** [pick_list.py L2369–2407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2369-L2407) `update_stock_entry_based_on_job_card`; [pick_list.py L2410–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2410-L2424) `get_job_card_items_by_material_request_item`; [pick_list.py L2493–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2493-L2495) `get_pending_transfer_stock_qty`

---

<a id="e-stk-plan-147"></a>

### E-STK-PLAN-147 · Order transfer

`integration` · trigger `called-by:create_stock_entry` · applies to Stock Entry, Work Order · confidence high

For a Pick List linked to a work order, the entry becomes a `Material Transfer for Manufacture` for that order. It takes the work order's company (replacing the Pick List company), BOM, multi-level flag and project, with finished quantity zero. Inspection requirement is copied from the work order's BOM when it has one. The target warehouse is the work-in-progress warehouse, except that it is left empty when that warehouse is a group and the work order skips transfer. Every row with picked stock not yet transferred moves into that target.

**Conditions**

- Rows with `picked_qty` minus `transferred_qty` of zero or less are skipped.

**Evidence** [pick_list.py L2427–2459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2427-L2459) `update_stock_entry_based_on_work_order`; [pick_list.py L2493–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2493-L2495) `get_pending_transfer_stock_qty`

**Tests cited** `TestPickList.test_stock_entry_from_work_order_pick_list_moves_picked_serials`, `TestPickList.test_stock_entry_from_work_order_pick_list_moves_an_alternative_item`

---

<a id="e-stk-plan-148"></a>

### E-STK-PLAN-148 · Other transfer destinations

`integration` · trigger `called-by:create_stock_entry` · applies to Stock Entry, Material Request · confidence high

Without job card and work order, each Pick List row with picked stock not yet transferred becomes an entry row, and the purpose stays that of the Pick List. For a material request list, the target warehouse of each row is the warehouse of its linked Material Request Item, or empty without a link. For a list without any reference, no target warehouse is set.

**Conditions**

- Rows with `picked_qty` minus `transferred_qty` of zero or less are skipped.
- Serial numbers already transferred are removed ([E-STK-PLAN-138](/kb/rules/e-stk-plan-2/#e-stk-plan-138)).

**Evidence** [pick_list.py L2462–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2462-L2477) `update_stock_entry_based_on_material_request`; [pick_list.py L2480–2490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2480-L2490) `update_stock_entry_items_with_no_reference`; [pick_list.py L2493–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2493-L2495) `get_pending_transfer_stock_qty`

**Tests cited** `TestPickList.test_get_items_keeps_pick_list_rows_on_stock_entry`, `TestPickList.test_stock_entry_moves_only_the_picked_item`

---

<a id="e-stk-plan-149"></a>

### E-STK-PLAN-149 · Transfer detail fields

`calculation` · trigger `called-by:update_stock_entry_based_on_job_card; called-by:update_stock_entry_based_on_work_order; called-by:update_stock_entry_based_on_material_request; called-by:update_stock_entry_items_with_no_reference` · applies to Stock Entry · confidence high

Each transfer row takes as stock quantity the picked quantity less the transferred quantity, unrounded. Its transaction quantity is that divided by the row conversion factor (one if empty), rounded at the Pick List row `qty` precision. It copies item code and name, both units, the conversion factor as stored, the picked warehouse as source, the material request and its row, remaining serial numbers, batch, the legacy tracking flag and the Pick List row name.

**Edge cases**

- Delivered quantity is not subtracted for transfers.
- The pending test is unrounded, so a tiny residue still produces a row.

**Formula**

`transfer_qty` = `picked_qty` - `transferred_qty`; `qty` = round(`transfer_qty` / `conversion_factor`, precision)

**Evidence** [pick_list.py L2493–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2493-L2495) `get_pending_transfer_stock_qty`; [pick_list.py L2498–2513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2498-L2513) `update_common_item_properties`

**Tests cited** `TestPickList.test_stock_entry_transfers_the_picked_qty_in_a_fractional_uom`, `TestPickList.test_next_stock_entry_from_pick_list_gets_only_untransferred_serial_nos`

---

<a id="e-stk-plan-150"></a>

### E-STK-PLAN-150 · Company scope

`permission` · trigger `called-by:get_pick_list_query; called-by:get_pending_work_orders` · applies to Pick List · confidence high

The company passed to a Pick List selector is checked against the user's Company restrictions. A missing or empty company passes. A value that is not text is refused. A text value is refused when the user has a list of allowed companies applicable to Pick List and the value is not in it; a user without Company restrictions is not limited.

**Refused when**

- Company value of another type: validation error.
- Company outside the allowed list: permission error.

**Evidence** [pick_list.py L2528–2539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2528-L2539) `check_pick_list_company`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`

**Tests cited** `TestPickList.test_pick_list_query_refuses_a_company_that_is_not_text`, `TestPickList.test_pick_list_query_keeps_company_restricted_user_in_own_company`

---

<a id="e-stk-plan-151"></a>

### E-STK-PLAN-151 · Delivery list selector

`report` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_pick_list_query; client (Delivery Note, Get Items From Pick List)` · applies to Pick List · confidence high

The Pick List selector requires Pick List permission and a company that passes [E-STK-PLAN-150](/kb/rules/e-stk-plan-2/#e-stk-plan-150). It lists submitted `Delivery` Pick Lists of that company in status `Open` or `Partly Delivered` that have rows whose customer equals the requested one, where a row customer is the Sales Order customer, or the Pick List customer for rows without an order. User permission restrictions of both Pick List and Sales Order apply. Optional filters are an exact Sales Order and a partial match of the search text on any of the Pick List search fields.

**Steps**

1. Join list rows and, optionally, their orders.
2. Apply the filters and group by Pick List.
3. Return name, customer and the distinct matching order names, with commas replaced by line breaks.

**Refused when**

- No Pick List permission: permission error.
- No company given: the user is told to select one.
- Company outside restrictions: refused ([E-STK-PLAN-150](/kb/rules/e-stk-plan-2/#e-stk-plan-150)).

**Edge cases**

- The offset and page length arguments are ignored and no sort order is set.
- Only rows that pass the filters contribute to the listed order names.

**Evidence** [pick_list.py L2542–2595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2542-L2595) `get_pick_list_query`

**Tests cited** `TestPickList.test_pick_list_query_lists_pick_list_without_sales_order_for_its_customer`, `TestPickList.test_pick_list_query_follows_user_permissions`

---

<a id="e-stk-plan-152"></a>

### E-STK-PLAN-152 · Delivered component totals

`calculation` · trigger `called-by:PickList.update_bundle_delivered_qty; called-by:get_delivered_component_serial_nos` · applies to Pick List, Delivery Note, Sales Invoice · confidence high

Delivered bundle components are totalled from packed rows. For this Pick List and the requested order rows, submitted Delivery Note items and submitted Sales Invoice items of stock-updating invoices are joined to their Packed Item rows. Packed quantity is summed with its sign, then combined across both document types by order row, component item, warehouse and batch (empty when none). The serial numbers are collected per key in lower case.

**Conditions**

- Item rows must have `docstatus` 1 and the Pick List in `against_pick_list`.
- Sales Invoices count only with `update_stock` set.

**Evidence** [pick_list.py L2598–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2607) `get_delivered_bundle_component_qty`; [pick_list.py L2610–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2610-L2650) `get_delivered_packed_items`; [packed_item.py L734–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L734-L736) `get_delivered_component_serial_nos`

**Tests cited** `TestPickList.test_bundle_delivery_from_pick_list_keeps_the_picked_batch`, `TestPickList.test_bundle_delivery_from_pick_list_keeps_the_picked_serial_nos`, `TestPickList.test_bundle_invoice_from_pick_list_keeps_the_picked_warehouse_and_serial_nos`, `TestPickList.test_delivery_note_and_sales_invoice_both_count_as_delivered`

---

<a id="e-stk-plan-153"></a>

### E-STK-PLAN-153 · Count validation sequence

`automation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Adjustment purpose exits through its own validation. Otherwise check standard costs and item existence, default missing difference account and cost center from company stock adjustment account and cost center, check posting time and round quantities. Prepare current then new bundles, check duplicates, prune unchanged rows and validate surviving bundles and data. Renumber if needed, check expense and opening, normalize customer goods and serials then compute totals. Check capacity, dimension use and mandatory dimensions and whole stock units before checking reservations only on submission.

**Conditions**

- Adjustment entries leave the ordinary flow immediately.
- For ordinary counts, only the submit action checks reservations during validation.

**Steps**

1. Otherwise check standard costs and item existence, default missing difference account and cost center from company stock adjustment account and cost center, check posting time and round quantities.
2. Prepare current then new bundles, check duplicates, prune unchanged rows and validate surviving bundles and data.
3. Renumber if needed, check expense and opening, normalize customer goods and serials then compute totals.
4. Check capacity, dimension use and mandatory dimensions and whole stock units before checking reservations only on submission.

**Refused when**

- Previously submitted bundles are refused as in [E-STK-PLAN-372](/kb/rules/e-stk-plan-4/#e-stk-plan-372).
- Missing required dimensions block the row as in [E-STK-PLAN-373](/kb/rules/e-stk-plan-4/#e-stk-plan-373).
- The whole-unit check reports fractional amounts under [E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388).

**Edge cases**

- Otherwise check standard costs and item existence, default missing difference account and cost center from company stock adjustment account and cost center, check posting time and round quantities.

**Evidence** [stock_reconciliation.py L80–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L116) `StockReconciliation.validate`

---

<a id="e-stk-plan-154"></a>

### E-STK-PLAN-154 · Report-only reset

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence medium

Require valuation comparison origin, default company adjustment account and cost center when blank, check posting time and expense account. Cache expected adjustment plans per item and warehouse at posting timestamp excluding this voucher. Compare ordered multisets sorted by batch or null, sorted serials, quantity rounded to six places and rate, comparing rates at first row precision. Check reservations only for submit.

**Conditions**

- Require valuation comparison origin, default company adjustment account and cost center when blank, check posting time and expense account.
- Check reservations only for submit.

**Steps**

1. Cache expected adjustment plans per item and warehouse at posting timestamp excluding this voucher.
2. Compare ordered multisets sorted by batch or null, sorted serials, quantity rounded to six places and rate, comparing rates at first row precision.
3. Check reservations only for submit.

**Refused when**

- Missing or invalid plan reports the reason or absence of transactions.
- Different count, key or rounded rate requires regenerating from valuation comparison.
- Manual adjustment purpose is restricted to the report.

**Open questions**

- Which historical valuation exceptions in the external replay engine affect the input holdings for [E-STK-PLAN-397](/kb/rules/e-stk-plan-4/#e-stk-plan-397) through [E-STK-PLAN-400](/kb/rules/e-stk-plan-4/#e-stk-plan-400)?

**Evidence** [stock_reconciliation.py L118–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L118-L135) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L366–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L366-L446) `<module>`; [valuation_adjustment.py L59–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L59-L71) `<module>`

---

<a id="e-stk-plan-155"></a>

### E-STK-PLAN-155 · Reset value differences

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For each reset group give only its first row previous ledger quantity, current amount from ledger value and current rate from ledger value divided by quantity when nonzero. Use zero otherwise. Round rate and amounts at their respective precisions. Round quantity delta at quantity precision, amount delta at difference precision and sum amount deltas at header precision.

**Conditions**

- For each reset group give only its first row previous ledger quantity, current amount from ledger value and current rate from ledger value divided by quantity when nonzero.
- Use zero otherwise.

**Steps**

1. Use zero otherwise.
2. Round rate and amounts at their respective precisions.
3. Round quantity delta at quantity precision, amount delta at difference precision and sum amount deltas at header precision.

**Formula**

Row amount equals quantity times rate rounded to amount precision. Each difference equals new less current.

**Evidence** [stock_reconciliation.py L118–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L118-L135) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L430–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L430-L434) `<module>`; [valuation_adjustment.py L448–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L448-L462) `<module>`

---

<a id="e-stk-plan-156"></a>

### E-STK-PLAN-156 · Bundle synchronization

`state` · trigger `on_update` · applies to Stock Reconciliation · confidence high

Run inherited update first and synchronize serial and batch bundles with validation bypass requested.

**Conditions**

- This update runs after the inherited update routine.

**Evidence** [stock_reconciliation.py L137–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L137-L139) `StockReconciliation.on_update`

---

<a id="e-stk-plan-157"></a>

### E-STK-PLAN-157 · Dimension restriction

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For each configured dimension test its source field. A truthy current balance without explicit batch precludes supplying that dimension, when this check is reached. Zero balance and explicit batches bypass this check.

**Conditions**

- For each configured dimension test its source field.
- A truthy current balance without explicit batch precludes supplying that dimension, when this check is reached.

**Steps**

1. A truthy current balance without explicit batch precludes supplying that dimension, when this check is reached.
2. Zero balance and explicit batches bypass this check.

**Refused when**

- Report the row and dimension and explain the opening-only restriction.

**Edge cases**

- Zero balance and explicit batches bypass this check.
- The test reads each dimension's source field and runs after unchanged rows are removed and totals are set, so a removed row is never refused.

**Porting notes**

- Duplicate detection and the balance lookup key dimensions by their `fieldname`, while this refusal reads `source_fieldname`. Confirm whether the two can differ before unifying them.

**Evidence** [stock_reconciliation.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L141-L150) `StockReconciliation.validate_inventory_dimension`

**Tests cited** `TestStockReconciliation.test_opening_stock_is_checked_per_inventory_dimension`

---

<a id="e-stk-plan-158"></a>

### E-STK-PLAN-158 · Posting order

`automation` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

For report adjustments post the reset then general ledger then future reposting and return. Otherwise establish standard costs, build current and legacy bundles, post stock, check each linked current bundle for future batch shortages, then post accounts and request future reposting.

**Conditions**

- For report adjustments post the reset then general ledger then future reposting and return.
- Otherwise establish standard costs, build current and legacy bundles, post stock, check each linked current bundle for future batch shortages, then post accounts and request future reposting.

**Refused when**

- A batch deficit detected after stock posting blocks the action unless permitted under [E-STK-PLAN-394](/kb/rules/e-stk-plan-4/#e-stk-plan-394).

**Edge cases**

- Otherwise establish standard costs, build current and legacy bundles, post stock, check each linked current bundle for future batch shortages, then post accounts and request future reposting.

**Evidence** [stock_reconciliation.py L152–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L165) `StockReconciliation.on_submit`; [stock_reconciliation.py L167–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L167-L173) `StockReconciliation.validate_future_batch_quantity`

**Tests cited** `TestStockReconciliation.test_backdated_reconciliation_cannot_take_batch_qty_a_later_entry_used`

---

<a id="e-stk-plan-159"></a>

### E-STK-PLAN-159 · Create effective cost

`state` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Unless invoked `via_item_standard_cost` skip blank codes, already created items, nonstandard valuation and zero rates. Where cost exists compare entered and posting-date standard rates at valuation precision and skip equal rates. Insert and submit one Item Standard Cost per qualifying item with company, posting date, entered rate and reconciliation reference.

**Conditions**

- Unless invoked `via_item_standard_cost` skip blank codes, already created items, nonstandard valuation and zero rates.
- Where cost exists compare entered and posting-date standard rates at valuation precision and skip equal rates.

**Steps**

1. Where cost exists compare entered and posting-date standard rates at valuation precision and skip equal rates.
2. Insert and submit one Item Standard Cost per qualifying item with company, posting date, entered rate and reconciliation reference.

**Edge cases**

- Unless invoked `via_item_standard_cost` skip blank codes, already created items, nonstandard valuation and zero rates.
- When a standard cost exists only with a later effective date, no rate is effective on the posting date and the lookup counts as zero, so any non-zero entered rate creates a new Item Standard Cost.
- The new record takes the entered rate unrounded, and only the first qualifying row per item is used.

**Evidence** [stock_reconciliation.py L175–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L175-L206) `StockReconciliation.set_standard_cost_from_reconciliation`; [stock_reconciliation.py L1640–1641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1640-L1641) `is_standard_cost_item`

---

<a id="e-stk-plan-160"></a>

### E-STK-PLAN-160 · Undo standard cost

`state` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

Skip calls `via_item_standard_cost`. Consider only submitted costs referencing this reconciliation and created strictly after it. Keep those with stock activity on or after effective date. Flag remaining records as `from_source_reconciliation` and cancel.

**Conditions**

- Skip calls `via_item_standard_cost`.
- Consider only submitted costs referencing this reconciliation and created strictly after it.
- Keep those with stock activity on or after effective date.

**Steps**

1. Consider only submitted costs referencing this reconciliation and created strictly after it.
2. Keep those with stock activity on or after effective date.
3. Flag remaining records as `from_source_reconciliation` and cancel.

**Edge cases**

- Skip calls `via_item_standard_cost`.

**Evidence** [stock_reconciliation.py L208–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L208-L233) `StockReconciliation.cancel_created_item_standard_cost`

---

<a id="e-stk-plan-161"></a>

### E-STK-PLAN-161 · Cancellation stages

`automation` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

Ignore linked GL, stock ledger, valuation repost, serial and batch bundle and standard cost documents. Check reservations before reversing either report reset or ordinary stock. Reverse accounts and repost future effects. Only ordinary cancellation clears tracking links and marks bundles cancelled as detailed in [E-STK-PLAN-391](/kb/rules/e-stk-plan-4/#e-stk-plan-391) and attempts cost cancellation.

**Conditions**

- Check reservations before reversing either report reset or ordinary stock.
- Only ordinary cancellation clears tracking links and marks bundles cancelled as detailed in [E-STK-PLAN-391](/kb/rules/e-stk-plan-4/#e-stk-plan-391) and attempts cost cancellation.

**Steps**

1. Check reservations before reversing either report reset or ordinary stock.
2. Reverse accounts and repost future effects.
3. Only ordinary cancellation clears tracking links and marks bundles cancelled as detailed in [E-STK-PLAN-391](/kb/rules/e-stk-plan-4/#e-stk-plan-391) and attempts cost cancellation.

**Edge cases**

- Only ordinary cancellation clears tracking links and marks bundles cancelled as detailed in [E-STK-PLAN-391](/kb/rules/e-stk-plan-4/#e-stk-plan-391) and attempts cost cancellation.

**Evidence** [stock_reconciliation.py L235–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L235-L257) `StockReconciliation.on_cancel`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_cancellation_future_negative_stock`, `TestStockReconciliation.test_serial_no_cancellation`, `TestStockReconciliation.test_sabb_cancel_on_stock_reco_cancellation`

---

<a id="e-stk-plan-162"></a>

### E-STK-PLAN-162 · Legacy current bundle

`state` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

For legacy rows without current bundle, with nonzero current stock and current serial text or batch, create an unsubmitted nonrejected bundle dated to the voucher with item, warehouse, company and row links. Negate current stock, using outward for positive starting balances and inward otherwise. Supply parsed current serials or batch with original current quantity as available. Persist current bundle and clear current serial text.

**Conditions**

- For legacy rows without current bundle, with nonzero current stock and current serial text or batch, create an unsubmitted nonrejected bundle dated to the voucher with item, warehouse, company and row links.
- Negate current stock, using outward for positive starting balances and inward otherwise.

**Steps**

1. Negate current stock, using outward for positive starting balances and inward otherwise.
2. Supply parsed current serials or batch with original current quantity as available.
3. Persist current bundle and clear current serial text.

**Evidence** [stock_reconciliation.py L259–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L259-L297) `StockReconciliation.make_bundle_for_current_qty`

**Tests cited** `TestStockReconciliation.test_serial_batch_fields_reconciliation_counts_reserved_serial_nos`, `TestStockReconciliation.test_serial_batch_fields_reconciliation_of_a_batch_keeps_reserved_serial_nos`

---

<a id="e-stk-plan-163"></a>

### E-STK-PLAN-163 · Company standard rate

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Skip calls `via_item_standard_cost` and blank or nonstandard items. Before ordinary pruning check opening rates and collect nonzero numeric rates rounded at row valuation precision by item. Check warehouse coverage for each collected rate.

**Conditions**

- Skip calls `via_item_standard_cost` and blank or nonstandard items.
- Before ordinary pruning check opening rates and collect nonzero numeric rates rounded at row valuation precision by item.
- Check warehouse coverage for each collected rate.

**Steps**

1. Before ordinary pruning check opening rates and collect nonzero numeric rates rounded at row valuation precision by item.
2. Check warehouse coverage for each collected rate.

**Refused when**

- An item without existing company cost requires a positive opening rate.
- Unequal rounded nonzero rates for an item require one company-wide rate.

**Edge cases**

- Skip calls `via_item_standard_cost` and blank or nonstandard items.

**Evidence** [stock_reconciliation.py L299–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L299-L340) `StockReconciliation.validate_standard_cost_items`; [stock_reconciliation.py L1640–1641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1640-L1641) `is_standard_cost_item`

---

<a id="e-stk-plan-164"></a>

### E-STK-PLAN-164 · Revaluation coverage

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

When a counted row's entered rate would change a standard cost, the reconciliation must cover every stocked warehouse of the item. The check is skipped when the item has no submitted Item Standard Cost for the company, or when the entered rate equals, as numbers, the rate effective on the posting date. Otherwise the warehouses of all reconciliation rows for that item are compared with the warehouses of the company whose Bin for the item holds a nonzero `actual_qty`, including a negative one. That Bin figure is the stock on hand now, so a backdated reconciliation is judged by present stock and not by stock on the posting date.

**Conditions**

- A submitted Item Standard Cost exists for the item and company.
- The entered rate differs from the standard rate effective on the posting date.

**Refused when**

- Missing stocked warehouses are listed with a choice to add them or use standard cost maintenance.

**Edge cases**

- The effective rate is compared without rounding.
- A standard cost that takes effect after the posting date still counts as existing. No rate is then effective, which compares as zero, so any nonzero entered rate requires all stocked warehouses.

**Evidence** [stock_reconciliation.py L342–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L342-L362) `StockReconciliation.validate_rate_change_covers_stocked_warehouses`; [stock_reconciliation.py L1625–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1625-L1637) `get_stocked_warehouses`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L368–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L368-L377) `has_item_standard_cost`

---

<a id="e-stk-plan-165"></a>

### E-STK-PLAN-165 · Tracking requirement

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Restrict initial processing to requested detail if specified and coded tracked items. Without legacy mode, full reconciliation or selected bundle, switch to legacy when batch or serial text exists. Otherwise require selection immediately for nonzero numeric new stock or for batch items missing warehouse or having a nonzero prior balance. Defer other cases until pruning, then require every surviving tracked item to have one of these modes.

**Conditions**

- Restrict initial processing to requested detail if specified and coded tracked items.
- Without legacy mode, full reconciliation or selected bundle, switch to legacy when batch or serial text exists.
- Otherwise require selection immediately for nonzero numeric new stock or for batch items missing warehouse or having a nonzero prior balance.
- Defer other cases until pruning, then require every surviving tracked item to have one of these modes.

**Steps**

1. Without legacy mode, full reconciliation or selected bundle, switch to legacy when batch or serial text exists.
2. Otherwise require selection immediately for nonzero numeric new stock or for batch items missing warehouse or having a nonzero prior balance.
3. Defer other cases until pruning, then require every surviving tracked item to have one of these modes.

**Refused when**

- Missing tracking selection identifies row and item and requests a bundle.

**Edge cases**

- Without legacy mode, full reconciliation or selected bundle, switch to legacy when batch or serial text exists.
- Otherwise require selection immediately for nonzero numeric new stock or for batch items missing warehouse or having a nonzero prior balance.

**Evidence** [stock_reconciliation.py L364–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L364-L398) `StockReconciliation.set_current_serial_and_batch_bundle`; [stock_reconciliation.py L550–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L550-L563) `StockReconciliation.validate_serial_and_batch_bundle`; [stock_reconciliation.py L565–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L565-L570) `StockReconciliation.throw_missing_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_save_get_items_rows_with_use_serial_batch_fields_disabled`, `TestStockReconciliation.test_changed_serial_row_requires_bundle_when_use_serial_batch_fields_disabled`, `TestStockReconciliation.test_zero_qty_batch_row_requires_bundle_when_warehouse_has_stock`

---

<a id="e-stk-plan-166"></a>

### E-STK-PLAN-166 · Selected current values

`state` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

For a specific selection outside full mode skip when no current package resolves. Otherwise use its link and absolute average and, for nonzero total, absolute quantity. In save mode require current quantity, submit a draft current bundle against an already submitted voucher and persist link, quantity and rate. Fill falsy entered rates from current unless explicitly zero with zero allowed.

**Conditions**

- For a specific selection outside full mode skip when no current package resolves.
- Otherwise use its link and absolute average and, for nonzero total, absolute quantity.
- In save mode require current quantity, submit a draft current bundle against an already submitted voucher and persist link, quantity and rate.
- Fill falsy entered rates from current unless explicitly zero with zero allowed.

**Steps**

1. Otherwise use its link and absolute average and, for nonzero total, absolute quantity.
2. In save mode require current quantity, submit a draft current bundle against an already submitted voucher and persist link, quantity and rate.
3. Fill falsy entered rates from current unless explicitly zero with zero allowed.

**Refused when**

- Save mode with no current quantity prompts for item quantity.

**Edge cases**

- Otherwise use its link and absolute average and, for nonzero total, absolute quantity.

**Evidence** [stock_reconciliation.py L400–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L400-L445) `StockReconciliation.set_current_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_zero_rate_kept_on_a_row_with_a_selected_batch_bundle`, `TestStockReconciliation.test_form_filled_zero_rate_takes_the_bundle_rate`, `TestStockReconciliation.test_selected_serial_no_out_of_stock_has_zero_current_qty`

---

<a id="e-stk-plan-167"></a>

### E-STK-PLAN-167 · Full current snapshot

`state` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

Outside a specific selection, a tracked row gets a current-stock bundle. Legacy-field rows are skipped unless saving. The bundle is a new outward one, or the existing current bundle with its entries emptied. Serialized items get one entry of minus one per serial in stock at the posting instant, and batch-only items get the negated balance of each batch at that instant.

**Conditions**

- The item has serial or batch tracking and the row is not handled by the specific-selection path.
- Legacy-field rows take part only in save mode.

**Steps**

1. Reload the current bundle and clear it, or build one with company, item, warehouse, posting time and voucher type.
2. For serialized items look up serials as of the posting instant with `ignore_warehouse` and `ignore_reserved_stock` set, and add each with its recorded warehouse.
3. For batch-only items read balances for stock levels, ignoring reservations and this voucher, and add each batch with the negated quantity and the row warehouse.

**Edge cases**

- The serial lookup does not request the batch, so the entry batch is left empty here even for items tracked by both.
- Stock Reservation Entry holds do not reduce the serial list, although serials held by unconsolidated POS invoices are still left out.

**Porting notes**

- Zero and negative batch balances are dropped by the shared batch lookup, so the batch snapshot holds only positive lots.

**Evidence** [stock_reconciliation.py L447–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L447-L517) `StockReconciliation.set_current_serial_and_batch_bundle`; [serial_and_batch_bundle.py L3165–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3165-L3206) `get_available_serial_nos`; [serial_and_batch_bundle.py L3904–3906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3906) `get_auto_batch_nos`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_batch_wise_reconciliation_counts_reserved_batch_qty`, `TestStockReconciliation.test_reconcile_all_serial_nos_of_an_item_allowing_negative_stock_with_reserved_stock`

---

<a id="e-stk-plan-168"></a>

### E-STK-PLAN-168 · Persist snapshot

`state` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

A current bundle with no entries is not saved. The function then returns when a single detail was requested and otherwise moves to the next row. A populated bundle is saved, and the row takes its name and the absolute total quantity and average rate. In save mode the row and the current bundle are both backdated to one second before the creation time of the row's new bundle (`serial_and_batch_bundle`).

**Conditions**

- The row went through the current-stock snapshot.
- Backdating and database writes happen only when `save` is set.

**Steps**

1. Save the bundle and copy its name, absolute `total_qty` and absolute `avg_rate` to the row.
2. In save mode, read the creation time of `serial_and_batch_bundle` and subtract one second.
3. Write the current fields and that time to the row, and write the time, voucher number and requested detail to the current bundle.

**Edge cases**

- When bulk processing in save mode, the detail link written to the current bundle is empty because no detail was requested.

**Open questions**

- A save-mode row without a new bundle still reads a creation time for an empty name. What time does the framework return then? No caller passing `save` was found in the shipped source.

**Evidence** [stock_reconciliation.py L518–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L518-L548) `StockReconciliation.set_current_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_update_stock_reconciliation_while_reposting`

---

<a id="e-stk-plan-169"></a>

### E-STK-PLAN-169 · Selection invalidation

`state` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

With a current bundle read both entry lists by index, using serial or fallback batch. Only identifiers in new but absent from old clear the current link and delete that bundle. Otherwise reuse its name and current rate, ignoring removals, quantity and order changes. When rebuilding duplicate the selection outward without automatic save.

**Conditions**

- Only identifiers in new but absent from old clear the current link and delete that bundle.
- Otherwise reuse its name and current rate, ignoring removals, quantity and order changes.
- When rebuilding duplicate the selection outward without automatic save.

**Steps**

1. Only identifiers in new but absent from old clear the current link and delete that bundle.
2. Otherwise reuse its name and current rate, ignoring removals, quantity and order changes.
3. When rebuilding duplicate the selection outward without automatic save.

**Edge cases**

- Only identifiers in new but absent from old clear the current link and delete that bundle.
- Otherwise reuse its name and current rate, ignoring removals, quantity and order changes.

**Evidence** [stock_reconciliation.py L572–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L572-L595) `StockReconciliation.get_bundle_for_specific_serial_batch`; [stock_reconciliation.py L657–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L657-L679) `StockReconciliation.has_change_in_serial_batch`

**Tests cited** `TestStockReconciliation.test_not_reconcile_all_batch`, `TestStockReconciliation.test_not_reconcile_all_serial_nos`

---

<a id="e-stk-plan-170"></a>

### E-STK-PLAN-170 · Specific selection balance

`calculation` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

Determine membership of nonempty selected serials at posting timestamp for item, warehouse and voucher, otherwise use an empty set. Keep serial or batchless entries only if serial is present, using entry quantity. For pure batches query full balance excluding this voucher, including reserved and negative stock and skipping future checks. Drop zero quantities and negate retained entries. Only for nonzero signed sum save the filtered duplicate, set current quantity and return it.

**Conditions**

- Determine membership of nonempty selected serials at posting timestamp for item, warehouse and voucher, otherwise use an empty set.
- Keep serial or batchless entries only if serial is present, using entry quantity.
- For pure batches query full balance excluding this voucher, including reserved and negative stock and skipping future checks.
- Only for nonzero signed sum save the filtered duplicate, set current quantity and return it.

**Steps**

1. Keep serial or batchless entries only if serial is present, using entry quantity.
2. For pure batches query full balance excluding this voucher, including reserved and negative stock and skipping future checks.
3. Drop zero quantities and negate retained entries.
4. Only for nonzero signed sum save the filtered duplicate, set current quantity and return it.

**Edge cases**

- Only for nonzero signed sum save the filtered duplicate, set current quantity and return it.

**Formula**

Current stock equals sum of retained quantities before negation.

**Evidence** [stock_reconciliation.py L597–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L597-L634) `StockReconciliation.get_bundle_for_specific_serial_batch`; [stock_reconciliation.py L636–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L636-L655) `StockReconciliation.get_serial_nos_in_stock`

**Tests cited** `TestStockReconciliation.test_not_reconcile_all_batch`, `TestStockReconciliation.test_not_reconcile_all_serial_nos`, `TestStockReconciliation.test_specific_serial_no_without_serial_no_wise_valuation_moves_stock`, `TestStockReconciliation.test_selected_serial_no_out_of_stock_has_zero_current_qty`

---

<a id="e-stk-plan-171"></a>

### E-STK-PLAN-171 · Count precision

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Leave empty string and null quantities untouched. Coerce others to float and round only positive values at row quantity precision so small negatives remain rejectable.

**Conditions**

- Coerce others to float and round only positive values at row quantity precision so small negatives remain rejectable.

**Edge cases**

- Leave empty string and null quantities untouched.

**Formula**

Positive count equals precision-rounded input.

**Evidence** [stock_reconciliation.py L681–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L681-L689) `StockReconciliation.round_row_qty`

**Tests cited** `TestStockReconciliation.test_row_qty_is_rounded_to_its_precision`, `TestStockReconciliation.test_negative_row_qty_is_rejected_before_rounding`

---

<a id="e-stk-plan-172"></a>

### E-STK-PLAN-172 · Copy current tracking inward

`state` · trigger `validate` · applies to Stock Reconciliation · confidence high

For coded nonlegacy rows with current bundle but no new one and quantity unequal to zero, default blank quantity and rate from absolute current total and average. Copy current bundle inward to row warehouse with positive magnitudes, clearing outward flags. Use entered rate including zero on every entry or absolute original rates when blank. Recalculate and save ignoring permissions then set new link.

**Conditions**

- For coded nonlegacy rows with current bundle but no new one and quantity unequal to zero, default blank quantity and rate from absolute current total and average.
- Use entered rate including zero on every entry or absolute original rates when blank.

**Steps**

1. Copy current bundle inward to row warehouse with positive magnitudes, clearing outward flags.
2. Use entered rate including zero on every entry or absolute original rates when blank.
3. Recalculate and save ignoring permissions then set new link.

**Refused when**

- A supplied quantity unequal to absolute current stock requires selecting new serials or batches.

**Edge cases**

- A blank quantity also counts as unequal to zero, so it is filled from the current total.
- The typed quantity is compared unrounded with the absolute bundle total, and only a literal zero skips the copy.

**Evidence** [stock_reconciliation.py L691–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L691-L717) `StockReconciliation.set_new_bundle_from_current`; [stock_reconciliation.py L719–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L719-L728) `StockReconciliation.set_new_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_reconcile_all_keeps_the_entered_qty_and_rate`

---

<a id="e-stk-plan-173"></a>

### E-STK-PLAN-173 · Single batch correction

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Skip uncoded and legacy rows. After handling copies, falsy quantity skips processing so the subsequent empty quantity fallback cannot run. For a linked bundle with truthy quantity, fetch batch-bearing entries and update only a sole entry with different absolute quantity, writing row quantity and value difference.

**Conditions**

- Skip uncoded and legacy rows.
- After handling copies, falsy quantity skips processing so the subsequent empty quantity fallback cannot run.
- For a linked bundle with truthy quantity, fetch batch-bearing entries and update only a sole entry with different absolute quantity, writing row quantity and value difference.

**Steps**

1. After handling copies, falsy quantity skips processing so the subsequent empty quantity fallback cannot run.
2. For a linked bundle with truthy quantity, fetch batch-bearing entries and update only a sole entry with different absolute quantity, writing row quantity and value difference.

**Edge cases**

- Skip uncoded and legacy rows.
- A batch entry whose absolute quantity already equals the row quantity is left alone, so a changed rate alone is not written to it.
- The entry is written directly to the database, without bundle validation.

**Formula**

`stock_value_difference` equals numeric `valuation_rate` times numeric qty.

**Evidence** [stock_reconciliation.py L719–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L719-L741) `StockReconciliation.set_new_serial_and_batch_bundle`; [stock_reconciliation.py L743–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L743-L760) `StockReconciliation.update_existing_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_blank_rate_on_a_bundle_row_keeps_the_draft_difference`

---

<a id="e-stk-plan-174"></a>

### E-STK-PLAN-174 · Keep tracked changes

`state` · trigger `validate` · applies to Stock Reconciliation · confidence high

Reset header difference before filtering. Always retain rows with current bundle, computing differences from its absolute quantity and average rate. With only new specific bundle outside full mode zero both current fields and compare against zero.

**Conditions**

- Reset header difference before filtering.
- With only new specific bundle outside full mode zero both current fields and compare against zero.

**Steps**

1. Always retain rows with current bundle, computing differences from its absolute quantity and average rate.
2. With only new specific bundle outside full mode zero both current fields and compare against zero.

**Evidence** [stock_reconciliation.py L762–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L762-L783) `StockReconciliation.remove_items_with_no_change`; [stock_reconciliation.py L766–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L766-L783) `StockReconciliation.remove_items_with_no_change._changed`

**Tests cited** `TestStockReconciliation.test_blank_rate_on_a_bundle_row_keeps_the_draft_difference`, `TestStockReconciliation.test_selected_serial_no_out_of_stock_has_zero_current_qty`

---

<a id="e-stk-plan-175"></a>

### E-STK-PLAN-175 · Empty row handling

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Without explicit batch or serial pass truthy configured inventory dimension values to dated balance lookup. When balance quantity, entered quantity and rate and stored current quantity are all falsy, retain nonzero stranded value immediately. Otherwise discard standard cost rows with no previous ledger in this branch.

**Conditions**

- Without explicit batch or serial pass truthy configured inventory dimension values to dated balance lookup.
- When balance quantity, entered quantity and rate and stored current quantity are all falsy, retain nonzero stranded value immediately.
- Otherwise discard standard cost rows with no previous ledger in this branch.

**Steps**

1. When balance quantity, entered quantity and rate and stored current quantity are all falsy, retain nonzero stranded value immediately.
2. Otherwise discard standard cost rows with no previous ledger in this branch.

**Edge cases**

- Without explicit batch or serial pass truthy configured inventory dimension values to dated balance lookup.
- Otherwise discard standard cost rows with no previous ledger in this branch.
- A row kept for stranded value returns before current quantity, rate or difference are set on it.
- A non-standard item with no previous ledger row and no inputs falls through to the unchanged comparison.

**Evidence** [stock_reconciliation.py L785–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L785-L809) `StockReconciliation.remove_items_with_no_change`; [stock_reconciliation.py L785–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L785-L809) `StockReconciliation.remove_items_with_no_change._changed`

**Tests cited** `TestStockReconciliation.test_adjustment_entry_writes_off_stranded_stock_value`, `TestStockReconciliation.test_adjustment_entry_clears_value_stranded_at_zero_qty`, `TestStockReconciliation.test_empty_serial_standard_cost_row_from_get_items_is_removed`

---

<a id="e-stk-plan-176"></a>

### E-STK-PLAN-176 · Detect changes and defaults

`defaulting` · trigger `validate` · applies to Stock Reconciliation · confidence high

Drop a row when quantity is null or identical, valuation is blank or equal at rate precision and serial text is absent or identical. Zero rate is explicit. For changes default null quantity to balance, null rate to balance rate only with nonzero rate or stock. Copy available serial text to current and, for ordinary reconciliation with truthy quantity and blank text, to entered serials. Refresh current quantity and rate and accumulate difference.

**Conditions**

- Drop a row when quantity is null or identical, valuation is blank or equal at rate precision and serial text is absent or identical.
- For changes default null quantity to balance, null rate to balance rate only with nonzero rate or stock.
- Copy available serial text to current and, for ordinary reconciliation with truthy quantity and blank text, to entered serials.

**Steps**

1. Zero rate is explicit.
2. For changes default null quantity to balance, null rate to balance rate only with nonzero rate or stock.
3. Copy available serial text to current and, for ordinary reconciliation with truthy quantity and blank text, to entered serials.
4. Refresh current quantity and rate and accumulate difference.

**Edge cases**

- Zero rate is explicit.
- Only a null quantity counts as not entered in this comparison, so an empty string differs from a numeric balance.
- Serial text is compared as a whole string, so the same serials in another order count as a change.

**Evidence** [stock_reconciliation.py L811–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L811-L839) `StockReconciliation.remove_items_with_no_change`; [stock_reconciliation.py L811–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L811-L839) `StockReconciliation.remove_items_with_no_change._changed`

**Tests cited** `TestStockReconciliation.test_no_change_row_removed_when_valuation_rate_is_blank`, `TestStockReconciliation.test_set_existing_stock_valuation_to_zero`

---

<a id="e-stk-plan-177"></a>

### E-STK-PLAN-177 · Prune and renumber

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

On partial removal replace the table, flag index changes and notify. Only when flagged renumber survivors from one after data validation.

**Conditions**

- An empty result stops validation.
- A nonempty proper subset requires replacement and reindexing.
- Renumber only when the change flag is set.

**Refused when**

- No surviving change raises an empty reconciliation error.

**Edge cases**

- Only when flagged renumber survivors from one after data validation.

**Evidence** [stock_reconciliation.py L841–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L841-L852) `StockReconciliation.remove_items_with_no_change`; [stock_reconciliation.py L965–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L965-L968) `StockReconciliation.change_row_indexes`

**Tests cited** `TestStockReconciliation.test_no_change_row_removed_when_valuation_rate_is_blank`

---

<a id="e-stk-plan-178"></a>

### E-STK-PLAN-178 · Draft value difference

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Round both quantities to row quantity precision. Use entered numeric rate including zero or balance rate for null or empty string. Save effective rate on row flags and add difference between independently rounded products to header without rounding the accumulator.

**Conditions**

- Use entered numeric rate including zero or balance rate for null or empty string.
- Save effective rate on row flags and add difference between independently rounded products to header without rounding the accumulator.

**Steps**

1. Use entered numeric rate including zero or balance rate for null or empty string.
2. Save effective rate on row flags and add difference between independently rounded products to header without rounding the accumulator.

**Formula**

Increment equals rounded new quantity times rate product less rounded current product, both at amount precision.

**Evidence** [stock_reconciliation.py L854–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L854-L871) `StockReconciliation.calculate_difference_amount`

**Tests cited** `TestStockReconciliation.test_difference_amount_for_zero_valuation_rate`, `TestStockReconciliation.test_blank_rate_on_a_bundle_row_keeps_the_draft_difference`

---

<a id="e-stk-plan-179"></a>

### E-STK-PLAN-179 · Collect count errors

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Build duplicate keys from item and warehouse followed by truthy serial, batch and configured dimension values in order. Collect row-specific errors alongside item errors and display them all before raising a combined validation failure.

**Conditions**

- Collect row-specific errors alongside item errors and display them all before raising a combined validation failure.

**Refused when**

- Repeated keys report duplicate stock locations.
- Serial text with falsy quantity requires nonzero stock.
- Both quantity and rate blank require at least one input.
- Negative numeric quantity is disallowed.
- Negative numeric rate is disallowed.
- Any collected errors abort after display.

**Evidence** [stock_reconciliation.py L873–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L873-L925) `StockReconciliation.validate_data`; [stock_reconciliation.py L874–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L874-L875) `StockReconciliation.validate_data._get_msg`; [stock_reconciliation.py L958–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L958-L963) `StockReconciliation.validate_data`

**Tests cited** `TestStockReconciliation.test_negative_row_qty_is_rejected_before_rounding`

---

<a id="e-stk-plan-180"></a>

### E-STK-PLAN-180 · Missing valuation fallback

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For truthy quantity with blank rate use dated item and warehouse ledger valuation. If falsy, read a buying Item Price in default currency without explicit ordering and divide a truthy rate by its unit factor, otherwise use Item valuation. Add rounded correction at amount precision relative to the rate used for draft difference.

**Conditions**

- For truthy quantity with blank rate use dated item and warehouse ledger valuation.
- If falsy, read a buying Item Price in default currency without explicit ordering and divide a truthy rate by its unit factor, otherwise use Item valuation.
- Add rounded correction at amount precision relative to the rate used for draft difference.

**Steps**

1. If falsy, read a buying Item Price in default currency without explicit ordering and divide a truthy rate by its unit factor, otherwise use Item valuation.
2. Add rounded correction at amount precision relative to the rate used for draft difference.

**Edge cases**

- If falsy, read a buying Item Price in default currency without explicit ordering and divide a truthy rate by its unit factor, otherwise use Item valuation.
- The ledger rate lookup passes no batch or inventory dimension, and the Item Price query does not filter by price list or validity date.

**Formula**

Correction equals quantity times new rate less flagged rate applied to the same quantity.

**Evidence** [stock_reconciliation.py L880–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L880-L880) `StockReconciliation.validate_data`; [stock_reconciliation.py L926–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L926-L956) `StockReconciliation.validate_data`

**Tests cited** `TestStockReconciliation.test_new_item_without_rate_takes_the_item_valuation_rate`, `TestStockReconciliation.test_rate_from_buying_price_in_another_uom_is_per_stock_uom`

---

<a id="e-stk-plan-181"></a>

### E-STK-PLAN-181 · Item and legacy validation

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Load cached item and check lifetime, disabled state, stock eligibility, tracking then cancellation. Catch the first exception for the row and append it to validation feedback. Only ordinary reconciliation in legacy mode requires matching explicit fields.

**Conditions**

- Catch the first exception for the row and append it to validation feedback.
- Only ordinary reconciliation in legacy mode requires matching explicit fields.

**Steps**

1. Catch the first exception for the row and append it to validation feedback.
2. Only ordinary reconciliation in legacy mode requires matching explicit fields.

**Refused when**

- Batch tracking requires batch number.
- Serial tracking requires serial text.
- Unavailable, expired, disabled, nonstock or cancelled items contribute eligibility errors.

**Edge cases**

- Only ordinary reconciliation in legacy mode requires matching explicit fields.

**Evidence** [stock_reconciliation.py L970–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L970-L1001) `StockReconciliation.validate_item`; [stock_reconciliation.py L977–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L977-L985) `StockReconciliation.validate_item.validate_serial_batch_items`

**Tests cited** `TestStockReconciliation.test_valid_batch`

---

<a id="e-stk-plan-182"></a>

### E-STK-PLAN-182 · Reserved quantity barrier

`validation` · trigger `validate and on_cancel` · applies to Stock Reconciliation · confidence high

Reserved stock blocks both the submission and the cancellation of a count that changes quantity. Ordinary rows count when `qty` differs from `current_qty`. Adjustment Entry rows are summed per item and warehouse and count when the absolute net change exceeds 1e-9. The reservation lookup ([E-STK-PLAN-251](/kb/rules/e-stk-plan-3/#e-stk-plan-251)) receives the changing items and the changing warehouses as two separate lists, so a reservation blocks when its item is in the first and its warehouse in the second, even if no row pairs them. Any returned pair refuses the action, whatever the stock reservation setting says (the barrier does not read it), and the quantity shown is the net open quantity (`reserved_qty` less `delivered_qty`, `transferred_qty` and `consumed_qty`) summed per item and warehouse.

**Conditions**

- The action is submit or cancel.
- At least one item and warehouse changes quantity.
- A submitted reservation with `delivered_qty` below `reserved_qty` and status outside Closed and Delivered matches the listed items and warehouses.

**Steps**

1. For report resets sum numeric differences per item and warehouse and retain absolute changes greater than one billionth.
2. Pass separate item and warehouse lists to reservation lookup.
3. Any returned mapping blocks the action.

**Refused when**

- Any returned pair refuses the submit or cancel and asks to un-reserve first. A single pair is named in one sentence and several pairs are listed, each with its reserved quantity, item and warehouse.

**Edge cases**

- Because items and warehouses are filtered independently, a reservation on one changed item in another changed row's warehouse also blocks, even if that exact pair is unchanged.
- Rows that change only valuation do not trigger the lookup for their pair.

**Evidence** [stock_reconciliation.py L115–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L115-L116) `StockReconciliation.validate`; [stock_reconciliation.py L134–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L134-L135) `StockReconciliation.validate_adjustment_entry`; [stock_reconciliation.py L244–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L251) `StockReconciliation.on_cancel`; [stock_reconciliation.py L1003–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1003-L1041) `StockReconciliation.validate_reserved_stock`; [stock_reconciliation.py L1043–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1043-L1053) `StockReconciliation.get_item_warehouses_changing_qty`; [stock_reservation_entry.py L1031–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1031-L1063) `get_sre_reserved_qty_for_items_and_warehouses`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-183"></a>

### E-STK-PLAN-183 · Stock movements reported to the putaway capacity check

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For the putaway capacity test a Stock Reconciliation reports one movement per item row, made of the row item, the row warehouse and the counted quantity (`qty`) less the current quantity (`current_qty`), with a missing value read as zero. A decrease is reported as a negative movement, so it offsets increases of the same item and warehouse when the check nets them (see [E-STK-PLAN-019](/kb/rules/e-stk-plan-1/#e-stk-plan-019)).

**Conditions**

- Ordinary validation of a Stock Reconciliation reaches the capacity check; an Adjustment Entry returns from validation earlier and is not checked.

**Edge cases**

- The difference is not rounded here.

**Formula**

movement = `qty` - `current_qty`

**Evidence** [stock_reconciliation.py L1055–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1055-L1057) `StockReconciliation.get_stock_movements`; [stock_reconciliation.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L81-L83) `StockReconciliation.validate`; [stock_reconciliation.py L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L108-L108) `StockReconciliation.validate`; [putaway_rule.py L538–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L538-L542) `validate_putaway_capacity`

**Tests cited** `TestPutawayRule.test_reconciliation_counts_only_the_stock_it_adds`

---

<a id="e-stk-plan-184"></a>

### E-STK-PLAN-184 · How a reconciliation chooses its stock ledger path

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

When stock is posted, an Adjustment Entry is handed wholly to the adjustment engine, which cancels the reset if the document status is 2 (cancelled) and posts it otherwise; no other step of this function then runs. Any other purpose that is being cancelled builds reversal entries only ([E-STK-PLAN-190](/kb/rules/e-stk-plan-2/#e-stk-plan-190)). On submission each row is taken in turn: a row whose counted quantity, valuation rate and current quantity are all zero or empty is treated only as a possible value write-off ([E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187)), a serial- or batch-tracked item goes to the paired-entry rule ([E-STK-PLAN-188](/kb/rules/e-stk-plan-2/#e-stk-plan-188)), and every other item goes to the balance replacement rule ([E-STK-PLAN-185](/kb/rules/e-stk-plan-2/#e-stk-plan-185)).

**Conditions**

- The all-empty test is made before the item tracking flags are read, so it applies to tracked items too.

**Steps**

1. Route an Adjustment Entry to the adjustment engine and stop.
2. Route a cancellation to the reversal builder and stop.
3. For each row, handle the all-empty case, then the tracked case, then the untracked case.

**Refused when**

- An item with neither serial nor batch tracking whose row carries a `serial_and_batch_bundle` is refused; the message names the row number and the item.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Select reset, tracked, value-only or ordinary movement by row. | Use E-STK-PLAN-216 for report resets and E-STK-PLAN-190 otherwise. |

**Evidence** [stock_reconciliation.py L1059–1093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1059-L1093) `StockReconciliation.update_stock_ledger`

**Tests cited** `TestStockReconciliation.test_stock_reco_for_serialized_item`, `TestStockReconciliation.test_stock_reco_for_batch_item`, `TestStockReconciliation.test_adjustment_entry_writes_off_stranded_stock_value`

---

<a id="e-stk-plan-185"></a>

### E-STK-PLAN-185 · Balance replacement for an untracked item

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

For an item without serial or batch tracking, the last uncancelled stock ledger entry of the item and warehouse up to the posting date and time is read. A blank (not merely zero) counted quantity is filled from that entry's balance quantity and a blank valuation rate from its valuation rate, each defaulting to zero. The row then produces no ledger entry when an earlier entry exists, the quantity equals its balance and either the rate equals its rate or the quantity is zero, or when no earlier entry exists and the quantity is zero or empty. Otherwise one entry carrying the new balance is added.

**Conditions**

- Purpose is not Adjustment Entry and the document is not being cancelled.
- The comparisons of quantity and rate are exact; neither side is rounded first.

**Steps**

1. Read the previous entry.
2. Fill blank quantity and rate only if a previous entry exists.
3. Check the required valuation rate.
4. Skip an unchanged row, otherwise append the entry.

**Refused when**

- A row with a nonzero quantity and no valuation rate is refused, naming item and row, unless the row has `allow_zero_valuation_rate` set.

**Edge cases**

- Without any earlier ledger entry, blank quantity and rate are left blank.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Replace balance at entered valuation in stock units. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1095–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1095-L1123) `StockReconciliation.update_stock_ledger`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`

**Tests cited** `TestStockReconciliation.test_reco_for_fifo`, `TestStockReconciliation.test_reco_for_moving_average`, `TestStockReconciliation.test_set_existing_stock_valuation_to_zero`

---

<a id="e-stk-plan-186"></a>

### E-STK-PLAN-186 · Posting the prepared reconciliation entries

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

If at least one entry was prepared, negative stock is permitted when the caller passed a true flag, and otherwise according to the Stock Settings field `allow_negative_stock` read as an integer. The entries are written to the stock ledger, batch quantities are then updated and the reserved-batch check runs ([E-STK-PLAN-218](/kb/rules/e-stk-plan-2/#e-stk-plan-218)). If no entry was prepared and the document status is 1 (submitted), the submission is refused; in any other status nothing happens.

**Conditions**

- Ordinary (not Adjustment Entry) posting on submission.

**Settings**

- Stock Settings `allow_negative_stock` supplies the permission when the caller did not grant it.

**Refused when**

- A submission that produced no stock ledger entry is refused and the user is asked to set quantity or valuation rate correctly.

**Edge cases**

- The ledger writer stores Stock Reconciliation entries even when their movement quantity is zero, because value or balance can change without movement; other voucher types drop zero-movement entries.
- An item that is not a stock item gets its ledger entry but no Bin update, and the user is told it was ignored.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Stock of the item in the warehouse for increases | Stock of the item in the warehouse for decreases | The prepared movements of each row. | Reversal entries of E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1125–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1125-L1137) `StockReconciliation.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L306–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L306-L331) `make_sl_entries`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_future_negative_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-187"></a>

### E-STK-PLAN-187 · Write-off of value left in an empty warehouse

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

For a row whose quantity, rate and current quantity are all empty or zero, the previous balance of the item and warehouse at the posting date and time is read. Only if its quantity is zero (across all batches, because the figure is for the whole item and warehouse) is the stranded value computed as the sum of value changes of all uncancelled prior ledger entries of that item and warehouse, excluding this voucher; otherwise it is zero. When that amount rounded at the precision of `difference_amount` is zero nothing is posted. Otherwise one entry is added that changes value by the negated unrounded amount, moves no quantity, keeps the previous valuation rate (zero if none) and is flagged `is_adjustment_entry`.

**Conditions**

- The row has no `qty`, no `valuation_rate` and no `current_qty`.
- The previous balance quantity is zero.

**Edge cases**

- The same rounding test prevents an entry whose accounting counterpart would round to zero.
- Carrying the previous rate forward avoids later lookups reading a zero rate.

**Formula**

value change = -(sum of prior `stock_value_difference`)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Stock of the item in the warehouse for increases | Stock of the item in the warehouse for decreases | The stranded value removed, with no quantity movement. | Reversed by the value-only mirror entry of E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1139–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1139-L1149) `StockReconciliation.get_balance_before_reconciliation`; [stock_reconciliation.py L1151–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1151-L1170) `StockReconciliation.get_stranded_stock_value`; [stock_reconciliation.py L1172–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1172-L1191) `StockReconciliation.make_adjustment_entry`; [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `get_stock_value_difference`

**Tests cited** `TestStockReconciliation.test_zeroing_a_batch_does_not_make_an_adjustment_entry`, `TestStockReconciliation.test_no_adjustment_entry_while_other_batches_hold_stock`, `TestStockReconciliation.test_adjustment_entry_writes_off_stranded_stock_value`, `TestStockReconciliation.test_adjustment_entry_clears_value_stranded_at_zero_qty`, `TestStockReconciliation.test_adjustment_entry_does_not_zero_out_backdated_stock`, `TestStockReconciliation.test_adjustment_entry_does_not_zero_out_backdated_stock_moving_average`

---

<a id="e-stk-plan-188"></a>

### E-STK-PLAN-188 · Paired entries for serial and batch items

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

For a serial- or batch-tracked item, if the row has a current bundle (`current_serial_and_batch_bundle`) an entry is first added that removes the current quantity, linked to that bundle at the current valuation rate. Then, independently, if the counted quantity differs from zero an entry is added that receives the counted quantity, with the row valuation rate as incoming rate and the new bundle (`serial_and_batch_bundle`). A count of zero therefore leaves only the removal entry.

**Conditions**

- No unchanged-row test is applied here; unchanged rows are removed earlier in validation.
- Both entries start from the common fields of [E-STK-PLAN-189](/kb/rules/e-stk-plan-2/#e-stk-plan-189).

**Edge cases**

- A tracked row without a current bundle only receives the counted quantity.

**Formula**

net movement = `qty` - `current_qty`

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Stock of the item in the warehouse for increases | Stock of the item in the warehouse for decreases | Removal of the current holding at its current rate, then receipt of the counted holding at the entered rate. | Reversal entries of E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1193–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1193-L1216) `StockReconciliation.get_sle_for_serialized_items`

**Tests cited** `TestStockReconciliation.test_stock_reco_for_serialized_item`, `TestStockReconciliation.test_stock_reco_for_batch_item`, `TestStockReconciliation.test_stock_reco_for_serial_and_batch_item`, `TestStockReconciliation.test_make_stock_zero_for_serial_batch_item`

---

<a id="e-stk-plan-189"></a>

### E-STK-PLAN-189 · Common fields of a reconciliation ledger entry

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

Each entry carries the company, item, warehouse, posting date and time, voucher type and number, the row name as voucher detail, the stock unit of the item, a movement quantity of zero, the row valuation rate (zero if empty) and a cancelled flag that is 1 only when the document status is 2. If the row names no batch (`batch_no`), the balance after the entry is set to the counted quantity rounded at the row quantity precision. On submission, a row that has a value in any inventory dimension field and lacks either a batch or a new bundle instead moves the row quantity, sets the balance field to zero and supplies the row valuation rate as incoming rate. Inventory dimensions are then applied ([E-STK-PLAN-450](/kb/rules/e-stk-plan-4/#e-stk-plan-450)).

**Conditions**

- A dimension counts when the row has a truthy value in the field named by the dimension record.

**Steps**

1. Build the common fields.
2. Set the rounded balance for rows without a batch.
3. Apply the cancellation or dimension override.
4. Copy inventory dimensions.

**Edge cases**

- Serial numbers typed on the row are parsed by this function but are not copied into the entry.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Use stock units and numeric valuation rate. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1218–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1218-L1249) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1276–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1276-L1283) `StockReconciliation.get_sle_for_items`

**Tests cited** `TestStockReconciliation.test_stock_reco_with_opening_stock_with_diff_inventory`, `TestStockReconciliation.test_opening_stock_is_checked_per_inventory_dimension`

---

<a id="e-stk-plan-190"></a>

### E-STK-PLAN-190 · Reversal entries on cancellation

`posting` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

Cancellation builds one reversal entry for every item row, including rows that posted nothing on submission, and a second entry without current mode for a row that has both a new and a current bundle. A row whose ledger entry was a value write-off (`is_adjustment_entry`) gets no movement, the current quantity as both balances, the current rate and current amount. Otherwise, in current mode with a nonzero current quantity, the entry supplies minus the current quantity, the current quantity as balance, the counted quantity as previous balance, the current rate and bundle, and their product as stock value. Every other entry supplies the counted quantity, a zero balance, the new bundle and the entered rate. All cases supply minus the row `amount_difference` as value change. The list is reversed before posting.

**Conditions**

- Purpose is not Adjustment Entry.
- Negative stock is allowed if the caller asks or Stock Settings `allow_negative_stock` is on.
- Nothing is posted when there are no rows.

**Steps**

1. Build the entries row by row.
2. Reverse the list.
3. Post: the ledger marks the original entries of the voucher cancelled, negates each supplied movement quantity, and for a negative result without an outgoing rate, or a positive one without an incoming rate, looks that rate up and zeroes the opposite one.

**Settings**

- Stock Settings `allow_negative_stock` is the fallback permission.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Stock of the item in the warehouse for increases | Stock of the item in the warehouse for decreases | The negated supplied quantities with the negated row value change. | This rule is itself the reversal. |

**Evidence** [stock_reconciliation.py L1251–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1251-L1274) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1285–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1285-L1302) `StockReconciliation.make_sle_on_cancel`; [stock_ledger.py L279–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L304) `make_sl_entries`; [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_cancellation_future_negative_stock`, `TestStockReconciliation.test_serial_no_cancellation`, `TestStockReconciliation.test_cancelling_adjustment_entry_shifts_no_qty`, `TestStockReconciliation.test_cancelling_a_specific_serial_no_selection_reverses_its_movement`

---

<a id="e-stk-plan-191"></a>

### E-STK-PLAN-191 · Merging of serial entries on cancellation is never active

`calculation` · trigger `called-by:StockReconciliation.make_sle_on_cancel` · applies to Stock Reconciliation · confidence high

The cancellation routine declares a flag for merging serial entries, sets it to false and never changes it, so merging does not happen. The merging helper, if called, would pass through entries without serial numbers or with a negative movement, and combine the others per item and warehouse: movement and resulting quantity are added, serial texts are joined on new lines, and valuation and incoming rate become the movement-weighted average. Combined entries are placed after the passed-through ones.

**Conditions**

- The flag `has_serial_no` in the cancellation routine stays false.

**Porting notes**

- The entries built by this document never carry `serial_no`, so even an active merge would pass all of them through.
- A zero combined quantity on a repeated key would divide by zero.

**Formula**

rate = sum(`actual_qty` x `valuation_rate`) / sum(`actual_qty`)

**Evidence** [stock_reconciliation.py L1288–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1288-L1296) `StockReconciliation.make_sle_on_cancel`; [stock_reconciliation.py L1304–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1304-L1330) `StockReconciliation.merge_similar_item_serial_nos`; [stock_reconciliation.py L1224–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1224-L1240) `StockReconciliation.get_sle_for_items`

---

<a id="e-stk-plan-192"></a>

### E-STK-PLAN-192 · Inventory accounting

`posting` · trigger `called-by:StockReconciliation.make_gl_entries` · applies to Stock Reconciliation · confidence high

For submitted stock or packed items under perpetual accounting, or shared provisional or fixed asset gates, require cost center and use header difference account and cost center as defaults. For each mapped ledger change post equal opposite signed debits at debit precision to inventory and difference accounts. Pass inventory account currency and prefer ledger project then row then document. Append eligible stock expenses and process the map. Outside repost cancel exchange gain or loss journal, reversing voucher postings if present.

**Conditions**

- For submitted stock or packed items under perpetual accounting, or shared provisional or fixed asset gates, require cost center and use header difference account and cost center as defaults.
- For each mapped ledger change post equal opposite signed debits at debit precision to inventory and difference accounts.
- Outside repost cancel exchange gain or loss journal, reversing voucher postings if present.

**Steps**

1. For each mapped ledger change post equal opposite signed debits at debit precision to inventory and difference accounts.
2. Pass inventory account currency and prefer ledger project then row then document.
3. Append eligible stock expenses and process the map.
4. Outside repost cancel exchange gain or loss journal, reversing voucher postings if present.

**Refused when**

- Missing cost center requires entry.
- A company warehouse without inventory account needs a warehouse or company account.
- A foreign currency account requires an exchange rate.

**Edge cases**

- Outside repost cancel exchange gain or loss journal, reversing voucher postings if present.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for positive change, difference for negative | Difference for positive change, inventory for negative | Signed stock movement value at debit precision in company currency. | Reverse existing voucher accounting entries on cancellation. |

**Evidence** [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_reconciliation.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L74-L74) `<module>`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `<module>`; [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `<module>`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `<module>`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `<module>`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `<module>`

**Tests cited** `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_non_serialized`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_batched`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_serialized`

---

<a id="e-stk-plan-193"></a>

### E-STK-PLAN-193 · Difference account checks under perpetual inventory

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

When the company keeps perpetual inventory, the reconciliation needs a difference account (`expense_account`) that is not of account type Stock. If the purpose is Opening Stock, or the company has no uncancelled stock ledger entry at all, the account must also not be a Profit and Loss account. Without perpetual inventory none of this is checked.

**Conditions**

- Runs in ordinary validation and in Adjustment Entry validation, after a blank account was defaulted from the company setting.
- The checks are tried in order: missing, stock type, opening entry.

**Settings**

- Company `enable_perpetual_inventory` switches the checks on.

**Refused when**

- A blank difference account is refused and the user is asked to enter it.
- An account of type Stock is refused, naming the account.
- For an opening entry a Profit and Loss account is refused (raised as `OpeningEntryAccountError`); an asset or liability account is required.

**Evidence** [stock_reconciliation.py L1338–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1338-L1359) `StockReconciliation.validate_expense_account`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [stock_reconciliation.py L102–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L102-L102) `StockReconciliation.validate`; [stock_reconciliation.py L123–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L123-L131) `StockReconciliation.validate_adjustment_entry`

**Tests cited** `TestStockReconciliation.test_stock_account_is_refused_as_difference_account`

---

<a id="e-stk-plan-194"></a>

### E-STK-PLAN-194 · Opening cutoff

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For populated Opening Stock inspect distinct uncancelled item and warehouse ledger combinations through posting timestamp excluding this voucher. Ignore earlier opening reconciliations unless their ledger row has any populated dimension. Match exact item and warehouse and every truthy dimension on the new row, treating unspecified dimensions as unrestricted.

**Conditions**

- For populated Opening Stock inspect distinct uncancelled item and warehouse ledger combinations through posting timestamp excluding this voucher.
- Ignore earlier opening reconciliations unless their ledger row has any populated dimension.
- Match exact item and warehouse and every truthy dimension on the new row, treating unspecified dimensions as unrestricted.

**Steps**

1. Ignore earlier opening reconciliations unless their ledger row has any populated dimension.
2. Match exact item and warehouse and every truthy dimension on the new row, treating unspecified dimensions as unrestricted.

**Refused when**

- List conflicting rows and require regular reconciliation.

**Evidence** [stock_reconciliation.py L1361–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1361-L1383) `StockReconciliation.validate_opening_stock`; [stock_reconciliation.py L1385–1408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1385-L1408) `StockReconciliation.get_existing_ledger_entries`

**Tests cited** `TestStockReconciliation.test_opening_stock_is_refused_after_existing_transactions`, `TestStockReconciliation.test_opening_stock_is_checked_per_inventory_dimension`, `TestStockReconciliation.test_later_opening_stock_overrides_earlier_opening_stock`

---

<a id="e-stk-plan-195"></a>

### E-STK-PLAN-195 · Customer material valuation

`defaulting` · trigger `validate` · applies to Stock Reconciliation · confidence high

Allow zero valuation on customer-provided items. Replace truthy valuation rates on those rows with zero and issue one informational notice if any changed.

**Conditions**

- The Item master marks the item as customer provided.
- Only a truthy entered valuation triggers replacement and contributes to the alert.

**Evidence** [stock_reconciliation.py L104–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L104-L105) `StockReconciliation.validate`; [stock_reconciliation.py L1410–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1410-L1425) `StockReconciliation.set_zero_value_for_customer_provided_items`; [stock_controller.py L2168–2172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2168-L2172) `<module>`

**Tests cited** `TestStockReconciliation.test_customer_provided_items`

---

<a id="e-stk-plan-196"></a>

### E-STK-PLAN-196 · Row amounts and differences at validation

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For every row, `amount` is the counted quantity times the valuation rate rounded at the `amount` precision, and `current_amount` is the current quantity times the current valuation rate rounded at the `current_amount` precision. `quantity_difference` is counted less current quantity rounded at the `qty` precision. `amount_difference` is the rounded amount less the rounded current amount, rounded at the `amount_difference` precision. Missing operands count as zero.

**Conditions**

- Ordinary validation only, after unchanged rows were removed and customer-provided rates were zeroed.

**Formula**

`amount_difference` = round(round(`qty` x `valuation_rate`) - round(`current_qty` x `current_valuation_rate`))

**Evidence** [stock_reconciliation.py L1427–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1427-L1435) `StockReconciliation.set_total_qty_and_amount`; [stock_reconciliation.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L104-L107) `StockReconciliation.validate`

**Tests cited** `TestStockReconciliation.test_quantity_difference_is_rounded_for_fractional_qty`

---

<a id="e-stk-plan-197"></a>

### E-STK-PLAN-197 · Reposted value alignment

`calculation` · trigger `called-by:update_rate_on_stock_reconciliation` · applies to Stock Reconciliation · confidence high

For report resets sum all uncancelled voucher stock value changes. Otherwise refresh only specified detail or all when omitted, rounding each detail's uncancelled voucher value sum or zero at difference precision. Sum differences across all rows even for single-row refresh. Persist rounded header total without touching modified time.

**Conditions**

- For report resets sum all uncancelled voucher stock value changes.
- Otherwise refresh only specified detail or all when omitted, rounding each detail's uncancelled voucher value sum or zero at difference precision.
- Sum differences across all rows even for single-row refresh.
- Persist rounded header total without touching modified time.

**Steps**

1. Otherwise refresh only specified detail or all when omitted, rounding each detail's uncancelled voucher value sum or zero at difference precision.
2. Sum differences across all rows even for single-row refresh.
3. Persist rounded header total without touching modified time.

**Edge cases**

- Otherwise refresh only specified detail or all when omitted, rounding each detail's uncancelled voucher value sum or zero at difference precision.

**Formula**

`difference_amount` equals net changes rounded at header precision.

**Evidence** [stock_reconciliation.py L1437–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1437-L1461) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1463–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1469) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1853–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1853-L1867) `get_row_stock_value_difference`; [valuation_adjustment.py L708–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L708-L724) `<module>`

**Tests cited** `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_non_serialized`, `TestStockReconciliation.test_repost_refreshes_only_the_reposted_row`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_batched`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_serialized`

---

<a id="e-stk-plan-198"></a>

### E-STK-PLAN-198 · Rebuilding an ordinary row after reposting

`calculation` · trigger `called-by:StockReconciliation.recalculate_difference_amount_from_ledger` · applies to Stock Reconciliation · confidence high

When the ledger is reposted, a row that is not a value write-off is rebuilt. The new amount is quantity times rate rounded at `amount` precision; `amount_difference` is the summed ledger value change of the row rounded at its own precision; the current amount is the new amount less that difference. The current quantity is the absolute rounded total of the current bundle if one exists; else zero if the row selects specific serials or batches in a new bundle without reconciling all; else the ledger balance just before the voucher's entries; else (no entry of its own) the stored current quantity. The current rate is current amount over current quantity, rounded at `current_valuation_rate` precision, or zero.

**Conditions**

- The row is not flagged as a value write-off.

**Steps**

1. Compute amounts and current quantity.
2. Write `amount`, `current_qty`, `current_valuation_rate`, `current_amount`, `quantity_difference` (quantity less current quantity at `qty` precision) and `amount_difference` straight to the row without changing its modification time.

**Formula**

`current_amount` = round(`amount` - `amount_difference`)

**Evidence** [stock_reconciliation.py L1463–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1535–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1535-L1557) `StockReconciliation.get_current_qty_from_ledger`

**Tests cited** `TestStockReconciliation.test_update_stock_reconciliation_while_reposting`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_non_serialized`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_batched`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_serialized`

---

<a id="e-stk-plan-199"></a>

### E-STK-PLAN-199 · Rebuilding a value write-off row after reposting

`calculation` · trigger `called-by:StockReconciliation.recalculate_difference_amount_from_ledger` · applies to Stock Reconciliation · confidence high

A row counts as a value write-off when an uncancelled ledger entry of this voucher for that row is flagged `is_adjustment_entry`; the set of such rows is read once and cached on the document. For such a row the quantity, rate and stock value carried just before its own entry are read (zero if there is none), each rounded at the matching current field precision. `amount` and `current_amount` are both set to that stock value, the quantity difference to zero and `amount_difference` to the ledger value change of the row.

**Conditions**

- Reached from the repost refresh of the reconciliation.

**Steps**

1. Read the preceding entry.
2. Write the figures directly on the row without changing its modification time.

**Edge cases**

- The amount is taken from the ledger stock value and not from quantity times rate, to avoid rounding loss on large quantities.

**Evidence** [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`

**Tests cited** `TestStockReconciliation.test_adjustment_row_amount_is_not_distorted_by_rate_rounding`, `TestStockReconciliation.test_cancelling_adjustment_entry_shifts_no_qty`

---

<a id="e-stk-plan-200"></a>

### E-STK-PLAN-200 · Ledger balance just before the voucher entry of a row

`integration` · trigger `called-by:StockReconciliation.get_current_qty_from_ledger` · applies to Stock Reconciliation · confidence high

One uncancelled ledger entry of this voucher and row is read for its posting time and creation time; if there is none the lookup returns nothing. Otherwise the latest uncancelled entry of the same item and warehouse that is strictly earlier (by posting time, or equal posting time and earlier creation) is returned with balance quantity, valuation rate and stock value, ordering by posting time then creation, both descending. If there is no earlier entry an empty result is returned, which callers read as zero balance.

**Conditions**

- Cancelled entries are ignored.

**Edge cases**

- An empty result differs from no result: only the latter makes the current-quantity lookup keep the stored quantity.

**Open questions**

- The query for the voucher's own entry states no ordering, so which entry is chosen for a row with two entries (tracked items) depends on the framework default.

**Evidence** [stock_reconciliation.py L1559–1596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1559-L1596) `StockReconciliation.get_previous_ledger_entry`; [stock_reconciliation.py L1553–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1553-L1557) `StockReconciliation.get_current_qty_from_ledger`

**Tests cited** `TestStockReconciliation.test_repost_refreshes_only_the_reposted_row`

---

<a id="e-stk-plan-201"></a>

### E-STK-PLAN-201 · Submitting a large reconciliation in the background

`automation` · trigger `submit` · applies to Stock Reconciliation · confidence high

When a reconciliation has more than 100 rows, submission first checks the submit permission, sets the status back to draft, saves the current version and queues the submit step as a background job with a time limit of 4600 seconds, telling the user that a processing error will be commented on the document and leave it in draft. With 100 rows or fewer it submits immediately. Queuing locks the document and the job is released to the queue after the database commit; a locked document cannot be queued again.

**Conditions**

- Row count strictly greater than 100.

**Refused when**

- A user without submit permission cannot queue the submission.

**Edge cases**

- The preliminary save runs validation as an ordinary save, so checks that run only on submission (such as the reservation barrier) run inside the background job.

**Porting notes**

- The framework replaces the action name with the internal submit method before queuing; the lock is removed if the request transaction rolls back.

**Evidence** [stock_reconciliation.py L1598–1611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1598-L1611) `StockReconciliation.submit`; [document.py L2215–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2215-L2242) `Document.queue_action`

**Tests cited** `TestStockReconciliation.test_queued_submit_saves_the_current_version`

---

<a id="e-stk-plan-202"></a>

### E-STK-PLAN-202 · Cancelling a large reconciliation in the background

`automation` · trigger `cancel` · applies to Stock Reconciliation · confidence high

When a reconciliation has more than 100 rows, cancellation shows a notice that it is queued and that an error will be commented on the document and leave it submitted, then queues the cancel step with a time limit of 2000 seconds. With 100 rows or fewer it cancels immediately. Unlike submission, no explicit permission check or save precedes queuing in this function.

**Conditions**

- Row count strictly greater than 100.

**Porting notes**

- Queuing locks the document until the job finishes.

**Evidence** [stock_reconciliation.py L1613–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1613-L1622) `StockReconciliation.cancel`; [document.py L2226–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2226-L2242) `Document.queue_action`

---

<a id="e-stk-plan-203"></a>

### E-STK-PLAN-203 · Fetching items for a count: access and scope

`permission` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_items` · applies to Stock Reconciliation · confidence high

The method that lists items for a count requires write permission on Stock Reconciliation, read permission on Item and read permission on the chosen warehouse; for a group warehouse it also requires read permission on every descendant before anything is looked up. The ignore-empty option is converted to an integer. With an item and a warehouse only that item is listed ([E-STK-PLAN-205](/kb/rules/e-stk-plan-2/#e-stk-plan-205)); without an item every eligible stock item of the warehouse is listed ([E-STK-PLAN-206](/kb/rules/e-stk-plan-2/#e-stk-plan-206)). Batch balances are fetched for the same scope ([E-STK-PLAN-207](/kb/rules/e-stk-plan-2/#e-stk-plan-207)).

**Conditions**

- Arguments are warehouse, posting date, posting time, company, optional item and the ignore-empty flag.

**Refused when**

- Missing permission on Stock Reconciliation, Item or the warehouse, or on any descendant warehouse, stops the call with a permission error.

**Edge cases**

- An item with an empty warehouse argument yields no rows.

**Evidence** [stock_reconciliation.py L1644–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1644-L1669) `get_items`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-204"></a>

### E-STK-PLAN-204 · Building the count rows

`defaulting` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_items` · applies to Stock Reconciliation · confidence high

For each item and warehouse in scope, if the batch balance report returned rows for that pair, one count row is produced per batch with the report quantity and rate. Otherwise the balance and rate at the posting date and time are read (with the serial number list for serial items); a batch-tracked item with no quantity gets a zero rate. With ignore-empty set, rows with no quantity are skipped in both paths. Each row carries item code and name, warehouse, stock unit and batch, with identical proposed and current values for quantity, rate and serial numbers.

**Conditions**

- Pairs present only in the batch report but not in the item list are not returned.

**Steps**

1. Look up batch rows.
2. Else read the dated balance, skip if empty and requested, adjust the rate.
3. Return the list.

**Edge cases**

- When a single item was asked for, rows from the direct lookup have no item name.

**Evidence** [stock_reconciliation.py L1668–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1668-L1704) `get_items`; [stock_reconciliation.py L1803–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1803-L1816) `get_item_data`

**Tests cited** `TestStockReconciliation.test_get_items`, `TestStockReconciliation.test_get_items_reads_batch_balance_at_the_posting_time`, `TestStockReconciliation.test_save_get_items_rows_with_use_serial_batch_fields_disabled`

---

<a id="e-stk-plan-205"></a>

### E-STK-PLAN-205 · Scope when one item is requested

`integration` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

The stock unit and serial and batch flags of the item are read. For a leaf warehouse the single pair of item and warehouse is returned. For a group warehouse one pair is returned for every descendant warehouse, ordered by tree position and read without permission filtering (the caller has already checked permissions).

**Conditions**

- An item and a warehouse were both given.

**Edge cases**

- No disabled, stock-item or variant filter is applied, and descendants that are themselves groups are included.

**Evidence** [stock_reconciliation.py L1707–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1707-L1741) `get_item_and_warehouses`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-206"></a>

### E-STK-PLAN-206 · Scope when a whole warehouse is counted

`integration` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

First every Bin in a non-group warehouse inside the chosen warehouse tree (boundaries included) is taken, whatever its quantity. Then each item whose Item Default for the company names such a warehouse is added, one row per item. Both sources keep only stock items that are not disabled and have no variants. Duplicate pairs of item and warehouse are removed, keeping the first. No ordering is applied.

**Conditions**

- The company restricts only the Item Default source; the Bin source relies on the warehouse tree.

**Evidence** [stock_reconciliation.py L1744–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1744-L1800) `get_items_for_stock_reco`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-207"></a>

### E-STK-PLAN-207 · Batch balances used on the count sheet

`report` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

The Batch-Wise Balance History report is run for the warehouse and company with the posting date as both start and end date, a cutoff at the posting date and time when a time is given, and the item filter when given. Its rows are indexed by item and warehouse and supply item name, batch, balance quantity, valuation rate and stock unit. The report lists a batch only if opening, in, out or balance quantity is nonzero, rounds figures at the system float precision (3 if unset) and computes the rate as balance value over balance quantity, or zero.

**Conditions**

- Only items with batch ledger data appear.

**Settings**

- The system default `float_precision` controls the rounding.
- Stock Settings `do_not_use_batchwise_valuation` makes pooled Moving Average batches take the latest running rate (as do serial items without serial-wise valuation).

**Edge cases**

- A batch fully issued on the posting date appears with zero quantity unless empty rows are ignored.

**Porting notes**

- Columns are read by position, so the report layout is a hidden dependency.

**Evidence** [stock_reconciliation.py L1819–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1819-L1850) `get_itemwise_batch`; [batch_wise_balance_history.py L39–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L39-L72) `execute`; [batch_wise_balance_history.py L272–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L272-L286) `set_pooled_batch_values`; [batch_wise_balance_history.py L318–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L318-L325) `is_pooled`

**Tests cited** `TestStockReconciliation.test_get_items_reads_batch_balance_at_the_posting_time`, `TestStockReconciliation.test_fifo_batch_keeps_its_own_rate_without_batchwise_setting`

---

<a id="e-stk-plan-208"></a>

### E-STK-PLAN-208 · Balance lookup offered to the form

`integration` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_stock_balance_for` · applies to Stock Reconciliation · confidence high

The externally callable balance lookup requires write permission on Stock Reconciliation and then forwards item, warehouse, posting date and time, optional batch, inventory dimensions, the row data and the company to the internal lookup ([E-STK-PLAN-209](/kb/rules/e-stk-plan-2/#e-stk-plan-209) to [E-STK-PLAN-211](/kb/rules/e-stk-plan-2/#e-stk-plan-211)). The valuation rate is included by default.

**Conditions**

- The same internal lookup is also used by server validation when removing unchanged rows.

**Refused when**

- A user without write permission on Stock Reconciliation is refused.

**Evidence** [stock_reconciliation.py L1871–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1871-L1895) `get_stock_balance_for`; [stock_reconciliation.py L793–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L793-L802) `StockReconciliation.remove_items_with_no_change._changed`

**Tests cited** `TestStockReconciliation.test_stock_balance_lookup_needs_reconciliation_write`, `TestStockReconciliation.test_stock_balance_lookup_without_valuation_rate`

---

<a id="e-stk-plan-209"></a>

### E-STK-PLAN-209 · Balance lookup: inputs and missing batch

`validation` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

Row data given as text is decoded into a record. An unknown item is refused. For a batch-tracked item when no batch is given, the lookup returns immediately with quantity 0, rate 0, no serial numbers and the serial and batch field preference of the row, or, without a row, of Stock Settings.

**Settings**

- Stock Settings `use_serial_batch_fields` supplies the preference when no row is passed.

**Refused when**

- A code that matches no item is refused as a missing item.

**Evidence** [stock_reconciliation.py L1909–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1909-L1935) `_get_stock_balance_for`

**Tests cited** `TestStockReconciliation.test_zero_qty_batch_row_requires_bundle_when_warehouse_has_stock`

---

<a id="e-stk-plan-210"></a>

### E-STK-PLAN-210 · Balance lookup: quantity and serial numbers

`calculation` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

The balance and rate are those of the last uncancelled ledger entry of the item and warehouse up to the posting date and time (zero if none), restricted by any inventory dimensions supplied. For serial-only items the serial numbers in stock there at that time are also returned. For a batch item the quantity is replaced by the dated balance of the chosen batch in the warehouse, including disabled and expired batches and negative balances, defaulting to zero. For an item with both serial and batch tracking only serial numbers of that batch are returned, joined by new lines.

**Conditions**

- A batch item without a batch never reaches this step.
- Reservations are not deducted from serial numbers.

**Refused when**

- The shared balance helper requires read permission on Item.
- An inventory dimension name that does not exist is refused.

**Open questions**

- The batch quantity call passes no item code; the reservation deduction it would otherwise apply filters on that missing code and so is read as deducting nothing.

**Evidence** [stock_reconciliation.py L1937–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1937-L1979) `_get_stock_balance_for`; [utils.py L149–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L149-L208) `_get_stock_balance`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3870–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3870-L3872) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3791–3796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3791-L3796) `get_reserved_batches_for_sre`; [serial_and_batch_bundle.py L4062–4066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4066) `get_available_batches`

**Tests cited** `TestStockReconciliation.test_serial_batch_fields_reconciliation_counts_reserved_serial_nos`, `TestStockReconciliation.test_batch_wise_reconciliation_counts_reserved_batch_qty`, `TestStockReconciliation.test_stock_reco_for_negative_batch`, `TestStockReconciliation.test_serial_nos_scoped_to_selected_batch`

---

<a id="e-stk-plan-211"></a>

### E-STK-PLAN-211 · Balance lookup: which rate is returned

`defaulting` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

The rate is first the ledger balance rate. When the row uses the serial and batch fields, has a batch, and either the looked-up quantity or the row current quantity is nonzero, it is replaced by the rate for issuing that quantity of the batch (quantity negated, with company, posting date and time and the row creation time or the present time). If the rate is still zero or empty, a company was given and the item is valued by Standard Cost, the standard rate effective on the posting date is used when one exists. The method finally returns zero as rate when the valuation flag is false.

**Conditions**

- The valuation method is the item setting, else the company setting when a company is given, else Stock Settings, else FIFO.

**Settings**

- Stock Settings `valuation_method` is used only when neither item nor company supplies one and no company is passed.

**Edge cases**

- An existing balance rate is not overridden by a newer standard rate, so a real value change stays visible to the unchanged-row test.

**Evidence** [stock_reconciliation.py L1981–2014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1981-L2014) `_get_stock_balance_for`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [item_standard_cost.py L344–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L344-L365) `get_item_standard_rate`; [stock_reconciliation.py L1640–1641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1640-L1641) `is_standard_cost_item`

**Tests cited** `TestStockReconciliation.test_stock_reco_batch_item_current_valuation`, `TestStockReconciliation.test_stock_balance_lookup_without_valuation_rate`, `TestStockReconciliation.test_fifo_batch_keeps_its_own_rate_without_batchwise_setting`

---

<a id="e-stk-plan-212"></a>

### E-STK-PLAN-212 · Default difference account lookup

`defaulting` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_difference_account` · applies to Stock Reconciliation · confidence high

The caller needs read permission on Stock Reconciliation, select permission on the company, and, if user permissions restrict companies for this document type, the company must be among them. For purpose Stock Reconciliation or Adjustment Entry the company `stock_adjustment_account` is returned. For any other purpose one non-group account of type Temporary of the company is returned, with no stated order, or nothing if there is none.

**Conditions**

- Restrictions count only when they apply to all document types or to Stock Reconciliation, and an empty list means unrestricted.

**Refused when**

- A missing permission or a company outside the permitted list is refused as a permission error.
- A company without a default stock adjustment account is refused and asked to set it.

**Evidence** [stock_reconciliation.py L2017–2026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2017-L2026) `_reconciliation_allowed_docs`; [stock_reconciliation.py L2029–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2029-L2042) `get_difference_account`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`; [permissions.py L809–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L825) `get_allowed_docs_for_doctype`; [stock_reconciliation.py L2023–2026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2023-L2026) `_require_reconciliation_permission`

**Tests cited** `TestStockReconciliation.test_difference_account_needs_company_and_reconciliation_access`, `TestStockReconciliation.test_difference_account_applies_company_permission_for_stock_reconciliation`

---

<a id="e-stk-plan-213"></a>

### E-STK-PLAN-213 · Adjustment index

`data-model` · trigger `on_doctype_update` · applies to Stock Reconciliation · confidence high

On schema update add a composite index on purpose followed by posting date to support adjustment lookup.

**Conditions**

- On schema update add a composite index on purpose followed by posting date to support adjustment lookup.

**Evidence** [stock_reconciliation.py L2045–2048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2045-L2048) `on_doctype_update`

---

<a id="e-stk-plan-214"></a>

### E-STK-PLAN-214 · Reset lot balances

`posting` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

For each adjustment group take latest uncancelled balance through posting timestamp excluding this voucher, descending by timestamp then creation. Prime negative serials and ordinary negative batches to zero at zero rate using one billionth tolerance. For batch-valued lots below tolerance carrying value at two decimals or negative beyond tolerance prime to one, except when Moving Average and batch valuation disabled. Add priming to serial or fallback batch holdings and keep positive lots at least tolerance. Offset negative unassigned balance at zero rate before removing held lots, then remove positive unassigned stock and count in nonzero rows at entered rate.

**Conditions**

- For each adjustment group take latest uncancelled balance through posting timestamp excluding this voucher, descending by timestamp then creation.
- For batch-valued lots below tolerance carrying value at two decimals or negative beyond tolerance prime to one, except when Moving Average and batch valuation disabled.
- Offset negative unassigned balance at zero rate before removing held lots, then remove positive unassigned stock and count in nonzero rows at entered rate.

**Steps**

1. Prime negative serials and ordinary negative batches to zero at zero rate using one billionth tolerance.
2. For batch-valued lots below tolerance carrying value at two decimals or negative beyond tolerance prime to one, except when Moving Average and batch valuation disabled.
3. Add priming to serial or fallback batch holdings and keep positive lots at least tolerance.
4. Offset negative unassigned balance at zero rate before removing held lots, then remove positive unassigned stock and count in nonzero rows at entered rate.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` disables special priming for moving average.

**Formula**

Unassigned equals ledger quantity plus priming less remaining lot holdings.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Remove prior holdings then rebuild at entered rates. | Reverse reset entries in reverse posting order. |

**Evidence** [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`; [stock_reconciliation.py L1059–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1059-L1069) `StockReconciliation.update_stock_ledger`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`; [valuation_adjustment.py L464–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L566) `<module>`

---

<a id="e-stk-plan-215"></a>

### E-STK-PLAN-215 · Reset posting integrity

`posting` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Post adjustment-marked movements individually with negative stock permitted and incoming rate for positive amounts. Build unsubmitted directional bundles from serial keys or batch quantities and link count-in bundles without updating modified time. Compare latest uncancelled group voucher balance by posting timestamp then creation with summed quantities and rounded row amounts. Update batch quantities once after all groups pass.

**Conditions**

- Post adjustment-marked movements individually with negative stock permitted and incoming rate for positive amounts.
- Build unsubmitted directional bundles from serial keys or batch quantities and link count-in bundles without updating modified time.
- Update batch quantities once after all groups pass.

**Steps**

1. Build unsubmitted directional bundles from serial keys or batch quantities and link count-in bundles without updating modified time.
2. Compare latest uncancelled group voucher balance by posting timestamp then creation with summed quantities and rounded row amounts.
3. Update batch quantities once after all groups pass.

**Refused when**

- Absolute quantity discrepancy above one millionth or value discrepancy above 0.01 times row count plus one cent reports actual and expected figures.

**Formula**

Value tolerance equals 0.01 × (row count + 1).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Post each signed movement individually. | Reverse reset entries in reverse posting order. |

**Evidence** [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`; [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `<module>`; [valuation_adjustment.py L513–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L513-L522) `<module>`; [valuation_adjustment.py L568–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L568-L669) `<module>`

---

<a id="e-stk-plan-216"></a>

### E-STK-PLAN-216 · Reverse report adjustment

`posting` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

Read uncancelled voucher ledger entries ascending by posting timestamp then creation. Mark copies as cancelled adjustments retaining quantities, links and rates, reverse sequence and submit nonempty batch allowing negative stock. Ledger reversal negates movements.

**Conditions**

- Only uncancelled movements of the adjustment voucher participate.
- An empty reversal list is not submitted.

**Steps**

1. Mark copies as cancelled adjustments retaining quantities, links and rates, reverse sequence and submit nonempty batch allowing negative stock.
2. Ledger reversal negates movements.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Negate the reset movements. | Reverse reset entries in reverse posting order. |

**Evidence** [stock_reconciliation.py L244–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L249) `StockReconciliation.on_cancel`; [valuation_adjustment.py L671–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L706) `<module>`; [stock_ledger.py L279–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L305) `<module>`

---

<a id="e-stk-plan-217"></a>

### E-STK-PLAN-217 · Future valuation jobs

`automation` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

After accounting use voucher timestamp, identity and company, skipping unchanged entries. Cancellation without ledger activity exits, otherwise forces repost. On submission require force, locked future activity or queue requirement. Create per-item jobs when configured, otherwise voucher job. Forced submitted item mode with no resulting jobs requests accounting repost.

**Conditions**

- After accounting use voucher timestamp, identity and company, skipping unchanged entries.
- Cancellation without ledger activity exits, otherwise forces repost.
- On submission require force, locked future activity or queue requirement.
- Create per-item jobs when configured, otherwise voucher job.

**Steps**

1. Cancellation without ledger activity exits, otherwise forces repost.
2. On submission require force, locked future activity or queue requirement.
3. Create per-item jobs when configured, otherwise voucher job.
4. Forced submitted item mode with no resulting jobs requests accounting repost.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects job granularity.

**Evidence** [stock_reconciliation.py L152–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L165) `StockReconciliation.on_submit`; [stock_reconciliation.py L244–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L255) `StockReconciliation.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `<module>`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_qty_reposting`, `TestStockReconciliation.test_update_stock_reconciliation_while_reposting`

---

<a id="e-stk-plan-218"></a>

### E-STK-PLAN-218 · Reserved batch stock must stay covered after posting

`validation` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

After the entries are posted, and only when stock reservation is enabled, the voucher's submitted bundles are netted per batch and warehouse; only pairs with a net outward quantity are checked. For each, the outstanding quantity (reserved less delivered) of all submitted reservations of that batch and warehouse is summed; a reconciliation has no own orders to exempt. When that sum is positive at the Serial and Batch Entry quantity precision, the lowest batch quantity from the later of now and the posting time onward (after each later voucher) must not be less than it.

**Conditions**

- The voucher type is in the checked list, which includes Stock Reconciliation.

**Settings**

- Stock Settings `enable_stock_reservation` switches the check on.

**Refused when**

- A shortfall is refused, naming the batch, the warehouse and the orders whose reservations are affected.

**Edge cases**

- The netting means a batch removed and received again in equal or larger quantity is not checked.

**Evidence** [stock_controller.py L1849–1912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1849-L1912) `StockController.validate_reserved_batches`; [stock_controller.py L1914–1936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1914-L1936) `StockController.get_own_vouchers`; [stock_controller.py L1938–1967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1938-L1967) `StockController.get_outward_batch_rows`; [stock_controller.py L1969–1986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1969-L1986) `StockController.get_reserved_batches`; [stock_controller.py L3717–3749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3717-L3749) `get_lowest_batch_qty_after`; [stock_reconciliation.py L1131–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1131-L1131) `StockReconciliation.update_stock_ledger`

**Tests cited** `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`, `TestStockReservationEntry.test_backdated_issue_from_a_reserved_batch_checks_current_batch_qty`, `TestStockReservationEntry.test_future_receipt_does_not_cover_a_reserved_batch_today`, `TestStockReservationEntry.test_backdated_issue_cannot_underfund_a_reserved_batch_after_a_future_issue`, `TestStockReservationEntry.test_later_receipt_does_not_cover_a_future_issue_from_a_reserved_batch`, `TestStockReservationEntry.test_future_issue_ignores_a_reserved_batch_shortfall_before_it`

---

<a id="e-stk-plan-219"></a>

### E-STK-PLAN-219 · Initial counters and mandatory fields of a reservation

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

Before a reservation is inserted its delivered, consumed and transferred quantities are set to zero, whatever was supplied. On validation an amended document is refused first, then each of item, warehouse, voucher type, voucher number, voucher detail, available quantity, voucher quantity, stock unit, reserved quantity and company must have a truthy value, checked in that order.

**Conditions**

- Zero counts as missing; a negative number passes this test.

**Refused when**

- An amendment is refused and the user is told to create a new reservation.
- The first empty mandatory field is refused by its label.

**Evidence** [stock_reservation_entry.py L81–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L81-L86) `StockReservationEntry.validate`; [stock_reservation_entry.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L92-L93) `StockReservationEntry.before_insert`; [stock_reservation_entry.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L341-L348) `StockReservationEntry.validate_amended_doc`; [stock_reservation_entry.py L350–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L350-L368) `StockReservationEntry.validate_mandatory`

**Tests cited** `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-220"></a>

### E-STK-PLAN-220 · The referenced voucher of a reservation

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

A reservation for a Sales Order is allowed only while stock reservation is enabled. For every voucher type the referenced voucher must be submitted. For a Sales Order the voucher detail must also be a Sales Order Item or Packed Item of that order for the same item.

**Conditions**

- The global switch and the row membership test apply to Sales Order only.

**Settings**

- Stock Settings `enable_stock_reservation` gates Sales Order reservations.

**Refused when**

- A Sales Order reservation while the feature is off is refused and the user is told to enable it.
- A voucher that is not submitted (or does not exist) is refused.
- A detail that is not a row of the order for this item is refused, naming item and order.

**Evidence** [stock_reservation_entry.py L95–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L95-L121) `StockReservationEntry.validate_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-221"></a>

### E-STK-PLAN-221 · Warehouse and whole-unit checks of a reservation

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

The warehouse of a reservation must not be a group, must not be disabled, and, if it has a company, that company must equal the reservation company. If the stock unit is marked `must_be_whole_number`, the integer part of the reserved quantity must equal the reserved quantity rounded at its field precision.

**Conditions**

- The checks run in that order; the whole-unit check also runs on edits after submission.

**Refused when**

- A group warehouse is refused.
- A disabled warehouse is refused.
- A warehouse of another company is refused.
- A fractional reserved quantity in a whole-number unit is refused, naming the quantity and the unit setting.

**Evidence** [stock_reservation_entry.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L87-L90) `StockReservationEntry.validate`; [stock_reservation_entry.py L370–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L370-L389) `StockReservationEntry.validate_group_warehouse`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`; [stock_reservation_entry.py L135–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L135-L137) `StockReservationEntry.on_update_after_submit`; [stock_reservation_entry.py L377–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L377-L389) `StockReservationEntry.validate_uom_is_integer`

---

<a id="e-stk-plan-222"></a>

### E-STK-PLAN-222 · Reservation mode and quantity check before submission

`defaulting` · trigger `before_submit` · applies to Stock Reservation Entry · confidence high

Before submission and on every edit after submission, a reservation set to Serial and Batch mode for an item with neither serial nor batch tracking is switched to Qty mode and the change is written directly to the database. In Qty mode the reserved quantity is checked against the allowed quantity ([E-STK-PLAN-241](/kb/rules/e-stk-plan-3/#e-stk-plan-241), [E-STK-PLAN-242](/kb/rules/e-stk-plan-3/#e-stk-plan-242)), except for reservations of a Subcontracting Inward Order. Initial submission then tries automatic serial and batch picking before validating the tracking rows; edits after submission do not.

**Conditions**

- The quantity check applies only when `reservation_based_on` is Qty.

**Steps**

1. Set the mode.
2. Check the quantity.
3. On initial submission only, auto-pick.
4. Validate the tracking rows.

**Evidence** [stock_reservation_entry.py L123–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L123-L127) `StockReservationEntry.before_submit`; [stock_reservation_entry.py L135–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L135-L144) `StockReservationEntry.on_update_after_submit`; [stock_reservation_entry.py L391–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L391-L403) `StockReservationEntry.set_reservation_based_on`; [stock_reservation_entry.py L399–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L399-L403) `StockReservationEntry.validate_reservation_based_on_qty`

---

<a id="e-stk-plan-223"></a>

### E-STK-PLAN-223 · Order of updates on submit, edit and cancel of a reservation

`state` · trigger `on_submit` · applies to Stock Reservation Entry · confidence high

On submission the reserved quantity is written back to the voucher row ([E-STK-PLAN-236](/kb/rules/e-stk-plan-2/#e-stk-plan-236)), then to the originating pick list row ([E-STK-PLAN-237](/kb/rules/e-stk-plan-2/#e-stk-plan-237)), then the status is set ([E-STK-PLAN-239](/kb/rules/e-stk-plan-2/#e-stk-plan-239)) and the Bin reserved stock refreshed ([E-STK-PLAN-238](/kb/rules/e-stk-plan-2/#e-stk-plan-238)). Cancellation does the same but returns used quantity to the source reservations ([E-STK-PLAN-226](/kb/rules/e-stk-plan-2/#e-stk-plan-226)) right after the voucher row. An edit after submission checks that editing is allowed ([E-STK-PLAN-240](/kb/rules/e-stk-plan-2/#e-stk-plan-240)) and the whole-unit, mode and quantity rules, then updates the voucher row, status and Bin and reloads the document, without touching the pick list row.

**Conditions**

- Runs as part of the document save that submits, edits or cancels.

**Evidence** [stock_reservation_entry.py L129–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L151) `StockReservationEntry.on_submit`

**Tests cited** `TestStockReservationEntry.test_update_status`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-224"></a>

### E-STK-PLAN-224 · Cancellation blocked by closed receipt reservations

`validation` · trigger `before_cancel` · applies to Stock Reservation Entry · confidence high

Cancellation looks for submitted reservations with status Closed that originate from a Purchase Receipt and have the same originating number as this one. The query does not check the originating type of the reservation being cancelled. If any exist, the Work Orders whose production plan is among the voucher numbers of those entries are looked up, without any status filter, and cancellation is refused whether or not a Work Order was found. This check runs before the used-quantity check.

**Conditions**

- At least one closed receipt-sourced reservation with the same `from_voucher_no` exists.

**Refused when**

- The refusal lists the voucher numbers of the closed reservations (not their own identifiers) and any matching Work Orders and asks to cancel the Work Order or unreserve.

**Evidence** [stock_reservation_entry.py L153–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L153-L155) `StockReservationEntry.before_cancel`; [stock_reservation_entry.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L181-L207) `StockReservationEntry.validate_reserved_entries`

**Tests cited** `TestStockReservationEntryValidation.test_receipt_that_reserved_stock_can_be_cancelled`

---

<a id="e-stk-plan-225"></a>

### E-STK-PLAN-225 · Cancellation of a used order reservation

`validation` · trigger `before_cancel` · applies to Stock Reservation Entry · confidence high

A reservation for a Work Order or Subcontracting Order that has a nonzero transferred or consumed quantity can be cancelled only if the order is Cancelled, or is a Work Order that is Closed, or the reservation was made from a Stock Entry that is now cancelled. Otherwise it is refused. Other voucher types and unused reservations are not tested; delivered quantity is not considered.

**Conditions**

- The voucher type is Work Order or Subcontracting Order and `transferred_qty` or `consumed_qty` is nonzero.

**Refused when**

- A used reservation is refused, naming the reservation and order and telling the user to close the order to release the unused stock (a closed Subcontracting Order is still refused).

**Evidence** [stock_reservation_entry.py L157–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L157-L179) `StockReservationEntry.validate_order_usage`

---

<a id="e-stk-plan-226"></a>

### E-STK-PLAN-226 · Returning quantity to the source reservations

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

When a reservation is cancelled, or its unused part is released by a Subcontracting Order, the undelivered serial numbers and batch quantities are collected ([E-STK-PLAN-230](/kb/rules/e-stk-plan-2/#e-stk-plan-230)) and, unless the voucher type is Delivery Note, returned to the source. This happens only when the reservation has both a source type and a source detail. For serial or batch items the delivered tracking quantities of the source reservations are lowered, each by no more than what it has delivered, newest first, and the source reservations are then recounted ([E-STK-PLAN-227](/kb/rules/e-stk-plan-2/#e-stk-plan-227)).

**Conditions**

- `from_voucher_type` and `from_voucher_detail_no` are both set.

**Edge cases**

- Delivery Note is not one of the declared voucher types of a reservation, so the exclusion does not apply to normal entries.

**Evidence** [stock_reservation_entry.py L209–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L209-L221) `StockReservationEntry.update_unreserved_qty_in_sre`; [stock_reservation_entry.py L281–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L281-L286) `StockReservationEntry.give_back_serial_batch`; [stock_reservation_entry.py L146–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L146-L148) `StockReservationEntry.on_cancel`; [subcontracting_order.py L638–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L638-L653) `SubcontractingOrder.release_unused_reserved_qty`; [stock_reservation_entry.py L2405–2422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2405-L2422) `get_open_serial_batch_entries`; [stock_reservation_entry.py L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L70-L77) `<module>`; [stock_reservation_entry.py L213–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L213-L221) `StockReservationEntry.give_back_to_from_voucher`

---

<a id="e-stk-plan-227"></a>

### E-STK-PLAN-227 · Recounting deliveries of the source reservations

`state` · trigger `called-by:StockReservationEntry.give_back_to_from_voucher` · applies to Stock Reservation Entry · confidence high

All reservations whose voucher, voucher detail and item equal this one's source are read oldest first and locked, whatever their warehouse or document status. Those with tracking rows get delivered quantity = reserved quantity less the summed undelivered quantity of their rows, with status recomputed. The remaining used quantity is spread over the others ([E-STK-PLAN-228](/kb/rules/e-stk-plan-2/#e-stk-plan-228)). Finally the Bin of each source warehouse is refreshed for the item.

**Conditions**

- Also run by Work Order when it lowers or raises a reservation taken from a Subcontracting Inward Order, and after reversed usage.

**Steps**

1. Read and lock the sources.
2. Lock their tracking rows.
3. Write tracked deliveries and statuses.
4. Spread the rest and refresh Bins.

**Formula**

delivered = `reserved_qty` - sum(row qty - row delivered)

**Evidence** [stock_reservation_entry.py L223–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L223-L237) `StockReservationEntry.update_delivered_qty_in_from_voucher_reservations`; [stock_reservation_entry.py L316–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L316-L339) `StockReservationEntry.get_from_voucher_reservation_entries`; [stock_reservation_entry.py L2337–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2337-L2359) `get_serial_batch_open_qty`; [work_order.py L4717–4734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4717-L4734) `release_inward_reservation`

---

<a id="e-stk-plan-228"></a>

### E-STK-PLAN-228 · Spreading used quantity over untracked source reservations

`calculation` · trigger `called-by:StockReservationEntry.update_delivered_qty_in_from_voucher_reservations` · applies to Stock Reservation Entry · confidence high

The used quantity of all submitted or cancelled reservations taken from the same source row for this item is totalled: a submitted one counts its full reserved quantity and a cancelled one counts delivered plus transferred plus consumed. The quantity already assigned to tracked sources is subtracted, with a floor of zero. The result is assigned to the untracked source reservations oldest first, each receiving at most its reserved quantity as delivered quantity, with status recomputed; later ones may receive zero.

**Conditions**

- Nothing happens when there are no untracked source reservations.

**Formula**

delivered(row) = min(`reserved_qty`, remaining used)

**Evidence** [stock_reservation_entry.py L239–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L239-L262) `StockReservationEntry.spread_used_qty`

---

<a id="e-stk-plan-229"></a>

### E-STK-PLAN-229 · Releasing usage reversed on a cancelled reservation

`state` · trigger `called-by:WorkOrder.update_qty_in_stock_reservation` · applies to Stock Reservation Entry · confidence high

When a transfer or consumption is cancelled on an already cancelled reservation, for a tracked reservation in Serial and Batch mode the delivered serials and batch quantities are noted, the rows are rematched against the remaining movements ([E-STK-PLAN-246](/kb/rules/e-stk-plan-3/#e-stk-plan-246)), the named usage field is set to the matched quantity without changing the modification time, and the serials that disappeared and the drop per batch are returned to the sources. In every case the sources are then recounted. Work Order calls this for transferred and for consumed quantity after first writing the new usage value.

**Conditions**

- Tracked handling needs a serial or batch flag and mode Serial and Batch.

**Steps**

1. Capture before.
2. Rematch and persist.
3. Release before minus after.
4. Recount.

**Edge cases**

- A serial row with nonzero delivery is counted as a serial; other rows with a batch add their delivered quantity to the batch.
- The source-type guard of the cancellation path is not applied here.

**Evidence** [stock_reservation_entry.py L264–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L264-L279) `StockReservationEntry.release_reversed_usage`; [stock_reservation_entry.py L288–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L288-L297) `StockReservationEntry.get_delivered_serial_batch_entries`; [work_order.py L2524–2526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2524-L2526) `WorkOrder.update_qty_in_stock_reservation`; [work_order.py L2739–2743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2739-L2743) `WorkOrder.update_consumed_qty_in_stock_reservation`

---

<a id="e-stk-plan-230"></a>

### E-STK-PLAN-230 · Undelivered serials and batches of a reservation

`calculation` · trigger `called-by:StockReservationEntry.update_unreserved_qty_in_sre` · applies to Stock Reservation Entry · confidence high

For the tracking rows of a reservation, a row with a serial number contributes the serial only when its quantity is nonzero and nothing is delivered. A row without a serial number but with a batch adds quantity less delivered quantity to that batch, accumulating repeated batches and keeping negative remainders.

**Conditions**

- A row with a serial number never contributes to the batch totals.

**Formula**

batch remainder = sum(`qty` - `delivered_qty`)

**Evidence** [stock_reservation_entry.py L299–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L299-L314) `StockReservationEntry.get_serial_batch_entries`

**Tests cited** `TestStockReservationEntry.test_get_serial_batch_entries_aggregates`

---

<a id="e-stk-plan-231"></a>

### E-STK-PLAN-231 · Automatic serial and batch selection at submission

`defaulting` · trigger `before_submit` · applies to Stock Reservation Entry · confidence high

On submission of a reservation with no originating voucher type, for a serial- or batch-tracked item with no tracking rows, automatic selection (when enabled) switches the mode to Serial and Batch, even if it was Qty. It asks for the absolute reserved quantity of the item in the warehouse, ordered by the caller value or the stock setting. Each selected serial number becomes a row of quantity 1 with its batch taken from the serial record when the item also has batches. Only when no serial number was selected are selected batches added as rows with their quantities.

**Conditions**

- The action is submit and `from_voucher_type` is empty.
- The item has `has_serial_no` or `has_batch_no`.
- Stock Settings `auto_reserve_serial_and_batch` is on and `sb_entries` is empty.

**Steps**

1. Switch the mode and clear the rows.
2. Fetch serials for serial items and batches for batch items.
3. Append serial rows, else batch rows.

**Settings**

- Stock Settings `auto_reserve_serial_and_batch` enables the step.
- Stock Settings `pick_serial_and_batch_based_on` sets the order when the caller passes none.

**Edge cases**

- If nothing is selected no row is added and the later tracking validation refuses the reservation for lack of selections.
- Candidates are not limited to what covers the request; a smaller selection lowers the reserved quantity later.

**Evidence** [stock_reservation_entry.py L405–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L405-L461) `StockReservationEntry.auto_reserve_serial_and_batch`; [serial_no.py L315–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L315-L325) `get_serial_nos_for_outward`; [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`; [serial_batch_bundle.py L1766–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1766-L1774) `get_serial_nos_batch`

**Tests cited** `TestStockReservationEntry.test_auto_reserve_serial_and_batch`

---

<a id="e-stk-plan-232"></a>

### E-STK-PLAN-232 · Tracking checks for production reservations

`validation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

For a reservation of a Work Order or Subcontracting Order that has an originating voucher type, the tracking validation does nothing. Without an origin, the reserved quantity is first checked against the allowed quantity ([E-STK-PLAN-241](/kb/rules/e-stk-plan-3/#e-stk-plan-241)) whatever the reservation mode, and the validation ends if there are no tracking rows; with rows it continues like any other reservation. For all other voucher types the checks run only in Serial and Batch mode.

**Conditions**

- The voucher type decides whether the production exceptions apply.

**Edge cases**

- In Qty mode an unsourced production reservation is therefore checked twice against the same ceiling.

**Evidence** [stock_reservation_entry.py L463–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L463-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L399–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L399-L403) `StockReservationEntry.validate_reservation_based_on_qty`

---

<a id="e-stk-plan-233"></a>

### E-STK-PLAN-233 · Serial number selection of a reservation

`validation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

In Serial and Batch mode for a serialized item, the serial numbers still free to reserve are fetched, ignoring this reservation ([E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250)); if there are none the save is refused. Each row is set to the reservation warehouse and quantity 1. Its serial number with the warehouse (and batch, when the item has batches) must be among the free ones, and no serial may appear twice.

**Conditions**

- The production exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232) apply first.

**Steps**

1. Fetch free serials.
2. For each row set warehouse and quantity, check availability, then uniqueness.

**Refused when**

- No free serial number: refused, naming item and warehouse.
- A serial not free in that warehouse (and batch) is refused with its row number, as possibly reserved elsewhere.
- A repeated serial number is refused with its row number.

**Edge cases**

- Disabled-batch and batch-quantity checks are not applied to serialized items.

**Evidence** [stock_reservation_entry.py L474–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L474-L524) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_auto_reserve_serial_and_batch`, `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`, `TestStockReservationEntryValidation.test_returned_serial_from_partly_delivered_reservation_can_be_reserved_again`

---

<a id="e-stk-plan-234"></a>

### E-STK-PLAN-234 · Batch selection of a reservation

`validation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

In Serial and Batch mode for a batch item without serial numbers, each row takes the reservation warehouse. A disabled batch is refused. The quantity still available for that batch, ignoring this reservation ([E-STK-PLAN-249](/kb/rules/e-stk-plan-3/#e-stk-plan-249)), must be above zero. A row asking more is cut to the available quantity when partial reservation is allowed (written immediately on an edit after submission), otherwise refused. The same batch may appear only once.

**Conditions**

- The production exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232) apply first.

**Settings**

- Stock Settings `allow_partial_reservation` chooses between cutting and refusing.

**Refused when**

- A disabled batch is refused.
- A batch with nothing available is refused.
- A row above the available quantity is refused, stating the maximum, when partial reservation is off.
- A repeated batch is refused.

**Edge cases**

- The comparison of row quantity with availability is unrounded.
- An expired batch yields no available quantity and is refused as unavailable.

**Evidence** [stock_reservation_entry.py L474–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L474-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L526–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L526-L571) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`

**Tests cited** `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_across_batches_reserves_the_full_qty`, `TestStockReservationEntry.test_auto_reserve_serial_and_batch`

---

<a id="e-stk-plan-235"></a>

### E-STK-PLAN-235 · Reserved quantity taken from the tracking rows

`calculation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

After the row checks in Serial and Batch mode the row quantities are summed; a zero sum is refused. For Work Order and Subcontracting Order reservations the validation then ends and the reserved quantity is left as it was. Otherwise the sum is checked against the allowed quantity, except for Subcontracting Inward Order reservations, and is then written to the reservation as its reserved quantity.

**Conditions**

- Serial and Batch mode, after the exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232).

**Refused when**

- A zero total is refused: select serial or batch numbers or change the mode to Qty.

**Formula**

`reserved_qty` = sum of row quantities (non-production vouchers)

**Evidence** [stock_reservation_entry.py L463–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L463-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L573–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L573-L585) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_reservation_summed_with_float_noise_across_batches_is_reserved`

---

<a id="e-stk-plan-236"></a>

### E-STK-PLAN-236 · Reserved quantity written to the voucher row

`state` · trigger `on_submit, on_update_after_submit, on_cancel and later delivery or release updates` · applies to Stock Reservation Entry · confidence high

For Sales Order, Work Order, Production Plan and Subcontracting Order reservations, the net quantity (reserved less delivered, transferred and consumed) of all submitted reservations with the same voucher type, number and detail, in any warehouse, is written (zero if none) to the voucher row field, by default `stock_reserved_qty`. The rows are Sales Order Item, Work Order Item, Production Plan Sub Assembly Item (or Material Request Plan Item when the detail name exists there) and Subcontracting Order Supplied Item. Other voucher types write nothing. The row modification time changes unless the caller says otherwise.

**Conditions**

- The voucher type has a mapped row table.

**Edge cases**

- For a Sales Order packed component the write targets a Sales Order Item name that does not exist, so nothing is stored.
- Delivery updates from selling documents call it without changing the modification time.

**Formula**

sum(`reserved_qty` - `delivered_qty` - `transferred_qty` - `consumed_qty`)

**Evidence** [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`; [selling_controller.py L1315–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1315-L1319) `SellingController.update_stock_reservation_entries`

**Tests cited** `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-237"></a>

### E-STK-PLAN-237 · Reserved quantity written to the pick list row

`state` · trigger `on_submit and on_cancel` · applies to Stock Reservation Entry · confidence high

Only for a reservation that originates from a Pick List and has both list number and row, the reserved quantities of all submitted reservations from that list row are summed and written (zero if none) to the Pick List Item, by default in `stock_reserved_qty`, changing its modification time by default.

**Conditions**

- `from_voucher_type` is Pick List and `from_voucher_no` and `from_voucher_detail_no` are set.

**Edge cases**

- Delivered quantity is not deducted here.
- Edits after submission do not call it.

**Formula**

sum(`reserved_qty`)

**Evidence** [stock_reservation_entry.py L625–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L625-L649) `StockReservationEntry.update_reserved_qty_in_pick_list`; [stock_reservation_entry.py L129–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L151) `StockReservationEntry.on_submit`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`

---

<a id="e-stk-plan-238"></a>

### E-STK-PLAN-238 · Bin reserved stock

`state` · trigger `on_submit, on_update_after_submit, on_cancel and later delivery or release updates` · applies to Stock Reservation Entry · confidence high

The Bin of the item and warehouse is fetched or created and its `reserved_stock` is set to the net quantity (reserved less delivered, transferred and consumed) of submitted reservations of that item and warehouse whose delivered quantity is below the reserved quantity, zero if none, updating its modification time.

**Conditions**

- Runs after the voucher and status updates.

**Edge cases**

- The underlying query, if called without a warehouse, groups by warehouse and returns only the first group.

**Formula**

sum(`reserved_qty` - `delivered_qty` - `transferred_qty` - `consumed_qty`)

**Evidence** [stock_reservation_entry.py L651–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L651-L656) `StockReservationEntry.update_reserved_stock_in_bin`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_against_sales_order`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-239"></a>

### E-STK-PLAN-239 · Status of a reservation

`state` · trigger `called-by:StockReservationEntry.on_submit` · applies to Stock Reservation Entry · confidence high

An explicit status passed to the update is stored as given; otherwise it is derived in this order. A cancelled record is Cancelled and any other unsubmitted one Draft. With a nonzero transferred quantity, transfer plus consumption below the reserved quantity (both rounded) is Partially Used, otherwise Closed. Else delivery plus consumption reaching the reserved quantity is Delivered, a delivery that is nonzero after rounding is Partially Delivered, and any consumption is Partially Used. Otherwise a rounded reserved quantity at least the rounded voucher quantity is Reserved, else Partially Reserved.

**Edge cases**

- Rounding uses the reserved quantity precision; the Delivered test compares unrounded figures.
- The modification time is updated unless the caller says otherwise.

**Evidence** [stock_reservation_entry.py L658–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L658-L662) `StockReservationEntry.update_status`; [stock_reservation_entry.py L2355–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2355-L2359) `set_delivered_qty`; [stock_reservation_entry.py L2362–2383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2362-L2383) `get_status`

**Tests cited** `TestStockReservationEntry.test_update_status`, `TestStockReservationEntry.test_reservation_summed_with_float_noise_across_batches_is_reserved`, `TestStockReservationEntryValidation.test_partially_consumed_reservation_is_partially_used`

---

<a id="e-stk-plan-240"></a>

### E-STK-PLAN-240 · Which submitted reservations may be edited

`validation` · trigger `on_update_after_submit` · applies to Stock Reservation Entry · confidence high

An edit after submission is refused when the status is Partially Delivered or Delivered, or when the reservation originates from a Pick List. It is also refused when the sum of delivered, consumed and transferred quantity, rounded at the reserved quantity precision, is above zero and the tracking rows differ from the saved ones. Other edits pass this check.

**Conditions**

- Checks are made in that order.

**Refused when**

- A delivered or partly delivered reservation is refused: cancel it and create a new one.
- A Pick List reservation is refused in the same way.
- Changing serial or batch rows of a used reservation is refused.

**Edge cases**

- Rows are compared field by field ignoring creation and modification stamps, and a change in their number counts as a difference.

**Evidence** [stock_reservation_entry.py L664–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L664-L684) `StockReservationEntry.can_be_updated`; [document.py L1198–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1225) `Document.is_child_table_same`

**Tests cited** `TestStockReservationEntryValidation.test_used_entry_refuses_only_serial_and_batch_changes`

---
