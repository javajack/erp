---
title: "E-STK-LEDGER: rules 361 to 480"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-361"></a>

### E-STK-LEDGER-361 · Transfer sales cost to purchases

`calculation` · trigger `called-by:get_incoming_rate_for_inter_company_transfer` · applies to Stock Ledger Entry · confidence high

Use the original detail link named for the scrubbed child type when present, otherwise the current detail. Purchase Receipt looks for a delivery note detail then packed delivery component. Other types use a sales invoice detail. Read its incoming rate or start at zero without a reference. Return it unchanged for outbound or rejected movements. For accepted stock add detail landed costs per absolute movement unit.

**Conditions**

- No landed amount is added for zero stock quantity.

**Formula**

Accepted rate = linked incoming rate + `landed_cost_voucher_amount` / absolute quantity for nonzero units.

**Evidence** [stock_ledger.py L3654–3690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3654-L3690) `get_incoming_rate_for_inter_company_transfer`; [stock_ledger.py L3693–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3693-L3699) `get_landed_cost_rate`

**Tests cited** `TestStockLedgerEntry.test_transfer_invariants`

---

<a id="e-stk-ledger-362"></a>

### E-STK-LEDGER-362 · Sum earlier ledger changes

`calculation` · trigger `called-by:get_stock_value_difference` · applies to Stock Ledger Entry · confidence high

For the active item and warehouse sum value changes using the combined posting instant. With creation include equal instants only for earlier creations. Without it include the full instant. Exclude supplied detail while retaining null details, otherwise exclude supplied voucher number. Default the result to floating zero.

**Conditions**

- Detail exclusion takes precedence over voucher exclusion.

**Formula**

Cumulative amount = sum of eligible `stock_value_difference`.

**Evidence** [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `get_stock_value_difference`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`

---

<a id="e-stk-ledger-363"></a>

### E-STK-LEDGER-363 · Price tracked issue children

`calculation` · trigger `called-by:get_serial_from_sabb` · applies to Stock Ledger Entry · confidence high

Request-cache bundle children by parent in index order. A serial takes its absolute mapped incoming rate or zero. Other rows use absolute batch average unless a queue exists for FIFO or LIFO and the batch is pooled. In that case withdraw negative movement by magnitude or append a nonnegative layer at absolute batch average. Serialize the resulting queue onto the child. Resolve the method for this item and company under [E-STK-LEDGER-156](/kb/rules/e-stk-ledger-2/#e-stk-ledger-156). Decode the provider queue when present and measure value before and after withdrawal using [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054). The withdrawal uses no outgoing price preference. A missing batch average converts to zero.

**Conditions**

- Queue mutation requires all three queue, method and pooled batch tests.

**Formula**

Queue issue rate = absolute queue value change / absolute movement quantity.

**Evidence** [stock_ledger.py L3741–3747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3741-L3747) `get_serial_from_sabb`; [stock_ledger.py L3740–3740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3740-L3740) `<module>`; [stock_ledger.py L3750–3784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3750-L3784) `get_incoming_rate_for_serial_and_batch`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-364"></a>

### E-STK-LEDGER-364 · Identify production outputs

`validation` · trigger `called-by:is_repack_entry` · applies to Stock Ledger Entry · confidence high

Recognize repack by cached Stock Entry purpose and the broader production category by Manufacture or Repack. A manufactured finished good specifically requires a positive Stock Entry movement, Manufacture purpose and a marked finished detail.

**Conditions**

- Only the finished-good check requires a positive signed quantity and detail flag.

**Evidence** [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-365"></a>

### E-STK-LEDGER-365 · Trust a serial reconciliation balance

`validation` · trigger `called-by:has_correct_data` · applies to Stock Ledger Entry · confidence high

Request the previous pair balance at the posting time excluding the named entry. With no predecessor or a falsy balance accept the data. Otherwise require an active negative movement for the same voucher detail. A missing negative leg returns false. Use the last active pair row through that posting instant by descending posting and creation, without a lock or creation cutoff. This may select a later sibling. The negative leg lookup has no additional item, warehouse, time or voucher condition.

**Conditions**

- A nonzero preceding balance activates the detail check.

**Evidence** [stock_ledger.py L3805–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3805-L3827) `has_correct_data`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-366"></a>

### E-STK-LEDGER-366 · Offer bin recalculation

`permission` · trigger `client` · applies to Bin · confidence high

On refresh show recalculation only to users with Repost Item Valuation write permission. Invoke the document method with the form frozen and show a two-second success alert on callback.

**Conditions**

- No write permission means no button.

**Evidence** [bin.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.js#L4-L25) `<module>`

---

<a id="e-stk-ledger-367"></a>

### E-STK-LEDGER-367 · Filter request choices

`integration` · trigger `client` · applies to Repost Item Valuation · confidence high

On setup limit warehouse choices to leaves and additionally match a supplied company. Offer Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice, Stock Entry, Stock Reconciliation and Subcontracting Receipt as voucher types. Install a submitted same-company voucher filter only if company exists at setup.

**Conditions**

- No voucher number filter is installed by this block without a company.

**Evidence** [repost_item_valuation.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L4-L42) `<module>`

---

<a id="e-stk-ledger-368"></a>

### E-STK-LEDGER-368 · Reset incompatible inputs

`defaulting` · trigger `client` · applies to Repost Item Valuation · confidence high

Changing to Transaction clears item and warehouse. Changing to Item and Warehouse clears voucher type and number. Changes to either voucher field request company resolution only when both are present.

**Conditions**

- Other basis values clear nothing.

**Evidence** [repost_item_valuation.js L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L49-L63) `<module>`; [repost_item_valuation.js L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L169-L182) `<module>`

---

<a id="e-stk-ledger-369"></a>

### E-STK-LEDGER-369 · Render live request progress

`state` · trigger `client` · applies to Repost Item Valuation · confidence high

Subscribe during setup unless Completed and display progress on refresh unless Completed. Process events only for the same named In Progress document. A truthy index replaces index and item list from the payload. A truthy posted count replaces posted and total voucher counts. Reset and redraw the dashboard even if neither count changes.

**Conditions**

- Zero counters do not replace prior values.

**Evidence** [repost_item_valuation.js L44–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L44-L47) `<module>`; [repost_item_valuation.js L65–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L65-L86) `<module>`; [repost_item_valuation.js L100–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L100-L102) `<module>`

---

<a id="e-stk-ledger-370"></a>

### E-STK-LEDGER-370 · Offer manual recovery

`automation` · trigger `client` · applies to Repost Item Valuation · confidence high

On refresh a submitted Failed request gets a primary restart action that calls the document method and reloads on callback. A submitted Queued request gets the site-wide execution action and reports a background start only on a truthy response.

**Conditions**

- Other statuses and unsubmitted documents get neither action.

**Evidence** [repost_item_valuation.js L88–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L88-L120) `<module>`; [repost_item_valuation.js L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L159-L167) `<module>`

**Tests cited** `TestStockRepostingSettings.test_manual_start_outside_timeslot_is_not_reported_as_started`

---

<a id="e-stk-ledger-371"></a>

### E-STK-LEDGER-371 · Compute progress bars

`calculation` · trigger `client` · applies to Repost Item Valuation · confidence high

Parse the saved work list for its length or use zero. Show pair progress only above one row outside Item and Warehouse mode. Show voucher progress independently only for truthy posted count. Use integer counters, round percentages to 2 places and substitute 0.5 for a falsy result.

**Conditions**

- The voucher denominator has no separate zero guard.

**Formula**

Pair percent = 100 × `current_index` / list length. Voucher percent = 100 × `vouchers_posted` / `total_vouchers`.

**Evidence** [repost_item_valuation.js L122–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L122-L157) `<module>`

---

<a id="e-stk-ledger-372"></a>

### E-STK-LEDGER-372 · Color and restart list rows

`integration` · trigger `client` · applies to Repost Item Valuation · confidence high

Use green for Completed, red for Queued or Failed, orange for In Progress and blue otherwise. The named states filter by status. On load add a bulk restart action for selected Failed entries. Load status, name, voucher type and voucher number. The blue fallback supplies a boolean indicator argument instead of a status equality filter.

**Conditions**

- The selection call filters for Failed.

**Evidence** [repost_item_valuation_list.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation_list.js#L1-L27) `<module>`

---

<a id="e-stk-ledger-373"></a>

### E-STK-LEDGER-373 · Offer generation by state

`automation` · trigger `client` · applies to Stock Closing Entry · confidence high

On refresh show generation for Queued or Failed and regeneration for Completed or Outdated. Both calls freeze the form and reload after callback. Other states show neither action. The list uses the status as a filter and derives color through the framework.

**Conditions**

- The buttons depend on status alone.

**Evidence** [stock_closing_entry.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.js#L4-L39) `<module>`; [stock_closing_entry_list.js L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry_list.js#L1-L10) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-374"></a>

### E-STK-LEDGER-374 · Hide the secondary action

`integration` · trigger `client` · applies to Stock Ledger Entry · confidence high

Whenever the ledger entry form refreshes, hide the page’s secondary button without a role or status test.

**Evidence** [stock_ledger_entry.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.js#L4-L8) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-375"></a>

### E-STK-LEDGER-375 · Offer conversion on refresh

`integration` · trigger `client` · applies to Stock Reposting Settings · confidence high

Every refresh adds an item-based conversion action. Invoke the settings document conversion method and reload only when the response carries no exception.

**Conditions**

- The button has no local enablement check.

**Porting notes**

- The client option is spelled `frezz`. The call does not establish that the form actually freezes.

**Evidence** [stock_reposting_settings.js L4–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.js#L4-L23) `<module>`

---

<a id="e-stk-ledger-376"></a>

### E-STK-LEDGER-376 · Define a bin

`data-model` · trigger `called-by:schema` · applies to Bin · confidence high

Use a random hash name and required read-only Item and Warehouse links. All balances and commitments are read-only floats. Explicitly default actual, ordered, requested, sales-reserved and reserved stock to zero. Link stock unit to UOM and fetch company from warehouse. Hide the toolbar, enable quick entry and order by ascending creation using item as title. Store valuation rate and stock value as read-only floats. Use item and warehouse as search fields.

**Evidence** [bin.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L24-L48) `<module>`; [bin.json L1–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L1-L103) `<module>`; [bin.json L104–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L104-L170) `<module>`; [bin.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L191-L197) `<module>`; [bin.json L222–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L222-L232) `<module>`; [bin.json L271–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L271-L278) `<module>`; [bin.json L104–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L104-L197) `<module>`

---

<a id="e-stk-ledger-377"></a>

### E-STK-LEDGER-377 · Restrict bin operations

`permission` · trigger `called-by:schema` · applies to Bin · confidence high

Sales User, Purchase User and Stock User can read, report, print and email. Stock Manager, Purchase Manager and Sales Manager receive read and report rights. No listed role receives direct mutation rights.

**Evidence** [bin.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L24-L48) `<module>`; [bin.json L233–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L233-L270) `<module>`

---

<a id="e-stk-ledger-378"></a>

### E-STK-LEDGER-378 · Define request identity and scope

`data-model` · trigger `called-by:schema` · applies to Repost Item Valuation · confidence high

Use a submittable hash-named record with import and bulk edit enabled. Require basis defaulting to Transaction and always require posting date. For Transaction show and require document type and its dynamic voucher link, fetching date and time as read-only from the voucher. For Item and Warehouse show and require both corresponding links. Fetch company from warehouse. Item and Warehouse mode leaves both posting fields editable. The posting time and company lack a mandatory flag.

**Conditions**

- The fields shown and required change with basis.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L1-L11) `<module>`; [repost_item_valuation.json L47–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L47-L150) `<module>`; [repost_item_valuation.json L292–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L292-L302) `<module>`

---

<a id="e-stk-ledger-379"></a>

### E-STK-LEDGER-379 · Initialize request options and progress

`defaulting` · trigger `called-by:schema` · applies to Repost Item Valuation · confidence high

Read-only status starts Queued and permits In Progress, Completed, Skipped, Failed and Cancelled. Negative stock defaults on. Landed cost, zero rate, hidden recalculation, hidden unchanged skipping, scheduler origin, recreation and accounting-only switches default off. Show recreation and accounting-only for Transaction, reference for accounting-only, error section for Failed and scheduler marker only when true. Do not copy status, amendment link, error, scheduler flag, work list, indices, totals, posted count or progress attachment. Hide work list and indices, default accounting index to zero and keep progress fields read-only. Keep the accounting reference read-only, hide the voucher progress section and suppress the list and current item index in print.

**Conditions**

- The amendment link is read-only and hidden in print.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L79–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L79-L115) `<module>`; [repost_item_valuation.json L151–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L151-L234) `<module>`; [repost_item_valuation.json L235–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L235-L290) `<module>`

---

<a id="e-stk-ledger-380"></a>

### E-STK-LEDGER-380 · Assign request permissions

`permission` · trigger `called-by:schema` · applies to Repost Item Valuation · confidence high

System Manager, Stock Manager and Accounts Manager can create, read, write, delete, submit, email, export, print, report and share. Only the first two receive cancel permission and no listed role receives amend permission. Sort newest creation first.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L303–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L303-L350) `<module>`

---

<a id="e-stk-ledger-381"></a>

### E-STK-LEDGER-381 · Define closing snapshots

`data-model` · trigger `called-by:schema` · applies to Stock Closing Balance · confidence high

The copy-enabled list record has read-only fields and no explicit naming series or required fields. Link item, warehouse, batch, company, closing, group and stock unit. Store item name, separate date and time, timestamp, floating quantity, dimension key and ageing queue. Rate and balance use company default currency. The change is Currency without a specific currency option. Hide the toolbar.

**Evidence** [stock_closing_balance.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.py#L8-L36) `<module>`; [stock_closing_balance.json L1–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.json#L1-L135) `<module>`; [stock_closing_balance.json L136–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.json#L136-L243) `<module>`

---

<a id="e-stk-ledger-382"></a>

### E-STK-LEDGER-382 · Restrict snapshot operations

`permission` · trigger `called-by:schema` · applies to Stock Closing Balance · confidence high

Stock User and Accounts Manager can read, export and report. Only Stock User also receives print permission. Neither has write access through these grants. Sort by creation descending.

**Evidence** [stock_closing_balance.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.py#L8-L36) `<module>`; [stock_closing_balance.json L244–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.json#L244-L262) `<module>`

---

<a id="e-stk-ledger-383"></a>

### E-STK-LEDGER-383 · Define closing headers

`naming` · trigger `called-by:schema` · applies to Stock Closing Entry · confidence high

Enable submission and renaming and use the CBAL-.##### naming series. Require company and ending date. Show a read-only status defaulting to Draft with Queued, In Progress, Completed, Outdated, Failed and Cancelled alternatives. Keep start and prior amendment link read-only and uncopied, hiding the amendment link from print. Derive the start as the day after the greatest ending date among other submitted company closings, regardless of processing status. Without such a closing use the earliest submitted active company ledger date, substituting the requested end for missing or later history.

**Conditions**

- An end date is required and cannot exceed today. When a preceding closing exists its ending date must be strictly earlier.

**Refused when**

- Reject a future end as beyond today.
- When deriving the start, reject a missing end as required.
- Reject equal or earlier ends and identify the latest closing and its end.

**Evidence** [stock_closing_entry.py L106–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L106-L121) `<module>`; [stock_closing_entry.json L1–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.json#L1-L84) `<module>`; [stock_closing_entry.py L140–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L140-L143) `StockClosingEntry.validate`; [stock_closing_entry.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L145-L147) `StockClosingEntry.validate_to_date`; [stock_closing_entry.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L149-L155) `StockClosingEntry.set_from_date`; [stock_closing_entry.py L156–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L156-L184) `StockClosingEntry.set_from_date`

**Tests cited** `TestStockClosingEntryDates.test_company_is_mandatory`, `TestStockClosingEntryDates.test_from_date_follows_previous_closing`, `TestStockClosingEntryDates.test_first_closing_starts_from_first_stock_ledger_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-384"></a>

### E-STK-LEDGER-384 · Grant closing operations

`permission` · trigger `called-by:schema` · applies to Stock Closing Entry · confidence high

System Manager, Stock User and Stock Manager can create, read, write, submit, cancel, amend, delete, share, email, export, print and report. Order the list by creation descending.

**Evidence** [stock_closing_entry.py L106–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L106-L121) `<module>`; [stock_closing_entry.json L85–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.json#L85-L136) `<module>`

**Tests cited** `TestStockClosingEntry.test_non_administrator_can_generate_closing_balance`

---

<a id="e-stk-ledger-385"></a>

### E-STK-LEDGER-385 · Define movement records

`data-model` · trigger `called-by:schema` · applies to Stock Ledger Entry · confidence high

Use hash naming and allow copying and bulk editing. Store item, warehouse, posting date, time and combined timestamp, company, fiscal year, project, dynamic voucher and detail, dependency, inline tracking and bundle. Keep movement and balance as floats with a stock unit link. Incoming, outgoing and valuation rates, stock value and change use company default currency. Hide the toolbar and omit the queue from print. The schema specifies no mandatory fields or submission flag. The queue is read-only. Default cancellation, recalculation, both tracking flags, adjustment and automatic bundle creation to zero. Fetch tracking from Item, hide cancellation from reports, omit the read-only recalculation flag when copying and show the automatic marker only for a linked bundle. Controller validation requires warehouse, posting date, voucher type, voucher number and company, plus nonzero movement unless this is Stock Reconciliation.

**Conditions**

- The mandatory controller checks apply during validation. The movement exemption applies only to Stock Reconciliation.

**Refused when**

- Refuse the first missing required header field and identify its label.
- Refuse a falsy movement quantity outside Stock Reconciliation and request the actual quantity.

**Evidence** [stock_ledger_entry.py L43–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43-L85) `<module>`; [stock_ledger_entry.json L3–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L3-L151) `<module>`; [stock_ledger_entry.json L152–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L152-L281) `<module>`; [stock_ledger_entry.json L302–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L302-L362) `<module>`; [stock_ledger_entry.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L92-L99) `StockLedgerEntry.validate`; [stock_ledger_entry.py L319–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L319-L326) `StockLedgerEntry.validate_mandatory`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-386"></a>

### E-STK-LEDGER-386 · Initialize movement flags

`defaulting` · trigger `called-by:schema` · applies to Stock Ledger Entry · confidence high

Default cancellation, rate recalculation, serial and batch tracking, adjustment and automatic bundle flags to zero. Fetch tracking flags from the item. Show automatic bundle creation only when a bundle exists, hide cancellation from reports and omit the read-only recalculation flag when copying.

**Conditions**

- The automatic marker depends on `serial_and_batch_bundle`.

**Evidence** [stock_ledger_entry.py L43–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43-L85) `<module>`; [stock_ledger_entry.json L270–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L270-L281) `<module>`; [stock_ledger_entry.json L302–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L302-L349) `<module>`

---

<a id="e-stk-ledger-387"></a>

### E-STK-LEDGER-387 · Restrict movement operations

`permission` · trigger `called-by:schema` · applies to Stock Ledger Entry · confidence high

Stock User receives read, export, print and report rights. Accounts Manager receives read, export and report. Neither has direct write permission. Sort by newest creation first.

**Evidence** [stock_ledger_entry.py L43–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43-L85) `<module>`; [stock_ledger_entry.json L363–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L363-L382) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-388"></a>

### E-STK-LEDGER-388 · Define scheduling controls

`data-model` · trigger `called-by:schema` · applies to Stock Reposting Settings · confidence high

Use one change-tracked settings record. Time limits default off. When enabled display and require start and end and offer a blank or any weekday as optional exemption. Allow a notification Role link. System Manager alone receives create, delete, email, print, read, share and write permissions. The schema also enables bulk editing and renaming.

**Conditions**

- Only the limit switch makes the times mandatory.

**Evidence** [stock_reposting_settings.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L10-L32) `<module>`; [stock_reposting_settings.json L1–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L1-L79) `<module>`; [stock_reposting_settings.json L133–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L133-L159) `<module>`

---

<a id="e-stk-ledger-389"></a>

### E-STK-LEDGER-389 · Initialize processing switches

`defaulting` · trigger `called-by:schema` · applies to Stock Reposting Settings · confidence high

Item-based processing starts enabled. Show parallel processing and separate accounting only with item-based processing and default both off. Show parallel count only when both item and parallel switches equal 1 and default it to 4. Weekly automatic repair and the option to derive legacy serial cost from inward transactions instead of the serial master default off.

**Conditions**

- The count visibility test uses strict numeric equality.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` describes the legacy pricing choice.

**Evidence** [stock_reposting_settings.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L10-L32) `<module>`; [stock_reposting_settings.json L63–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L131) `<module>`

---

<a id="e-stk-ledger-390"></a>

### E-STK-LEDGER-390 · Look up effective standard cost

`defaulting` · trigger `called-by:Bin.set_stock_values_from_ledger` · applies to Bin, Stock Ledger Entry · confidence high

For bin refresh use today. For ledger valuation use the posting date. Within the company and item take the latest submitted cost effective by that day, breaking ties by newest creation. No eligible row returns null, which bin multiplication converts to floating zero.

**Conditions**

- Only Standard Cost takes this path.

**Evidence** [bin.py L71–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L71-L76) `Bin.set_stock_values_from_ledger`; [bin.py L308–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L308-L313) `update_qty`; [stock_ledger.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1512-L1515) `update_entries_after.process_standard_cost`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-391"></a>

### E-STK-LEDGER-391 · Reserve work order inputs

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_production` · applies to Bin · confidence high

For the item and source warehouse use submitted orders outside Stopped, Completed and Closed with target demand above transferred or consumed units. Exclude items made by an earlier operation of the same order. When completion uses Manufactured Qty and process loss is positive, scale required units by ordered plus lost units over ordered units and round upward for whole-number stock units. Otherwise retain required units. Subtract transferred units when transfer is required or consumed units when skipped and cap the result at demand remaining after subcontracting. An earlier operation must produce this input on the same order at an index below the input’s operation row. The bin leaves plan checking off and supplies no plan list. The optional plan-check path sums original requirements for submitted orders with a non-null plan, bypassing status, prior operation and usage tests. A nonempty plan list restricts either path. A falsy sum returns zero.

**Conditions**

- Only rows without an earlier producing operation qualify.

**Settings**

- UOM `must_be_whole_number` selects upward rounding of the scaled target.

**Formula**

Reservation = sum of max(0, min(target − applicable usage, target − `subcontracted_qty`)).

**Evidence** [bin.py L148–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L157) `Bin.update_reserved_qty_for_production`; [work_order.py L4406–4461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4406-L4461) `get_reserved_qty_for_production`; [work_order.py L4464–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4464-L4478) `_target_required_qty`; [work_order.py L4481–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4481-L4492) `_earlier_operation_making_item`

---

<a id="e-stk-ledger-392"></a>

### E-STK-LEDGER-392 · Avoid double reservation by plan

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_production_plan` · applies to Bin · confidence high

Combine required bill-of-material quantities of material request plan items and required in-house subassembly quantities by submitted plan outside Completed and Closed and warehouse, using finished goods warehouse for subassemblies. No plan gives null. Per plan subtract submitted work order required inputs at matching nonblank source warehouses, flooring each remainder at zero. Deduct any still unmatched work order demand across warehouses in proportion to remaining demand and sum the requested warehouse shares.

**Conditions**

- A zero total remainder contributes zero.

**Formula**

Matched = total plan − total remaining. Unmatched = min(total order requirements − matched, total remaining). Contribution = warehouse remaining × (1 − unmatched / total remaining).

**Evidence** [bin.py L112–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L112-L126) `Bin.update_reserved_qty_for_production_plan`; [production_plan.py L2992–3004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2992-L3004) `get_reserved_qty_for_production_plan`; [production_plan.py L3007–3019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3007-L3019) `_get_remaining_reserved_qty`; [production_plan.py L3022–3025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3022-L3025) `_get_plan_reservations`; [production_plan.py L3028–3042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3028-L3042) `_get_material_request_plan_query`; [production_plan.py L3045–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3045-L3063) `_get_sub_assembly_plan_query`; [production_plan.py L3066–3067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3066-L3067) `_is_open_plan`; [production_plan.py L3070–3090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3070-L3090) `_get_work_order_reservations`; [production_plan.py L3093–3098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3093-L3098) `_group_by_plan_and_warehouse`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-393"></a>

### E-STK-LEDGER-393 · Compute explicit reservation balance

`calculation` · trigger `called-by:Bin.update_reserved_stock` · applies to Bin · confidence high

Sum submitted reservation entries for the item whose delivered quantity is below reserved quantity. Restrict by warehouse when supplied. Group by item and warehouse and use the first total or zero if empty.

**Conditions**

- Fully delivered reservations are excluded.

**Formula**

Total = sum of `reserved_qty` − `delivered_qty` − `transferred_qty` − `consumed_qty` per qualifying row.

**Evidence** [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

---

<a id="e-stk-ledger-394"></a>

### E-STK-LEDGER-394 · Count losses toward production

`calculation` · trigger `called-by:get_planned_qty` · applies to Bin · confidence high

For each submitted Work Order matching the production item and finished goods warehouse, exclude Stopped, Completed and Closed orders. Subtract produced units from the target. Also subtract process loss unless completion is based on Manufactured Qty. Sum strictly positive remainders only and return the floating result or zero.

**Conditions**

- The work order is submitted and outside Stopped, Completed and Closed.
- The production item and finished goods warehouse match the requested pair and pending units exceed zero.
- The loss deduction is zero for Manufactured Qty and equals the order’s process loss otherwise.
- The loss deduction is zero for Manufactured Qty and equals the order’s process loss otherwise.

**Formula**

Planned units = sum of positive values of `qty` − `produced_qty` − applicable `process_loss_qty`.

**Evidence** [stock_balance.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L276) `get_planned_qty`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-395"></a>

### E-STK-LEDGER-395 · Apply fiscal year precedence

`defaulting` · trigger `validate` · applies to Stock Ledger Entry · confidence high

Use cached enabled fiscal years. For a company include its assigned years and unassigned years, preferring explicit assignments. Within priority sort newest start first. Choose the first period containing the posting date inclusively and replace an inconsistent supplied year on the document with that result.

**Conditions**

- The document is supplied to the validator.

**Refused when**

- If the posting date has no eligible fiscal year, report the date and company and raise `FiscalYearError`.

**Evidence** [stock_ledger_entry.py L389–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L389-L397) `StockLedgerEntry.validate_and_set_fiscal_year`; [utils.py L86–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L96) `get_fiscal_year`; [utils.py L115–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L195) `validate_fiscal_year`

---

<a id="e-stk-ledger-396"></a>

### E-STK-LEDGER-396 · Resolve tracking at submission

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence high

In the bundle processor prioritize serialized items. For active serial entries without a bundle initiate creation. For active batch-only entries without one create on positive auto-batch receipt or positive transit receipt or on negative movement with automatic outward bundles enabled. Otherwise validate an existing active movement’s bundle against item, warehouse and voucher number. Transit requires an active Delivery Note or Sales Invoice and uses the newest created active negative ledger row with the same voucher number, detail and item and a set bundle.

**Conditions**

- Only active tracked movements use these creation and matching paths.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` enables outward batch creation. Item `create_new_batch` enables inward creation.

**Refused when**

- Reject a supplied bundle that does not match the item, warehouse and voucher number, identifying the expected association.

**Evidence** [stock_ledger_entry.py L309–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L309-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L97-L101) `SerialBatchBundle.process_serial_and_batch_bundle`; [serial_batch_bundle.py L103–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L103-L114) `SerialBatchBundle.set_item_details`; [serial_batch_bundle.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L116-L124) `SerialBatchBundle.process_serial_no`; [serial_batch_bundle.py L445–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L445-L463) `SerialBatchBundle.process_batch_no`; [serial_batch_bundle.py L465–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L465-L485) `SerialBatchBundle.validate_item_and_warehouse`; [serial_batch_bundle.py L140–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L140-L156) `SerialBatchBundle.get_transit_package`

---

<a id="e-stk-ledger-397"></a>

### E-STK-LEDGER-397 · Finalize bundle state

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

Check the stock freeze first. Return for the test bypass or an adjustment without a bundle. Landed cost goes directly to final validation. Otherwise process tracking, clear child links and mark voucher bundles and children cancelled on unprotected cancellation, then skip postprocessing if bundle, inline serial and batch are all absent. For a linked draft align a supplied detail, check nonzero movement direction and equality at bundle total quantity precision and submit ignoring voucher validation. Skip serial status and warehouse updates for positive auto-created bundles or absent serials, use latest active history for positive reconciliations and assign batches independently for positive dual tracking. Cancel a linked submitted bundle on unprotected cancellation, then apply the active-entry tracking checks in [E-STK-LEDGER-047](/kb/rules/e-stk-ledger-1/#e-stk-ledger-047) through [E-STK-LEDGER-049](/kb/rules/e-stk-ledger-1/#e-stk-ledger-049). For positive dual tracking group all children of the linked bundle by batch and write that batch to matching serial masters by name, even when the automatic-bundle status exemption applies.

**Conditions**

- After the freeze check only the test override and unbundled adjustment return immediately. Final tracking validation skips entries marked cancelled.
- Protection requires a Sales Invoice with a linked bundle originating from POS Invoice or with the sales invoice itself consolidated, or a Stock Entry with a linked bundle originating from Asset Repair.
- Positive quantities require Inward and negative quantities Outward. A zero movement skips both draft comparisons.
- Status updates require serial tracking and resolved serials without the positive automatic exemption. Batch assignment requires both tracking flags and positive movement.

**Refused when**

- Refuse a nonzero draft movement with the wrong direction and explain the required transaction type.
- Refuse unequal rounded bundle and ledger quantities and identify both totals.
- For active ledger rows refuse bundle children still in draft and identify the unsubmitted bundle.
- A missing item is reported as unknown.
- A template with variants is refused as unable to hold stock.
- An item whose stock flag differs from 1 is refused as nonstock.
- Reject a missing bundle for a tracked item and request tracking data.
- Reject a supplied bundle for an untracked item as disallowed tracking data.

**Evidence** [stock_ledger_entry.py L309–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L309-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L90–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L90-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L518–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L518-L553) `SerialBatchBundle.post_process`; [serial_batch_bundle.py L555–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L555-L561) `SerialBatchBundle.cancel_serial_and_batch_bundle`; [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`; [serial_batch_bundle.py L585–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L585-L593) `SerialBatchBundle.submit_serial_and_batch_bundle`; [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L273–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L273-L310) `SerialBatchBundle.validate_actual_qty`; [serial_batch_bundle.py L487–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L487-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_batch_bundle.py L595–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L595-L612) `SerialBatchBundle.set_warehouse_and_status_in_serial_nos`; [serial_batch_bundle.py L617–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L617-L650) `SerialBatchBundle.update_serial_no_status_warehouse`; [serial_batch_bundle.py L652–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L652-L683) `SerialBatchBundle.update_serial_no_status_for_stock_reco`; [serial_batch_bundle.py L685–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L685-L702) `SerialBatchBundle.set_batch_no_in_serial_nos`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [stock_ledger_entry.py L328–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L328-L347) `StockLedgerEntry.validate_serial_batch_no_bundle`; [stock_ledger_entry.py L349–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L349-L359) `StockLedgerEntry.validate_serial_batch_no_bundle`; [stock_ledger_entry.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L361-L366) `StockLedgerEntry.validate_serial_batch_no_bundle`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-stk-ledger-398"></a>

### E-STK-LEDGER-398 · Respect the original accounting period

`validation` · trigger `called-by:RepostItemValuation.validate_period_closing_voucher` · applies to Repost Item Valuation · confidence high

For a typed request find enabled company accounting periods containing its posting day inclusively with the voucher type marked closed. If any match, allow only a user holding the first result’s nonempty exempted role. Otherwise permit the request.

**Conditions**

- The first result controls exemption even for overlaps.

**Refused when**

- Reject creation or cancellation of accounting movements in the identified closed period.

**Evidence** [repost_item_valuation.py L220–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L220-L231) `RepostItemValuation.validate_period_closing_voucher`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`

---

<a id="e-stk-ledger-399"></a>

### E-STK-LEDGER-399 · Lock direct accounting candidates

`integration` · trigger `called-by:_get_directly_dependent_vouchers` · applies to Repost Item Valuation · confidence high

Select distinct voucher types and numbers on active entries from the request instant inclusive, applying nonempty item and warehouse sets independently and company if supplied. Include the upper boundary when provided. Order by posting timestamp then creation and lock for update.

**Conditions**

- No upper bound applies without a completion instant.

**Evidence** [repost_item_valuation.py L851–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L851-L859) `_get_directly_dependent_vouchers`; [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`

**Tests cited** `TestStockLedgerEntry.test_dependent_gl_entry_reposting`

---

<a id="e-stk-ledger-400"></a>

### E-STK-LEDGER-400 · Resume accounting batches

`state` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence high

Skip empty input. Prefer a nonempty saved voucher list. Otherwise select active ledger rows for the input numbers, optionally by company, group by type and number and order by posting timestamp then creation. Append unmatched input tuples by set difference. Save lists longer than 100 when a request exists. Skip the saved index, process batches of 100 and advance the stored index by full batch length, committing outside tests. For nonempty input first resolve a missing warehouse account map for the company. The index advances even for skipped vouchers.

**Conditions**

- A truthy saved index resumes after that many vouchers.

**Steps**

1. Recover saved voucher order or build it from active ledger history and append unmatched inputs.
2. Save a long list when a request is available and skip the already processed prefix.
3. Process each batch and advance the saved index by the batch length before committing outside tests.

**Edge cases**

- Set difference does not specify order.

**Evidence** [repost_item_valuation.py L788–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L788-L800) `repost_gl_entries`; [repost_item_valuation.py L819–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L819-L824) `repost_gl_entries`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [utils.py L1809–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1809-L1825) `repost_gle_for_stock_vouchers`; [utils.py L1844–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1844-L1852) `repost_gle_for_stock_vouchers`; [utils.py L1855–1865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1855-L1865) `get_stock_vouchers_to_repost_gl`; [utils.py L1891–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1891-L1916) `sort_stock_vouchers_by_posting_date`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`, `TestRepostItemValuation.test_gl_complete_gl_reposting`

---

<a id="e-stk-ledger-401"></a>

### E-STK-LEDGER-401 · Compare regenerated accounts

`validation` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence high

Read active accounting rows from the start date for batch voucher numbers and group by type and number. Skip sources no longer submitted. Normalize negative debit and credit sides in expected entries. Require equal row counts and every expected account to appear. For each same-account comparison with either cost center empty or both equal, reject equality if debit or credit differs at debit precision or 2 by default. Project is fetched but not compared. There is no company or voucher-type restriction on the initial number lookup. Expected entries use each voucher’s inventory account map. Compare only the company-currency debit and credit after rounding each side independently. See [E-STK-LEDGER-434](/kb/rules/e-stk-ledger-4/#e-stk-ledger-434) for normalization.

**Conditions**

- A different pair of nonempty cost centers skips the amount comparison without negating account existence.

**Evidence** [repost_item_valuation.py L819–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L819-L824) `repost_gl_entries`; [utils.py L1820–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1820-L1842) `repost_gle_for_stock_vouchers`; [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`; [utils.py L1982–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1982-L2005) `compare_existing_and_expected_gle`

**Tests cited** `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_gl_complete_gl_reposting`

---

<a id="e-stk-ledger-402"></a>

### E-STK-LEDGER-402 · Replace inconsistent accounting

`posting` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence high

For a submitted source with nonempty expected rows but missing or divergent stored rows delete all GL Entry and Payment Ledger Entry records for its voucher identity then regenerate from the normalized expected rows in replay mode. If no expected rows remain just delete both ledgers. Equal postings and nonsubmitted sources are untouched.

**Conditions**

- The delete is by type and number without a cancellation filter.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Voucher-derived debit accounts | Voucher-derived credit accounts | Expected signed voucher amounts after side normalization | Skip a cancelled source during replay. |
| payment | Voucher payment allocations | Voucher offset allocations | Remove previous voucher allocations with the general ledger | Skip a cancelled source during replay. |

**Evidence** [repost_item_valuation.py L794–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L794-L800) `repost_gl_entries`; [repost_item_valuation.py L819–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L819-L824) `repost_gl_entries`; [utils.py L1825–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1842) `repost_gle_for_stock_vouchers`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1878-L1880) `_delete_gl_entries`; [utils.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1883-L1888) `_delete_accounting_ledger_entries`

**Tests cited** `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_gl_complete_gl_reposting`, `TestRepostItemValuation.test_duplicate_ple_on_repost`

---

<a id="e-stk-ledger-403"></a>

### E-STK-LEDGER-403 · Recompute project material consumption

`calculation` · trigger `called-by:repost` · applies to Repost Item Valuation · confidence high

Read distinct nonblank projects in groups of 1000 voucher numbers from Stock Entry, Delivery Note and Sales Invoice movements. Lock each project, recompute and persist material cost. Include active project movements for those types except Material Receipt, plus additional and landed costs on submitted nonreceipt Stock Entry details assigned to that project. Project discovery includes cancelled rows. Cost queries use full project history without user filtering, convert each sum to floating zero when absent and include movements with no Stock Entry purpose. Write consumption, gross margin and percentage together without changing modification time. Margin equals billed amount less costing, purchase and consumed material totals. Divide by billed amount and multiply by 100 for the percentage, using zero when billing is falsy.

**Conditions**

- Only the full stock replay path updates project consumption.

**Formula**

Consumption = negative sum of eligible `stock_value_difference` + sum of `additional_cost` and `landed_cost_voucher_amount`.

**Evidence** [repost_item_valuation.py L683–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L683-L687) `repost`; [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L1070–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1070-L1086) `update_consumed_material_cost_for_vouchers`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`; [queries.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L12) `<module>`; [queries.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L61) `ProjectCostQueries.material_cost`; [queries.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L157) `ProjectCostQueries.stock_value_consumed`; [queries.py L159–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L159-L174) `ProjectCostQueries.stock_consumption_entries`; [queries.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L176-L190) `ProjectCostQueries.stock_entry_capitalised_cost`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [queries.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L34-L38) `ProjectCostQueries.__init__`; [queries.py L219–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L219-L227) `ProjectCostQueries.keep_readable`; [queries.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L242-L247) `sum_amount`; [queries.py L259–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L264) `combine`

---

<a id="e-stk-ledger-404"></a>

### E-STK-LEDGER-404 · Serialize closing age state

`integration` · trigger `called-by:StockClosingEntry.create_stock_closing_balance_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence medium

For a company close use the ageing processor with permissions ignored. Unless closing reuse is disabled try a completed closing through the cutoff. Skip serial items and abandon opening reuse if any other saved queue fails to decode to a mapping. Prefetch batch and valuation policies before streaming grouped movements netted by lot. Serialize queue, total and balance quantity, valuation rate and batch dates as JSON for nonserial pairs only. A missing queue parses as null and abandons reuse. Malformed JSON can raise during parsing. The serializer converts unsupported values to strings.

**Conditions**

- No eligible predecessor means replay from history.

**Open questions**

- How does the external ageing report transfer individual dates between warehouse slots?

**Evidence** [stock_closing_entry.py L368–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L368-L376) `StockClosingEntry.create_stock_closing_balance_entries`; [stock_ageing.py L329–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L329-L336) `FIFOSlots.get_closing_balance_queues`; [stock_ageing.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L338-L345) `FIFOSlots._get_closing_state`; [stock_ageing.py L347–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L347-L372) `FIFOSlots._process_stock_ledger_entries`; [stock_ageing.py L374–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L374-L397) `FIFOSlots._load_closing_balance`

**Tests cited** `TestStockClosingBalance.test_fifo_queue_consumes_lots_in_order`, `TestStockClosingBalance.test_fifo_queue_is_carried_forward_from_previous_closing`, `TestStockClosingBalance.test_previous_closing_without_fifo_queue_is_rebuilt_from_ledger`, `TestStockClosingEntryDates.test_stock_balance_ageing_does_not_count_closed_stock_twice`

---

<a id="e-stk-ledger-405"></a>

### E-STK-LEDGER-405 · Select a scan warehouse

`defaulting` · trigger `called-by:_update_item_info` · applies to Stock Ledger Entry · confidence high

With item context and overwrite requested prefer the context’s `set_warehouse`, then the first accessible default from item, item group and brand for that company, then the context warehouse. If still empty try the company default subject to access. Without warehouse permissions the first nonempty default is accessible. Otherwise require it to satisfy user restrictions.

**Conditions**

- The company fallback requires a company and no earlier selection.

**Evidence** [utils.py L896–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L896-L916) `_update_item_info`; [get_item_details.py L835–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L862) `get_item_warehouse_`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`

---

<a id="e-stk-ledger-406"></a>

### E-STK-LEDGER-406 · Value serials from inward history

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Positive movements take the bundle total. For other movements prefer supplied serials then bundle serials. Match submitted noncancelled positive inward children for the item, excluding a supplied voucher number. Take the first matching warehouse per serial by latest posting instant then creation. With an instant restrict to earlier entries or equal instants with an active linked ledger created earlier when an anchor creation exists. Accumulate matched rates and send missing ones to legacy pricing. Query serials in groups of 500. A tied timestamp always requires an active linked ledger, even without an anchor. A zero rate is known and only absent or null rates reach legacy lookup. Outside zero-quantity reconciliation the final division has no zero guard.

**Conditions**

- The creation anchor is the named row’s creation or the active bundle ledger’s creation for unnamed bundled input.

**Formula**

Rate = absolute value of total change / movement quantity. A zero reconciliation movement returns zero.

**Evidence** [utils.py L453–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L453-L466) `_get_incoming_rate`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L825–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L825-L847) `SerialNoValuation.get_inward_serial_no_rates`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`; [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L889–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L889-L890) `SerialNoValuation.get_incoming_rate_of_serial_no`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`

---

<a id="e-stk-ledger-407"></a>

### E-STK-LEDGER-407 · Price missing legacy serials

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Outside Standard Cost use nonblank inline serial text only without a bundle and with serial valuation enabled. Copy requested quantity to movement, split on commas and line breaks, trim and drop empty serials. Positive quantities use the bundle total lookup even on this path. Otherwise accumulate known rates including zero and send only null or missing rates to legacy pricing. For active unmatched serials prefer a truthy same-company master purchase rate by case-insensitive name unless replay and the legacy bypass setting both apply. Otherwise use the latest noncancelled positive movement at or before the instant for the item, warehouse and company with null bundle and whole-line serial match, newest creation breaking ties. Missing matches contribute nothing. Accumulate rates per serial into the total. Combine posting date and time if the timestamp is absent and the date exists. Return absolute change per unit, returning zero for a zero-unit Stock Reconciliation.

**Conditions**

- No bundle is supplied and a serialized item has not disabled serial-wise pricing.
- Only nonpositive movements enter serial lookup. Cancelled entries skip legacy pricing.
- Master pricing requires a truthy purchase rate, matching company and absence of the joint replay and bypass condition.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` bypasses master pricing during replay.

**Edge cases**

- MariaDB forces the pair and time index on legacy inward lookup. Other zero-quantity vouchers lack a division guard.

**Formula**

Legacy value addition = sum of accumulated serial rates.

**Evidence** [utils.py L484–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L484-L494) `_get_incoming_rate`; [serial_batch_bundle.py L796–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L796-L807) `SerialNoValuation.calculate_stock_value_change`; [deprecated_serial_batch.py L46–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L46-L58) `DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers`; [deprecated_serial_batch.py L66–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L66-L103) `DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos`; [deprecated_serial_batch.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L105-L130) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`; [utils.py L453–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L453-L466) `_get_incoming_rate`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L825–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L825-L847) `SerialNoValuation.get_inward_serial_no_rates`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`; [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L889–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L889-L890) `SerialNoValuation.get_incoming_rate_of_serial_no`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [utils.py L415–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L452) `_get_incoming_rate`; [utils.py L211–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L211-L214) `get_serial_nos_data`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-408"></a>

### E-STK-LEDGER-408 · Partition bundle batches

`defaulting` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Prefer supplied batch data over bundle extraction. A nonempty explicit batchwise list takes priority. Otherwise Moving Average with global batch pooling treats all as pooled. Else separate flagged batches from the remainder. A positive movement uses bundle total amount. Other movements initialize per-batch balances and include closing, child and legacy data before computing rates. Without supplied data group bundle children with set batches by batch, summing quantities in index order. This returns no child names and an absent bundle or empty result yields an empty mapping.

**Conditions**

- Only a nonempty supplied list overrides method settings.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` pools Moving Average batches. Batch `use_batchwise_valuation` identifies separate lots otherwise.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L929–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L929-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-409"></a>

### E-STK-LEDGER-409 · Seed and extend valued batches

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

With separately priced batches and a posting day strictly after a protected closing, seed quantity and value changes from matching pair and batch snapshots without dimension keys. Resume at midnight on the following day. Sum and lock submitted active inward and outward children for the pair and batches, excluding Pick List and the current detail or otherwise current voucher. When dated use prior bundle order, requiring an active earlier-created linked ledger at equal time when creation is known. Resolve company from the movement or warehouse and use [E-STK-LEDGER-066](/kb/rules/e-stk-ledger-1/#e-stk-ledger-066) for the protected closing. A tied child timestamp always needs an active linked ledger. Only a known creation anchor adds the strict creation comparison.

**Conditions**

- Without a qualifying closing omit its opening and lower bound.

**Formula**

Available units and value = closing totals + subsequent eligible child totals before the movement.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L961–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L961-L975) `BatchNoValuation.seed_from_stock_closing_balance`; [serial_batch_bundle.py L977–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L977-L990) `BatchNoValuation.get_closing_entry_for_seeding`; [serial_batch_bundle.py L992–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L992-L1005) `BatchNoValuation.get_stock_closing_balance_entries`; [serial_batch_bundle.py L1007–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1007-L1028) `BatchNoValuation.get_batch_stock_before_date`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`

**Tests cited** `TestStockLedgerEntry.test_batch_wise_valuation_across_warehouse`, `TestStockLedgerEntry.test_intermediate_average_batch_wise_valuation`

---

<a id="e-stk-ledger-410"></a>

### E-STK-LEDGER-410 · Include legacy batch balances

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Only for separately priced batches with legacy history add grouped noncancelled ledger quantity and value changes for pair and batch under update lock. Exclude the named entry and respect the closing lower limit. With timestamp and creation use strict ledger order. Without creation use strictly before timestamp plus one millisecond. Without timestamp omit the upper condition. The preliminary request-cached probe takes the first direct ledger batch match without checking item, warehouse or cancellation. Empty batch input fails the probe.

**Conditions**

- A missing legacy history check result skips the query.

**Formula**

Legacy addition = sum of `actual_qty` and sum of `stock_value_difference` separately.

**Evidence** [utils.py L495–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L495-L510) `_get_incoming_rate`; [serial_batch_bundle.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L953-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L140-L144) `DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers`; [deprecated_serial_batch.py L152–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L152-L202) `DeprecatedBatchNoValuation.get_sle_for_batches`; [deprecated_serial_batch.py L15–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L35) `has_legacy_batch_ledgers`

**Tests cited** `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

---

<a id="e-stk-ledger-411"></a>

### E-STK-LEDGER-411 · Finish separate batch rates

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

For a separately valued batch with nonzero available quantity divide accumulated value by quantity. Otherwise use the latest eligible nonzero-quantity child’s absolute change per unit or zero. Order by posting instant then linked active ledger creation or child creation descending, locking outside PostgreSQL. Add each selected rate times its signed batch movement. When movement quantity is falsy substitute the sum of available batch quantities, returning zero if still falsy. Use the child eligibility and time exclusions of [E-STK-LEDGER-409](/kb/rules/e-stk-ledger-4/#e-stk-ledger-409) without the closing lower bound for the latest-rate search. Substituting available units mutates the movement. If warehouse state was supplied, add the change to value using [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054)’s near-zero cutoff, add movement to units and update rate by division only when resulting units are nonzero.

**Conditions**

- Pooled batches are excluded from this addition.

**Formula**

Returned rate = absolute accumulated movement value / absolute effective movement quantity.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-412"></a>

### E-STK-LEDGER-412 · Price nonindividual batches

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

For each pooled batch use its balance value per unit only with positive units and value. Otherwise subtract separately valued batches from the preceding warehouse totals. Use the remaining quotient if both positive, then the full warehouse quotient if both positive, otherwise zero. Add signed changes to totals and pool balances and write signed value and absolute rate only for named bundled children.

**Conditions**

- Only batches designated as pooled enter this calculation.

**Formula**

Movement value = selected rate × signed child quantity.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L957–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L957-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L210–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`

**Tests cited** `TestStockLedgerEntry.test_intermediate_average_batch_wise_valuation`

---

<a id="e-stk-ledger-413"></a>

### E-STK-LEDGER-413 · Match packed locations

`integration` · trigger `called-by:update_entries_after.update_rate_on_delivery_and_sales_return` · applies to Stock Ledger Entry · confidence high

When updating packed components, refine the detail and item filter by bundle when supplied. Otherwise use the warehouse. No separate batch predicate is added by this helper.

**Conditions**

- Only the component update uses the extra location filter.

**Evidence** [stock_ledger.py L2350–2364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2350-L2364) `update_entries_after.update_rate_on_delivery_and_sales_return`; [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`

**Tests cited** `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`

---

<a id="e-stk-ledger-414"></a>

### E-STK-LEDGER-414 · Locate a returned movement

`integration` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Match type, original number and item, adding the original detail when linked by the return item. For receipt, purchase invoice and subcontracting detail links restrict warehouse only if the supplied warehouse matches a submitted original acceptance or rejection warehouse. For a subcontract return at the return row warehouse use original rejection warehouse only when explicitly returning rejected units there, otherwise original acceptance warehouse. Select incoming rate on purchase and subcontract returns and absolute change per unit for sales. Resolve a missing original voucher from the cached return header. A supplied item row uses its rejected warehouse for zero accepted and nonzero rejected units, otherwise its regular warehouse. The ordinary single-value ledger read specifies no cancellation, movement-sign or ordering constraint and converts a miss to zero.

**Conditions**

- The subcontract override requires an original detail.

**Evidence** [stock_ledger.py L2160–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2160-L2190) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [sales_and_purchase_return.py L1208–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1208-L1238) `get_rate_for_return`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [sales_and_purchase_return.py L1378–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1378-L1430) `get_filters`; [sales_and_purchase_return.py L1433–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1433-L1441) `get_subcontracting_return_warehouse`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`; [sales_and_purchase_return.py L1262–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1265) `get_rate_for_return`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_sales_return_valuation_reposting`

---

<a id="e-stk-ledger-415"></a>

### E-STK-LEDGER-415 · Fall back on sales returns

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

For a standalone Sales Invoice or Delivery Note return of a batch and expiry-tracked item with the expired-batch option, explicitly save and return zero if the detail batch is expired on the posting day. Otherwise try packed component pricing then the filtered ledger rate on null. For sales without a truthy rate and original reference together, use detail incoming rate, obtaining internal incoming pricing without missing-rate error if null and a movement exists. For a still-falsy sales rate use the detail selling rate if zero valuation is disallowed. Expiry requires a stored expiry date strictly before the posting day. On the expiry date itself and without an expiry date the override is skipped.

**Conditions**

- The expired branch requires a named expired batch and no original voucher.

**Settings**

- Selling Settings `set_zero_rate_for_expired_batch` enables the standalone return override.

**Evidence** [stock_ledger.py L2160–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2160-L2190) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [sales_and_purchase_return.py L1239–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1239-L1292) `get_rate_for_return`; [sales_and_purchase_return.py L1972–1983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1972-L1983) `is_batch_expired`

**Tests cited** `TestStockLedgerEntry.test_sales_return_valuation_reposting`

---

<a id="e-stk-ledger-416"></a>

### E-STK-LEDGER-416 · Weight packed return costs

`calculation` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

For linked sales returns match nonzero returned components by detail, item and bundle or warehouse. Map delivered packed references to absolute returned quantities. Join deliveries to active original movements by voucher, parent detail, item and matching bundle or warehouse for unbundled packed rows. Use absolute change per nonzero unit. Return no preference without quantities or rates. With a supplied row use only a Packed Item and take its absolute units or one. Ignore missing delivered references and keep the last quantity and rate per repeated key. Bundle equality can match even blank strings. For blank or null component bundles warehouse equality also suffices. If some rates exist, missing or null rates contribute zero while their units remain in the denominator.

**Conditions**

- Only sales invoice and delivery note returns linked to originals qualify.

**Formula**

Rate = sum of delivered component rate × returned units / total returned units.

**Evidence** [stock_ledger.py L2160–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2160-L2190) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [sales_and_purchase_return.py L1295–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1295-L1309) `get_rate_for_returned_packed_item`; [sales_and_purchase_return.py L1312–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1312-L1334) `get_returned_qty_by_delivered_packed_item`; [sales_and_purchase_return.py L1337–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1337-L1363) `get_delivered_packed_item_rates`; [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`

**Tests cited** `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`

---

<a id="e-stk-ledger-417"></a>

### E-STK-LEDGER-417 · Detect later voucher activity

`integration` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

Invalidate by voucher type and number before and after posting. An unlocked probe without supplied rows can use an empty cached voucher or missing pair to answer false and an existing pair count or populated voucher to answer true. Otherwise use supplied rows or all voucher pairs, including cancelled originals. Count active rows of different voucher number for matching pairs after the combined instant or at that instant created after the voucher’s earliest ledger creation. Return the number of matched groups, caching counts only for unlocked reads. A locking probe bypasses caches and forces the pair index with update lock on MariaDB. On the database path overwrite the input posting timestamp from the posting date and time. With no voucher creation bound only strictly later postings qualify.

**Conditions**

- No voucher pairs means no query result.

**Evidence** [stock_ledger.py L285–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L285-L287) `make_sl_entries`; [stock_ledger.py L335–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L335-L335) `make_sl_entries`; [stock_controller.py L3192–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3192-L3194) `invalidate_future_sle_cache`; [stock_controller.py L3197–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3197-L3249) `future_sle_exists`; [stock_controller.py L3252–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3252-L3264) `validate_future_sle_not_exists`; [stock_controller.py L3267–3277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3267-L3277) `get_cached_data`; [stock_controller.py L3280–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3280-L3287) `get_voucher_sle_creation`; [stock_controller.py L3290–3296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3290-L3296) `get_sle_entries_against_voucher`; [stock_controller.py L3299–3312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3299-L3312) `get_conditions_to_validate_future_sle`

**Tests cited** `TestStockLedgerEntry.test_repost_decision_ignores_stale_future_sle_result`, `TestStockLedgerEntry.test_locking_future_sle_read_scans_only_item_warehouse_ranges`

---

<a id="e-stk-ledger-418"></a>

### E-STK-LEDGER-418 · Create pair requests from a voucher

`automation` · trigger `called-by:get_items_to_be_repost` · applies to Stock Ledger Entry · confidence high

For each distinct pair returned by the voucher work query submit one item and warehouse request at its date and time, forwarding zero-rate, landed cost and unchanged-skip options and ignoring links and permissions. Omit Standard Cost pairs without a later limiting reconciliation. Return the submitted documents. All three forwarded options default off. Determine valuation method using the source voucher company and pass its number and cancelled status to the cutoff search of [E-STK-LEDGER-351](/kb/rules/e-stk-ledger-3/#e-stk-ledger-351).

**Conditions**

- The standard-cost exception applies only without a bounding count.

**Evidence** [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [stock_controller.py L3337–3384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3384) `create_item_wise_repost_entries`

**Tests cited** `TestRepostItemValuation.test_create_item_wise_repost_item_valuation_entries`

---

<a id="e-stk-ledger-419"></a>

### E-STK-LEDGER-419 · Construct a controller repost request

`defaulting` · trigger `called-by:repost_actual_qty` · applies to Repost Item Valuation · confidence high

Use a supplied basis or default to Transaction for a voucher number and Item and Warehouse otherwise. Copy source identity, pair, date, time, company and zero-rate, landed-cost and unchanged-skip choices. Bypass link and permission checks, save and submit. No negative-stock option is copied in this builder.

**Conditions**

- A missing basis selects the automatic default.

**Porting notes**

- Creation bypasses normal link and user permission checks. Preserve the boundary between this internal builder and user-authorized request operations.

**Evidence** [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`

---

<a id="e-stk-ledger-420"></a>

### E-STK-LEDGER-420 · Choose pooled history

`defaulting` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Use a supplied previous ledger attribute even if empty. Otherwise lock the latest active pair row before the timestamp, including earlier creations at equal time or extending the upper limit by one millisecond when creation is absent. Exclude the named entry and current bundle if supplied. Decode any prior queue. Use separate pooled batch balances only for Moving Average with the global pooling switch off. Build a missing instant from date and time when dated. Order by descending posting instant then descending creation, taking one row or an empty mapping. Parse a string queue with a falsy decoded result replaced by an empty list.

**Conditions**

- The previous ledger query runs only when the caller has not provided that attribute.
- Without creation the query uses a time extension. With creation it compares both ordering fields.
- Separate pool data requires Moving Average and an inactive global disable switch.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` disables separate moving average pool data.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L957–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L957-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`; [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`

---

<a id="e-stk-ledger-421"></a>

### E-STK-LEDGER-421 · Build pooled batch totals

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Outside Standard Cost and the prior serialized bundle branch, price batch-tracked bundles when tracking pricing is enabled and either the global disable switch is off or a selected batch uses batchwise valuation. Copy requested units to movement. Receipts take the bundle amount. For nonpositive movements with pooled batches, lock matching active legacy rows when the legacy probe succeeds and submitted active Inward or Outward children, joining Batch and grouping each query by batch. Exclude the named legacy row, current bundle and Pick List children. Accumulate availability, using separate unflagged batch values and units only for Moving Average with the disable switch off.

**Conditions**

- A truthy explicit separate-batch list takes priority. Otherwise the disable switch pools all Moving Average batches, else only unflagged batches enter the pool.
- For legacy rows require an earlier timestamp or earlier creation at equal time. For children use the current creation or active bundle ledger creation and require an earlier active linked ledger creation on ties. Without creation extend each strict time bound by one millisecond.
- Only positive units and positive value permit a balance quotient. Only named children with a bundle receive writes.

**Steps**

1. Resolve previous warehouse history under [E-STK-LEDGER-420](/kb/rules/e-stk-ledger-4/#e-stk-ledger-420). In warehouse mode add previous warehouse figures for nonzero legacy availability. After child aggregation overwrite every availability key, even zero balances, with warehouse totals when previous history exists.
2. Compute fallback once from the warehouse less separately priced batch balances, then the full warehouse, then zero, requiring positive value and units at each division.
3. Use pool value divided by pool units when both are positive, otherwise use that fallback. Save opening pool value, add rate times signed quantity to the change and pool value and add signed units to the pool. Write signed change and absolute incoming rate on eligible children. The normal grouped bundle lookup supplies no names.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` disables separate moving average pool data.

**Formula**

Batch totals = legacy sums + child sums in separate pool mode.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L957–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L957-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L318–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L318-L384) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`; [deprecated_serial_batch.py L440–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L440-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [serial_batch_bundle.py L929–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L929-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [deprecated_serial_batch.py L210–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`; [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`; [utils.py L444–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L444-L447) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`; [utils.py L429–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L429-L466) `_get_incoming_rate`; [deprecated_serial_batch.py L15–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L35) `has_legacy_batch_ledgers`

**Tests cited** `TestStockLedgerEntry.test_intermediate_average_batch_wise_valuation`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-422"></a>

### E-STK-LEDGER-422 · Convert and round ledger numbers

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

For floating conversion take null as zero and strip commas from strings. Convert to a floating number, rounding only for non-null precision. Conversion and rounding errors yield zero except an invalid method which propagates. Prefer an explicit rounding choice, then system setting, then legacy banker rounding. Convert precision to an integer. Round running stock value at currency precision and force it to zero when quantity rounds to zero at float precision. Clear incoming rate for negative movement. Subtract the previous stock value to get the change, advance that baseline and assign rounded units, running rate, value and JSON queue to the entry.

**Conditions**

- Only a supplied precision requests rounding. A negative movement clears incoming rate. Zero rounded units clear value even when the previous value was nonzero.

**Settings**

- System Settings `rounding_method` selects banker, legacy banker or commercial rounding.

**Refused when**

- When no rounding method matches, report the unsupported choice by name.
- The floating conversion helper propagates the invalid-method exception instead of substituting zero.

**Formula**

Value change = currency-rounded stock value after the zero-unit override − previous stock value.

**Evidence** [stock_ledger.py L1664–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1679) `update_entries_after.process_sle`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-423"></a>

### E-STK-LEDGER-423 · Resolve banker rounding ties

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

For legacy rounding scale by ten to the precision and round to 8 decimal places. At exact halves choose even for zero precision and the higher integer otherwise. For current banker rounding use the absolute scaled magnitude rounded to 12 places. Return zero for zero input or zero scaled result. Treat a fractional part strictly within epsilon of a half as a tie only when epsilon is below a half. Otherwise use ordinary nearest-even integer rounding. Restore scale and sign.

**Conditions**

- The selected method determines which tie test applies.

**Formula**

Current epsilon = 2 raised to (base 2 logarithm of scaled magnitude − 52.0).

**Evidence** [stock_ledger.py L1664–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1679) `update_entries_after.process_sle`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-ledger-424"></a>

### E-STK-LEDGER-424 · Apply commercial rounding

`calculation` · trigger `called-by:round_rate` · applies to Stock Ledger Entry · confidence high

Return zero for zero input. For finite values whose floating spacing reaches one quarter of the decimal step, quantize the exact floating value as decimal with half ties away from zero and convert back. Otherwise add one spacing in the sign direction before nearest-even rounding to requested precision. Lot rate comparison requests 9 decimal places.

**Conditions**

- Spacing is measured at the absolute input.

**Formula**

Decimal step = 10 raised to negative precision.

**Evidence** [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-425"></a>

### E-STK-LEDGER-425 · Resolve currency precision

`defaulting` · trigger `called-by:get_stock_value_precision` · applies to Stock Ledger Entry · confidence high

Use explicit truthy field precision first. For Currency fields such as ledger stock value prefer a configured currency precision, including zero. If absent derive precision from the number format, using a cached currency-specific format when enabled and available or the default format otherwise. Other field types use integer float precision or 3. The stock value call supplies no currency or document, so the company currency field option cannot resolve a currency here. Even when currency formats are enabled this lookup has no company-derived currency key.

**Conditions**

- Null and empty currency precision trigger format fallback.

**Settings**

- System Settings `use_number_format_from_currency` controls format lookup. Defaults `currency_precision` and `float_precision` supply numeric choices.

**Evidence** [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `get_stock_value_precision`; [stock_ledger_entry.json L215–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L215-L223) `<module>`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [meta.py L890–896](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L890-L896) `get_field_currency`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-426"></a>

### E-STK-LEDGER-426 · Restore serial status and warranty

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

Use ordered bundle serials or, only without a bundle, parsed inline serials. For each positive Stock Reconciliation serial take the newest active ledger movement linked through a submitted child for that serial, descending posting instant then creation, without a time cutoff. Leave missing serial histories alone. Otherwise use the current movement. Write company, warehouse for positive units or null, and customer only for negative Sales Invoice or Delivery Note rows, clearing it elsewhere. For a computed Delivered status with a configured warranty, write the period and posting date plus its integer days as expiry. Without a period leave delivered warranty fields unchanged. Other computed statuses clear expiry and set the period to zero.

**Conditions**

- The processor runs outside the submission exemptions and landed cost. Serial tracking is enabled, serials exist and this is not a positive automatic bundle.

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L518–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L518-L550) `SerialBatchBundle.post_process`; [serial_batch_bundle.py L595–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L595-L612) `SerialBatchBundle.set_warehouse_and_status_in_serial_nos`; [serial_batch_bundle.py L617–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L617-L650) `SerialBatchBundle.update_serial_no_status_warehouse`; [serial_batch_bundle.py L652–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L652-L683) `SerialBatchBundle.update_serial_no_status_for_stock_reco`; [serial_batch_bundle.py L685–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L685-L702) `SerialBatchBundle.set_batch_no_in_serial_nos`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-ledger-427"></a>

### E-STK-LEDGER-427 · Choose serial status

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

A positive movement with a warehouse makes serials Active. Otherwise start Inactive and mark negative movements Delivered except Purchase Invoice and Purchase Receipt. Negative Stock Entries for Manufacture, Material Issue, Repack or Material Consumption for Manufacture are Consumed, while Disassemble and Material Receipt are Inactive. Cancellation makes a negative reconciliation or consumption Inactive. Without a warehouse on cancellation also force Inactive per serial whose reference equals the voucher number, without changing the status used for warranty calculation.

**Conditions**

- Use the movement selected under [E-STK-LEDGER-426](/kb/rules/e-stk-ledger-4/#e-stk-ledger-426).

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L29-L35) `<module>`; [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`; [serial_batch_bundle.py L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L75-L82) `get_serial_no_status_term`; [serial_batch_bundle.py L617–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L617-L650) `SerialBatchBundle.update_serial_no_status_warehouse`

---

<a id="e-stk-ledger-428"></a>

### E-STK-LEDGER-428 · Propagate automatic bundle links

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

Write the automatic flag and bundle to the ledger. For Purchase Receipt, Purchase Invoice or Subcontracting Receipt with matching rejected warehouse, write only the rejected link on the detail. Otherwise write the ordinary link, targeting a Packed Item with matching parent detail and item and no assigned bundle when packed. Unless disabled, copy comma-joined serials or, for batch-only bundles with one entry, its batch. For negative Stock Entry transfers set basic rate to floating bundle average and valuation rate to that plus combined additional and landed costs divided by transfer quantity, adding zero for missing detail.

**Conditions**

- Use ordinary automatic creation outside the positive transit and transfer paths. Transfer purposes are Material Transfer, Send to Subcontractor and Material Transfer for Manufacture.

**Settings**

- Stock Settings `do_not_update_serial_batch_on_creation_of_auto_bundle` suppresses inline serial and batch copying.

**Edge cases**

- A present detail has no zero transfer quantity guard.

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L126-L138) `SerialBatchBundle.is_material_transfer`; [serial_batch_bundle.py L176–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L176-L220) `SerialBatchBundle.make_serial_batch_no_bundle`; [serial_batch_bundle.py L352–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L352-L409) `SerialBatchBundle.set_serial_and_batch_bundle`; [serial_batch_bundle.py L412–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L412-L427) `SerialBatchBundle.child_doctype`; [serial_batch_bundle.py L919–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L919-L925) `is_rejected`

---

<a id="e-stk-ledger-429"></a>

### E-STK-LEDGER-429 · Choose automatic tracking inputs

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

For a positive transit match under [E-STK-LEDGER-396](/kb/rules/e-stk-ledger-4/#e-stk-ledger-396), request a submitted inward transfer bundle at this warehouse, store its link on the ledger and copy to the detail unless the sales line is a different nonstock parent. Otherwise validate creation settings. For positive Stock Entry transfers use the detail bundle for the inward transfer and return even if absent. Else request creation with the signed quantity, incoming average, their floating product, Inward for positive units or Outward otherwise, pair, company, posting instant, voucher, detail, rejected and packed indicators. For nonpositive movements collect linked draft Outward bundles of this item from ordinary and packed rows matching parent type and number. Exclude their serials and pass summed signed holdings per batch and warehouse.

**Conditions**

- Creation is selected by [E-STK-LEDGER-396](/kb/rules/e-stk-ledger-4/#e-stk-ledger-396). Positive transit takes precedence over creation checks.

**Refused when**

- Refuse automatic receipts for untracked items, missing serial series on serialized items or missing batch series without a stock naming prefix on batch items, identifying the setup needed. Refuse automatic issues when automatic outward bundles are disabled and recommend enabling them.

**Open questions**

- Which identities will automatic bundle creation choose when stock is available in several serial or batch lots and the voucher supplies no identities?

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L126-L138) `SerialBatchBundle.is_material_transfer`; [serial_batch_bundle.py L140–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L140-L156) `SerialBatchBundle.get_transit_package`; [serial_batch_bundle.py L158–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L158-L174) `SerialBatchBundle.make_serial_batch_no_bundle_for_material_transfer`; [serial_batch_bundle.py L176–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L176-L220) `SerialBatchBundle.make_serial_batch_no_bundle`; [serial_batch_bundle.py L222–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L222-L242) `SerialBatchBundle.get_entries_held_by_voucher`; [serial_batch_bundle.py L244–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L244-L258) `SerialBatchBundle.get_draft_outward_entries`; [serial_batch_bundle.py L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L260-L271) `SerialBatchBundle.get_bundles_on_voucher_rows`; [serial_batch_bundle.py L312–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L312-L350) `SerialBatchBundle.validate_item`; [serial_batch_bundle.py L432–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L432-L443) `SerialBatchBundle.is_packed_entry`

---

<a id="e-stk-ledger-430"></a>

### E-STK-LEDGER-430 · Delink voucher tracking on cancellation

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence medium

Clear the normal detail link and also the rejected link for Purchase Receipt, Purchase Invoice or Subcontracting Receipt if the warehouse matches the detail’s rejected warehouse. Use the voucher Item table except for dependent Subcontracting Receipt supplied rows, Stock Entry Detail, Asset Capitalization Stock Item and Asset Repair Consumed Item. The extra Packed Item update tests for a child type of Delivery Note, whereas the normal child name is Delivery Note Item. Flag all bundles of the voucher type and number and their children cancelled, then request inventory validation on the linked bundle if present.

**Conditions**

- The processor runs on cancellation outside the exemptions and protections of [E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397).

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L487–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L487-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_batch_bundle.py L412–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L412-L427) `SerialBatchBundle.child_doctype`; [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`; [serial_batch_bundle.py L919–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L919-L925) `is_rejected`

---

<a id="e-stk-ledger-431"></a>

### E-STK-LEDGER-431 · Default the opening batch filter

`integration` · trigger `called-by:StockClosing.get_stock_closing_balance` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

When reading a previous closing, leave batch mode off unless requested. Enabling it requires a non-null batch and a blank or null dimension key. A blank batch can still pass the non-null test.

**Conditions**

- A previous closing exists. Only a truthy batch option adds these filters.

**Evidence** [stock_closing_entry.py L725–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L725-L753) `StockClosing.get_stock_closing_balance`

**Tests cited** `TestStockClosingEntryDates.test_stock_balance_filters_apply_to_closing_opening`

---

<a id="e-stk-ledger-432"></a>

### E-STK-LEDGER-432 · Normalize opening selection arguments

`integration` · trigger `called-by:StockClosing.get_stock_closing_balance` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Convert dictionary arguments into a framework mapping. For ordinary columns use membership for lists and tuples and equality for other values. Only a dimension-key tuple whose first two elements are `is` and `not set` selects null or blank keys. Ignore other dimension comparisons.

**Conditions**

- A previous closing exists. Other dimension-key comparisons are ignored.

**Evidence** [stock_closing_entry.py L725–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L725-L745) `StockClosing.get_stock_closing_balance`

**Tests cited** `TestStockClosingEntryDates.test_stock_balance_filters_apply_to_closing_opening`

---

<a id="e-stk-ledger-433"></a>

### E-STK-LEDGER-433 · Return closing rows as mappings

`integration` · trigger `called-by:StockClosing.get_stock_closing_balance` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Without a previous closing return an empty list. Otherwise return all columns of every matching balance for that closing as dictionary rows without ordering or a limit.

**Conditions**

- The applicable filters are described in [E-STK-LEDGER-092](/kb/rules/e-stk-ledger-1/#e-stk-ledger-092).

**Evidence** [stock_closing_entry.py L725–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L725-L753) `StockClosing.get_stock_closing_balance`

**Tests cited** `TestStockClosingEntryDates.test_stock_balance_filters_apply_to_closing_opening`

---

<a id="e-stk-ledger-434"></a>

### E-STK-LEDGER-434 · Normalize accounting sides before comparison

`calculation` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence high

For each expected general ledger row convert debit and credit to floats independently in company, account and transaction currencies. Flip both signs for equal negative sides. Move a remaining negative debit to credit by subtraction and zero debit, then do the converse for a remaining negative credit. If net posting is enabled and both sides are nonzero, keep only the larger less the smaller, clearing both on a tie. Write each resulting pair back before comparison or reposting.

**Conditions**

- Process only submitted voucher sources. Netting requires `post_net_value` and two nonzero sides after sign handling.

**Formula**

Net debit = max(debit − credit, 0). Net credit = max(credit − debit, 0), using the same pre-netting sides.

**Evidence** [repost_item_valuation.py L819–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L819-L824) `repost_gl_entries`; [utils.py L1825–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1842) `repost_gle_for_stock_vouchers`; [general_ledger.py L401–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L440) `toggle_debit_credit_if_negative`

---

<a id="e-stk-ledger-435"></a>

### E-STK-LEDGER-435 · Default incoming pricing options

`defaulting` · trigger `api:erpnext.stock.utils.get_incoming_rate` · applies to Stock Ledger Entry · confidence high

The public rate lookup enables both raising on missing rates and using fallbacks when omitted. Forward the two choices independently and return the internal calculator’s result after authorization.

**Conditions**

- The public method accepts independent fallback and missing-rate options. It checks document select for a supplied mapping item or type select without it, then applies the warehouse and company restrictions.

**Refused when**

- Deny a warehouse outside the nonempty unscoped set.
- Raise a permission denial identifying that company.
- Deny callers lacking the applicable select permission.

**Evidence** [utils.py L375–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L375-L388) `<module>`; [utils.py L405–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L405-L415) `get_incoming_rate`; [utils.py L390–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L390-L412) `get_incoming_rate`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [company_restriction.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L70) `get_allowed_companies`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="e-stk-ledger-436"></a>

### E-STK-LEDGER-436 · Authorize each rate company

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate` · applies to Stock Ledger Entry · confidence high

After warehouse permission checks, test the company supplied in a mapping and independently the cached company of a supplied warehouse. Skip a missing company. For each present one take the session user’s Company grants with no scope or Item scope. An empty allowed set permits access and a nonempty set requires membership.

**Conditions**

- Check the supplied company only for mappings and the warehouse company only for a truthy warehouse.

**Refused when**

- Deny a supplied warehouse outside the nonempty unscoped Warehouse permission set.
- Refuse a present company outside the nonempty allowed set and identify that company.

**Evidence** [utils.py L405–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L405-L412) `get_incoming_rate`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [company_restriction.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L70) `get_allowed_companies`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [utils.py L390–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L390-L405) `get_incoming_rate`

---

<a id="e-stk-ledger-437"></a>

### E-STK-LEDGER-437 · Classify expected balance resets

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

First dispatch only Stock Reconciliation vouchers found among Adjustment Entry purpose headers. Next dispatch Standard Cost. An ordinary Stock Reconciliation can set a balance only without an adjustment flag, direct batch or populated dimension. For entirely pooled serial items without batch tracking, a bundled count with a known detail and full-count flag off moves lots instead. In other cases outside that serial exception, a bundle or inline serial prevents a balance reset.

**Conditions**

- The all-pooled override requires serial tracking with serial-wise valuation off. A missing detail does not prove a specific serial count.

**Evidence** [expected_valuation.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L497) `value_ledger_entry`; [expected_valuation.py L717–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L717-L735) `ValuationDetails.__init__`; [expected_valuation.py L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L737-L738) `ValuationDetails.is_valued_batch_wise`; [expected_valuation.py L745–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L745-L760) `ValuationDetails.is_reconciled_balance`; [expected_valuation.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L762-L767) `ValuationDetails.is_specific_serial_batch_count`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`

---

<a id="e-stk-ledger-438"></a>

### E-STK-LEDGER-438 · Remember a replay movement rate

`calculation` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

Before applying an ordinary entry, store the absolute quotient of floating value change and movement as the current ledger rate. Store zero for a falsy converted movement. This supplies the final fallback after the warehouse average and remembered rates.

**Conditions**

- Adjustment vouchers and Standard Cost return before this step.

**Formula**

Ledger rate = abs(value change / movement) for nonzero movement, else zero.

**Evidence** [expected_valuation.py L474–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L485) `value_ledger_entry`; [expected_valuation.py L316–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L316-L322) `ItemWarehouseStock.get_rate_to_fall_back_on`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`

---

<a id="e-stk-ledger-439"></a>

### E-STK-LEDGER-439 · Select the counted rate and units

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

For a balance reset use the linked reconciliation detail’s counted quantity and valuation rate. Substitute its current rate for a negative movement carrying a bundle or inline serial. Without a detail use recorded balance units and rate. Float-convert both and replace the pool balance.

**Conditions**

- An ordinary entry qualifies under [E-STK-LEDGER-437](/kb/rules/e-stk-ledger-4/#e-stk-ledger-437) and a negative tracked movement changes the rate source only with a detail.

**Evidence** [expected_valuation.py L486–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L486-L489) `value_ledger_entry`; [expected_valuation.py L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L374-L375) `ItemWarehouseStock.set_reconciled_balance`; [expected_valuation.py L769–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L769-L778) `ValuationDetails.get_reconciled_balance`; [expected_valuation.py L962–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L962-L978) `get_reconciled_balances`

---

<a id="e-stk-ledger-440"></a>

### E-STK-LEDGER-440 · Record the reasons for replay pricing

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

Label receipts with the incoming basis. For issues prefer the held serial’s receipt rate, then a separately priced batch’s average for batch movements, reporting missing stock when that serial or positive batch balance is absent. Pool movements use a non-null purchase return preference even if zero, otherwise the method basis for positive prior pool units or missing stock. Join distinct explanations once in first occurrence order.

**Conditions**

- Positive and negative ordinary movements reach receipt and issue handling respectively after the reset check. Serial movements take precedence over batch and pool movements.

**Evidence** [expected_valuation.py L486–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L486-L497) `value_ledger_entry`; [expected_valuation.py L582–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L582-L591) `receive_stock`; [expected_valuation.py L594–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L594-L615) `issue_stock`; [expected_valuation.py L834–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L834-L844) `ValuationDetails.get_purchase_return_rate`; [expected_valuation.py L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L89-L89) `<module>`; [expected_valuation.py L1005–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1005-L1044) `get_purchase_return_rates`; [expected_valuation.py L313–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L313-L314) `ItemWarehouseStock.pool_basis`

---

<a id="e-stk-ledger-441"></a>

### E-STK-LEDGER-441 · Discard immaterial residual holdings

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

When total absolute units fall below quantity tolerance, empty the pool but retain its remembered rate and both serial maps. Remove only batch lots with absolute units below 1e-9. Clear carried value even when the projected residual is small. Add the write-off explanation once when the magnitude of unrounded previous carry plus raw change reaches the value tolerance.

**Conditions**

- The quantity threshold is strict. The explanation threshold includes equality.

**Evidence** [expected_valuation.py L499–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L499-L503) `value_ledger_entry`; [expected_valuation.py L386–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L386-L389) `ItemWarehouseStock.write_off_leftover_value`; [expected_valuation.py L176–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L176-L177) `MovingAveragePool.clear`; [expected_valuation.py L258–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L258-L259) `QueuePool.clear`; [expected_valuation.py L657–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L665) `ValuationSettings.__init__`; [expected_valuation.py L1092–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1092-L1095) `get_inventory_dimension_fields`

---

<a id="e-stk-ledger-442"></a>

### E-STK-LEDGER-442 · Select full moving average valuation

`calculation` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

For pooled Moving Average or a balance reset round full raw stock value at currency precision. A serial item with serial-wise valuation off always qualifies as pooled. Otherwise pooling excludes bundles, inline serials and separately valued direct batches. For a moving average pool alone holding all nonzero units, synchronize its rate with rounded carry.

**Conditions**

- Absolute units must reach tolerance. Full valuation also covers balance resets independently of method.

**Formula**

Synchronized rate = rounded carry / pool units.

**Evidence** [expected_valuation.py L499–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L499-L510) `value_ledger_entry`; [expected_valuation.py L568–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L568-L572) `carry_moving_average_rate_from_rounded_value`; [expected_valuation.py L717–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L717-L735) `ValuationDetails.__init__`; [expected_valuation.py L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L737-L738) `ValuationDetails.is_valued_batch_wise`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`

---

<a id="e-stk-ledger-443"></a>

### E-STK-LEDGER-443 · Request a queue-derived rate

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

Request queue pricing for FIFO and LIFO entries when serial-wise pricing is disabled for a serialized item or when there is no bundle, inline serial or separately valued direct batch. Otherwise do not request queue pricing.

**Conditions**

- The method must be FIFO or LIFO and the entry must qualify as pooled.

**Evidence** [expected_valuation.py L512–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L512-L512) `value_ledger_entry`; [expected_valuation.py L717–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L717-L735) `ValuationDetails.__init__`; [expected_valuation.py L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L737-L738) `ValuationDetails.is_valued_batch_wise`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`

---

<a id="e-stk-ledger-444"></a>

### E-STK-LEDGER-444 · Preserve the raw queue rate

`calculation` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

When queue pricing is requested and nonzero pool units exactly equal total units, set the last rate to unrounded pool value divided by pool units. Otherwise use carried value per total unit when total units are nonzero. Leave the prior rate untouched at zero.

**Conditions**

- A partial queue cannot determine the whole warehouse rate.

**Formula**

Queue rate = sequential sum of layer quantities times their rates / pool quantity.

**Evidence** [expected_valuation.py L512–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L512-L512) `value_ledger_entry`; [expected_valuation.py L634–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L644) `make_expected_values`; [expected_valuation.py L197–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L197-L199) `QueuePool.value`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`

---

<a id="e-stk-ledger-445"></a>

### E-STK-LEDGER-445 · Return expected movement results

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

Return total remaining units, the new carried value, its signed difference from saved carry, the updated or retained last rate and the movement’s pricing basis. Use the saved carry from before applying the ordinary entry.

**Conditions**

- Build the result after the carry and rate decisions.

**Formula**

Expected value change = new carry − opening carry.

**Evidence** [expected_valuation.py L482–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L482-L484) `value_ledger_entry`; [expected_valuation.py L512–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L512-L512) `value_ledger_entry`; [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`

---

<a id="e-stk-ledger-446"></a>

### E-STK-LEDGER-446 · Protect reserved adjustment quantities

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Net floating counted minus current units per pair. Include only changes exceeding 1e-9 in magnitude. With no changed items return no reservations. Otherwise query submitted reservations outside Closed and Delivered with delivered below reserved, filtering item and warehouse lists independently. Group by item and warehouse and sum reserved less delivered, transferred and consumed. Any returned group blocks the operation, even with zero net reservation.

**Conditions**

- Check adjustment submission and cancellation. Cross-combinations of changed items and warehouses can match.

**Refused when**

- When groups exist, report reserved units, item and warehouse for each and request removal of the reservations before the action.

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [valuation_adjustment.py L671–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L676) `AdjustmentEntry.cancel`; [stock_reconciliation.py L134–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L134-L135) `StockReconciliation.validate_adjustment_entry`; [stock_reconciliation.py L244–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L246) `StockReconciliation.on_cancel`; [stock_reconciliation.py L1003–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1003-L1041) `StockReconciliation.validate_reserved_stock`; [stock_reconciliation.py L1043–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1043-L1053) `StockReconciliation.get_item_warehouses_changing_qty`; [stock_reservation_entry.py L1031–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1031-L1062) `get_sre_reserved_qty_for_items_and_warehouses`

---

<a id="e-stk-ledger-447"></a>

### E-STK-LEDGER-447 · Update batches after reset

`state` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Find all bundles with positive document status for the voucher type and number. Group their children with a set batch by batch, summing signed quantity. For each batch lock the current quantity or use floating zero, then add the total rounded at Batch quantity precision, reversing its sign for cancelled document status. Store the resulting batch quantity after validation.

**Conditions**

- Skip absent bundles and empty batch totals. Outside landed cost a negative result is refused.

**Refused when**

- For negative batch quantity outside landed cost, report the deficit and recommend recalculation or an inward movement.

**Formula**

New batch quantity = existing quantity + signed aggregate rounded at batch quantity precision, reversing the aggregate on cancellation.

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`; [serial_batch_bundle.py L1811–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1811-L1830) `get_batchwise_qty`

---

<a id="e-stk-ledger-448"></a>

### E-STK-LEDGER-448 · Default future replay inputs

`defaulting` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

The work list, voucher type and number, request and forced negative permission start unspecified. Zero-rate permission and landed-cost mode default off. A falsy negative override leaves the item policy in control. The global negative stock switch or a nonzero integer item allowance grants policy permission.

**Conditions**

- Apply each default independently when omitted.

**Evidence** [stock_ledger.py L456–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L456-L464) `repost_future_sle`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

---

<a id="e-stk-ledger-449"></a>

### E-STK-LEDGER-449 · Resolve work before checkpoint recovery

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Treat an empty work list like a missing one. Before reading a checkpoint, decode any saved request list. If still empty and both voucher identifiers exist, read matching ledger rows grouped by pair in ascending creation order with date, time, instant and creation. Include cancelled rows. Without a source leave the list empty.

**Conditions**

- A nonempty explicit list bypasses resolution. Loaded checkpoint data does not replace this list.

**Evidence** [stock_ledger.py L465–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L465-L472) `repost_future_sle`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`

---

<a id="e-stk-ledger-450"></a>

### E-STK-LEDGER-450 · Reject unusable progress files

`validation` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

For a request with a file link, locate its File by URL and progress field before checking for empty work. Read bytes, encoding text in UTF-8 if needed, decompress gzip, decode UTF-8 and parse JSON. Stop on a missing record or corrupt encoding, compression or JSON.

**Conditions**

- The request and file reference are present.

**Refused when**

- Refuse missing files and request restart to avoid omitting accounting transactions.
- Refuse corrupt compressed or JSON data and require restart for the same reason.

**Evidence** [stock_ledger.py L471–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L471-L480) `repost_future_sle`; [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`

**Tests cited** `TestRepostItemValuation.test_missing_or_corrupt_reposting_data_file_fails_loudly`, `TestRepostItemValuation.test_reposting_data_file_is_read_as_bytes`

---

<a id="e-stk-ledger-451"></a>

### E-STK-LEDGER-451 · Restore replay collections independently

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Use a set of voucher tuples for affected transactions, a mapping with saved string keys for resume cursors and a mapping with evaluated pair keys for coverage ends. Supply an empty set and empty maps respectively for missing collections before testing whether work remains.

**Conditions**

- A saved member populates only its own collection.

**Evidence** [stock_ledger.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L474-L480) `repost_future_sle`; [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`; [stock_ledger.py L755–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L755-L762) `get_item_wh_wise_last_posted_sle_from_reposting_data`; [stock_ledger.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L765-L774) `get_item_wh_reposted_till_from_reposting_data`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`

---

<a id="e-stk-ledger-452"></a>

### E-STK-LEDGER-452 · Exclude pending pairs from separate passes

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Pass an empty pending list for every nonmerged pass even if saved pending data exists. Only a request based on Item and Warehouse with more than one row uses the stored pending key when present, including an empty list, or the remaining rows after the first otherwise.

**Conditions**

- A transaction request or absent request never qualifies for merging.

**Evidence** [stock_ledger.py L482–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L482-L503) `repost_future_sle`; [stock_ledger.py L524–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L524-L526) `is_merged_repost`; [stock_ledger.py L529–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L529-L533) `get_pending_item_wh`

**Tests cited** `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`

---

<a id="e-stk-ledger-453"></a>

### E-STK-LEDGER-453 · Require complete replay coordinates

`validation` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Before each valuation, inspect the current work row for item, warehouse, posting date and posting time in that order. Stop at the first null or empty string. Other falsy values pass this check.

**Conditions**

- The current index remains below the work list length.

**Refused when**

- Identify the first missing field as required for replay.

**Evidence** [stock_ledger.py L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L485-L490) `repost_future_sle`; [stock_ledger.py L717–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L717-L721) `validate_item_warehouse`

---

<a id="e-stk-ledger-454"></a>

### E-STK-LEDGER-454 · Propagate landed cost separately

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Construct the valuation run with the caller’s landed-cost voucher flag unchanged alongside independent zero-rate and negative-stock choices. The flag defaults off and suppresses the inline serial trigger for shortage testing. A disallowed negative balance still triggers testing.

**Conditions**

- The current row has passed validation and the loop is active.

**Evidence** [stock_ledger.py L456–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L456-L464) `repost_future_sle`; [stock_ledger.py L485–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L485-L507) `repost_future_sle`; [stock_ledger.py L861–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L861-L872) `update_entries_after.__init__`; [stock_ledger.py L1570–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1570-L1577) `update_entries_after.process_sle`

---

<a id="e-stk-ledger-455"></a>

### E-STK-LEDGER-455 · Bound dependent request retirement

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Use each dated dependent pair after valuation to mark other submitted Queued Item and Warehouse requests for that pair Skipped. Require posting at or after the dependent start and creation through the saved run start or now. When a truthy end exists, also require unchanged-entry skipping enabled and posting strictly before that end.

**Conditions**

- The request and dependent start must exist. No transaction request qualifies.

**Evidence** [stock_ledger.py L509–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L509-L514) `repost_future_sle`; [stock_ledger.py L536–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L536-L575) `skip_reposts_covered_by_dependant_repost`; [stock_ledger.py L578–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L578-L581) `get_reposted_till_condition`; [repost_item_valuation.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L507-L508) `RepostItemValuation.get_repost_started_at`

**Tests cited** `TestRepostItemValuation.test_dependant_repost_keeps_requests_queued_after_start`

---

<a id="e-stk-ledger-456"></a>

### E-STK-LEDGER-456 · Commit the completed pass checkpoint

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

After retiring covered dependencies write the updated affected transactions, coverage ends and original run start. The final call omits resume cursors and pending pairs so both are saved empty. Persist the advanced index, JSON work list, count and progress file together. Commit outside tests and publish the name, index and count for the request.

**Conditions**

- Write this checkpoint after a completed pass. Increment the current index for an individual pass or use the list length for merged work.

**Porting notes**

- The writer dereferences the request. A caller supplying work without a request cannot complete this checkpoint.

**Evidence** [stock_ledger.py L509–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L509-L521) `repost_future_sle`; [stock_ledger.py L608–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L608-L654) `update_args_in_repost_item_valuation`

**Tests cited** `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`

---

<a id="e-stk-ledger-457"></a>

### E-STK-LEDGER-457 · Recover reconciliation current amounts

`calculation` · trigger `called-by:update_entries_after.update_rate_on_stock_reconciliation` · applies to Stock Ledger Entry · confidence high

Sum active voucher and detail value changes or use zero. Round at amount-difference precision. Round counted quantity times valuation rate at amount precision and subtract the rounded difference to get current amount at its precision. Use [E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459) for current units. Persist those fields, current amount divided by current units at current-rate precision or zero without units, and counted less current units at quantity precision, without advancing modification time.

**Conditions**

- The selected reconciliation row is outside an adjustment voucher and has no active adjustment marker.

**Formula**

Current amount = rounded(rounded count amount − rounded detail change).

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1448–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1461) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1463–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1853–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1853-L1867) `get_row_stock_value_difference`

---

<a id="e-stk-ledger-458"></a>

### E-STK-LEDGER-458 · Refresh a value-only reconciliation row

`state` · trigger `called-by:update_entries_after.update_rate_on_stock_reconciliation` · applies to Stock Ledger Entry · confidence high

Cache the set of active adjustment detail identifiers for the voucher on first use. For a selected member, use the preceding position of [E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459) or zeros. Round quantity, rate and stock value independently at the respective current field precisions. Persist current figures, set amount to current amount, quantity difference to zero and amount difference to the rounded active detail change. Leave modification time unchanged.

**Conditions**

- This row-level treatment applies outside Adjustment Entry purpose when an active voucher movement marks this detail as an adjustment.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1463–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1469) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`; [stock_reconciliation.py L1853–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1853-L1867) `get_row_stock_value_difference`

---

<a id="e-stk-ledger-459"></a>

### E-STK-LEDGER-459 · Locate pre-count stock

`state` · trigger `called-by:update_entries_after.update_rate_on_stock_reconciliation` · applies to Stock Ledger Entry · confidence high

Prefer the absolute rounded total quantity of the current bundle. Otherwise a selected subset with a new bundle and full-count option off starts at zero. For other rows look up an active voucher and detail anchor without explicit ordering. Without an anchor retain the row’s current quantity. With an anchor select the latest active pair row strictly earlier by posting instant and creation, descending on both with one result, using zero if no predecessor exists. Round units at current quantity precision.

**Conditions**

- The bundle choices govern ordinary quantity refresh. The predecessor query itself does not exclude the voucher.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1535–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1535-L1557) `StockReconciliation.get_current_qty_from_ledger`; [stock_reconciliation.py L1559–1596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1559-L1596) `StockReconciliation.get_previous_ledger_entry`

---

<a id="e-stk-ledger-460"></a>

### E-STK-LEDGER-460 · Retain the stored posting instant for the caller

`state` · trigger `called-by:get_sle_against_current_voucher` · applies to Stock Ledger Entry · confidence high

Keep a truthy input posting timestamp. Otherwise write the timestamp read by ledger entry name into the arguments when a name exists. If the timestamp is still missing, combine posting date and time and write that result into the same arguments.

**Conditions**

- Read the named entry only when no usable timestamp was supplied.

**Evidence** [stock_ledger.py L2743–2752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2752) `get_sle_against_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`

---

<a id="e-stk-ledger-461"></a>

### E-STK-LEDGER-461 · Return complete rows for the locked posting instant

`integration` · trigger `called-by:get_sle_against_current_voucher` · applies to Stock Ledger Entry · confidence high

Return a list of dictionaries with every ledger column, in ascending creation order, for active entries matching item, warehouse and the resolved instant. Lock the matches for update and force the item, warehouse, posting instant and creation index on MariaDB. Restrict creation to exact equality except during cancellation, which returns all active siblings even across voucher numbers.

**Conditions**

- Only cancellation drops the creation filter. No voucher identity filter or result limit applies.

**Evidence** [stock_ledger.py L2754–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2754-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L2743–2752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2752) `get_sle_against_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_locking_read_of_current_voucher_sle_scans_only_its_item_warehouse`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

---

<a id="e-stk-ledger-462"></a>

### E-STK-LEDGER-462 · Aggregate outstanding batch reservations

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

Join submitted Stock Reservation Entries for this item and warehouse to their children by parent. Require Serial and Batch mode and delivered quantity strictly below reserved quantity. Restrict children to requested batches only for a nonempty list. Group by batch, order by child creation and return the resulting mapping. An empty map ends validation before the availability lookup.

**Conditions**

- The parent must have positive remaining units. No separate child status filter applies.

**Formula**

Reserved units per batch = sum of child quantity minus child delivered quantity.

**Evidence** [stock_ledger.py L3617–3619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3619) `validate_reserved_batch_nos`; [stock_reservation_entry.py L1250–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1250-L1278) `get_sre_reserved_batch_nos_details`

---

<a id="e-stk-ledger-463"></a>

### E-STK-LEDGER-463 · Deduct point-of-sale and reservation quantities in automatic availability

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

For outstanding batch reservations, automatic selection receives the pair and current instant without any reservation bypass. For submitted unconsolidated POS Invoices with matching item and warehouse, sum signed children of the matching active submitted item bundles by batch and warehouse in child index order. Subtract signed stock quantity for named batches without bundles. Next subtract outstanding child units grouped by batch and warehouse for submitted Serial and Batch reservations of this pair with delivered units below reserved. Apply each aggregate to existing keys only, rounding each addition at ledger movement precision. The separate validation subtraction in [E-STK-LEDGER-358](/kb/rules/e-stk-ledger-3/#e-stk-ledger-358) can therefore charge reserved units again.

**Conditions**

- No sales order, pick list, company, voucher exclusion or stock-level mode is supplied.

**Formula**

Adjusted units = rounded(rounded(available units + signed POS adjustment) − outstanding reserved units), applying each step only on a match.

**Evidence** [stock_ledger.py L3617–3635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3635) `validate_reserved_batch_nos`; [serial_and_batch_bundle.py L3779–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3779-L3827) `get_reserved_batches_for_sre`; [serial_and_batch_bundle.py L3863–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`; [serial_and_batch_bundle.py L3692–3776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3692-L3776) `get_reserved_batches_for_pos`; [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`; [serial_and_batch_bundle.py L2787–2819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2787-L2819) `get_filters_for_bundle`

---

<a id="e-stk-ledger-464"></a>

### E-STK-LEDGER-464 · Cap usable batches at the later balance

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

For nonempty current availability set the batch filter to the returned numbers and retain the current expiry cutoff. Remove the posting instant and query again without posting date or quantity limit, allowing negative results and disabling repeated future checks. Index that result by batch and warehouse. Cap only positive current rows with a corresponding later balance. Afterward retain only quantities strictly positive when rounded at Stock Ledger Entry movement precision, without limiting the amount requested.

**Conditions**

- The initial reservation check supplies a posting instant and disables neither reservation nor future checks. Missing future keys leave current quantities intact.

**Formula**

Capped units = max(0, min(current units, later units)).

**Evidence** [stock_ledger.py L3617–3628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3628) `validate_reserved_batch_nos`; [serial_and_batch_bundle.py L3895–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3895-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3963–3984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3963-L3984) `filter_zero_near_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

---

<a id="e-stk-ledger-465"></a>

### E-STK-LEDGER-465 · Choose the last available quantity by batch

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

After the reservation map succeeds, index the automatic results by batch number alone. Later rows overwrite earlier quantities even if warehouses differ. For each requested batch, treat either missing quantity as zero before subtracting reserved from available units.

**Conditions**

- Only requested batches are tested and no check runs for an empty reservation map.

**Evidence** [stock_ledger.py L3617–3635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3635) `validate_reserved_batch_nos`

---

<a id="e-stk-ledger-466"></a>

### E-STK-LEDGER-466 · Combine bundled and direct stock for batch reservation checks

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

Read active ledger entries for the pair through the current instant. Join bundle parents to their children and Batch records, summing signed child units by child batch and warehouse for enabled batches. Separately sum direct ledger movements by non-null batch and warehouse joined to Batch, without testing disabled status. Both searches admit undated expiry or expiry on or after today and order by batch creation ascending. Add direct quantities to matching bundle rows at ledger movement precision and append unmatched direct rows before reservation deductions.

**Conditions**

- The reservation map is nonempty and the automatic lookup has no creation bound, company, batch restriction, picking order or quantity limit.

**Evidence** [stock_ledger.py L3617–3628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3628) `validate_reserved_batch_nos`; [serial_and_batch_bundle.py L4038–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4038-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4388–4454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4388-L4454) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L3847–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3847-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

---

<a id="e-stk-ledger-467"></a>

### E-STK-LEDGER-467 · Resolve global unit conversions for buying prices

`calculation` · trigger `called-by:get_buying_price_per_stock_uom` · applies to Stock Ledger Entry · confidence high

For distinct price and stock units without item conversion rows, first use a positive direct conversion. Otherwise use the reciprocal of a positive reverse conversion. Failing that, try two positive conversions in the same category with a common source, then with a common target. In each paired search order by both record names ascending and take the first match. Round the inverse and both paired ratios at conversion value precision. No result leaves the calling factor at one.

**Conditions**

- Each later search runs only if the preceding one found no row. Identical units give one.

**Formula**

Common source factor = source-to-stock value / source-to-price value. Common target factor = price-to-target value / stock-to-target value.

**Evidence** [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [item.py L1772–1840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1840) `get_uom_conv_factor`

---

<a id="e-stk-ledger-468"></a>

### E-STK-LEDGER-468 · Price a returned supplied material

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Match the supplied row’s finished detail to its original receipt detail and raw material. For nonstandard returns, a flagged return from the original rejected warehouse with a truthy matching warehouse takes zero. Otherwise prefer a non-null tracked rate from [E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469), then the floating weighted rate from original supplied children with nonzero consumed units, grouped by reference and material. When neither applies or for Standard Cost use internal incoming pricing for the material at the supplier warehouse, passing receipt posting fields, company, type, number, supplied detail, bundle, serial, batch and inline tracking flag. Pass consumed units unchanged on returns and negated otherwise.

**Conditions**

- This path is selected by positive Subcontracting Receipt movements with a dependent detail. Original averages require a return against a named receipt. Standard Cost bypasses both rejected and consumed pricing.

**Formula**

Original material rate = sum of rate × consumed units / sum of consumed units.

**Evidence** [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`; [subcontracting_controller.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L190-L207) `SubcontractingController.get_supplied_item_rate_args`; [subcontracting_controller.py L209–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L209-L228) `SubcontractingController.get_consumed_rates_for_return`; [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`

---

<a id="e-stk-ledger-469"></a>

### E-STK-LEDGER-469 · Weight the original consumption rates by returned identity

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

For a linked Subcontracting Receipt return join supplied rows of the submitted original and submitted returns against it, excluding this receipt, to referenced items and bundle children, optionally resolving serial numbers. Order by supplied and child index, processing nonpositive quantities before positive ones. For each original detail (or the item itself when its original link is null) and raw material, create a serial and batch identity on first negative quantity using its incoming rate. Subtract each signed quantity for known identities without excluding exhausted identities from pricing. For a returned bundle match its children by serial and batch, using absolute child units. Otherwise give unit weight to each original identity matching the parsed serial numbers case-insensitively or, without serials, the supplied nonempty batch.

**Conditions**

- Use for nonstandard linked returns. Ignore unmatched identities. Zero matched weight yields no rate.

**Formula**

Tracked rate = sum of matched rate × weight / matched weight, rounded at supplied row rate precision.

**Evidence** [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`; [subcontracting_controller.py L163–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L163-L188) `SubcontractingController.get_serial_batch_return_rate`; [subcontracting_controller.py L230–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L230-L231) `SubcontractingController.is_subcontracting_receipt_return`; [subcontracting_controller.py L379–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L379-L439) `SubcontractingController.get_consumed_serial_batches`; [subcontracting_controller.py L1670–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1670-L1683) `SubcontractingController.get_bundle_entries`

---

<a id="e-stk-ledger-470"></a>

### E-STK-LEDGER-470 · Revalue assets when consumed stock cost changes

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry, Asset Capitalization, Asset · confidence high

For an Asset Capitalization issue with a detail, set the matching stock row rate to absolute value change per unit. Recompute each stock amount from stock units and rate, each service amount from units and rate and each asset value at its own field precision. Sum each category and round to its header precision, then round their combined total to total value precision and copy it to the target incoming rate. If the difference from the old total rounds to zero at that precision, stop without writing. Otherwise block a submitted target, persist the selected stock row and header for other targets, and only for a draft asset add the signed difference to net purchase amount, purchase amount and total asset cost.

**Conditions**

- The source propagation conditions of [E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313) apply and the ledger quantity is negative. Only a material total change reaches the target status check.

**Refused when**

- If consumption cost changes for a submitted target asset, require cancellation of the asset and capitalization before reposting.

**Formula**

Cost adjustment = rounded(new total value − previous total value).

**Evidence** [stock_ledger.py L2302–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2302-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [asset_capitalization.py L422–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L422-L446) `AssetCapitalization.calculate_totals`; [asset_capitalization.py L618–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L618-L626) `AssetCapitalization.add_to_target_asset_cost`; [asset_capitalization.py L628–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L628-L652) `AssetCapitalization.update_stock_item_rate`

---

<a id="e-stk-ledger-471"></a>

### E-STK-LEDGER-471 · Convert Stock Entry additional costs before allocating them

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

After basic pricing, fill each missing cost currency from the expense account or company. Force the exchange rate to one for company currency. Preserve a truthy foreign rate, otherwise validate the account and request the posting-date foreign-to-company rate when currency and date are present. The account lookup returns one for a falsy result. Round the charge at its amount precision before conversion and round the product at its base amount precision.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- Use additional costs on the locked Stock Entry when amount recalculation has not been cached.

**Refused when**

- If the foreign rate lookup cannot resolve the expense account, require a valid account.
- If the resulting exchange rate remains falsy, identify the row and require a rate.

**Open questions**

- Which exchange provider supplies a missing foreign expense rate for a particular posting date?

**Formula**

Company charge = rounded(rounded(charge) × exchange rate).

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`; [taxes_and_totals.py L1609–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1609-L1614) `init_landed_taxes_and_totals.__init__`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`; [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`; [taxes_and_totals.py L1639–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1639-L1642) `init_landed_taxes_and_totals.set_amounts_in_company_currency`; [journal_entry.py L1775–1818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1775-L1818) `get_exchange_rate`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Tests cited** `TestRepostItemValuation.test_recalculate_stock_entry_additional_cost_updates_all_incoming_rows`

---

<a id="e-stk-ledger-472"></a>

### E-STK-LEDGER-472 · Allocate additional costs by cumulative weights

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

Clear the additional costs list if no target row carries an item. Sum base charges into the header and reset all item additional costs to zero. Allocate only to finished rows for Manufacture and Repack, otherwise to target rows. Use basic amounts as weights unless their sum is zero, then use transfer quantities. For each expense account sum amounts and base amounts separately and split each in row order at the first recipient’s additional cost precision. Add each base share to its recipient and round after each addition at that row’s precision.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- A zero total allocation basis leaves all shares zero. This calculation follows currency conversion under [E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471).

**Formula**

Weight = row basis / total basis. Share = rounded(rounded(account amount × cumulative weight) − prior rounded cumulative amount).

**Evidence** [stock_ledger.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2348) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`; [stock_entry.py L2767–2778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2767-L2778) `StockEntry.distribute_additional_costs`; [stock_entry.py L2780–2797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2780-L2797) `StockEntry.get_additional_cost_split`; [stock_entry.py L2799–2806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2799-L2806) `StockEntry.get_additional_costs_by_account`; [stock_entry.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2808-L2818) `StockEntry.get_additional_cost_allocation`; [stock_entry.py L6207–6216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6207-L6216) `split_by_weights`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Tests cited** `TestRepostItemValuation.test_recalculate_stock_entry_additional_cost_updates_all_incoming_rows`

---

<a id="e-stk-ledger-473"></a>

### E-STK-LEDGER-473 · Refresh transfer costs and Stock Entry totals

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

For every source row preserve basic rate, round transfer quantity times basic rate at basic amount precision and include it in consumed cost only without a target. After cost allocation, for every nonzero transfer quantity including source rows, set amount to basic amount plus additional and landed charges rounded at amount precision. Set valuation rate without final rounding. Sum amounts independently for target and source rows and subtract outgoing from incoming for the difference. Set total amount to null for Manufacture and Repack, otherwise sum all row amounts.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- The basic-rate reset flag is off on replay. The subsequent valuation update uses its default of processing source rows too. Zero transfer quantity skips that row update.

**Formula**

Valuation rate = basic rate + (additional cost + landed cost) / transfer quantity.

**Evidence** [stock_ledger.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2348) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`; [stock_entry.py L2300–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2300-L2309) `StockEntry.set_basic_rate`; [stock_entry.py L2463–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2463-L2477) `StockEntry.set_rate_for_outgoing_items`; [stock_entry.py L2820–2833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2820-L2833) `StockEntry.update_valuation_rate`; [stock_entry.py L2835–2843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2835-L2843) `StockEntry.set_total_incoming_outgoing_value`; [stock_entry.py L2845–2848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2845-L2848) `StockEntry.set_total_amount`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Tests cited** `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`

---

<a id="e-stk-ledger-474"></a>

### E-STK-LEDGER-474 · Retain manual and derived zero costs on Stock Entry replay

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

Process unfinished before finished rows, ordering deducted outputs first, then own-cost outputs first and smaller nested secondary counts first within ties. Skip source and manual rows after recalculating the manual basic amount. Zero both fields for a zero-unit secondary output. Outside Receive from Customer force permitted zero valuation on a truthy basic rate or a finished item and alert for previously truthy rates. Apply production and secondary pricing under [E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475) and [E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476), looking up own-cost output rates in the target warehouse. Only when the result is falsy, zero valuation is disallowed and no cost was derived, retry target valuation with company currency, pair, voucher, batch, bundle, posting instant and first movement creation without a missing-rate error.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- Own-cost means Valuation Rate, Manual or a secondary type lacking a BOM secondary link. Derived zero is retained for own-cost or percentage allocations, Manufacture with consumption basis or positive manual value, and Repack with a source row.

**Formula**

Basic amount = transfer units × floating basic rate, rounded at row basic amount precision. Do not round basic rate separately.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`; [stock_entry.py L2300–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2300-L2417) `StockEntry.set_basic_rate`; [stock_entry.py L2419–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2419-L2433) `StockEntry.get_row_valuation_rate`; [stock_entry.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L115-L124) `is_costed_out_of_finished_item`; [stock_entry.py L2513–2515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2513-L2515) `StockEntry.has_manually_rated_finished_items`; [stock_entry.py L2667–2673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2667-L2673) `StockEntry.count_secondary_items_under`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

---

<a id="e-stk-ledger-475"></a>

### E-STK-LEDGER-475 · Divide production cost among automatic finished goods

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

For Manufacture and Repack divide remaining consumption value among finished target-only units excluding manual and zero-permitted outputs. Deduct basic amounts of own-cost and subassembly outputs and unrounded manual finished target-only quantity times rate. Floor the remainder at zero during replay. With a BOM multiply by the remaining percentage after subtracting allocations on distinct referenced secondary rows of that BOM with nonzero transfer units. Manufacture with material consumption enabled, consumption-entry costing enabled and a work order uses summed detail valuation rate times transfer units from submitted Material Consumption for Manufacture entries of that order when present. With material consumption enabled but the latter setting and order combination absent, estimate from BOM component quantities and rates for automatic plus manual units without splitting alternatives only if consumed cost is falsy and no source or consumption basis exists.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- The consumption-entry override and both refusals require matching submitted consumption entries. Repack always uses the source cost. A zero denominator gives zero.

**Settings**

- Manufacturing Settings `material_consumption` and `get_rm_cost_from_consumption_entry` control the work order source.

**Refused when**

- Refuse a raw row lacking finished, secondary and valuation markers when the work order uses recorded consumption, and direct consumption to its own entry.
- Refuse another submitted Manufacture entry for that work order and identify the order.

**Formula**

Base output rate = max(consumed cost − deducted outputs − manual finished value, 0) / eligible units, before BOM allocation.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2347–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2347-L2362) `StockEntry.set_basic_rate`; [stock_entry.py L2435–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2435-L2440) `StockEntry.has_consumption_basis`; [stock_entry.py L2442–2447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2442-L2447) `StockEntry.is_rm_cost_from_consumption_entries`; [stock_entry.py L2449–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2449-L2461) `StockEntry.get_consumption_entries`; [stock_entry.py L2500–2511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2500-L2511) `StockEntry.get_finished_items_qty`; [stock_entry.py L2517–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2517-L2527) `StockEntry.get_manually_rated_finished_items`; [stock_entry.py L2529–2541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2529-L2541) `StockEntry.get_finished_good_cost_allocation_per`; [stock_entry.py L2543–2549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2543-L2549) `StockEntry.get_basic_rate_for_repacked_items`; [stock_entry.py L2577–2579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2577-L2579) `StockEntry.get_costed_out_items_cost`; [stock_entry.py L2581–2582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2581-L2582) `StockEntry.is_costed_out`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L2689–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2689-L2703) `StockEntry._fetch_consumption_entry_cost`; [stock_entry.py L2705–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2705-L2765) `StockEntry.get_basic_rate_for_manufactured_item`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Tests cited** `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-476"></a>

### E-STK-LEDGER-476 · Price percentage-based secondary Stock Entry rows

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

Apply the linked BOM secondary allocation percentage to the consumed cost less deducted outputs. Substitute submitted consumption costs under [E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475) only for Manufacture with work order, both consumption options, consumption entries and falsy outgoing cost. With positive remaining basis and automatic finished units subtract manual finished value with a floor of zero. For a secondary link from another BOM instead use its component cost under [E-STK-LEDGER-477](/kb/rules/e-stk-ledger-4/#e-stk-ledger-477). Divide the allocated share by summed transfer units on rows sharing the secondary link without source, manual rate or own-cost classification.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- The incoming row must reach secondary pricing with a linked BOM secondary item and nonzero transfer quantity. A computed zero is a derived rate.

**Formula**

Secondary rate = basis × allocation percentage / 100 / shared transfer units.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2300–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2300-L2417) `StockEntry.set_basic_rate`; [stock_entry.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L115-L124) `is_costed_out_of_finished_item`; [stock_entry.py L2577–2579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2577-L2579) `StockEntry.get_costed_out_items_cost`; [stock_entry.py L2581–2582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2581-L2582) `StockEntry.is_costed_out`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L2675–2687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2675-L2687) `StockEntry.get_secondary_items_cost_basis`; [stock_entry.py L2689–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2689-L2703) `StockEntry._fetch_consumption_entry_cost`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

---

<a id="e-stk-ledger-477"></a>

### E-STK-LEDGER-477 · Limit nested secondary shares to consumed component value

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

For a secondary link of a different BOM, scale its exploded component stock units by the number of subassembly BOMs made. Multiply by consumed rates or zero for missing rates. Use source details from the qualifying consumption entries of [E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475) when applicable, otherwise the current rows. For each original item or failing that actual item with nonzero source quantity, divide summed basic amounts by the larger of consumed units and BOM-required units at completed quantity. Deduct directly linked own-cost rows and the proportion of deeper secondary rows attributable to this subassembly, flooring net cost at zero.

**Conditions**

- Run only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail.
- A falsy linked secondary stock quantity gives zero immediately. Ignore a proportional deduction when its total required quantity is zero.

**Formula**

BOMs made = secondary units per finished unit × completed units / linked stock quantity. Nested deduction = basic amount × nested units per subassembly × BOMs made × BOM output quantity / total required secondary units.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2381–2384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2381-L2384) `StockEntry.set_basic_rate`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L2593–2615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2593-L2615) `StockEntry.get_sub_assembly_component_cost`; [stock_entry.py L2617–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2617-L2644) `StockEntry.get_consumed_rates`; [stock_entry.py L2646–2665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2646-L2665) `StockEntry.get_secondary_items_cost_within`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

---

<a id="e-stk-ledger-478"></a>

### E-STK-LEDGER-478 · Rebuild subcontract raw material and secondary costs

`calculation` · trigger `called-by:update_entries_after.update_rate_on_subcontracting_receipt` · applies to Stock Ledger Entry · confidence high

Multiply each supplied item’s consumed units by its rate and sum by finished detail. For matching item rows with nonzero quantity store supplied cost and divide by received quantity or failing that accepted quantity. For secondary or valuation rows on linked returns fetch original return pricing under [E-STK-LEDGER-414](/kb/rules/e-stk-ledger-4/#e-stk-ledger-414). Otherwise refresh Valuation Rate rows at their warehouse or header warehouse using company currency, voucher, posting instant and first ledger creation, retaining the old rate on a falsy lookup. For Valuation Rate and Manual rows set units to received minus process loss and accumulate amount by finished reference.

**Conditions**

- Follow the receipt lock under [E-STK-LEDGER-317](/kb/rules/e-stk-ledger-3/#e-stk-ledger-317). Defer other secondary allocations on nonreturns until own costs are known.

**Formula**

Own secondary amount = (received quantity − process loss) × rate.

**Evidence** [stock_ledger.py L2420–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2420-L2424) `update_entries_after.update_rate_on_subcontracting_receipt`; [subcontracting_receipt.py L1228–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1228-L1277) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L739–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L739-L744) `SubcontractingReceipt.get_secondary_item_valuation_rate`; [subcontracting_receipt.py L746–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L746-L756) `SubcontractingReceipt.get_valuation_rate_at_posting`

---

<a id="e-stk-ledger-479"></a>

### E-STK-LEDGER-479 · Allocate subcontract secondary percentages

`calculation` · trigger `called-by:update_entries_after.update_rate_on_subcontracting_receipt` · applies to Stock Ledger Entry · confidence high

On nonlinked receipts price the remaining secondary rows only for nonzero net units with a matching BOM finished row and a resolved BOM secondary allocation. Add each percentage to the finished row’s allocation and assign the computed rate. Calculate amount using net units and the resulting or retained rate. On linked returns reuse percentages from the original receipt’s nonzero-quantity rows outside Manual and Valuation Rate, grouped by original reference and mapped back through the return’s original detail link. Missing allocations contribute zero.

**Conditions**

- Read percentages for the linked BOM Secondary Item names only. Net units are received less process loss. Use received or accepted units for landed cost per unit, defaulting to zero without units.

**Formula**

Secondary rate = ((material + additional + landed + service costs per unit) × finished received units − own secondary cost) × allocation percentage / 100 / secondary net units.

**Evidence** [stock_ledger.py L2420–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2420-L2424) `update_entries_after.update_rate_on_subcontracting_receipt`; [subcontracting_receipt.py L1270–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1270-L1278) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L562–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L562-L585) `SubcontractingReceipt.get_returned_receipt_rows`; [subcontracting_receipt.py L689–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L689-L707) `SubcontractingReceipt.calculate_percentage_secondary_rows`; [subcontracting_receipt.py L709–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L709-L721) `SubcontractingReceipt.get_returned_allocated_per`; [subcontracting_receipt.py L724–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L724-L737) `SubcontractingReceipt.get_cost_allocation_map`; [subcontracting_receipt.py L840–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L840-L849) `SubcontractingReceipt.get_percentage_secondary_rate`

---

<a id="e-stk-ledger-480"></a>

### E-STK-LEDGER-480 · Save subcontract receipt amounts and totals

`calculation` · trigger `called-by:update_entries_after.update_rate_on_subcontracting_receipt` · applies to Stock Ledger Entry · confidence high

For ordinary rows combine material, service, additional and landed costs per unit less secondary cost per unit. For a matched original receipt item restore service cost except for rejected returns which use zero. For nonzero accepted units restore the original secondary cost per unit on matched nonrejected returns, otherwise divide own secondary cost by received or accepted units and consume that allocation, defaulting to zero. Divide truthy landed charges by received or accepted units. For BOM rows replace received units by accepted plus rejected plus process loss and apply the allocation below. For other rows set quantity to received less process loss and amount to quantity times rate.

**Conditions**

- For a linked return read original receipt items by parent and parent type. Use the original received-to-accepted ratio only with nonzero original accepted units outside rejected returns under [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468).

**Steps**

1. With a matching ratio use accepted units × ratio × (rate − additional cost per unit) plus updated received units × additional cost per unit. Otherwise use updated received units × rate.
2. Apply the remaining percentage to that basis and replace the BOM rate. Sum accepted plus rejected units and all amounts into header totals. Persist the header and every receipt item.

**Formula**

BOM amount = basis × (100 − allocated percentage) / 100. Rate = amount / (accepted units or rejected units).

**Evidence** [stock_ledger.py L2420–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2420-L2424) `update_entries_after.update_rate_on_subcontracting_receipt`; [subcontracting_receipt.py L1280–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1280-L1339) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L1341–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1341-L1358) `SubcontractingReceipt.get_returned_costs`; [subcontracting_receipt.py L1360–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1360-L1380) `SubcontractingReceipt.get_received_qty_ratios_for_return`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

---
