---
title: "E-CTL-ACC: rules 241 to 360"
description: "Rule catalogue for Accounts controller and tax totals, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-241"></a>

### E-CTL-ACC-241 · Fulfillment minimum

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For sales use `delivered_qty` and for purchases `received_qty`. Compare proposed stock using proposed factor or stored factor with fulfilled stock using stored factor defaulting to unity. Equality passes.

**Conditions**

- For sales use `delivered_qty` and for purchases `received_qty`.
- Compare proposed stock using proposed factor or stored factor with fulfilled stock using stored factor defaulting to unity.

**Steps**

1. For sales use `delivered_qty` and for purchases `received_qty`.
2. Compare proposed stock using proposed factor or stored factor with fulfilled stock using stored factor defaulting to unity.
3. Equality passes.

**Refused when**

- Reject a smaller stock quantity and explain the delivery or receipt floor.

**Evidence** [accounts_controller.py L5063–5079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5063-L5079) `update_child_qty_rate.validate_quantity_and_rate`

**Tests cited** `TestSalesOrder.test_update_child_qty_with_conversion_factor_after_delivery`

**Audit** round 2: inaccurate

---

<a id="e-ctl-acc-242"></a>

### E-CTL-ACC-242 · Reservation minimum

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For retained reservations use delivered quantity times current factor plus `stock_reserved_qty`. If row reservation is zero use the entire existing `stock_qty` instead. Round proposed stock less minimum at stock precision.

**Conditions**

- For retained reservations use delivered quantity times current factor plus `stock_reserved_qty`.
- If row reservation is zero use the entire existing `stock_qty` instead.
- Round proposed stock less minimum at stock precision.

**Steps**

1. For retained reservations use delivered quantity times current factor plus `stock_reserved_qty`.
2. If row reservation is zero use the entire existing `stock_qty` instead.
3. Round proposed stock less minimum at stock precision.

**Refused when**

- Reject a negative rounded difference and request release before reducing the row.

**Edge cases**

- If row reservation is zero use the entire existing `stock_qty` instead.

**Evidence** [accounts_controller.py L5067–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5067-L5069) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5081–5094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5081-L5094) `update_child_qty_rate.validate_quantity_and_rate`

---

<a id="e-ctl-acc-243"></a>

### E-CTL-ACC-243 · Transacted quotation floor

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Only with a nonzero transacted quantity for this row require unchanged rate and proposed stock quantity at least that amount. Compare without additional rounding.

**Conditions**

- Only with a nonzero transacted quantity for this row require unchanged rate and proposed stock quantity at least that amount.
- Compare without additional rounding.

**Refused when**

- Reject a changed rate for an ordered or purchased quotation item.
- Reject quantity below already transacted stock.

**Edge cases**

- Only with a nonzero transacted quantity for this row require unchanged rate and proposed stock quantity at least that amount.
- Compare without additional rounding.

**Evidence** [accounts_controller.py L5096–5111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5096-L5111) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5067–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5067-L5069) `update_child_qty_rate.validate_quantity_and_rate`

---

<a id="e-ctl-acc-244"></a>

### E-CTL-ACC-244 · Edited conversion factor

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Use requested or existing unit. For stock unit return unity. Otherwise prefer nonzero requested factor, then existing factor defaulting to unity if unchanged unit, else a fresh item conversion or unity.

**Conditions**

- For stock unit return unity.
- Otherwise prefer nonzero requested factor, then existing factor defaulting to unity if unchanged unit, else a fresh item conversion or unity.

**Steps**

1. Use requested or existing unit.
2. For stock unit return unity.
3. Otherwise prefer nonzero requested factor, then existing factor defaulting to unity if unchanged unit, else a fresh item conversion or unity.

**Edge cases**

- For stock unit return unity.
- Otherwise prefer nonzero requested factor, then existing factor defaulting to unity if unchanged unit, else a fresh item conversion or unity.

**Evidence** [accounts_controller.py L5113–5127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5113-L5127) `update_child_qty_rate.get_new_conversion_factor`

---

<a id="e-ctl-acc-245"></a>

### E-CTL-ACC-245 · Lock fulfilled units

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Treat a supplied nonnull different unit or nonzero different numeric factor as a change. Check retained reservation first then nonzero `delivered_qty` for Sales Order or `received_qty` for Purchase Order. Other unchanged rows pass.

**Conditions**

- Treat a supplied nonnull different unit or nonzero different numeric factor as a change.
- Check retained reservation first then nonzero `delivered_qty` for Sales Order or `received_qty` for Purchase Order.

**Steps**

1. Treat a supplied nonnull different unit or nonzero different numeric factor as a change.
2. Check retained reservation first then nonzero `delivered_qty` for Sales Order or `received_qty` for Purchase Order.
3. Other unchanged rows pass.

**Refused when**

- For retained reservations require release before changing units or factor.
- After partial delivery or receipt reject either change with row and item.

**Edge cases**

- Other unchanged rows pass.

**Evidence** [accounts_controller.py L5129–5154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5129-L5154) `update_child_qty_rate.validate_uom_unchanged_after_fulfilment`

---

<a id="e-ctl-acc-246"></a>

### E-CTL-ACC-246 · Legacy supply changes

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order · confidence high

Rebuild supplies only for quantity change, addition, deletion or conversion change. Rate-only edits leave supplies intact.

**Conditions**

- Rebuild supplies only for quantity change, addition, deletion or conversion change.
- Rate-only edits leave supplies intact.

**Refused when**

- If rebuilding and any supplied row has supplied, consumed or returned quantity, refuse because processing has begun.

**Evidence** [accounts_controller.py L5156–5172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5156-L5172) `update_child_qty_rate.should_update_supplied_items`

---

<a id="e-ctl-acc-247"></a>

### E-CTL-ACC-247 · New subcontracted output

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Only for new service rows require `fg_item` and check the master subcontract flag before looking for a default bill of materials.

**Conditions**

- Only for new service rows require `fg_item` and check the master subcontract flag before looking for a default bill of materials.

**Refused when**

- Identify a service row missing finished goods.
- Reject a finished item lacking `is_sub_contracted_item`.
- Reject a finished item lacking a default bill of materials.

**Evidence** [accounts_controller.py L5174–5188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5174-L5188) `update_child_qty_rate.validate_fg_item_for_subcontracting`

---

<a id="e-ctl-acc-248"></a>

### E-CTL-ACC-248 · Finished quantity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

On subcontracted sales and purchase orders outside the old flow validate incoming finished goods, set numeric `fg_item_qty` and set `fg_item` only for additions.

**Conditions**

- On subcontracted sales and purchase orders outside the old flow validate incoming finished goods, set numeric `fg_item_qty` and set `fg_item` only for additions.

**Refused when**

- Reject a falsy finished quantity and identify the finished item.

**Evidence** [accounts_controller.py L5190–5191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5190-L5191) `update_child_qty_rate.validate_fg_item_for_subcontracting`; [accounts_controller.py L5296–5305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5296-L5305) `update_child_qty_rate`

---

<a id="e-ctl-acc-249"></a>

### E-CTL-ACC-249 · Order edit preflight

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Decode `trans_items` and load parent, remembering mapped discounts and blanket orders. Check write, retained reservations, status, membership, unchanged codes, new item types, blanket quantities and changed units in order. Capture packed items and projects for sales orders and source quotation requests for supplier quotations. Fetch transacted quantities for both quotation types. Process omissions before additions and remember deletions.

**Conditions**

- Capture packed items and projects for sales orders and source quotation requests for supplier quotations.
- Fetch transacted quantities for both quotation types.
- Process omissions before additions and remember deletions.

**Steps**

1. Decode `trans_items` and load parent, remembering mapped discounts and blanket orders.
2. Check write, retained reservations, status, membership, unchanged codes, new item types, blanket quantities and changed units in order.
3. Capture packed items and projects for sales orders and source quotation requests for supplier quotations.
4. Fetch transacted quantities for both quotation types.
5. Process omissions before additions and remember deletions.

**Edge cases**

- Check write, retained reservations, status, membership, unchanged codes, new item types, blanket quantities and changed units in order.

**Evidence** [accounts_controller.py L4938–4944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4938-L4944) `update_child_qty_rate`; [accounts_controller.py L5193–5232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5193-L5232) `update_child_qty_rate`

---

<a id="e-ctl-acc-250"></a>

### E-CTL-ACC-250 · Prepare edit rows

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Skip rows lacking `item_code` during the edit loop. For additions mark structural change, require create and construct a default child. Otherwise require write, load the persisted child and normalize conversion factor.

**Conditions**

- Skip rows lacking `item_code` during the edit loop.
- For additions mark structural change, require create and construct a default child.
- Otherwise require write, load the persisted child and normalize conversion factor.

**Steps**

1. Skip rows lacking `item_code` during the edit loop.
2. For additions mark structural change, require create and construct a default child.
3. Otherwise require write, load the persisted child and normalize conversion factor.

**Edge cases**

- Skip rows lacking `item_code` during the edit loop.
- Otherwise require write, load the persisted child and normalize conversion factor.

**Evidence** [accounts_controller.py L5234–5249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5234-L5249) `update_child_qty_rate`; [accounts_controller.py L5043–5045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5043-L5045) `update_child_qty_rate.get_new_child_item`

---

<a id="e-ctl-acc-251"></a>

### E-CTL-ACC-251 · Skip unchanged rows

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Compare numeric rate, quantity, finished quantity and conversion factor plus unit and description. Track any factor difference. Skip only if every value matches and both dates exist and match after parsing proposed delivery date for sales orders or schedule date for purchases. Quotation date equality is null so quotations do not skip.

**Conditions**

- Skip only if every value matches and both dates exist and match after parsing proposed delivery date for sales orders or schedule date for purchases.
- Quotation date equality is null so quotations do not skip.

**Steps**

1. Compare numeric rate, quantity, finished quantity and conversion factor plus unit and description.
2. Track any factor difference.
3. Skip only if every value matches and both dates exist and match after parsing proposed delivery date for sales orders or schedule date for purchases.
4. Quotation date equality is null so quotations do not skip.

**Edge cases**

- Skip only if every value matches and both dates exist and match after parsing proposed delivery date for sales orders or schedule date for purchases.
- Quotation date equality is null so quotations do not skip.

**Evidence** [accounts_controller.py L5251–5287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5251-L5287) `update_child_qty_rate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-252"></a>

### E-CTL-ACC-252 · Unit-price row edits

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Run quantity and rate checks then for existing rows enforce unit locks. Record numeric quantity changes, assign numeric quantity and supplied description and compare raw numeric rates.

**Conditions**

- Run quantity and rate checks then for existing rows enforce unit locks.

**Steps**

1. Run quantity and rate checks then for existing rows enforce unit locks.
2. Record numeric quantity changes, assign numeric quantity and supplied description and compare raw numeric rates.

**Refused when**

- Disallow rate changes for zero-quantity rows where zero is allowed and explain unit pricing.

**Evidence** [accounts_controller.py L5289–5295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5289-L5295) `update_child_qty_rate`; [accounts_controller.py L5307–5315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5307-L5315) `update_child_qty_rate`

---

<a id="e-ctl-acc-253"></a>

### E-CTL-ACC-253 · Billed order floor

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Round proposed rate and quantity independently at field precision defaulting each to two. On orders compare product rounded at rate precision with billed amount rounded at rate precision. Store rounded rate on success, including nonpositive rates and quotation rates.

**Conditions**

- On orders compare product rounded at rate precision with billed amount rounded at rate precision.
- Store rounded rate on success, including nonpositive rates and quotation rates.

**Steps**

1. Round proposed rate and quantity independently at field precision defaulting each to two.
2. On orders compare product rounded at rate precision with billed amount rounded at rate precision.
3. Store rounded rate on success, including nonpositive rates and quotation rates.

**Refused when**

- When a positive order rate gives less than billed, refuse the change with row and item.

**Evidence** [accounts_controller.py L5309–5311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5309-L5311) `update_child_qty_rate`; [accounts_controller.py L5317–5332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5317-L5332) `update_child_qty_rate`

---

<a id="e-ctl-acc-254"></a>

### E-CTL-ACC-254 · Reprice edited rows

`calculation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Refresh units and weight then apply populated sales delivery date and bill of materials or purchase schedule date. With nonzero list rate clear percentage discount. Above list clear amount discount, set Amount margin at margin precision and take actual rate as rate with margin. Otherwise clear margin type and value, use list as rate with margin and take the difference as fixed discount.

**Conditions**

- With nonzero list rate clear percentage discount.
- Above list clear amount discount, set Amount margin at margin precision and take actual rate as rate with margin.
- Otherwise clear margin type and value, use list as rate with margin and take the difference as fixed discount.

**Steps**

1. Refresh units and weight then apply populated sales delivery date and bill of materials or purchase schedule date.
2. With nonzero list rate clear percentage discount.
3. Above list clear amount discount, set Amount margin at margin precision and take actual rate as rate with margin.
4. Otherwise clear margin type and value, use list as rate with margin and take the difference as fixed discount.

**Edge cases**

- Otherwise clear margin type and value, use list as rate with margin and take the difference as fixed discount.

**Formula**

Margin = rate − `price_list_rate` above list. Otherwise `discount_amount` = `price_list_rate` − rate.

**Evidence** [accounts_controller.py L5334–5362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5334-L5362) `update_child_qty_rate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-255"></a>

### E-CTL-ACC-255 · Persist edited children

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Bypass submitted-update validation. For additions reload parent from storage and insert at current length plus one. Otherwise save bypassing permissions and synchronize sales delivery schedule only for quantity, unit or conversion change.

**Conditions**

- For additions reload parent from storage and insert at current length plus one.
- Otherwise save bypassing permissions and synchronize sales delivery schedule only for quantity, unit or conversion change.

**Steps**

1. Bypass submitted-update validation.
2. For additions reload parent from storage and insert at current length plus one.
3. Otherwise save bypassing permissions and synchronize sales delivery schedule only for quantity, unit or conversion change.

**Edge cases**

- Otherwise save bypassing permissions and synchronize sales delivery schedule only for quantity, unit or conversion change.

**Evidence** [accounts_controller.py L5364–5374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5364-L5374) `update_child_qty_rate`

---

<a id="e-ctl-acc-256"></a>

### E-CTL-ACC-256 · Revalidate edited totals

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence medium

Reload parent and clear stale discounts if previously mapped. Bypass submitted-update validation, recompute stock quantities, totals and words, then check party items. Repack nonsubcontract sales orders using prior components and update gross profit, or repack quotations. Check approval against base grand total, maximum discount for sales orders and quotations and maintained rates for both orders. After a previously mapped edit, clear only the header discount if no mapped line survives. Retain it if any mapping remains.

**Conditions**

- Reload parent and clear stale discounts if previously mapped.
- Check approval against base grand total, maximum discount for sales orders and quotations and maintained rates for both orders.
- After a previously mapped edit, clear only the header discount if no mapped line survives.
- Retain it if any mapping remains.

**Steps**

1. Reload parent and clear stale discounts if previously mapped.
2. Bypass submitted-update validation, recompute stock quantities, totals and words, then check party items.
3. Repack nonsubcontract sales orders using prior components and update gross profit, or repack quotations.
4. Check approval against base grand total, maximum discount for sales orders and quotations and maintained rates for both orders.
5. After a previously mapped edit, clear only the header discount if no mapped line survives.
6. Retain it if any mapping remains.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Open questions**

- Which approval thresholds and rate limits do the parent validators apply?

**Evidence** [accounts_controller.py L5376–5397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5376-L5397) `update_child_qty_rate`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`

---

<a id="e-ctl-acc-257"></a>

### E-CTL-ACC-257 · Save edited parent

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence medium

Refresh schedule except on Supplier Quotation. For Purchase Order set last rate, validate minimum quantity and budget and refresh status updater if linked to sales. For Sales Order check credit. Renumber the selected child table from unity and save.

**Conditions**

- Refresh schedule except on Supplier Quotation.
- For Purchase Order set last rate, validate minimum quantity and budget and refresh status updater if linked to sales.
- For Sales Order check credit.

**Steps**

1. Refresh schedule except on Supplier Quotation.
2. For Purchase Order set last rate, validate minimum quantity and budget and refresh status updater if linked to sales.
3. For Sales Order check credit.
4. Renumber the selected child table from unity and save.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Open questions**

- What limits do budget and credit services enforce?

**Evidence** [accounts_controller.py L5399–5414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5399-L5414) `update_child_qty_rate`

---

<a id="e-ctl-acc-258"></a>

### E-CTL-ACC-258 · Purchase consequences

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order · confidence high

On Purchase Order refresh last purchase rate as submitted. For quantity, structural or conversion changes refresh previous status and warn about overflow. Always refresh requested, ordered, combined ordered and reserved quantities and receiving percentage. For legacy subcontracting update reservations and raw material rows if supply changes qualify then save again.

**Conditions**

- On Purchase Order refresh last purchase rate as submitted.
- For quantity, structural or conversion changes refresh previous status and warn about overflow.
- For legacy subcontracting update reservations and raw material rows if supply changes qualify then save again.

**Steps**

1. On Purchase Order refresh last purchase rate as submitted.
2. For quantity, structural or conversion changes refresh previous status and warn about overflow.
3. Always refresh requested, ordered, combined ordered and reserved quantities and receiving percentage.
4. For legacy subcontracting update reservations and raw material rows if supply changes qualify then save again.

**Refused when**

- In the newer subcontract flow reject failed edit eligibility and identify the existing subcontract order dependency.

**Evidence** [accounts_controller.py L5416–5440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5416-L5440) `update_child_qty_rate`

---

<a id="e-ctl-acc-259"></a>

### E-CTL-ACC-259 · Sales consequences

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order · confidence high

On Sales Order check subcontract eligibility then selling price, duplicate rows and warehouse. Update reservations, projects including prior projects and upstream submission status including quotation quantities. Warn about overflow only on quantity, structural or factor changes. Update delivery status.

**Conditions**

- On Sales Order check subcontract eligibility then selling price, duplicate rows and warehouse.
- Warn about overflow only on quantity, structural or factor changes.

**Steps**

1. On Sales Order check subcontract eligibility then selling price, duplicate rows and warehouse.
2. Update reservations, projects including prior projects and upstream submission status including quotation quantities.
3. Warn about overflow only on quantity, structural or factor changes.
4. Update delivery status.

**Refused when**

- When subcontracted and editing is disallowed reject because of linked inward orders.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Evidence** [accounts_controller.py L5441–5456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5441-L5456) `update_child_qty_rate`

---

<a id="e-ctl-acc-260"></a>

### E-CTL-ACC-260 · Final order synchronization

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For Supplier Quotation refresh request supplier status with submission state and previous requests then persist status. For Quotation persist status. Reload and enforce workflow for all. For orders update blanket orders including removed links, billing percentage and status. Finally validate integral quantities for transaction and stock units.

**Conditions**

- For Supplier Quotation refresh request supplier status with submission state and previous requests then persist status.
- For Quotation persist status.
- Reload and enforce workflow for all.
- For orders update blanket orders including removed links, billing percentage and status.
- Finally validate integral quantities for transaction and stock units.

**Steps**

1. For Supplier Quotation refresh request supplier status with submission state and previous requests then persist status.
2. For Quotation persist status.
3. Reload and enforce workflow for all.
4. For orders update blanket orders including removed links, billing percentage and status.
5. Finally validate integral quantities for transaction and stock units.

**Porting notes**

- Late failures require transaction-wide rollback of earlier direct writes.

**Evidence** [accounts_controller.py L5458–5475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5458-L5475) `update_child_qty_rate`

**Tests cited** `TestSalesOrder.test_update_child_qty_rate_with_workflow`, `TestSalesOrder.test_update_child_qty_rate_follows_allow_edit`

---

<a id="e-ctl-acc-261"></a>

### E-CTL-ACC-261 · Rebuild stock reservations

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order · confidence high

Only on nonsubcontract Sales Order with `per_picked` equal to zero, a quantity or conversion or structural change and existing reservations, cancel stock reservations then recreate. Pricing-only edits and picked orders retain them.

**Conditions**

- Only on nonsubcontract Sales Order with `per_picked` equal to zero, a quantity or conversion or structural change and existing reservations, cancel stock reservations then recreate.
- Pricing-only edits and picked orders retain them.

**Steps**

1. Only on nonsubcontract Sales Order with `per_picked` equal to zero, a quantity or conversion or structural change and existing reservations, cancel stock reservations then recreate.
2. Pricing-only edits and picked orders retain them.

**Edge cases**

- Only on nonsubcontract Sales Order with `per_picked` equal to zero, a quantity or conversion or structural change and existing reservations, cancel stock reservations then recreate.

**Evidence** [accounts_controller.py L5477–5493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5477-L5493) `update_child_qty_rate`

---

<a id="e-ctl-acc-262"></a>

### E-CTL-ACC-262 · Child accounting comparison

`validation` · trigger `on_update_after_submit` · applies to Accounts transactions · confidence high

Compare old rows positionally to new rows on requested fields plus accounting dimensions, cost center and project. Any difference returns true. Otherwise return false.

**Conditions**

- Compare old rows positionally to new rows on requested fields plus accounting dimensions, cost center and project.
- Any difference returns true.
- Otherwise return false.

**Steps**

1. Compare old rows positionally to new rows on requested fields plus accounting dimensions, cost center and project.
2. Any difference returns true.
3. Otherwise return false.

**Edge cases**

- Any difference returns true.
- Otherwise return false.

**Porting notes**

- Trailing additions go unchecked and a shortened table risks an index failure.

**Evidence** [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`

---

<a id="e-ctl-acc-263"></a>

### E-CTL-ACC-263 · Merge charge amounts

`calculation` · trigger `called-by:make_purchase_receipt.set_missing_values` · applies to Accounts transactions · confidence high

For each source tax add discounted amounts to every target matching account and center and map the last match. Without matches mutate the source to exclusive Actual with recomputation suppressed, clear reference and index, set both amounts to discounted values and append it.

**Conditions**

- For each source tax add discounted amounts to every target matching account and center and map the last match.
- Without matches mutate the source to exclusive Actual with recomputation suppressed, clear reference and index, set both amounts to discounted values and append it.

**Edge cases**

- Without matches mutate the source to exclusive Actual with recomputation suppressed, clear reference and index, set both amounts to discounted values and append it.

**Formula**

Each matching transaction or base amount increases by its corresponding source amount after discount.

**Evidence** [accounts_controller.py L5508–5527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5508-L5527) `merge_taxes`

---

<a id="e-ctl-acc-264"></a>

### E-CTL-ACC-264 · Remap tax details

`state` · trigger `called-by:make_purchase_receipt.set_missing_values` · applies to Accounts transactions · confidence high

Index target items by populated `_old_name`. Append source details with mapped item and tax objects, amount, rate and taxable amount to existing temporary details or an empty list. Skip unresolved pairs.

**Conditions**

- Append source details with mapped item and tax objects, amount, rate and taxable amount to existing temporary details or an empty list.
- Skip unresolved pairs.

**Steps**

1. Index target items by populated `_old_name`.
2. Append source details with mapped item and tax objects, amount, rate and taxable amount to existing temporary details or an empty list.
3. Skip unresolved pairs.

**Edge cases**

- Append source details with mapped item and tax objects, amount, rate and taxable amount to existing temporary details or an empty list.
- Skip unresolved pairs.

**Evidence** [accounts_controller.py L5529–5548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5529-L5548) `merge_taxes`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-265"></a>

### E-CTL-ACC-265 · Regional validation

`integration` · trigger `validate` · applies to Accounts transactions · confidence high

The base regional validator takes no action. Under the temporary company context the Italy override routes validation to `sales_invoice_validate`.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [accounts_controller.py L393–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L395) `AccountsController.validate`

---

<a id="e-ctl-acc-266"></a>

### E-CTL-ACC-266 · Electronic invoice check

`integration` · trigger `validate` · applies to Accounts transactions · confidence high

Validation and pre-cancellation call the electronic invoice extension. The base implementation imposes no additional checks.

**Evidence** [accounts_controller.py L5557–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5557-L5558) `validate_einvoice_fields`; [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `AccountsController.before_cancel`; [accounts_controller.py L393–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L395) `AccountsController.validate`

---

<a id="e-ctl-acc-267"></a>

### E-CTL-ACC-267 · Ledger extensions

`integration` · trigger `called-by:AccountsController.get_gl_dict` · applies to Accounts transactions · confidence high

Run the default empty regional extension under company context. Then call each registered application ledger hook in order with the document and mutable ledger row.

**Conditions**

- Run the default empty regional extension under company context.
- Then call each registered application ledger hook in order with the document and mutable ledger row.

**Steps**

1. Run the default empty regional extension under company context.
2. Then call each registered application ledger hook in order with the document and mutable ledger row.

**Edge cases**

- Run the default empty regional extension under company context.

**Evidence** [accounts_controller.py L5562–5563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5562-L5563) `update_gl_dict_with_regional_fields`; [accounts_controller.py L5566–5568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5566-L5568) `update_gl_dict_with_app_based_fields`; [accounts_controller.py L1724–1727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1727) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-268"></a>

### E-CTL-ACC-268 · Company print readiness

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_missing_company_details` · applies to Accounts transactions · confidence high

Read company and `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation or `company_address` otherwise. Check company phone and email first and document address second. On insufficient access alert the user to seek administrator help and return no result.

**Conditions**

- Read company and `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation or `company_address` otherwise.
- On insufficient access alert the user to seek administrator help and return no result.

**Refused when**

- Stop the prompt if phone or email is missing without Company write permission.
- Stop if the document lacks a company address and the caller lacks document type write access.

**Edge cases**

- Read company and `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation or `company_address` otherwise.
- On insufficient access alert the user to seek administrator help and return no result.

**Evidence** [accounts_controller.py L5572–5604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5572-L5604) `get_missing_company_details`

---

<a id="e-ctl-acc-269"></a>

### E-CTL-ACC-269 · Print detail response

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.get_missing_company_details` · applies to Accounts transactions · confidence high

Use the first company display address line or empty text. If a new address is needed but creation is forbidden, alert and stop. Return false when required details are complete and optional details are unnecessary. Otherwise return company and document identities, logo, site, phone, email, address line and existing address link.

**Conditions**

- Use the first company display address line or empty text.
- If a new address is needed but creation is forbidden, alert and stop.
- Return false when required details are complete and optional details are unnecessary.
- Otherwise return company and document identities, logo, site, phone, email, address line and existing address link.

**Steps**

1. Use the first company display address line or empty text.
2. If a new address is needed but creation is forbidden, alert and stop.
3. Return false when required details are complete and optional details are unnecessary.
4. Otherwise return company and document identities, logo, site, phone, email, address line and existing address link.

**Refused when**

- A missing first line without Address create access suppresses the prompt with an administrator referral.

**Edge cases**

- Use the first company display address line or empty text.
- Return false when required details are complete and optional details are unnecessary.
- Otherwise return company and document identities, logo, site, phone, email, address line and existing address link.

**Evidence** [accounts_controller.py L5606–5632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5606-L5632) `get_missing_company_details`

---

<a id="e-ctl-acc-270"></a>

### E-CTL-ACC-270 · Optional branding

`permission` · trigger `called-by:get_missing_company_details` · applies to Accounts transactions · confidence high

Only request optional details when logo or website is absent, this company is writable and its name is absent from the user's `skipped_print_details`. Otherwise suppress the request.

**Conditions**

- Only request optional details when logo or website is absent, this company is writable and its name is absent from the user's `skipped_print_details`.
- Otherwise suppress the request.

**Edge cases**

- Only request optional details when logo or website is absent, this company is writable and its name is absent from the user's `skipped_print_details`.
- Otherwise suppress the request.

**Evidence** [accounts_controller.py L5635–5645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5635-L5645) `needs_optional_company_details`

---

<a id="e-ctl-acc-271"></a>

### E-CTL-ACC-271 · Update company details

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_company_master_and_address` · applies to Accounts transactions · confidence high

Accept POST with write access on both the named document and supplied company. Parse textual details, validate any email and directly update only truthy `company_logo`, website, `phone_no` and email. Empty inputs cannot clear values.

**Conditions**

- Accept POST with write access on both the named document and supplied company.
- Parse textual details, validate any email and directly update only truthy `company_logo`, website, `phone_no` and email.
- Empty inputs cannot clear values.

**Refused when**

- Deny missing document write rights and direct the caller to administration.
- Deny missing company write rights with the same referral.
- Invalid nonempty email fails address validation.

**Edge cases**

- Empty inputs cannot clear values.

**Porting notes**

- Both identities come from the caller. These checks do not compare the supplied company with the document company.

**Evidence** [accounts_controller.py L5648–5674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5648-L5674) `update_company_master_and_address`

**Audit** round 2: inaccurate

---

<a id="e-ctl-acc-272"></a>

### E-CTL-ACC-272 · Create company address

`state` · trigger `api:erpnext.controllers.accounts_controller.update_company_master_and_address` · applies to Accounts transactions · confidence high

Use the supplied company address unless `address_line1` is present. Then require creation rights, insert a company Address with supplied title, type, lines, city, state, postal code and country, company marker and link. Use its new identity for document address update.

**Conditions**

- Use the supplied company address unless `address_line1` is present.
- Then require creation rights, insert a company Address with supplied title, type, lines, city, state, postal code and country, company marker and link.
- Use its new identity for document address update.

**Steps**

1. Use the supplied company address unless `address_line1` is present.
2. Then require creation rights, insert a company Address with supplied title, type, lines, city, state, postal code and country, company marker and link.
3. Use its new identity for document address update.

**Refused when**

- Deny creating the address without Address create permission and refer to administration.

**Evidence** [accounts_controller.py L5676–5703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5676-L5703) `update_company_master_and_address`

---

<a id="e-ctl-acc-273"></a>

### E-CTL-ACC-273 · Write company address

`state` · trigger `called-by:update_company_master_and_address` · applies to Accounts transactions · confidence high

Skip missing addresses. Use `billing_address` and its display for Purchase Order, Purchase Invoice and Request for Quotation, otherwise `company_address` and its display. Preserve an existing display unless a new first address line was supplied. Otherwise directly update link and rendered display by document name.

**Conditions**

- Skip missing addresses.
- Use `billing_address` and its display for Purchase Order, Purchase Invoice and Request for Quotation, otherwise `company_address` and its display.
- Preserve an existing display unless a new first address line was supplied.
- Otherwise directly update link and rendered display by document name.

**Steps**

1. Skip missing addresses.
2. Use `billing_address` and its display for Purchase Order, Purchase Invoice and Request for Quotation, otherwise `company_address` and its display.
3. Preserve an existing display unless a new first address line was supplied.
4. Otherwise directly update link and rendered display by document name.

**Edge cases**

- Skip missing addresses.
- Use `billing_address` and its display for Purchase Order, Purchase Invoice and Request for Quotation, otherwise `company_address` and its display.
- Preserve an existing display unless a new first address line was supplied.
- Otherwise directly update link and rendered display by document name.

**Evidence** [accounts_controller.py L5706–5739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5706-L5739) `update_doc_company_address`

---

<a id="e-ctl-acc-274"></a>

### E-CTL-ACC-274 · Stock unit quantity

`calculation` · trigger `called-by:AccountsController.move_additional_discount_to_items` · applies to Accounts transactions · confidence high

Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor. Preserve sign.

**Conditions**

- Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor.
- Preserve sign.

**Edge cases**

- Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor.
- Preserve sign.

**Formula**

Stock quantity = `qty` × (`conversion_factor` or 1).

**Evidence** [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`

---

<a id="e-ctl-acc-275"></a>

### E-CTL-ACC-275 · Italian company identity

`validation` · trigger `validate` · applies to Italian transactions with payment schedules, Sales Invoice · confidence high

In Italy set every schedule `bank_account_swift_number` through bank account then bank, clearing unresolved values. Continue only for nonopening Sales Invoice. Require and validate company address then copy fiscal regime from Company.

**Conditions**

- Continue only for nonopening Sales Invoice.
- Require and validate company address then copy fiscal regime from Company.

**Steps**

1. In Italy set every schedule `bank_account_swift_number` through bank account then bank, clearing unresolved values.
2. Continue only for nonopening Sales Invoice.
3. Require and validate company address then copy fiscal regime from Company.

**Refused when**

- Request the missing company address for electronic invoicing.
- If fiscal regime is absent require company configuration.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L221–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L244) `sales_invoice_validate`; [utils.py L306–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L306-L317) `set_payment_schedule_swift_number`

---

<a id="e-ctl-acc-276"></a>

### E-CTL-ACC-276 · Italian fiscal identifiers

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On nonopening Italian Sales Invoice copy company tax and fiscal identifiers. Copy customer fiscal code for individuals and public administrations and customer tax identifier otherwise.

**Conditions**

- On nonopening Italian Sales Invoice copy company tax and fiscal identifiers.
- Copy customer fiscal code for individuals and public administrations and customer tax identifier otherwise.

**Refused when**

- Reject a missing company tax identifier or fiscal code and request both.
- Require a fiscal code for an individual.
- Require a fiscal code for a public administration.
- Require a tax identifier for other customers.

**Edge cases**

- Copy customer fiscal code for individuals and public administrations and customer tax identifier otherwise.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L246–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L246-L277) `sales_invoice_validate`

---

<a id="e-ctl-acc-277"></a>

### E-CTL-ACC-277 · Italian customer and charges

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For nonopening Italian Sales Invoice validate customer address and tax presence. Fill absent payment mode codes from each selected mode on schedule rows.

**Conditions**

- For nonopening Italian Sales Invoice validate customer address and tax presence.
- Fill absent payment mode codes from each selected mode on schedule rows.

**Refused when**

- Request a missing customer address.
- Require at least one charge row.
- Require exemption reason per row where both rate and amount equal zero.

**Edge cases**

- Fill absent payment mode codes from each selected mode on schedule rows.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L279–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L279-L303) `sales_invoice_validate`

---

<a id="e-ctl-acc-278"></a>

### E-CTL-ACC-278 · Calculation context

`defaulting` · trigger `called-by:AccountsController.calculate_taxes_and_totals` · applies to Transactions with items and taxes · confidence high

Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding. Only for Quotation exclude `is_alternative` rows from the working collection. Start calculation immediately.

**Conditions**

- Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding.
- Only for Quotation exclude `is_alternative` rows from the working collection.

**Steps**

1. Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding.
2. Only for Quotation exclude `is_alternative` rows from the working collection.
3. Start calculation immediately.

**Settings**

- Accounts Settings.`round_row_wise_tax` supplies the per-row rounding flag.

**Edge cases**

- Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding.

**Evidence** [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

---

<a id="e-ctl-acc-279"></a>

### E-CTL-ACC-279 · Calculation passes

`automation` · trigger `called-by:calculate_taxes_and_totals.__init__` · applies to Transactions with items and taxes · confidence high

Stop for an empty full item collection. Reset recomputation flag and run discounted totals. If template checks were active and requested recomputation restart once with validation suppressed. Then calculate shipping, update advances for sales and purchase invoices and build tax display when `other_charges_calculation` exists.

**Conditions**

- Stop for an empty full item collection.
- If template checks were active and requested recomputation restart once with validation suppressed.
- Then calculate shipping, update advances for sales and purchase invoices and build tax display when `other_charges_calculation` exists.

**Steps**

1. Stop for an empty full item collection.
2. Reset recomputation flag and run discounted totals.
3. If template checks were active and requested recomputation restart once with validation suppressed.
4. Then calculate shipping, update advances for sales and purchase invoices and build tax display when `other_charges_calculation` exists.

**Edge cases**

- Stop for an empty full item collection.

**Evidence** [taxes_and_totals.py L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L71) `calculate_taxes_and_totals.calculate`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-280"></a>

### E-CTL-ACC-280 · Discount pass order

`calculation` · trigger `called-by:AccountsController.calculate_taxes_and_totals` · applies to Transactions with items and taxes · confidence high

Clear the applied flag and calculate once. With discount metadata and no mapped discounts set then apply the amount. For a Grand Total cash or nontrade discount subtract transaction and base discounts directly from corresponding grand totals, clear both rounding adjustments and round again.

**Conditions**

- With discount metadata and no mapped discounts set then apply the amount.
- For a Grand Total cash or nontrade discount subtract transaction and base discounts directly from corresponding grand totals, clear both rounding adjustments and round again.

**Steps**

1. Clear the applied flag and calculate once.
2. With discount metadata and no mapped discounts set then apply the amount.
3. For a Grand Total cash or nontrade discount subtract transaction and base discounts directly from corresponding grand totals, clear both rounding adjustments and round again.

**Formula**

Each grand total decreases by its corresponding `discount_amount` for cash treatment.

**Evidence** [taxes_and_totals.py L73–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L73-L86) `calculate_taxes_and_totals.calculate_discounted_totals`

**Tests cited** `TestSalesInvoice.test_rounded_total_with_cash_discount`

---

<a id="e-ctl-acc-281"></a>

### E-CTL-ACC-281 · Core tax pass

`automation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Validate currency then calculate items, validate templates, refresh item maps and initialize tax rows. Extract exclusive rates, apply mapped discounts and total items. Calculate taxes, reconcile inclusive differences, derive totals and finally total weight.

**Steps**

1. Validate currency then calculate items, validate templates, refresh item maps and initialize tax rows.
2. Extract exclusive rates, apply mapped discounts and total items.
3. Calculate taxes, reconcile inclusive differences, derive totals and finally total weight.

**Evidence** [taxes_and_totals.py L88–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L88-L100) `calculate_taxes_and_totals._calculate`

---

<a id="e-ctl-acc-282"></a>

### E-CTL-ACC-282 · Candidate item taxes

`validation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Skip template checks entirely when suppressed or on linked returns. For each coded item with template build context using net or fallback ordinary rates in both currencies, tax category, posting, bill and transaction dates and company. Combine item taxes with all ancestor group taxes starting at the immediate group. Skip candidate lookup if both sources are empty.

**Conditions**

- Skip template checks entirely when suppressed or on linked returns.
- For each coded item with template build context using net or fallback ordinary rates in both currencies, tax category, posting, bill and transaction dates and company.
- Combine item taxes with all ancestor group taxes starting at the immediate group.
- Skip candidate lookup if both sources are empty.

**Steps**

1. Skip template checks entirely when suppressed or on linked returns.
2. For each coded item with template build context using net or fallback ordinary rates in both currencies, tax category, posting, bill and transaction dates and company.
3. Combine item taxes with all ancestor group taxes starting at the immediate group.
4. Skip candidate lookup if both sources are empty.

**Edge cases**

- Skip template checks entirely when suppressed or on linked returns.
- For each coded item with template build context using net or fallback ordinary rates in both currencies, tax category, posting, bill and transaction dates and company.
- Skip candidate lookup if both sources are empty.

**Evidence** [taxes_and_totals.py L102–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L138) `calculate_taxes_and_totals.validate_item_tax_template`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-283"></a>

### E-CTL-ACC-283 · Replace invalid tax template

`state` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Only for a nonempty valid set excluding the current template replace it using the item lookup and notify with row. Request a full retry only during an applied Grand Total discount. After the item loop check template usability.

**Conditions**

- Only for a nonempty valid set excluding the current template replace it using the item lookup and notify with row.
- Request a full retry only during an applied Grand Total discount.
- After the item loop check template usability.

**Steps**

1. Only for a nonempty valid set excluding the current template replace it using the item lookup and notify with row.
2. Request a full retry only during an applied Grand Total discount.
3. After the item loop check template usability.

**Evidence** [taxes_and_totals.py L138–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L138-L153) `calculate_taxes_and_totals.validate_item_tax_template`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-284"></a>

### E-CTL-ACC-284 · Changed template validity

`validation` · trigger `called-by:calculate_taxes_and_totals.validate_item_tax_template` · applies to Transactions with items and taxes · confidence high

Only on save or submit outside consolidation collect distinct populated item templates different from the prior value by item name. New rows count as changes. Check cached disabled and company data for those templates only.

**Conditions**

- Only on save or submit outside consolidation collect distinct populated item templates different from the prior value by item name.
- Check cached disabled and company data for those templates only.

**Steps**

1. Only on save or submit outside consolidation collect distinct populated item templates different from the prior value by item name.
2. New rows count as changes.
3. Check cached disabled and company data for those templates only.

**Refused when**

- Reject a disabled template and link it.
- Reject a template of another company and specify the required company.

**Evidence** [taxes_and_totals.py L155–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L155-L175) `calculate_taxes_and_totals.validate_item_tax_templates_are_usable`; [taxes_and_totals.py L177–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L177-L186) `calculate_taxes_and_totals.get_changed_item_tax_templates`

---

<a id="e-ctl-acc-285"></a>

### E-CTL-ACC-285 · Refresh item tax maps

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Replace `item_tax_rate` on every document item with the serialized tax map for the current document and row template.

**Conditions**

- Replace `item_tax_rate` on every document item with the serialized tax map for the current document and row template.

**Evidence** [taxes_and_totals.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L188-L194) `calculate_taxes_and_totals.update_item_tax_map`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-286"></a>

### E-CTL-ACC-286 · Calculation currency

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

When document currency is absent or equals company currency set company currency and unity rate. Otherwise invoke mandatory rate validation with the field label. Normalize the resulting rate numerically.

**Conditions**

- When document currency is absent or equals company currency set company currency and unity rate.
- Otherwise invoke mandatory rate validation with the field label.

**Steps**

1. When document currency is absent or equals company currency set company currency and unity rate.
2. Otherwise invoke mandatory rate validation with the field label.
3. Normalize the resulting rate numerically.

**Edge cases**

- When document currency is absent or equals company currency set company currency and unity rate.
- Otherwise invoke mandatory rate validation with the field label.

**Evidence** [taxes_and_totals.py L196–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L196-L210) `calculate_taxes_and_totals.validate_conversion_rate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-287"></a>

### E-CTL-ACC-287 · Applicable promotion list

`defaulting` · trigger `called-by:calculate_taxes_and_totals.calculate_item_rate` · applies to Transactions with items and taxes · confidence high

Return no rules when `ignore_pricing_rule` is set. Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Conditions**

- Return no rules when `ignore_pricing_rule` is set.
- Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Steps**

1. Return no rules when `ignore_pricing_rule` is set.
2. Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Edge cases**

- Return no rules when `ignore_pricing_rule` is set.
- Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Evidence** [taxes_and_totals.py L265–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L265-L273) `calculate_taxes_and_totals.get_rules_to_apply`

---

<a id="e-ctl-acc-288"></a>

### E-CTL-ACC-288 · Rate basis

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_values` · applies to Transactions with items and taxes · confidence high

Use numeric list rate with applicable rules. Otherwise use a nonzero blanket rate only on Sales Order, Quotation or Purchase Order and fall back to numeric list rate. A zero basis clears margin type, margin value, both discounts and rate with margin, leaving entered rate intact.

**Conditions**

- Use numeric list rate with applicable rules.
- Otherwise use a nonzero blanket rate only on Sales Order, Quotation or Purchase Order and fall back to numeric list rate.
- A zero basis clears margin type, margin value, both discounts and rate with margin, leaving entered rate intact.

**Steps**

1. Use numeric list rate with applicable rules.
2. Otherwise use a nonzero blanket rate only on Sales Order, Quotation or Purchase Order and fall back to numeric list rate.
3. A zero basis clears margin type, margin value, both discounts and rate with margin, leaving entered rate intact.

**Edge cases**

- Otherwise use a nonzero blanket rate only on Sales Order, Quotation or Purchase Order and fall back to numeric list rate.
- A zero basis clears margin type, margin value, both discounts and rate with margin, leaving entered rate intact.

**Formula**

Blanket basis = round(`blanket_order_rate` × (`conversion_factor` or 1), `price_list_rate` precision).

**Evidence** [taxes_and_totals.py L212–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L212-L227) `calculate_taxes_and_totals.calculate_item_rate`; [blanket_order_pricing.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L16) `<module>`; [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`; [taxes_and_totals.py L1431–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1431-L1433) `remove_discount`; [taxes_and_totals.py L1436–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1436-L1438) `remove_margin`

---

<a id="e-ctl-acc-289"></a>

### E-CTL-ACC-289 · Combine rule margins

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_values` · applies to Transactions with items and taxes · confidence high

With applied rules clear margin then process in order. Accept percentages regardless of currency and amounts only in matching currency. Replace the prior margin unless multiple rules are enabled with nonnull previous value. Then add margins, converting the percentage side of mixed types at list price and marking the result Amount. Mark margin present.

**Conditions**

- With applied rules clear margin then process in order.
- Accept percentages regardless of currency and amounts only in matching currency.
- Replace the prior margin unless multiple rules are enabled with nonnull previous value.

**Steps**

1. With applied rules clear margin then process in order.
2. Accept percentages regardless of currency and amounts only in matching currency.
3. Replace the prior margin unless multiple rules are enabled with nonnull previous value.
4. Then add margins, converting the percentage side of mixed types at list price and marking the result Amount.
5. Mark margin present.

**Formula**

Converted amount = percentage × `price_list_rate` / 100.

**Evidence** [taxes_and_totals.py L229–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L229-L235) `calculate_taxes_and_totals.calculate_item_rate`; [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`

---

<a id="e-ctl-acc-290"></a>

### E-CTL-ACC-290 · Margin arithmetic

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_rate` · applies to Transactions with items and taxes · confidence high

Use `price_list_rate` only when the supplied base is null. Without a type return that base unchanged. Otherwise round the percentage increase or fixed addition at `rate_with_margin` precision.

**Conditions**

- Use `price_list_rate` only when the supplied base is null.
- Without a type return that base unchanged.
- Otherwise round the percentage increase or fixed addition at `rate_with_margin` precision.

**Steps**

1. Use `price_list_rate` only when the supplied base is null.
2. Without a type return that base unchanged.
3. Otherwise round the percentage increase or fixed addition at `rate_with_margin` precision.

**Edge cases**

- Use `price_list_rate` only when the supplied base is null.
- Without a type return that base unchanged.
- Otherwise round the percentage increase or fixed addition at `rate_with_margin` precision.

**Formula**

Percentage result = base × (1 + `margin_rate_or_amount` / 100). Other typed result = base + `margin_rate_or_amount`.

**Evidence** [taxes_and_totals.py L1441–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1441-L1454) `get_rate_with_margin`

---

<a id="e-ctl-acc-291"></a>

### E-CTL-ACC-291 · Resolve entered rate

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_values` · applies to Transactions with items and taxes · confidence high

Convert a positive percentage to discount amount at discount precision. Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`. Preserve a matching entered rate. For other entered rates above base use an Amount margin equal to rounded excess at margin precision and clear discounts. At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage.

**Conditions**

- Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`.
- Preserve a matching entered rate.
- For other entered rates above base use an Amount margin equal to rounded excess at margin precision and clear discounts.
- At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage.

**Steps**

1. Convert a positive percentage to discount amount at discount precision.
2. Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`.
3. Preserve a matching entered rate.
4. For other entered rates above base use an Amount margin equal to rounded excess at margin precision and clear discounts.
5. At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage.

**Edge cases**

- Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`.
- Preserve a matching entered rate.
- At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage.

**Formula**

Computed rate = round(`rate_with_margin` − `discount_amount`, rate precision). Percentage discount = `rate_with_margin` × `discount_percentage` / 100.

**Evidence** [taxes_and_totals.py L235–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L235-L263) `calculate_taxes_and_totals.calculate_item_rate`

---

<a id="e-ctl-acc-292"></a>

### E-CTL-ACC-292 · Item preparation

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Skip item valuation on consolidated documents and after applying discounts. Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`. Reset the inclusive mapped discount accumulator, price the row and initialize net rate from rate.

**Conditions**

- Skip item valuation on consolidated documents and after applying discounts.
- Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`.

**Steps**

1. Skip item valuation on consolidated documents and after applying discounts.
2. Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`.
3. Reset the inclusive mapped discount accumulator, price the row and initialize net rate from rate.

**Edge cases**

- Skip item valuation on consolidated documents and after applying discounts.
- Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`.

**Evidence** [taxes_and_totals.py L275–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L275-L290) `calculate_taxes_and_totals.calculate_item_values`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-293"></a>

### E-CTL-ACC-293 · Item extension

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Skip on consolidated documents and after discount application. For a return outside Purchase Receipt with neither quantity nor rejected quantity take negative rate. Otherwise for a debit note without quantity take the input rate without negating it. Else multiply by billed quantity. Round to amount precision, copy to net, convert list, margin and ordinary and net rates and both amounts to base and reset item tax to zero. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294). Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Conditions**

- Skip on consolidated documents and after discount application.
- For a return outside Purchase Receipt with neither quantity nor rejected quantity take negative rate.
- Otherwise for a debit note without quantity take the input rate without negating it.
- Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
- Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
- Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Steps**

1. Skip on consolidated documents and after discount application.
2. For a return outside Purchase Receipt with neither quantity nor rejected quantity take negative rate.
3. Otherwise for a debit note without quantity take the input rate without negating it.
4. Else multiply by billed quantity.
5. Round to amount precision, copy to net, convert list, margin and ordinary and net rates and both amounts to base and reset item tax to zero.
6. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
7. Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
8. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` must enable valuation.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` must also enable billing.

**Formula**

Ordinary amount = round(rate × billed quantity, amount precision).

**Evidence** [taxes_and_totals.py L291–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L291-L307) `calculate_taxes_and_totals.calculate_item_values`; [taxes_and_totals.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L309-L313) `calculate_taxes_and_totals.get_billed_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [taxes_and_totals.py L275–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L275-L290) `calculate_taxes_and_totals.calculate_item_values`

---

<a id="e-ctl-acc-294"></a>

### E-CTL-ACC-294 · Billed rejected goods

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_values` · applies to Transactions with items and taxes · confidence high

Only on stock-updating Purchase Invoice with nonzero `rejected_qty`, both buying options enabled and no internal supplier representing the same company add rejected quantity to numeric accepted quantity. Otherwise bill accepted quantity alone.

**Conditions**

- Only on stock-updating Purchase Invoice with nonzero `rejected_qty`, both buying options enabled and no internal supplier representing the same company add rejected quantity to numeric accepted quantity.
- Otherwise bill accepted quantity alone.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` must enable valuation.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` must also enable billing.

**Edge cases**

- Otherwise bill accepted quantity alone.

**Formula**

Billed quantity = `qty` + eligible `rejected_qty`.

**Evidence** [taxes_and_totals.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L309-L313) `calculate_taxes_and_totals.get_billed_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`

---

<a id="e-ctl-acc-295"></a>

### E-CTL-ACC-295 · Mapped discount header

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Only nonconsolidated documents with some mapped amount in working items qualify. Skip after discount application. Apply each mapped share then force Net Total, zero additional percentage and set header discount to the rounded sum of distributed amounts at discount precision. Convert to base. Round the header at source precision before conversion and at base discount precision afterwards.

**Conditions**

- Only nonconsolidated documents with some mapped amount in working items qualify.
- Skip after discount application.
- Round the header at source precision before conversion and at base discount precision afterwards.

**Steps**

1. Only nonconsolidated documents with some mapped amount in working items qualify.
2. Skip after discount application.
3. Apply each mapped share then force Net Total, zero additional percentage and set header discount to the rounded sum of distributed amounts at discount precision.
4. Convert to base.
5. Round the header at source precision before conversion and at base discount precision afterwards.

**Refused when**

- Reject simultaneous cash or nontrade treatment as incompatible with mapped discounts.

**Formula**

`discount_amount` = round(sum of `distributed_discount_amount`, header discount precision).

**Evidence** [taxes_and_totals.py L321–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L321-L342) `calculate_taxes_and_totals.apply_mapped_additional_discount`; [taxes_and_totals.py L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L316-L319) `calculate_taxes_and_totals.has_mapped_discount`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-296"></a>

### E-CTL-ACC-296 · Mapped discount shares

`calculation` · trigger `called-by:calculate_taxes_and_totals.apply_mapped_additional_discount` · applies to Transactions with items and taxes · confidence high

Apply only on the initial nonconsolidated pass with a mapped working item and no cash or nontrade discount. Multiply mapped per-unit discount by stock quantity and round at distributed precision. Stop for zero share. Otherwise reduce net at net precision, divide by billed quantity at net rate precision, discard unrounded net and refresh company values. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294). Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Conditions**

- Apply only on the initial nonconsolidated pass with a mapped working item and no cash or nontrade discount.
- Stop for zero share.
- Otherwise reduce net at net precision, divide by billed quantity at net rate precision, discard unrounded net and refresh company values.
- Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
- Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
- Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Steps**

1. Apply only on the initial nonconsolidated pass with a mapped working item and no cash or nontrade discount.
2. Multiply mapped per-unit discount by stock quantity and round at distributed precision.
3. Stop for zero share.
4. Otherwise reduce net at net precision, divide by billed quantity at net rate precision, discard unrounded net and refresh company values.
5. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
6. Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
7. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` must enable valuation.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` must also enable billing.

**Refused when**

- Reject simultaneous cash or nontrade treatment as incompatible with mapped discounts.

**Porting notes**

- Division has no explicit billed-quantity guard.

**Formula**

`distributed_discount_amount` = round(`mapped_additional_discount_amount` × `qty` × (`conversion_factor` or 1), distributed precision).

**Evidence** [taxes_and_totals.py L344–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L344-L357) `calculate_taxes_and_totals.apply_mapped_discount_to_item`; [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`; [taxes_and_totals.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L309-L313) `calculate_taxes_and_totals.get_billed_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [taxes_and_totals.py L321–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L321-L342) `calculate_taxes_and_totals.apply_mapped_additional_discount`; [taxes_and_totals.py L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L316-L319) `calculate_taxes_and_totals.has_mapped_discount`

---

<a id="e-ctl-acc-297"></a>

### E-CTL-ACC-297 · Two-stage conversion

`calculation` · trigger `called-by:calculate_taxes_and_totals.apply_mapped_discount_to_item` · applies to Transactions with items and taxes · confidence high

For each requested field round its numeric value at source precision before multiplication. Store the converted result at the corresponding base field precision.

**Conditions**

- For each requested field round its numeric value at source precision before multiplication.

**Steps**

1. For each requested field round its numeric value at source precision before multiplication.
2. Store the converted result at the corresponding base field precision.

**Formula**

Base value = round(round(value, source precision) × `conversion_rate`, base precision).

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-298"></a>

### E-CTL-ACC-298 · Tax initialization

`state` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Reset detail tracking first. Only before discount application validate row dependencies and inclusion. Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators. Reset original `tax_amount` except for Actual and the applied Grand Total discount pass. Round each row afterwards.

**Conditions**

- Only before discount application validate row dependencies and inclusion.
- Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators.
- Reset original `tax_amount` except for Actual and the applied Grand Total discount pass.

**Steps**

1. Reset detail tracking first.
2. Only before discount application validate row dependencies and inclusion.
3. Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators.
4. Reset original `tax_amount` except for Actual and the applied Grand Total discount pass.
5. Round each row afterwards.

**Edge cases**

- Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators.

**Evidence** [taxes_and_totals.py L367–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L367-L391) `calculate_taxes_and_totals.initialize_taxes`

---

<a id="e-ctl-acc-299"></a>

### E-CTL-ACC-299 · Rebuild detail buffers

`state` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Transactions with items and taxes · confidence high

Enable `update_item_wise_tax_details` and keep only temporary details belonging to taxes marked `dont_recompute_tax`. Empty persistent detail collection in memory. Reset running transaction and base tax and taxable sums only for recomputable rows.

**Conditions**

- Enable `update_item_wise_tax_details` and keep only temporary details belonging to taxes marked `dont_recompute_tax`.
- Empty persistent detail collection in memory.
- Reset running transaction and base tax and taxable sums only for recomputable rows.

**Steps**

1. Enable `update_item_wise_tax_details` and keep only temporary details belonging to taxes marked `dont_recompute_tax`.
2. Empty persistent detail collection in memory.
3. Reset running transaction and base tax and taxable sums only for recomputable rows.

**Edge cases**

- Empty persistent detail collection in memory.

**Evidence** [taxes_and_totals.py L393–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L393-L414) `calculate_taxes_and_totals.reset_item_wise_tax_details`

---

<a id="e-ctl-acc-300"></a>

### E-CTL-ACC-300 · Inclusive accumulation

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Skip extraction without included taxes. For every document item clear raw net before discount, decode the serialized tax map or use an empty map, then compute each tax slope and per-unit intercept in order. Store cumulative slope starting at unity and cumulative intercept starting at zero. Track total intercept using item quantity and gross up mapped discount by the slope alone. Stock quantity uses numeric quantity times conversion factor with a unity fallback for a zero or missing factor.

**Conditions**

- Skip extraction without included taxes.
- For every document item clear raw net before discount, decode the serialized tax map or use an empty map, then compute each tax slope and per-unit intercept in order.
- Stock quantity uses numeric quantity times conversion factor with a unity fallback for a zero or missing factor.

**Steps**

1. Skip extraction without included taxes.
2. For every document item clear raw net before discount, decode the serialized tax map or use an empty map, then compute each tax slope and per-unit intercept in order.
3. Store cumulative slope starting at unity and cumulative intercept starting at zero.
4. Track total intercept using item quantity and gross up mapped discount by the slope alone.
5. Stock quantity uses numeric quantity times conversion factor with a unity fallback for a zero or missing factor.

**Formula**

Inclusive mapped discount = mapped per-unit discount × stock quantity × (1 + sum of signed slopes).

**Evidence** [taxes_and_totals.py L416–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L416-L451) `calculate_taxes_and_totals.determine_exclusive_rate`; [taxes_and_totals.py L479–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L479-L480) `calculate_taxes_and_totals._load_item_tax_rate`; [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`

---

<a id="e-ctl-acc-301"></a>

### E-CTL-ACC-301 · Extract exclusive net

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Before discount with an included tax, nonzero quantity and nonzero aggregate slope or intercept, derive raw net and round at net amount precision. When Accounts Settings `round_row_wise_tax` is off, except on alternative quotation rows, group by sorted tax map. Round each group’s cumulative raw net, subtract prior allocations and round again, both at item net amount precision. Divide the resulting net by accepted quantity, adding rejected units to the divisor only on stock-updating Purchase Invoice outside same-company internal supply with both rejected valuation and rejected billing enabled. Round net rate and discount percentage at their own precisions. Convert net rate and net amount after source rounding and round each product at base field precision.

**Conditions**

- Before discount with an included tax, nonzero quantity and nonzero aggregate slope or intercept, derive raw net and round at net amount precision.
- When Accounts Settings `round_row_wise_tax` is off, except on alternative quotation rows, group by sorted tax map.
- Divide the resulting net by accepted quantity, adding rejected units to the divisor only on stock-updating Purchase Invoice outside same-company internal supply with both rejected valuation and rejected billing enabled.
- Convert net rate and net amount after source rounding and round each product at base field precision.

**Steps**

1. Before discount with an included tax, nonzero quantity and nonzero aggregate slope or intercept, derive raw net and round at net amount precision.
2. When Accounts Settings `round_row_wise_tax` is off, except on alternative quotation rows, group by sorted tax map.
3. Round each group’s cumulative raw net, subtract prior allocations and round again, both at item net amount precision.
4. Divide the resulting net by accepted quantity, adding rejected units to the divisor only on stock-updating Purchase Invoice outside same-company internal supply with both rejected valuation and rejected billing enabled.
5. Round net rate and discount percentage at their own precisions.
6. Convert net rate and net amount after source rounding and round each product at base field precision.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` must enable valuation.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` must also enable billing.
- Accounts Settings.`round_row_wise_tax` supplies the per-row rounding flag.

**Porting notes**

- A combined slope of negative unity is singular.

**Formula**

Raw net = (amount − total per-unit intercept × quantity) / (1 + total slope).

**Evidence** [taxes_and_totals.py L453–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L453-L477) `calculate_taxes_and_totals.determine_exclusive_rate`; [taxes_and_totals.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L309-L313) `calculate_taxes_and_totals.get_billed_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [taxes_and_totals.py L416–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L416-L451) `calculate_taxes_and_totals.determine_exclusive_rate`; [taxes_and_totals.py L479–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L479-L480) `calculate_taxes_and_totals._load_item_tax_rate`; [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-302"></a>

### E-CTL-ACC-302 · Inclusive percentage coefficients

`calculation` · trigger `called-by:calculate_taxes_and_totals.determine_exclusive_rate` · applies to Transactions with items and taxes · confidence high

Return zero coefficients for exclusive rows or the inapplicable marker. Use an account override even when zero, rounding it at tax rate precision, or retain the row rate for a missing key. For On Net Total use the percentage fraction as slope with zero intercept. For both references use integer `row_id` less one. For previous amount multiply both referenced coefficients by that fraction. For previous total multiply both cumulative coefficients through the referenced row by the fraction. Default a missing referenced intercept to zero and negate both results for Deduct.

**Conditions**

- Return zero coefficients for exclusive rows or the inapplicable marker.
- Use an account override even when zero, rounding it at tax rate precision, or retain the row rate for a missing key.
- For On Net Total use the percentage fraction as slope with zero intercept.
- For both references use integer `row_id` less one.
- For previous amount multiply both referenced coefficients by that fraction.
- For previous total multiply both cumulative coefficients through the referenced row by the fraction.
- Default a missing referenced intercept to zero and negate both results for Deduct.

**Steps**

1. Return zero coefficients for exclusive rows or the inapplicable marker.
2. Use an account override even when zero, rounding it at tax rate precision, or retain the row rate for a missing key.
3. For On Net Total use the percentage fraction as slope with zero intercept.
4. For both references use integer `row_id` less one.
5. For previous amount multiply both referenced coefficients by that fraction.
6. For previous total multiply both cumulative coefficients through the referenced row by the fraction.
7. Default a missing referenced intercept to zero and negate both results for Deduct.

**Formula**

Fraction = tax rate / 100. Reference index = integer `row_id` − 1.

**Evidence** [taxes_and_totals.py L482–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L482-L508) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L519–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L519-L523) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-303"></a>

### E-CTL-ACC-303 · Inclusive fixed coefficients

`calculation` · trigger `called-by:calculate_taxes_and_totals.determine_exclusive_rate` · applies to Transactions with items and taxes · confidence high

Use the account override rounded at tax rate precision when present, otherwise the row rate. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304). For applicable included On Item Quantity use zero slope and tax rate as unit intercept. For other custom charges use zero slope and allocate the percentage of resolved taxable base over quantity defaulting to unity. Negate for Deduct.

**Conditions**

- Use the account override rounded at tax rate precision when present, otherwise the row rate.
- Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
- For applicable included On Item Quantity use zero slope and tax rate as unit intercept.
- For other custom charges use zero slope and allocate the percentage of resolved taxable base over quantity defaulting to unity.
- Negate for Deduct.

**Steps**

1. Use the account override rounded at tax rate precision when present, otherwise the row rate.
2. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
3. For applicable included On Item Quantity use zero slope and tax rate as unit intercept.
4. For other custom charges use zero slope and allocate the percentage of resolved taxable base over quantity defaulting to unity.
5. Negate for Deduct.

**Formula**

Custom intercept = tax rate × resolved base / (100 × (`qty` or 1)).

**Evidence** [taxes_and_totals.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L490-L495) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L509–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L509-L523) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L755–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L764) `calculate_taxes_and_totals.get_current_tax_and_net_amount`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-304"></a>

### E-CTL-ACC-304 · Effective tax rate

`defaulting` · trigger `called-by:calculate_taxes_and_totals.set_actual_tax_distribution` · applies to Transactions with items and taxes · confidence high

Use an account-specific map entry even if zero. Preserve `N/A` as the exclusion marker, otherwise round the override at tax rate precision. Without a key use the tax row rate unchanged.

**Conditions**

- Use an account-specific map entry even if zero.
- Preserve `N/A` as the exclusion marker, otherwise round the override at tax rate precision.
- Without a key use the tax row rate unchanged.

**Steps**

1. Use an account-specific map entry even if zero.
2. Preserve `N/A` as the exclusion marker, otherwise round the override at tax rate precision.
3. Without a key use the tax row rate unchanged.

**Edge cases**

- Use an account-specific map entry even if zero.
- Preserve `N/A` as the exclusion marker, otherwise round the override at tax rate precision.
- Without a key use the tax row rate unchanged.

**Evidence** [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-ctl-acc-305"></a>

### E-CTL-ACC-305 · Working totals

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Reset quantity, gross and net totals in both currencies. Sum working item quantity, amount, base amount, net amount and base net amount separately. Round the four monetary sums at document precision.

**Conditions**

- Reset quantity, gross and net totals in both currencies.

**Steps**

1. Reset quantity, gross and net totals in both currencies.
2. Sum working item quantity, amount, base amount, net amount and base net amount separately.
3. Round the four monetary sums at document precision.

**Formula**

Each total = sum of corresponding working item values.

**Evidence** [taxes_and_totals.py L534–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L534-L546) `calculate_taxes_and_totals.calculate_net_total`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-306"></a>

### E-CTL-ACC-306 · Shipping recalculation

`automation` · trigger `called-by:calculate_taxes_and_totals.calculate` · applies to Transactions with items and taxes · confidence high

Skip point-of-sale transactions and absent shipping rules. Otherwise apply the selected Shipping Rule then repeat discounted totals without recursively applying shipping.

**Conditions**

- Skip point-of-sale transactions and absent shipping rules.
- Otherwise apply the selected Shipping Rule then repeat discounted totals without recursively applying shipping.

**Steps**

1. Skip point-of-sale transactions and absent shipping rules.
2. Otherwise apply the selected Shipping Rule then repeat discounted totals without recursively applying shipping.

**Edge cases**

- Skip point-of-sale transactions and absent shipping rules.
- Otherwise apply the selected Shipping Rule then repeat discounted totals without recursively applying shipping.

**Evidence** [taxes_and_totals.py L548–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L548-L557) `calculate_taxes_and_totals.calculate_shipping_charges`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-307"></a>

### E-CTL-ACC-307 · Fixed tax remainder

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Reset `grand_total_diff` even without taxes and stop if none exist. Seed a remainder per Actual index with the rounded tax amount. Iterate working items then taxes, computing current amounts and rounding both tax and net at their field precisions only in row-wise mode. Deduct each Actual allocation from its remainder and add the balance at the designated last item. The row switch comes from Accounts Settings. Assign the remainder to the last applicable working item or the last working index when all are excluded.

**Conditions**

- Reset `grand_total_diff` even without taxes and stop if none exist.
- Seed a remainder per Actual index with the rounded tax amount.
- Iterate working items then taxes, computing current amounts and rounding both tax and net at their field precisions only in row-wise mode.
- Assign the remainder to the last applicable working item or the last working index when all are excluded.

**Steps**

1. Reset `grand_total_diff` even without taxes and stop if none exist.
2. Seed a remainder per Actual index with the rounded tax amount.
3. Iterate working items then taxes, computing current amounts and rounding both tax and net at their field precisions only in row-wise mode.
4. Deduct each Actual allocation from its remainder and add the balance at the designated last item.
5. The row switch comes from Accounts Settings.
6. Assign the remainder to the last applicable working item or the last working index when all are excluded.

**Settings**

- Accounts Settings.`round_row_wise_tax` supplies the per-row rounding flag.

**Formula**

Final allocation = current share + remaining amount after current share.

**Evidence** [taxes_and_totals.py L559–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L559-L593) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [taxes_and_totals.py L657–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L657-L676) `calculate_taxes_and_totals.set_actual_tax_distribution`

---

<a id="e-ctl-acc-308"></a>

### E-CTL-ACC-308 · Tax accumulation order

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Accumulate original tax and net except for Actual and applied Grand Total passes. Save current tax before valuation or deduction adjustment and always add it to discounted tax. Build each item's cumulative total from net for first row then previous cumulative value using signed payable contributions. Ignore valuation-only amounts for payable totals. Invert deductions only with a category on Purchase Order, Purchase Receipt, Purchase Invoice or Supplier Quotation.

**Conditions**

- Accumulate original tax and net except for Actual and applied Grand Total passes.
- Save current tax before valuation or deduction adjustment and always add it to discounted tax.
- Build each item's cumulative total from net for first row then previous cumulative value using signed payable contributions.
- Ignore valuation-only amounts for payable totals.
- Invert deductions only with a category on Purchase Order, Purchase Receipt, Purchase Invoice or Supplier Quotation.

**Steps**

1. Accumulate original tax and net except for Actual and applied Grand Total passes.
2. Save current tax before valuation or deduction adjustment and always add it to discounted tax.
3. Build each item's cumulative total from net for first row then previous cumulative value using signed payable contributions.
4. Ignore valuation-only amounts for payable totals.
5. Invert deductions only with a category on Purchase Order, Purchase Receipt, Purchase Invoice or Supplier Quotation.

**Formula**

Item running total = item net + sum of payable contributions through current tax.

**Evidence** [taxes_and_totals.py L594–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L594-L619) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`

---

<a id="e-ctl-acc-309"></a>

### E-CTL-ACC-309 · Discount tax discrepancy

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

For Grand Total with an applied discount, amount or percentage recompute cumulative totals. On the applied pass first round each discounted tax to the first row tax precision. Before application store last total as distribution base. After application measure the discrepancy at grand total precision. Build each total from net or the preceding rounded total plus discounted tax, excluding valuation-only amounts and reversing categorized deductions only on Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation. Round each running result at its own total precision.

**Conditions**

- For Grand Total with an applied discount, amount or percentage recompute cumulative totals.
- On the applied pass first round each discounted tax to the first row tax precision.
- Before application store last total as distribution base.
- After application measure the discrepancy at grand total precision.
- Build each total from net or the preceding rounded total plus discounted tax, excluding valuation-only amounts and reversing categorized deductions only on Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation.

**Steps**

1. For Grand Total with an applied discount, amount or percentage recompute cumulative totals.
2. On the applied pass first round each discounted tax to the first row tax precision.
3. Before application store last total as distribution base.
4. After application measure the discrepancy at grand total precision.
5. Build each total from net or the preceding rounded total plus discounted tax, excluding valuation-only amounts and reversing categorized deductions only on Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation.
6. Round each running result at its own total precision.

**Formula**

`grand_total_diff` = round(stored distribution total − `discount_amount` − final cumulative total, grand total precision).

**Evidence** [taxes_and_totals.py L621–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L621-L641) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L746–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L746-L753) `calculate_taxes_and_totals.set_cumulative_total`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-310"></a>

### E-CTL-ACC-310 · Finalize tax rows

`automation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

For every tax round transaction fields, convert original and discounted tax and net, round base taxes and apply fixed base override. Rebuild cumulative total and convert it. Reconcile item details only after all rows finish.

**Conditions**

- For every tax round transaction fields, convert original and discounted tax and net, round base taxes and apply fixed base override.
- Reconcile item details only after all rows finish.

**Steps**

1. For every tax round transaction fields, convert original and discounted tax and net, round base taxes and apply fixed base override.
2. Rebuild cumulative total and convert it.
3. Reconcile item details only after all rows finish.

**Evidence** [taxes_and_totals.py L643–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L643-L655) `calculate_taxes_and_totals.calculate_taxes`

---

<a id="e-ctl-acc-311"></a>

### E-CTL-ACC-311 · Fixed tax eligibility

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

For each Actual row sum working item net only where its rate is applicable and remember the last eligible index. With no eligible items use the last working index for residual handling.

**Conditions**

- For each Actual row sum working item net only where its rate is applicable and remember the last eligible index.
- With no eligible items use the last working index for residual handling.

**Formula**

Distribution denominator = sum of applicable `net_amount`.

**Evidence** [taxes_and_totals.py L657–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L657-L676) `calculate_taxes_and_totals.set_actual_tax_distribution`

---

<a id="e-ctl-acc-312"></a>

### E-CTL-ACC-312 · Detail reconciliation

`validation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

Without item tax detail metadata or temporary rows, skip this pass. Reset every tax sum to zero and clear every last index. Skip details without tax links and Actual rows with zero detail rate. Sum amounts per tax using zero for falsy amounts and retain the last qualifying position, including index zero. Skip taxes without such a position. Negate discounted base tax only for deductions and round the difference from the sum to five decimals. At absolute differences up to unity for zero tax amount precision or 0.5 otherwise, add the difference to the last detail and round to five decimals. Collect larger mismatches by tax index and reject together unless `ignore_validate` is set, retaining allowed adjustments in either case.

**Conditions**

- Without item tax detail metadata or temporary rows, skip this pass.
- Skip details without tax links and Actual rows with zero detail rate.
- Sum amounts per tax using zero for falsy amounts and retain the last qualifying position, including index zero.
- Skip taxes without such a position.
- Negate discounted base tax only for deductions and round the difference from the sum to five decimals.
- At absolute differences up to unity for zero tax amount precision or 0.5 otherwise, add the difference to the last detail and round to five decimals.
- Collect larger mismatches by tax index and reject together unless `ignore_validate` is set, retaining allowed adjustments in either case.

**Steps**

1. Without item tax detail metadata or temporary rows, skip this pass.
2. Reset every tax sum to zero and clear every last index.
3. Skip details without tax links and Actual rows with zero detail rate.
4. Sum amounts per tax using zero for falsy amounts and retain the last qualifying position, including index zero.
5. Skip taxes without such a position.
6. Negate discounted base tax only for deductions and round the difference from the sum to five decimals.
7. At absolute differences up to unity for zero tax amount precision or 0.5 otherwise, add the difference to the last detail and round to five decimals.
8. Collect larger mismatches by tax index and reject together unless `ignore_validate` is set, retaining allowed adjustments in either case.

**Refused when**

- Reject collected mismatches with each tax index and difference unless validation is bypassed.

**Formula**

Difference = round(signed `base_tax_amount_after_discount_amount` − summed details, 5 decimal places).

**Evidence** [taxes_and_totals.py L678–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L678-L730) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-313"></a>

### E-CTL-ACC-313 · Payable tax sign

`calculation` · trigger `called-by:calculate_taxes_and_totals.set_cumulative_total` · applies to Transactions with items and taxes · confidence high

Only with populated category exclude Valuation and invert Deduct for Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation. Otherwise retain sign. Round each cumulative result at its own total precision.

**Conditions**

- Only with populated category exclude Valuation and invert Deduct for Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation.
- Otherwise retain sign.

**Steps**

1. Only with populated category exclude Valuation and invert Deduct for Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation.
2. Otherwise retain sign.
3. Round each cumulative result at its own total precision.

**Edge cases**

- Otherwise retain sign.

**Formula**

total = round((`net_total` for first row or previous total) + signed after-discount tax, total precision).

**Evidence** [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L746–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L746-L753) `calculate_taxes_and_totals.set_cumulative_total`

---

<a id="e-ctl-acc-314"></a>

### E-CTL-ACC-314 · Actual charge share

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

Use the account override rounded at tax rate precision when present, otherwise the row rate. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304). An excluded rate returns zero tax and net immediately. For applicable Actual use item net as taxable and split the rounded charge proportionally. With zero denominator allocate all to the last eligible item only.

**Conditions**

- Use the account override rounded at tax rate precision when present, otherwise the row rate.
- Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
- For applicable Actual use item net as taxable and split the rounded charge proportionally.
- With zero denominator allocate all to the last eligible item only.

**Steps**

1. Use the account override rounded at tax rate precision when present, otherwise the row rate.
2. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
3. An excluded rate returns zero tax and net immediately.
4. For applicable Actual use item net as taxable and split the rounded charge proportionally.
5. With zero denominator allocate all to the last eligible item only.

**Formula**

Share = `net_amount` × round(`tax_amount`, tax precision) / applicable net total when nonzero.

**Evidence** [taxes_and_totals.py L755–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L772) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-ctl-acc-315"></a>

### E-CTL-ACC-315 · Standard charge bases

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

Use the account override rounded at tax rate precision when present, otherwise the row rate. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304). On Net Total use raw net if included and available, otherwise rounded item net. Report current taxable net only for a mapped account. For prior amount use referenced item tax, for prior total use referenced cumulative item total, recording the chosen basis as taxable. Quantity charges multiply raw quantity and leave monetary taxable net zero.

**Conditions**

- Use the account override rounded at tax rate precision when present, otherwise the row rate.
- Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
- On Net Total use raw net if included and available, otherwise rounded item net.
- Report current taxable net only for a mapped account.
- For prior amount use referenced item tax, for prior total use referenced cumulative item total, recording the chosen basis as taxable.

**Steps**

1. Use the account override rounded at tax rate precision when present, otherwise the row rate.
2. Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
3. On Net Total use raw net if included and available, otherwise rounded item net.
4. Report current taxable net only for a mapped account.
5. For prior amount use referenced item tax, for prior total use referenced cumulative item total, recording the chosen basis as taxable.
6. Quantity charges multiply raw quantity and leave monetary taxable net zero.

**Formula**

Percentage charge = tax rate × basis / 100. Quantity charge = rate × `qty`.

**Evidence** [taxes_and_totals.py L774–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L774-L790) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L755–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L764) `calculate_taxes_and_totals.get_current_tax_and_net_amount`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

---

<a id="e-ctl-acc-316"></a>

### E-CTL-ACC-316 · Custom taxable bases

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

For custom types resolve the charge key in `erpnext_taxable_base_resolvers`. Use the last handler for a list or tuple and call it with calculator, item and tax. Coerce the result numerically or default to item net without a handler. Record item details for applicable charges unless `dont_recompute_tax` is set.

**Conditions**

- For custom types resolve the charge key in `erpnext_taxable_base_resolvers`.
- Use the last handler for a list or tuple and call it with calculator, item and tax.
- Coerce the result numerically or default to item net without a handler.
- Record item details for applicable charges unless `dont_recompute_tax` is set.

**Steps**

1. For custom types resolve the charge key in `erpnext_taxable_base_resolvers`.
2. Use the last handler for a list or tuple and call it with calculator, item and tax.
3. Coerce the result numerically or default to item net without a handler.
4. Record item details for applicable charges unless `dont_recompute_tax` is set.

**Edge cases**

- Coerce the result numerically or default to item net without a handler.

**Porting notes**

- Resolvers may run multiple times and should be idempotent.

**Formula**

Custom tax = resolved base × tax rate / 100.

**Evidence** [taxes_and_totals.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L791-L800) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L802–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L802-L829) `calculate_taxes_and_totals.get_item_taxable_base`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-317"></a>

### E-CTL-ACC-317 · Cumulative detail tax

`calculation` · trigger `called-by:calculate_taxes_and_totals.get_current_tax_and_net_amount` · applies to Transactions with items and taxes · confidence high

Accumulate transaction tax with negative sign for Deduct. Round the cumulative amount at tax precision before converting and rounding at base tax precision. Store the difference from the previous converted cumulative value and advance the accumulator.

**Conditions**

- Accumulate transaction tax with negative sign for Deduct.
- Round the cumulative amount at tax precision before converting and rounding at base tax precision.

**Steps**

1. Accumulate transaction tax with negative sign for Deduct.
2. Round the cumulative amount at tax precision before converting and rounding at base tax precision.
3. Store the difference from the previous converted cumulative value and advance the accumulator.

**Edge cases**

- Accumulate transaction tax with negative sign for Deduct.

**Formula**

Detail tax = round(new cumulative base tax − prior cumulative base tax, base tax precision).

**Evidence** [taxes_and_totals.py L831–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L831-L845) `calculate_taxes_and_totals.set_item_wise_tax`

---

<a id="e-ctl-acc-318"></a>

### E-CTL-ACC-318 · Cumulative detail basis

`calculation` · trigger `called-by:calculate_taxes_and_totals.get_current_tax_and_net_amount` · applies to Transactions with items and taxes · confidence high

For nonquantity charges accumulate signed taxable amounts using negative deductions. Round the running sum at net precision then convert and round at base net precision. Advance the previous base sum. For quantity taxes use zero taxable amount. Buffer item and tax objects, effective rate, amount and taxable amount until names exist.

**Conditions**

- For nonquantity charges accumulate signed taxable amounts using negative deductions.
- For quantity taxes use zero taxable amount.
- Buffer item and tax objects, effective rate, amount and taxable amount until names exist.

**Steps**

1. For nonquantity charges accumulate signed taxable amounts using negative deductions.
2. Round the running sum at net precision then convert and round at base net precision.
3. Advance the previous base sum.
4. For quantity taxes use zero taxable amount.
5. Buffer item and tax objects, effective rate, amount and taxable amount until names exist.

**Edge cases**

- For nonquantity charges accumulate signed taxable amounts using negative deductions.
- For quantity taxes use zero taxable amount.

**Formula**

Taxable detail = round(new cumulative base net − prior cumulative base net, base net precision).

**Evidence** [taxes_and_totals.py L833–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L833-L834) `calculate_taxes_and_totals.set_item_wise_tax`; [taxes_and_totals.py L847–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L847-L869) `calculate_taxes_and_totals.set_item_wise_tax`

---

<a id="e-ctl-acc-319"></a>

### E-CTL-ACC-319 · Regional tax rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

For listed accounts first round original and discounted transaction tax to whole units. For all accounts round both at `tax_amount` precision and net at net precision. After conversion round both base taxes to whole units only for listed accounts.

**Conditions**

- For listed accounts first round original and discounted transaction tax to whole units.
- For all accounts round both at `tax_amount` precision and net at net precision.
- After conversion round both base taxes to whole units only for listed accounts.

**Steps**

1. For listed accounts first round original and discounted transaction tax to whole units.
2. For all accounts round both at `tax_amount` precision and net at net precision.
3. After conversion round both base taxes to whole units only for listed accounts.

**Formula**

Regional whole-unit operation = nearest integer with ties to even.

**Evidence** [taxes_and_totals.py L871–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L871-L880) `calculate_taxes_and_totals.round_off_totals`; [taxes_and_totals.py L882–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L882-L886) `calculate_taxes_and_totals.round_off_base_values`

---

<a id="e-ctl-acc-320"></a>

### E-CTL-ACC-320 · Withholding override

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to Transactions with items and taxes · confidence high

For a nonnull `_fixed_base_tax_amount` including zero replace both base taxes with the override at base tax precision. Leave transaction amounts unchanged.

**Conditions**

- For a nonnull `_fixed_base_tax_amount` including zero replace both base taxes with the override at base tax precision.

**Edge cases**

- For a nonnull `_fixed_base_tax_amount` including zero replace both base taxes with the override at base tax precision.
- Leave transaction amounts unchanged.

**Formula**

Both base taxes = round(fixed amount, `base_tax_amount` precision).

**Evidence** [taxes_and_totals.py L888–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L888-L894) `calculate_taxes_and_totals.set_fixed_base_tax_amount`

---

<a id="e-ctl-acc-321"></a>

### E-CTL-ACC-321 · Inclusive discrepancy

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Require taxes and at least one numerically included row. Otherwise leave the adjustment untouched. Use discounted tax on rows with a falsy raw inclusion flag. Treat Valuation as zero. Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation. From gross plus this sum subtract the last cumulative total rounded at its own total precision and all numeric working-item inclusive mapped discounts, treating missing values as zero. Subtract a nonzero document discount only after application. Round at adjustment precision and keep only a nonzero difference within the inclusive tolerance, resetting to zero otherwise. Before discount, add the retained difference to an existing distribution total even if that total was zero. The legacy method delegates here.

**Conditions**

- Require taxes and at least one numerically included row.
- Otherwise leave the adjustment untouched.
- Use discounted tax on rows with a falsy raw inclusion flag.
- Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.
- Subtract a nonzero document discount only after application.
- Round at adjustment precision and keep only a nonzero difference within the inclusive tolerance, resetting to zero otherwise.
- Before discount, add the retained difference to an existing distribution total even if that total was zero.

**Steps**

1. Require taxes and at least one numerically included row.
2. Otherwise leave the adjustment untouched.
3. Use discounted tax on rows with a falsy raw inclusion flag.
4. Treat Valuation as zero.
5. Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.
6. From gross plus this sum subtract the last cumulative total rounded at its own total precision and all numeric working-item inclusive mapped discounts, treating missing values as zero.
7. Subtract a nonzero document discount only after application.
8. Round at adjustment precision and keep only a nonzero difference within the inclusive tolerance, resetting to zero otherwise.
9. Before discount, add the retained difference to an existing distribution total even if that total was zero.
10. The legacy method delegates here.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Maximum absolute difference = 5 / 10 raised to last tax amount precision.

**Evidence** [taxes_and_totals.py L906–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L936) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`; [taxes_and_totals.py L902–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L902-L904) `calculate_taxes_and_totals.manipulate_grand_total_for_inclusive_tax`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

---

<a id="e-ctl-acc-322"></a>

### E-CTL-ACC-322 · Document tax totals

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

With tax rows add the stored difference to the numeric last cumulative total. Round grand total less net and that difference at total charge precision. Without taxes take numeric net as grand total and zero the charges. Even for zero charges, round total charges at source precision, multiply by the conversion rate and round at base total charge precision.

**Conditions**

- With tax rows add the stored difference to the numeric last cumulative total.
- Without taxes take numeric net as grand total and zero the charges.
- Even for zero charges, round total charges at source precision, multiply by the conversion rate and round at base total charge precision.

**Steps**

1. With tax rows add the stored difference to the numeric last cumulative total.
2. Round grand total less net and that difference at total charge precision.
3. Without taxes take numeric net as grand total and zero the charges.
4. Even for zero charges, round total charges at source precision, multiply by the conversion rate and round at base total charge precision.

**Formula**

`total_taxes_and_charges` = round(`grand_total` − `net_total` − `grand_total_diff`, total charges precision) with taxes.

**Evidence** [taxes_and_totals.py L938–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L938-L954) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-323"></a>

### E-CTL-ACC-323 · Selling base total

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice use converted grand total only for nonzero total charges. Otherwise take base net total. Round both grand totals then calculate rounded totals. Test total charges after field rounding, including when offsetting charges leave a zero net charge.

**Conditions**

- For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice use converted grand total only for nonzero total charges.
- Otherwise take base net total.
- Test total charges after field rounding, including when offsetting charges leave a zero net charge.

**Steps**

1. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice use converted grand total only for nonzero total charges.
2. Otherwise take base net total.
3. Round both grand totals then calculate rounded totals.
4. Test total charges after field rounding, including when offsetting charges leave a zero net charge.

**Formula**

`base_grand_total` = round(`grand_total` × `conversion_rate`, base grand precision) when charged.

**Evidence** [taxes_and_totals.py L956–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L956-L967) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L987–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L987-L989) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L938–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L938-L954) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-324"></a>

### E-CTL-ACC-324 · Other base total

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, reset both charge buckets to zero. Sum discounted amounts for Total and Valuation and Total rows into additions for Add and deductions otherwise. Round each bucket independently. Convert grand total if either rounded bucket is nonzero, even when they cancel, otherwise use base net. After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision. Round both grand totals at their respective precisions before calculating rounded totals.

**Conditions**

- Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, reset both charge buckets to zero.
- Sum discounted amounts for Total and Valuation and Total rows into additions for Add and deductions otherwise.
- Convert grand total if either rounded bucket is nonzero, even when they cancel, otherwise use base net.
- After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision.
- Round both grand totals at their respective precisions before calculating rounded totals.

**Steps**

1. Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, reset both charge buckets to zero.
2. Sum discounted amounts for Total and Valuation and Total rows into additions for Add and deductions otherwise.
3. Round each bucket independently.
4. Convert grand total if either rounded bucket is nonzero, even when they cancel, otherwise use base net.
5. After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision.
6. Round both grand totals at their respective precisions before calculating rounded totals.

**Formula**

Base grand = `grand_total` × `conversion_rate` if either bucket is nonzero, else `base_net_total`.

**Evidence** [taxes_and_totals.py L968–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L968-L989) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L956–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L956-L985) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-325"></a>

### E-CTL-ACC-325 · Net weight

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Only with `total_net_weight` metadata reset it and add populated weights of working rows. No extra rounding is applied.

**Conditions**

- Only with `total_net_weight` metadata reset it and add populated weights of working rows.

**Formula**

`total_net_weight` = sum of populated `total_weight`.

**Evidence** [taxes_and_totals.py L991–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L991-L996) `calculate_taxes_and_totals.calculate_total_net_weight`

---

<a id="e-ctl-acc-326"></a>

### E-CTL-ACC-326 · Payable rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Preserve a consolidated nonzero adjustment and skip unsupported rounded totals. When disabled clear rounded amount and adjustment. Otherwise use the smallest currency fraction at rounded field precision and calculate the adjustment. Convert both to company currency. Round both source fields before conversion and each product at destination precision. Use the local disable field when supported and Global Defaults otherwise.

**Conditions**

- Preserve a consolidated nonzero adjustment and skip unsupported rounded totals.
- When disabled clear rounded amount and adjustment.
- Otherwise use the smallest currency fraction at rounded field precision and calculate the adjustment.
- Round both source fields before conversion and each product at destination precision.
- Use the local disable field when supported and Global Defaults otherwise.

**Steps**

1. Preserve a consolidated nonzero adjustment and skip unsupported rounded totals.
2. When disabled clear rounded amount and adjustment.
3. Otherwise use the smallest currency fraction at rounded field precision and calculate the adjustment.
4. Convert both to company currency.
5. Round both source fields before conversion and each product at destination precision.
6. Use the local disable field when supported and Global Defaults otherwise.

**Settings**

- Global Defaults.`disable_rounded_total` controls documents lacking the local switch.

**Formula**

`rounding_adjustment` = round(`rounded_total` − `grand_total`, adjustment precision).

**Evidence** [taxes_and_totals.py L998–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L998-L1017) `calculate_taxes_and_totals.set_rounded_total`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`, `TestSalesInvoice.test_rounded_total_with_cash_discount`

---

<a id="e-ctl-acc-327"></a>

### E-CTL-ACC-327 · Converted rounding reconciliation

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Skip unsupported rounded totals and consolidated documents with nonzero adjustment. Run after conversion of both fields. For nonzero transaction adjustment recompute the base adjustment as converted rounded total less base grand total at base adjustment precision. Otherwise for nonzero rounded total derive base rounded total from ledger amounts. Leave both untouched here for zero values.

**Conditions**

- Skip unsupported rounded totals and consolidated documents with nonzero adjustment.
- Run after conversion of both fields.
- For nonzero transaction adjustment recompute the base adjustment as converted rounded total less base grand total at base adjustment precision.
- Otherwise for nonzero rounded total derive base rounded total from ledger amounts.
- Leave both untouched here for zero values.

**Steps**

1. Skip unsupported rounded totals and consolidated documents with nonzero adjustment.
2. Run after conversion of both fields.
3. For nonzero transaction adjustment recompute the base adjustment as converted rounded total less base grand total at base adjustment precision.
4. Otherwise for nonzero rounded total derive base rounded total from ledger amounts.
5. Leave both untouched here for zero values.

**Formula**

`base_rounded_total` = round(`base_grand_total` + `base_rounding_adjustment`, base rounded precision) in the second case.

**Evidence** [taxes_and_totals.py L1019–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1019-L1031) `calculate_taxes_and_totals.set_rounded_total`; [taxes_and_totals.py L998–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L998-L1017) `calculate_taxes_and_totals.set_rounded_total`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

---

<a id="e-ctl-acc-328"></a>

### E-CTL-ACC-328 · Additional discount basis

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

On the discounted totals path require discount metadata and no mapped working-item discount outside consolidation. For truthy percentage use the field named by normalized `apply_discount_on`. Otherwise keep entered amount. Only for linked returns add the absolute sum of submitted return discounts against the same original to the comparison value without changing stored discount.

**Conditions**

- On the discounted totals path require discount metadata and no mapped working-item discount outside consolidation.
- For truthy percentage use the field named by normalized `apply_discount_on`.
- Otherwise keep entered amount.
- Only for linked returns add the absolute sum of submitted return discounts against the same original to the comparison value without changing stored discount.

**Steps**

1. On the discounted totals path require discount metadata and no mapped working-item discount outside consolidation.
2. For truthy percentage use the field named by normalized `apply_discount_on`.
3. Otherwise keep entered amount.
4. Only for linked returns add the absolute sum of submitted return discounts against the same original to the comparison value without changing stored discount.

**Formula**

`discount_amount` = round(basis × `additional_discount_percentage` / 100, discount precision) when percentage applies.

**Evidence** [taxes_and_totals.py L1033–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1033-L1060) `calculate_taxes_and_totals.set_discount_amount`; [taxes_and_totals.py L73–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L73-L86) `calculate_taxes_and_totals.calculate_discounted_totals`; [taxes_and_totals.py L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L316-L319) `calculate_taxes_and_totals.has_mapped_discount`

---

<a id="e-ctl-acc-329"></a>

### E-CTL-ACC-329 · Discount magnitude

`validation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Only when an action exists compare adjusted discount with undiscounted grand total. Equality passes even for returns.

**Conditions**

- Only when an action exists compare adjusted discount with undiscounted grand total.
- Equality passes even for returns.
- The test uses opposite inequalities for negative and nonnegative totals.

**Refused when**

- Reject a discount above a nonnegative grand total or below a negative grand total and show formatted discount and total.

**Edge cases**

- Equality passes even for returns.

**Evidence** [taxes_and_totals.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1061-L1076) `calculate_taxes_and_totals.set_discount_amount`

---

<a id="e-ctl-acc-330"></a>

### E-CTL-ACC-330 · Begin discount distribution

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Clear each working item's distributed discount. With no amount reset base discount to zero. Otherwise require a basis and convert at base discount precision. Grand Total cash or nontrade discounts set the applied flag and return without distribution.

**Conditions**

- With no amount reset base discount to zero.
- Otherwise require a basis and convert at base discount precision.
- Grand Total cash or nontrade discounts set the applied flag and return without distribution.

**Steps**

1. Clear each working item's distributed discount.
2. With no amount reset base discount to zero.
3. Otherwise require a basis and convert at base discount precision.
4. Grand Total cash or nontrade discounts set the applied flag and return without distribution.

**Refused when**

- Require a discount basis when amount is nonzero.

**Edge cases**

- With no amount reset base discount to zero.
- Otherwise require a basis and convert at base discount precision.
- Grand Total cash or nontrade discounts set the applied flag and return without distribution.

**Formula**

`base_discount_amount` = round(`discount_amount` × `conversion_rate`, base discount precision).

**Evidence** [taxes_and_totals.py L1078–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1078-L1092) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L1152–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1152-L1153) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L1155–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1155-L1157) `calculate_taxes_and_totals.clear_distributed_discount`

**Tests cited** `TestSalesInvoice.test_rounded_total_with_cash_discount`

---

<a id="e-ctl-acc-331"></a>

### E-CTL-ACC-331 · Proportional net reduction

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Only with a nonzero distribution total adjust working items. For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net. Otherwise use rounded net, one shared group and clear raw net. Round adjusted net at item net precision and assign old stored net less this rounded value at distributed precision. The grouping choice uses Accounts Settings.`round_row_wise_tax`. A zero denominator skips distribution and the applied recalculation.

**Conditions**

- Only with a nonzero distribution total adjust working items.
- For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net.
- Otherwise use rounded net, one shared group and clear raw net.

**Steps**

1. Only with a nonzero distribution total adjust working items.
2. For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net.
3. Otherwise use rounded net, one shared group and clear raw net.
4. Round adjusted net at item net precision and assign old stored net less this rounded value at distributed precision.
5. The grouping choice uses Accounts Settings.`round_row_wise_tax`.
6. A zero denominator skips distribution and the applied recalculation.

**Settings**

- Accounts Settings.`round_row_wise_tax` supplies the per-row rounding flag.

**Formula**

Adjusted net = selected net − document discount × selected net / distribution total.

**Evidence** [taxes_and_totals.py L1093–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1093-L1127) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [taxes_and_totals.py L1149–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1149-L1153) `calculate_taxes_and_totals.apply_discount_amount`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

---

<a id="e-ctl-acc-332"></a>

### E-CTL-ACC-332 · Discount carry

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

Run only for a nonzero distribution denominator after excluding cash or nontrade Grand Total discounts. For each distributed item round cumulative raw less cumulative rounded net at document net precision. Add nonzero residue to item net and cumulative rounded net, subtract it from the original calculated discount share and round item fields individually. Set net rate at its precision or zero for no billed quantity and convert net fields. Mark discount applied and rerun core calculation after the loop. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294). Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Conditions**

- Run only for a nonzero distribution denominator after excluding cash or nontrade Grand Total discounts.
- For each distributed item round cumulative raw less cumulative rounded net at document net precision.
- Set net rate at its precision or zero for no billed quantity and convert net fields.
- Mark discount applied and rerun core calculation after the loop.
- Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
- Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
- Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Steps**

1. Run only for a nonzero distribution denominator after excluding cash or nontrade Grand Total discounts.
2. For each distributed item round cumulative raw less cumulative rounded net at document net precision.
3. Add nonzero residue to item net and cumulative rounded net, subtract it from the original calculated discount share and round item fields individually.
4. Set net rate at its precision or zero for no billed quantity and convert net fields.
5. Mark discount applied and rerun core calculation after the loop.
6. Use billed quantity under [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294).
7. Add rejected units to accepted quantity only on stock-updating Purchase Invoice outside same-company internal supply when both rejected-material valuation and rejected billing are enabled.
8. Round each converted field before multiplication by the conversion rate and again at its own base precision.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` must enable valuation.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` must also enable billing.

**Formula**

Adjusted net rate = corrected item net / billed quantity when nonzero.

**Evidence** [taxes_and_totals.py L1120–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1120-L1151) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L309-L313) `calculate_taxes_and_totals.get_billed_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [taxes_and_totals.py L1086–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1086-L1110) `calculate_taxes_and_totals.apply_discount_amount`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

---

<a id="e-ctl-acc-333"></a>

### E-CTL-ACC-333 · Discount denominator

`calculation` · trigger `called-by:calculate_taxes_and_totals.apply_discount_amount` · applies to Transactions with items and taxes · confidence high

For Net Total or no charges use net total. Otherwise track Actual and On Item Quantity amounts. For rows referencing tracked taxes use the referenced amount for previous amount or its cumulative amount otherwise and apply the row percentage. Ignore other rows. Deduct tracked fixed contributions from the stored distribution total or fallback grand total. Negate tracked deductions. Omit valuation-only amounts from the running sum but keep their signed value and cumulative snapshot for later references.

**Conditions**

- For Net Total or no charges use net total.
- Otherwise track Actual and On Item Quantity amounts.
- For rows referencing tracked taxes use the referenced amount for previous amount or its cumulative amount otherwise and apply the row percentage.
- Omit valuation-only amounts from the running sum but keep their signed value and cumulative snapshot for later references.

**Steps**

1. For Net Total or no charges use net total.
2. Otherwise track Actual and On Item Quantity amounts.
3. For rows referencing tracked taxes use the referenced amount for previous amount or its cumulative amount otherwise and apply the row percentage.
4. Ignore other rows.
5. Deduct tracked fixed contributions from the stored distribution total or fallback grand total.
6. Negate tracked deductions.
7. Omit valuation-only amounts from the running sum but keep their signed value and cumulative snapshot for later references.

**Formula**

Denominator = distribution grand total − `total_actual_tax`. Dependent contribution = tracked basis × rate / 100.

**Evidence** [taxes_and_totals.py L1159–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1159-L1165) `calculate_taxes_and_totals.get_total_for_discount_amount`; [taxes_and_totals.py L1181–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1181-L1200) `calculate_taxes_and_totals.get_total_for_discount_amount`; [taxes_and_totals.py L1167–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1167-L1179) `calculate_taxes_and_totals.get_total_for_discount_amount.update_actual_tax_dict`

---

<a id="e-ctl-acc-334"></a>

### E-CTL-ACC-334 · Fixed contribution sign

`calculation` · trigger `called-by:calculate_taxes_and_totals.get_total_for_discount_amount` · applies to Transactions with items and taxes · confidence high

Negate a tracked contribution for Deduct. Exclude valuation-only amounts from the running sum but retain each signed amount and the resulting cumulative sum under its integer index for later references.

**Conditions**

- Negate a tracked contribution for Deduct.
- Exclude valuation-only amounts from the running sum but retain each signed amount and the resulting cumulative sum under its integer index for later references.

**Formula**

Running fixed contribution increases by signed nonvaluation tax only.

**Evidence** [taxes_and_totals.py L1167–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1167-L1179) `calculate_taxes_and_totals.get_total_for_discount_amount.update_actual_tax_dict`

---

<a id="e-ctl-acc-335"></a>

### E-CTL-ACC-335 · Invoice advance cap

`validation` · trigger `called-by:calculate_taxes_and_totals.calculate` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip cancelled invoices. Sum individually rounded allocations and round again at total advance precision. Clear write-off before testing if automatic write-off is enabled. Prefer rounded then grand total. For matching party and transaction currency subtract write-off at grand precision, otherwise subtract separately converted and rounded base write-off from converted total rounded at base grand precision. Calculate outstanding then write-off on success.

**Conditions**

- Skip cancelled invoices.
- Clear write-off before testing if automatic write-off is enabled.
- For matching party and transaction currency subtract write-off at grand precision, otherwise subtract separately converted and rounded base write-off from converted total rounded at base grand precision.
- Calculate outstanding then write-off on success.
- The cap applies only to a nonnegative invoice balance.

**Steps**

1. Skip cancelled invoices.
2. Sum individually rounded allocations and round again at total advance precision.
3. Clear write-off before testing if automatic write-off is enabled.
4. Prefer rounded then grand total.
5. For matching party and transaction currency subtract write-off at grand precision, otherwise subtract separately converted and rounded base write-off from converted total rounded at base grand precision.
6. Calculate outstanding then write-off on success.

**Refused when**

- For nonnegative invoice capacity reject advances above it with party currency and maximum.

**Edge cases**

- Skip cancelled invoices.
- For matching party and transaction currency subtract write-off at grand precision, otherwise subtract separately converted and rounded base write-off from converted total rounded at base grand precision.

**Evidence** [taxes_and_totals.py L1202–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1202-L1239) `calculate_taxes_and_totals.calculate_total_advance`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-336"></a>

### E-CTL-ACC-336 · Suppress outstanding

`state` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

Calculate sales payments first. Set outstanding to zero and stop for internal sales or purchase invoices or linked non-point-of-sale returns without `update_outstanding_for_self`. Other invoices proceed.

**Conditions**

- Set outstanding to zero and stop for internal sales or purchase invoices or linked non-point-of-sale returns without `update_outstanding_for_self`.

**Steps**

1. Calculate sales payments first.
2. Set outstanding to zero and stop for internal sales or purchase invoices or linked non-point-of-sale returns without `update_outstanding_for_self`.
3. Other invoices proceed.

**Edge cases**

- Set outstanding to zero and stop for internal sales or purchase invoices or linked non-point-of-sale returns without `update_outstanding_for_self`.

**Evidence** [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-337"></a>

### E-CTL-ACC-337 · Invoice amount due

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip internal invoices and linked non-POS returns without self-outstanding. Round grand total, advances and write-off and convert write-off. Prefer rounded then grand total independently in each currency. Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first. Round result at corresponding grand precision. Round write-off at source precision before conversion and at base precision after conversion.

**Conditions**

- Skip internal invoices and linked non-POS returns without self-outstanding.
- Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first.
- Round write-off at source precision before conversion and at base precision after conversion.

**Steps**

1. Skip internal invoices and linked non-POS returns without self-outstanding.
2. Round grand total, advances and write-off and convert write-off.
3. Prefer rounded then grand total independently in each currency.
4. Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first.
5. Round result at corresponding grand precision.
6. Round write-off at source precision before conversion and at base precision after conversion.

**Formula**

Due = selected total − `total_advance` − selected write-off.

**Evidence** [taxes_and_totals.py L1270–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1270-L1288) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-338"></a>

### E-CTL-ACC-338 · Outstanding after tender

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip internal invoices and linked non-POS returns without self-outstanding. For unconsolidated point-of-sale Sales Invoice returns adjust payment mode then recalculate payments. Round paid amount. Only nonreturn sales calculate change. Select payment and change in invoice currency when party currency matches or base currency otherwise.

**Conditions**

- Skip internal invoices and linked non-POS returns without self-outstanding.
- For unconsolidated point-of-sale Sales Invoice returns adjust payment mode then recalculate payments.
- Only nonreturn sales calculate change.
- Select payment and change in invoice currency when party currency matches or base currency otherwise.

**Steps**

1. Skip internal invoices and linked non-POS returns without self-outstanding.
2. For unconsolidated point-of-sale Sales Invoice returns adjust payment mode then recalculate payments.
3. Round paid amount.
4. Only nonreturn sales calculate change.
5. Select payment and change in invoice currency when party currency matches or base currency otherwise.

**Formula**

`outstanding_amount` = round(total due − paid amount + applicable change, outstanding precision).

**Evidence** [taxes_and_totals.py L1290–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1290-L1319) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`, `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-339"></a>

### E-CTL-ACC-339 · Consolidated write-off

`state` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice · confidence high

Only for consolidated point-of-sale Sales Invoice with profile enable automatic write-off when the profile limit is nonzero and absolute outstanding does not exceed it. Otherwise retain the existing flag.

**Conditions**

- Only for consolidated point-of-sale Sales Invoice with profile enable automatic write-off when the profile limit is nonzero and absolute outstanding does not exceed it.
- Otherwise retain the existing flag.

**Settings**

- POS Profile.`write_off_limit` bounds automatic settlement.

**Edge cases**

- Otherwise retain the existing flag.

**Evidence** [taxes_and_totals.py L1321–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1321-L1331) `calculate_taxes_and_totals.calculate_outstanding_amount`

---

<a id="e-ctl-acc-340"></a>

### E-CTL-ACC-340 · Sales payments

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_outstanding_amount` · applies to Sales Invoice · confidence high

Sum numeric payments and their unrounded conversions only for point-of-sale. Otherwise clear rows unless returning and start totals at zero. When redeeming nonzero loyalty value add it to base and its quotient by conversion rate to transaction payment. Round final sums at their own payment precisions. On each point-of-sale payment store both the numeric tender amount and its unrounded converted base amount.

**Conditions**

- Sum numeric payments and their unrounded conversions only for point-of-sale.
- Otherwise clear rows unless returning and start totals at zero.
- When redeeming nonzero loyalty value add it to base and its quotient by conversion rate to transaction payment.
- On each point-of-sale payment store both the numeric tender amount and its unrounded converted base amount.

**Steps**

1. Sum numeric payments and their unrounded conversions only for point-of-sale.
2. Otherwise clear rows unless returning and start totals at zero.
3. When redeeming nonzero loyalty value add it to base and its quotient by conversion rate to transaction payment.
4. Round final sums at their own payment precisions.
5. On each point-of-sale payment store both the numeric tender amount and its unrounded converted base amount.

**Formula**

`paid_amount` = sum of eligible payments + eligible `loyalty_amount` / `conversion_rate`. Base paid = sum of converted payments + eligible loyalty.

**Evidence** [taxes_and_totals.py L1333–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1333-L1350) `calculate_taxes_and_totals.calculate_paid_amount`

---

<a id="e-ctl-acc-341"></a>

### E-CTL-ACC-341 · Cash change

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_outstanding_amount` · applies to Sales Invoice · confidence high

Preserve change when `keep_change_amount` and a Cash row coexist. Otherwise reset both sides. Only for nonreturn Sales Invoice with Cash and transaction payment above nonzero rounded or fallback grand total compute each currency's change separately.

**Conditions**

- Preserve change when `keep_change_amount` and a Cash row coexist.
- Otherwise reset both sides.
- Only for nonreturn Sales Invoice with Cash and transaction payment above nonzero rounded or fallback grand total compute each currency's change separately.

**Steps**

1. Preserve change when `keep_change_amount` and a Cash row coexist.
2. Otherwise reset both sides.
3. Only for nonreturn Sales Invoice with Cash and transaction payment above nonzero rounded or fallback grand total compute each currency's change separately.

**Edge cases**

- Preserve change when `keep_change_amount` and a Cash row coexist.
- Otherwise reset both sides.
- Only for nonreturn Sales Invoice with Cash and transaction payment above nonzero rounded or fallback grand total compute each currency's change separately.

**Formula**

Change = round(payment − corresponding rounded or grand total, change field precision).

**Evidence** [taxes_and_totals.py L1352–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1352-L1373) `calculate_taxes_and_totals.calculate_change_amount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-342"></a>

### E-CTL-ACC-342 · Automatic write-off

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

Only with `write_off_outstanding_amount_automatically` set, round outstanding directly to write-off precision. Convert at base write-off precision then recalculate outstanding. There is no preliminary party-currency conversion.

**Conditions**

- Only with `write_off_outstanding_amount_automatically` set, round outstanding directly to write-off precision.

**Steps**

1. Only with `write_off_outstanding_amount_automatically` set, round outstanding directly to write-off precision.
2. Convert at base write-off precision then recalculate outstanding.
3. There is no preliminary party-currency conversion.

**Formula**

`base_write_off_amount` = round(`write_off_amount` × `conversion_rate`, base write-off precision).

**Evidence** [taxes_and_totals.py L1375–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1375-L1385) `calculate_taxes_and_totals.calculate_write_off_amount`

---

<a id="e-ctl-acc-343"></a>

### E-CTL-ACC-343 · Excess refund replacement

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_outstanding_amount` · applies to Sales Invoice · confidence high

Run only on nonconsolidated point-of-sale Sales Invoice returns after excluding internal transfers. Divide advances by conversion rate when party and invoice currencies differ. From rounded or fallback grand total subtract those advances and write-off. Round payable and then payable less summed tenders at grand precision. Leave payments unchanged for a nonpositive gap. For a positive gap on a linked return with exactly one nonzero tender set that row to the full payable. For other positive gaps replace all rows with a single full default profile payment if available, otherwise keep them. Recompute paid amounts after the check.

**Conditions**

- Run only on nonconsolidated point-of-sale Sales Invoice returns after excluding internal transfers.
- Divide advances by conversion rate when party and invoice currencies differ.
- Leave payments unchanged for a nonpositive gap.
- For a positive gap on a linked return with exactly one nonzero tender set that row to the full payable.
- For other positive gaps replace all rows with a single full default profile payment if available, otherwise keep them.
- Recompute paid amounts after the check.

**Steps**

1. Run only on nonconsolidated point-of-sale Sales Invoice returns after excluding internal transfers.
2. Divide advances by conversion rate when party and invoice currencies differ.
3. From rounded or fallback grand total subtract those advances and write-off.
4. Round payable and then payable less summed tenders at grand precision.
5. Leave payments unchanged for a nonpositive gap.
6. For a positive gap on a linked return with exactly one nonzero tender set that row to the full payable.
7. For other positive gaps replace all rows with a single full default profile payment if available, otherwise keep them.
8. Recompute paid amounts after the check.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Formula**

Payable = (rounded total or grand total) − converted advance − write-off.

**Evidence** [taxes_and_totals.py L1390–1428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1390-L1428) `calculate_taxes_and_totals.set_total_amount_to_default_mop`; [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [taxes_and_totals.py L1290–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1290-L1319) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1333–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1333-L1350) `calculate_taxes_and_totals.calculate_paid_amount`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-344"></a>

### E-CTL-ACC-344 · Tax display

`defaulting` · trigger `called-by:calculate_taxes_and_totals.calculate` · applies to Transactions with taxes · confidence high

Set `other_charges_calculation` to the rendered breakdown or no result without taxes. Preserve distinct nonvaluation descriptions in first occurrence order. Under temporary company context create item and taxable amount headers then description columns, build and round data then run regional updates. Render with document, rows, headers and account descriptions.

**Conditions**

- Set `other_charges_calculation` to the rendered breakdown or no result without taxes.
- Preserve distinct nonvaluation descriptions in first occurrence order.
- Render with document, rows, headers and account descriptions.

**Steps**

1. Set `other_charges_calculation` to the rendered breakdown or no result without taxes.
2. Preserve distinct nonvaluation descriptions in first occurrence order.
3. Under temporary company context create item and taxable amount headers then description columns, build and round data then run regional updates.
4. Render with document, rows, headers and account descriptions.

**Edge cases**

- Set `other_charges_calculation` to the rendered breakdown or no result without taxes.
- Preserve distinct nonvaluation descriptions in first occurrence order.

**Evidence** [taxes_and_totals.py L1387–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1387-L1388) `calculate_taxes_and_totals.set_item_wise_tax_breakup`; [taxes_and_totals.py L1457–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1457-L1483) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1507–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1507-L1508) `get_itemised_tax_breakup_header`

---

<a id="e-ctl-acc-345"></a>

### E-CTL-ACC-345 · Regional rounding accounts

`integration` · trigger `api:erpnext.controllers.taxes_and_totals.get_round_off_applicable_accounts` · applies to Transactions with taxes · confidence high

Temporarily set company context and forward company, `account_list` and optional document to the regional selector. The base selector returns no accounts.

**Conditions**

- The base selector returns no accounts.

**Edge cases**

- The base selector returns no accounts.

**Evidence** [taxes_and_totals.py L1487–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1492) `get_round_off_applicable_accounts`; [taxes_and_totals.py L1496–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1496-L1497) `get_regional_round_off_accounts`

---

<a id="e-ctl-acc-346"></a>

### E-CTL-ACC-346 · Italian tax breakdown

`calculation` · trigger `called-by:get_itemised_tax_breakup_html` · applies to Italian transactions with taxes · confidence high

During totals calculation request the breakdown only with items and the `other_charges_calculation` field. Without taxes or on Purchase Invoice skip the Italian update. Ignore missing item or tax links and valuation-only charges. Group by item code or fallback name and tax description, retaining only the first rate per description. Look up by item code alone, defaulting the rate sum to zero. Store the sum at rate precision but compute tax using the unrounded sum at net amount precision. Round net plus stored tax at total precision.

**Conditions**

- During totals calculation request the breakdown only with items and the `other_charges_calculation` field.
- Without taxes or on Purchase Invoice skip the Italian update.
- Ignore missing item or tax links and valuation-only charges.
- Group by item code or fallback name and tax description, retaining only the first rate per description.
- Look up by item code alone, defaulting the rate sum to zero.
- Store the sum at rate precision but compute tax using the unrounded sum at net amount precision.
- Round net plus stored tax at total precision.

**Steps**

1. During totals calculation request the breakdown only with items and the `other_charges_calculation` field.
2. Without taxes or on Purchase Invoice skip the Italian update.
3. Ignore missing item or tax links and valuation-only charges.
4. Group by item code or fallback name and tax description, retaining only the first rate per description.
5. Look up by item code alone, defaulting the rate sum to zero.
6. Store the sum at rate precision but compute tax using the unrounded sum at net amount precision.
7. Round net plus stored tax at total precision.

**Formula**

`tax_amount` = round(`net_amount` × summed rate / 100, net amount precision).

**Evidence** [taxes_and_totals.py L1501–1503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1501-L1503) `update_itemised_tax_data`; [hooks.py L720–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L720-L728) `<module>`; [utils.py L14–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L14-L30) `update_itemised_tax_data`; [taxes_and_totals.py L1512–1519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1512-L1519) `get_itemised_tax_breakup_data`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`; [taxes_and_totals.py L1387–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1387-L1388) `calculate_taxes_and_totals.set_item_wise_tax_breakup`; [taxes_and_totals.py L1457–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1457-L1483) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1507–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1507-L1508) `get_itemised_tax_breakup_header`; [taxes_and_totals.py L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L71) `calculate_taxes_and_totals.calculate`

---

<a id="e-ctl-acc-347"></a>

### E-CTL-ACC-347 · Gulf tax breakdown

`calculation` · trigger `called-by:get_itemised_tax_breakup_html` · applies to Transactions with taxes · confidence high

During totals calculation request the breakdown only with items and the `other_charges_calculation` field. For Saudi Arabia and the United Arab Emirates skip the breakdown without taxes, and skip the item update without items or first-row `tax_rate` metadata. Ignore missing item or tax links and valuation-only charges. Group by item code or fallback name and tax description, retaining only the first rate per description. For each item key sum rates individually rounded at rate precision and sum their separately rounded taxes on this row’s net at tax precision. Treat only a Sales Invoice with customer address country different from company country as an export. Alert for a missing sales invoice customer address with zero total charges. Only for zero summed rate or an already zero-rated row set `is_zero_rated` from export or the Item flag. Round summed rate, tax and net plus stored tax at their respective precisions.

**Conditions**

- During totals calculation request the breakdown only with items and the `other_charges_calculation` field.
- For Saudi Arabia and the United Arab Emirates skip the breakdown without taxes, and skip the item update without items or first-row `tax_rate` metadata.
- Ignore missing item or tax links and valuation-only charges.
- Group by item code or fallback name and tax description, retaining only the first rate per description.
- For each item key sum rates individually rounded at rate precision and sum their separately rounded taxes on this row’s net at tax precision.
- Treat only a Sales Invoice with customer address country different from company country as an export.
- Alert for a missing sales invoice customer address with zero total charges.
- Only for zero summed rate or an already zero-rated row set `is_zero_rated` from export or the Item flag.
- Round summed rate, tax and net plus stored tax at their respective precisions.

**Steps**

1. During totals calculation request the breakdown only with items and the `other_charges_calculation` field.
2. For Saudi Arabia and the United Arab Emirates skip the breakdown without taxes, and skip the item update without items or first-row `tax_rate` metadata.
3. Ignore missing item or tax links and valuation-only charges.
4. Group by item code or fallback name and tax description, retaining only the first rate per description.
5. For each item key sum rates individually rounded at rate precision and sum their separately rounded taxes on this row’s net at tax precision.
6. Treat only a Sales Invoice with customer address country different from company country as an export.
7. Alert for a missing sales invoice customer address with zero total charges.
8. Only for zero summed rate or an already zero-rated row set `is_zero_rated` from export or the Item flag.
9. Round summed rate, tax and net plus stored tax at their respective precisions.

**Formula**

Tax = sum of round(`net_amount` × rounded rate / 100, tax precision).

**Evidence** [taxes_and_totals.py L1501–1503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1501-L1503) `update_itemised_tax_data`; [hooks.py L720–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L720-L726) `<module>`; [utils.py L9–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L9-L57) `update_itemised_tax_data`; [taxes_and_totals.py L1512–1519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1512-L1519) `get_itemised_tax_breakup_data`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`; [taxes_and_totals.py L1387–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1387-L1388) `calculate_taxes_and_totals.set_item_wise_tax_breakup`; [taxes_and_totals.py L1457–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1457-L1483) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1507–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1507-L1508) `get_itemised_tax_breakup_header`; [taxes_and_totals.py L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L71) `calculate_taxes_and_totals.calculate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-348"></a>

### E-CTL-ACC-348 · Itemized display groups

`calculation` · trigger `called-by:get_itemised_tax_breakup_html` · applies to Transactions with taxes · confidence high

Skip incomplete pairs and Valuation. Group temporary details by item code or name then description, retaining first rate. Add rounded detail amounts directly but divide taxable amounts by conversion rate defaulting to unity before rounding, both at tax precision. If requested retain account head. Emit one row per item using the first tax group's taxable amount.

**Conditions**

- Skip incomplete pairs and Valuation.
- Add rounded detail amounts directly but divide taxable amounts by conversion rate defaulting to unity before rounding, both at tax precision.
- If requested retain account head.

**Steps**

1. Skip incomplete pairs and Valuation.
2. Group temporary details by item code or name then description, retaining first rate.
3. Add rounded detail amounts directly but divide taxable amounts by conversion rate defaulting to unity before rounding, both at tax precision.
4. If requested retain account head.
5. Emit one row per item using the first tax group's taxable amount.

**Edge cases**

- Skip incomplete pairs and Valuation.

**Formula**

Taxable column = sum of round(detail taxable amount / effective conversion rate, tax precision) for the first description.

**Evidence** [taxes_and_totals.py L1512–1519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1512-L1519) `get_itemised_tax_breakup_data`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`

---

<a id="e-ctl-acc-349"></a>

### E-CTL-ACC-349 · Display rounding

`calculation` · trigger `called-by:get_itemised_tax_breakup_html` · applies to Transactions with taxes · confidence high

Round nested mapping `tax_amount` values only when floating point. Leave other values and nonmapping cells alone.

**Conditions**

- Round nested mapping `tax_amount` values only when floating point.

**Formula**

Displayed tax = `tax_amount` rounded to supplied precision.

**Evidence** [taxes_and_totals.py L1562–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1562-L1567) `get_rounded_tax_amount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-350"></a>

### E-CTL-ACC-350 · Expose row rounding

`defaulting` · trigger `api:erpnext.controllers.taxes_and_totals.get_rounding_tax_settings` · applies to Transactions with taxes · confidence high

Return the single Accounts Settings value `round_row_wise_tax` to the caller.

**Conditions**

- Return the single Accounts Settings value `round_row_wise_tax` to the caller.

**Settings**

- Accounts Settings.`round_row_wise_tax` selects per-item rounding.

**Edge cases**

- Return the single Accounts Settings value `round_row_wise_tax` to the caller.

**Evidence** [taxes_and_totals.py L1571–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1571-L1572) `get_rounding_tax_settings`

---

<a id="e-ctl-acc-351"></a>

### E-CTL-ACC-351 · Persist item tax detail

`state` · trigger `on_update` · applies to Transactions with taxes · confidence high

Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names. Assign each new identity then bulk insert Item Wise Tax Detail records. Clear the update flag only after insertion.

**Conditions**

- Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names.
- Clear the update flag only after insertion.

**Steps**

1. Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names.
2. Assign each new identity then bulk insert Item Wise Tax Detail records.
3. Clear the update flag only after insertion.

**Evidence** [taxes_and_totals.py L1583–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1583-L1605) `process_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

---

<a id="e-ctl-acc-352"></a>

### E-CTL-ACC-352 · Landed account currency

`defaulting` · trigger `validate` · applies to Landed Cost Voucher, Documents with additional costs · confidence high

Use taxes for Landed Cost Voucher and `additional_costs` otherwise. Fill missing account currency from cached expense account then company currency. Resolve rates next and convert amounts last.

**Conditions**

- Use taxes for Landed Cost Voucher and `additional_costs` otherwise.
- Fill missing account currency from cached expense account then company currency.

**Steps**

1. Use taxes for Landed Cost Voucher and `additional_costs` otherwise.
2. Fill missing account currency from cached expense account then company currency.
3. Resolve rates next and convert amounts last.

**Edge cases**

- Use taxes for Landed Cost Voucher and `additional_costs` otherwise.
- Fill missing account currency from cached expense account then company currency.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Evidence** [taxes_and_totals.py L1609–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1609-L1614) `init_landed_taxes_and_totals.__init__`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`

---

<a id="e-ctl-acc-353"></a>

### E-CTL-ACC-353 · Landed exchange rate

`validation` · trigger `called-by:init_landed_taxes_and_totals.__init__` · applies to Landed Cost Voucher, Documents with additional costs · confidence high

Force unity for company currency. Preserve populated foreign rates, otherwise fetch by posting date, expense account, account currency and company.

**Conditions**

- Force unity for company currency.
- Preserve populated foreign rates, otherwise fetch by posting date, expense account, account currency and company.

**Refused when**

- If the result is still falsy request a rate for that row.

**Edge cases**

- Preserve populated foreign rates, otherwise fetch by posting date, expense account, account currency and company.

**Evidence** [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`

---

<a id="e-ctl-acc-354"></a>

### E-CTL-ACC-354 · Landed conversion

`calculation` · trigger `called-by:init_landed_taxes_and_totals.__init__` · applies to Landed Cost Voucher, Documents with additional costs · confidence high

Round each transaction amount at its own precision before conversion. Round each base amount at the corresponding base precision.

**Conditions**

- Round each transaction amount at its own precision before conversion.

**Steps**

1. Round each transaction amount at its own precision before conversion.
2. Round each base amount at the corresponding base precision.

**Formula**

`base_amount` = round(rounded amount × `exchange_rate`, `base_amount` precision).

**Evidence** [taxes_and_totals.py L1639–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1639-L1642) `init_landed_taxes_and_totals.set_amounts_in_company_currency`

---

<a id="e-ctl-acc-355"></a>

### E-CTL-ACC-355 · Tax grid controls

`defaulting` · trigger `client` · applies to Forms with tax rows · confidence high

On sales or purchase tax grid render, expanded form render or charge type change require and enable only `tax_amount` for Actual and only rate otherwise. Validate on changes to reference, rate, tax amount and type. During form validation remove both blanket mandatory flags when the taxes field exists.

**Conditions**

- On sales or purchase tax grid render, expanded form render or charge type change require and enable only `tax_amount` for Actual and only rate otherwise.
- Validate on changes to reference, rate, tax amount and type.
- During form validation remove both blanket mandatory flags when the taxes field exists.

**Steps**

1. On sales or purchase tax grid render, expanded form render or charge type change require and enable only `tax_amount` for Actual and only rate otherwise.
2. Validate on changes to reference, rate, tax amount and type.
3. During form validation remove both blanket mandatory flags when the taxes field exists.

**Edge cases**

- On sales or purchase tax grid render, expanded form render or charge type change require and enable only `tax_amount` for Actual and only rate otherwise.

**Evidence** [accounts.js L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L8-L22) `erpnext.accounts.taxes.setup_tax_validations`; [accounts.js L52–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L52-L79) `erpnext.accounts.taxes.setup_tax_validations`; [accounts.js L158–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L158-L176) `erpnext.accounts.taxes.setup_tax_filters`

---

<a id="e-ctl-acc-356"></a>

### E-CTL-ACC-356 · Tax link filters

`defaulting` · trigger `client` · applies to Forms with tax rows · confidence high

When taxes exist at load restrict account search to company Tax and Chargeable types plus Expense Account for sales or Income Account and Expenses Included In Valuation for other tables. Restrict cost centers to company leaves.

**Conditions**

- When taxes exist at load restrict account search to company Tax and Chargeable types plus Expense Account for sales or Income Account and Expenses Included In Valuation for other tables.

**Evidence** [accounts.js L23–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L23-L51) `erpnext.accounts.taxes.setup_tax_validations`

---

<a id="e-ctl-acc-357"></a>

### E-CTL-ACC-357 · Browser charge references

`validation` · trigger `client` · applies to Forms with tax rows · confidence high

Default a missing description from the account dropping the last spaced-hyphen segment. On failure invalidate and refresh taxes before raising. Only enter dependent validation for a populated reference, so the inner missing-reference branch cannot run.

**Conditions**

- Default a missing description from the account dropping the last spaced-hyphen segment.
- On failure invalidate and refresh taxes before raising.
- Only enter dependent validation for a populated reference, so the inner missing-reference branch cannot run.

**Steps**

1. Default a missing description from the account dropping the last spaced-hyphen segment.
2. On failure invalidate and refresh taxes before raising.
3. Only enter dependent validation for a populated reference, so the inner missing-reference branch cannot run.

**Refused when**

- Without charge type but with reference, rate or amount clear all three and request type.
- Clear and reject a reference on Actual, On Net Total or On Paid Amount.
- For either previous-row type with reference on first row clear type and reject dependency.
- Clear and reject references to current or later indices.

**Edge cases**

- Default a missing description from the account dropping the last spaced-hyphen segment.
- Only enter dependent validation for a populated reference, so the inner missing-reference branch cannot run.

**Evidence** [accounts.js L81–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L81-L128) `erpnext.accounts.taxes.validate_taxes_and_charges`

---

<a id="e-ctl-acc-358"></a>

### E-CTL-ACC-358 · Account selection

`defaulting` · trigger `client` · applies to Forms with tax rows · confidence high

Ignore submitted rows. On selecting an account without a charge type warn and clear the account. Otherwise for a nonempty account fetch `get_tax_rate` and copy account name into description, also setting rate to returned tax rate or zero except on Actual.

**Conditions**

- Ignore submitted rows.
- On selecting an account without a charge type warn and clear the account.
- Otherwise for a nonempty account fetch `get_tax_rate` and copy account name into description, also setting rate to returned tax rate or zero except on Actual.

**Steps**

1. Ignore submitted rows.
2. On selecting an account without a charge type warn and clear the account.
3. Otherwise for a nonempty account fetch `get_tax_rate` and copy account name into description, also setting rate to returned tax rate or zero except on Actual.

**Edge cases**

- On selecting an account without a charge type warn and clear the account.
- Otherwise for a nonempty account fetch `get_tax_rate` and copy account name into description, also setting rate to returned tax rate or zero except on Actual.

**Evidence** [accounts.js L130–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L130-L157) `erpnext.accounts.taxes.setup_tax_filters`

---

<a id="e-ctl-acc-359"></a>

### E-CTL-ACC-359 · Browser inclusive switch

`validation` · trigger `client` · applies to Forms with tax rows · confidence high

On inclusion change validate charge then inclusion. On any failure clear and refresh the inclusion flag and propagate the error. For enabled inclusion check Actual first, then previous amount dependency, then previous total with form, then valuation. The previous-total branch with a form bypasses the final category test.

**Conditions**

- On inclusion change validate charge then inclusion.
- On any failure clear and refresh the inclusion flag and propagate the error.
- For enabled inclusion check Actual first, then previous amount dependency, then previous total with form, then valuation.
- The previous-total branch with a form bypasses the final category test.

**Steps**

1. On inclusion change validate charge then inclusion.
2. On any failure clear and refresh the inclusion flag and propagate the error.
3. For enabled inclusion check Actual first, then previous amount dependency, then previous total with form, then valuation.
4. The previous-total branch with a form bypasses the final category test.

**Refused when**

- Reject fixed inclusive tax and identify the row.
- For previous amount with form reject an exclusive referenced tax.
- For previous total with form reject any exclusive tax through the reference and show the required range.
- Reject Valuation if the category branch is reached.

**Evidence** [accounts.js L177–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L177-L230) `erpnext.accounts.taxes.setup_tax_filters`

---

<a id="e-ctl-acc-360"></a>

### E-CTL-ACC-360 · Refresh advances

`automation` · trigger `client` · applies to Forms with advances · confidence high

When either automatic allocation or allocated-only choice changes trigger `fetch_advances`. Only with `allocate_advances_automatically` enabled request `set_advances` on the document and refresh the advances field on completion.

**Conditions**

- When either automatic allocation or allocated-only choice changes trigger `fetch_advances`.
- Only with `allocate_advances_automatically` enabled request `set_advances` on the document and refresh the advances field on completion.

**Evidence** [accounts.js L233–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L233-L257) `erpnext.accounts.payment_triggers.validate_inclusive_tax`

---
