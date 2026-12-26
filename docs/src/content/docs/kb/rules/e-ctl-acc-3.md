---
title: "E-CTL-ACC: rules 244 to 364"
description: "Rule catalogue for Accounts controller and tax totals, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

On an existing row, a unit change means a supplied `uom` that differs from the row's `uom`; a factor change means a supplied `conversion_factor` that is non-zero and differs from the stored one. The factor compared is the normalised one of [E-CTL-ACC-244](/kb/rules/e-ctl-acc-3/#e-ctl-acc-244), so a stored factor that disagrees with it (for example a missing one) counts as a change. A change is refused for a row with a kept stock reservation, and after that for a Sales Order row with a non-zero `delivered_qty` or a Purchase Order row with a non-zero `received_qty`. New rows are not tested.

**Conditions**

- The row already exists and has at least one changed value.
- The unit or the factor differs.

**Refused when**

- For retained reservations require release before changing units or factor.
- After partial delivery or receipt reject either change with row and item.

**Edge cases**

- When neither unit nor factor changes, nothing is refused.
- Quotations are refused only through the reservation test, which they never meet.

**Evidence** [accounts_controller.py L5129–5154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5129-L5154) `update_child_qty_rate.validate_uom_unchanged_after_fulfilment`; [accounts_controller.py L5249–5249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5249-L5249) `update_child_qty_rate`; [accounts_controller.py L5289–5291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5289-L5291) `update_child_qty_rate`

---

<a id="e-ctl-acc-246"></a>

### E-CTL-ACC-246 · Legacy supply changes

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order · confidence high

For a subcontracted Purchase Order in the old subcontracting flow, the raw material rows are rebuilt only when some row quantity changed, a row was added or removed, or some conversion factor changed; a rate-only edit leaves them alone. If a rebuild is due and any supplied-item row already has a non-zero `supplied_qty`, `consumed_qty` or `returned_qty`, the whole edit is refused.

**Conditions**

- The parent is a subcontracted Purchase Order with `is_old_subcontracting_flow` set.

**Refused when**

- If rebuilding and any supplied row has supplied, consumed or returned quantity, refuse because processing has begun.

**Evidence** [accounts_controller.py L5156–5172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5156-L5172) `update_child_qty_rate.should_update_supplied_items`; [accounts_controller.py L5428–5433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5428-L5433) `update_child_qty_rate`

---

<a id="e-ctl-acc-247"></a>

### E-CTL-ACC-247 · New subcontracted output

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

On a subcontracted Sales Order or Purchase Order that is not in the old subcontracting flow, every new row must name a finished good in `fg_item`. That item must have `is_sub_contracted_item` set and must have a default bill of materials; the tests run in that order. Existing rows are not rechecked for these three conditions.

**Conditions**

- The parent is a Sales Order or Purchase Order with `is_subcontracted` set and `is_old_subcontracting_flow` not set.
- The row is new.

**Refused when**

- Identify a service row missing finished goods.
- Reject a finished item lacking `is_sub_contracted_item`.
- Reject a finished item lacking a default bill of materials.

**Evidence** [accounts_controller.py L5174–5188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5174-L5188) `update_child_qty_rate.validate_fg_item_for_subcontracting`; [accounts_controller.py L5296–5301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5296-L5301) `update_child_qty_rate`

---

<a id="e-ctl-acc-248"></a>

### E-CTL-ACC-248 · Finished quantity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

On a subcontracted order outside the old flow, every processed row (new, or changed) must supply a non-empty, non-zero `fg_item_qty`; otherwise the edit is refused. The accepted value is converted to a number and stored in `fg_item_qty`. The finished good `fg_item` is written only on new rows, so it cannot be changed on an existing row.

**Conditions**

- The parent is a Sales Order or Purchase Order with `is_subcontracted` set and `is_old_subcontracting_flow` not set.

**Refused when**

- Reject a falsy finished quantity and identify the finished item.

**Edge cases**

- A negative finished quantity passes this test.
- The refusal message reads `fg_item` from the incoming row, so an existing row sent without `fg_item` and without a quantity fails on the missing key instead of showing the message.
- Rows skipped as unchanged are not tested.

**Evidence** [accounts_controller.py L5190–5191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5190-L5191) `update_child_qty_rate.validate_fg_item_for_subcontracting`; [accounts_controller.py L5296–5305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5296-L5305) `update_child_qty_rate`; [accounts_controller.py L5278–5287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5278-L5287) `update_child_qty_rate`

---

<a id="e-ctl-acc-249"></a>

### E-CTL-ACC-249 · Order edit preflight

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The Update Items call receives the parent type and name, the proposed rows as JSON text in `trans_items`, and the child table field name `child_docname` (default items). Before any change it remembers whether the parent carries mapped discounts and which blanket orders its rows reference, then checks in this order: write permission, parent status, that every supplied `docname` belongs to the parent, that existing rows keep their item, item eligibility of new rows, blanket order capacity ([E-CTL-ACC-226](/kb/rules/e-ctl-acc-2/#e-ctl-acc-226)) and changed units ([E-CTL-ACC-225](/kb/rules/e-ctl-acc-2/#e-ctl-acc-225)). For a Sales Order it also captures the current packed items and the projects named on the order and its rows. Rows omitted from the payload are then deleted ([E-CTL-ACC-230](/kb/rules/e-ctl-acc-2/#e-ctl-acc-230) and [E-CTL-ACC-231](/kb/rules/e-ctl-acc-2/#e-ctl-acc-231)) before any row is updated or added.

**Steps**

1. Parse the rows and load the parent.
2. Run the permission, status, membership, item, blanket and unit checks in the stated order.
3. Capture packed items and projects (Sales Order), quoted requests (Supplier Quotation) and ordered quantities (both quotation types).
4. Delete omitted rows.
5. Process the incoming rows one by one in payload order.

**Edge cases**

- The set of rows that keep a stock reservation is computed right after the write check and reused by the later tests.

**Evidence** [accounts_controller.py L4938–4944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4938-L4944) `update_child_qty_rate`; [accounts_controller.py L5193–5232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5193-L5232) `update_child_qty_rate`

---

<a id="e-ctl-acc-250"></a>

### E-CTL-ACC-250 · Prepare edit rows

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

An incoming row with no `item_code` is skipped entirely. A row with no `docname` marks the edit as structural and is built as a fresh child from item and parent defaults ([E-CTL-ACC-217](/kb/rules/e-ctl-acc-2/#e-ctl-acc-217)). A row with a `docname` loads the stored child, and its requested conversion factor is first replaced by the effective one ([E-CTL-ACC-244](/kb/rules/e-ctl-acc-3/#e-ctl-acc-244)).

**Edge cases**

- A skipped row that does carry a `docname` still counts as present, so the stored row is neither updated nor deleted.

**Evidence** [accounts_controller.py L5234–5249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5234-L5249) `update_child_qty_rate`; [accounts_controller.py L5043–5045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5043-L5045) `update_child_qty_rate.get_new_child_item`; [accounts_controller.py L4865–4870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4865-L4870) `validate_and_delete_children`

---

<a id="e-ctl-acc-251"></a>

### E-CTL-ACC-251 · Skip unchanged rows

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

An existing row is left completely untouched when its numeric `rate`, `qty`, `fg_item_qty` and `conversion_factor`, its `uom`, its `description` and its date all equal the incoming values. The date is `delivery_date` for a Sales Order and `schedule_date` for a Purchase Order, and counts as equal only when both stored and incoming dates exist. For quotations the date test never succeeds, so every existing quotation row is rewritten and revalidated.

**Conditions**

- The row has a `docname` and an `item_code`.

**Edge cases**

- A skipped row is not tested against the zero-quantity, fulfilment, reservation, billed-amount or quotation floors.
- A payload that omits `uom` or `description` differs from a stored value, so the row is processed.

**Evidence** [accounts_controller.py L5251–5287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5251-L5287) `update_child_qty_rate`; [accounts_controller.py L5237–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5237-L5239) `update_child_qty_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-252"></a>

### E-CTL-ACC-252 · Unit-price row edits

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Each new or changed row passes the quantity and rate tests ([E-CTL-ACC-240](/kb/rules/e-ctl-acc-2/#e-ctl-acc-240) to [E-CTL-ACC-242](/kb/rules/e-ctl-acc-2/#e-ctl-acc-242) and [E-CTL-ACC-445](/kb/rules/e-ctl-acc-4/#e-ctl-acc-445)); existing rows additionally pass the unit lock ([E-CTL-ACC-245](/kb/rules/e-ctl-acc-3/#e-ctl-acc-245)). The row then takes the incoming quantity as a number and the incoming description. If the numeric rate differs from the row's rate, the row's new quantity is zero and the parent type allows zero quantity, the edit is refused as a change to a unit-price rate.

**Conditions**

- The row is new or changed.

**Refused when**

- Disallow rate changes for zero-quantity rows where zero is allowed and explain unit pricing.

**Edge cases**

- A new row has no stored rate yet, so adding a zero-quantity order row with a non-zero rate is refused by the same test.
- Quotations never allow zero quantity, so this refusal cannot occur there.
- The quantity-changed flag is set when the stored numeric quantity differs from the incoming one, including a new row with non-zero quantity.

**Evidence** [accounts_controller.py L5289–5295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5289-L5295) `update_child_qty_rate`; [accounts_controller.py L5307–5315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5307-L5315) `update_child_qty_rate`; [accounts_controller.py L5047–5052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5047-L5052) `update_child_qty_rate.is_allowed_zero_qty`

---

<a id="e-ctl-acc-253"></a>

### E-CTL-ACC-253 · Billed order floor

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The incoming rate is rounded at the row's `rate` precision and the incoming quantity at its `qty` precision, each precision defaulting to 2. On a Sales Order or Purchase Order, the edit is refused when `billed_amt` rounded at rate precision exceeds rounded rate times rounded quantity (rounded again at rate precision) and the rounded rate is above zero. Otherwise the rounded rate is stored. A zero or negative rate is stored even if the amount falls below what was billed, and quotations have no billed test.

**Conditions**

- The row is new or changed.

**Refused when**

- The billed amount of an order row exceeds its new amount at a positive rate: the message names the row and item.

**Edge cases**

- Lowering only the quantity below the billed value is refused by the same test.

**Evidence** [accounts_controller.py L5309–5311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5309-L5311) `update_child_qty_rate`; [accounts_controller.py L5317–5332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5317-L5332) `update_child_qty_rate`

---

<a id="e-ctl-acc-254"></a>

### E-CTL-ACC-254 · Reprice edited rows

`calculation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

After the rate is set, the unit and weight are refreshed ([E-CTL-ACC-232](/kb/rules/e-ctl-acc-2/#e-ctl-acc-232)) and a supplied delivery date and bill of materials (Sales Order) or schedule date (Purchase Order) are applied. When the row has a non-zero `price_list_rate`, its pricing fields are rebuilt from the rate: above list price, percentage and amount discounts are zeroed, the margin type becomes Amount with value rate minus list price rounded at its precision, and `rate_with_margin` equals the rate; otherwise margin type and value are cleared, `rate_with_margin` equals the list price, percentage discount is zero and `discount_amount` is list price minus rate. With a zero list price these fields are left as they were.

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

- A row that previously had a percentage discount or a percentage margin loses it in favour of amounts, even when only its quantity or date was edited.
- An omitted or empty date or bill of materials keeps the stored value.

**Formula**

Margin = rate − `price_list_rate` above list. Otherwise `discount_amount` = `price_list_rate` − rate.

**Evidence** [accounts_controller.py L5334–5362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5334-L5362) `update_child_qty_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-255"></a>

### E-CTL-ACC-255 · Persist edited children

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Each edited child is written individually with the submitted-document change check bypassed. A new row is inserted after reloading the parent from storage, with `idx` equal to the current number of items plus 1. An existing row is saved ignoring permissions; on a Sales Order, if its quantity, unit or factor changed, its delivery schedules are then refitted: walked by delivery date and creation, each keeps at most the remaining row quantity, takes the row's unit, factor, warehouse and stock quantity, and schedules left with nothing are deleted.

**Conditions**

- For additions reload parent from storage and insert at current length plus one.
- Otherwise save bypassing permissions and synchronize sales delivery schedule only for quantity, unit or conversion change.

**Edge cases**

- Raising the quantity does not enlarge any delivery schedule.
- A row without schedules is left alone.

**Evidence** [accounts_controller.py L5364–5374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5364-L5374) `update_child_qty_rate`; [sales_order.py L1170–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1170-L1209) `SalesOrder.sync_schedule_with_item`

---

<a id="e-ctl-acc-256"></a>

### E-CTL-ACC-256 · Revalidate edited totals

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence medium

After the rows are written the parent is reloaded. If it carried mapped discounts before the edit and no row carries one now, the header `discount_amount` is zeroed. Stock quantities, taxes and totals and the amount in words are then recomputed and party item restrictions rechecked. A non-subcontracted Sales Order rebuilds its packing list (using the earlier packed items) and recomputes gross profit; a Quotation rebuilds its packing list. Approving authority is checked against `base_grand_total`; maximum discount is checked for Sales Orders and Quotations, and maintain-same-rate for both order types.

**Conditions**

- Reload parent and clear stale discounts if previously mapped.
- Check approval against base grand total, maximum discount for sales orders and quotations and maintained rates for both orders.
- After a previously mapped edit, clear only the header discount if no mapped line survives.
- Retain it if any mapping remains.

**Steps**

1. Reload and clear a stale mapped header discount.
2. Recompute stock quantity, taxes, totals and words; check party items.
3. Rebuild packing lists and gross profit where they apply.
4. Check approving authority, maximum discount and maintained rates.

**Edge cases**

- These checks run after rows have already been saved, so any refusal relies on transaction rollback.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Open questions**

- The thresholds applied by the approval, discount and rate validators belong to their own modules and were not traced here.

**Evidence** [accounts_controller.py L5376–5397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5376-L5397) `update_child_qty_rate`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`

---

<a id="e-ctl-acc-257"></a>

### E-CTL-ACC-257 · Save edited parent

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence medium

The payment schedule is rebuilt except on a Supplier Quotation. A Purchase Order then sets last purchase rates, checks minimum order quantity and budget, and reconfigures its status updater when any row references a Sales Order. A Sales Order checks the customer credit limit. Rows of the edited child table are renumbered from 1 and the parent is saved, which runs the framework's update hooks for that document.

**Conditions**

- Refresh schedule except on Supplier Quotation.
- For Purchase Order set last rate, validate minimum quantity and budget and refresh status updater if linked to sales.
- For Sales Order check credit.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Open questions**

- The limits applied by the budget and credit checks belong to their own modules.

**Evidence** [accounts_controller.py L5399–5414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5399-L5414) `update_child_qty_rate`; [purchase_order.py L765–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L765-L766) `PurchaseOrder.is_against_so`

---

<a id="e-ctl-acc-258"></a>

### E-CTL-ACC-258 · Purchase consequences

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order · confidence high

After saving an edited Purchase Order, the items' last purchase rate is updated as on submission (not for an internal supplier, nor when `disable_last_purchase_rate` is set). If quantity, row set or a factor changed, upstream document quantities are updated and over-limit warnings evaluated. Requested, ordered, reserved quantities and receiving percentage are always refreshed. A subcontracted order in the old flow rebuilds reservations and raw materials only when [E-CTL-ACC-246](/kb/rules/e-ctl-acc-3/#e-ctl-acc-246) says so, and is saved a second time on every edit. In the newer flow the edit is refused if a Subcontracting Order that is not cancelled (draft or submitted) exists for the order.

**Conditions**

- On Purchase Order refresh last purchase rate as submitted.
- For quantity, structural or conversion changes refresh previous status and warn about overflow.
- For legacy subcontracting update reservations and raw material rows if supply changes qualify then save again.

**Settings**

- Buying Settings.`disable_last_purchase_rate` stops the last purchase rate update.

**Refused when**

- Newer subcontracting flow and a non-cancelled Subcontracting Order exists: items cannot be updated.

**Edge cases**

- The subcontracting-order refusal comes after all writes and relies on rollback.

**Evidence** [accounts_controller.py L5416–5440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5416-L5440) `update_child_qty_rate`; [utils.py L15–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L23) `update_last_purchase_rate`; [purchase_order.py L807–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L807-L815) `PurchaseOrder.can_update_items`

---

<a id="e-ctl-acc-259"></a>

### E-CTL-ACC-259 · Sales consequences

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order · confidence high

After saving an edited Sales Order, a subcontracted order is refused if a submitted Subcontracting Inward Order references it. The order then re-runs the selling price, duplicate item and warehouse checks, updates reserved quantities, refreshes project sales amounts, updates source document quantities including quoted quantities, warns about over-limits when quantity, row set or a factor changed, and updates delivery status. Project amounts are refreshed for current and previously named projects only when Selling Settings.`sales_update_frequency` is Each Transaction.

**Conditions**

- On Sales Order check subcontract eligibility then selling price, duplicate rows and warehouse.
- Warn about overflow only on quantity, structural or factor changes.

**Settings**

- Selling Settings.`sales_update_frequency` must be Each Transaction for project totals to refresh.

**Refused when**

- The order is subcontracted and a submitted inward order exists: items cannot be updated.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Evidence** [accounts_controller.py L5441–5456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5441-L5456) `update_child_qty_rate`; [sales_order.py L280–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L280-L287) `SalesOrder.can_update_items`; [sales_order.py L665–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L665-L674) `SalesOrder.update_project`

---

<a id="e-ctl-acc-260"></a>

### E-CTL-ACC-260 · Final order synchronization

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

A Supplier Quotation then refreshes the supplier's quote status on its current and previously referenced requests for quotation and persists its own status; a Quotation persists its status. Every type is reloaded and checked against the workflow ([E-CTL-ACC-239](/kb/rules/e-ctl-acc-2/#e-ctl-acc-239)). Orders then update the blanket orders referenced before the edit, their billing percentage and their status; the last status call is made without the update flag, so it does not itself write the status. Finally whole-number units are enforced for `qty` in `uom` and `stock_qty` in `stock_uom`.

**Conditions**

- For Supplier Quotation refresh request supplier status with submission state and previous requests then persist status.
- For Quotation persist status.
- Reload and enforce workflow for all.
- For orders update blanket orders including removed links, billing percentage and status.
- Finally validate integral quantities for transaction and stock units.

**Refused when**

- A quantity in a whole-number unit is fractional (raised by the shared unit validator).
- The workflow refuses the edit.
- The supplier is missing from a referenced request for quotation (raised by the status refresh).

**Edge cases**

- All of these run after the data is written and rely on rollback.

**Porting notes**

- Late failures require transaction-wide rollback of earlier direct writes.

**Evidence** [accounts_controller.py L5458–5475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5458-L5475) `update_child_qty_rate`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [supplier_quotation.py L204–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L204-L224) `SupplierQuotation.update_rfq_supplier_status`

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

`validation` · trigger `called-by:AccountsController.check_if_fields_updated (on_update_after_submit of Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry)` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry · confidence high

To decide whether an edit of a submitted document needs its ledger reposted, each old child row is compared with the row at the same position in the new table, over the caller's field list plus all accounting dimensions, `cost_center` and `project`. The first difference returns true; otherwise the result is false. A true result at the calling document leads to reposting.

**Conditions**

- The caller supplies the child table and its fields.

**Edge cases**

- Rows appended after the old row count are never inspected.
- A new table shorter than the old one raises an index error.
- With an empty field list, as for Journal Entry accounts, only dimensions, `cost_center` and `project` are compared.

**Porting notes**

- Trailing additions go unchecked and a shortened table risks an index failure.

**Evidence** [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [accounts_controller.py L3603–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3603-L3614) `AccountsController.check_if_fields_updated`; [journal_entry.py L304–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L304-L307) `JournalEntry.on_update_after_submit`

---

<a id="e-ctl-acc-263"></a>

### E-CTL-ACC-263 · Merge charge amounts

`calculation` · trigger `called-by:make_purchase_receipt (from Purchase Invoice), make_purchase_invoice (from Purchase Receipt), make_sales_invoice (from Delivery Note), when the mapping option merge_taxes is set` · applies to Purchase Receipt, Purchase Invoice, Sales Invoice · confidence high

When a document is mapped with the option to merge taxes, each source tax row is added to every target tax row with the same `account_head` and `cost_center`: its discounted tax amount is added to `tax_amount` and its discounted base amount to `base_tax_amount`; the last match is remembered for item details. With no match, the source row is turned into a non-inclusive Actual charge that is not recomputed (`dont_recompute_tax` set, row reference and index cleared), takes the discounted amounts as its amounts, and is appended to the target. The mapped document is then recalculated.

**Conditions**

- The caller passes the `merge_taxes` argument.

**Edge cases**

- A matching target row keeps its charge type; recalculation resets `tax_amount` of any non-Actual row, so amounts added to such a row are recomputed rather than kept.
- Matching ignores the add or deduct setting and the valuation category.

**Formula**

Each matching transaction or base amount increases by its corresponding source amount after discount.

**Evidence** [accounts_controller.py L5508–5527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5508-L5527) `merge_taxes`; [purchase_invoice.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2467-L2471) `make_purchase_receipt`; [purchase_receipt.py L1891–1894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1891-L1894) `make_purchase_invoice`; [delivery_note.py L1564–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1564-L1567) `make_sales_invoice`; [taxes_and_totals.py L383–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L383-L389) `calculate_taxes_and_totals.initialize_taxes`

---

<a id="e-ctl-acc-264"></a>

### E-CTL-ACC-264 · Remap tax details

`state` · trigger `called-by:make_purchase_receipt (from Purchase Invoice), make_purchase_invoice (from Purchase Receipt), make_sales_invoice (from Delivery Note), when the mapping option merge_taxes is set` · applies to Accounts transactions · confidence high

After merging tax rows, target items are indexed by their non-empty `_old_name` (the last item wins for a repeated name). Each item-wise tax detail of the source is resolved to a target item and to the target tax recorded for its source tax row (the last matching one); pairs that do not resolve are skipped. The resolved entries, with the source amount, rate and taxable amount unchanged, are appended to the target's temporary detail list, which is assigned even when nothing resolved. `_old_name` is set by the Purchase Receipt to Purchase Invoice and Delivery Note to Sales Invoice item mappers; the Purchase Invoice to Purchase Receipt mapper does not set it, so no detail is carried there.

**Conditions**

- Append source details with mapped item and tax objects, amount, rate and taxable amount to existing temporary details or an empty list.
- Skip unresolved pairs.

**Edge cases**

- Unresolved details are dropped silently.

**Evidence** [accounts_controller.py L5529–5548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5529-L5548) `merge_taxes`; [purchase_invoice.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2467-L2471) `make_purchase_receipt`; [purchase_receipt.py L1891–1894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1891-L1894) `make_purchase_invoice`; [delivery_note.py L1564–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1564-L1567) `make_sales_invoice`; [purchase_receipt.py L1904–1904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1904-L1904) `make_purchase_invoice`; [delivery_note.py L1581–1581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1581-L1581) `make_sales_invoice`

**Audit** round 2 (before the re-read): incomplete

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

Every ledger row built by a transaction is passed, under the company's regional context, to a regional extension that does nothing by default, and then to each function registered under the `update_gl_dict_with_app_based_fields` hook, in order. The India compliance app overrides the regional step to copy a non-empty `company_gstin` of the document onto the ledger row. The lending app registers an app hook that stamps `value_date` on the row.

**Conditions**

- Run the default empty regional extension under company context.
- Then call each registered application ledger hook in order with the document and mutable ledger row.

**Edge cases**

- Run the default empty regional extension under company context.

**Evidence** [accounts_controller.py L5562–5563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5562-L5563) `update_gl_dict_with_regional_fields`; [accounts_controller.py L5566–5568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5566-L5568) `update_gl_dict_with_app_based_fields`; [accounts_controller.py L1724–1727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1727) `AccountsController.get_gl_dict`; [gl_entry.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L26-L28) `update_gl_dict_with_regional_fields`; [gl_entry.py L1–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/gl_entry.py#L1-L4) `update_value_date_in_gl_dict`; [hooks.py L294–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L294-L294) `<module>`

---

<a id="e-ctl-acc-268"></a>

### E-CTL-ACC-268 · Company print readiness

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_missing_company_details` · applies to Accounts transactions · confidence high

The read call for missing company details takes a document type and name, reads the document's company, and reads the company's own address from `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation, or from `company_address` for any other type. If the company lacks `phone_no` or `email` and the caller has no Company write permission, an alert to contact the administrator is shown and nothing is returned. Otherwise, if the document has no company address and the caller has no write permission on that document type, a similar alert is shown and nothing is returned.

**Conditions**

- Read company and `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation or `company_address` otherwise.
- On insufficient access alert the user to seek administrator help and return no result.

**Refused when**

- Stop the prompt if phone or email is missing without Company write permission.
- Stop if the document lacks a company address and the caller lacks document type write access.

**Edge cases**

- Read company and `billing_address` for Purchase Order, Purchase Invoice and Request for Quotation or `company_address` otherwise.
- On insufficient access alert the user to seek administrator help and return no result.

**Porting notes**

- The function reads the document and company values without any read-permission check of its own.

**Evidence** [accounts_controller.py L5572–5604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5572-L5604) `get_missing_company_details`

---

<a id="e-ctl-acc-269"></a>

### E-CTL-ACC-269 · Print detail response

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.get_missing_company_details` · applies to Accounts transactions · confidence high

The address line returned is `address_line1` of the company's first linked address, ordered primary address first and then oldest first; the list is empty when the caller lacks Address read permission. With no address line and no Address create permission an alert is shown and nothing is returned. If phone, email, the document's company address and the address line are all present and optional details are not needed, the result is false. Otherwise the result holds the logo, website, phone, email, address line, company, document address link and document name. These steps are reached only after the two earlier permission refusals of [E-CTL-ACC-268](/kb/rules/e-ctl-acc-3/#e-ctl-acc-268) (missing phone or email without Company write permission; no company address without write permission on the document type).

**Conditions**

- Use the first company display address line or empty text.
- If a new address is needed but creation is forbidden, alert and stop.
- Return false when required details are complete and optional details are unnecessary.
- Otherwise return company and document identities, logo, site, phone, email, address line and existing address link.
- These steps are reached only after the two earlier permission refusals of [E-CTL-ACC-268](/kb/rules/e-ctl-acc-3/#e-ctl-acc-268) (missing phone or email without Company write permission; no company address without write permission on the document type).

**Refused when**

- A missing first line without Address create access suppresses the prompt with an administrator referral.

**Edge cases**

- A caller without Address read permission is treated as if the company had no address.

**Evidence** [accounts_controller.py L5606–5632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5606-L5632) `get_missing_company_details`; [address.py L372–385](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L372-L385) `get_address_display_list`; [accounts_controller.py L5590–5604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5590-L5604) `get_missing_company_details`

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

### E-CTL-ACC-271 · Update company details from a transaction

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_company_master_and_address` · applies to Company, Address, transactions that call the company details prompt, transactions that print company details · confidence high

The server method `update_company_master_and_address` (POST only) first requires write permission on the named document and, separately, write permission on the supplied Company. It then parses `details` when it arrives as a string, validates a truthy email address, and writes only the truthy values among `company_logo`, `website`, `phone_no` and `email` directly to the Company record. Empty values are never written, so this method cannot clear any of the four fields. Address creation and the document address update that follow are [E-CTL-ACC-272](/kb/rules/e-ctl-acc-3/#e-ctl-acc-272) and [E-CTL-ACC-273](/kb/rules/e-ctl-acc-3/#e-ctl-acc-273).

**Conditions**

- The request is a POST.
- The caller has write permission on the document named by `current_doctype` and `name`.
- The caller has write permission on the Company named by `company`.
- The Company write happens only when at least one of the four values is truthy.

**Refused when**

- The caller lacks write permission on the named document: the request is refused and the user is told to contact the System Manager.
- The caller lacks write permission on the Company: the request is refused and the user is told to contact the System Manager.
- A truthy email is rejected by the framework address validator in throwing mode: an invalid email address error is raised.

**Edge cases**

- The framework validator strips the text, returns nothing without raising for an address containing undisclosed-recipient, and for whitespace-only input can parse no address at all. The method ignores the validator result and writes the original value.

**Porting notes**

- The write bypasses Company document validation and hooks because it sets values directly.
- The method does not check that the supplied company is the company of the named document.
- A later refusal to create the company address happens after the Company values have already been written, so undoing them relies on the request transaction being rolled back.

**Evidence** [accounts_controller.py L5648–5684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5648-L5684) `update_company_master_and_address`; [__init__.py L257–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L257-L296) `validate_email_address`

**Audit** round 2 (before the re-read): inaccurate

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

The chosen or newly created address is written to the document: `billing_address` and `billing_address_display` for Purchase Order, Purchase Invoice and Request for Quotation, and `company_address` and `company_address_display` for every other type. Nothing is written when there is no address. When the document already has a display text and no new `address_line1` was supplied, both the link and the text are left unchanged, even if a different address was selected. Otherwise link and rendered address are written by a direct database update on the named document, without running its validations.

**Conditions**

- Skip missing addresses.
- Use `billing_address` and its display for Purchase Order, Purchase Invoice and Request for Quotation, otherwise `company_address` and its display.
- Preserve an existing display unless a new first address line was supplied.
- Otherwise directly update link and rendered display by document name.

**Edge cases**

- The direct update applies whatever the document status.

**Evidence** [accounts_controller.py L5706–5739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5706-L5739) `update_doc_company_address`

---

<a id="e-ctl-acc-274"></a>

### E-CTL-ACC-274 · Stock unit quantity

`calculation` · trigger `called-by:AccountsController.move_additional_discount_to_items, calculate_taxes_and_totals.apply_mapped_discount_to_item, calculate_taxes_and_totals.determine_exclusive_rate` · applies to Accounts transactions · confidence high

Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor. Preserve sign.

**Conditions**

- Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor.
- Preserve sign.

**Edge cases**

- Multiply numeric quantity by the numeric conversion factor, substituting unity for an absent or zero factor.
- Preserve sign.

**Formula**

Stock quantity = `qty` × (`conversion_factor` or 1).

**Evidence** [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`; [accounts_controller.py L3745–3746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3745-L3746) `AccountsController.move_additional_discount_to_items`; [taxes_and_totals.py L345–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L345-L348) `calculate_taxes_and_totals.apply_mapped_discount_to_item`; [taxes_and_totals.py L447–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L447-L451) `calculate_taxes_and_totals.determine_exclusive_rate`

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

- An Actual charge row has its `rate` emptied by the earlier reference validation, so it does not satisfy the zero-rate test and needs no exemption reason.
- Payment mode codes are filled only on schedule rows that name a mode and have no code yet.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L279–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L279-L303) `sales_invoice_validate`; [accounts_controller.py L3996–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3996-L3997) `validate_taxes_and_charges`

---

<a id="e-ctl-acc-278"></a>

### E-CTL-ACC-278 · Calculation context

`defaulting` · trigger `called-by:AccountsController.calculate_taxes_and_totals` · applies to Transactions with items and taxes · confidence high

Creating the calculator for a document records two request-wide flags and then calculates immediately. The first is the list of accounts whose tax is rounded specially, empty unless a regional override supplies it. The second is Accounts Settings.`round_row_wise_tax`. For a Quotation the working item list excludes rows marked `is_alternative`; other documents use all rows. The India override appends the company's GST accounts to the list only when the company's country is India, GST Settings.`round_off_gst_values` is on, and the document's `conversion_rate` is empty or 1.

**Conditions**

- Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding.
- Only for Quotation exclude `is_alternative` rows from the working collection.

**Settings**

- Accounts Settings.`round_row_wise_tax` selects per-row rounding.
- GST Settings.`round_off_gst_values` (India) adds GST accounts to the rounded-off accounts.

**Edge cases**

- Set request flags for regional rounding accounts defaulting to empty and for row-wise rounding.

**Evidence** [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [transaction.py L785–801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L801) `get_regional_round_off_accounts`; [transaction.py L804–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L804-L809) `_is_multicurrency_doc`; [taxes_and_totals.py L1490–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1490-L1497) `get_round_off_applicable_accounts`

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

One discounted-total pass first marks the discount as not yet applied and runs the core calculation. If the document has a `discount_amount` field and no mapped discounts, the header discount is then derived and applied ([E-CTL-ACC-328](/kb/rules/e-ctl-acc-3/#e-ctl-acc-328) to [E-CTL-ACC-332](/kb/rules/e-ctl-acc-3/#e-ctl-acc-332)). Finally, when `apply_discount_on` is Grand Total and `is_cash_or_non_trade_discount` is set, `discount_amount` is subtracted from `grand_total` and `base_discount_amount` from `base_grand_total`, both rounding adjustments are set to zero and the rounded total is computed again.

**Conditions**

- With discount metadata and no mapped discounts set then apply the amount.
- For a Grand Total cash or nontrade discount subtract transaction and base discounts directly from corresponding grand totals, clear both rounding adjustments and round again.

**Edge cases**

- The whole pass, including the cash subtraction, runs again after a shipping rule is applied.
- The subtraction itself adds no precision rounding.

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

Item tax templates are rechecked on each core pass unless the check is suppressed or the document is a return with `return_against`. For each document item that has an item code and a template, the check uses `net_rate` (or `rate` when empty) and `base_net_rate` (or `base_rate`), with the document's tax category, company, posting, bill and transaction dates. The candidates are the item's tax rows together with those of its item group and every ancestor group; if there are none, the row is not checked.

**Conditions**

- Skip template checks entirely when suppressed or on linked returns.
- For each coded item with template build context using net or fallback ordinary rates in both currencies, tax category, posting, bill and transaction dates and company.
- Combine item taxes with all ancestor group taxes starting at the immediate group.
- Skip candidate lookup if both sources are empty.

**Edge cases**

- A row whose item and groups declare no taxes keeps whatever template it has.
- The linked-return and suppression exits also skip the usability check of [E-CTL-ACC-284](/kb/rules/e-ctl-acc-3/#e-ctl-acc-284).

**Evidence** [taxes_and_totals.py L102–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L138) `calculate_taxes_and_totals.validate_item_tax_template`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-283"></a>

### E-CTL-ACC-283 · Replace invalid tax template

`state` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

When the valid templates for a row's tax category form a non-empty list that does not contain the current template, the template is replaced by a fresh selection (the item's own taxes first, then each group up the tree) and the user is told which row changed. When the list is empty the current template is kept, even if it is expired or out of range. If the replacement happens while a Grand Total discount has already been applied, one full recalculation with the check suppressed is requested. The replacement is part of the template check of [E-CTL-ACC-282](/kb/rules/e-ctl-acc-3/#e-ctl-acc-282), so it does not happen when that check is suppressed or on a return with `return_against`.

**Conditions**

- Only for a nonempty valid set excluding the current template replace it using the item lookup and notify with row.
- Request a full retry only during an applied Grand Total discount.
- After the item loop check template usability.
- The replacement is part of the template check of [E-CTL-ACC-282](/kb/rules/e-ctl-acc-3/#e-ctl-acc-282), so it does not happen when that check is suppressed or on a return with `return_against`.

**Evidence** [taxes_and_totals.py L138–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L138-L153) `calculate_taxes_and_totals.validate_item_tax_template`; [get_item_details.py L987–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L987-L997) `get_item_tax_template`; [taxes_and_totals.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L107) `calculate_taxes_and_totals.validate_item_tax_template`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-284"></a>

### E-CTL-ACC-284 · Changed template validity

`validation` · trigger `called-by:calculate_taxes_and_totals.validate_item_tax_template` · applies to Transactions with items and taxes · confidence high

After the item loop, and only when the document action is save or submit and it is not a consolidated document, every template that is new or different from the one saved on the same row is checked. A disabled template is refused, and then a template belonging to another company is refused. Templates already saved unchanged on a row are not rechecked.

**Conditions**

- The template check of [E-CTL-ACC-282](/kb/rules/e-ctl-acc-3/#e-ctl-acc-282) is not suppressed and the document is not a return with `return_against`.
- The action is save or submit and the consolidated flag is not set.

**Refused when**

- Reject a disabled template and link it.
- Reject a template of another company and specify the required company.

**Evidence** [taxes_and_totals.py L155–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L155-L175) `calculate_taxes_and_totals.validate_item_tax_templates_are_usable`; [taxes_and_totals.py L177–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L177-L186) `calculate_taxes_and_totals.get_changed_item_tax_templates`; [taxes_and_totals.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L107) `calculate_taxes_and_totals.validate_item_tax_template`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-285"></a>

### E-CTL-ACC-285 · Refresh item tax maps

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

On every core pass, the `item_tax_rate` of each document item is replaced with the serialized account-to-rate map built from the document's own tax rows and the row's template ([E-CTL-ACC-416](/kb/rules/e-ctl-acc-4/#e-ctl-acc-416)). Any previously stored or hand-edited map is overwritten.

**Conditions**

- Replace `item_tax_rate` on every document item with the serialized tax map for the current document and row template.

**Edge cases**

- This runs for returns and consolidated documents too, and for quotation alternative rows.

**Evidence** [taxes_and_totals.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L188-L194) `calculate_taxes_and_totals.update_item_tax_map`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-286"></a>

### E-CTL-ACC-286 · Calculation currency

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

If the document currency is empty or equals the company currency, the currency is set to the company currency and `conversion_rate` to 1. Otherwise a missing or zero `conversion_rate` is refused. The rate is then converted to a number.

**Refused when**

- A foreign-currency document has no exchange rate or a zero rate: the user is told the rate is mandatory and that a Currency Exchange record may be missing.

**Edge cases**

- A negative rate is not rejected here.

**Evidence** [taxes_and_totals.py L196–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L196-L210) `calculate_taxes_and_totals.validate_conversion_rate`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-287"></a>

### E-CTL-ACC-287 · Applicable promotion list

`defaulting` · trigger `called-by:calculate_taxes_and_totals.calculate_item_rate` · applies to Transactions with items and taxes · confidence high

The pricing rules applied while computing a row's rate are those listed on the row in `pricing_rules`, read either as a JSON list or as comma-separated names, in that order, excluding rules with `validate_applied_rule` set. None are used when the document's `ignore_pricing_rule` is set.

**Conditions**

- Return no rules when `ignore_pricing_rule` is set.
- Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Edge cases**

- Return no rules when `ignore_pricing_rule` is set.
- Otherwise load cached decoded pricing rules in order and exclude `validate_applied_rule` entries.

**Evidence** [taxes_and_totals.py L265–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L265-L273) `calculate_taxes_and_totals.get_rules_to_apply`; [utils.py L839–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L839-L846) `get_applied_pricing_rules`

---

<a id="e-ctl-acc-288"></a>

### E-CTL-ACC-288 · Rate basis

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_item_values` · applies to Transactions with items and taxes · confidence high

The base on which a row is priced is the numeric `price_list_rate` when pricing rules apply to it. Without rules, a row of a Sales Order, Quotation or Purchase Order with a non-zero `blanket_order_rate` uses that rate times `conversion_factor` (or 1), rounded at the `price_list_rate` precision; any other row uses `price_list_rate`. If the base is zero, margin type and value, percentage and amount discounts and `rate_with_margin` are cleared, the entered `rate` is kept and pricing stops.

**Conditions**

- Use numeric list rate with applicable rules.
- Otherwise use a nonzero blanket rate only on Sales Order, Quotation or Purchase Order and fall back to numeric list rate.
- A zero basis clears margin type, margin value, both discounts and rate with margin, leaving entered rate intact.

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

When pricing rules apply, the row's margin is cleared and each rule is then processed in order. A percentage margin applies in any currency; an amount margin applies only when the rule's currency equals the document's; other rules leave the margin alone. A later rule replaces the margin unless it has `apply_multiple_pricing_rules`, in which case the margins are added. If the two margin types differ, the percentage one is first converted to an amount using the row's `price_list_rate`, and the result is an Amount margin. None of this happens when the base rate of the row is zero: margin and discounts are cleared and pricing stops earlier ([E-CTL-ACC-288](/kb/rules/e-ctl-acc-3/#e-ctl-acc-288)).

**Conditions**

- With applied rules clear margin then process in order.
- Accept percentages regardless of currency and amounts only in matching currency.
- Replace the prior margin unless multiple rules are enabled with nonnull previous value.
- None of this happens when the base rate of the row is zero: margin and discounts are cleared and pricing stops earlier ([E-CTL-ACC-288](/kb/rules/e-ctl-acc-3/#e-ctl-acc-288)).

**Formula**

Converted amount = percentage × `price_list_rate` / 100.

**Evidence** [taxes_and_totals.py L229–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L229-L235) `calculate_taxes_and_totals.calculate_item_rate`; [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`; [taxes_and_totals.py L223–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L223-L227) `calculate_taxes_and_totals.calculate_item_rate`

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

Convert a positive percentage to discount amount at discount precision. Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`. Preserve a matching entered rate. For other entered rates above base use an Amount margin equal to rounded excess at margin precision and clear discounts. At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage. None of this happens when the base rate of the row is zero: margin and discounts are cleared and pricing stops earlier ([E-CTL-ACC-288](/kb/rules/e-ctl-acc-3/#e-ctl-acc-288)).

**Conditions**

- Prefer the computed rate with rules or if entered rate is falsy without `keep_zero_rate`.
- Preserve a matching entered rate.
- For other entered rates above base use an Amount margin equal to rounded excess at margin precision and clear discounts.
- At or below base clear margin, set rate with margin to base and use the rounded gap as fixed discount with zero percentage.
- None of this happens when the base rate of the row is zero: margin and discounts are cleared and pricing stops earlier ([E-CTL-ACC-288](/kb/rules/e-ctl-acc-3/#e-ctl-acc-288)).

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

**Evidence** [taxes_and_totals.py L235–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L235-L263) `calculate_taxes_and_totals.calculate_item_rate`; [taxes_and_totals.py L223–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L223-L227) `calculate_taxes_and_totals.calculate_item_rate`

---

<a id="e-ctl-acc-292"></a>

### E-CTL-ACC-292 · Item preparation

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Item preparation is skipped for a consolidated document and on the recalculation after the discount has been applied. Otherwise every document item, including quotation alternatives, has all its Currency, Float and Percent fields rounded at each field's precision using the system rounding method, except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`. The inclusive mapped-discount accumulator is then zeroed, the row is priced and `net_rate` is set from `rate`.

**Conditions**

- Skip item valuation on consolidated documents and after applying discounts.
- Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`.

**Settings**

- System Settings.`rounding_method` decides how the fields are rounded.

**Edge cases**

- Skip item valuation on consolidated documents and after applying discounts.
- Otherwise round each document row except `valuation_rate`, `incoming_rate`, `sales_incoming_rate` and `conversion_factor`.

**Evidence** [taxes_and_totals.py L275–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L275-L290) `calculate_taxes_and_totals.calculate_item_values`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-293"></a>

### E-CTL-ACC-293 · Item extension

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

Each prepared item gets an amount. A row of a return (other than a Purchase Receipt) with neither `qty` nor `rejected_qty` takes minus its `rate`. Otherwise a debit note row with no `qty` takes its `rate` unchanged. All other rows take `rate` times the billed quantity of [E-CTL-ACC-294](/kb/rules/e-ctl-acc-3/#e-ctl-acc-294). The amount is rounded at amount precision and copied to `net_amount`; `price_list_rate`, `rate_with_margin`, `rate`, `net_rate`, `amount` and `net_amount` are converted to company currency ([E-CTL-ACC-297](/kb/rules/e-ctl-acc-3/#e-ctl-acc-297)) and `item_tax_amount` is reset to zero.

**Conditions**

- The document is not consolidated and the discount has not yet been applied.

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

**Edge cases**

- The mapped-discount test looks at the working items, so quotation alternative rows are ignored.
- Working rows without a mapped amount get a `distributed_discount_amount` of zero.
- The presence of mapped discounts also stops the ordinary header discount from being applied ([E-CTL-ACC-280](/kb/rules/e-ctl-acc-3/#e-ctl-acc-280)).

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

- The division is reached only for a non-zero share, which needs a non-zero quantity; a billed quantity that nets to zero is not guarded.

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

Before computing taxes, the item-wise detail buffers are reset ([E-CTL-ACC-299](/kb/rules/e-ctl-acc-3/#e-ctl-acc-299)). On the first pass each tax row is validated for row references ([E-CTL-ACC-189](/kb/rules/e-ctl-acc-2/#e-ctl-acc-189), [E-CTL-ACC-190](/kb/rules/e-ctl-acc-2/#e-ctl-acc-190)) and inclusion in the print rate ([E-CTL-ACC-194](/kb/rules/e-ctl-acc-2/#e-ctl-acc-194), [E-CTL-ACC-195](/kb/rules/e-ctl-acc-2/#e-ctl-acc-195)); the reference validator also empties the `rate` of Actual rows. Every row then has net amount, total, after-discount tax and the current-item accumulators set to zero. `tax_amount` is also zeroed except on Actual rows and on the recalculation after a Grand Total discount. Each row's numeric fields are finally rounded at field precision.

**Conditions**

- Only before discount application validate row dependencies and inclusion.
- Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators.
- Reset original `tax_amount` except for Actual and the applied Grand Total discount pass.

**Refused when**

- A tax row with an invalid row reference or an impossible inclusive setting is refused by the two validators.

**Edge cases**

- Zero net, cumulative total, after-discount tax and all current-item tax, total and fraction accumulators.

**Evidence** [taxes_and_totals.py L367–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L367-L391) `calculate_taxes_and_totals.initialize_taxes`; [accounts_controller.py L3975–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3975-L3997) `validate_taxes_and_charges`; [accounts_controller.py L4045–4072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4045-L4072) `validate_inclusive_tax`

---

<a id="e-ctl-acc-299"></a>

### E-CTL-ACC-299 · Rebuild detail buffers

`state` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Transactions with items and taxes · confidence high

The calculator flags the document so that item-wise tax details are rewritten on save. It keeps in the temporary buffer only those entries whose tax row has `dont_recompute_tax` set, and empties the stored item-wise detail table in memory, including stored entries of such rows that have no temporary entry. The running transaction and company-currency tax and taxable sums are reset only on rows that will be recomputed.

**Conditions**

- Enable `update_item_wise_tax_details` and keep only temporary details belonging to taxes marked `dont_recompute_tax`.
- Empty persistent detail collection in memory.
- Reset running transaction and base tax and taxable sums only for recomputable rows.

**Edge cases**

- Empty persistent detail collection in memory.

**Open questions**

- How stored details of a non-recomputed row survive a later recalculation, when no temporary buffer exists, is not visible in these lines.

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-303"></a>

### E-CTL-ACC-303 · Inclusive fixed coefficients

`calculation` · trigger `called-by:calculate_taxes_and_totals.determine_exclusive_rate` · applies to Transactions with items and taxes · confidence high

For an inclusive tax row, the rate is the account override or the row rate ([E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304)), and a row marked not applicable contributes nothing. On Item Quantity gives no slope and a per-unit intercept equal to the rate. Any charge type other than the three percentage types and On Item Quantity is a custom type: it has no slope, and its intercept is the rate percentage of a taxable base divided by `qty` (taken as 1 when zero). The base comes from the last function registered for that charge type in the `erpnext_taxable_base_resolvers` hook, converted to a number, or from the item's `net_amount` when none is registered. Both intercepts are negated for a Deduct row.

**Conditions**

- Use the account override rounded at tax rate precision when present, otherwise the row rate.
- Skip inapplicable rates as in [E-CTL-ACC-304](/kb/rules/e-ctl-acc-3/#e-ctl-acc-304).
- For applicable included On Item Quantity use zero slope and tax rate as unit intercept.
- For other custom charges use zero slope and allocate the percentage of resolved taxable base over quantity defaulting to unity.
- Negate for Deduct.

**Formula**

On Item Quantity: intercept = rate. Custom: intercept = rate / 100 × base / (`qty` or 1).

**Evidence** [taxes_and_totals.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L490-L495) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L509–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L509-L523) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L821–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L821-L829) `calculate_taxes_and_totals.get_item_taxable_base`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-304"></a>

### E-CTL-ACC-304 · Effective tax rate

`defaulting` · trigger `called-by:calculate_taxes_and_totals.get_current_tax_fraction, get_current_tax_and_net_amount, set_actual_tax_distribution` · applies to Transactions with items and taxes · confidence high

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

**Evidence** [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L490-L495) `calculate_taxes_and_totals.get_current_tax_fraction`; [taxes_and_totals.py L755–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L761) `calculate_taxes_and_totals.get_current_tax_and_net_amount`

---

<a id="e-ctl-acc-305"></a>

### E-CTL-ACC-305 · Working totals

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

The header totals `total_qty`, `total`, `base_total`, `net_total` and `base_net_total` are reset and summed over the working items, so quotation alternative rows are left out. The four money totals are then rounded at their field precision; `total_qty` is not rounded here.

**Conditions**

- Reset quantity, gross and net totals in both currencies.

**Formula**

Each total = sum of corresponding working item values.

**Evidence** [taxes_and_totals.py L534–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L534-L546) `calculate_taxes_and_totals.calculate_net_total`

**Tests cited** `TestSalesInvoice.test_inclusive_tax_net_amount_rounding`

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 2 (before the re-read): faithful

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

Taxes are computed item by item over the working items and, within an item, tax row by tax row. The item's tax for a row is remembered for later rows that refer to it and added to the row's after-discount tax. The row's `tax_amount` and `net_amount` accumulate only for rows that are not Actual, and not on the recalculation after a Grand Total discount; `net_amount` therefore stays zero on Actual rows and on every row in that recalculation. The item's running total then starts at the item's `net_amount` for the first row, or the previous row's running total, and adds the tax after the category and Add or Deduct adjustment of [E-CTL-ACC-313](/kb/rules/e-ctl-acc-3/#e-ctl-acc-313).

**Steps**

1. Obtain the item's tax and taxable amount for the row.
2. Round them when row-wise rounding is on and settle the Actual remainder ([E-CTL-ACC-307](/kb/rules/e-ctl-acc-3/#e-ctl-acc-307)).
3. Accumulate into the row where allowed and always into the after-discount tax.
4. Apply the payable sign and extend the item's running total.

**Formula**

Item running total = item net + sum of payable contributions through current tax.

**Evidence** [taxes_and_totals.py L594–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L594-L619) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L374-L389) `calculate_taxes_and_totals.initialize_taxes`; [taxes_and_totals.py L559–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L559-L566) `calculate_taxes_and_totals.calculate_taxes`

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

**Edge cases**

- When the document has inclusive taxes, the later inclusive-rounding step replaces this difference ([E-CTL-ACC-321](/kb/rules/e-ctl-acc-3/#e-ctl-acc-321)).
- When `apply_discount_on` is not Grand Total, or there is no discount or percentage, the difference stays zero.

**Formula**

`grand_total_diff` = round(stored distribution total − `discount_amount` − final cumulative total, grand total precision).

**Evidence** [taxes_and_totals.py L621–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L621-L641) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L746–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L746-L753) `calculate_taxes_and_totals.set_cumulative_total`; [taxes_and_totals.py L928–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L928-L931) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`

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

After all tax rows are final, item-wise details are reconciled, only for documents that have an `item_wise_tax_details` field and a non-empty temporary detail list. Each tax row's detail sum is reset to zero and its last detail position cleared. Details with no tax row, and details of Actual rows whose recorded rate equals zero, are skipped; the others add their amount (zero when empty) and record their position, position zero included. For every tax row with a recorded position, the expected figure is `base_tax_amount_after_discount_amount`, negated for Deduct, and the difference from the sum is rounded to 5 decimals. A difference of at most 1 (when the row's `tax_amount` precision is 0) or 0.5 (otherwise) is added to the last detail, which is rounded to 5 decimals. Larger differences are collected and refused together, unless `ignore_validate` is set on the document.

**Conditions**

- Without item tax detail metadata or temporary rows, skip this pass.
- Skip details without tax links and Actual rows with zero detail rate.
- Sum amounts per tax using zero for falsy amounts and retain the last qualifying position, including index zero.
- Skip taxes without such a position.
- Negate discounted base tax only for deductions and round the difference from the sum to five decimals.
- At absolute differences up to unity for zero tax amount precision or 0.5 otherwise, add the difference to the last detail and round to five decimals.
- Collect larger mismatches by tax index and reject together unless `ignore_validate` is set, retaining allowed adjustments in either case.

**Refused when**

- One or more tax rows differ from their item-wise details by more than the threshold: the message lists each row number with its difference.

**Edge cases**

- Allowed adjustments stay applied when validation is ignored or another row fails.
- A tax row with no qualifying detail is not compared at all.

**Formula**

Difference = round(signed `base_tax_amount_after_discount_amount` − summed details, 5 decimal places).

**Evidence** [taxes_and_totals.py L678–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L678-L730) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Edge cases**

- On Previous Row Amount uses the referenced row's item tax before any valuation or Deduct sign adjustment, including any Actual remainder and row-wise rounding.
- On Previous Row Total uses the referenced row's signed running total for the item.

**Formula**

Percentage charge = tax rate × basis / 100. Quantity charge = rate × `qty`.

**Evidence** [taxes_and_totals.py L774–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L774-L790) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L755–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L764) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L601–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L601-L610) `calculate_taxes_and_totals.calculate_taxes`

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-317"></a>

### E-CTL-ACC-317 · Cumulative detail tax

`calculation` · trigger `called-by:calculate_taxes_and_totals.get_current_tax_and_net_amount` · applies to Transactions with items and taxes · confidence high

For each item and each tax row that is recomputed, a tax detail in company currency is derived by cumulative rounding. The item's tax, negated for a Deduct row, is added to the row's running transaction-currency sum; that sum is rounded at `tax_amount` precision, multiplied by the conversion rate and rounded at `base_tax_amount` precision, and the detail is this value minus the previous one. Rows of any category, valuation included, get details. The value recorded is the item's tax as computed, before row-wise rounding and before the Actual remainder is added to the last item.

**Conditions**

- Accumulate transaction tax with negative sign for Deduct.
- Round the cumulative amount at tax precision before converting and rounding at base tax precision.

**Edge cases**

- The effect of later item-level adjustments is reconciled only by [E-CTL-ACC-312](/kb/rules/e-ctl-acc-3/#e-ctl-acc-312).

**Formula**

Detail tax = round(new cumulative base tax − prior cumulative base tax, base tax precision).

**Evidence** [taxes_and_totals.py L831–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L831-L845) `calculate_taxes_and_totals.set_item_wise_tax`; [taxes_and_totals.py L581–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L581-L592) `calculate_taxes_and_totals.calculate_taxes`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-321"></a>

### E-CTL-ACC-321 · Inclusive discrepancy

`calculation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Transactions with items and taxes · confidence high

This step runs only when there are tax rows and at least one has a numerically true `included_in_print_rate`; otherwise the stored difference is left as it was. It adds to the item total the after-discount tax of each row whose raw inclusion flag is falsy, with Valuation rows counted as zero and Deduct rows negated on buying documents. It subtracts the last row's `total` rounded at its precision, then the inclusive mapped discount of the working items (missing values as zero), then, only after the discount has been applied, a non-zero `discount_amount`. The result is rounded at `rounding_adjustment` precision. It is kept as the difference only if non-zero and no larger in magnitude than 5 divided by ten to the last row's `tax_amount` precision; otherwise the difference is set to zero. Before the discount is applied, the difference is also added to the stored distribution total when that exists.

**Conditions**

- Require taxes and at least one numerically included row.
- Otherwise leave the adjustment untouched.
- Use discounted tax on rows with a falsy raw inclusion flag.
- Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.
- Subtract a nonzero document discount only after application.
- Round at adjustment precision and keep only a nonzero difference within the inclusive tolerance, resetting to zero otherwise.
- Before discount, add the retained difference to an existing distribution total even if that total was zero.

**Edge cases**

- A textual zero in the inclusion flag neither enables the step nor marks a row as excluded.
- The deprecated name `manipulate_grand_total_for_inclusive_tax` only calls this step.
- Quotation alternative rows do not contribute to the mapped discount sum.

**Formula**

difference = total + signed excluded taxes − round(last total) − mapped inclusive discounts − applied discount.

**Evidence** [taxes_and_totals.py L906–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L936) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`; [taxes_and_totals.py L902–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L902-L904) `calculate_taxes_and_totals.manipulate_grand_total_for_inclusive_tax`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

After `rounding_adjustment` and `rounded_total` are converted to company currency, a non-zero transaction-currency adjustment makes `base_rounding_adjustment` equal to `base_rounded_total` minus `base_grand_total`, rounded at its precision. When the adjustment is zero but there is a rounded total, `base_rounded_total` is instead rebuilt as `base_grand_total` plus `base_rounding_adjustment` (itself the zero just converted), so that it matches the base total that is posted. When both are zero nothing further is changed.

**Conditions**

- The document has a `rounded_total` field and is not a consolidated document that already carries an adjustment.

**Formula**

`base_rounded_total` = round(`base_grand_total` + `base_rounding_adjustment`, base rounded precision) in the second case.

**Evidence** [taxes_and_totals.py L1019–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1019-L1031) `calculate_taxes_and_totals.set_rounded_total`; [taxes_and_totals.py L998–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L998-L1017) `calculate_taxes_and_totals.set_rounded_total`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

---

<a id="e-ctl-acc-328"></a>

### E-CTL-ACC-328 · Additional discount basis

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

On the discounted totals path, only for documents with a `discount_amount` field and no mapped discounts, a non-zero `additional_discount_percentage` replaces `discount_amount` with that percentage of the field named by `apply_discount_on` (grand total or net total), rounded at the discount precision; otherwise the entered amount is kept. For the size check only, a return with `return_against` adds the absolute value of the summed `discount_amount` of all submitted returns against the same original to the current amount; the stored discount is not changed.

**Conditions**

- On the discounted totals path require discount metadata and no mapped working-item discount outside consolidation.
- For truthy percentage use the field named by normalized `apply_discount_on`.
- Otherwise keep entered amount.
- Only for linked returns add the absolute sum of submitted return discounts against the same original to the comparison value without changing stored discount.

**Edge cases**

- A return's own discount is negative, so adding the absolute sum of earlier returns moves the compared figure upwards and loosens rather than tightens the negative-total limit; this is what the code does.
- The query has no exclusion of the current document, so a submitted return being updated counts itself.

**Open questions**

- Whether the sign behaviour for returns is intended.

**Formula**

`discount_amount` = round(basis × `additional_discount_percentage` / 100, discount precision) when percentage applies.

**Evidence** [taxes_and_totals.py L1033–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1033-L1060) `calculate_taxes_and_totals.set_discount_amount`; [taxes_and_totals.py L73–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L73-L86) `calculate_taxes_and_totals.calculate_discounted_totals`; [taxes_and_totals.py L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L316-L319) `calculate_taxes_and_totals.has_mapped_discount`

---

<a id="e-ctl-acc-329"></a>

### E-CTL-ACC-329 · Discount magnitude

`validation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Transactions with items and taxes · confidence high

When the document is being saved or submitted (`_action` is set), the compared discount of [E-CTL-ACC-328](/kb/rules/e-ctl-acc-3/#e-ctl-acc-328) is checked against the grand total computed before the discount. It is refused when the grand total is zero or positive and the discount is greater, or the grand total is negative and the discount is smaller. Equality passes.

**Conditions**

- The document has a current action.

**Refused when**

- Reject a discount above a nonnegative grand total or below a negative grand total and show formatted discount and total.

**Edge cases**

- Previews without an action are not checked.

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

Only with a nonzero distribution total adjust working items. For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net. Otherwise use rounded net, one shared group and clear raw net. Round adjusted net at item net precision and assign old stored net less this rounded value at distributed precision. The grouping choice uses Accounts Settings.`round_row_wise_tax`. A zero denominator skips distribution and the applied recalculation. Distribution is reached only when `discount_amount` is non-zero and the discount is not a Grand Total cash or non-trade discount (`is_cash_or_non_trade_discount`), which only marks the discount as applied.

**Conditions**

- Only with a nonzero distribution total adjust working items.
- For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net.
- Otherwise use rounded net, one shared group and clear raw net.
- Distribution is reached only when `discount_amount` is non-zero and the discount is not a Grand Total cash or non-trade discount (`is_cash_or_non_trade_discount`), which only marks the discount as applied.

**Steps**

1. Only with a nonzero distribution total adjust working items.
2. For Grand Total with inclusive taxes and row rounding off use available raw net, track cumulative values per sorted tax map and retain adjusted raw net.
3. Otherwise use rounded net, one shared group and clear raw net.
4. Round adjusted net at item net precision and assign old stored net less this rounded value at distributed precision.
5. The grouping choice uses Accounts Settings.`round_row_wise_tax`.
6. A zero denominator skips distribution and the applied recalculation.

**Settings**

- Accounts Settings.`round_row_wise_tax` supplies the per-row rounding flag.

**Edge cases**

- When the distribution total is zero, `discount_amount` and `base_discount_amount` stay set but no item is reduced and totals are not recalculated, so the grand total does not reflect the discount.

**Formula**

Adjusted net = selected net − document discount × selected net / distribution total.

**Evidence** [taxes_and_totals.py L1093–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1093-L1127) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [taxes_and_totals.py L1149–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1149-L1153) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L1080–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1080-L1080) `calculate_taxes_and_totals.apply_discount_amount`; [taxes_and_totals.py L1089–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1089-L1091) `calculate_taxes_and_totals.apply_discount_amount`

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

The amount over which a document discount is spread is `net_total` when `apply_discount_on` is Net Total or there are no tax rows. Otherwise it is the pre-discount grand total (the stored distribution total, else `grand_total`) less the fixed tax portion. Actual and On Item Quantity rows are fixed, at their `tax_amount`. A percentage row is fixed too when its `row_id` points to a fixed row: it applies its own `rate` to that row's amount (previous row amount) or to the running fixed total at that row (otherwise). Each fixed amount is negated for Deduct, stored with the running total under the integer row number, and added to the running total unless the category is Valuation. Other rows are ignored.

**Conditions**

- For Net Total or no charges use net total.
- Otherwise track Actual and On Item Quantity amounts.
- For rows referencing tracked taxes use the referenced amount for previous amount or its cumulative amount otherwise and apply the row percentage.
- Omit valuation-only amounts from the running sum but keep their signed value and cumulative snapshot for later references.

**Edge cases**

- The derived row uses the tax row's `rate`, not an item tax template override.
- A derived Deduct row is negated again even when its base amount was already negative.

**Formula**

Denominator = distribution grand total − `total_actual_tax`. Dependent contribution = tracked basis × rate / 100.

**Evidence** [taxes_and_totals.py L1159–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1159-L1165) `calculate_taxes_and_totals.get_total_for_discount_amount`; [taxes_and_totals.py L1181–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1181-L1200) `calculate_taxes_and_totals.get_total_for_discount_amount`; [taxes_and_totals.py L1167–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1167-L1179) `calculate_taxes_and_totals.get_total_for_discount_amount.update_actual_tax_dict`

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

- The advance total is in the party account currency, so the cap is compared in that currency.
- A cancelled invoice skips the advance total and also the outstanding and write-off calculations.
- Only Sales Invoice and Purchase Invoice reach this step from the calculator.

**Evidence** [taxes_and_totals.py L1202–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1202-L1239) `calculate_taxes_and_totals.calculate_total_advance`; [taxes_and_totals.py L67–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L67-L68) `calculate_taxes_and_totals.calculate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-336"></a>

### E-CTL-ACC-336 · Suppress outstanding

`state` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

Outstanding calculation first recalculates paid amounts for a Sales Invoice. It then sets `outstanding_amount` to zero and stops in two independent cases: a return with `return_against` set, `update_outstanding_for_self` off and `is_pos` false; or an internal invoice. An invoice is internal when it is a Sales Invoice with `is_internal_customer`, or a Purchase Invoice with `is_internal_supplier`, and in either case its `represents_company` equals its `company`.

**Edge cases**

- An internal party that represents another company gets a normal receivable or payable.
- A point-of-sale return is calculated even when `update_outstanding_for_self` is off.

**Evidence** [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-337"></a>

### E-CTL-ACC-337 · Invoice amount due

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

For a Sales Invoice the paid amounts are first re-totalled (`calculate_paid_amount`). For an internal invoice, and for a return with `return_against` that is not point of sale and has `update_outstanding_for_self` off, `outstanding_amount` is set to 0 and nothing more is computed ([E-CTL-ACC-336](/kb/rules/e-ctl-acc-3/#e-ctl-acc-336)). Otherwise, for Sales Invoice and Purchase Invoice the amount due is computed as follows. Round grand total, advances and write-off and convert write-off. Prefer rounded then grand total independently in each currency. Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first. Round result at corresponding grand precision. Round write-off at source precision before conversion and at base precision after conversion.

**Conditions**

- For an internal invoice or a linked non-POS return without self-outstanding, set `outstanding_amount` to 0 and stop.
- Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first.
- Round write-off at source precision before conversion and at base precision after conversion.

**Steps**

1. For a Sales Invoice, run `calculate_paid_amount` first.
2. For an internal invoice or a linked non-POS return without self-outstanding, set `outstanding_amount` to 0 and stop.
3. Round grand total, advances and write-off and convert write-off.
4. Prefer rounded then grand total independently in each currency.
5. Use transaction values when party currency matches invoice, otherwise base amounts with base total rounded first.
6. Round result at corresponding grand precision.
7. Round write-off at source precision before conversion and at base precision after conversion.

**Formula**

Due = selected total − `total_advance` − selected write-off.

**Evidence** [taxes_and_totals.py L1270–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1270-L1288) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1252–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

Only for consolidated point-of-sale Sales Invoice with profile enable automatic write-off when the profile limit is nonzero and absolute outstanding does not exceed it. Otherwise retain the existing flag. This step is not reached when the outstanding calculation stops early for an internal invoice or a linked non-POS return without self-outstanding ([E-CTL-ACC-336](/kb/rules/e-ctl-acc-3/#e-ctl-acc-336)).

**Conditions**

- Only for consolidated point-of-sale Sales Invoice with profile enable automatic write-off when the profile limit is nonzero and absolute outstanding does not exceed it.
- Otherwise retain the existing flag.
- This step is not reached when the outstanding calculation stops early for an internal invoice or a linked non-POS return without self-outstanding ([E-CTL-ACC-336](/kb/rules/e-ctl-acc-3/#e-ctl-acc-336)).

**Settings**

- POS Profile.`write_off_limit` bounds automatic settlement.

**Edge cases**

- The flag is set after the outstanding amount is stored; the write-off step that follows then writes the balance off ([E-CTL-ACC-342](/kb/rules/e-ctl-acc-3/#e-ctl-acc-342)).
- The absolute balance is compared, so a small negative balance also qualifies.

**Evidence** [taxes_and_totals.py L1321–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1321-L1331) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1238–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1238-L1239) `calculate_taxes_and_totals.calculate_total_advance`; [taxes_and_totals.py L1259–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1259-L1268) `calculate_taxes_and_totals.calculate_outstanding_amount`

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

**Edge cases**

- A return without point-of-sale keeps its payment rows, but they are not summed.
- Payment amounts are coerced to numbers but not rounded individually.

**Formula**

`paid_amount` = sum of eligible payments + eligible `loyalty_amount` / `conversion_rate`. Base paid = sum of converted payments + eligible loyalty.

**Evidence** [taxes_and_totals.py L1333–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1333-L1350) `calculate_taxes_and_totals.calculate_paid_amount`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-341"></a>

### E-CTL-ACC-341 · Cash change

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_outstanding_amount` · applies to Sales Invoice · confidence high

Change is preserved as it is when `keep_change_amount` is set and some payment row is of type Cash. Otherwise both change amounts are reset to zero. They are then computed only for a Sales Invoice that is not a return, has a Cash row and whose `paid_amount` exceeds the rounded total (or the grand total when there is no rounded total): each currency's change is its paid amount less its own rounded or grand total, rounded at the change field precision.

**Conditions**

- The invoice reaches outstanding calculation as a non-return Sales Invoice.

**Formula**

Change = round(payment − corresponding rounded or grand total, change field precision).

**Evidence** [taxes_and_totals.py L1352–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1352-L1373) `calculate_taxes_and_totals.calculate_change_amount`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-342"></a>

### E-CTL-ACC-342 · Automatic write-off

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_total_advance` · applies to Sales Invoice, Purchase Invoice · confidence high

When `write_off_outstanding_amount_automatically` is set, `write_off_amount` becomes the outstanding amount rounded at write-off precision, `base_write_off_amount` is that times the conversion rate at its precision, and the outstanding calculation is run again. The outstanding figure is used as it is, with no conversion from party account currency.

**Conditions**

- Only with `write_off_outstanding_amount_automatically` set, round outstanding directly to write-off precision.

**Edge cases**

- The second calculation subtracts the new write-off, which normally leaves nothing outstanding.
- A saved automatic write-off is cleared before the advance cap test, so it is not counted twice ([E-CTL-ACC-335](/kb/rules/e-ctl-acc-3/#e-ctl-acc-335)).

**Formula**

`base_write_off_amount` = round(`write_off_amount` × `conversion_rate`, base write-off precision).

**Evidence** [taxes_and_totals.py L1375–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1375-L1385) `calculate_taxes_and_totals.calculate_write_off_amount`; [taxes_and_totals.py L1212–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1212-L1213) `calculate_taxes_and_totals.calculate_total_advance`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-344"></a>

### E-CTL-ACC-344 · Tax display

`defaulting` · trigger `called-by:calculate_taxes_and_totals.calculate` · applies to Transactions with taxes · confidence high

The calculator stores a rendered tax breakdown in `other_charges_calculation`, or nothing when the document has no tax rows. Columns are the distinct descriptions of non-Valuation tax rows in first-occurrence order, after the item and taxable amount headers. Under the company's regional context the rows are built, their tax amounts rounded at the tax precision and then given to the regional item update. On display, taxable amounts are shown in the document currency, each tax amount is divided by the conversion rate, and returns show absolute values.

**Conditions**

- Set `other_charges_calculation` to the rendered breakdown or no result without taxes.
- Preserve distinct nonvaluation descriptions in first occurrence order.
- Render with document, rows, headers and account descriptions.

**Edge cases**

- Set `other_charges_calculation` to the rendered breakdown or no result without taxes.
- Preserve distinct nonvaluation descriptions in first occurrence order.

**Evidence** [taxes_and_totals.py L1387–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1387-L1388) `calculate_taxes_and_totals.set_item_wise_tax_breakup`; [taxes_and_totals.py L1457–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1457-L1483) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1507–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1507-L1508) `get_itemised_tax_breakup_header`; [itemised_tax_breakup.html L19–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/includes/itemised_tax_breakup.html#L19-L35) `<module>`

---

<a id="e-ctl-acc-345"></a>

### E-CTL-ACC-345 · Regional rounding accounts

`integration` · trigger `api:erpnext.controllers.taxes_and_totals.get_round_off_applicable_accounts; called-by:calculate_taxes_and_totals.__init__, client fetch_round_off_accounts, CustomTaxController.update_tax_amount` · applies to Transactions with taxes · confidence high

The list of accounts whose tax is rounded to whole units is fetched by a callable method that sets the company context and passes company, account list and optional document to a regional function; the base function returns nothing, which callers treat as empty. In India the override appends all the company's GST accounts when the company country is India, GST Settings.`round_off_gst_values` is on and the document's `conversion_rate` is empty or 1; otherwise it returns the list passed in. The server calculator, the client calculator and the India custom tax controller all use it.

**Conditions**

- The base selector returns no accounts.

**Settings**

- GST Settings.`round_off_gst_values` enables whole-unit GST amounts in India.

**Edge cases**

- The base selector returns no accounts.

**Evidence** [taxes_and_totals.py L1487–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1492) `get_round_off_applicable_accounts`; [taxes_and_totals.py L1496–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1496-L1497) `get_regional_round_off_accounts`; [transaction.py L785–801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L801) `get_regional_round_off_accounts`; [transaction.py L808–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L808-L809) `_is_multicurrency_doc`; [taxes_controller.py L190–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L190-L200) `CustomTaxController.update_tax_amount`; [taxes_and_totals.py L40–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L40-L42) `calculate_taxes_and_totals.__init__`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-348"></a>

### E-CTL-ACC-348 · Itemized display groups

`calculation` · trigger `called-by:get_itemised_tax_breakup_html` · applies to Transactions with taxes · confidence high

The default tax breakdown groups the temporary item-wise details by item code (or item name) and then tax description, skipping details lacking an item or tax and Valuation taxes; the first rate seen for a description is kept. Tax amounts are added as recorded, which is company currency, while each taxable amount is divided by the conversion rate (1 when empty) into document currency; both are rounded at the tax precision before adding. The tax account is kept when requested. One output row is produced per item, taking its taxable amount from the item's first description.

**Conditions**

- Skip incomplete pairs and Valuation.
- Add rounded detail amounts directly but divide taxable amounts by conversion rate defaulting to unity before rounding, both at tax precision.
- If requested retain account head.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

`state` · trigger `on_update (AccountsController.on_update)` · applies to Transactions with taxes · confidence medium

Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names. Assign each new identity then bulk insert Item Wise Tax Detail records. Clear the update flag only after insertion.

**Conditions**

- Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names.
- Clear the update flag only after insertion.

**Steps**

1. Only with `item_wise_tax_details` metadata, the update flag and nonempty temporary rows append children with parent status and resolved item and tax row names.
2. Assign each new identity then bulk insert Item Wise Tax Detail records.
3. Clear the update flag only after insertion.

**Edge cases**

- The rows are bulk inserted directly, outside the parent's own child-table save.
- A document type whose own `on_update` replaced this handler without calling it would not persist details.

**Open questions**

- Which subclasses override `on_update` without calling the base handler was not traced.

**Evidence** [taxes_and_totals.py L1583–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1583-L1605) `process_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`; [accounts_controller.py L194–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L194-L197) `AccountsController.on_update`

---

<a id="e-ctl-acc-352"></a>

### E-CTL-ACC-352 · Landed account currency

`defaulting` · trigger `called-by:LandedCostVoucher.validate, StockEntry.calculate_rate_and_amount` · applies to Landed Cost Voucher, Stock Entry · confidence high

Additional cost rows are prepared from `taxes` on a Landed Cost Voucher and from `additional_costs` on any other caller (Stock Entry). A row without `account_currency` takes the expense account's currency, or the company currency when the account has none. Exchange rates are then resolved and amounts converted, in that order.

**Conditions**

- Use taxes for Landed Cost Voucher and `additional_costs` otherwise.
- Fill missing account currency from cached expense account then company currency.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Evidence** [taxes_and_totals.py L1609–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1609-L1614) `init_landed_taxes_and_totals.__init__`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`; [landed_cost_voucher.py L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L85-L90) `LandedCostVoucher.validate`; [stock_entry.py L2292–2294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2294) `StockEntry.calculate_rate_and_amount`

---

<a id="e-ctl-acc-353"></a>

### E-CTL-ACC-353 · Landed exchange rate

`validation` · trigger `called-by:init_landed_taxes_and_totals.__init__` · applies to Landed Cost Voucher, Stock Entry · confidence high

A row in company currency gets `exchange_rate` 1. A foreign-currency row keeps a non-zero rate; otherwise the rate is looked up for the posting date, expense account, account currency and company. That lookup returns 1 when it finds no rate, so a missing rate is silently treated as parity; it refuses only when the expense account cannot be found. The mandatory-rate refusal that follows can therefore be reached only if the lookup returned a falsy value, which its final fallback prevents.

**Conditions**

- Force unity for company currency.
- Preserve populated foreign rates, otherwise fetch by posting date, expense account, account currency and company.

**Refused when**

- The expense account cannot be read during the lookup: the user is told to select a correct account.
- A row still has no exchange rate: the user is told the rate is mandatory for that row.

**Edge cases**

- A foreign-currency cost with no rate on record is booked at a rate of 1.

**Evidence** [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`; [journal_entry.py L1790–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1790-L1795) `get_exchange_rate`; [journal_entry.py L1805–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1805-L1817) `get_exchange_rate`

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

### E-CTL-ACC-355 · Tax grid: rate or amount required by charge type

`defaulting` · trigger `client` · applies to Forms that call setup_tax_validations, Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

In the browser, a tax row whose `charge_type` is `Actual` has `tax_amount` editable and mandatory and `rate` read-only and optional. Any other charge type, including an empty one, has `rate` editable and mandatory and `tax_amount` read-only and optional. This is applied when a Sales or Purchase Taxes and Charges grid row is rendered, when a row is opened in its expanded form, and after `charge_type` changes (on the open row if there is one, otherwise on the changed grid row). On form validation the column-level mandatory flags of both `rate` and `tax_amount` are switched off.

**Conditions**

- The grid-row render hook acts only on rows of Sales Taxes and Charges or Purchase Taxes and Charges.
- The mandatory flags are cleared on validate only when the form has a `taxes` field definition.

**Porting notes**

- These are input constraints in the browser only; a server implementation cannot rely on them.

**Evidence** [accounts.js L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L9-L22) `erpnext.accounts.taxes.setup_tax_validations`; [accounts.js L52–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L52-L79) `erpnext.accounts.taxes.setup_tax_validations`; [accounts.js L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L167-L176) `erpnext.accounts.taxes.setup_tax_filters`

---

<a id="e-ctl-acc-356"></a>

### E-CTL-ACC-356 · Tax grid account and cost center filters

`defaulting` · trigger `client` · applies to Forms that call setup_tax_validations and have a taxes table · confidence high

When a form with a `taxes` field loads, the browser limits the tax row `account_head` search to accounts of the document company whose account type is Tax or Chargeable, plus one more group that depends on the form tax table name. If the tax table is `Sales Taxes and Charges` the extra type is Expense Account. For any other value the extra types are Income Account and Expenses Included In Valuation. The tax row `cost_center` search is limited to non-group cost centers of the document company.

**Conditions**

- The form has a `taxes` field.
- The account search uses the server query `tax_account_query`.

**Edge cases**

- A form whose script sets the tax table to `Advance Taxes and Charges` (Payment Entry) takes the non-sales branch.

**Porting notes**

- These filters only restrict the picker in the browser.

**Evidence** [accounts.js L23–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L23-L51) `erpnext.accounts.taxes.setup_tax_validations`; [payment_entry.js L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L5-L8) `<module>`

---

<a id="e-ctl-acc-357"></a>

### E-CTL-ACC-357 · Browser check of charge type and reference row

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Delivery Note, Purchase Receipt, Payment Entry, Sales Taxes and Charges Template, Purchase Taxes and Charges Template, transaction previews · confidence high

When `row_id`, `rate`, `tax_amount`, `charge_type` or `included_in_print_rate` of a tax row changes, the browser checks the row. A row with an `account_head` but no description first gets the account name with its last segment after a spaced hyphen removed. Then only the first matching case below applies, and a failing case clears the offending field, marks the form invalid, refreshes the taxes table and raises the message.

**Conditions**

- No `charge_type` while `row_id`, `rate` or `tax_amount` is truthy.
- `charge_type` is `Actual`, `On Net Total` or `On Paid Amount` and `row_id` is set.
- `charge_type` is `On Previous Row Amount` or `On Previous Row Total` and `row_id` is set: row index 1 is rejected, and a `row_id` greater than or equal to the current index is rejected.
- The form-side change handlers apply only on forms whose scripts call `setup_tax_filters` for their tax row type.

**Refused when**

- Missing charge type with a reference, rate or amount: `row_id` is blanked, `rate` and `tax_amount` are set to zero and the user is asked to choose a charge type first.
- A reference row on `Actual`, `On Net Total` or `On Paid Amount`: `row_id` is blanked and the user is told a row may only be referenced by the two previous-row types.
- A previous-row type with a reference on the first row: `charge_type` is blanked and the user is told it cannot be used on the first row.
- A `row_id` that points to the current or a later row: `row_id` is blanked and the user is told so.

**Edge cases**

- A previous-row type with no `row_id`, even on the first row, passes this check, so the form does not flag a missing reference. The preview calculation later fills in the preceding row below the first row and refuses the first row ([E-CTL-ACC-377](/kb/rules/e-ctl-acc-4/#e-ctl-acc-377)), while the server check requires a populated earlier `row_id` ([E-CTL-ACC-190](/kb/rules/e-ctl-acc-2/#e-ctl-acc-190)).
- The internal branch for a missing reference can never run because it sits inside a test that already requires a reference.
- `On Item Quantity` with a `row_id` is not rejected here.
- An account name without a spaced hyphen yields an empty default description.

**Evidence** [accounts.js L81–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L81-L128) `erpnext.accounts.taxes.validate_taxes_and_charges`; [accounts.js L158–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L158-L176) `erpnext.accounts.taxes.setup_tax_filters`; [accounts.js L177–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L177-L187) `erpnext.accounts.taxes.setup_tax_filters`; [sales_invoice.js L8–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L8-L11) `<module>`; [purchase_invoice.js L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L9-L10) `<module>`; [sales_order.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L6-L7) `<module>`; [purchase_order.js L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L9-L10) `<module>`; [quotation.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L6-L7) `<module>`; [delivery_note.js L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L12-L13) `<module>`; [purchase_receipt.js L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L8-L9) `<module>`; [payment_entry.js L7–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L7-L8) `<module>`; [sales_taxes_and_charges_template.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L5-L6) `<module>`; [purchase_taxes_and_charges_template.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L5-L6) `<module>`; [accounts_controller.py L3980–3994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3980-L3994) `validate_taxes_and_charges`

---

<a id="e-ctl-acc-358"></a>

### E-CTL-ACC-358 · Choosing a tax account fills rate and description

`defaulting` · trigger `client` · applies to Tax child rows in forms that call setup_tax_filters · confidence high

When `account_head` changes on a tax row of a document that is not submitted, the browser acts as follows. Without a `charge_type` it tells the user to choose one first and blanks the account. With a charge type and a non-empty account it reads the account through `get_tax_rate`, overwrites `description` with the account name, and, unless the charge type is `Actual`, sets `rate` to the account tax rate or zero.

**Conditions**

- The row `docstatus` is not 1 (submitted rows are ignored entirely).
- The server read is permission checked by [E-CTL-ACC-182](/kb/rules/e-ctl-acc-2/#e-ctl-acc-182).

**Edge cases**

- Clearing the account does nothing further.
- The description is overwritten even if the user had typed one.

**Evidence** [accounts.js L130–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L130-L157) `erpnext.accounts.taxes.setup_tax_filters`

---

<a id="e-ctl-acc-359"></a>

### E-CTL-ACC-359 · Browser checks for a tax included in the item price

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Delivery Note, Purchase Receipt, Payment Entry, Sales Taxes and Charges Template, Purchase Taxes and Charges Template, transaction previews · confidence high

For a tax row with `included_in_print_rate` set, the browser applies the first matching case: an `Actual` charge is rejected; an `On Previous Row Amount` charge whose referenced row is not itself inclusive is rejected; an `On Previous Row Total` charge is rejected when any row from the first through the referenced row is exclusive; otherwise a row with category `Valuation` is rejected. The two previous-row tests need the form object. When the user toggles the flag, the reference checks of [E-CTL-ACC-357](/kb/rules/e-ctl-acc-3/#e-ctl-acc-357) run first, and on any failure the flag is reset to off, refreshed and the error passed on. The same checks run for every tax row at the start of a preview calculation ([E-CTL-ACC-371](/kb/rules/e-ctl-acc-4/#e-ctl-acc-371)).

**Conditions**

- `included_in_print_rate` converts to a non-zero integer.

**Refused when**

- An inclusive `Actual` row is refused and the row number is named.
- An inclusive previous-amount row whose referenced row is exclusive is refused, naming the row that must also be inclusive.
- An inclusive previous-total row with any exclusive row at or above the reference is refused, naming the range of rows that must also be inclusive.
- An inclusive row of category `Valuation` is refused.

**Edge cases**

- Because the previous-total case consumes the whole branch, a passing or failing `On Previous Row Total` row is never tested for the `Valuation` category, while a previous-amount row with an inclusive reference still is.
- A previous-amount row with an empty `row_id` makes the lookup of the referenced row fail with a script error instead of a message.

**Evidence** [accounts.js L177–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L177-L231) `erpnext.accounts.taxes.validate_inclusive_tax`; [taxes_and_totals.js L330–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L330-L337) `TaxesAndTotals.initialize_taxes`; [sales_invoice.js L8–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L8-L11) `<module>`; [purchase_invoice.js L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L9-L10) `<module>`; [sales_order.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L6-L7) `<module>`; [purchase_order.js L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L9-L10) `<module>`; [quotation.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L6-L7) `<module>`; [delivery_note.js L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L12-L13) `<module>`; [purchase_receipt.js L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L8-L9) `<module>`; [payment_entry.js L7–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L7-L8) `<module>`; [sales_taxes_and_charges_template.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L5-L6) `<module>`; [purchase_taxes_and_charges_template.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L5-L6) `<module>`

---

<a id="e-ctl-acc-360"></a>

### E-CTL-ACC-360 · Refetch advances when allocation options change

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice · confidence high

When `allocate_advances_automatically` or `only_include_allocated_payments` changes, the form triggers `fetch_advances`. Only if `allocate_advances_automatically` is on does the browser call the document method `set_advances` and then refresh the `advances` table. Turning automatic allocation off leaves the existing advance rows untouched.

**Conditions**

- `allocate_advances_automatically` is truthy when `fetch_advances` runs.

**Settings**

- Document field `allocate_advances_automatically` gates the refetch.

**Evidence** [accounts.js L233–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L233-L257) `erpnext.accounts.payment_triggers.setup`; [sales_invoice.js L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L9-L9) `<module>`; [purchase_invoice.js L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L8-L8) `<module>`

---

<a id="e-ctl-acc-361"></a>

### E-CTL-ACC-361 · Cash or bank account lookup for a mode of payment

`defaulting` · trigger `client` · applies to Purchase Invoice, Payment Entry, Sales Invoice, POS Invoice · confidence high

The helper `get_payment_mode_account` refuses when the form has no company, does nothing for an empty mode of payment, and otherwise asks `get_bank_cash_account` for the account of that mode in the company and hands a returned account to the caller. Purchase Invoice and Payment Entry use it for their header mode of payment. The shared setup for Sales Invoice and POS Invoice registers a `mode_of_payment` handler under the parent document type, while changes on payment child rows are dispatched under the child document type `Sales Invoice Payment`. The row account on those forms is therefore filled by the separate child handler, which calls the document method `set_account_for_mode_of_payment` and refreshes `payments`.

**Conditions**

- The company check runs before the empty-mode check.

**Refused when**

- The form has no company: the user is asked to select a company first.

**Edge cases**

- An empty server response leaves the account unchanged.

**Porting notes**

- Do not rely on the parent-level handler to fill payment rows; implement the child-row behaviour.

**Open questions**

- Whether any customisation adds a parent `mode_of_payment` field that would make the parent-level handler fire.

**Evidence** [accounts.js L259–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L259-L294) `erpnext.accounts.pos.get_payment_mode_account`; [form.js L369–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L369-L381) `watch_model_updates`; [sales_invoice.js L1197–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1197-L1208) `<module>`; [purchase_invoice.js L644–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L644-L644) `<module>`; [payment_entry.js L469–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L469-L469) `<module>`

---

<a id="e-ctl-acc-362"></a>

### E-CTL-ACC-362 · Preview loads round-off accounts and row rounding setting

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

When the transaction controller is set up, the browser empties the list of round-off accounts and, if the form already has a company, asks `get_round_off_applicable_accounts` (passing company, the list and the document) and appends what comes back. It also asks `get_rounding_tax_settings`, which returns `round_row_wise_tax` from Accounts Settings, and stores it as the flag that switches per-item rounding on. The listed accounts have their tax amounts rounded to whole numbers ([E-CTL-ACC-380](/kb/rules/e-ctl-acc-4/#e-ctl-acc-380)).

**Conditions**

- The account request is made only when `company` is set at setup.
- The rounding setting is requested regardless of company.

**Settings**

- Accounts Settings `round_row_wise_tax` switches the preview to per-item, per-tax rounding.
- The regional hook behind `get_regional_round_off_accounts` supplies the accounts; the base implementation returns nothing.

**Porting notes**

- Both requests are asynchronous and not awaited, so a calculation that runs before they return uses an empty account list and a falsy rounding flag.
- The list is loaded at setup only; this routine is not re-run here when the company changes.

**Evidence** [taxes_and_totals.js L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L12-L14) `TaxesAndTotals.setup`; [taxes_and_totals.js L342–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L342-L371) `TaxesAndTotals.fetch_round_off_accounts`; [taxes_and_totals.py L1486–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1486-L1497) `get_round_off_applicable_accounts`; [taxes_and_totals.py L1570–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1570-L1572) `get_rounding_tax_settings`

---

<a id="e-ctl-acc-363"></a>

### E-CTL-ACC-363 · Preview item rate from list price, blanket rate, margin and discount

`calculation` · trigger `client` · applies to item rows of transaction forms · confidence high

When the browser reprices an item row, it starts from `price_list_rate` as a number. On Sales Order, Quotation and Purchase Order rows a truthy `blanket_order_rate` replaces that basis with the blanket rate times `conversion_factor` (1 if empty). The margin is then added: for `margin_type` Percentage the basis is multiplied by one plus the margin over one hundred, and for every other margin type the margin value is added. The result is rounded to the precision of `rate_with_margin`. A truthy `discount_percentage` overwrites `discount_amount` with that share of the rounded value. A truthy discount amount is subtracted, the result is rounded to `rate` precision and written to `rate` through the model, which fires the rate change events.

**Edge cases**

- With no percentage, an existing `discount_amount` is kept and still subtracted.
- The blanket rate changes only the calculation basis; `price_list_rate` is not changed.

**Formula**

rate_with_margin = round(basis × (1 + margin_rate_or_amount / 100)) for Percentage, else round(basis + margin_rate_or_amount). discount_amount = round(rate_with_margin × discount_percentage / 100) when discount_percentage is set. rate = round(rate_with_margin − discount_amount).

**Evidence** [taxes_and_totals.js L16–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L16-L48) `TaxesAndTotals.apply_pricing_rule_on_item`; [transaction.js L991–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L991-L1019) `TransactionController.price_list_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-364"></a>

### E-CTL-ACC-364 · Preview recalculation order for a form

`automation` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice, Quotation, Sales Order, Delivery Note, other transaction forms · confidence high

A browser recalculation first computes totals including the header discount ([E-CTL-ACC-365](/kb/rules/e-ctl-acc-4/#e-ctl-acc-365)), then waits for shipping charges ([E-CTL-ACC-374](/kb/rules/e-ctl-acc-4/#e-ctl-acc-374)), then runs the document-type specific follow-ups in a fixed order and finally refreshes all fields.

**Conditions**

- Each follow-up runs only for the document types and states listed in its step.

**Steps**

1. Compute totals and discounts, then await shipping.
2. For Sales Invoice, POS Invoice and Purchase Invoice with `docstatus` below 2 and not a return, total the advances and recompute outstanding, passing on `update_paid_amount` ([E-CTL-ACC-388](/kb/rules/e-ctl-acc-4/#e-ctl-acc-388)).
3. For Sales Invoice and POS Invoice with `is_pos` and `is_return`, await the refund tender allocation ([E-CTL-ACC-390](/kb/rules/e-ctl-acc-4/#e-ctl-acc-390)) and then total the payments.
4. For Quotation, Sales Order, Delivery Note and Sales Invoice, compute commission and then sales contribution.
5. For a Purchase Invoice return whose `grand_total` is negative and greater than `paid_amount`, set `paid_amount` to `grand_total` rounded at grand total precision.
6. Refresh all fields.

**Edge cases**

- The Purchase Invoice return adjustment fires when the recorded payment is larger in magnitude than the return total.

**Evidence** [taxes_and_totals.js L50–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L89) `TaxesAndTotals.calculate_taxes_and_totals`

---
