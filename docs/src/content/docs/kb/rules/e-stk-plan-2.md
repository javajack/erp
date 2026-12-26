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

Remove negative locations before summing available stock. If required exceeds available, warn with item and missing units, distinguishing existing picks when hold details are present. This warning does not reject allocation.

**Conditions**

- Remove negative locations before summing available stock.
- If required exceeds available, warn with item and missing units, distinguishing existing picks when hold details are present.

**Steps**

1. If required exceeds available, warn with item and missing units, distinguishing existing picks when hold details are present.
2. This warning does not reject allocation.

**Edge cases**

- If required exceeds available, warn with item and missing units, distinguishing existing picks when hold details are present.

**Formula**

Missing units equal required less available.

**Evidence** [pick_list.py L1563–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1563-L1585) `validate_picked_materials`

**Tests cited** `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`

---

<a id="e-stk-plan-122"></a>

### E-STK-PLAN-122 · Deduct prior holds

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Keep unmatched warehouse or warehouse-batch rows. Consume matching held quantity across rows, mutating the remaining hold. Even for zero holds remove picked serials preserving order and cap quantity at surviving serial count. Keep matched rows only when positive at pick quantity precision.

**Conditions**

- Even for zero holds remove picked serials preserving order and cap quantity at surviving serial count.
- Keep matched rows only when positive at pick quantity precision.

**Steps**

1. Consume matching held quantity across rows, mutating the remaining hold.
2. Even for zero holds remove picked serials preserving order and cap quantity at surviving serial count.
3. Keep matched rows only when positive at pick quantity precision.

**Edge cases**

- Even for zero holds remove picked serials preserving order and cap quantity at surviving serial count.

**Formula**

Each row absorbs the lesser of outstanding hold and available units.

**Evidence** [pick_list.py L1588–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1588-L1619) `filter_locations_by_picked_materials`

**Tests cited** `TestPickList.test_filter_locations_consumes_picked_qty_across_rows`, `TestPickList.test_filter_locations_preserves_serial_order`, `TestPickList.test_filter_locations_offers_no_more_qty_than_free_serial_nos`, `TestPickList.test_reduced_hold_keeps_its_picked_serials_away_from_other_picks`

---

<a id="e-stk-plan-123"></a>

### E-STK-PLAN-123 · Exclude reserved serials

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Collect reserved serials for the item except those of own vouchers. If none return unchanged. Remove matching serials from each location, subtract only newly removed count and keep strictly positive locations.

**Conditions**

- Collect reserved serials for the item except those of own vouchers.
- If none return unchanged.
- Remove matching serials from each location, subtract only newly removed count and keep strictly positive locations.

**Steps**

1. If none return unchanged.
2. Remove matching serials from each location, subtract only newly removed count and keep strictly positive locations.

**Edge cases**

- If none return unchanged.

**Formula**

New quantity equals previous quantity minus serial count removed.

**Evidence** [pick_list.py L1622–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1622-L1636) `remove_serial_nos_reserved_for_others`

**Tests cited** `TestPickList.test_work_order_pick_uses_serials_reserved_for_it`, `TestPickList.test_pick_skips_serial_nos_reserved_for_other_orders`, `TestPickList.test_pick_counts_serial_nos_reserved_by_other_pick_list_once`, `TestPickList.test_pick_keeps_draft_hold_without_serial_nos_when_skipping_reserved`, `TestPickList.test_work_order_pick_skips_serial_nos_reserved_for_other_work_order`

---

<a id="e-stk-plan-124"></a>

### E-STK-PLAN-124 · Dual tracking

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Begin with batch candidates. For each fetch every serial for company, item, batch and warehouse in creation order. Replace even the demand-limited batch quantity with the full serial count.

**Conditions**

- For each fetch every serial for company, item, batch and warehouse in creation order.

**Steps**

1. For each fetch every serial for company, item, batch and warehouse in creation order.
2. Replace even the demand-limited batch quantity with the full serial count.

**Formula**

Location quantity equals matching serial count.

**Evidence** [pick_list.py L1639–1676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1639-L1676) `get_available_item_locations_for_serial_and_batched_item`

**Tests cited** `TestPickList.test_pick_list_for_batched_and_serialised_item`

---

<a id="e-stk-plan-125"></a>

### E-STK-PLAN-125 · Serial candidates

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Fetch serials by item in creation order. With explicit warehouse scope require membership, otherwise require nonblank warehouse and matching company. Exclude rejected warehouses unless requested. Group by warehouse in encounter order with ordered serials and count.

**Conditions**

- With explicit warehouse scope require membership, otherwise require nonblank warehouse and matching company.
- Exclude rejected warehouses unless requested.

**Steps**

1. With explicit warehouse scope require membership, otherwise require nonblank warehouse and matching company.
2. Exclude rejected warehouses unless requested.
3. Group by warehouse in encounter order with ordered serials and count.

**Formula**

Quantity equals serial count per warehouse.

**Evidence** [pick_list.py L1679–1725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1679-L1725) `get_available_item_locations_for_serialized_item`

**Tests cited** `TestPickList.test_pick_list_shows_serial_no_for_serialized_item`, `TestPickList.test_rows_of_the_same_serialized_item_get_the_oldest_serial_nos_in_a_fractional_uom`

---

<a id="e-stk-plan-126"></a>

### E-STK-PLAN-126 · Batch candidates

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Request automatic batches by item, company, warehouse scope and configured picking order. Unless included, omit rejected warehouses. Sum quantities by warehouse then batch preserving first encounter order at both levels.

**Conditions**

- Unless included, omit rejected warehouses.

**Steps**

1. Unless included, omit rejected warehouses.
2. Sum quantities by warehouse then batch preserving first encounter order at both levels.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` selects batch order.

**Edge cases**

- Unless included, omit rejected warehouses.

**Formula**

Location quantity equals sum for each warehouse and batch.

**Evidence** [pick_list.py L1728–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1728-L1771) `get_available_item_locations_for_batched_item`

**Tests cited** `TestPickList.test_pick_list_shows_batch_no_for_batched_item`, `TestPickList.test_pick_list_warehouse_for_batched_item`

---

<a id="e-stk-plan-127"></a>

### E-STK-PLAN-127 · Untracked candidates

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Return positive actual Bin amounts for the item ordered by bin creation. Restrict to supplied warehouses or join warehouse to require company when unrestricted. Unless included, filter rejected warehouses.

**Conditions**

- Return positive actual Bin amounts for the item ordered by bin creation.
- Restrict to supplied warehouses or join warehouse to require company when unrestricted.
- Unless included, filter rejected warehouses.

**Steps**

1. Restrict to supplied warehouses or join warehouse to require company when unrestricted.
2. Unless included, filter rejected warehouses.

**Edge cases**

- Unless included, filter rejected warehouses.

**Formula**

Available quantity equals `actual_qty`.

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

A pick list passed to the mapping guard must contain at least one location. No quantity check occurs here.

**Conditions**

- An empty list prompts for location rows.

**Refused when**

- An empty list prompts for location rows.

**Edge cases**

- No quantity check occurs here.

**Evidence** [pick_list.py L1265–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1265-L1267) `validate_item_locations`

---

<a id="e-stk-plan-130"></a>

### E-STK-PLAN-130 · Generate outbound drafts

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_delivery` · applies to Pick List · confidence high

Delivery Note shortcut fixes the target. Otherwise use explicit target then request argument then Delivery Note. Require readable list and locations. Sort and group order headers, creating documents per group. Separately save unordered rows against supplied target if any has picked above delivered. Return one document directly or display links for multiple without returning a collection.

**Conditions**

- Otherwise use explicit target then request argument then Delivery Note.
- Require readable list and locations.
- Separately save unordered rows against supplied target if any has picked above delivered.
- Return one document directly or display links for multiple without returning a collection.

**Steps**

1. Otherwise use explicit target then request argument then Delivery Note.
2. Require readable list and locations.
3. Sort and group order headers, creating documents per group.
4. Separately save unordered rows against supplied target if any has picked above delivered.
5. Return one document directly or display links for multiple without returning a collection.

**Refused when**

- Missing read access denies creation.
- No resulting documents reports no remaining picked stock.

**Edge cases**

- Otherwise use explicit target then request argument then Delivery Note.

**Evidence** [pick_list.py L1804–1805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1804-L1805) `create_delivery_note`; [pick_list.py L1825–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1825-L1856) `create_delivery`

**Tests cited** `TestPickList.test_delivery_mapping_requires_pick_list_read_permission`, `TestPickList.test_multiple_dn_creation`, `TestPickList.test_no_delivery_note_when_less_than_one_bundle_is_picked`, `TestPickList.test_pick_list_with_and_without_so`, `TestPickList.test_delivery_from_pick_list_whose_rows_without_so_are_delivered`

---

<a id="e-stk-plan-131"></a>

### E-STK-PLAN-131 · Find existing drafts

`permission` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_existing_drafts` · applies to Pick List · confidence high

After checking target type and list read permission, return accessible draft names linked through `against_pick_list` ordered by name using default page size.

**Conditions**

- After checking target type and list read permission, return accessible draft names linked through `against_pick_list` ordered by name using default page size.

**Refused when**

- Targets other than Sales Invoice and Delivery Note are unsupported.
- Unreadable pick lists deny lookup.

**Evidence** [pick_list.py L1809–1821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1809-L1821) `get_existing_drafts`

---

<a id="e-stk-plan-132"></a>

### E-STK-PLAN-132 · Compatible delivery groups

`integration` · trigger `called-by:create_delivery` · applies to Pick List · confidence high

Fetch headers for nonempty order references and attach sales tax rows ordered by parent and index. Compare string values of customer, company, dispatch, shipping and customer addresses, currency, selling list, tax template, discount basis, percentage and amount, terms template and text and payment terms template. Include ordered tax tuples of charge type, account, rate, reference row, inclusive flag and cost center. Append order identity for a nonzero fixed discount without percentage or any Actual tax, preventing merging.

**Conditions**

- Fetch headers for nonempty order references and attach sales tax rows ordered by parent and index.
- Append order identity for a nonzero fixed discount without percentage or any Actual tax, preventing merging.

**Steps**

1. Compare string values of customer, company, dispatch, shipping and customer addresses, currency, selling list, tax template, discount basis, percentage and amount, terms template and text and payment terms template.
2. Include ordered tax tuples of charge type, account, rate, reference row, inclusive flag and cost center.
3. Append order identity for a nonzero fixed discount without percentage or any Actual tax, preventing merging.

**Evidence** [pick_list.py L1886–1896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1886-L1896) `get_header_key`; [pick_list.py L1899–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1899-L1903) `has_order_specific_amounts`; [pick_list.py L1906–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1906-L1920) `get_sales_order_headers`; [pick_list.py L1923–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1923-L1937) `get_sales_order_taxes`

**Tests cited** `TestPickList.test_orders_with_different_discounts_get_their_own_delivery_note`, `TestPickList.test_orders_with_different_taxes_or_terms_get_their_own_delivery_note`, `TestPickList.test_discounted_orders_with_different_tax_rows_get_their_own_delivery_note`, `TestPickList.test_creating_dn_from_so_with_different_addresses`

---

<a id="e-stk-plan-133"></a>

### E-STK-PLAN-133 · Deliver without order

`integration` · trigger `called-by:create_delivery` · applies to Pick List · confidence high

Reuse supplied target or initialize with unset currency. Set company and default missing customer from list, map locations using rate and name without parent and optional selection, bypass mandatory checks and force invoice stock update. The Delivery Note shortcut saves immediately.

**Conditions**

- Set company and default missing customer from list, map locations using rate and name without parent and optional selection, bypass mandatory checks and force invoice stock update.

**Steps**

1. Set company and default missing customer from list, map locations using rate and name without parent and optional selection, bypass mandatory checks and force invoice stock update.
2. The Delivery Note shortcut saves immediately.

**Evidence** [pick_list.py L1940–1941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1940-L1941) `create_dn_wo_so`; [pick_list.py L1944–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1944-L1969) `create_delivery_wo_so`

**Tests cited** `TestPickList.test_sales_invoice_from_pick_list_copies_old_batch_serial_fields`, `TestPickList.test_sales_invoice_from_pick_list_copies_serial_and_batch_bundle`, `TestPickList.test_sales_invoice_from_pick_list_without_so_takes_company_currency`

---

<a id="e-stk-plan-134"></a>

### E-STK-PLAN-134 · Collect multiple lists

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_dn_for_pick_lists` · applies to Pick List · confidence high

Decode optional arguments, require readable populated list and choose explicit order or distinct linked orders. If customer supplied retain only its matching orders. Map into the given Delivery Note. Include unordered rows only without explicit order, without a conflicting nonempty list customer and with unordered locations, reconstructing serialized target and forwarding selected children.

**Conditions**

- Decode optional arguments, require readable populated list and choose explicit order or distinct linked orders.
- If customer supplied retain only its matching orders.
- Include unordered rows only without explicit order, without a conflicting nonempty list customer and with unordered locations, reconstructing serialized target and forwarding selected children.

**Steps**

1. If customer supplied retain only its matching orders.
2. Map into the given Delivery Note.
3. Include unordered rows only without explicit order, without a conflicting nonempty list customer and with unordered locations, reconstructing serialized target and forwarding selected children.

**Refused when**

- Missing read permission denies mapping.
- An empty list requires locations.

**Edge cases**

- If customer supplied retain only its matching orders.

**Evidence** [pick_list.py L1973–2019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1973-L2019) `create_dn_for_pick_lists`

**Tests cited** `TestPickList.test_delivery_note_maps_only_the_selected_pick_list_rows`, `TestPickList.test_delivery_note_leaves_out_unselected_bundles_and_rows_without_order`, `TestPickList.test_multiple_pick_lists_delivery_note`

---

<a id="e-stk-plan-135"></a>

### E-STK-PLAN-135 · Save order groups

`automation` · trigger `called-by:create_delivery` · applies to Pick List · confidence high

Create one mapped target per compatible order group and skip absent or empty documents. Bypass mandatory checks, force stock updates on invoices and save before collecting results. The Delivery Note wrapper uses the same grouping.

**Conditions**

- Create one mapped target per compatible order group and skip absent or empty documents.
- Bypass mandatory checks, force stock updates on invoices and save before collecting results.

**Steps**

1. Bypass mandatory checks, force stock updates on invoices and save before collecting results.
2. The Delivery Note wrapper uses the same grouping.

**Evidence** [pick_list.py L2022–2023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2022-L2023) `create_dn_with_so`; [pick_list.py L2026–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2026-L2042) `create_delivery_with_so`

**Tests cited** `TestPickList.test_multiple_dn_creation`, `TestPickList.test_delivery_from_a_pick_list_skips_bundles_it_does_not_complete`, `TestPickList.test_no_delivery_note_when_less_than_one_bundle_is_picked`

---

<a id="e-stk-plan-136"></a>

### E-STK-PLAN-136 · Initialize ordered delivery

`integration` · trigger `called-by:create_delivery_with_so` · applies to Pick List · confidence high

Return supplied target unchanged without orders. Otherwise initialize from the first iterated order using the appropriate sales mapper with item mapping off and list pricing preference. Stop if no target. For each order pass selected children, map rate, order detail and parent into the document-specific sales reference and allow only rows with absolute delivered below absolute order quantity and no supplier delivery.

**Conditions**

- Return supplied target unchanged without orders.
- Otherwise initialize from the first iterated order using the appropriate sales mapper with item mapping off and list pricing preference.
- Stop if no target.
- For each order pass selected children, map rate, order detail and parent into the document-specific sales reference and allow only rows with absolute delivered below absolute order quantity and no supplier delivery.

**Steps**

1. Otherwise initialize from the first iterated order using the appropriate sales mapper with item mapping off and list pricing preference.
2. Stop if no target.
3. For each order pass selected children, map rate, order detail and parent into the document-specific sales reference and allow only rows with absolute delivered below absolute order quantity and no supplier delivery.

**Edge cases**

- Otherwise initialize from the first iterated order using the appropriate sales mapper with item mapping off and list pricing preference.

**Porting notes**

- Set iteration can select different first orders.

**Evidence** [pick_list.py L2045–2048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2045-L2048) `create_dn_from_so`; [pick_list.py L2051–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2051-L2085) `create_delivery_from_so`

**Tests cited** `TestPickList.test_pick_list_skips_drop_ship_bundle_rows`, `TestPickList.test_sales_invoice_from_sales_order_pick_list_updates_sales_order`, `TestPickList.test_ignore_pricing_rule_in_pick_list`

---

<a id="e-stk-plan-137"></a>

### E-STK-PLAN-137 · Map pending locations

`calculation` · trigger `called-by:create_delivery_from_so` · applies to Pick List · confidence high

Match the specified sales order exactly, treating an empty row link as absent. Skip components, nonpositive remainders, unselected rows under a nonempty filter and found order rows failing mapper condition. Map from order detail or location, link list and row and copy warehouse, batch, remaining serials and legacy flag. Divide picked less delivered by child factor or unity, removing zero rows, then assign cost center. Add bundles for orders, finalize target then set company from list and customer from order when present.

**Conditions**

- Skip components, nonpositive remainders, unselected rows under a nonempty filter and found order rows failing mapper condition.
- Add bundles for orders, finalize target then set company from list and customer from order when present.

**Steps**

1. Skip components, nonpositive remainders, unselected rows under a nonempty filter and found order rows failing mapper condition.
2. Map from order detail or location, link list and row and copy warehouse, batch, remaining serials and legacy flag.
3. Divide picked less delivered by child factor or unity, removing zero rows, then assign cost center.
4. Add bundles for orders, finalize target then set company from list and customer from order when present.

**Edge cases**

- Skip components, nonpositive remainders, unselected rows under a nonempty filter and found order rows failing mapper condition.

**Formula**

Target units equal pending picked stock divided by effective factor.

**Evidence** [pick_list.py L2088–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2088-L2139) `map_pl_locations`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_gets_only_undelivered_serial_nos`, `TestPickList.test_delivery_note_maps_only_the_selected_pick_list_rows`, `TestPickList.test_create_second_delivery_note_with_fully_delivered_location`

---

<a id="e-stk-plan-138"></a>

### E-STK-PLAN-138 · Remaining serial text

`calculation` · trigger `called-by:map_pl_locations` · applies to Pick List · confidence high

For rows with serial text and movement collect moved names lowercased by pick detail. Without movement return original text, otherwise exclude matches case-insensitively and join remaining names in original order up to nonnegative integer pending stock. Default to deliveries and use transfers when specified.

**Conditions**

- For rows with serial text and movement collect moved names lowercased by pick detail.
- Without movement return original text, otherwise exclude matches case-insensitively and join remaining names in original order up to nonnegative integer pending stock.
- Default to deliveries and use transfers when specified.

**Steps**

1. Without movement return original text, otherwise exclude matches case-insensitively and join remaining names in original order up to nonnegative integer pending stock.
2. Default to deliveries and use transfers when specified.

**Edge cases**

- Without movement return original text, otherwise exclude matches case-insensitively and join remaining names in original order up to nonnegative integer pending stock.

**Formula**

Limit equals integer picked less moved floored at zero.

**Evidence** [pick_list.py L2142–2148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2142-L2148) `get_moved_serial_nos`; [pick_list.py L2151–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2151-L2161) `get_pending_serial_nos`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_gets_only_undelivered_serial_nos`, `TestPickList.test_next_delivery_from_pick_list_after_an_unpicked_serial_no_gets_its_pending_qty`, `TestPickList.test_next_stock_entry_from_pick_list_gets_only_untransferred_serial_nos`, `TestPickList.test_next_delivery_from_pick_list_skips_a_returned_serial_no`, `TestPickList.test_next_stock_entry_from_pick_list_skips_a_serial_no_moved_back_to_its_warehouse`

---

<a id="e-stk-plan-139"></a>

### E-STK-PLAN-139 · Identify consumed entries

`integration` · trigger `called-by:get_moved_serial_nos` · applies to Pick List · confidence high

For requested pick details collect submitted Delivery Note Item, Sales Invoice Item and Stock Entry Detail names mapped back to pick detail. Return empty without inputs or matches. Group serial, batch and quantity of joined submitted uncancelled outward bundles by mapped detail without netting inward returns.

**Conditions**

- For requested pick details collect submitted Delivery Note Item, Sales Invoice Item and Stock Entry Detail names mapped back to pick detail.
- Return empty without inputs or matches.
- Group serial, batch and quantity of joined submitted uncancelled outward bundles by mapped detail without netting inward returns.

**Steps**

1. Return empty without inputs or matches.
2. Group serial, batch and quantity of joined submitted uncancelled outward bundles by mapped detail without netting inward returns.

**Evidence** [pick_list.py L2164–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2164-L2201) `get_moved_entries`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_copies_only_undelivered_serial_nos_of_its_bundle`, `TestPickList.test_next_delivery_from_pick_list_skips_a_returned_serial_no_of_its_bundle`, `TestPickList.test_next_delivery_from_pick_list_copies_only_undelivered_batch_qty_of_its_bundle`, `TestPickList.test_next_stock_entry_from_pick_list_skips_a_serial_no_moved_back_to_its_warehouse`

---

<a id="e-stk-plan-140"></a>

### E-STK-PLAN-140 · Map whole bundle parents

`calculation` · trigger `called-by:map_pl_locations` · applies to Pick List · confidence high

Select bundle order details represented by any selected component if selection is nonempty. Skip other orders and zero whole pending counts. Map the parent sales detail once, using all its pending components for the count, set list link and cost center, and round units at target precision.

**Conditions**

- Select bundle order details represented by any selected component if selection is nonempty.
- Skip other orders and zero whole pending counts.
- Map the parent sales detail once, using all its pending components for the count, set list link and cost center, and round units at target precision.

**Steps**

1. Skip other orders and zero whole pending counts.
2. Map the parent sales detail once, using all its pending components for the count, set list link and cost center, and round units at target precision.

**Edge cases**

- Skip other orders and zero whole pending counts.

**Formula**

Target quantity equals pending whole bundles divided by target factor or unity.

**Evidence** [pick_list.py L2204–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2204-L2207) `add_product_bundles_to_delivery_note`; [pick_list.py L2210–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2210-L2245) `add_product_bundles_to_target`

**Tests cited** `TestPickList.test_bundle_with_repeated_component_keeps_undelivered_bundles_pending`, `TestPickList.test_delivery_from_a_pick_list_skips_bundles_it_does_not_complete`, `TestPickList.test_bundle_sold_in_non_stock_uom_is_delivered_in_order_uom`, `TestPickList.test_delivery_note_leaves_out_unselected_bundles_and_rows_without_order`, `TestPickList.test_second_delivery_note_maps_only_undelivered_bundles`

---

<a id="e-stk-plan-141"></a>

### E-STK-PLAN-141 · Create transfer draft

`integration` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.create_stock_entry` · applies to Pick List · confidence high

Decode supplied pick list and require read permission and locations. Initialize Stock Entry with list, purpose and company. Prefer request job card, then list work order, then request, then standalone lines. Set entry type and if empty report already transferred and return the message result. Otherwise fill missing values and return document data.

**Conditions**

- Decode supplied pick list and require read permission and locations.
- Set entry type and if empty report already transferred and return the message result.
- Otherwise fill missing values and return document data.

**Steps**

1. Initialize Stock Entry with list, purpose and company.
2. Prefer request job card, then list work order, then request, then standalone lines.
3. Set entry type and if empty report already transferred and return the message result.
4. Otherwise fill missing values and return document data.

**Refused when**

- Unreadable lists deny mapping.
- Empty locations require rows.

**Edge cases**

- Otherwise fill missing values and return document data.

**Evidence** [pick_list.py L2249–2279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2249-L2279) `create_stock_entry`

**Tests cited** `TestPickList.test_stock_entry_from_work_order_pick_list_moves_picked_serials`, `TestPickList.test_stock_entry_moves_only_the_picked_item`

---

<a id="e-stk-plan-142"></a>

### E-STK-PLAN-142 · Pending work order lookup

`report` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_pending_work_orders` · applies to Pick List · confidence high

Require Pick List access and company screening. Select name, company and planned start for submitted company orders outside Completed and Stopped with quantity above transferred manufacturing amount and name containing search text. Order by positive match position else 99999 then name, apply supplied offset and integer page length and honor requested dictionary output.

**Conditions**

- Require Pick List access and company screening.
- Select name, company and planned start for submitted company orders outside Completed and Stopped with quantity above transferred manufacturing amount and name containing search text.

**Steps**

1. Select name, company and planned start for submitted company orders outside Completed and Stopped with quantity above transferred manufacturing amount and name containing search text.
2. Order by positive match position else 99999 then name, apply supplied offset and integer page length and honor requested dictionary output.

**Refused when**

- Missing list access denies lookup.

**Evidence** [pick_list.py L2283–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2283-L2303) `get_pending_work_orders`

---

<a id="e-stk-plan-143"></a>

### E-STK-PLAN-143 · Item stock preview

`defaulting` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_item_details` · applies to Pick List · confidence high

Require Pick List access and return stock unit plus supplied unit or stock default. Resolve factor only for supplied unit. With warehouse return numeric Bin actual stock, with company return sum of actual stock joined to company warehouses for item.

**Conditions**

- Require Pick List access and return stock unit plus supplied unit or stock default.
- Resolve factor only for supplied unit.
- With warehouse return numeric Bin actual stock, with company return sum of actual stock joined to company warehouses for item.

**Steps**

1. Resolve factor only for supplied unit.
2. With warehouse return numeric Bin actual stock, with company return sum of actual stock joined to company warehouses for item.

**Refused when**

- Missing list permission denies details.

**Evidence** [pick_list.py L2307–2320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2307-L2320) `get_item_details`; [pick_list.py L2323–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2323-L2328) `get_actual_qty`; [get_item_details.py L1974–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1974-L1984) `<module>`

**Tests cited** `TestPickList.test_draft_pick_list_loads_with_the_ordered_conversion_factor`

---

<a id="e-stk-plan-144"></a>

### E-STK-PLAN-144 · Cost center selection

`defaulting` · trigger `called-by:map_pl_locations` · applies to Pick List · confidence high

Set target cost center from target project, then company buying cost center on Item Default first for item then item group. If none resolve leave the assigned result empty.

**Conditions**

- Set target cost center from target project, then company buying cost center on Item Default first for item then item group.
- If none resolve leave the assigned result empty.

**Edge cases**

- If none resolve leave the assigned result empty.

**Evidence** [pick_list.py L2331–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2331-L2332) `update_delivery_note_item`; [pick_list.py L2335–2343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2335-L2343) `update_child_item`; [pick_list.py L2346–2352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2346-L2352) `get_cost_center`

---

<a id="e-stk-plan-145"></a>

### E-STK-PLAN-145 · Finish outbound target

`integration` · trigger `called-by:map_pl_locations` · applies to Pick List · confidence medium

Run target defaults first, then populate purchase order numbers, then recompute taxes and totals. The dedicated Delivery Note wrapper uses the same order.

**Open questions**

- What external pricing adjustments occur at save?

**Evidence** [pick_list.py L2355–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2355-L2356) `set_delivery_note_missing_values`; [pick_list.py L2359–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2359-L2362) `set_target_missing_values`

---

<a id="e-stk-plan-146"></a>

### E-STK-PLAN-146 · Card transfer

`calculation` · trigger `called-by:create_stock_entry` · applies to Pick List · confidence high

Set manufacture transfer purpose, job and work links, BOM mode with semi-finished BOM preferred, project and work in progress destination. Map positive pending locations with common fields and same target, attaching job detail through matching request detail or blank.

**Formula**

Finished output equals maximum of zero and card quantity less transferred.

**Evidence** [pick_list.py L2369–2407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2369-L2407) `update_stock_entry_based_on_job_card`; [pick_list.py L2410–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2410-L2424) `get_job_card_items_by_material_request_item`

---

<a id="e-stk-plan-147"></a>

### E-STK-PLAN-147 · Order transfer

`integration` · trigger `called-by:create_stock_entry` · applies to Pick List · confidence high

Use manufacture transfer purpose, work order company, project, BOM mode and multilevel flag, zero finished quantity and inspection requirement from any BOM. Set work in progress destination unless it is a group and transfer is skipped, then leave empty. Apply that destination to all positive pending rows.

**Conditions**

- Set work in progress destination unless it is a group and transfer is skipped, then leave empty.

**Steps**

1. Set work in progress destination unless it is a group and transfer is skipped, then leave empty.
2. Apply that destination to all positive pending rows.

**Evidence** [pick_list.py L2427–2459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2427-L2459) `update_stock_entry_based_on_work_order`

**Tests cited** `TestPickList.test_stock_entry_from_work_order_pick_list_moves_picked_serials`, `TestPickList.test_stock_entry_from_work_order_pick_list_moves_an_alternative_item`

---

<a id="e-stk-plan-148"></a>

### E-STK-PLAN-148 · Other transfer destinations

`integration` · trigger `called-by:create_stock_entry` · applies to Pick List · confidence high

For request transfers with positive pending stock use each linked request row's warehouse or null without detail. Standalone transfers also skip nonpositive rows but set no destination. Both use pending serials.

**Conditions**

- For request transfers with positive pending stock use each linked request row's warehouse or null without detail.
- Standalone transfers also skip nonpositive rows but set no destination.

**Steps**

1. Standalone transfers also skip nonpositive rows but set no destination.
2. Both use pending serials.

**Evidence** [pick_list.py L2462–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2462-L2477) `update_stock_entry_based_on_material_request`; [pick_list.py L2480–2490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2480-L2490) `update_stock_entry_items_with_no_reference`

**Tests cited** `TestPickList.test_get_items_keeps_pick_list_rows_on_stock_entry`, `TestPickList.test_stock_entry_moves_only_the_picked_item`

---

<a id="e-stk-plan-149"></a>

### E-STK-PLAN-149 · Transfer detail fields

`calculation` · trigger `called-by:update_stock_entry_based_on_work_order` · applies to Pick List · confidence high

Use picked less transferred as stock transfer quantity. Divide by factor or unity and round at location transaction quantity precision. Copy item identity, both units, original factor, warehouse as source, request links, pending transfer serials, batch, legacy flag and pick detail.

**Conditions**

- The transfer mapper passes a location and previously moved serials.

**Steps**

1. Divide by factor or unity and round at location transaction quantity precision.
2. Copy item identity, both units, original factor, warehouse as source, request links, pending transfer serials, batch, legacy flag and pick detail.

**Formula**

`transfer_qty` equals `picked_qty` minus `transferred_qty`.

**Evidence** [pick_list.py L2493–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2493-L2495) `get_pending_transfer_stock_qty`; [pick_list.py L2498–2513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2498-L2513) `update_common_item_properties`

**Tests cited** `TestPickList.test_stock_entry_transfers_the_picked_qty_in_a_fractional_uom`, `TestPickList.test_get_items_keeps_pick_list_rows_on_stock_entry`, `TestPickList.test_next_stock_entry_from_pick_list_gets_only_untransferred_serial_nos`

---

<a id="e-stk-plan-150"></a>

### E-STK-PLAN-150 · Company scope

`permission` · trigger `called-by:get_pick_list_query` · applies to Pick List · confidence high

Permit absent or empty company in this helper. For nonempty text enforce any nonempty list of companies allowed to the current user for Pick List.

**Conditions**

- For nonempty text enforce any nonempty list of companies allowed to the current user for Pick List.

**Refused when**

- Non-null nontext values require text.
- A company outside restrictions is denied.

**Evidence** [pick_list.py L2528–2539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2528-L2539) `check_pick_list_company`

**Tests cited** `TestPickList.test_pick_list_query_keeps_company_restricted_user_in_own_company`, `TestPickList.test_pick_list_query_refuses_a_company_that_is_not_text`

---

<a id="e-stk-plan-151"></a>

### E-STK-PLAN-151 · Delivery list selector

`report` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.get_pick_list_query` · applies to Pick List · confidence high

Require Pick List access and company, then enforce company scope. Join locations and optionally orders. Select submitted Delivery lists in Open or Partly Delivered for that company matching requested order customer or list customer on null. Apply user conditions for both types, optional exact order and substring across metadata search fields. Group by list and return name, customer and distinct orders separated by line breaks without explicit pagination or sorting.

**Conditions**

- Require Pick List access and company, then enforce company scope.
- Select submitted Delivery lists in Open or Partly Delivered for that company matching requested order customer or list customer on null.
- Apply user conditions for both types, optional exact order and substring across metadata search fields.
- Group by list and return name, customer and distinct orders separated by line breaks without explicit pagination or sorting.

**Steps**

1. Join locations and optionally orders.
2. Select submitted Delivery lists in Open or Partly Delivered for that company matching requested order customer or list customer on null.
3. Apply user conditions for both types, optional exact order and substring across metadata search fields.
4. Group by list and return name, customer and distinct orders separated by line breaks without explicit pagination or sorting.

**Refused when**

- Missing permission denies lookup.
- Missing company prompts for selection.

**Evidence** [pick_list.py L2543–2595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2543-L2595) `get_pick_list_query`

**Tests cited** `TestPickList.test_pick_list_query_lists_pick_list_without_sales_order_for_its_customer`, `TestPickList.test_pick_list_query_keeps_company_restricted_user_in_own_company`, `TestPickList.test_pick_list_query_follows_user_permissions`, `TestPickList.test_pick_list_query_refuses_a_company_that_is_not_text`

---

<a id="e-stk-plan-152"></a>

### E-STK-PLAN-152 · Delivered component totals

`calculation` · trigger `called-by:PickList.update_bundle_delivered_qty` · applies to Pick List · confidence high

Join submitted delivery note and invoice details for this list and requested order details to packed rows by parent, detail and type. Require stock update on invoices. Sum packed quantity grouped by order detail, item, warehouse, batch and serial text. Combine both types by the first four keys with blank batch fallback and union parsed lowercase serials.

**Conditions**

- Join submitted delivery note and invoice details for this list and requested order details to packed rows by parent, detail and type.
- Require stock update on invoices.

**Steps**

1. Require stock update on invoices.
2. Sum packed quantity grouped by order detail, item, warehouse, batch and serial text.
3. Combine both types by the first four keys with blank batch fallback and union parsed lowercase serials.

**Formula**

Total equals signed sum of packed quantities.

**Evidence** [pick_list.py L2598–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2607) `get_delivered_bundle_component_qty`; [pick_list.py L2610–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2610-L2650) `get_delivered_packed_items`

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

Without existing standard cost or when supplied rate equals numeric effective rate skip coverage. Otherwise compare all row warehouses for that item to Bins with nonzero actual stock joined to this company's warehouses, including negative stock.

**Conditions**

- Without existing standard cost or when supplied rate equals numeric effective rate skip coverage.
- Otherwise compare all row warehouses for that item to Bins with nonzero actual stock joined to this company's warehouses, including negative stock.

**Refused when**

- Missing stocked warehouses are listed with a choice to add them or use standard cost maintenance.

**Edge cases**

- Without existing standard cost or when supplied rate equals numeric effective rate skip coverage.
- Otherwise compare all row warehouses for that item to Bins with nonzero actual stock joined to this company's warehouses, including negative stock.

**Evidence** [stock_reconciliation.py L342–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L342-L362) `StockReconciliation.validate_rate_change_covers_stocked_warehouses`; [stock_reconciliation.py L1625–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1625-L1637) `get_stocked_warehouses`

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

Outside specific selection skip legacy rows unless saving. Create an outward bundle with voucher context or reload current one and empty entries. For serialized stock query as of posting timestamp with warehouse ignored by flag and reservations included, emitting negative one per serial with returned warehouse and batch. For batch-only stock request posting balances ignoring reservations and this voucher, emitting negated quantities.

**Conditions**

- Outside specific selection skip legacy rows unless saving.
- For serialized stock query as of posting timestamp with warehouse ignored by flag and reservations included, emitting negative one per serial with returned warehouse and batch.
- For batch-only stock request posting balances ignoring reservations and this voucher, emitting negated quantities.

**Steps**

1. Create an outward bundle with voucher context or reload current one and empty entries.
2. For serialized stock query as of posting timestamp with warehouse ignored by flag and reservations included, emitting negative one per serial with returned warehouse and batch.
3. For batch-only stock request posting balances ignoring reservations and this voucher, emitting negated quantities.

**Edge cases**

- Outside specific selection skip legacy rows unless saving.

**Evidence** [stock_reconciliation.py L447–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L447-L517) `StockReconciliation.set_current_serial_and_batch_bundle`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_batch_wise_reconciliation_counts_reserved_batch_qty`, `TestStockReconciliation.test_reconcile_all_serial_nos_of_an_item_allowing_negative_stock_with_reserved_stock`

---

<a id="e-stk-plan-168"></a>

### E-STK-PLAN-168 · Persist snapshot

`state` · trigger `called-by:StockReconciliation.set_current_serial_and_batch_bundle` · applies to Stock Reconciliation · confidence high

Without entries return for single-detail processing or continue for bulk. Save populated bundle and set link and absolute quantity and average. In save mode persist these fields and creation one second before the new bundle's creation and backdate current bundle likewise with voucher and detail links.

**Conditions**

- Without entries return for single-detail processing or continue for bulk.
- In save mode persist these fields and creation one second before the new bundle's creation and backdate current bundle likewise with voucher and detail links.

**Steps**

1. Save populated bundle and set link and absolute quantity and average.
2. In save mode persist these fields and creation one second before the new bundle's creation and backdate current bundle likewise with voucher and detail links.

**Edge cases**

- Without entries return for single-detail processing or continue for bulk.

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

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

On submit and cancel take ordinary rows with unequal new and current quantities. For report resets sum numeric differences per item and warehouse and retain absolute changes greater than one billionth. Pass separate item and warehouse lists to reservation lookup. Any returned mapping blocks the action.

**Conditions**

- On submit and cancel take ordinary rows with unequal new and current quantities.
- For report resets sum numeric differences per item and warehouse and retain absolute changes greater than one billionth.

**Steps**

1. For report resets sum numeric differences per item and warehouse and retain absolute changes greater than one billionth.
2. Pass separate item and warehouse lists to reservation lookup.
3. Any returned mapping blocks the action.

**Refused when**

- Identify reserved units by item and warehouse individually or as a list and require release before the action.

**Evidence** [stock_reconciliation.py L115–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L115-L116) `StockReconciliation.validate`; [stock_reconciliation.py L134–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L134-L135) `StockReconciliation.validate_adjustment_entry`; [stock_reconciliation.py L244–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L251) `StockReconciliation.on_cancel`; [stock_reconciliation.py L1003–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1003-L1041) `StockReconciliation.validate_reserved_stock`; [stock_reconciliation.py L1043–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1043-L1053) `StockReconciliation.get_item_warehouses_changing_qty`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-183"></a>

### E-STK-PLAN-183 · Reconciliation capacity input

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For the putaway test supply each item and warehouse with signed stock increase. Numeric missing quantities become zero and decreases offset other additions.

**Conditions**

- For the putaway test supply each item and warehouse with signed stock increase.

**Formula**

Movement equals qty less `current_qty`.

**Evidence** [stock_reconciliation.py L1055–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1055-L1057) `StockReconciliation.get_stock_movements`; [stock_reconciliation.py L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L108-L108) `StockReconciliation.validate`

**Tests cited** `TestPutawayRule.test_reconciliation_counts_only_the_stock_it_adds`

---

<a id="e-stk-plan-184"></a>

### E-STK-PLAN-184 · Ledger dispatch

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

For adjustment purpose use reset cancellation on cancelled status or reset posting otherwise. For ordinary cancellation use reversal. If quantity, rate and current quantity are all falsy, attempt only the value adjustment in [E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187) and continue to the next row. Route serial or batch items to paired entries.

**Conditions**

- For adjustment purpose use reset cancellation on cancelled status or reset posting otherwise.
- For ordinary cancellation use reversal.
- If quantity, rate and current quantity are all falsy, attempt only the value adjustment in [E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187) and continue to the next row.

**Steps**

1. For ordinary cancellation use reversal.
2. If quantity, rate and current quantity are all falsy, attempt only the value adjustment in [E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187) and continue to the next row.
3. Route serial or batch items to paired entries.

**Refused when**

- A new bundle on an untracked item fails with row identification.

**Edge cases**

- If quantity, rate and current quantity are all falsy, attempt only the value adjustment in [E-STK-PLAN-187](/kb/rules/e-stk-plan-2/#e-stk-plan-187) and continue to the next row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Select reset, tracked, value-only or ordinary movement by row. | Use E-STK-PLAN-216 for report resets and E-STK-PLAN-190 otherwise. |

**Evidence** [stock_reconciliation.py L1059–1093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1059-L1093) `StockReconciliation.update_stock_ledger`

**Tests cited** `TestStockReconciliation.test_stock_reco_for_serialized_item`, `TestStockReconciliation.test_stock_reco_for_batch_item`, `TestStockReconciliation.test_adjustment_entry_writes_off_stranded_stock_value`

---

<a id="e-stk-plan-185"></a>

### E-STK-PLAN-185 · Ordinary balance replacement

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

For untracked items fetch the last ledger entry through posting time. Fill only blank quantity and rate from its balance and valuation. Skip equal quantity with equal rate or zero stock and skip absent history with no quantity. Otherwise append the replacement balance.

**Conditions**

- For untracked items fetch the last ledger entry through posting time.
- Fill only blank quantity and rate from its balance and valuation.
- Skip equal quantity with equal rate or zero stock and skip absent history with no quantity.
- Otherwise append the replacement balance.

**Steps**

1. Fill only blank quantity and rate from its balance and valuation.
2. Skip equal quantity with equal rate or zero stock and skip absent history with no quantity.
3. Otherwise append the replacement balance.

**Refused when**

- Nonzero quantity with falsy valuation requires a rate unless `allow_zero_valuation_rate` is set.

**Edge cases**

- Skip equal quantity with equal rate or zero stock and skip absent history with no quantity.
- Otherwise append the replacement balance.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Replace balance at entered valuation in stock units. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1095–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1095-L1123) `StockReconciliation.update_stock_ledger`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `<module>`

**Tests cited** `TestStockReconciliation.test_reco_for_fifo`, `TestStockReconciliation.test_reco_for_moving_average`, `TestStockReconciliation.test_set_existing_stock_valuation_to_zero`

---

<a id="e-stk-plan-186"></a>

### E-STK-PLAN-186 · Commit stock batch

`posting` · trigger `called-by:StockReconciliation.on_submit` · applies to Stock Reconciliation · confidence high

For nonempty output honor a truthy negative stock override or use integer Stock Settings `allow_negative_stock`. Post entries then update batch quantities and check reserved batches. Empty output outside submission is ignored.

**Conditions**

- For nonempty output honor a truthy negative stock override or use integer Stock Settings `allow_negative_stock`.

**Steps**

1. Post entries then update batch quantities and check reserved batches.
2. Empty output outside submission is ignored.

**Settings**

- Stock Settings `allow_negative_stock` supplies the fallback permission.

**Refused when**

- Submitted documents producing no entries require corrected quantities or values.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Use the prepared stock movements. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1125–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1125-L1137) `StockReconciliation.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `<module>`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_future_negative_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-187"></a>

### E-STK-PLAN-187 · Stranded value removal

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

At posting date and time require zero previous item-warehouse stock across all batches. Sum uncancelled prior stock value changes excluding this voucher. Skip when zero at header difference precision. Otherwise append an adjustment-marked stock entry with the negative unrounded difference and previous numeric valuation rate.

**Conditions**

- At posting date and time require zero previous item-warehouse stock across all batches.
- Skip when zero at header difference precision.
- Otherwise append an adjustment-marked stock entry with the negative unrounded difference and previous numeric valuation rate.

**Steps**

1. Sum uncancelled prior stock value changes excluding this voucher.
2. Skip when zero at header difference precision.
3. Otherwise append an adjustment-marked stock entry with the negative unrounded difference and previous numeric valuation rate.

**Edge cases**

- Skip when zero at header difference precision.
- Otherwise append an adjustment-marked stock entry with the negative unrounded difference and previous numeric valuation rate.

**Formula**

Value change equals negated residual warehouse value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Remove stranded value without moving quantity. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1139–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1139-L1149) `StockReconciliation.get_balance_before_reconciliation`; [stock_reconciliation.py L1151–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1151-L1170) `StockReconciliation.get_stranded_stock_value`; [stock_reconciliation.py L1172–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1172-L1191) `StockReconciliation.make_adjustment_entry`; [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `<module>`

**Tests cited** `TestStockReconciliation.test_zeroing_a_batch_does_not_make_an_adjustment_entry`, `TestStockReconciliation.test_no_adjustment_entry_while_other_batches_hold_stock`, `TestStockReconciliation.test_adjustment_entry_writes_off_stranded_stock_value`, `TestStockReconciliation.test_adjustment_entry_clears_value_stranded_at_zero_qty`, `TestStockReconciliation.test_adjustment_entry_does_not_zero_out_backdated_stock`, `TestStockReconciliation.test_adjustment_entry_does_not_zero_out_backdated_stock_moving_average`

---

<a id="e-stk-plan-188"></a>

### E-STK-PLAN-188 · Tracked stock legs

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

With current bundle first append negative current quantity at current valuation linked to that bundle. Independently append entered quantity with incoming valuation and new bundle when quantity differs from zero. Zeroing produces no new inward leg.

**Conditions**

- Independently append entered quantity with incoming valuation and new bundle when quantity differs from zero.

**Steps**

1. Independently append entered quantity with incoming valuation and new bundle when quantity differs from zero.
2. Zeroing produces no new inward leg.

**Formula**

Net movement equals new quantity less removed current quantity.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Remove current stock then count in entered stock. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1193–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1193-L1216) `StockReconciliation.get_sle_for_serialized_items`

**Tests cited** `TestStockReconciliation.test_stock_reco_for_serialized_item`, `TestStockReconciliation.test_stock_reco_for_batch_item`, `TestStockReconciliation.test_stock_reco_for_serial_and_batch_item`, `TestStockReconciliation.test_make_stock_zero_for_serial_batch_item`

---

<a id="e-stk-plan-189"></a>

### E-STK-PLAN-189 · Ledger base fields

`posting` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

Set company, item, warehouse, posting date and time, voucher and detail, Item stock unit, cancellation flag, numeric valuation and zero initial movement. Without explicit batch set resulting quantity rounded at row precision. For submitted dimensioned rows missing either batch or new bundle use row quantity as movement, zero resulting balance field and set incoming rate. Apply inventory dimensions.

**Conditions**

- Without explicit batch set resulting quantity rounded at row precision.
- For submitted dimensioned rows missing either batch or new bundle use row quantity as movement, zero resulting balance field and set incoming rate.

**Steps**

1. Without explicit batch set resulting quantity rounded at row precision.
2. For submitted dimensioned rows missing either batch or new bundle use row quantity as movement, zero resulting balance field and set incoming rate.
3. Apply inventory dimensions.

**Edge cases**

- Without explicit batch set resulting quantity rounded at row precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Use stock units and numeric valuation rate. | Apply the cancellation legs in E-STK-PLAN-190. |

**Evidence** [stock_reconciliation.py L1218–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1218-L1249) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1276–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1276-L1283) `StockReconciliation.get_sle_for_items`

**Tests cited** `TestStockReconciliation.test_stock_reco_with_opening_stock_with_diff_inventory`, `TestStockReconciliation.test_opening_stock_is_checked_per_inventory_dimension`

---

<a id="e-stk-plan-190"></a>

### E-STK-PLAN-190 · Reverse stock legs

`posting` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

Build one cancellation entry per row and another without current mode when both bundles exist. Negate row value difference throughout. Value-only rows mirror current quantity on both balances with no movement and restore current amount and rate. Otherwise current mode with truthy current stock supplies negative current movement, current balance, entered previous balance, current rate, current bundle and product value. Other legs supply entered quantity, zero balance, new bundle and entered rate. Reverse list order and use override or configured negative stock permission. The ledger marks originals cancelled and negates supplied movements, looking up missing directional rates and zeroing the opposite rate on lookup.

**Conditions**

- Build one cancellation entry per row and another without current mode when both bundles exist.
- Value-only rows mirror current quantity on both balances with no movement and restore current amount and rate.
- Otherwise current mode with truthy current stock supplies negative current movement, current balance, entered previous balance, current rate, current bundle and product value.
- The ledger marks originals cancelled and negates supplied movements, looking up missing directional rates and zeroing the opposite rate on lookup.

**Steps**

1. Negate row value difference throughout.
2. Value-only rows mirror current quantity on both balances with no movement and restore current amount and rate.
3. Otherwise current mode with truthy current stock supplies negative current movement, current balance, entered previous balance, current rate, current bundle and product value.
4. Other legs supply entered quantity, zero balance, new bundle and entered rate.
5. Reverse list order and use override or configured negative stock permission.
6. The ledger marks originals cancelled and negates supplied movements, looking up missing directional rates and zeroing the opposite rate on lookup.

**Settings**

- Stock Settings `allow_negative_stock` is fallback.

**Edge cases**

- Otherwise current mode with truthy current stock supplies negative current movement, current balance, entered previous balance, current rate, current bundle and product value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Item stock at the receiving warehouse for increases | Item stock at the issuing warehouse for decreases | Reverse the supplied cancellation quantities and row value change. | The ledger negates supplied quantities after reversing the entry sequence. |

**Evidence** [stock_reconciliation.py L1251–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1251-L1274) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1285–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1285-L1302) `StockReconciliation.make_sle_on_cancel`; [stock_ledger.py L275–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L318) `<module>`

**Tests cited** `TestStockReconciliation.test_backdated_stock_reco_cancellation_future_negative_stock`, `TestStockReconciliation.test_serial_no_cancellation`, `TestStockReconciliation.test_cancelling_adjustment_entry_shifts_no_qty`, `TestStockReconciliation.test_cancelling_a_specific_serial_no_selection_reverses_its_movement`

---

<a id="e-stk-plan-191"></a>

### E-STK-PLAN-191 · Dormant serial consolidation

`calculation` · trigger `called-by:StockReconciliation.make_sle_on_cancel` · applies to Stock Reconciliation · confidence high

The cancellation flag for merging stays false. If invoked separately pass through entries without serials or with negative movement. Group others by item and warehouse after passthrough rows, adding movement and resulting quantities, joining serial text with newlines and recomputing valuation and incoming rates on repeats.

**Conditions**

- The cancellation flag for merging stays false.
- If invoked separately pass through entries without serials or with negative movement.
- Group others by item and warehouse after passthrough rows, adding movement and resulting quantities, joining serial text with newlines and recomputing valuation and incoming rates on repeats.

**Steps**

1. If invoked separately pass through entries without serials or with negative movement.
2. Group others by item and warehouse after passthrough rows, adding movement and resulting quantities, joining serial text with newlines and recomputing valuation and incoming rates on repeats.

**Edge cases**

- If invoked separately pass through entries without serials or with negative movement.

**Porting notes**

- A zero aggregate on repeated rows can cause division by zero.

**Formula**

Weighted rate equals sum of movement times valuation divided by aggregate movement.

**Evidence** [stock_reconciliation.py L1288–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1288-L1296) `StockReconciliation.make_sle_on_cancel`; [stock_reconciliation.py L1304–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1304-L1330) `StockReconciliation.merge_similar_item_serial_nos`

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

### E-STK-PLAN-193 · Perpetual difference account

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Skip without perpetual inventory. Require a nonstock expense account. For Opening Stock or when no uncancelled ledger entry exists for company also exclude profit and loss accounts.

**Conditions**

- Skip without perpetual inventory.
- Require a nonstock expense account.
- For Opening Stock or when no uncancelled ledger entry exists for company also exclude profit and loss accounts.

**Steps**

1. Require a nonstock expense account.
2. For Opening Stock or when no uncancelled ledger entry exists for company also exclude profit and loss accounts.

**Refused when**

- A missing difference account must be supplied.
- Stock accounts cannot serve as counterpart.
- Opening requires a balance sheet counterpart.

**Edge cases**

- Skip without perpetual inventory.

**Evidence** [stock_reconciliation.py L1338–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1338-L1359) `StockReconciliation.validate_expense_account`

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

### E-STK-PLAN-196 · Row deltas

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Round numeric new and current quantity-rate products independently at amount and current amount precisions. Subtract current from new quantity and round at quantity precision. Subtract rounded amounts and round at amount difference precision.

**Steps**

1. Subtract current from new quantity and round at quantity precision.
2. Subtract rounded amounts and round at amount difference precision.

**Formula**

`quantity_difference` equals rounded quantity change and `amount_difference` equals rounded change in rounded values.

**Evidence** [stock_reconciliation.py L1427–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1427-L1435) `StockReconciliation.set_total_qty_and_amount`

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

### E-STK-PLAN-198 · Reconstruct ordinary prior value

`calculation` · trigger `called-by:StockReconciliation.recalculate_difference_amount_from_ledger` · applies to Stock Reconciliation · confidence high

Take absolute rounded current bundle total, else zero for a new specific bundle or prior ledger balance rounded at current quantity precision. Without own ledger entry retain rounded stored current quantity. Persist without timestamp change the rounded new product, current amount from new amount less ledger difference, current quantity and rate and both differences. Use each field's precision except quantity difference uses quantity precision.

**Conditions**

- Take absolute rounded current bundle total, else zero for a new specific bundle or prior ledger balance rounded at current quantity precision.
- Without own ledger entry retain rounded stored current quantity.
- Persist without timestamp change the rounded new product, current amount from new amount less ledger difference, current quantity and rate and both differences.
- Use each field's precision except quantity difference uses quantity precision.

**Steps**

1. Without own ledger entry retain rounded stored current quantity.
2. Persist without timestamp change the rounded new product, current amount from new amount less ledger difference, current quantity and rate and both differences.
3. Use each field's precision except quantity difference uses quantity precision.

**Edge cases**

- Without own ledger entry retain rounded stored current quantity.

**Formula**

Current rate equals rounded current amount divided by current quantity then rounded at current valuation precision, or zero when quantity is zero.

**Evidence** [stock_reconciliation.py L1471–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1471-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1535–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1535-L1557) `StockReconciliation.get_current_qty_from_ledger`

**Tests cited** `TestStockReconciliation.test_update_stock_reconciliation_while_reposting`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_non_serialized`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_batched`, `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_serialized`

---

<a id="e-stk-plan-199"></a>

### E-STK-PLAN-199 · Reconstruct write-off

`calculation` · trigger `called-by:StockReconciliation.recalculate_difference_amount_from_ledger` · applies to Stock Reconciliation · confidence high

Cache detail names of this voucher's uncancelled adjustment ledger rows once. For matching rows read preceding balance, rate and stock value independently at corresponding current field precisions or zero. Write current figures and same amount on both sides with zero quantity change and supplied ledger value change, preserving modified time.

**Conditions**

- For matching rows read preceding balance, rate and stock value independently at corresponding current field precisions or zero.
- Write current figures and same amount on both sides with zero quantity change and supplied ledger value change, preserving modified time.

**Steps**

1. For matching rows read preceding balance, rate and stock value independently at corresponding current field precisions or zero.
2. Write current figures and same amount on both sides with zero quantity change and supplied ledger value change, preserving modified time.

**Formula**

Both amounts equal prior stock value rounded at current amount precision.

**Evidence** [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`

**Tests cited** `TestStockReconciliation.test_adjustment_row_amount_is_not_distorted_by_rate_rounding`, `TestStockReconciliation.test_cancelling_adjustment_entry_shifts_no_qty`

---

<a id="e-stk-plan-200"></a>

### E-STK-PLAN-200 · Find predecessor

`integration` · trigger `called-by:StockReconciliation.get_current_qty_from_ledger` · applies to Stock Reconciliation · confidence high

Read an uncancelled own detail ledger timestamp and creation or return null without one. Fetch latest uncancelled item and warehouse row strictly earlier by timestamp then creation, descending on both limited to one. Return empty mapping if no predecessor exists.

**Conditions**

- Read an uncancelled own detail ledger timestamp and creation or return null without one.
- Fetch latest uncancelled item and warehouse row strictly earlier by timestamp then creation, descending on both limited to one.
- Return empty mapping if no predecessor exists.

**Steps**

1. Fetch latest uncancelled item and warehouse row strictly earlier by timestamp then creation, descending on both limited to one.
2. Return empty mapping if no predecessor exists.

**Evidence** [stock_reconciliation.py L1559–1596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1559-L1596) `StockReconciliation.get_previous_ledger_entry`

**Tests cited** `TestStockReconciliation.test_repost_refreshes_only_the_reposted_row`

---

<a id="e-stk-plan-201"></a>

### E-STK-PLAN-201 · Queue large submissions

`automation` · trigger `submit` · applies to Stock Reconciliation · confidence high

Above 100 rows require submit permission, set draft and save the current version before queuing submit with timeout 4600. Notify that processing errors should comment and restore draft. At or below threshold submit synchronously.

**Conditions**

- Above 100 rows require submit permission, set draft and save the current version before queuing submit with timeout 4600.

**Steps**

1. Notify that processing errors should comment and restore draft.
2. At or below threshold submit synchronously.

**Refused when**

- Missing submit permission blocks queuing.

**Evidence** [stock_reconciliation.py L1598–1611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1598-L1611) `StockReconciliation.submit`

**Tests cited** `TestStockReconciliation.test_queued_submit_saves_the_current_version`

---

<a id="e-stk-plan-202"></a>

### E-STK-PLAN-202 · Queue large cancellations

`automation` · trigger `cancel` · applies to Stock Reconciliation · confidence high

Above 100 rows announce queued cancellation with expected error comment and submitted fallback and queue with timeout 2000. Otherwise cancel synchronously.

**Conditions**

- Otherwise cancel synchronously.

**Edge cases**

- Otherwise cancel synchronously.

**Evidence** [stock_reconciliation.py L1613–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1613-L1622) `StockReconciliation.cancel`

---

<a id="e-stk-plan-203"></a>

### E-STK-PLAN-203 · Count sheet access

`permission` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_items` · applies to Stock Reconciliation · confidence high

Require reconciliation write, Item read and named warehouse read. For a group also check every descendant before lookup. Coerce `ignore_empty_stock` to integer and resolve explicit item and warehouse or enumerate stock items when item omitted.

**Conditions**

- Require reconciliation write, Item read and named warehouse read.
- For a group also check every descendant before lookup.
- Coerce `ignore_empty_stock` to integer and resolve explicit item and warehouse or enumerate stock items when item omitted.

**Steps**

1. For a group also check every descendant before lookup.
2. Coerce `ignore_empty_stock` to integer and resolve explicit item and warehouse or enumerate stock items when item omitted.

**Refused when**

- Missing write or item access denies enumeration.
- Unreadable requested warehouse or any group descendant blocks lookup.

**Evidence** [stock_reconciliation.py L1645–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1645-L1669) `get_items`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-204"></a>

### E-STK-PLAN-204 · Populate count rows

`defaulting` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_items` · applies to Stock Reconciliation · confidence high

Prefer matching batch report rows. Otherwise fetch timed quantity and valuation with serials for serialized items. Skip falsy stock when requested, otherwise reset fallback valuation to zero on empty batch-tracked stock. Return item code, name, warehouse, unit and batch with identical current and proposed quantity, rate and serial fields.

**Conditions**

- Otherwise fetch timed quantity and valuation with serials for serialized items.
- Skip falsy stock when requested, otherwise reset fallback valuation to zero on empty batch-tracked stock.

**Steps**

1. Otherwise fetch timed quantity and valuation with serials for serialized items.
2. Skip falsy stock when requested, otherwise reset fallback valuation to zero on empty batch-tracked stock.
3. Return item code, name, warehouse, unit and batch with identical current and proposed quantity, rate and serial fields.

**Edge cases**

- Otherwise fetch timed quantity and valuation with serials for serialized items.
- Skip falsy stock when requested, otherwise reset fallback valuation to zero on empty batch-tracked stock.

**Evidence** [stock_reconciliation.py L1671–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1671-L1704) `get_items`; [stock_reconciliation.py L1803–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1803-L1816) `get_item_data`

**Tests cited** `TestStockReconciliation.test_get_items`, `TestStockReconciliation.test_get_items_reads_batch_balance_at_the_posting_time`, `TestStockReconciliation.test_save_get_items_rows_with_use_serial_batch_fields_disabled`

---

<a id="e-stk-plan-205"></a>

### E-STK-PLAN-205 · Single item scope

`integration` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

Read cached stock unit and tracking flags. Pair with requested nongroup warehouse or every descendant of a group ordered by left tree boundary, bypassing permissions at this inner step.

**Conditions**

- Expand only group warehouses and retain the given warehouse for a leaf.

**Evidence** [stock_reconciliation.py L1707–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1707-L1741) `get_item_and_warehouses`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-206"></a>

### E-STK-PLAN-206 · Warehouse item enumeration

`integration` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

Start with Bin items in leaf warehouses within inclusive nested-set boundaries. Append company Item Default warehouse matches grouped by item under the same leaf restriction. Both require enabled stock items without variants. Deduplicate item and warehouse pairs keeping first, without explicit ordering.

**Conditions**

- Both require enabled stock items without variants.
- Deduplicate item and warehouse pairs keeping first, without explicit ordering.

**Steps**

1. Append company Item Default warehouse matches grouped by item under the same leaf restriction.
2. Both require enabled stock items without variants.
3. Deduplicate item and warehouse pairs keeping first, without explicit ordering.

**Evidence** [stock_reconciliation.py L1744–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1744-L1800) `get_items_for_stock_reco`

**Tests cited** `TestStockReconciliation.test_get_items`

---

<a id="e-stk-plan-207"></a>

### E-STK-PLAN-207 · Batch count source

`report` · trigger `called-by:get_items` · applies to Stock Reconciliation · confidence high

Run Batch Wise Balance History for warehouse and company on posting date as both endpoints. Add combined cutoff if time provided and optional item filter. Index report rows by item and warehouse preserving quantity, valuation, name, batch and unit from positional columns.

**Conditions**

- Run Batch Wise Balance History for warehouse and company on posting date as both endpoints.
- Add combined cutoff if time provided and optional item filter.

**Steps**

1. Add combined cutoff if time provided and optional item filter.
2. Index report rows by item and warehouse preserving quantity, valuation, name, batch and unit from positional columns.

**Porting notes**

- Report column positions form a dependency.

**Evidence** [stock_reconciliation.py L1819–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1819-L1850) `get_itemwise_batch`

**Tests cited** `TestStockReconciliation.test_get_items_reads_batch_balance_at_the_posting_time`, `TestStockReconciliation.test_fifo_batch_keeps_its_own_rate_without_batchwise_setting`

---

<a id="e-stk-plan-208"></a>

### E-STK-PLAN-208 · Balance endpoint

`permission` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_stock_balance_for` · applies to Stock Reconciliation · confidence high

Require reconciliation write then pass item, warehouse, posting date and time, optional batch, dimensions, row and company to internal lookup. Include valuation by default.

**Conditions**

- Require reconciliation write then pass item, warehouse, posting date and time, optional batch, dimensions, row and company to internal lookup.

**Refused when**

- Missing write access denies lookup.

**Evidence** [stock_reconciliation.py L1872–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1872-L1895) `get_stock_balance_for`

**Tests cited** `TestStockReconciliation.test_stock_balance_lookup_needs_reconciliation_write`, `TestStockReconciliation.test_stock_balance_lookup_without_valuation_rate`

---

<a id="e-stk-plan-209"></a>

### E-STK-PLAN-209 · Missing tracking context

`defaulting` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

Decode serialized row data and read cached tracking flags. For batch items without batch return zero quantity and rate, null serials and legacy preference from row if provided else Stock Settings.

**Conditions**

- For batch items without batch return zero quantity and rate, null serials and legacy preference from row if provided else Stock Settings.

**Settings**

- Stock Settings `use_serial_batch_fields` supplies default.

**Refused when**

- Unknown item codes fail with a missing item notice.

**Evidence** [stock_reconciliation.py L1898–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1898-L1935) `_get_stock_balance_for`

**Tests cited** `TestStockReconciliation.test_zero_qty_batch_row_requires_bundle_when_warehouse_has_stock`

---

<a id="e-stk-plan-210"></a>

### E-STK-PLAN-210 · Dated stock detail

`calculation` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

Request balance and rate through posting time with supplied dimensions and serials for serial-only stock. For batch items replace quantity with dated stock-level batch balance including negatives, skipping future checks and defaulting zero. For dual tracking query available serials ignoring reservation deductions and join only selected batch serials by newlines.

**Conditions**

- Request balance and rate through posting time with supplied dimensions and serials for serial-only stock.
- For batch items replace quantity with dated stock-level batch balance including negatives, skipping future checks and defaulting zero.
- For dual tracking query available serials ignoring reservation deductions and join only selected batch serials by newlines.

**Steps**

1. For batch items replace quantity with dated stock-level batch balance including negatives, skipping future checks and defaulting zero.
2. For dual tracking query available serials ignoring reservation deductions and join only selected batch serials by newlines.

**Refused when**

- The shared lookup requires Item read.
- Unknown inventory dimension names are rejected.

**Formula**

Quantity equals batch balance when batched, otherwise previous ledger balance or zero.

**Evidence** [stock_reconciliation.py L1937–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1937-L1979) `_get_stock_balance_for`; [utils.py L136–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L209) `<module>`

**Tests cited** `TestStockReconciliation.test_serial_batch_fields_reconciliation_counts_reserved_serial_nos`, `TestStockReconciliation.test_batch_wise_reconciliation_counts_reserved_batch_qty`, `TestStockReconciliation.test_stock_reco_for_negative_batch`, `TestStockReconciliation.test_serial_nos_scoped_to_selected_batch`

---

<a id="e-stk-plan-211"></a>

### E-STK-PLAN-211 · Rate precedence

`defaulting` · trigger `called-by:get_stock_balance_for` · applies to Stock Reconciliation · confidence high

For legacy rows with batch and truthy balance or current stock, look up incoming valuation using negated balance or fallback current stock, row warehouse and batch, company, posting timestamp and row creation or now. If rate remains falsy and company uses standard valuation for item, use non-null effective standard rate. Return zero when valuation flag coerces false, preserving serials and row or configured tracking preference.

**Conditions**

- For legacy rows with batch and truthy balance or current stock, look up incoming valuation using negated balance or fallback current stock, row warehouse and batch, company, posting timestamp and row creation or now.
- If rate remains falsy and company uses standard valuation for item, use non-null effective standard rate.
- Return zero when valuation flag coerces false, preserving serials and row or configured tracking preference.

**Steps**

1. If rate remains falsy and company uses standard valuation for item, use non-null effective standard rate.
2. Return zero when valuation flag coerces false, preserving serials and row or configured tracking preference.

**Edge cases**

- If rate remains falsy and company uses standard valuation for item, use non-null effective standard rate.

**Evidence** [stock_reconciliation.py L1981–2014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1981-L2014) `_get_stock_balance_for`

**Tests cited** `TestStockReconciliation.test_stock_reco_batch_item_current_valuation`, `TestStockReconciliation.test_stock_balance_lookup_without_valuation_rate`, `TestStockReconciliation.test_fifo_batch_keeps_its_own_rate_without_batchwise_setting`

---

<a id="e-stk-plan-212"></a>

### E-STK-PLAN-212 · Difference account lookup

`permission` · trigger `api:erpnext.stock.doctype.stock_reconciliation.stock_reconciliation.get_difference_account` · applies to Stock Reconciliation · confidence high

Require reconciliation read, company select and membership in any nonempty company permissions applicable to reconciliation. Use company stock adjustment default for ordinary reconciliation and report reset. Otherwise fetch a nongroup Temporary account for the company without explicit order.

**Conditions**

- Require reconciliation read, company select and membership in any nonempty company permissions applicable to reconciliation.
- Use company stock adjustment default for ordinary reconciliation and report reset.
- Otherwise fetch a nongroup Temporary account for the company without explicit order.

**Steps**

1. Use company stock adjustment default for ordinary reconciliation and report reset.
2. Otherwise fetch a nongroup Temporary account for the company without explicit order.

**Refused when**

- Missing reconciliation read denies access.
- Missing company selection access denies access.
- Company outside applicable user restrictions is denied.

**Edge cases**

- Otherwise fetch a nongroup Temporary account for the company without explicit order.

**Evidence** [stock_reconciliation.py L2017–2020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2017-L2020) `_reconciliation_allowed_docs`; [stock_reconciliation.py L2023–2026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2023-L2026) `_require_reconciliation_permission`; [stock_reconciliation.py L2030–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2030-L2042) `get_difference_account`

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

### E-STK-PLAN-218 · Reserved batch floor

`validation` · trigger `called-by:StockReconciliation.update_stock_ledger` · applies to Stock Reconciliation · confidence high

After stock posting with reservation enabled and outward batches, aggregate quantity less delivered by batch and warehouse excluding own vouchers. From later of now and posting timestamp compare lowest subsequent stock with positive outstanding reservations at Serial and Batch Entry quantity precision.

**Conditions**

- After stock posting with reservation enabled and outward batches, aggregate quantity less delivered by batch and warehouse excluding own vouchers.

**Settings**

- Stock Settings `enable_stock_reservation` activates the check.

**Refused when**

- A shortfall identifies batch, warehouse and distinct affected positive reservation vouchers and blocks posting.

**Evidence** [stock_reconciliation.py L1125–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1125-L1131) `StockReconciliation.update_stock_ledger`; [stock_controller.py L1838–1912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1912) `<module>`

**Tests cited** `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`, `TestStockReservationEntry.test_backdated_issue_from_a_reserved_batch_checks_current_batch_qty`, `TestStockReservationEntry.test_future_receipt_does_not_cover_a_reserved_batch_today`, `TestStockReservationEntry.test_backdated_issue_cannot_underfund_a_reserved_batch_after_a_future_issue`, `TestStockReservationEntry.test_later_receipt_does_not_cover_a_future_issue_from_a_reserved_batch`, `TestStockReservationEntry.test_future_issue_ignores_a_reserved_batch_shortfall_before_it`

---

<a id="e-stk-plan-219"></a>

### E-STK-PLAN-219 · New entry requirements

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

Before insert zero delivered, consumed and transferred quantities. Validation rejects amendments first then requires truthy item, warehouse, voucher type, number and detail, available and voucher quantities, stock unit, reserved quantity and company in that order. Zero counts as missing.

**Conditions**

- Before insert zero delivered, consumed and transferred quantities.
- Validation rejects amendments first then requires truthy item, warehouse, voucher type, number and detail, available and voucher quantities, stock unit, reserved quantity and company in that order.

**Steps**

1. Validation rejects amendments first then requires truthy item, warehouse, voucher type, number and detail, available and voucher quantities, stock unit, reserved quantity and company in that order.
2. Zero counts as missing.

**Refused when**

- An amendment requires a new reservation instead.
- The first falsy required field is named.

**Edge cases**

- Zero counts as missing.

**Evidence** [stock_reservation_entry.py L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L81-L90) `StockReservationEntry.validate`; [stock_reservation_entry.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L92-L93) `StockReservationEntry.before_insert`; [stock_reservation_entry.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L341-L348) `StockReservationEntry.validate_amended_doc`; [stock_reservation_entry.py L350–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L350-L368) `StockReservationEntry.validate_mandatory`

**Tests cited** `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-220"></a>

### E-STK-PLAN-220 · Voucher binding

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

Sales Order reservations alone require the global enable switch here. Every referenced voucher must be submitted. Sales details must match name, parent order and item on either Sales Order Item or Packed Item.

**Conditions**

- Sales Order reservations alone require the global enable switch here.
- Sales details must match name, parent order and item on either Sales Order Item or Packed Item.

**Steps**

1. Every referenced voucher must be submitted.
2. Sales details must match name, parent order and item on either Sales Order Item or Packed Item.

**Settings**

- Stock Settings `enable_stock_reservation` gates sales entries.

**Refused when**

- Disabled sales reservation prompts enabling it.
- A missing or unsubmitted voucher must be submitted.
- Unmatched sales detail reports item outside the order.

**Evidence** [stock_reservation_entry.py L95–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L95-L117) `StockReservationEntry.validate_voucher`; [stock_reservation_entry.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L119-L121) `StockReservationEntry.is_row_of_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-221"></a>

### E-STK-PLAN-221 · Storage and unit validity

`validation` · trigger `validate` · applies to Stock Reservation Entry · confidence high

Require a leaf warehouse, then check disabled state and company. For a stock unit marked `must_be_whole_number` compare integer conversion of reserved quantity to the value rounded at reserved precision. The company comparison permits a blank warehouse company.

**Conditions**

- Require a leaf warehouse, then check disabled state and company.
- For a stock unit marked `must_be_whole_number` compare integer conversion of reserved quantity to the value rounded at reserved precision.

**Refused when**

- Group warehouses cannot hold reservations.
- A disabled warehouse cannot be used for the reservation.
- A populated warehouse company different from the reservation company is reported as a mismatch.
- Unequal converted and rounded quantities require whole units or a changed unit policy.

**Evidence** [stock_reservation_entry.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L87-L90) `StockReservationEntry.validate`; [stock_reservation_entry.py L370–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L370-L375) `StockReservationEntry.validate_group_warehouse`; [stock_reservation_entry.py L377–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L377-L389) `StockReservationEntry.validate_uom_is_integer`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `<module>`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `<module>`

---

<a id="e-stk-plan-222"></a>

### E-STK-PLAN-222 · Reservation mode

`state` · trigger `before_submit` · applies to Stock Reservation Entry · confidence high

Before submitting and after submitted edits persist Qty mode when serial and batch mode lacks both tracking flags. Validate quantity-mode amount except for Subcontracting Inward Order. Only initial submission attempts automatic tracking before detailed validation.

**Conditions**

- Before submitting and after submitted edits persist Qty mode when serial and batch mode lacks both tracking flags.
- Validate quantity-mode amount except for Subcontracting Inward Order.
- Only initial submission attempts automatic tracking before detailed validation.

**Steps**

1. Validate quantity-mode amount except for Subcontracting Inward Order.
2. Only initial submission attempts automatic tracking before detailed validation.

**Edge cases**

- Only initial submission attempts automatic tracking before detailed validation.

**Evidence** [stock_reservation_entry.py L123–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L123-L127) `StockReservationEntry.before_submit`; [stock_reservation_entry.py L129–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L133) `StockReservationEntry.on_submit`; [stock_reservation_entry.py L135–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L135-L144) `StockReservationEntry.on_update_after_submit`; [stock_reservation_entry.py L391–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L391-L397) `StockReservationEntry.set_reservation_based_on`; [stock_reservation_entry.py L399–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L399-L403) `StockReservationEntry.validate_reservation_based_on_qty`

---

<a id="e-stk-plan-223"></a>

### E-STK-PLAN-223 · Counter sequencing

`state` · trigger `on_submit` · applies to Stock Reservation Entry · confidence high

On submission refresh voucher then pick row then status then Bin. Cancellation adds upstream restoration after voucher refresh. On submitted edits check editability and whole units, resolve mode and validate quantity and tracking, refresh voucher, status and Bin then reload without refreshing pick row.

**Conditions**

- On submission refresh voucher then pick row then status then Bin.
- Cancellation adds upstream restoration after voucher refresh.
- On submitted edits check editability and whole units, resolve mode and validate quantity and tracking, refresh voucher, status and Bin then reload without refreshing pick row.

**Steps**

1. Cancellation adds upstream restoration after voucher refresh.
2. On submitted edits check editability and whole units, resolve mode and validate quantity and tracking, refresh voucher, status and Bin then reload without refreshing pick row.

**Evidence** [stock_reservation_entry.py L129–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L133) `StockReservationEntry.on_submit`; [stock_reservation_entry.py L135–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L135-L144) `StockReservationEntry.on_update_after_submit`; [stock_reservation_entry.py L146–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L146-L151) `StockReservationEntry.on_cancel`

**Tests cited** `TestStockReservationEntry.test_update_status`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-224"></a>

### E-STK-PLAN-224 · Receipt dependencies

`validation` · trigger `before_cancel` · applies to Stock Reservation Entry · confidence high

Find submitted Closed reservations originating from Purchase Receipt with the same originating number. If any exist look up work orders whose production plan is among those voucher numbers, without status filter.

**Conditions**

- If any exist look up work orders whose production plan is among those voucher numbers, without status filter.

**Refused when**

- Even if no work order matches, matching closed entries prevent cancellation and prompt work order cancellation or release.

**Edge cases**

- If any exist look up work orders whose production plan is among those voucher numbers, without status filter.

**Evidence** [stock_reservation_entry.py L153–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L153-L155) `StockReservationEntry.before_cancel`; [stock_reservation_entry.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L181-L207) `StockReservationEntry.validate_reserved_entries`

**Tests cited** `TestStockReservationEntryValidation.test_receipt_that_reserved_stock_can_be_cancelled`

---

<a id="e-stk-plan-225"></a>

### E-STK-PLAN-225 · Used production reservations

`validation` · trigger `before_cancel` · applies to Stock Reservation Entry · confidence high

For Work Order or Subcontracting Order with truthy numeric transfers or consumption allow cancellation if order cancelled, work order closed or originating Stock Entry cancelled. Other types or unused entries bypass this test.

**Conditions**

- For Work Order or Subcontracting Order with truthy numeric transfers or consumption allow cancellation if order cancelled, work order closed or originating Stock Entry cancelled.

**Refused when**

- Remaining used reservations require order closure to release unused stock, including closed subcontract orders.

**Evidence** [stock_reservation_entry.py L153–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L153-L155) `StockReservationEntry.before_cancel`; [stock_reservation_entry.py L157–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L157-L179) `StockReservationEntry.validate_order_usage`

---

<a id="e-stk-plan-226"></a>

### E-STK-PLAN-226 · Restore upstream reservations

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

Except for Delivery Note return remaining tracking quantities only when source type and detail exist. For tracked stock release against source reservations limited by each delivered amount, then recount source deliveries including untracked reservations.

**Conditions**

- Except for Delivery Note return remaining tracking quantities only when source type and detail exist.
- For tracked stock release against source reservations limited by each delivered amount, then recount source deliveries including untracked reservations.

**Evidence** [stock_reservation_entry.py L209–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L209-L211) `StockReservationEntry.update_unreserved_qty_in_sre`; [stock_reservation_entry.py L213–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L213-L221) `StockReservationEntry.give_back_to_from_voucher`; [stock_reservation_entry.py L281–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L281-L286) `StockReservationEntry.give_back_serial_batch`

---

<a id="e-stk-plan-227"></a>

### E-STK-PLAN-227 · Source recount

`calculation` · trigger `called-by:StockReservationEntry.give_back_to_from_voucher` · applies to Stock Reservation Entry · confidence high

Lock matching source voucher type, number, detail and item reservations oldest first across warehouses and states. Lock their reservation children and sum quantity less delivered per parent. For parents with children persist reserved less remaining as delivered with recomputed status. Allocate remaining use to other parents and refresh each distinct source warehouse Bin.

**Conditions**

- For parents with children persist reserved less remaining as delivered with recomputed status.

**Steps**

1. Lock their reservation children and sum quantity less delivered per parent.
2. For parents with children persist reserved less remaining as delivered with recomputed status.
3. Allocate remaining use to other parents and refresh each distinct source warehouse Bin.

**Formula**

Tracked delivery equals `reserved_qty` less sum of undelivered child units.

**Evidence** [stock_reservation_entry.py L223–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L223-L237) `StockReservationEntry.update_delivered_qty_in_from_voucher_reservations`; [stock_reservation_entry.py L316–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L316-L339) `StockReservationEntry.get_from_voucher_reservation_entries`; [stock_reservation_entry.py L2337–2352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2337-L2352) `get_serial_batch_open_qty`; [stock_reservation_entry.py L2355–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2355-L2359) `set_delivered_qty`

---

<a id="e-stk-plan-228"></a>

### E-STK-PLAN-228 · Spread residual usage

`calculation` · trigger `called-by:StockReservationEntry.update_delivered_qty_in_from_voucher_reservations` · applies to Stock Reservation Entry · confidence high

Skip empty recipient lists. Across matching item and originating type, number and row sum full reserved quantity on submitted descendants and delivered plus transferred plus consumed on cancelled descendants. Subtract already counted tracked use with zero floor. Persist delivery and status in recipient order, spending at most each reserved quantity.

**Conditions**

- Skip empty recipient lists.
- Across matching item and originating type, number and row sum full reserved quantity on submitted descendants and delivered plus transferred plus consumed on cancelled descendants.

**Steps**

1. Across matching item and originating type, number and row sum full reserved quantity on submitted descendants and delivered plus transferred plus consumed on cancelled descendants.
2. Subtract already counted tracked use with zero floor.
3. Persist delivery and status in recipient order, spending at most each reserved quantity.

**Edge cases**

- Skip empty recipient lists.

**Formula**

Each delivery equals the lesser of row reservation and residual usage.

**Evidence** [stock_reservation_entry.py L239–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L239-L262) `StockReservationEntry.spread_used_qty`

---

<a id="e-stk-plan-229"></a>

### E-STK-PLAN-229 · Reverse prior consumption

`state` · trigger `called-by:WorkOrder.update_qty_in_stock_reservation` · applies to Stock Reservation Entry · confidence high

For tracked serial and batch mode capture delivered serials and summed batch deliveries, rematch remaining movements, persist matched quantity to requested usage field without timestamp change and release removed serials and before-minus-after batch quantities. Always recount source reservations. Serial rows with nonzero delivery contribute serials preferentially. Work Order calls this for cancelled entries on both transfer and consumption recalculation.

**Conditions**

- For tracked serial and batch mode capture delivered serials and summed batch deliveries, rematch remaining movements, persist matched quantity to requested usage field without timestamp change and release removed serials and before-minus-after batch quantities.
- Work Order transfer and consumption updates invoke this release path for a cancelled reservation after recording the new usage.

**Steps**

1. Always recount source reservations.
2. Serial rows with nonzero delivery contribute serials preferentially.

**Evidence** [stock_reservation_entry.py L264–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L264-L279) `StockReservationEntry.release_reversed_usage`; [stock_reservation_entry.py L288–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L288-L297) `StockReservationEntry.get_delivered_serial_batch_entries`; [work_order.py L2514–2526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2514-L2526) `<module>`; [work_order.py L2732–2743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2732-L2743) `<module>`

---

<a id="e-stk-plan-230"></a>

### E-STK-PLAN-230 · Open tracking details

`calculation` · trigger `called-by:StockReservationEntry.update_unreserved_qty_in_sre` · applies to Stock Reservation Entry · confidence high

Collect serials whose quantity is nonzero and delivery zero. Only nonserial rows with batches contribute to the batch map, accumulating repeated batches. For a batch, add child quantity minus delivered quantity, including negative remainders.

**Conditions**

- Only nonserial rows with batches contribute to the batch map, accumulating repeated batches.

**Edge cases**

- Only nonserial rows with batches contribute to the batch map, accumulating repeated batches.

**Formula**

Batch remainder equals summed qty less `delivered_qty`.

**Evidence** [stock_reservation_entry.py L299–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L299-L314) `StockReservationEntry.get_serial_batch_entries`

**Tests cited** `TestStockReservationEntry.test_get_serial_batch_entries_aggregates`

---

<a id="e-stk-plan-231"></a>

### E-STK-PLAN-231 · Automatic assignment

`defaulting` · trigger `before_submit` · applies to Stock Reservation Entry · confidence high

Only on submit without originating type or existing child rows, with tracking and automatic selection enabled, switch to serial and batch mode. Request absolute reserved stock by item and warehouse with supplied order or setting. Fetch outward serials for serialized items and batches for batch items. Prefer one row per serial with unit quantity and associated batch where tracked, otherwise append available batch amounts in the reservation warehouse.

**Conditions**

- The action is submission, there is no origin type and the item has serial or batch tracking.
- Automatic reservation must be enabled and the child table empty.
- Serial results take priority over batch results.

**Steps**

1. Request absolute reserved stock by item and warehouse with supplied order or setting.
2. Fetch outward serials for serialized items and batches for batch items.
3. Prefer one row per serial with unit quantity and associated batch where tracked, otherwise append available batch amounts in the reservation warehouse.

**Settings**

- Stock Settings `auto_reserve_serial_and_batch` enables assignment and `pick_serial_and_batch_based_on` selects order.

**Edge cases**

- Only on submit without originating type or existing child rows, with tracking and automatic selection enabled, switch to serial and batch mode.

**Evidence** [stock_reservation_entry.py L405–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L405-L461) `StockReservationEntry.auto_reserve_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_auto_reserve_serial_and_batch`

---

<a id="e-stk-plan-232"></a>

### E-STK-PLAN-232 · Production tracking exception

`validation` · trigger `called-by:StockReservationEntry.before_submit` · applies to Stock Reservation Entry · confidence high

Work Order and Subcontracting Order with source type bypass detailed checks. For those two voucher types without an origin, check the header ceiling even in quantity mode and return early if there are no children. Other detailed checks require Serial and Batch mode.

**Conditions**

- For those two voucher types without an origin, check the header ceiling even in quantity mode and return early if there are no children.
- Other detailed checks require Serial and Batch mode.

**Steps**

1. For those two voucher types without an origin, check the header ceiling even in quantity mode and return early if there are no children.
2. Other detailed checks require Serial and Batch mode.

**Edge cases**

- For those two voucher types without an origin, check the header ceiling even in quantity mode and return early if there are no children.

**Evidence** [stock_reservation_entry.py L463–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L463-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

---

<a id="e-stk-plan-233"></a>

### E-STK-PLAN-233 · Serial selection

`validation` · trigger `called-by:StockReservationEntry.before_submit` · applies to Stock Reservation Entry · confidence high

In tracked mode for serialized items fetch available serials ignoring this entry. Force each child warehouse to parent and quantity to one. Require exact serial and warehouse tuple with batch included for dual tracking, then enforce uniqueness.

**Conditions**

- In tracked mode for serialized items fetch available serials ignoring this entry.
- Require exact serial and warehouse tuple with batch included for dual tracking, then enforce uniqueness.
- The production voucher exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232) apply before this check.

**Steps**

1. Force each child warehouse to parent and quantity to one.
2. Require exact serial and warehouse tuple with batch included for dual tracking, then enforce uniqueness.

**Refused when**

- No candidates reports no available stock.
- An absent tuple reports unavailable or previously reserved serial.
- Repeated serial identifies the duplicate row.

**Porting notes**

- Both the submission and submitted-edit paths call the quantity checks. Only submission attempts automatic tracking selection first.

**Evidence** [stock_reservation_entry.py L474–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L474-L525) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_auto_reserve_serial_and_batch`, `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`, `TestStockReservationEntryValidation.test_returned_serial_from_partly_delivered_reservation_can_be_reserved_again`

---

<a id="e-stk-plan-234"></a>

### E-STK-PLAN-234 · Batch selection

`validation` · trigger `called-by:StockReservationEntry.before_submit` · applies to Stock Reservation Entry · confidence high

In tracking mode on batch-only items set parent warehouse and check each enabled batch against availability excluding this reservation. When partial reservation is enabled cap excess to availability and immediately persist that child on submitted edits. Check repeated batches after capping.

**Conditions**

- In tracking mode on batch-only items set parent warehouse and check each enabled batch against availability excluding this reservation.
- When partial reservation is enabled cap excess to availability and immediately persist that child on submitted edits.
- Check repeated batches after capping.
- The production voucher exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232) apply before this check.

**Steps**

1. When partial reservation is enabled cap excess to availability and immediately persist that child on submitted edits.
2. Check repeated batches after capping.

**Settings**

- Stock Settings `allow_partial_reservation` enables capping.

**Refused when**

- Disabled batches cannot be reserved.
- Nonpositive availability reports no reservable batch stock.
- Excess without partial permission reports the maximum.
- Repeated batch identifies duplicate selection.

**Porting notes**

- Both the submission and submitted-edit paths call the quantity checks. Only submission attempts automatic tracking selection first.

**Evidence** [stock_reservation_entry.py L474–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L474-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L491–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L491-L495) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L526–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L526-L571) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_across_batches_reserves_the_full_qty`, `TestStockReservationEntry.test_auto_reserve_serial_and_batch`

---

<a id="e-stk-plan-235"></a>

### E-STK-PLAN-235 · Tracking total

`calculation` · trigger `called-by:StockReservationEntry.before_submit` · applies to Stock Reservation Entry · confidence high

Sum selected child quantities after checks in Serial and Batch mode. Production orders exit after requiring a nonzero sum. Other vouchers check the allowed total except Subcontracting Inward Order, then persist the sum as reserved stock.

**Conditions**

- Sum selected child quantities after checks in Serial and Batch mode.
- Production orders exit after requiring a nonzero sum.
- Other vouchers check the allowed total except Subcontracting Inward Order, then persist the sum as reserved stock.
- The production voucher exceptions of [E-STK-PLAN-232](/kb/rules/e-stk-plan-2/#e-stk-plan-232) apply before summing.

**Steps**

1. Production orders exit after requiring a nonzero sum.
2. Other vouchers check the allowed total except Subcontracting Inward Order, then persist the sum as reserved stock.

**Refused when**

- Zero total requires tracking selections or quantity mode.

**Porting notes**

- Both the submission and submitted-edit paths call the quantity checks. Only submission attempts automatic tracking selection first.

**Formula**

`reserved_qty` equals sum of selected units for nonproduction vouchers.

**Evidence** [stock_reservation_entry.py L463–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L463-L475) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [stock_reservation_entry.py L573–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L573-L585) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`

**Tests cited** `TestStockReservationEntry.test_reservation_summed_with_float_noise_across_batches_is_reserved`

---

<a id="e-stk-plan-236"></a>

### E-STK-PLAN-236 · Voucher detail aggregate

`calculation` · trigger `called-by:StockReservationEntry.on_submit` · applies to Stock Reservation Entry · confidence high

For Sales Order, Work Order, Production Plan and Subcontracting Order update respectively order item, work requirement, subassembly or supplied item, substituting Material Request Plan Item when the plan detail exists there. Sum submitted entries across warehouses matching type, number and detail, default zero. Write specified field defaulting to `stock_reserved_qty` and honor modification flag default true. No Packed Item override appears here.

**Conditions**

- For Sales Order, Work Order, Production Plan and Subcontracting Order update respectively order item, work requirement, subassembly or supplied item, substituting Material Request Plan Item when the plan detail exists there.

**Steps**

1. Sum submitted entries across warehouses matching type, number and detail, default zero.
2. Write specified field defaulting to `stock_reserved_qty` and honor modification flag default true.
3. No Packed Item override appears here.

**Edge cases**

- No Packed Item override appears here.

**Formula**

Total equals reserved less delivered, transferred and consumed.

**Evidence** [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-237"></a>

### E-STK-PLAN-237 · Originating pick aggregate

`calculation` · trigger `called-by:StockReservationEntry.on_submit` · applies to Stock Reservation Entry · confidence high

Only with complete Pick List origin sum submitted reservations by origin type, list and row. Persist gross total or zero on that Pick List Item in caller field defaulting to `stock_reserved_qty` with modification flag default true.

**Conditions**

- Only with complete Pick List origin sum submitted reservations by origin type, list and row.
- Persist gross total or zero on that Pick List Item in caller field defaulting to `stock_reserved_qty` with modification flag default true.

**Edge cases**

- Only with complete Pick List origin sum submitted reservations by origin type, list and row.

**Formula**

Total equals sum of `reserved_qty` without deducting deliveries.

**Evidence** [stock_reservation_entry.py L625–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L625-L649) `StockReservationEntry.update_reserved_qty_in_pick_list`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`

---

<a id="e-stk-plan-238"></a>

### E-STK-PLAN-238 · Bin reserved stock

`state` · trigger `called-by:StockReservationEntry.on_submit` · applies to Stock Reservation Entry · confidence high

Get or create item and warehouse Bin, reload through cache and persist numeric `reserved_stock` with timestamp update. Sum net stock of submitted matching entries with delivered below reserved. Group by item and warehouse and return first group or zero, even when helper called without warehouse filter.

**Conditions**

- Group by item and warehouse and return first group or zero, even when helper called without warehouse filter.

**Steps**

1. Sum net stock of submitted matching entries with delivered below reserved.
2. Group by item and warehouse and return first group or zero, even when helper called without warehouse filter.

**Formula**

Net equals reserved less delivered, transferred and consumed.

**Evidence** [stock_reservation_entry.py L651–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L651-L656) `StockReservationEntry.update_reserved_stock_in_bin`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `<module>`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_against_sales_order`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-239"></a>

### E-STK-PLAN-239 · Status precedence

`state` · trigger `called-by:StockReservationEntry.on_submit` · applies to Stock Reservation Entry · confidence high

Persist explicit truthy override or derived state honoring modification flag. Cancelled wins then Draft for other nonsubmitted entries. For truthy transfer compare transfer plus consumption to reservation rounded separately at reserved precision, returning Partially Used below or Closed otherwise. Else unrounded delivery plus consumption reaching reserved means Delivered, nonzero rounded delivery means Partially Delivered and truthy consumption means Partially Used. Finally rounded reservation at least rounded voucher quantity means Reserved, else Partially Reserved.

**Conditions**

- Cancelled wins then Draft for other nonsubmitted entries.
- For truthy transfer compare transfer plus consumption to reservation rounded separately at reserved precision, returning Partially Used below or Closed otherwise.

**Steps**

1. Cancelled wins then Draft for other nonsubmitted entries.
2. For truthy transfer compare transfer plus consumption to reservation rounded separately at reserved precision, returning Partially Used below or Closed otherwise.
3. Else unrounded delivery plus consumption reaching reserved means Delivered, nonzero rounded delivery means Partially Delivered and truthy consumption means Partially Used.
4. Finally rounded reservation at least rounded voucher quantity means Reserved, else Partially Reserved.

**Evidence** [stock_reservation_entry.py L658–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L658-L662) `StockReservationEntry.update_status`; [stock_reservation_entry.py L2355–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2355-L2359) `set_delivered_qty`; [stock_reservation_entry.py L2362–2383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2362-L2383) `get_status`

**Tests cited** `TestStockReservationEntry.test_update_status`, `TestStockReservationEntry.test_reservation_summed_with_float_noise_across_batches_is_reserved`, `TestStockReservationEntryValidation.test_partially_consumed_reservation_is_partially_used`

---

<a id="e-stk-plan-240"></a>

### E-STK-PLAN-240 · Edit protection

`validation` · trigger `on_update_after_submit` · applies to Stock Reservation Entry · confidence high

Check existing delivery status before source and usage. Positive combined delivery, consumption and transfer rounded at reserved precision protects child tracking selections even when other changes remain possible.

**Conditions**

- Check existing delivery status before source and usage.
- Positive combined delivery, consumption and transfer rounded at reserved precision protects child tracking selections even when other changes remain possible.

**Refused when**

- Partially Delivered or Delivered requires replacement.
- Pick List origin requires replacement.
- Changing tracking rows on used entries is disallowed.

**Evidence** [stock_reservation_entry.py L664–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L664-L684) `StockReservationEntry.can_be_updated`

**Tests cited** `TestStockReservationEntryValidation.test_used_entry_refuses_only_serial_and_batch_changes`

---
