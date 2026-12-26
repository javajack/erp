---
title: "E-STK-LEDGER: rules 368 to 508"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-368"></a>

### E-STK-LEDGER-368 · Reset incompatible inputs

`defaulting` · trigger `client` · applies to Repost Item Valuation · confidence high

Changing `based_on` in the browser to Transaction clears `item_code` and `warehouse`, and changing it to Item and Warehouse clears `voucher_type` and `voucher_no`. A change to either voucher field calls the server method `set_company` only when both are filled. That method requires write permission on the request and, for Transaction requests, copies the company of the named voucher into `company`.

**Conditions**

- Other basis values clear nothing.

**Edge cases**

- The browser does not call `set_company` when only the warehouse changes; a request by item and warehouse takes its company from the fetch on the warehouse ([E-STK-LEDGER-378](/kb/rules/e-stk-ledger-4/#e-stk-ledger-378)).

**Evidence** [repost_item_valuation.js L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L49-L63) `<module>`; [repost_item_valuation.js L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L169-L182) `<module>`; [repost_item_valuation.py L374–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L374-L381) `RepostItemValuation.set_company`

---

<a id="e-stk-ledger-369"></a>

### E-STK-LEDGER-369 · Render live request progress

`state` · trigger `client` · applies to Repost Item Valuation · confidence high

When the request form is set up for a document that is not Completed, the browser subscribes to the `item_reposting_progress` event, and on each refresh of a request that is not Completed it draws the progress bars. An event is applied only when its `name` matches the open request and the status is In Progress. A truthy `current_index` overwrites both `current_index` and `items_to_be_repost` from the event, and a truthy `vouchers_posted` overwrites `total_vouchers` and `vouchers_posted`; the dashboard is then reset and redrawn.

**Conditions**

- Zero counters do not replace prior values.
- The subscription is decided by the status at form setup.

**Edge cases**

- The server sends two different events: one with `current_index` and `total_reposting_count`, and one with `total_vouchers` and `vouchers_posted`. Neither carries `items_to_be_repost`, so applying the first kind clears the item list held by the form and the item and warehouse bar of [E-STK-LEDGER-371](/kb/rules/e-stk-ledger-4/#e-stk-ledger-371) is not drawn until the document is loaded again.

**Evidence** [repost_item_valuation.js L44–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L44-L47) `<module>`; [repost_item_valuation.js L65–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L65-L86) `<module>`; [repost_item_valuation.js L100–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L100-L102) `<module>`; [stock_ledger.py L645–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L645-L654) `update_args_in_repost_item_valuation`; [stock_ledger.py L1392–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1392-L1402) `update_entries_after.publish_real_time_progress`

---

<a id="e-stk-ledger-370"></a>

### E-STK-LEDGER-370 · Offer manual recovery

`automation` · trigger `client` · applies to Repost Item Valuation · confidence high

On refresh, a submitted request (`docstatus` 1) with status Failed gets a primary restart button that calls `restart_reposting` and then reloads the document ([E-STK-LEDGER-112](/kb/rules/e-stk-ledger-1/#e-stk-ledger-112)). A submitted request with status Queued gets a start button that calls `execute_repost_item_valuation`, which dispatches the site-wide reposting job rather than only this request ([E-STK-LEDGER-136](/kb/rules/e-stk-ledger-2/#e-stk-ledger-136)). The browser reports a background start only when the call returns a truthy value, so a refusal for being outside the allowed time slot is not reported as started.

**Conditions**

- Other statuses and unsubmitted documents get neither action.

**Edge cases**

- The buttons are not conditioned on the user permissions in the browser; the server methods check write permission.

**Evidence** [repost_item_valuation.js L88–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L88-L120) `<module>`; [repost_item_valuation.js L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L159-L167) `<module>`; [repost_item_valuation.py L1072–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1072-L1096) `execute_repost_item_valuation`

**Tests cited** `TestStockRepostingSettings.test_manual_start_outside_timeslot_is_not_reported_as_started`

---

<a id="e-stk-ledger-371"></a>

### E-STK-LEDGER-371 · Compute progress bars

`calculation` · trigger `client` · applies to Repost Item Valuation · confidence high

Parse the saved work list for its length or use zero. Show pair progress only above one row outside Item and Warehouse mode. Show voucher progress independently only for truthy posted count. Use integer counters, round percentages to 2 places and substitute 0.5 for a falsy result.

**Conditions**

- The voucher denominator has no separate zero guard.

**Edge cases**

- A live progress event can clear `items_to_be_repost` in the form ([E-STK-LEDGER-369](/kb/rules/e-stk-ledger-4/#e-stk-ledger-369)), after which the list length is zero and no item and warehouse bar is drawn.
- The voucher bar is drawn even when only one item and warehouse pair exists or the request is by Item and Warehouse.

**Formula**

Pair percent = 100 × `current_index` / list length. Voucher percent = 100 × `vouchers_posted` / `total_vouchers`.

**Evidence** [repost_item_valuation.js L122–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L122-L157) `<module>`

---

<a id="e-stk-ledger-372"></a>

### E-STK-LEDGER-372 · Colour list rows and restart selected requests

`integration` · trigger `client` · applies to Repost Item Valuation · confidence high

The request list shows Completed in green, Queued and Failed in red, In Progress in orange and any other status in blue; the four named statuses also act as a status filter, while the blue fallback passes a boolean in place of a filter. The list offers a bulk restart action that sends the names of all ticked rows, whatever their status, together with a `status` value of Failed to `bulk_restart_reposting`. That server method accepts only `names`, so the framework drops the extra value, and the method itself skips every request whose status is not Failed. The list refreshes after a successful response.

**Conditions**

- The browser does not filter the ticked rows by status.

**Evidence** [repost_item_valuation_list.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation_list.js#L1-L27) `<module>`; [repost_item_valuation.py L581–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L581-L595) `bulk_restart_reposting`; [base_list.js L637–649](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/list/base_list.js#L637-L649) `<module>`; [__init__.py L1164–1171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1164-L1171) `call`; [__init__.py L1192–1213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1192-L1213) `get_newargs`

---

<a id="e-stk-ledger-373"></a>

### E-STK-LEDGER-373 · Offer generation by state

`automation` · trigger `client` · applies to Stock Closing Entry · confidence high

On refresh the closing form offers a generate button when the status is Queued or Failed, calling `enqueue_job`, and a regenerate button when the status is Completed or Outdated, calling `regenerate_closing_balance`. Both calls freeze the screen and reload the document after the callback. Draft, In Progress and Cancelled entries get neither button. The list shows the status with a colour guessed by the framework and lets it be used as a filter.

**Conditions**

- The buttons depend on status alone; the browser checks neither the document status nor permissions.

**Edge cases**

- Both server methods require write permission and check that the entry is submitted before doing any work.

**Evidence** [stock_closing_entry.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.js#L4-L39) `<module>`; [stock_closing_entry_list.js L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry_list.js#L1-L10) `<module>`; [stock_closing_entry.py L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L339-L346) `StockClosingEntry.enqueue_job`; [stock_closing_entry.py L359–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L359-L366) `StockClosingEntry.regenerate_closing_balance`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-374"></a>

### E-STK-LEDGER-374 · Hide the secondary action

`integration` · trigger `client` · applies to Stock Ledger Entry · confidence high

Whenever the ledger entry form refreshes, hide the page’s secondary button without a role or status test.

**Evidence** [stock_ledger_entry.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.js#L4-L8) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-375"></a>

### E-STK-LEDGER-375 · Offer conversion on refresh

`integration` · trigger `client` · applies to Stock Reposting Settings · confidence high

Every refresh of Stock Reposting Settings adds a button to convert to item based reposting, whether or not `item_based_reposting` is already set. It calls the settings method `convert_to_item_wh_reposting`, described by [E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031), and reloads the form only when the response carries no exception.

**Conditions**

- The button has no local enablement check.

**Porting notes**

- The client option is spelled `frezz`. The call does not establish that the form actually freezes.

**Evidence** [stock_reposting_settings.js L4–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.js#L4-L23) `<module>`

---

<a id="e-stk-ledger-376"></a>

### E-STK-LEDGER-376 · Define the bin record and its identity

`data-model` · trigger `called-by:schema` · applies to Bin · confidence high

A Bin is the stock summary record with a random hash name. It requires the `item_code` link to Item and the `warehouse` link to Warehouse, both read-only, shown in the list and offered as standard filters, with a search index on `warehouse`. The type is marked `in_create`, so users are not offered manual creation, hides the toolbar, enables quick entry, searches by `item_code` and `warehouse`, uses `item_code` as the title and sorts by `creation` ascending. It is not submittable.

**Edge cases**

- The pair of item and warehouse is made unique by the database constraint of the bin controller, stated in [E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004).

**Evidence** [bin.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L24-L48) `<module>`; [bin.json L1–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L1-L70) `<module>`; [bin.json L222–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L222-L232) `<module>`; [bin.json L271–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L271-L278) `<module>`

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

Repost Item Valuation is a submittable document with a random hash name, with import and bulk edit enabled. `based_on` is mandatory, offers Transaction or Item and Warehouse and defaults to Transaction, and `posting_date` is always mandatory. For Transaction the form shows and requires `voucher_type` (a link to DocType) and `voucher_no` (a dynamic link using it), and `posting_date` and `posting_time` are fetched from the voucher and read-only. For Item and Warehouse it shows and requires `item_code` (Item) and `warehouse` (Warehouse), and the two posting fields are editable. `company` links to Company, is fetched from `warehouse.company` and, like `posting_time`, is not mandatory. `voucher_type` and `voucher_no` are list columns and standard filters.

**Conditions**

- The fields shown and required change with basis.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L1-L11) `<module>`; [repost_item_valuation.json L47–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L47-L150) `<module>`; [repost_item_valuation.json L292–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L292-L302) `<module>`

---

<a id="e-stk-ledger-379"></a>

### E-STK-LEDGER-379 · Declare request options and progress fields

`defaulting` · trigger `called-by:schema` · applies to Repost Item Valuation · confidence high

`status` is read-only, starts as Queued and allows In Progress, Completed, Skipped, Failed and Cancelled. The check `allow_negative_stock` defaults to 1, while `via_landed_cost_voucher`, `allow_zero_rate`, `recalculate_valuation_rate`, `skip_unchanged_entries`, `created_by_scheduler`, `recreate_stock_ledgers` and `repost_only_accounting_ledgers` default to 0; `recalculate_valuation_rate` and `skip_unchanged_entries` are hidden. `recreate_stock_ledgers` and `repost_only_accounting_ledgers` are shown only for Transaction, the read-only and search-indexed `reposting_reference` only for accounting-only requests, `error_log` sits in a section shown only for Failed, and `created_by_scheduler` shows only when set. `items_to_be_repost` (code), `current_index` and `gl_reposting_index` (integers, the latter defaulting to 0) are hidden and read-only; `total_reposting_count`, `total_vouchers`, `vouchers_posted` (integers) and the `reposting_data_file` attachment are read-only. Amendment copies none of `status`, `error_log`, `amended_from`, `created_by_scheduler`, the progress fields or the attachment.

**Conditions**

- The amendment link and progress fields are never edited by the user.

**Edge cases**

- `amended_from` is read-only and hidden in print; `items_to_be_repost` and `current_index` are also hidden in print.
- The section holding `total_vouchers` and `vouchers_posted` is hidden.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L79–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L79-L115) `<module>`; [repost_item_valuation.json L151–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L151-L234) `<module>`; [repost_item_valuation.json L235–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L235-L290) `<module>`

---

<a id="e-stk-ledger-380"></a>

### E-STK-LEDGER-380 · Assign request permissions

`permission` · trigger `called-by:schema` · applies to Repost Item Valuation · confidence high

System Manager, Stock Manager and Accounts Manager can create, read, write, delete, submit, email, export, print, report and share. Only the first two receive cancel permission and no listed role receives amend permission. Sort newest creation first.

**Evidence** [repost_item_valuation.py L53–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L53-L89) `<module>`; [repost_item_valuation.json L303–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L303-L350) `<module>`

---

<a id="e-stk-ledger-381"></a>

### E-STK-LEDGER-381 · Define closing snapshot rows

`data-model` · trigger `called-by:schema` · applies to Stock Closing Balance · confidence high

Stock Closing Balance is a non-submittable record in which every field is read-only and none is mandatory; users are not offered manual creation (`in_create`), the toolbar is hidden and copying is allowed. It links `item_code` (Item), `warehouse`, `batch_no` (Batch), `company`, `stock_closing_entry`, `item_group` and `stock_uom` (UOM), and stores `item_name`, `posting_date`, `posting_time`, `posting_datetime`, the float `actual_qty`, the currency fields `valuation_rate`, `stock_value` and `stock_value_difference`, the small text `inventory_dimension_key` and the long text `fifo_queue`. `valuation_rate` and `stock_value` use the company default currency; `stock_value_difference` names no currency option. Search indexes are set on `item_code`, `warehouse`, `posting_date`, `posting_datetime`, `company`, `stock_closing_entry` and `batch_no`. The type declares no naming rule and its controller adds no naming method, so the framework gives rows a hash name unless a site naming rule applies.

**Evidence** [stock_closing_balance.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.py#L8-L36) `<module>`; [stock_closing_balance.json L1–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.json#L1-L135) `<module>`; [stock_closing_balance.json L136–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_balance/stock_closing_balance.json#L136-L243) `<module>`; [naming.py L181–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L181-L199) `set_new_name`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Edge cases**

- Manual creation of these records from the desk is disabled by the `in_create` setting.

**Evidence** [stock_ledger_entry.py L43–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43-L85) `<module>`; [stock_ledger_entry.json L3–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L3-L151) `<module>`; [stock_ledger_entry.json L152–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L152-L281) `<module>`; [stock_ledger_entry.json L302–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L302-L362) `<module>`; [stock_ledger_entry.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L92-L99) `StockLedgerEntry.validate`; [stock_ledger_entry.py L319–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L319-L326) `StockLedgerEntry.validate_mandatory`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-388"></a>

### E-STK-LEDGER-388 · Define scheduling controls

`data-model` · trigger `called-by:schema` · applies to Stock Reposting Settings · confidence high

Stock Reposting Settings is a single record with change tracking. `limit_reposting_timeslot` defaults to 0; when it is set the form shows and requires `start_time` and `end_time` and shows the optional weekday `limits_dont_apply_on`, which may be blank. `notify_reposting_error_to_role` is an optional link to Role. Only System Manager has create, delete, email, print, read, share and write permission. The schema also enables bulk editing and renaming.

**Conditions**

- Only the limit switch makes the times mandatory.

**Evidence** [stock_reposting_settings.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L10-L32) `<module>`; [stock_reposting_settings.json L1–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L1-L79) `<module>`; [stock_reposting_settings.json L133–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L133-L159) `<module>`

---

<a id="e-stk-ledger-389"></a>

### E-STK-LEDGER-389 · Initialize processing switches

`defaulting` · trigger `called-by:schema` · applies to Stock Reposting Settings · confidence high

`item_based_reposting` defaults to 1. `enable_parallel_reposting` and `enable_separate_reposting_for_gl` are shown only when item based reposting is on and default to 0. `no_of_parallel_reposting` defaults to 4 and is shown only when both `item_based_reposting` and `enable_parallel_reposting` equal 1. `repost_incorrect_valuation_entries`, which the schema describes as a weekly automatic repair, and `do_not_fetch_incoming_rate_from_serial_no`, which derives the cost of legacy serial numbers from their inward transaction instead of the serial number record, default to 0.

**Conditions**

- The count visibility test uses strict numeric equality.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` describes the legacy pricing choice.

**Edge cases**

- On save the server can switch `enable_parallel_reposting` off or fill in the parallel count ([E-STK-LEDGER-029](/kb/rules/e-stk-ledger-1/#e-stk-ledger-029)).

**Evidence** [stock_reposting_settings.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L10-L32) `<module>`; [stock_reposting_settings.json L63–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L131) `<module>`

---

<a id="e-stk-ledger-390"></a>

### E-STK-LEDGER-390 · Look up effective standard cost

`defaulting` · trigger `called-by:get_item_standard_rate` · applies to Bin, Stock Ledger Entry · confidence high

For bin refresh use today. For ledger valuation use the posting date. Within the company and item take the latest submitted cost effective by that day, breaking ties by newest creation. No eligible row returns null, which bin multiplication converts to floating zero. The result is cached for the duration of the request.

**Conditions**

- Only Standard Cost takes this path.

**Evidence** [bin.py L71–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L71-L76) `Bin.set_stock_values_from_ledger`; [bin.py L308–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L308-L313) `update_qty`; [stock_ledger.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1512-L1515) `update_entries_after.process_standard_cost`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L344–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L344-L349) `get_item_standard_rate`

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 1 (before the re-read): inaccurate, then corrected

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

**Edge cases**

- Stored rows dated before the request posting date are not read, so such a voucher looks different and is regenerated.
- Two rows on one account with different amounts and no distinguishing cost centers always compare as different.

**Evidence** [repost_item_valuation.py L819–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L819-L824) `repost_gl_entries`; [utils.py L1820–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1820-L1842) `repost_gle_for_stock_vouchers`; [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`; [utils.py L1982–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1982-L2005) `compare_existing_and_expected_gle`

**Tests cited** `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_gl_complete_gl_reposting`

---

<a id="e-stk-ledger-402"></a>

### E-STK-LEDGER-402 · Replace inconsistent accounting

`posting` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence high

For a submitted source with nonempty expected rows but missing or divergent stored rows delete all GL Entry and Payment Ledger Entry records for its voucher identity then regenerate from the normalized expected rows in replay mode. If no expected rows remain just delete both ledgers. Equal postings and nonsubmitted sources are untouched.

**Conditions**

- The delete is by type and number without a cancellation filter.

**Edge cases**

- Advance Payment Ledger Entry rows are not deleted by this replacement.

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

**Edge cases**

- The context `set_warehouse` and `warehouse` values are taken without a user permission test; only the item, item group, brand and company defaults are filtered.

**Evidence** [utils.py L896–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L896-L916) `_update_item_info`; [get_item_details.py L835–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L862) `get_item_warehouse_`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`

---

<a id="e-stk-ledger-406"></a>

### E-STK-LEDGER-406 · Value serials from inward history

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

Positive movements take the bundle total. For other movements prefer supplied serials then bundle serials. Match submitted noncancelled positive inward children for the item, excluding a supplied voucher number. Read the matched rows newest first by posting instant then creation and keep, per serial, the rate of the first row whose warehouse is this warehouse. With an instant restrict to earlier entries or equal instants with an active linked ledger created earlier when an anchor creation exists. Accumulate matched rates and send missing ones to legacy pricing. Query serials in groups of 500. A tied timestamp always requires an active linked ledger, even without an anchor. A zero rate is known and only absent or null rates reach legacy lookup. Outside zero-quantity reconciliation the final division has no zero guard.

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

**Open questions**

- A positive quantity on this path asks for the total of a bundle that is not supplied; the value returned by the framework for a missing name was not established.

**Formula**

Legacy value addition = sum of accumulated serial rates.

**Evidence** [utils.py L484–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L484-L494) `_get_incoming_rate`; [serial_batch_bundle.py L796–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L796-L807) `SerialNoValuation.calculate_stock_value_change`; [deprecated_serial_batch.py L46–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L46-L58) `DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers`; [deprecated_serial_batch.py L66–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L66-L103) `DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos`; [deprecated_serial_batch.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L105-L130) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`; [utils.py L453–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L453-L466) `_get_incoming_rate`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L825–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L825-L847) `SerialNoValuation.get_inward_serial_no_rates`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`; [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L889–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L889-L890) `SerialNoValuation.get_incoming_rate_of_serial_no`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [utils.py L415–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L452) `_get_incoming_rate`; [utils.py L211–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L211-L214) `get_serial_nos_data`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-408"></a>

### E-STK-LEDGER-408 · Partition bundle batches

`defaulting` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

Prefer supplied batch data over bundle extraction. A nonempty explicit batchwise list takes priority. Otherwise Moving Average with global batch pooling treats all as pooled. Else separate flagged batches from the remainder. A positive movement uses bundle total amount. Other movements initialize per-batch balances and include closing, child and legacy data before computing rates. Without supplied data group bundle children with set batches by batch, summing quantities in index order. This returns no child names and an absent bundle or empty result yields an empty mapping.

**Conditions**

- Only a nonempty supplied list overrides method settings.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` pools Moving Average batches. Batch `use_batchwise_valuation` identifies separate lots otherwise.

**Open questions**

- A positive quantity on the direct batch path without a bundle still asks for the total of a bundle that is not supplied; the value returned by the framework for a missing name was not established.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L929–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L929-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-409"></a>

### E-STK-LEDGER-409 · Seed and extend valued batches

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

For a separately valued batch with nonzero available quantity divide accumulated value by quantity. Otherwise use the latest eligible nonzero-quantity child’s absolute change per unit or zero. Order by posting instant then linked active ledger creation or child creation descending, locking outside PostgreSQL. Add each selected rate times its signed batch movement. When movement quantity is falsy substitute the sum of available batch quantities, returning zero if still falsy. Use the child eligibility and time exclusions of [E-STK-LEDGER-409](/kb/rules/e-stk-ledger-4/#e-stk-ledger-409) without the closing lower bound for the latest-rate search. Substituting available units mutates the movement. If warehouse state was supplied, add the change to value using [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054)’s near-zero cutoff, add movement to units and update rate by division only when resulting units are nonzero.

**Conditions**

- Pooled batches are excluded from this addition.
- Batch rates are computed only when the movement is not positive. For a positive `actual_qty` the value change is the bundle `total_amount` and no batch rates are read ([E-STK-LEDGER-408](/kb/rules/e-stk-ledger-4/#e-stk-ledger-408)).

**Formula**

Returned rate = absolute accumulated movement value / absolute effective movement quantity.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [serial_batch_bundle.py L940–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L945) `BatchNoValuation.calculate_avg_rate`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-412"></a>

### E-STK-LEDGER-412 · Price nonindividual batches

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

For each pooled batch use its balance value per unit only with positive units and value. Otherwise subtract separately valued batches from the preceding warehouse totals. Use the remaining quotient if both positive, then the full warehouse quotient if both positive, otherwise zero. Add signed changes to totals and pool balances and write signed value and absolute rate only for named bundled children.

**Conditions**

- Only batches designated as pooled enter this calculation.

**Formula**

Movement value = selected rate × signed child quantity.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L957–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L957-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L210–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`

**Tests cited** `TestStockLedgerEntry.test_intermediate_average_batch_wise_valuation`

---

<a id="e-stk-ledger-414"></a>

### E-STK-LEDGER-414 · Locate a returned movement

`integration` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Match type, original number and item, adding the original detail when linked by the return item. For receipt, purchase invoice and subcontracting detail links restrict warehouse only if the supplied warehouse matches a submitted original acceptance or rejection warehouse. For a subcontract return at the return row warehouse use original rejection warehouse only when explicitly returning rejected units there, otherwise original acceptance warehouse. Select incoming rate on purchase and subcontract returns and absolute change per unit for sales. Resolve a missing original voucher from the cached return header. A supplied item row uses its rejected warehouse for zero accepted and nonzero rejected units, otherwise its regular warehouse. The ordinary single-value ledger read specifies no cancellation, movement-sign or ordering constraint and converts a miss to zero.

**Conditions**

- The subcontract override requires an original detail.

**Edge cases**

- When `get_rate_for_return` is called from stock ledger replay no item row is passed, so the original detail is read from the stored return row.

**Evidence** [stock_ledger.py L2160–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2160-L2190) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [sales_and_purchase_return.py L1208–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1208-L1238) `get_rate_for_return`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [sales_and_purchase_return.py L1378–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1378-L1430) `get_filters`; [sales_and_purchase_return.py L1433–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1433-L1441) `get_subcontracting_return_warehouse`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`; [sales_and_purchase_return.py L1262–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1265) `get_rate_for_return`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_sales_return_valuation_reposting`

---

<a id="e-stk-ledger-415"></a>

### E-STK-LEDGER-415 · Fall back on sales returns

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

For a standalone Sales Invoice or Delivery Note return of a batch and expiry-tracked item with the expired-batch option, explicitly save and return zero if the detail batch is expired on the posting day. Otherwise try packed component pricing then the filtered ledger rate on null. For sales without a truthy rate and original reference together, use detail incoming rate, obtaining internal incoming pricing without missing-rate error if null and a movement exists. For a still-falsy sales rate use the detail selling rate if zero valuation is disallowed. Expiry requires a stored expiry date strictly before the posting day. On the expiry date itself and without an expiry date the override is skipped. Purchase and subcontracting returns have no further fallback: a missing ledger value stays zero. The final selling rate is the `rate` field of the item row as stored, with no conversion to company currency at this step.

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

**Edge cases**

- In a posting batch the probe runs before the new rows are inserted, and its cached counts are reused by later checks of the same voucher, including the bin update.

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

`defaulting` · trigger `called-by:repost_actual_qty; also create_repost_item_valuation_entry callers: set_stock_balance_as_per_serial_no, the cancelled-voucher repair, a stock controller path and data patches` · applies to Repost Item Valuation · confidence high

Use a supplied basis or default to Transaction for a voucher number and Item and Warehouse otherwise. Copy source identity, pair, date, time, company and zero-rate, landed-cost and unchanged-skip choices. Bypass link and permission checks, save and submit. No negative-stock option is copied in this builder.

**Conditions**

- A missing basis selects the automatic default.

**Porting notes**

- Creation bypasses normal link and user permission checks. Preserve the boundary between this internal builder and user-authorized request operations.

**Evidence** [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`

---

<a id="e-stk-ledger-420"></a>

### E-STK-LEDGER-420 · Choose pooled history

`defaulting` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:serial and batch valuation, from _get_incoming_rate and from ledger replay` · applies to Stock Ledger Entry · confidence high

Outside Standard Cost and the prior serialized bundle branch, price batch-tracked bundles when tracking pricing is enabled and either the global disable switch is off or a selected batch uses batchwise valuation. Copy requested units to movement. Receipts take the bundle amount. For nonpositive movements with pooled batches, lock matching active legacy rows when the legacy probe succeeds and submitted active Inward or Outward children, joining Batch and grouping each query by batch. Exclude the named legacy row, current bundle and Pick List children. Accumulate availability, using separate unflagged batch values and units only for Moving Average with the disable switch off.

**Conditions**

- A truthy explicit separate-batch list takes priority. Otherwise the disable switch pools all Moving Average batches, else only unflagged batches enter the pool.
- For legacy rows require an earlier timestamp or earlier creation at equal time. For children use the current creation or active bundle ledger creation and require an earlier active linked ledger creation on ties. Without creation extend each strict time bound by one millisecond.

**Steps**

1. Resolve previous warehouse history under [E-STK-LEDGER-420](/kb/rules/e-stk-ledger-4/#e-stk-ledger-420). In warehouse mode add previous warehouse figures for nonzero legacy availability. After child aggregation overwrite every availability key, even zero balances, with warehouse totals when previous history exists.
2. Price each pooled batch, move the pool balances and write eligible child rows as in [E-STK-LEDGER-412](/kb/rules/e-stk-ledger-4/#e-stk-ledger-412). The normal grouped bundle lookup supplies no names.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` disables separate moving average pool data.

**Formula**

Batch totals = legacy sums + child sums in separate pool mode.

**Evidence** [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L957–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L957-L959) `BatchNoValuation.calculate_avg_rate`; [deprecated_serial_batch.py L318–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L318-L384) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`; [deprecated_serial_batch.py L440–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L440-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [serial_batch_bundle.py L929–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L929-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [deprecated_serial_batch.py L210–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`; [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`; [utils.py L444–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L444-L447) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`; [utils.py L429–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L429-L466) `_get_incoming_rate`; [deprecated_serial_batch.py L15–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L35) `has_legacy_batch_ledgers`

**Tests cited** `TestStockLedgerEntry.test_intermediate_average_batch_wise_valuation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-422"></a>

### E-STK-LEDGER-422 · Convert and round a ledger number

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

The shared number conversion takes null as zero and strips commas from text, converts to a floating number and rounds only when a precision is given. A conversion or rounding failure yields zero, except an invalid rounding method, which is passed on. Rounding uses an explicit method, else the System Settings `rounding_method`, else legacy banker rounding, after converting the precision to an integer. The ledger's finalization that uses it is [E-STK-LEDGER-293](/kb/rules/e-stk-ledger-3/#e-stk-ledger-293).

**Conditions**

- Rounding happens only when a precision is supplied.

**Settings**

- System Settings `rounding_method` selects banker, legacy banker or commercial rounding.

**Refused when**

- When no rounding method matches, report the unsupported choice by name.
- The floating conversion helper propagates the invalid-method exception instead of substituting zero.

**Evidence** [stock_ledger.py L1664–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1679) `update_entries_after.process_sle`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-423"></a>

### E-STK-LEDGER-423 · Resolve banker rounding ties

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

For legacy rounding scale by ten to the precision and round to 8 decimal places. At exact halves choose even for zero precision and the higher integer otherwise. For current banker rounding use the absolute scaled magnitude rounded to 12 places. Return zero for zero input or zero scaled result. Treat a fractional part strictly within epsilon of a half as a tie only when epsilon is below a half. Otherwise use ordinary nearest-even integer rounding. Restore scale and sign.

**Conditions**

- The selected method determines which tie test applies.

**Formula**

Current epsilon = 2 raised to (base 2 logarithm of scaled magnitude − 52.0).

**Evidence** [stock_ledger.py L1664–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1679) `update_entries_after.process_sle`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-ledger-424"></a>

### E-STK-LEDGER-424 · Apply commercial rounding

`calculation` · trigger `called-by:FIFO and LIFO lot matching and purchase return rate matching` · applies to Stock Ledger Entry · confidence high

Return zero for zero input. For finite values whose floating spacing reaches one quarter of the decimal step, quantize the exact floating value as decimal with half ties away from zero and convert back. Otherwise add one spacing in the sign direction before nearest-even rounding to requested precision. Lot rate comparison requests 9 decimal places.

**Conditions**

- Spacing is measured at the absolute input.

**Formula**

Decimal step = 10 raised to negative precision.

**Evidence** [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-425"></a>

### E-STK-LEDGER-425 · Resolve currency precision

`defaulting` · trigger `called-by:get_stock_value_precision (expected valuation tolerances, ledger audit and valuation reports)` · applies to Stock Ledger Entry · confidence high

The stock value precision is resolved from the `stock_value` field of Stock Ledger Entry, with no document and no currency. Use explicit truthy field precision first. For Currency fields such as ledger stock value prefer a configured currency precision, including zero. If absent derive precision from the number format, using a cached currency-specific format when enabled and available or the default format otherwise. Other field types use integer float precision or 3. The stock value call supplies no currency or document, so the company currency field option cannot resolve a currency here. Even when currency formats are enabled this lookup has no company-derived currency key.

**Conditions**

- Null and empty currency precision trigger format fallback.

**Settings**

- System Settings `use_number_format_from_currency` controls format lookup. Defaults `currency_precision` and `float_precision` supply numeric choices.

**Evidence** [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `get_stock_value_precision`; [stock_ledger_entry.json L215–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L215-L223) `<module>`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [meta.py L890–896](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L890-L896) `get_field_currency`; [expected_valuation.py L657–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L661) `ValuationSettings.__init__`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- The delinking runs for every cancelled entry that reaches the processor, whether or not its item is serial or batch tracked.

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L487–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L487-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_batch_bundle.py L412–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L412-L427) `SerialBatchBundle.child_doctype`; [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`; [serial_batch_bundle.py L919–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L919-L925) `is_rejected`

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

<a id="e-stk-ledger-436"></a>

### E-STK-LEDGER-436 · Authorize each rate company

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate, called from the transaction, Stock Entry and Asset Repair forms` · applies to Stock Ledger Entry · confidence high

After warehouse permission checks, test the company supplied in a mapping and independently the cached company of a supplied warehouse. Skip a missing company. For each present one take the session user’s Company grants with no scope or Item scope. An empty allowed set permits access and a nonempty set requires membership.

**Conditions**

- Check the supplied company only for mappings and the warehouse company only for a truthy warehouse.

**Refused when**

- Deny a supplied warehouse outside the nonempty unscoped Warehouse permission set.
- Refuse a present company outside the nonempty allowed set and identify that company.

**Evidence** [utils.py L405–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L405-L412) `get_incoming_rate`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [company_restriction.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L70) `get_allowed_companies`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [utils.py L390–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L390-L405) `get_incoming_rate`

---

<a id="e-stk-ledger-437"></a>

### E-STK-LEDGER-437 · Decide whether a reconciliation entry sets the balance

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

An entry sets the pool balance outright only when it is a Stock Reconciliation entry that is not flagged `is_adjustment_entry`, has no direct `batch_no` and has no value in any configured inventory dimension field. For a serialized item with serial number wise valuation off and without batch numbers, such an entry sets the balance even when it carries a bundle or inline serial numbers, except when it counts selected serial numbers only: it has a bundle, its reconciliation row is found and that row's `reconcile_all_serial_batch` is off. For every other item the entry sets the balance only when it has neither a serial and batch bundle nor inline serial numbers. An entry that does not set the balance is replayed as a movement of its lots.

**Conditions**

- The voucher type is Stock Reconciliation.
- The serial exception needs `has_serial_no` set, `use_serial_no_wise_valuation` off and `has_batch_no` off.
- A bundle entry whose reconciliation row cannot be found is not treated as a selected serial count.

**Evidence** [expected_valuation.py L745–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L745-L760) `ValuationDetails.is_reconciled_balance`; [expected_valuation.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L762-L767) `ValuationDetails.is_specific_serial_batch_count`; [expected_valuation.py L723–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L723-L726) `ValuationDetails.__init__`

**Tests cited** `TestStockValuationComparison.test_serial_no_reconciliation_without_serial_no_wise_valuation`, `TestStockValuationComparison.test_specific_serial_no_reconciliation_without_serial_no_wise_valuation`

---

<a id="e-stk-ledger-438"></a>

### E-STK-LEDGER-438 · Remember a replay movement rate

`calculation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Before applying an ordinary entry, store the absolute quotient of floating value change and movement as the current ledger rate. Store zero for a falsy converted movement. This supplies the final fallback after the warehouse average and remembered rates.

**Conditions**

- Adjustment vouchers and Standard Cost return before this step.

**Formula**

Ledger rate = abs(value change / movement) for nonzero movement, else zero.

**Evidence** [expected_valuation.py L474–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L485) `value_ledger_entry`; [expected_valuation.py L316–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L316-L322) `ItemWarehouseStock.get_rate_to_fall_back_on`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`

---

<a id="e-stk-ledger-439"></a>

### E-STK-LEDGER-439 · Counted quantity and rate of a balance reset

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

A balance reset takes the quantity and valuation rate from the reconciliation row named by the entry's `voucher_detail_no`. When the entry's movement is negative and it carries a bundle or inline serial numbers, the row's `current_valuation_rate` is used as the rate instead. When no row is found, the ledger entry's own `qty_after_transaction` and `valuation_rate` are used. Both values are converted to floats (missing values become zero) and replace the pool only: a moving average pool takes that quantity and rate, and a FIFO or LIFO pool becomes a single layer of them, remembering the rate as last rate when it is not zero. Batch lots and serial lots are left as they are.

**Conditions**

- The entry has qualified as a balance reset.
- Entries of an adjustment voucher and of items under standard costing return before this step ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

**Edge cases**

- Without a reconciliation row the reset adopts the figures of the very entry being checked, so it cannot reveal an error in them.

**Evidence** [expected_valuation.py L769–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L769-L778) `ValuationDetails.get_reconciled_balance`; [expected_valuation.py L486–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L486-L489) `value_ledger_entry`; [expected_valuation.py L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L374-L375) `ItemWarehouseStock.set_reconciled_balance`; [expected_valuation.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L172-L174) `MovingAveragePool.set_balance`; [expected_valuation.py L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L254-L256) `QueuePool.set_balance`; [expected_valuation.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L480) `value_ledger_entry`

**Tests cited** `TestStockValuationComparison.test_stock_reconciliation_sets_qty_and_rate`, `TestStockValuationComparison.test_stock_reconciliation_rate_below_currency_precision`

---

<a id="e-stk-ledger-440"></a>

### E-STK-LEDGER-440 · Route lot movements and label their pricing

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Every movement of an entry is routed to a serial lot when it names a serial number, otherwise to a batch lot when its batch is valued batch wise, otherwise to the pool. Receipts are priced at the movement's rate and labelled as incoming rate. An issued serial is labelled with its receipt rate when it was on hand and as fallback (no stock) when not. An issued batch is labelled batch average when the batch had a positive quantity and fallback when not. A pool issue passes the purchase return rate of the entry (when one exists, even zero) as the preferred rate and is then labelled as return rate; without one it is labelled with the pool's method (FIFO, LIFO or moving average) when the pool quantity was positive before the issue and as fallback when not. Different labels of one entry are joined once each in order of first occurrence.

**Conditions**

- The entry was not a balance reset or a zero-quantity write-off.
- The return rate applies to pool movements only, never to serial or batch lots.
- Entries of an adjustment voucher and of items under standard costing return before this step ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

**Evidence** [expected_valuation.py L582–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L582-L591) `receive_stock`; [expected_valuation.py L594–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L594-L615) `issue_stock`; [expected_valuation.py L312–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L312-L314) `ItemWarehouseStock.pool_basis`; [expected_valuation.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L480) `value_ledger_entry`

**Tests cited** `TestStockValuationComparison.test_batch_wise_valued_batches_go_out_at_their_own_rate`, `TestStockValuationComparison.test_batches_without_batch_wise_valuation_go_through_the_fifo_queue`, `TestStockValuationComparison.test_serial_nos_go_out_at_their_receipt_rate`, `TestStockValuationComparison.test_fifo_purchase_return_goes_out_at_the_returned_receipt_rate`

---

<a id="e-stk-ledger-441"></a>

### E-STK-LEDGER-441 · Discard immaterial residual holdings

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

After an ordinary entry, when the absolute total quantity held is strictly below the quantity tolerance, the leftover value is written off. The pool is emptied (a moving average pool keeps its rate and a queue keeps its last rate), batch lots whose absolute quantity is below 1e-9 are removed, larger batch lots and both serial maps are kept, and the carried value is set to zero. The write-off label is appended to the basis, unless the basis already is exactly that label, when the absolute value of the previous carried value plus the raw value change is at or above the value tolerance. The published stock value is then zero and the value difference is minus the previous carried value.

**Conditions**

- The quantity threshold is strict; the value threshold for the label includes equality.
- The tolerances are one unit in the last place of the site float precision and of the ledger currency precision.
- Entries of an adjustment voucher and of items under standard costing return before this step ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

**Evidence** [expected_valuation.py L499–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L499-L503) `value_ledger_entry`; [expected_valuation.py L386–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L386-L389) `ItemWarehouseStock.write_off_leftover_value`; [expected_valuation.py L176–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L176-L177) `MovingAveragePool.clear`; [expected_valuation.py L258–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L258-L259) `QueuePool.clear`; [expected_valuation.py L657–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L665) `ValuationSettings.__init__`; [expected_valuation.py L645–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L645-L651) `make_expected_values`; [expected_valuation.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L480) `value_ledger_entry`

---

<a id="e-stk-ledger-442"></a>

### E-STK-LEDGER-442 · Round the carried value after an ordinary entry

`calculation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

When stock remains after an ordinary entry, the carried stock value is updated in one of two ways, each rounded to currency precision. A balance reset (basis exactly the reconciled label) or a pooled Moving Average entry takes the whole raw holding value, and then a moving average pool that alone holds the entire nonzero quantity has its rate replaced by carried value divided by pool quantity. Every other entry adds its change in raw holding value to the previously carried value, and the pool rate is not adjusted.

**Conditions**

- The absolute total quantity is at or above the quantity tolerance.
- Entries of an adjustment voucher and of items under standard costing return before this step ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

**Steps**

1. Pick whole or incremental valuation.
2. Round the carried value.
3. After a whole valuation only, synchronize the moving average rate.

**Formula**

Whole entry: carried = round(raw value, currency precision); pool rate = carried / pool quantity. Other entry: carried = round(previous carried + (raw value after - raw value before), currency precision).

**Evidence** [expected_valuation.py L499–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L499-L510) `value_ledger_entry`; [expected_valuation.py L568–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L568-L572) `carry_moving_average_rate_from_rounded_value`; [expected_valuation.py L482–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L482-L483) `value_ledger_entry`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L480) `value_ledger_entry`

**Tests cited** `TestStockValuationComparison.test_moving_average_with_fractional_rates_has_no_rounding_differences`, `TestStockValuationComparison.test_fifo_issues_without_currency_precision_round_like_the_ledger`, `TestStockValuationComparison.test_fifo_issue_at_a_half_cent_rounds_like_the_ledger`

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

`state` · trigger `on_submit, on_cancel` · applies to Stock Reconciliation · confidence high

After all pairs are reset on submission, and after the reversing entries on cancellation, find all bundles with positive document status for the voucher type and number. Group their children with a set batch by batch, summing signed quantity. For each batch lock the current quantity or use floating zero, then add the total rounded at Batch quantity precision, reversing its sign for cancelled document status. Store the resulting batch quantity after validation.

**Conditions**

- Skip absent bundles and empty batch totals. Outside landed cost a negative result is refused.

**Refused when**

- For negative batch quantity outside landed cost, report the deficit and recommend recalculation or an inward movement.

**Formula**

New batch quantity = existing quantity + signed aggregate rounded at batch quantity precision, reversing the aggregate on cancellation.

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`; [serial_batch_bundle.py L1811–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1811-L1830) `get_batchwise_qty`; [stock_controller.py L1842–1845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1842-L1845) `StockController.make_sl_entries`

---

<a id="e-stk-ledger-448"></a>

### E-STK-LEDGER-448 · Default future replay inputs

`defaulting` · trigger `called-by:repost_future_sle, run by repost_sl_entries when a Repost Item Valuation request is processed` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

The work list, voucher type and number, request and forced negative permission start unspecified, and zero-rate permission and landed cost mode default off. A falsy negative override leaves the global Stock Settings switch or the item's own allowance in control. The request processor passes the request's `allow_negative_stock`, landed cost and zero-rate flags; a Transaction based request passes its voucher type and number, and any other request passes its item list from `get_item_reposts`. Because request validation sets `allow_negative_stock` to 1, a validated request replays with negative stock allowed.

**Conditions**

- Apply each default independently when omitted.

**Evidence** [stock_ledger.py L456–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L456-L464) `repost_future_sle`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [repost_item_valuation.py L768–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L768-L785) `repost_sl_entries`; [repost_item_valuation.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L361-L366) `RepostItemValuation.reset_field_values`

---

<a id="e-stk-ledger-452"></a>

### E-STK-LEDGER-452 · Exclude pending pairs from separate passes

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Pass an empty pending list for every nonmerged pass even if saved pending data exists. Only a request based on Item and Warehouse with more than one row uses the stored pending key when present, including an empty list, or the remaining rows after the first otherwise.

**Conditions**

- A transaction request or absent request never qualifies for merging.

**Edge cases**

- A merged run resumed with a saved empty pending list starts no further pairs.

**Evidence** [stock_ledger.py L482–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L482-L503) `repost_future_sle`; [stock_ledger.py L524–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L524-L526) `is_merged_repost`; [stock_ledger.py L529–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L529-L533) `get_pending_item_wh`

**Tests cited** `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`

---

<a id="e-stk-ledger-457"></a>

### E-STK-LEDGER-457 · Recover reconciliation current amounts

`calculation` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

Sum active voucher and detail value changes or use zero. Round at amount-difference precision. Round counted quantity times valuation rate at amount precision and subtract the rounded difference to get current amount at its precision. Use [E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459) for current units. Persist those fields, current amount divided by current units at current-rate precision or zero without units, and counted less current units at quantity precision, without advancing modification time.

**Conditions**

- The selected reconciliation row is outside an adjustment voucher and has no active adjustment marker.

**Formula**

Current amount = rounded(rounded count amount − rounded detail change).

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1448–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1461) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1463–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1853–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1853-L1867) `get_row_stock_value_difference`

---

<a id="e-stk-ledger-458"></a>

### E-STK-LEDGER-458 · Refresh a value-only reconciliation row

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

Cache the set of active adjustment detail identifiers for the voucher on first use. For a selected member, use the preceding position of [E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459) or zeros. Round quantity, rate and stock value independently at the respective current field precisions. Persist current figures, set amount to current amount, quantity difference to zero and amount difference to the rounded active detail change. Leave modification time unchanged.

**Conditions**

- This row-level treatment applies outside Adjustment Entry purpose when an active voucher movement marks this detail as an adjustment.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1463–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1469) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`; [stock_reconciliation.py L1853–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1853-L1867) `get_row_stock_value_difference`

---

<a id="e-stk-ledger-459"></a>

### E-STK-LEDGER-459 · Locate pre-count stock

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

Prefer the absolute rounded total quantity of the current bundle. Otherwise a selected subset with a new bundle and full-count option off starts at zero. For other rows look up an active voucher and detail anchor without explicit ordering. Without an anchor retain the row’s current quantity. With an anchor select the latest active pair row strictly earlier by posting instant and creation, descending on both with one result, using zero if no predecessor exists. Round units at current quantity precision. Reached only during forward replay ([E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313)).

**Conditions**

- The bundle choices govern ordinary quantity refresh. The predecessor query itself does not exclude the voucher.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_reconciliation.py L1535–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1535-L1557) `StockReconciliation.get_current_qty_from_ledger`; [stock_reconciliation.py L1559–1596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1559-L1596) `StockReconciliation.get_previous_ledger_entry`

---

<a id="e-stk-ledger-462"></a>

### E-STK-LEDGER-462 · Aggregate outstanding batch reservations

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

Join submitted Stock Reservation Entries for this item and warehouse to their children by parent. Require Serial and Batch mode and delivered quantity strictly below reserved quantity. Restrict children to requested batches only for a nonempty list. Group by batch, order by child creation and return the resulting mapping. An empty map ends validation before the availability lookup. In this chunk it is reached only from the batch reservation check, which has no caller.

**Conditions**

- The parent must have positive remaining units. No separate child status filter applies.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

**Formula**

Reserved units per batch = sum of child quantity minus child delivered quantity.

**Evidence** [stock_ledger.py L3617–3619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3619) `validate_reserved_batch_nos`; [stock_reservation_entry.py L1250–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1250-L1278) `get_sre_reserved_batch_nos_details`

---

<a id="e-stk-ledger-463"></a>

### E-STK-LEDGER-463 · Deduct point-of-sale and reservation quantities in automatic availability

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

For outstanding batch reservations, automatic selection receives the pair and current instant without any reservation bypass. For submitted unconsolidated POS Invoices with matching item and warehouse, sum signed children of the matching active submitted item bundles by batch and warehouse in child index order. Subtract signed stock quantity for named batches without bundles. Next subtract outstanding child units grouped by batch and warehouse for submitted Serial and Batch reservations of this pair with delivered units below reserved. Apply each aggregate to existing keys only, rounding each addition at ledger movement precision. The separate validation subtraction in [E-STK-LEDGER-358](/kb/rules/e-stk-ledger-3/#e-stk-ledger-358) can therefore charge reserved units again. In this chunk it is reached only from the batch reservation check, which has no caller.

**Conditions**

- No sales order, pick list, company, voucher exclusion or stock-level mode is supplied.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

**Formula**

Adjusted units = rounded(rounded(available units + signed POS adjustment) − outstanding reserved units), applying each step only on a match.

**Evidence** [stock_ledger.py L3617–3635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3635) `validate_reserved_batch_nos`; [serial_and_batch_bundle.py L3779–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3779-L3827) `get_reserved_batches_for_sre`; [serial_and_batch_bundle.py L3863–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`; [serial_and_batch_bundle.py L3692–3776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3692-L3776) `get_reserved_batches_for_pos`; [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`; [serial_and_batch_bundle.py L2787–2819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2787-L2819) `get_filters_for_bundle`

---

<a id="e-stk-ledger-464"></a>

### E-STK-LEDGER-464 · Cap usable batches at the later balance

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

For nonempty current availability set the batch filter to the returned numbers and retain the current expiry cutoff. Remove the posting instant and query again without posting date or quantity limit, allowing negative results and disabling repeated future checks. Index that result by batch and warehouse. Cap only positive current rows with a corresponding later balance. Afterward retain only quantities strictly positive when rounded at Stock Ledger Entry movement precision, without limiting the amount requested. In this chunk it is reached only from the batch reservation check, which has no caller.

**Conditions**

- The initial reservation check supplies a posting instant and disables neither reservation nor future checks. Missing future keys leave current quantities intact.

**Edge cases**

- The second query keeps the reservation and point-of-sale deductions, so the later balance used as the cap already has them applied.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

**Formula**

Capped units = max(0, min(current units, later units)).

**Evidence** [stock_ledger.py L3617–3628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3628) `validate_reserved_batch_nos`; [serial_and_batch_bundle.py L3895–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3895-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3963–3984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3963-L3984) `filter_zero_near_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

---

<a id="e-stk-ledger-466"></a>

### E-STK-LEDGER-466 · Combine bundled and direct stock for batch reservation checks

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

Read active ledger entries for the pair through the current instant. Join bundle parents to their children and Batch records, summing signed child units by child batch and warehouse for enabled batches. Separately sum direct ledger movements by non-null batch and warehouse joined to Batch, without testing disabled status. Both searches admit undated expiry or expiry on or after today and order by batch creation ascending. Add direct quantities to matching bundle rows at ledger movement precision and append unmatched direct rows before reservation deductions. In this chunk it is reached only from the batch reservation check, which has no caller.

**Conditions**

- The reservation map is nonempty and the automatic lookup has no creation bound, company, batch restriction, picking order or quantity limit.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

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

`defaulting` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

Match the supplied row’s finished detail to its original receipt detail and raw material. For nonstandard returns, a flagged return from the original rejected warehouse with a truthy matching warehouse takes zero. Otherwise prefer a non-null tracked rate from [E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469), then the floating weighted rate from original supplied children with nonzero consumed units, grouped by reference and material. When neither applies or for Standard Cost use internal incoming pricing for the material at the supplier warehouse, passing receipt posting fields, company, type, number, supplied detail, bundle, serial, batch and inline tracking flag. Pass consumed units unchanged on returns and negated otherwise.

**Conditions**

- This path is selected by positive Subcontracting Receipt movements with a dependent detail. Original averages require a return against a named receipt. Standard Cost bypasses both rejected and consumed pricing.

**Formula**

Original material rate = sum of rate × consumed units / sum of consumed units.

**Evidence** [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`; [subcontracting_controller.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L190-L207) `SubcontractingController.get_supplied_item_rate_args`; [subcontracting_controller.py L209–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L209-L228) `SubcontractingController.get_consumed_rates_for_return`; [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`

---

<a id="e-stk-ledger-469"></a>

### E-STK-LEDGER-469 · Weight the original consumption rates by returned identity

`defaulting` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
- On that replay path the additional costs come from the locked Stock Entry.

**Refused when**

- If the foreign rate lookup cannot resolve the expense account, require a valid account.
- If the resulting exchange rate remains falsy, identify the row and require a rate.

**Edge cases**

- Because the account lookup returns one for a falsy rate, the missing-rate refusal is not expected to fire on this path.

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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
- The consumption-entry override and both refusals require matching submitted consumption entries. Repack always uses the source cost. A zero denominator gives zero.

**Settings**

- Manufacturing Settings `material_consumption` and `get_rm_cost_from_consumption_entry` control the work order source.

**Refused when**

- Refuse a raw row lacking finished, secondary and valuation markers when the work order uses recorded consumption, and direct consumption to its own entry.
- Refuse another submitted Manufacture entry for that work order and identify the order.

**Edge cases**

- The BOM estimate reads exploded components when the entry has `use_multi_level_bom` on, and asks for quantities that are not converted to stock units.

**Formula**

Base output rate = max(consumed cost − deducted outputs − manual finished value, 0) / eligible units, before BOM allocation.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2347–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2347-L2362) `StockEntry.set_basic_rate`; [stock_entry.py L2435–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2435-L2440) `StockEntry.has_consumption_basis`; [stock_entry.py L2442–2447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2442-L2447) `StockEntry.is_rm_cost_from_consumption_entries`; [stock_entry.py L2449–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2449-L2461) `StockEntry.get_consumption_entries`; [stock_entry.py L2500–2511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2500-L2511) `StockEntry.get_finished_items_qty`; [stock_entry.py L2517–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2517-L2527) `StockEntry.get_manually_rated_finished_items`; [stock_entry.py L2529–2541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2529-L2541) `StockEntry.get_finished_good_cost_allocation_per`; [stock_entry.py L2543–2549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2543-L2549) `StockEntry.get_basic_rate_for_repacked_items`; [stock_entry.py L2577–2579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2577-L2579) `StockEntry.get_costed_out_items_cost`; [stock_entry.py L2581–2582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2581-L2582) `StockEntry.is_costed_out`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L2689–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2689-L2703) `StockEntry._fetch_consumption_entry_cost`; [stock_entry.py L2705–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2705-L2765) `StockEntry.get_basic_rate_for_manufactured_item`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`; [stock_entry.py L4958–4965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4958-L4965) `StockEntry.get_bom_raw_materials`

**Tests cited** `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-476"></a>

### E-STK-LEDGER-476 · Price percentage-based secondary Stock Entry rows

`calculation` · trigger `called-by:update_entries_after.recalculate_amounts_in_stock_entry` · applies to Stock Ledger Entry, Stock Entry · confidence high

Apply the linked BOM secondary allocation percentage to the consumed cost less deducted outputs. Substitute submitted consumption costs under [E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475) only for Manufacture with work order, both consumption options, consumption entries and falsy outgoing cost. With positive remaining basis and automatic finished units subtract manual finished value with a floor of zero. For a secondary link from another BOM the starting basis is instead its component cost under [E-STK-LEDGER-477](/kb/rules/e-stk-ledger-4/#e-stk-ledger-477), and the same manual finished value deduction then applies to it. Divide the allocated share by summed transfer units on rows sharing the secondary link without source, manual rate or own-cost classification.

**Conditions**

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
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

- On the ledger replay path this runs only on an uncached Stock Entry amount refresh, from dynamic pricing or after a forward issue without a dependent detail; the same Stock Entry calculation also runs when the document is rated, outside that path.
- A falsy linked secondary stock quantity gives zero immediately. Ignore a proportional deduction when its total required quantity is zero.

**Formula**

BOMs made = secondary units per finished unit × completed units / linked stock quantity. Nested deduction = basic amount × nested units per subassembly × BOMs made × BOM output quantity / total required secondary units.

**Evidence** [stock_ledger.py L2328–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2335) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2381–2384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2381-L2384) `StockEntry.set_basic_rate`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L2593–2615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2593-L2615) `StockEntry.get_sub_assembly_component_cost`; [stock_entry.py L2617–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2617-L2644) `StockEntry.get_consumed_rates`; [stock_entry.py L2646–2665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2646-L2665) `StockEntry.get_secondary_items_cost_within`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-ledger-478"></a>

### E-STK-LEDGER-478 · Rebuild subcontract raw material and secondary costs

`calculation` · trigger `called-by:update_entries_after.update_rate_on_subcontracting_receipt` · applies to Stock Ledger Entry · confidence high

Multiply each supplied item’s consumed units by its rate and sum by finished detail. For matching item rows with nonzero quantity store supplied cost and divide by received quantity or failing that accepted quantity. For secondary or valuation rows on linked returns fetch original return pricing under [E-STK-LEDGER-414](/kb/rules/e-stk-ledger-4/#e-stk-ledger-414). Otherwise refresh Valuation Rate rows at their warehouse or header warehouse using company currency, voucher, posting instant and first ledger creation, retaining the old rate on a falsy lookup. For Valuation Rate and Manual rows set units to received minus process loss and accumulate amount by finished reference.

**Conditions**

- Follow the receipt lock under [E-STK-LEDGER-317](/kb/rules/e-stk-ledger-3/#e-stk-ledger-317). Defer other secondary allocations on nonreturns until own costs are known.

**Edge cases**

- The valuation lookup for a Valuation Rate row keeps its default refusal, so it can stop the repost for a missing rate ([E-STK-LEDGER-344](/kb/rules/e-stk-ledger-3/#e-stk-ledger-344)).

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

**Audit** round 3 (after the re-read): faithful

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

<a id="e-stk-ledger-481"></a>

### E-STK-LEDGER-481 · Recover sales rates for internal purchase recalculation

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

On an internal supplier purchase, prefer the linked original purchase row’s sales incoming rate for a return. Next use a referenced delivery Packed Item’s incoming rate when present in the name map. Otherwise use the linked Delivery Note Item for Purchase Receipt or Sales Invoice Item for Purchase Invoice. Without that link request internal incoming pricing for negated stock units in the source warehouse using posting or transaction date, posting time or now, bundle, company, voucher, detail and zero allowance, with missing-rate errors disabled. Multiply all but the original purchase return rate by the conversion factor or one.

**Conditions**

- Only a flagged purchase recalculation for an internal supplier reaches this step. A linked sales detail supplies its incoming rate.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L226-L240) `BuyingController.get_component_incoming_rates`; [buying_controller.py L1255–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1305) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L909) `BuyingController.update_valuation_rate`

---

<a id="e-stk-ledger-482"></a>

### E-STK-LEDGER-482 · Classify valuation taxes for purchase recalculation

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For Valuation and Valuation and Total charges take the base amount after discount, negating deductions. Pool On Net Total charges and retain each account and sign. Apply Actual charges marked for full allocation solely to stock and asset items. Use per-item taxes for On Item Quantity and for nonzero On Previous Row Amount or On Previous Row Total charges with item allocation enabled. Take signed floating amounts by tax index and item index from populated transient details or map saved tax and item row names to indices. Spread every other charge independently over all coded items.

**Conditions**

- Only valuation categories affect cost. Shares of nonstock, nonasset rows in a general allocation are not capitalized.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L910–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L910-L944) `BuyingController.update_valuation_rate`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`

---

<a id="e-stk-ledger-483"></a>

### E-STK-LEDGER-483 · Allocate each purchase charge and its rounding remainder

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For each nonzero charge with eligible coded rows use base net amounts as weights. If they sum to zero use quantity. On a Purchase Receipt outside same-company internal transfer with rejected valuation enabled, substitute rejected quantity on zero accepted rows except returns whose original receipt detail accepted units or had no tax amount. Skip a zero aggregate basis. Compute shares in document order for nonzero weights only and add each to the item index balance. Round each share at item tax amount precision and give the last participating row the rounded remaining charge.

**Conditions**

- Use all coded items or only stock and assets as specified by [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-4/#e-stk-ledger-482).

**Formula**

Nonfinal share = rounded(charge × row basis / aggregate basis). Last share = rounded(charge − preceding rounded shares).

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L1149–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1165) `BuyingController.get_chargeable_qty`; [buying_controller.py L1167–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1167-L1174) `BuyingController.get_uncharged_receipt_rows`; [accounts_controller.py L3435–3449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3449) `AccountsController.is_internal_transfer`

---

<a id="e-stk-ledger-484"></a>

### E-STK-LEDGER-484 · Recalculate purchase stock-unit value in company currency

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

Zero the rate for missing item or neither accepted nor rejected quantity. Otherwise consume the net-total tax share under [E-STK-LEDGER-485](/kb/rules/e-stk-ledger-4/#e-stk-ledger-485) even for a nonstock, nonasset item whose rate becomes zero. For stock or asset items round the combined tax share at item tax precision, round row floats except conversion factor and replace a zero factor under [E-STK-LEDGER-345](/kb/rules/e-stk-ledger-3/#e-stk-ledger-345). Start from base net amount or, with a truthy sales incoming rate, use separately rounded stock units times that rate divided by conversion factor. For a falsy amount and rejected units with rejected valuation enabled use rejected units times base net rate. Apply the stock denominator of [E-STK-LEDGER-486](/kb/rules/e-stk-ledger-4/#e-stk-ledger-486) and call the default regional hook, which performs no further calculation.

**Conditions**

- The transit amount uses accepted quantity except for a same-company internal supplier stock receipt with zero accepted quantity, when it uses rejected units. Stock receipts are Purchase Receipt and stock-updating Purchase Invoice.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables rejected amount substitution.

**Formula**

Valuation rate = (net amount + item tax + landed costs + purchase invoice amount difference) / valued stock units. For old subcontracting replace invoice difference by supplied material cost.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L902–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1408–1412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1412) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L1414–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1415) `BuyingController.is_internal_receipt`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2199–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2199-L2200) `update_regional_item_valuation_rate`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L3435–3449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3449) `AccountsController.is_internal_transfer`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`

---

<a id="e-stk-ledger-485"></a>

### E-STK-LEDGER-485 · Consume the On Net Total remainder by purchase row position

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For coded rows with accepted or rejected quantity, assign the remaining signed On Net Total pool when the iteration position equals the maximum item index, counting from one. Otherwise parse the item tax rate mapping when present and sum signed contributions for the retained tax accounts. Use zero for missing rates and skip `N/A`. Subtract the result from the pool before testing whether the item is stock or an asset. Add the other allocations of [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-4/#e-stk-ledger-482) by item index for eligible items.

**Conditions**

- A skipped final position does not pass its remainder back to earlier rows. A truthy sales incoming rate replaces the base net amount with accepted units times that rate.

**Edge cases**

- A row without an item tax rate mapping receives no On Net Total share unless it is at the last position, which receives the whole remainder.

**Formula**

Account contribution = net basis × rate / 100 × sign, with negative sign for a deduction.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L919–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L919-L946) `BuyingController.update_valuation_rate`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-stk-ledger-486"></a>

### E-STK-LEDGER-486 · Determine the purchase valuation denominator

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

Convert accepted units at the row conversion factor and round at stock quantity precision. Add separately converted and rounded rejected units only on a stock-updating Purchase Invoice outside a same-company internal transfer with both rejected valuation and rejected billing enabled. On a falsy resulting quantity use converted rounded rejected units, then accepted units times conversion factor without rounding. Do not apply final rate rounding here.

**Conditions**

- Require a stock or asset item with accepted or rejected quantity. The fallback to rejected units also applies when they were excluded initially.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` and `set_valuation_rate_for_rejected_materials` together permit the additional invoice units.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L952–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L952-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`

---

<a id="e-stk-ledger-487"></a>

### E-STK-LEDGER-487 · Include supplied costs under old subcontracting

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation · confidence high

When a qualifying purchase uses the old subcontracting flow, take only supplied children referencing the purchase detail. The recalculation defaults to resetting outgoing rates. For stock raw materials request incoming pricing for negated consumed quantity in the supplier warehouse with posting fields, child identifier, bundle, serial and batch. Replace the child rate in memory only if the retrieved rate is positive. Sum all matching child amounts and assign the sum to the purchase row’s supplied cost.

**Conditions**

- Nonstock supplied children retain their original rate. The repost routine explicitly persists the resulting purchase item valuation rates only.

**Formula**

Child amount = consumed units × rate rounded at child amount precision. A missing group contributes zero.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [buying_controller.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L909) `BuyingController.update_valuation_rate`; [buying_controller.py L965–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L965-L989) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`

---

<a id="e-stk-ledger-488"></a>

### E-STK-LEDGER-488 · Dispatch bundle pricing for returns and inward stock

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

On the document path select rates only for Inward or Outward bundles outside Installation Note, Job Card, Maintenance Schedule and Pick List. For a named Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, POS Invoice or Subcontracting Receipt read the return flag and original number. Both must be truthy to select linked return pricing. Without that link use the ordinary handler for the bundle direction. When original pricing supplies no details only Inward falls back to ordinary pricing. The bundle recalculation that follows is stated by [E-STK-LEDGER-298](/kb/rules/e-stk-ledger-3/#e-stk-ledger-298).

**Conditions**

- The bundle exists and the movement is nonnegative or is a negative return outside Stock Reconciliation and Asset Capitalization.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L498) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L575–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L575-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-ledger-489"></a>

### E-STK-LEDGER-489 · Locate original bundle rows for tracked returns

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Without a return detail use no original prices. Resolve the original item link by voucher type, retrying through the packed parent detail on a sales miss. Select submitted children of active bundles for original number, item and original detail by ascending bundle creation then child index. On purchase and subcontract receipts and purchase invoices restrict child warehouse when it matches a submitted original accepted or rejected warehouse. For sales, find one delivered packed bundle via the return packed link matching the detail directly or its parent detail and current bundle, without explicit ordering. Move its rows last so they win repeated keys.

**Conditions**

- Linked returns follow [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488). A missing Subcontracting Receipt link selects the supplied-material search of [E-STK-LEDGER-490](/kb/rules/e-stk-ledger-4/#e-stk-ledger-490) instead.

**Open questions**

- POS Invoice is recognised as a linked return but has no entry in the original-row field map, so what the lookup with no field name returns depends on framework behaviour.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L634–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L757–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L757-L780) `SerialandBatchBundle.get_delivered_packed_item_bundle`; [serial_and_batch_bundle.py L782–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L782-L790) `SerialandBatchBundle.get_return_against_packed_item`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`

---

<a id="e-stk-ledger-490"></a>

### E-STK-LEDGER-490 · Recover identity prices from supplied or legacy movements

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For a missing subcontract detail link follow the returned supplied row through the receipt item to its original and consumed material with the same reference and raw item. Restrict consumed rows to the original receipt and submitted children, excluding an item warehouse equal to the original rejected warehouse or its blank substitute. Order by consumed index then child index. For other tracked returns lacking bundle results, read active unbundled ledger rows with null bundle for original number, detail, item and any applicable warehouse, without explicit ordering. Expand inline serials or use the batch, taking incoming rate except on issues where absolute value change per unit applies. Keep the last rate per serial and price each batch from the last contributing bundle only.

**Conditions**

- A linked return requires original detail pricing under [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489). An empty result gives no price map. Legacy rows carry no weighting quantity.

**Formula**

Batch price = sum of signed units × rate / sum of signed units, using the last rate for one row or zero total units.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L634–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L699–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L699-L729) `SerialandBatchBundle.get_valuation_rate_for_returned_supplied_item`; [serial_and_batch_bundle.py L732–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L732-L755) `SerialandBatchBundle.get_valuation_details`; [serial_and_batch_bundle.py L792–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L792-L838) `SerialandBatchBundle.get_legacy_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L4568–4575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4568-L4575) `get_average_rate`

---

<a id="e-stk-ledger-491"></a>

### E-STK-LEDGER-491 · Apply original tracking rates and update return queues

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

With original pricing validate serial and batch membership unless replaying outside tests. Skip rate writes when serial-wise pricing is disabled for a serialized item. Otherwise take the serial rate or, without a serial, the batch rate. On replay replace a null match with the corresponding sorted key at the child’s one-based index. Apply [E-STK-LEDGER-492](/kb/rules/e-stk-ledger-4/#e-stk-ledger-492) before conversion to float. For nonserialized FIFO or LIFO with unflagged batch children, seed from the prior queue when available and process those children in order.

**Conditions**

- Original prices exist under [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489) or [E-STK-LEDGER-490](/kb/rules/e-stk-ledger-4/#e-stk-ledger-490). Only a missing price during replay uses positional substitution.

**Steps**

1. For eligible pooled batches append positive units and rate, or remove absolute negative units using the return price and purchase-return matching. Serialize the resulting queue onto the child.
2. Save each priced child’s incoming rate, signed quantity times rate and queue.

**Refused when**

- When membership checks apply, reject a serial absent from the original and identify the serial and original voucher.
- When membership checks apply, reject a batch absent from the original and identify the batch and original voucher.

**Edge cases**

- The positional substitution is not bounds checked, so a child whose index exceeds the number of original serial numbers or batches fails with an index error.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L616-L632) `SerialandBatchBundle.validate_returned_serial_batch_no`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---

<a id="e-stk-ledger-492"></a>

### E-STK-LEDGER-492 · Override the original outward batch return rate

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For Outward returns without serial tracking collect populated batch identifiers and select only batches with individual valuation enabled. Restrict the outward pricing input to those batches. For each nonserial child with nonzero available quantity replace the original price with the absolute current batch average, including a zero average. Absent or zero availability preserves the original price.

**Conditions**

- Require original return pricing. Skip this override for Moving Average with global batchwise valuation disabled, for serial tracking, for Inward, or when no eligible batches exist.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` suppresses this override for Moving Average.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L548) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L579–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L579-L614) `SerialandBatchBundle.get_batchwise_return_avg_rates`; [serial_and_batch_bundle.py L964–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L986) `SerialandBatchBundle.get_sle_for_outward_transaction`

---

<a id="e-stk-ledger-493"></a>

### E-STK-LEDGER-493 · Choose the initial inward bundle price

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Start with zero and read a linked detail when both voucher and detail are supplied. Use valuation rate except for Sales Invoice, Delivery Note and Quotation using incoming rate and POS Invoice using rate. Use the voucher Item table except Stock Entry Detail, Asset Capitalization Stock Item, Asset Repair Consumed Item and Quotation Packed Item. Subcontracting Receipt requires a detail and uses rate on the supplied row if present, otherwise the receipt item. On null sales detail pricing try packed incoming rate by parent detail and item then by detail name. For rejected purchase transit stock prefer a truthy sales incoming rate divided by conversion factor or one.

**Conditions**

- Use on ordinary Inward pricing or the Inward fallback under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488). A numeric zero sales rate does not start the packed lookup.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L575–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L575-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L1016–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1016-L1085) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1567–1584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1567-L1584) `SerialandBatchBundle.get_transit_rate`; [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`

---

<a id="e-stk-ledger-494"></a>

### E-STK-LEDGER-494 · Write inward bundle children and preserve packed prices

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Prefer the transfer identity map from [E-STK-LEDGER-495](/kb/rules/e-stk-ledger-4/#e-stk-ledger-495) or, when empty, original consumed identity rates from [E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469) for nonrejected, nonstandard supplied returns. Default missing keys to the row rate of [E-STK-LEDGER-493](/kb/rules/e-stk-ledger-4/#e-stk-ledger-493). Force rejected units to zero on Subcontracting Receipt or when unvalued under the purchase settings, except transit stock is valued. Otherwise skip a child only for equal rates at incoming precision, no queue, no queue treatment and truthy quantity and value change. A packed fallback preserves a truthy existing child rate even after the zero override. Write a floating rate, recomputing signed value for truthy quantity only.

**Conditions**

- An inward rate refresh is due under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488). For FIFO or LIFO with unflagged batches initialize the queue from a populated predecessor queue when available. Append each unflagged batch child’s units and rate and serialize onto the child. Use the grouped writes of [E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307).

**Settings**

- Outside transit, rejected valuation requires Buying Settings `set_valuation_rate_for_rejected_materials` and for Purchase Invoice also `bill_for_rejected_quantity_in_purchase_invoice`.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L1016–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1016-L1118) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1538–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1538-L1565) `SerialandBatchBundle.get_subcontracting_return_rates`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L4559–4565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4559-L4565) `group_by_rate`

---

<a id="e-stk-ledger-495"></a>

### E-STK-LEDGER-495 · Carry outward identity rates into transfer receipts

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For an inward bundle with a detail and tracking pricing enabled, select uncancelled Outward bundles by voucher type, detail and item. Use only submitted matches if any, otherwise all matches. Read their children by parent without a specified order and keep the last price per serial and batch combination. Stock Entry needs a source warehouse and adds detail additional cost per transfer unit. Delivery Note and Sales Invoice need a target warehouse and add nothing. Purchase Receipt and Purchase Invoice need a source warehouse and add landed charges per stock unit except for rejected or zero stock quantity which add nothing.

**Conditions**

- Other types, missing warehouse links, no matching bundles or a serialized item with serial-wise pricing disabled yield an empty map.

**Formula**

Identity price = outward child incoming rate + transfer cost per unit.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L1085–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1085-L1092) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1463–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1463-L1499) `SerialandBatchBundle.get_transfer_rates`; [serial_and_batch_bundle.py L1501–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1501-L1536) `SerialandBatchBundle.get_transfer_added_cost_per_unit`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---

<a id="e-stk-ledger-496"></a>

### E-STK-LEDGER-496 · Check outward bundle batches on the document path

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip ordinary Outward pricing when serial-wise valuation is disabled for a serialized item. Otherwise construct the movement with bundle instant, creation, pair, company, type, detail and bundle, adding voucher number only on submission. Normalize child quantities and values to negative magnitudes, capping serial quantities at one in magnitude, save total quantity and use it as movement. Use serial valuation when tracked and batch valuation otherwise, with child queue pricing under [E-STK-LEDGER-363](/kb/rules/e-stk-ledger-3/#e-stk-ledger-363). For batch pricing round available quantity at child quantity precision and add the separately rounded child quantity only on a submitted bundle. Save child rates, signed changes and queues under [E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307).

**Conditions**

- Only ordinary Outward pricing reached under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488) applies. Check batch deficits only when negative stock is disallowed. Exempt an outward Stock Reconciliation detail whose absolute count exactly matches the absolute shortage.

**Refused when**

- Reject a nonexempt negative batch balance and report batch, item, warehouse and negative quantity.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L840–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L852) `SerialandBatchBundle.calculate_total_qty`; [serial_and_batch_bundle.py L867–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L939) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L961) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L964–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L986) `SerialandBatchBundle.get_sle_for_outward_transaction`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---

<a id="e-stk-ledger-497"></a>

### E-STK-LEDGER-497 · Define the bin quantity fields

`data-model` · trigger `called-by:schema` · applies to Bin · confidence high

A Bin holds these read-only float quantities: `actual_qty`, `planned_qty`, `indented_qty` (requested quantity), `ordered_qty`, `reserved_qty` (reserved for sales), `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan`, `projected_qty` and `reserved_stock`. The fields `actual_qty`, `ordered_qty`, `indented_qty` and `reserved_qty` default to 0.00 and `reserved_stock` defaults to 0; the other five declare no default. The list view shows `reserved_qty`, `actual_qty` and `ordered_qty`.

**Evidence** [bin.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L24-L48) `<module>`; [bin.json L63–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L63-L130) `<module>`; [bin.json L165–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L165-L197) `<module>`

---

<a id="e-stk-ledger-498"></a>

### E-STK-LEDGER-498 · Define the bin unit and value fields

`data-model` · trigger `called-by:schema` · applies to Bin · confidence high

A Bin links `stock_uom` to UOM and `company` to Company, the latter fetched from `warehouse.company`. It stores `valuation_rate` and `stock_value` as plain floats rather than currency fields. All four are read-only.

**Evidence** [bin.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L24-L48) `<module>`; [bin.json L131–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.json#L131-L164) `<module>`

---

<a id="e-stk-ledger-499"></a>

### E-STK-LEDGER-499 · Declare movement identity and reference fields

`data-model` · trigger `called-by:schema` · applies to Stock Ledger Entry · confidence high

A movement row identifies stock by `item_code` (link to Item) and `warehouse` (link to Warehouse), and time by `posting_date`, `posting_time` and `posting_datetime`. Its origin is `voucher_type` (link to DocType), `voucher_no` (dynamic link), `voucher_detail_no` and `dependant_sle_voucher_detail_no`. Tracking is held in `serial_and_batch_bundle` (link), the long text `serial_no` and the plain data field `batch_no`, and context in `company`, `fiscal_year` (plain data), `project` (link to Project) and `stock_uom` (UOM). Search indexes are set on `batch_no`, `voucher_type`, `voucher_detail_no`, `project` and `serial_and_batch_bundle`.

**Edge cases**

- The schema does not mark `project`, `dependant_sle_voucher_detail_no`, `serial_and_batch_bundle` or `posting_datetime` read-only; no role has write permission on the type ([E-STK-LEDGER-387](/kb/rules/e-stk-ledger-4/#e-stk-ledger-387)).

**Evidence** [stock_ledger_entry.py L46–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L46-L85) `<module>`; [stock_ledger_entry.json L48–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L48-L164) `<module>`; [stock_ledger_entry.json L182–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L182-L192) `<module>`; [stock_ledger_entry.json L240–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L240-L269) `<module>`; [stock_ledger_entry.json L277–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L277-L281) `<module>`; [stock_ledger_entry.json L310–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L310-L348) `<module>`

---

<a id="e-stk-ledger-500"></a>

### E-STK-LEDGER-500 · Declare movement quantity, rate and value fields

`data-model` · trigger `called-by:schema` · applies to Stock Ledger Entry · confidence high

A movement row stores the quantity change `actual_qty` and the balance `qty_after_transaction` as floats, `incoming_rate`, `outgoing_rate`, `valuation_rate` (the average rate), the balance value `stock_value` and the change `stock_value_difference` as currency fields in the company default currency, and the FIFO queue of quantity and rate pairs in the long text `stock_queue`. All of these are read-only, and `stock_queue` is left out of print.

**Evidence** [stock_ledger_entry.py L46–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L46-L85) `<module>`; [stock_ledger_entry.json L153–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L153-L181) `<module>`; [stock_ledger_entry.json L193–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L193-L239) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-501"></a>

### E-STK-LEDGER-501 · Declare closing entry field properties

`data-model` · trigger `called-by:schema` · applies to Stock Closing Entry · confidence high

The closing entry fields are `naming_series` with the single series CBAL-.#####, the mandatory and search-indexed `company` link, the read-only `status` (default Draft, shown in the list and preview), the read-only and uncopied date `from_date`, the mandatory date `to_date`, and the read-only, uncopied, print-hidden and search-indexed `amended_from` link to another closing entry. The type is submittable and may be renamed.

**Evidence** [stock_closing_entry.py L106–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L106-L121) `<module>`; [stock_closing_entry.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.json#L1-L20) `<module>`; [stock_closing_entry.json L21–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.json#L21-L84) `<module>`

---

<a id="e-stk-ledger-502"></a>

### E-STK-LEDGER-502 · Leave the stock ledger out of linked document discovery

`integration` · trigger `called-by:get_linked_doctypes` · applies to Stock Ledger Entry · confidence high

The Stock Ledger Entry module sets `exclude_from_linked_with` to true. When the framework builds the list of document types that link to a record, it loads the module of each non-custom candidate type and removes those with this flag, so ledger rows are not offered as linked documents of an item, warehouse or voucher through that lookup.

**Edge cases**

- Custom document types are not tested for the flag.

**Porting notes**

- The same framework lookup is also imported by the user permission screens to list the types a restriction can apply to.

**Evidence** [stock_ledger_entry.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43-L43) `<module>`; [linked_with.py L972–993](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L972-L993) `remove_excluded_doctypes`; [linked_with.py L939–950](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L939-L950) `_get_linked_doctypes`

---

<a id="e-stk-ledger-503"></a>

### E-STK-LEDGER-503 · Apply the stock freeze to repost requests

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Every repost request, whatever its basis and including accounting-only ones, checks its `posting_date` against the two freeze settings of Stock Settings. A date on or before `stock_frozen_upto` is refused unless the current user holds `stock_auth_role`. Independently, when `stock_frozen_upto_days` is not zero, a posting date that plus that many days is today or earlier is refused unless the user holds the same role.

**Conditions**

- The date check applies only when `stock_frozen_upto` is set.
- The age check applies only when `stock_frozen_upto_days` converts to a nonzero integer.

**Settings**

- Stock Settings `stock_frozen_upto` sets the last frozen date.
- Stock Settings `stock_frozen_upto_days` sets the age limit in days.
- Stock Settings `stock_auth_role` names the only role that may pass either check.

**Refused when**

- A posting date on or before the freeze date is refused as a frozen stock transaction for a user without the role.
- A posting date that has reached the age limit is refused for a user without the role, naming the number of days.

**Edge cases**

- With no role configured, neither check has a role that a user can hold, so the frozen dates are refused.
- The posting time plays no part.

**Porting notes**

- The settings are read from the cached settings document.

**Formula**

age refusal when posting_date + stock_frozen_upto_days &lt;= today

**Evidence** [repost_item_valuation.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L358-L359) `RepostItemValuation.validate_stock_freeze`; [stock_ledger_entry.py L453–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L479) `check_stock_frozen_date`; [repost_item_valuation.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L122) `RepostItemValuation.validate`

**Tests cited** `TestRepostItemValuation.test_repost_refused_inside_stock_freeze`

---

<a id="e-stk-ledger-504"></a>

### E-STK-LEDGER-504 · Restate only pool stock on a count

`calculation` · trigger `called-by:value_ledger_entry; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Applying a reconciled balance in the expected valuation replaces only the untracked pool with the counted quantity and rate. Batch lots, held serial rates and serials issued before receipt are left as they are and still count toward the warehouse quantity and value.

**Conditions**

- The replayed reconciliation entry sets an absolute balance.
- Entries of an adjustment voucher and of items under standard costing return before this step ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

**Evidence** [expected_valuation.py L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L374-L375) `ItemWarehouseStock.set_reconciled_balance`; [expected_valuation.py L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L295-L301) `ItemWarehouseStock.qty`; [expected_valuation.py L304–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L304-L310) `ItemWarehouseStock.value`; [expected_valuation.py L486–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L486-L488) `value_ledger_entry`; [expected_valuation.py L474–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L480) `value_ledger_entry`

---

<a id="e-stk-ledger-505"></a>

### E-STK-LEDGER-505 · Mark a voucher’s ledger entries cancelled

`state` · trigger `called-by:make_sl_entries on cancellation; api:fix_uncancelled_entries (Stock Ledger Entries of Cancelled Vouchers report)` · applies to Stock Ledger Entry · confidence high

All active Stock Ledger Entries of a voucher type and number are marked `is_cancelled` with the current time and user as last modification, by one direct update with no document events. Besides normal cancellation, a repair action uses this for vouchers that are already cancelled (document status 2) but still have active entries: it is limited to the Stock Manager and System Manager roles, checks user permissions, marks the entries, cancels the voucher's serial and batch bundles and queues reposting.

**Conditions**

- Only entries with `is_cancelled` off are changed.
- The repair does nothing for a voucher that is not cancelled or has no active entry.

**Refused when**

- The repair is refused when the user's record-level permissions do not cover the voucher, its ledger entries or its bundles.

**Evidence** [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [stock_ledger_entries_of_cancelled_vouchers.py L205–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L205-L219) `fix_uncancelled_entries`; [stock_ledger_entries_of_cancelled_vouchers.py L226–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L226-L253) `validate_voucher_permission`; [stock_ledger_entries_of_cancelled_vouchers.py L256–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L256-L269) `fix_voucher`

---

<a id="e-stk-ledger-506"></a>

### E-STK-LEDGER-506 · Freeze and closing checks can refuse the full quantity rebuild

`validation` · trigger `called-by:repost_actual_qty (validation of the request it submits)` · applies to Repost Item Valuation, Bin · confidence high

The full rebuild of a pair submits a repost request dated 1900-01-01, and that request is validated like any other. It is therefore refused when the company has a submitted Period Closing Voucher ending on or after that date, when a protected Stock Closing Entry covers it, when the company's accounts frozen date or the stock freeze settings cover it for a user without the exempting role, or when a later voucher falls in a closed Accounting Period. In practice a company with any such closing or freeze cannot use this rebuild.

**Conditions**

- The request's company is derived from the warehouse before these checks.

**Settings**

- Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries`; Stock Settings `stock_frozen_upto`, `stock_frozen_upto_days` and `stock_auth_role`.

**Refused when**

- The request is refused when a period closing covers its posting date.
- The request is refused when a stock closing entry covers its posting date.
- The request is refused when the accounts are frozen for that date and the user lacks the allowed role.
- The request is refused when stock transactions are frozen up to a date or by age and the user lacks the authorised role.
- The request is refused when a later voucher of the pair falls in a closed accounting period.

**Edge cases**

- The accounting period check of later vouchers applies only with perpetual inventory enabled.

**Evidence** [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [repost_item_valuation.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L122) `RepostItemValuation.validate`; [repost_item_valuation.py L211–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L211-L242) `RepostItemValuation.validate_period_closing_voucher`; [repost_item_valuation.py L248–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L248-L269) `RepostItemValuation.validate_later_vouchers_in_closed_period`; [repost_item_valuation.py L333–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L333-L356) `RepostItemValuation.validate_accounts_freeze`; [repost_item_valuation.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L358-L359) `RepostItemValuation.validate_stock_freeze`; [stock_ledger_entry.py L453–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L480) `check_stock_frozen_date`

---

<a id="e-stk-ledger-507"></a>

### E-STK-LEDGER-507 · Commercial rounding of ledger numbers

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

When the rounding method is Commercial Rounding, zero returns zero. Otherwise, if the number is finite and its unit in the last place is at least a quarter of the rounding step (10 to the power of minus the precision), the number is rounded exactly in decimal with halves away from zero. In all other cases one unit in the last place, with the number's sign, is added before ordinary rounding at the precision.

**Conditions**

- The System Settings `rounding_method` or the explicit method is Commercial Rounding.

**Settings**

- System Settings `rounding_method`.

**Evidence** [stock_ledger.py L1664–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1667) `update_entries_after.process_sle`; [data.py L1246–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1246-L1255) `rounded`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="e-stk-ledger-508"></a>

### E-STK-LEDGER-508 · A missing bundle leaves the balance unchanged

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

When an entry is routed to bundle valuation but its Serial and Batch Bundle record does not exist, the bundle routine returns at once. Neither the running quantity nor the running value or rate is changed by the entry's movement, no error is raised, and the entry is then finalized and written with the unchanged running balance, giving a value difference equal to the rounded running value minus the previous value.

**Conditions**

- The entry has a `serial_and_batch_bundle`, serial and batch valuation is not skipped and the method is not Standard Cost.
- The availability check did not already stop the entry.

**Evidence** [stock_ledger.py L1797–1799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1799) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L1604–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1609) `update_entries_after.process_sle`; [stock_ledger.py L1664–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1683) `update_entries_after.process_sle`

---
