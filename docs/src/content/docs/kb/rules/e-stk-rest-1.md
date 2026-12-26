---
title: "E-STK-REST: rules 001 to 120"
description: "Rule catalogue for Remaining stock documents, pages and helpers, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [Remaining stock documents, pages and helpers](/kb/inventory/e-stk-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rest-001"></a>

### E-STK-REST-001 · Quick Stock Balance is a single, non-submittable lookup form

`data-model` · trigger `called-by:framework document schema loading` · applies to Quick Stock Balance · confidence high

`Quick Stock Balance` is a single settings-style record (`issingle`) of the Stock module, not a child table and not submittable, so it holds one set of values. It has quick entry, track changes, a hidden toolbar, copying allowed, grid editing enabled, appears by name in global search and sorts by `creation` in `DESC` order. The form lays out `warehouse`, `date`, `item_barcode` and `item` first, then the item name, description and image, then quantity and value. It declares no naming rule and no status list.

**Evidence** [quick_stock_balance.json L100–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L100-L140) `<module>`; [quick_stock_balance.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L1-L8) `<module>`; [quick_stock_balance.js L4–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L4-L91) `<module>`; [quick_stock_balance.json L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L9-L22) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-stk-rest-002"></a>

### E-STK-REST-002 · Quick Stock Balance input fields

`data-model` · trigger `client` · applies to Quick Stock Balance · confidence high

The inputs are `warehouse` (link to `Warehouse`, mandatory), `item` (link to `Item`, labelled as item code, mandatory), `date` (date, mandatory, default `Today`) and `item_barcode` (free data field, optional). `warehouse`, `item` and `date` are shown in list views. None has a conditional display expression.

**Evidence** [quick_stock_balance.json L23–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L23-L48) `<module>`; [quick_stock_balance.json L91–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L91-L98) `<module>`; [quick_stock_balance.js L4–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L4-L91) `<module>`

---

<a id="e-stk-rest-003"></a>

### E-STK-REST-003 · Quick Stock Balance result fields

`data-model` · trigger `client` · applies to Quick Stock Balance · confidence high

The result fields are `item_name` (fetched from `item.item_name`), `item_description` (fetched from `item.description`, small text whose declared default is blank space), `qty` (Float, available quantity) and `value` (Currency, stock value), all read-only, and `image`, an image view of the `image` value that is left out of prints. The quantity and value are not computed by the definition itself.

**Evidence** [quick_stock_balance.json L49–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L49-L90) `<module>`; [quick_stock_balance.js L4–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L4-L91) `<module>`

---

<a id="e-stk-rest-004"></a>

### E-STK-REST-004 · Quick Stock Balance role permissions

`permission` · trigger `called-by:framework permission checks` · applies to Quick Stock Balance · confidence high

The roles `System Manager`, `Stock User` and `Stock Manager` each may create, read, write, delete and share the record. No other role is granted anything, and no right for export, print, email, submit or cancel is declared.

**Evidence** [quick_stock_balance.json L109–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.json#L109-L134) `<module>`; [quick_stock_balance.js L4–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L4-L91) `<module>`

---

<a id="e-stk-rest-005"></a>

### E-STK-REST-005 · Quick balance form asks for warehouse and date before an item

`validation` · trigger `client` · applies to Quick Stock Balance · confidence high

The lookup needs both `warehouse` and `date`. When the item picker searches, or when `item` or `item_barcode` changes, while either is empty, a message asks for both, the `item` value is cleared and the form is redrawn. Changing `warehouse` or `date` does the same only if an item or barcode is already entered and one of the two required values is empty. The item picker itself applies no filter.

**Edge cases**

- Only `item` is cleared; a typed `item_barcode` stays on the form.

**Evidence** [quick_stock_balance.js L5–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L5-L11) `<module>`; [quick_stock_balance.js L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L29-L33) `<module>`; [quick_stock_balance.js L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L59-L61) `<module>`; [quick_stock_balance.js L35–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L35-L57) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-006"></a>

### E-STK-REST-006 · Quick balance form looks up figures on every input change

`automation` · trigger `client` · applies to Quick Stock Balance · confidence high

Changing `warehouse` or `date` triggers a lookup only when an item or barcode is present; changing `item` or `item_barcode` always runs the handler, which calls the server only when warehouse and date are set and an item or barcode is filled in. The last changed of item or barcode decides which is sent: the server method `get_stock_item_details` receives warehouse and date plus either `item` or `barcode`. From a returned result, the typed barcode is cleared if it is not among the returned `barcodes`, and then `item`, `qty`, `value` and `image` are set from the response. Setting `item` in this way runs the item handler again only when the value differs from the one already on the form.

**Porting notes**

- The repeated trigger relies on the framework ignoring unchanged values.

**Evidence** [quick_stock_balance.js L35–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L35-L57) `<module>`; [quick_stock_balance.js L59–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L59-L90) `<module>`; [form.js L2114–2121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L2114-L2121) `<module>`; [model.js L555–569](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L555-L569) `<module>`

---

<a id="e-stk-rest-007"></a>

### E-STK-REST-007 · Quick balance form cannot be saved and links to the Stock Balance report

`automation` · trigger `client` · applies to Quick Stock Balance · confidence high

On every refresh the save action is disabled, so the lookup form is never stored by the user. When an item is set, a button opens the `Stock Balance` report filtered by `item_code` and `warehouse`; it is also added after each change of item or barcode.

**Evidence** [quick_stock_balance.js L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L13-L27) `<module>`; [quick_stock_balance.js L47–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.js#L47-L57) `<module>`

---

<a id="e-stk-rest-008"></a>

### E-STK-REST-008 · Stock Summary page filters and sorting

`report` · trigger `client` · applies to Stock Summary page · confidence high

The Stock Summary page offers the filters `warehouse`, `item_code` and `item_group`, each pre-filled from the route options. It sorts by `projected_qty` ascending by default and lets the user sort by projected, reserved, reserved for production, for subcontract, for production plan, reserved stock, ordered, requested (`indented_qty`), planned or actual quantity. A change made in a filter field or in the sort selector restarts from row 0 and reloads. A filter set by clicking an item or warehouse name in the list reloads from the current row offset instead ([E-STK-REST-009](/kb/rules/e-stk-rest-1/#e-stk-rest-009)). Rows are loaded 20 at a time through `get_data` of the item dashboard.

**Evidence** [stock_balance.js L1–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L1-L43) `<module>`; [stock_balance.js L45–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L45-L90) `<module>`; [stock_balance.js L92–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L92-L104) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-stk-rest-009"></a>

### E-STK-REST-009 · Clicking an item or warehouse on the dashboard pages

`integration` · trigger `client` · applies to Stock Summary page, Warehouse Capacity Summary page · confidence high

Clicking an item or warehouse name sets the matching page filter and reloads; clicking the value the filter already holds opens that record instead.

**Edge cases**

- The click sets the filter without firing its change handler and does not reset the row offset. After More has been used, the reload therefore asks from the later offset and appends those rows to the list already shown, instead of starting over.

**Evidence** [stock_balance.js L92–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L92-L108) `<module>`; [warehouse_capacity_summary.js L104–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.js#L104-L119) `<module>`; [item_dashboard.js L113–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L113-L117) `<module>`; [data.js L271–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/controls/data.js#L271-L277) `ControlData.set_input`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-010"></a>

### E-STK-REST-010 · Dashboard paging and empty result

`report` · trigger `client` · applies to Stock Summary page, Warehouse Capacity Summary page · confidence high

The dashboard asks the server with the filters (`item_code`, `warehouse`, `parent_warehouse`, `item_group`, `company`), the row offset `start`, `sort_by` and `sort_order`; the sort defaults to `projected_qty` ascending. A response holding one row more than `page_length` shows a More button, which advances `start` by `page_length`, and the extra row is dropped before drawing. A first page replaces the list and later pages are appended. With no rows a no-stock message is shown.

**Evidence** [item_dashboard.js L8–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L8-L17) `<module>`; [item_dashboard.js L79–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L79-L112) `<module>`; [item_dashboard.js L113–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L113-L147) `<module>`; [item_dashboard.html L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.html#L1-L7) `<module>`

---

<a id="e-stk-rest-011"></a>

### E-STK-REST-011 · Derived quantities shown on each stock summary row

`calculation` · trigger `client` · applies to Stock Summary page · confidence high

For each row the browser computes `actual_or_pending` as projected plus reserved plus reserved for production plus reserved for subcontract quantity, and `pending_qty` as that sum minus `actual_qty` when it is larger, else 0. `total_reserved` is the sum of the three reserved quantities. The bar scale is the largest of `actual_or_pending`, `actual_qty` and `total_reserved` over the rows of the current server response, computed before the extra look-ahead row is removed. The actual and waiting bar widths are whole percentages of that scale, and the waiting part is drawn only when it is above 0. Reserved stock is shown separately; a total reserved bar of zero width is drawn at 5 percent.

**Edge cases**

- The scale is not carried over between pages (`max_count` of the dashboard stays at 0), so bars of rows loaded by More are not comparable with earlier rows.
- A total reserved share that truncates to 0 percent is also drawn at 5 percent.
- Reserved quantity for production plan is not part of the reserved total or the waiting quantity.

**Formula**

pending = max(projected + reserved + reserved for production + reserved for subcontract - actual_qty, 0)

**Evidence** [item_dashboard.js L149–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L149-L180) `<module>`; [item_dashboard_list.html L15–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard_list.html#L15-L44) `<module>`; [item_dashboard.js L113–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L113-L135) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-012"></a>

### E-STK-REST-012 · Move and Add buttons on stock summary rows

`permission` · trigger `client` · applies to Stock Summary page · confidence high

Row action buttons appear only when the user can write `Stock Entry`. Move appears only for a row with non-zero `actual_qty`; Add always appears. When the row item has `disable_quick_entry`, the button opens a Stock Entry at once, `Material Transfer` from the row warehouse for Move or `Material Receipt` into it for Add, without a dialog. Otherwise Move opens a dialog with the row warehouse as source, and Add opens it with that warehouse as fixed target and the row valuation rate preset.

**Edge cases**

- The direct Stock Entry for a batch or serial item passes no quantity and no rate.
- Move is offered for a negative `actual_qty` too, since any non-zero value shows it.

**Evidence** [item_dashboard.js L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L19-L26) `<module>`; [item_dashboard.js L45–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L45-L77) `<module>`; [item_dashboard.js L169–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L169-L180) `<module>`; [item_dashboard_list.html L45–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard_list.html#L45-L62) `<module>`; [item_dashboard.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L137-L138) `get_data`

---

<a id="e-stk-rest-013"></a>

### E-STK-REST-013 · Quick stock move dialog checks

`validation` · trigger `client` · applies to Stock Summary page · confidence high

The dialog shows item and source read-only (source hidden when adding), requires a target limited to non-group warehouses and a quantity, shows the available quantity, and shows the rate only when adding. Creation is refused in the browser when the quantity is not above zero, when a source is given and the quantity exceeds the available quantity, or when source and target are the same. When accepted, a Stock Entry is requested with item, source, target, quantity and rate.

**Refused when**

- The quantity is zero or negative.
- The quantity exceeds what the source warehouse holds.
- Source and target warehouse are the same.

**Edge cases**

- The quantity limit applies only to moves, not to additions.
- On a row with a negative available quantity every positive move quantity is refused.
- The target picker is limited to non-group warehouses but not to the company of the source.

**Evidence** [item_dashboard.js L201–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L201-L268) `<module>`; [item_dashboard.js L270–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L270-L294) `<module>`

---

<a id="e-stk-rest-014"></a>

### E-STK-REST-014 · Unsaved stock entry is opened from the dashboard

`integration` · trigger `client` · applies to Stock Summary page · confidence high

The browser calls `make_stock_entry` of the item dashboard with the gathered values while the screen is frozen, loads the returned document into the form and opens it. Nothing is saved until the user saves it. The dialog sends item, source, target, quantity and rate and no entry type; the direct route for batch or serial items sends the entry type, item and warehouses.

**Edge cases**

- The dialog is handed a callback that would reload the dashboard, but never calls it, so the list is not refreshed by creating an entry.

**Evidence** [item_dashboard.js L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L296-L306) `<module>`; [item_dashboard.js L56–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L56-L77) `<module>`; [item_dashboard.js L270–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L270-L294) `<module>`; [item_dashboard.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L137-L138) `get_data`

---

<a id="e-stk-rest-015"></a>

### E-STK-REST-015 · Edit Capacity opens the putaway rule

`integration` · trigger `client` · applies to Warehouse Capacity Summary page · confidence high

On a capacity row, the Edit Capacity button, shown only to users who can write `Putaway Rule`, finds the `Putaway Rule` of the row item, warehouse and company and opens it.

**Evidence** [item_dashboard.js L27–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L27-L43) `<module>`; [item_dashboard.js L182–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L182-L198) `<module>`; [warehouse_capacity_summary.html L29–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.html#L29-L40) `<module>`

---

<a id="e-stk-rest-016"></a>

### E-STK-REST-016 · Warehouse Capacity Summary filters, sorting and columns

`report` · trigger `client` · applies to Warehouse Capacity Summary page · confidence high

The capacity page filters by `company` (mandatory in the form, defaulting to the default company), `warehouse`, `item_code` and `parent_warehouse` (only group warehouses). It sorts by `stock_capacity` descending by default, or by `percent_occupied` or `actual_qty`, shows 10 rows per page and has a Refresh action. A change made in a filter field or in the sort selector restarts from row 0; Refresh and name clicks do not. Columns are warehouse, item, stock capacity, balance quantity, a bar and the percentage occupied.

**Edge cases**

- Refresh and name clicks reload without resetting the row offset, so after More they append further rows to the list rather than redrawing it from the top.
- The mandatory mark on `company` is not enforced by the reload: with an empty company the filter is simply sent empty.

**Evidence** [warehouse_capacity_summary.js L1–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.js#L1-L62) `<module>`; [warehouse_capacity_summary.js L63–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.js#L63-L101) `<module>`; [warehouse_capacity_summary_header.html L1–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary_header.html#L1-L19) `<module>`; [warehouse_capacity_summary.html L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.html#L1-L28) `<module>`; [item_dashboard.js L85–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L85-L117) `<module>`

---

<a id="e-stk-rest-017"></a>

### E-STK-REST-017 · Highlight of nearly full warehouses

`report` · trigger `client` · applies to Warehouse Capacity Summary page · confidence high

A capacity row whose `percent_occupied` is 80 or more is drawn with an orange bar, otherwise a blue one.

**Evidence** [item_dashboard.js L182–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L182-L187) `<module>`; [warehouse_capacity_summary.html L16–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.html#L16-L24) `<module>`

---

<a id="e-stk-rest-018"></a>

### E-STK-REST-018 · Stock value chart sources and their company filter

`report` · trigger `client` · applies to Dashboard Chart · confidence high

Two chart sources are registered. `Stock Value by Item Group` takes a mandatory `company` filter and `Warehouse wise Stock Value` an optional one; both default to the user company and call the matching server `get` method.

**Evidence** [stock_value_by_item_group.js L3–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.js#L3-L15) `<module>`; [warehouse_wise_stock_value.js L3–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.js#L3-L14) `<module>`

---

<a id="e-stk-rest-019"></a>

### E-STK-REST-019 · Roles that may open the stock pages

`permission` · trigger `client` · applies to Stock Summary page, Valuation Rate Breakdown page, Warehouse Capacity Summary page · confidence high

The stock balance page (titled Stock Summary) is limited to the role `Stock User`. The Valuation Rate Breakdown page is open to `Stock User` and `Accounts Manager`. The Warehouse Capacity Summary page is open to `Stock User` and `Stock Manager`.

**Evidence** [stock_balance.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.json#L1-L22) `<module>`; [valuation_rate_breakdown.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.json#L1-L27) `<module>`; [warehouse_capacity_summary.json L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.json#L1-L26) `<module>`; [stock_balance.js L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L1-L7) `<module>`

---

<a id="e-stk-rest-020"></a>

### E-STK-REST-020 · Quantity fields considered by the stock summary

`data-model` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page · confidence high

The item dashboard treats these bin quantities as its quantity fields: `projected_qty`, `reserved_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan`, `reserved_stock`, `ordered_qty`, `indented_qty`, `planned_qty` and `actual_qty`.

**Evidence** [item_dashboard.py L10–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L10-L21) `<module>`

---

<a id="e-stk-rest-021"></a>

### E-STK-REST-021 · Fixed limits of the valuation breakdown

`data-model` · trigger `api:erpnext.stock.page.valuation_rate_breakdown.valuation_rate_breakdown.get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The breakdown shows ledger entries in pages of `PAGE_SIZE` 50. Return details apply to the voucher types Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice and Subcontracting Receipt, and lot lists are used only for the methods FIFO and LIFO.

**Evidence** [valuation_rate_breakdown.py L19–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L19-L27) `<module>`

---

<a id="e-stk-rest-022"></a>

### E-STK-REST-022 · Limits of the backdated-entry and ledger consistency checks

`data-model` · trigger `called-by:set_backdated_details, set_ledger_problems` · applies to Valuation Rate Breakdown page · confidence high

Replaying history to find rates as entered is considered too long when more than `REPLAY_LIMIT` 2000 rows exist. Replay supports `Moving Average`, FIFO and LIFO. The ledger checks treat FIFO and LIFO as queue methods and walk older rows in batches of `WALK_SIZE` 500.

**Evidence** [backdated.py L9–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L9-L11) `<module>`; [ledger_checks.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L9-L10) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-023"></a>

### E-STK-REST-023 · Limits of the serial and batch explanation

`data-model` · trigger `called-by:serial and batch breakdown functions` · applies to Valuation Rate Breakdown page · confidence high

A group of serial numbers lists at most `SERIALS_SHOWN` 10, at most `MISMATCHES_SHOWN` 5 causes of a value gap are listed, `TRACED_SERIALS` 200 bounds the serial numbers traced for left-over value, and a difference below `ROUNDING_GAP` 1 (in company currency) is ignored as rounding. Legacy serial data is filtered in the database only when at most `SQL_FILTERED_SERIALS` 50 serial numbers are wanted. Source document return flags are looked up for Purchase Receipt, Purchase Invoice, Delivery Note and Sales Invoice.

**Evidence** [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [legacy.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L8-L8) `<module>`

---

<a id="e-stk-rest-024"></a>

### E-STK-REST-024 · Opening the breakdown page from a link

`integration` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

When the page is shown with route options that name both `item_code` and `warehouse`, the options are consumed once and the page loads that item and warehouse, up to the optional `entry`, with the optional `batch_no` and `serial_no`. Without both, nothing changes.

**Evidence** [valuation_rate_breakdown.js L11–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L11-L21) `<module>`; [valuation_rate_breakdown.js L114–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L114-L128) `<module>`

---

<a id="e-stk-rest-025"></a>

### E-STK-REST-025 · Breakdown filters

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The page offers an item picker limited to stock items, a warehouse picker limited to non-group warehouses, a batch picker limited to batches of the item and a serial number picker limited to serial numbers of the item. The batch picker is shown only when the item is valued by batch and the serial picker only when valued by serial number. Changing the item clears both part pickers. With item and warehouse chosen the page loads, otherwise it shows a prompt to choose them.

**Edge cases**

- A manual change of any filter reloads without the `upto` entry, so the page leaves the position it was opened at.
- Changes made by the page itself while it fills the pickers are ignored.

**Evidence** [valuation_rate_breakdown.js L42–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L42-L82) `<module>`; [valuation_rate_breakdown.js L84–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L84-L113) `<module>`; [valuation_rate_breakdown.js L338–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L338-L348) `<module>`; [valuation_rate_breakdown.js L114–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L114-L128) `<module>`

---

<a id="e-stk-rest-026"></a>

### E-STK-REST-026 · Two-stage loading of the breakdown

`automation` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

A load calls `get_valuation_steps` with item, warehouse and optional `upto`, `batch_no` and `serial_no`; an answer for an outdated selection is discarded. For an item valued by batch or serial number, viewed as a whole and with entries, `get_stock_breakdown` is then called up to the last entry to fill in what the stock is made of. A failure of the first call shows a retry state; a failure of the second only shows a note in that section.

**Evidence** [valuation_rate_breakdown.js L130–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L130-L168) `<module>`; [valuation_rate_breakdown.js L327–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L327-L336) `<module>`; [valuation_rate_breakdown.js L1456–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1456-L1464) `<module>`; [valuation_rate_breakdown.js L1590–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1590-L1592) `<module>`

---

<a id="e-stk-rest-027"></a>

### E-STK-REST-027 · Showing older entries

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

When the server reports earlier entries (`has_earlier`), a button loads them by calling `get_valuation_steps` with `before` set to the oldest shown entry and the current batch or serial focus. The older entries are put in front, the opening balance is replaced, and the scroll position stays on the previously oldest entry. A failure shows a short alert.

**Evidence** [valuation_rate_breakdown.js L289–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L289-L309) `<module>`; [valuation_rate_breakdown.js L322–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L322-L325) `<module>`; [valuation_rate_breakdown.js L701–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L701-L710) `<module>`; [valuation_rate_breakdown.js L1721–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1721-L1733) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-028"></a>

### E-STK-REST-028 · Notices collected for a breakdown

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Up to three notices are collected: entries whose ledger figures do not add up (raised only when some entry carries `repost_from`), a gap between the stock value and its serial numbers or batches, and backdated or recalculated entries. A button shows their number, red when a repost target exists, amber for a value gap and blue otherwise, and opens them in a dialog. Without notices no button is shown.

**Evidence** [valuation_rate_breakdown.js L170–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L170-L194) `<module>`; [valuation_rate_breakdown.js L196–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L196-L221) `<module>`

---

<a id="e-stk-rest-029"></a>

### E-STK-REST-029 · Reposting from the breakdown

`integration` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The repost target is the first entry carrying `repost_from`. Reposting is offered only when the user can create `Repost Item Valuation` and the repost status is not `pending`; otherwise the entry says that one is already queued or that a Stock Manager should be asked. When the start differs from the entry shown, the earlier start is named. After a confirmation that later stock and accounting values may change, `repost_from_entry` is called with the start entry, a link to the queued repost is shown and the page reloads. A failure changes nothing.

**Evidence** [valuation_rate_breakdown.js L196–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L196-L232) `<module>`; [valuation_rate_breakdown.js L233–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L233-L263) `<module>`; [valuation_rate_breakdown.js L264–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L264-L288) `<module>`; [valuation_rate_breakdown.js L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L737-L738) `<module>`

---

<a id="e-stk-rest-030"></a>

### E-STK-REST-030 · Alerts for a queued or failed recalculation

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

When the repost status is `pending`, an amber alert says rates may still change. When it is `failed`, a red alert says rates may be out of date and links to the list of `Repost Item Valuation` records with status `Failed`. Other statuses show nothing. With no entries the page shows only an empty state naming item and warehouse.

**Evidence** [valuation_rate_breakdown.js L365–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L365-L413) `<module>`

---

<a id="e-stk-rest-031"></a>

### E-STK-REST-031 · Headline sentence of the breakdown

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Without a batch or serial focus (with one, see [E-STK-REST-032](/kb/rules/e-stk-rest-1/#e-stk-rest-032)), the summary states, for the date of the last entry, what the warehouse holds. For an item valued by batch or serial with positive quantity it gives quantity and value and explains how the value is made up, with no single per-unit rate. When quantity is zero or below it gives quantity and value only. Otherwise it gives quantity, value and value per unit.

**Evidence** [valuation_rate_breakdown.js L441–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L441-L482) `<module>`; [valuation_rate_breakdown.js L445–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L445-L445) `<module>`

---

<a id="e-stk-rest-032"></a>

### E-STK-REST-032 · Headline sentence for one batch or serial number

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

With a batch focus the sentence gives the batch quantity, value and rate, or says it has no stock when the quantity is zero or less. With a serial focus it gives the value the serial number holds while present; once gone it says so, and adds the value left behind unless that is below half a cent in absolute size.

**Evidence** [valuation_rate_breakdown.js L484–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L484-L511) `<module>`; [valuation_rate_breakdown.js L1775–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1775-L1777) `<module>`

---

<a id="e-stk-rest-033"></a>

### E-STK-REST-033 · Summary figures and method badge

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Three figures from the last entry are shown: units, stock value and value per unit (called average per unit for a whole batch or serial item view); they are labelled for the batch under a batch focus and hidden entirely under a serial focus. A badge names the method: batch by batch for own or mixed batch valuation, shared value for shared batches, per serial number for serial valuation, else the item `valuation_method`. A missing batch valuation kind counts as own.

**Evidence** [valuation_rate_breakdown.js L513–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L513-L550) `<module>`; [valuation_rate_breakdown.js L1590–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1590-L1592) `<module>`

---

<a id="e-stk-rest-034"></a>

### E-STK-REST-034 · Method explanations offered to the user

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

A collapsible guide explains the method. Moving Average: receipts are blended into one rate and issues leave at it, a purchase return leaving at the rate of its receipt. FIFO and LIFO: each receipt is a lot with its own rate, issues take the oldest or newest lot first, and the unit value is that of the lots left. Standard Cost: stock stays at standard cost and purchase differences go to the Purchase Price Variance account. Batch and serial guides say which values are kept per batch or serial number and which are shared. Without a guide for the method nothing is shown.

**Evidence** [valuation_rate_breakdown.js L552–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L552-L590) `<module>`; [valuation_rate_breakdown.js L591–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L591-L661) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-035"></a>

### E-STK-REST-035 · Timeline order and opening balance

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Entries are listed newest first, followed by a start step. The start step shows the opening quantity and value, or that there was no stock when the opening quantity is zero. Its hint says the explanation starts from the last time stock was zero or counted, or covers the whole history of the focused batch or serial, or, when earlier entries exist, that older ones are not shown.

**Evidence** [valuation_rate_breakdown.js L663–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L663-L699) `<module>`

---

<a id="e-stk-rest-036"></a>

### E-STK-REST-036 · Layout of one ledger entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Each entry shows date and time to the minute, the voucher type (returns relabelled as purchase, subcontracting or sales returns by voucher type), the voucher link, badges and a quantity badge, then a headline, the resulting balance, up to three warning notes and a collapsible calculation. The one entry that is the repost target also shows the repost block above its calculation ([E-STK-REST-029](/kb/rules/e-stk-rest-1/#e-stk-rest-029)). The entry the page was opened from is highlighted and opened; an entry with ledger problems is outlined. The quantity badge reads Stock count or Value change for those kinds and otherwise the signed quantity. The opened entry carries a line saying it was opened from the Stock Ledger. The calculation holds the late-entry line, the parts, the before and after figures, the lots for queue methods, the closing statement and the rate and change explanations. A dot icon marks inward, outward, stock count, value change or return.

**Evidence** [valuation_rate_breakdown.js L712–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L712-L752) `<module>`; [valuation_rate_breakdown.js L865–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L865-L893) `<module>`; [valuation_rate_breakdown.js L910–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L910-L930) `<module>`; [valuation_rate_breakdown.js L754–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L754-L769) `<module>`; [valuation_rate_breakdown.js L860–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L860-L863) `<module>`; [valuation_rate_breakdown.js L738–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L738-L738) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rest-037"></a>

### E-STK-REST-037 · Badges and warning notes of an entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

An entry is badged Backdated when `later_dated_count` is non-zero, Needs repost when it has ledger problems, and, when it has `changed_by` records, Waiting while `awaiting_recalculation` or else Recalculated. The notes, limited to the first three that apply in this order, are: first ledger problem, waiting for recalculation, rate changed since entry, the moving average return explanation title, and each batch or serial rate mismatch.

**Evidence** [valuation_rate_breakdown.js L782–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L782-L796) `<module>`; [valuation_rate_breakdown.js L895–908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L895-L908) `<module>`

---

<a id="e-stk-rest-038"></a>

### E-STK-REST-038 · Wording of ledger problems

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The five problem kinds are shown with their figures: quantity not adding up (expected against ledger), value not adding up, value per unit times units not matching, lots not adding up to the entry quantity and value, and an outgoing rate different from the average.

**Evidence** [valuation_rate_breakdown.js L798–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L798-L829) `<module>`

---

<a id="e-stk-rest-039"></a>

### E-STK-REST-039 · Detecting that a rate changed after entry

`calculation` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

An entry counts as changed when the value per unit when entered (`rate_after_when_entered`) is known and either an outward entry rate differs from `rate_when_entered` or `rate_after` differs from the entered value, differences below 0.005 being ignored. This test decides whether the amber warning line is shown. The title of the change note, which every entry with `changed_by` records that is not awaiting recalculation gets whether or not the rate changed, says the figures were recalculated when the old value is unknown, else gives the outgoing rate then and now, else the resulting rate then and now, else says that the rate did not change.

**Evidence** [valuation_rate_breakdown.js L837–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L837-L841) `<module>`; [valuation_rate_breakdown.js L1675–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1675-L1692) `<module>`; [valuation_rate_breakdown.js L1775–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1775-L1777) `<module>`; [valuation_rate_breakdown.js L783–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L783-L791) `<module>`; [valuation_rate_breakdown.js L1646–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1646-L1652) `<module>`

---

<a id="e-stk-rest-040"></a>

### E-STK-REST-040 · Mismatch warnings for batches and serial numbers

`calculation` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

A batch part is flagged when the batch keeps its own rate, the quantity goes out, the quantity before is positive and the outgoing rate differs from value before divided by quantity before. A serial part is flagged when its source rate is known, the quantity goes out and the source rate differs from the outgoing rate. Differences below 0.005 count as equal, and a per unit figure with zero quantity is 0.

**Formula**

batch per unit = value_before / qty_before

**Evidence** [valuation_rate_breakdown.js L843–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L843-L858) `<module>`; [valuation_rate_breakdown.js L1389–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1389-L1400) `<module>`; [valuation_rate_breakdown.js L1586–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1586-L1588) `<module>`; [valuation_rate_breakdown.js L1775–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1775-L1777) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-041"></a>

### E-STK-REST-041 · Sentences for counts, revaluations and receipts

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The headline of a stock count states the quantity and rate set, adding for queue methods that earlier lots are replaced by one. The headline of a revaluation states the value change without units. For an item not valued by batch or serial number, a receipt states quantity and rate, or the quantity received back against the reversed document at a rate. For a return this is followed by the rate it went out at, or by saying it is the same rate, and by nothing when the original rate is unknown. For any other receipt it is followed by one reason, tried in this order: standard cost, covering negative stock, no stock before so the value per unit is the receipt rate, a new lot under queue methods, or blending with the quantity held. A zero rate receipt is also said to add no value. A receipt of a batch or serial item gets none of these sentences ([E-STK-REST-042](/kb/rules/e-stk-rest-1/#e-stk-rest-042)).

**Evidence** [valuation_rate_breakdown.js L942–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L942-L966) `<module>`; [valuation_rate_breakdown.js L992–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L992-L1010) `<module>`; [valuation_rate_breakdown.js L1006–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1006-L1010) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rest-042"></a>

### E-STK-REST-042 · Sentences for receipts of batch and serial items

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

For items valued by batch or serial number, the receipt headline states the quantity, or for a return the quantity received back against the reversed document. With no parts it adds the total value change. For a serial item with one part it adds the rate, and with several parts the total value. For a batch item with one part it adds the batch and rate, and with several parts both the number of batches and the total value. No reason sentence, return rate sentence or zero rate remark is added.

**Evidence** [valuation_rate_breakdown.js L968–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L968-L990) `<module>`; [valuation_rate_breakdown.js L956–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L956-L958) `<module>`

---

<a id="e-stk-rest-043"></a>

### E-STK-REST-043 · Sentences for issues and returns

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The headline of an issue opens by naming it a return against its source document, a delivery (for `Delivery Note` or `Sales Invoice`) or an issue. For items not valued by batch or serial number: queue methods list the lots used; Standard Cost names the standard cost; a return that goes out at its original rate, where that rate differs from the previous value per unit (`rate_before`), says it is the rate it came in at; otherwise the current value per unit is named. Batch and serial items continue as in [E-STK-REST-044](/kb/rules/e-stk-rest-1/#e-stk-rest-044).

**Evidence** [valuation_rate_breakdown.js L1012–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1012-L1022) `<module>`; [valuation_rate_breakdown.js L1062–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1062-L1069) `<module>`; [valuation_rate_breakdown.js L1266–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1266-L1273) `<module>`; [valuation_rate_breakdown.js L1015–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1015-L1015) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-stk-rest-044"></a>

### E-STK-REST-044 · Sentences for issues of batch and serial items

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

For valued-by-part items the total is the absolute value change, and with no parts only quantity and total are given. Serial parts with a rate mismatch give only the total; one serial part gives its rate as the value it came in at, and several say each went out at the value it came in at, with the total. One batch part is described at the batch own value per unit or at the value shared with other batches; several parts give the number of batches and the total.

**Evidence** [valuation_rate_breakdown.js L1024–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1024-L1060) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-045"></a>

### E-STK-REST-045 · Explaining which lots an issue used

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

For queue methods the used lots are listed as quantity at rate. With none, the entry says there was no stock to take from and names the rate. The stated reason is that a return takes the lot that came in at the same rate when every used rate equals the original rate, else that the newest lot goes out first under LIFO or the oldest under FIFO.

**Evidence** [valuation_rate_breakdown.js L1071–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1071-L1091) `<module>`

---

<a id="e-stk-rest-046"></a>

### E-STK-REST-046 · Before, change and after table of an entry

`calculation` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

In every view except the combined view of a batch or serial item with no focus (`is_pooled_view`), three rows give quantity, rate and value before, of the change and after. The change quantity is quantity after minus before, the change value is value after minus before and the change rate is the entry rate. A rate is shown only for non-zero quantity (for the change row also a non-zero rate). In that combined view the same three rows show quantity and value without rates, titled for all batches or serial numbers together.

**Evidence** [valuation_rate_breakdown.js L1102–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1102-L1137) `<module>`; [valuation_rate_breakdown.js L1402–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1402-L1438) `<module>`; [valuation_rate_breakdown.js L1590–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1590-L1592) `<module>`

---

<a id="e-stk-rest-047"></a>

### E-STK-REST-047 · Lot chips before and after an entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Lots before are drawn with the used quantity allocated by rate: fully used lots are struck out and partly used ones show how much was used. Lots after mark those matching added quantities by rate, allocated from the newest end. At most 8 chips are shown, then a count of the rest. The section is absent when there are no lots on either side.

**Edge cases**

- The lot section is drawn only for items on a queue method (FIFO or LIFO) that are not valued by batch or serial number; the chips kept under the limit are the first ones in lot order.

**Evidence** [valuation_rate_breakdown.js L1139–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1139-L1165) `<module>`; [valuation_rate_breakdown.js L1167–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1167-L1189) `<module>`; [valuation_rate_breakdown.js L742–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L742-L752) `<module>`; [valuation_rate_breakdown.js L1735–1737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1735-L1737) `<module>`

---

<a id="e-stk-rest-048"></a>

### E-STK-REST-048 · Closing statement of an entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

When quantity after is negative the statement says stock is below zero and names the rate. When it is zero with value left, it names the value left behind; with no value, that no stock is left. Otherwise it shows value divided by quantity equals value per unit (average in the view of a batch or serial item with no focus), saying it did not change or what it was before when there was positive stock before. The short balance line of an entry repeats this closing statement when quantity after is 0 or less. Otherwise it gives quantity and value only for a batch or serial item with no focus, and in other views adds the value per unit, with the previous one when there was positive stock before and it changed.

**Evidence** [valuation_rate_breakdown.js L771–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L771-L780) `<module>`; [valuation_rate_breakdown.js L1200–1226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1200-L1226) `<module>`; [valuation_rate_breakdown.js L1590–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1590-L1592) `<module>`

---

<a id="e-stk-rest-049"></a>

### E-STK-REST-049 · Explaining a moving average return rate

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Only for Moving Average outward returns with a known original rate: when the return left at the original rate and that differs from the average, the note says it went out at the rate of the reversed document, that this changes the average of the rest, and that a later recalculation would value it at the average. When it left at the average although the original differs, the note says a recalculation happened after the return.

**Evidence** [valuation_rate_breakdown.js L1228–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1228-L1264) `<module>`; [valuation_rate_breakdown.js L1266–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1266-L1273) `<module>`

---

<a id="e-stk-rest-050"></a>

### E-STK-REST-050 · Batch and serial parts inside an entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Up to 8 parts are shown, then a count of the rest; under a batch focus none are shown, and under a serial focus only the origin of outgoing serials. A batch part with its own rate shows before, change and after with per unit values and a warning on a rate mismatch; a shared batch shows only the change. A serial part shows quantity, rate and value, and, when its quantity is not above 0 and a source document is known (`source_voucher_no`), the document it came in through.

**Evidence** [valuation_rate_breakdown.js L1275–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1275-L1308) `<module>`; [valuation_rate_breakdown.js L1309–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1309-L1344) `<module>`; [valuation_rate_breakdown.js L1346–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1346-L1356) `<module>`

---

<a id="e-stk-rest-051"></a>

### E-STK-REST-051 · Naming the origin of a serial number

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The origin names voucher type, number, date and rate, worded as came in through, or as came back through when the source document was a return. A return source from a delivery or sales invoice is called a sales return and from a purchase receipt or invoice a purchase return. With a mismatch the sentence also gives the rate it went out at. A list of serial numbers is joined, with a count of further ones when not all are listed.

**Evidence** [valuation_rate_breakdown.js L1358–1387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1358-L1387) `<module>`

---

<a id="e-stk-rest-052"></a>

### E-STK-REST-052 · What the stock is made of

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

For a batch or serial item viewed without focus, a collapsible section lists the stock parts with quantity, rate and value: first 5 visible, the rest behind a toggle, at most 100 listed with a count of the remainder. A total row sums quantity and value over all parts, listed or not. Parts are labelled as a batch, a group of batches sharing one value, or serial numbers with their count. Below, when quantity is positive, the average per unit is shown with a note that reports show it but deliveries use the value of the batch or serial taken.

**Evidence** [valuation_rate_breakdown.js L23–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L23-L24) `<module>`; [valuation_rate_breakdown.js L1440–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1440-L1497) `<module>`; [valuation_rate_breakdown.js L1499–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1499-L1533) `<module>`; [valuation_rate_breakdown.js L1590–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1590-L1592) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-rest-053"></a>

### E-STK-REST-053 · Gap between stock value and its parts

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

When the server reports a `stock_gap`, an amber notice states how much more or less the stock value is than its serial numbers or batches add up to. For serials it lists the causing vouchers with serials, actual and expected rates, a count of further causes, and the part of the gap not explained when that is at least 0.005 in absolute size. For batches it says that recorded batch values differ from the ledger.

**Formula**

untraced = gap - explained

**Evidence** [valuation_rate_breakdown.js L1535–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1535-L1580) `<module>`; [valuation_rate_breakdown.js L1775–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1775-L1777) `<module>`

---

<a id="e-stk-rest-054"></a>

### E-STK-REST-054 · Backdated and recalculated notices

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The backdated notice counts entries posted with later entries already present, entries changed by earlier-dated entries and those still awaiting recalculation. Without any it is not shown. On an entry entered after later-dated ones, a line says when it was entered and how many later-dated entries are waiting, failed to recalculate or were recalculated, according to the repost status.

**Edge cases**

- When later-dated entries exist but none was changed, the backdated notice still reports a count of 0 recalculated entries.

**Evidence** [valuation_rate_breakdown.js L1604–1630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1604-L1630) `<module>`; [valuation_rate_breakdown.js L1632–1644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1632-L1644) `<module>`

---

<a id="e-stk-rest-055"></a>

### E-STK-REST-055 · Listing what changed an entry

`report` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

The note on a changed entry says when it was entered and lists at most 5 changing documents with type, number, posting date and whether they were entered or cancelled and when, followed by a count of the others. While recalculation is pending it instead says the figures are not final and will take those documents into account.

**Evidence** [valuation_rate_breakdown.js L1646–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1646-L1673) `<module>`; [valuation_rate_breakdown.js L1694–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1694-L1714) `<module>`

---

<a id="e-stk-rest-056"></a>

### E-STK-REST-056 · Number and money display on the breakdown page

`calculation` · trigger `client` · applies to Valuation Rate Breakdown page · confidence high

Quantities are rounded to 3 decimals and shown without trailing zeros, followed by the stock unit. Money is formatted in the currency sent by the server. Signed values show a plus or minus sign, a signed quantity that rounds to zero shows a dash, and money within 0.005 of zero shows unsigned zero. Two figures are treated as equal when they differ by less than 0.005.

**Evidence** [valuation_rate_breakdown.js L1739–1769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1739-L1769) `<module>`; [valuation_rate_breakdown.js L1775–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.js#L1775-L1777) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-057"></a>

### E-STK-REST-057 · Dashboard stock entry is built unsaved from one item row

`integration` · trigger `api:erpnext.stock.dashboard.item_dashboard.make_stock_entry` · applies to Stock Entry · confidence high

The whitelisted `make_stock_entry` builds a new `Stock Entry` and returns it without inserting it. The company is taken from the source warehouse, else the target warehouse, and left as the default when neither is given. It is called from the Move and Add dialog and buttons of the item dashboard.

**Refused when**

- The user may not create the drafted stock entry.

**Evidence** [item_dashboard.py L25–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L25-L66) `make_stock_entry`

---

<a id="e-stk-rest-058"></a>

### E-STK-REST-058 · Entry type and purpose of a dashboard stock entry

`defaulting` · trigger `api:erpnext.stock.dashboard.item_dashboard.make_stock_entry` · applies to Stock Entry · confidence high

The entry type is the supplied `stock_entry_type`; otherwise `Material Transfer` when a source warehouse is given and `Material Receipt` when not. `purpose` is read from that `Stock Entry Type`, and source and target are written to `from_warehouse` and `to_warehouse`.

**Evidence** [item_dashboard.py L25–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L25-L66) `make_stock_entry`

---

<a id="e-stk-rest-059"></a>

### E-STK-REST-059 · Single row of a dashboard stock entry

`defaulting` · trigger `api:erpnext.stock.dashboard.item_dashboard.make_stock_entry` · applies to Stock Entry · confidence high

Exactly one item row is added to the draft with the item, the source and target warehouses, `qty` and `transfer_qty` both equal to the given quantity, `basic_rate` equal to the given rate, `uom` and `stock_uom` both the item stock unit, and `conversion_factor` 1. A missing quantity or rate becomes 0. `make_stock_entry` itself does not check that the quantity is positive, that stock is available or that source and target differ, and it fills no batch or serial number.

**Settings**

- Stock Settings validate_material_transfer_warehouses: makes the Stock Entry refuse a Material Transfer row whose source and target are the same, unless an inventory dimension differs.

**Edge cases**

- A zero or negative quantity is copied onto the draft row unchanged.
- The dashboard dialog makes the quantity, availability and source-equals-target checks early ([E-STK-REST-013](/kb/rules/e-stk-rest-1/#e-stk-rest-013)). The `Stock Entry` document applies its own validations later. An identical source and target is refused for every `purpose` except `Material Transfer` and `Material Transfer for Manufacture`; for `Material Transfer` it is refused when `validate_material_transfer_warehouses` of `Stock Settings` is on and there is no inventory dimension, or none differs between source and target.

**Evidence** [item_dashboard.py L25–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L25-L66) `make_stock_entry`; [stock_entry.py L1264–1268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1264-L1268) `StockEntry.validate_warehouse`; [stock_entry.py L2207–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2207-L2242) `StockEntry.validate_same_source_target_warehouse_during_material_transfer`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-stk-rest-060"></a>

### E-STK-REST-060 · Permission check on the drafted stock entry

`permission` · trigger `api:erpnext.stock.dashboard.item_dashboard.make_stock_entry` · applies to Stock Entry · confidence high

After the draft is assembled, the user must be permitted to create `Stock Entry` for that very document, so user permissions on company, warehouses and item apply. The refusal is a generic permission error that does not reveal restricted values.

**Refused when**

- The user may not create this stock entry.

**Evidence** [item_dashboard.py L25–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L25-L66) `make_stock_entry`

---

<a id="e-stk-rest-061"></a>

### E-STK-REST-061 · Who may read the item stock summary

`permission` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page, Item · confidence high

The summary returns an empty list, without an error, unless the user can read both `Bin` and `Warehouse`. It feeds the Stock Summary page and the stock levels section of the `Item` form.

**Refused when**

- An unsupported sort field or direction is refused (see the sort rule).

**Evidence** [item_dashboard.py L70–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L70-L148) `get_data`

---

<a id="e-stk-rest-062"></a>

### E-STK-REST-062 · Sort arguments of the stock summary are restricted

`validation` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page, Item · confidence high

`sort_by` must be one of the dashboard quantity fields, which are `projected_qty`, `reserved_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan`, `reserved_stock`, `ordered_qty`, `indented_qty`, `planned_qty` and `actual_qty`. `sort_order` must be exactly `asc` or `desc`. Any other value refuses the request. The server defaults are `actual_qty` and `desc`; this check runs after the read-permission test, so a user without that permission gets an empty list and no refusal.

**Refused when**

- The sort field or direction is not allowed.

**Evidence** [item_dashboard.py L70–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L70-L148) `get_data`; [item_dashboard.py L10–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L10-L21) `<module>`

---

<a id="e-stk-rest-063"></a>

### E-STK-REST-063 · Filters applied to the stock summary

`report` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page, Item · confidence high

Optional filters are the exact item, the warehouse with all its descendants, and an item group including its sub-groups, resolved through the tree bounds `lft` and `rgt` to the items in those groups. When warehouse match conditions apply to the user, the rows are also limited to the warehouses the user can list.

**Edge cases**

- An item group with no items gives an empty item list and therefore no rows.
- An item group name that does not exist makes the tree-bound lookup fail with an error.
- A user with warehouse restrictions and no listable warehouse gets no rows.

**Evidence** [item_dashboard.py L70–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L70-L148) `get_data`

---

<a id="e-stk-rest-064"></a>

### E-STK-REST-064 · Rows returned by the stock summary

`report` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page, Item · confidence high

Rows come from `Bin` through a permission-aware list query: only rows where at least one dashboard quantity field ([E-STK-REST-062](/kb/rules/e-stk-rest-1/#e-stk-rest-062)) is non-zero are kept, ordered by the chosen field and direction with no secondary ordering, starting at offset `start` (default 0), at most 21 rows (one more than the client page of 20, so that further rows can be detected). The fields read are `item_code`, `warehouse`, `projected_qty`, `reserved_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `actual_qty` and `valuation_rate`; other quantity fields count for inclusion and sorting but are not returned.

**Porting notes**

- Rows with equal sort values have no guaranteed order between pages.

**Evidence** [item_dashboard.py L70–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L70-L148) `get_data`; [item_dashboard.py L142–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L142-L148) `get_data`; [stock_balance.js L77–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/stock_balance/stock_balance.js#L77-L82) `<module>`

---

<a id="e-stk-rest-065"></a>

### E-STK-REST-065 · Values added to each stock summary row

`calculation` · trigger `api:erpnext.stock.dashboard.item_dashboard.get_data` · applies to Stock Summary page, Item · confidence high

Each returned row gets the HTML-escaped item code, warehouse, item name and stock unit (name and unit taken from the cached `Item`). The projected, reserved, production reserved, subcontract reserved and actual quantities are rounded to the `float_precision` of `System Settings`; `valuation_rate` is passed through unrounded. `disable_quick_entry` is set when the item has batch or serial numbers. `reserved_stock` is the open stock reservation quantity for that item and warehouse, 0 if none and not rounded: it sums `reserved_qty` minus `delivered_qty`, `transferred_qty` and `consumed_qty` over submitted `Stock Reservation Entry` records whose delivered quantity is below the reserved quantity and whose status is not `Closed` or `Delivered`.

**Settings**

- System Settings float_precision

**Edge cases**

- When `float_precision` is not set it is read as 0 and the five quantities are rounded to whole numbers.

**Evidence** [item_dashboard.py L70–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.py#L70-L148) `get_data`; [stock_reservation_entry.py L1031–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1031-L1064) `get_sre_reserved_qty_for_items_and_warehouses`

---

<a id="e-stk-rest-066"></a>

### E-STK-REST-066 · Warehouse capacity dashboard permission and flow

`permission` · trigger `api:erpnext.stock.dashboard.warehouse_capacity_dashboard.get_data` · applies to Putaway Rule · confidence high

The capacity dashboard requires read permission on `Item` and fails with a permission error without it. It builds the filters, applies the warehouse permission filter, returns an empty list if the user has no warehouse access, and otherwise returns the capacity rows. It is called by the Warehouse Capacity Summary page.

**Refused when**

- The user lacks read permission on Item.

**Evidence** [warehouse_capacity_dashboard.py L9–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/warehouse_capacity_dashboard.py#L9-L32) `get_data`

---

<a id="e-stk-rest-067"></a>

### E-STK-REST-067 · Sorting of capacity rows applies only within the fetched page

`report` · trigger `api:erpnext.stock.dashboard.warehouse_capacity_dashboard.get_data` · applies to Putaway Rule · confidence high

After the page of rows is fetched, it is sorted in memory by the field named in `sort_by` (default `stock_capacity`), descending when `sort_order` is `desc` (the default) and ascending for any other value. The database query is not ordered by that field, so the order holds only inside one page. The sort key is the row value multiplied by -1 or 1, so it orders numeric fields correctly; `sort_by` is not validated.

**Edge cases**

- A `sort_by` that is not a field of the rows fails with an error as soon as there is a row.
- For a text field a descending sort turns every key into an empty string, so the fetched order is kept.

**Porting notes**

- Sort in the query before paging to get a true top-N.

**Evidence** [warehouse_capacity_dashboard.py L9–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/warehouse_capacity_dashboard.py#L9-L32) `get_data`

---

<a id="e-stk-rest-068"></a>

### E-STK-REST-068 · Filters of the capacity dashboard

`report` · trigger `api:erpnext.stock.dashboard.warehouse_capacity_dashboard.get_data` · applies to Putaway Rule · confidence high

Only rules with `disable` 0 are listed. Optional filters are the item, the exact warehouse, the company and a parent warehouse, which adds all warehouses inside its tree bounds, itself included. A warehouse filter and a parent filter both apply.

**Evidence** [warehouse_capacity_dashboard.py L35–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/warehouse_capacity_dashboard.py#L35-L53) `get_filters`

---

<a id="e-stk-rest-069"></a>

### E-STK-REST-069 · Warehouse user permissions on the capacity dashboard

`permission` · trigger `api:erpnext.stock.dashboard.warehouse_capacity_dashboard.get_data` · applies to Putaway Rule · confidence high

When the user has warehouse restrictions, rows are limited to the warehouses the user can list. If listing warehouses raises a permission error, the whole dashboard result is empty.

**Evidence** [warehouse_capacity_dashboard.py L56–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/warehouse_capacity_dashboard.py#L56-L64) `get_warehouse_filter_based_on_permissions`

---

<a id="e-stk-rest-070"></a>

### E-STK-REST-070 · Balance and occupancy of each putaway rule

`calculation` · trigger `api:erpnext.stock.dashboard.warehouse_capacity_dashboard.get_data` · applies to Putaway Rule · confidence high

Up to 11 `Putaway Rule` rows (one more than the client page of 10) are read from offset `start` with the dashboard filters, without a permission check on `Putaway Rule`. For each, `actual_qty` is the `qty_after_transaction` of the latest uncancelled stock ledger entry of the item in that warehouse with a posting time not later than now (latest by `posting_datetime`, then `creation`), or 0 when there is none. `percent_occupied` is that balance divided by `stock_capacity`, times 100, rounded to a whole number. Item, warehouse and company are HTML-escaped; capacity and balance are not rounded.

**Edge cases**

- Occupancy above 100 is not capped.
- A zero stock_capacity would divide by zero; this code does not guard it.

**Open questions**

- The rounding method used for the whole-number percentage is the framework system setting, not fixed by this code.

**Formula**

percent_occupied = balance / stock_capacity * 100, rounded to 0 decimals

**Evidence** [warehouse_capacity_dashboard.py L67–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/warehouse_capacity_dashboard.py#L67-L88) `get_warehouse_capacity_data`; [utils.py L136–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L212) `_get_stock_balance`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [warehouse_capacity_summary.js L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/warehouse_capacity_summary/warehouse_capacity_summary.js#L85-L93) `<module>`

---

<a id="e-stk-rest-071"></a>

### E-STK-REST-071 · Company of the item group stock value chart

`defaulting` · trigger `api:erpnext.stock.dashboard_chart_source.stock_value_by_item_group.stock_value_by_item_group.get` · applies to Dashboard Chart · confidence high

The chart source accepts `filters` as a JSON string or an object. Without a `company` filter it uses the default company of the user session; when there is no default either, the warehouses are not restricted by company. The result has the item groups as `labels` and one dataset named for stock value. The call goes through the framework chart cache wrapper ([E-STK-REST-157](/kb/rules/e-stk-rest-2/#e-stk-rest-157)).

**Evidence** [stock_value_by_item_group.py L13–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.py#L13-L36) `get`; [stock_value_by_item_group.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.py#L39-L47) `get_stock_value_by_item_group`

---

<a id="e-stk-rest-072"></a>

### E-STK-REST-072 · Stock value by item group calculation

`report` · trigger `api:erpnext.stock.dashboard_chart_source.stock_value_by_item_group.stock_value_by_item_group.get` · applies to Dashboard Chart · confidence high

`Bin` `stock_value` is summed per item group of the item, over non-group warehouses (of the company, when one is known) that the user can list, restricted to items the user is permitted to read. `Bin` itself is queried directly, so no `Bin` permission is checked, and a bin whose item record is missing drops out. Groups are ordered by summed value, largest first, and limited to 10; groups whose total is zero or empty are then skipped, so fewer than 10 can appear. Group names are returned translated and values unrounded. With no permitted warehouse both labels and values are empty.

**Edge cases**

- Negative totals are kept and sort last.

**Evidence** [stock_value_by_item_group.py L39–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.py#L39-L80) `get_stock_value_by_item_group`

**Tests cited** `TestStockValueByItemGroup.test_item_group_fence_keeps_the_aggregation`, `TestStockValueByItemGroup.test_item_fence_hides_other_items`, `TestStockValueByItemGroup.test_company_fence_returns_nothing_for_another_company`

---

<a id="e-stk-rest-073"></a>

### E-STK-REST-073 · Warehouse wise stock value chart

`report` · trigger `api:erpnext.stock.dashboard_chart_source.warehouse_wise_stock_value.warehouse_wise_stock_value.get` · applies to Dashboard Chart · confidence high

The names of non-group warehouses the user can list are collected, filtered by `company` only when the filter is given. `Bin` `stock_value` is then summed per warehouse through a permission-aware list query, over rows of those warehouses with a value above 0, ordered by the total descending and limited to 10. The result has translated warehouse names as labels, one dataset named for stock value and chart type `bar`; with no matching rows the result is an empty list instead of a chart structure. The server applies no default company.

**Edge cases**

- Negative and zero Bin values are excluded before summing.

**Evidence** [warehouse_wise_stock_value.py L12–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.py#L12-L52) `get`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-074"></a>

### E-STK-REST-074 · Access checks of the quick balance lookup

`permission` · trigger `api:erpnext.stock.doctype.quick_stock_balance.quick_stock_balance.get_stock_item_details` · applies to Quick Stock Balance · confidence high

The lookup refuses with a generic permission error unless the user can read `Item`, a warehouse is given and the user permissions cover that warehouse. For a group warehouse every descendant warehouse must also be within the user permissions. No role permission on `Warehouse` or on the `Quick Stock Balance` record itself is checked here.

**Refused when**

- The user may not read items.
- No warehouse, or the warehouse or one of its descendants is outside the user permissions.

**Edge cases**

- A warehouse name that does not exist fails while its document is loaded.

**Evidence** [quick_stock_balance.py L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L42-L52) `get_stock_item_details`; [__init__.py L235–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L238) `require_user_permission`

**Tests cited** `TestQuickStockBalance.test_warehouse_outside_company_fence_is_refused`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-075"></a>

### E-STK-REST-075 · Resolving the item of a quick balance lookup

`validation` · trigger `api:erpnext.stock.doctype.quick_stock_balance.quick_stock_balance.get_stock_item_details` · applies to Quick Stock Balance · confidence high

When a `barcode` is passed it takes precedence over `item`: the item is the parent of the matching `Item Barcode`; an unknown barcode is refused, and the found item must be within user permissions. Without a barcode the given item must be non-empty and within user permissions.

**Refused when**

- The barcode is not attached to any item.
- No item is given, or the item is outside the user permissions.

**Evidence** [quick_stock_balance.py L54–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L54-L64) `get_stock_item_details`

---

<a id="e-stk-rest-076"></a>

### E-STK-REST-076 · Result of a quick balance lookup

`report` · trigger `api:erpnext.stock.doctype.quick_stock_balance.quick_stock_balance.get_stock_item_details` · applies to Quick Stock Balance · confidence high

The response gives the item, all its `barcodes`, the quantity ([E-STK-REST-077](/kb/rules/e-stk-rest-1/#e-stk-rest-077)), the stock value and the item `image`. The stock value is the sum of `stock_value_difference` over all uncancelled stock ledger entries of the item with `posting_date` on or before the date, in the warehouse and, for a group warehouse, all its descendants; it is 0 when there are none, is not rounded and is not filtered by company.

**Edge cases**

- The server uses today for the value when the date is empty, while the quantity query takes the date as passed.

**Evidence** [quick_stock_balance.py L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L66-L71) `get_stock_item_details`; [quick_stock_balance.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L42-L43) `get_stock_item_details`; [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`

**Tests cited** `TestQuickStockBalance.test_past_date_balance_covers_whole_day`, `TestQuickStockBalance.test_group_warehouse_balance_sums_children`

---

<a id="e-stk-rest-077"></a>

### E-STK-REST-077 · Quantity as of a date in the quick balance

`calculation` · trigger `api:erpnext.stock.doctype.quick_stock_balance.quick_stock_balance.get_stock_item_details` · applies to Quick Stock Balance · confidence high

For every leaf warehouse the latest uncancelled `Stock Ledger Entry` of the item with `posting_date` on or before the date is taken, latest by `posting_datetime` then `creation`, and its `qty_after_transaction` values are summed. No entry gives 0.

**Evidence** [quick_stock_balance.py L74–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L74-L94) `get_balance_qty`

**Tests cited** `TestQuickStockBalance.test_past_date_balance_covers_whole_day`

---

<a id="e-stk-rest-078"></a>

### E-STK-REST-078 · Warehouses covered by a group in the quick balance

`calculation` · trigger `api:erpnext.stock.doctype.quick_stock_balance.quick_stock_balance.get_stock_item_details` · applies to Quick Stock Balance · confidence high

A non-group warehouse stands for itself. A group expands to all non-group warehouses strictly inside its tree bounds; a group with none falls back to itself.

**Evidence** [quick_stock_balance.py L97–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py#L97-L104) `get_leaf_warehouses`

**Tests cited** `TestQuickStockBalance.test_group_warehouse_balance_sums_children`

---

<a id="e-stk-rest-079"></a>

### E-STK-REST-079 · Returned valuation charges are recomputed only for traced returns

`validation` · trigger `called-by:ReturnChargesService.set_returned_valuation_charges, from the buying controller set_missing_values for a Purchase Receipt or a document with update_stock, which runs on validate except on update after submit` · applies to Purchase Receipt, Purchase Invoice · confidence high

When buying defaults are filled in for a `Purchase Receipt`, or for a document with `update_stock`, the valuation charges of a return are recomputed. This needs `is_return`, a `return_against`, at least one tax row with `charge_type` `Actual` and category `Valuation` or `Valuation and Total`, and every item row linked to its original row (`purchase_receipt_item` or `purchase_invoice_item`). Otherwise the amounts entered are left as they are. The defaults are filled on every validation other than an update after submit, so a matched amount typed by the user is overwritten.

**Evidence** [return_charges.py L16–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L16-L22) `ReturnChargesService.set_returned_valuation_charges`; [return_charges.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L35-L37) `ReturnChargesService.is_traced_to_original`; [return_charges.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L83-L88) `get_actual_valuation_charges`; [return_charges.py L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L12-L14) `ReturnChargesService.__init__`; [buying_controller.py L596–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L596-L599) `BuyingController.set_missing_values`; [accounts_controller.py L317–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L317-L318) `AccountsController.validate`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`

**Tests cited** `TestPurchaseReceipt.test_return_reverses_only_the_actual_valuation_charge_it_carried`

---

<a id="e-stk-rest-080"></a>

### E-STK-REST-080 · Matching return charges to original charges

`calculation` · trigger `called-by:ReturnChargesService.set_returned_valuation_charges, from the buying controller set_missing_values for a Purchase Receipt or a document with update_stock, which runs on validate except on update after submit` · applies to Purchase Receipt, Purchase Invoice · confidence high

The original document is loaded and its actual valuation charges are grouped, in row order, by `account_head` and `description`. Each return charge takes, and consumes, the next original charge with the same pair; a return charge without a match is left unchanged. The new `tax_amount` is minus the quotient of the returned share (company currency) by the return `conversion_rate`, rounded to the precision of `tax_amount`; only that field is written.

**Edge cases**

- A matched charge whose returned stock carried none of it becomes 0.
- A second return charge with the same account and description as an already consumed single original charge keeps its amount.

**Formula**

tax_amount = - round(returned base share / conversion_rate)

**Evidence** [return_charges.py L24–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L24-L33) `ReturnChargesService.set_returned_valuation_charges`

**Tests cited** `TestPurchaseReceipt.test_return_reverses_only_the_actual_valuation_charge_it_carried`

---

<a id="e-stk-rest-081"></a>

### E-STK-REST-081 · Returned quantity per original row

`calculation` · trigger `called-by:ReturnChargesService.set_returned_valuation_charges, from the buying controller set_missing_values for a Purchase Receipt or a document with update_stock, which runs on validate except on update after submit` · applies to Purchase Receipt, Purchase Invoice · confidence high

The return quantities are collected per original row. Each row quantity is converted to stock units as quantity times `conversion_factor`, rounded to the precision of `stock_qty`, and its sign is reversed, so returned amounts are positive. Accepted (`qty`) and rejected (`rejected_qty`) are kept apart and added up over return rows that point to the same original row. A row with `return_qty_from_rejected_warehouse` counts its `qty` as rejected and nothing as accepted.

**Evidence** [return_charges.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L39-L52) `ReturnChargesService.get_returned_qty_by_original_row`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-stk-rest-082"></a>

### E-STK-REST-082 · Spreading an original charge over the original rows

`calculation` · trigger `called-by:ReturnChargesService.set_returned_valuation_charges, from the buying controller set_missing_values for a Purchase Receipt or a document with update_stock, which runs on validate except on update after submit` · applies to Purchase Receipt, Purchase Invoice · confidence high

The original charge `base_tax_amount` (company currency) is spread over the original rows that have an item code; when `allocate_full_amount_to_stock_items` is set, only over rows of stock items and, for purchase orders, receipts and invoices, fixed asset rows. The basis is `base_net_amount`, or the chargeable quantity when the net amounts add up to 0. Each share is rounded to the precision of `item_tax_amount` and the last row with a basis takes the remainder. A zero charge, no rows or a zero total basis spreads nothing.

**Formula**

row charge = round(row basis / total basis * charge); last row = charge - sum of the other shares

**Evidence** [return_charges.py L56–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L56-L65) `ReturnChargesService.get_returned_base_share`; [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `BuyingController.get_asset_items`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`

---

<a id="e-stk-rest-083"></a>

### E-STK-REST-083 · Share of a charge carried by the returned stock

`calculation` · trigger `called-by:ReturnChargesService.set_returned_valuation_charges, from the buying controller set_missing_values for a Purchase Receipt or a document with update_stock, which runs on validate except on update after submit` · applies to Purchase Receipt, Purchase Invoice · confidence high

For each original row with a non-zero `qty`, the carried quantity is its accepted stock quantity, plus its rejected stock quantity when rejected quantity is billed; the returned quantity is the accepted return, plus the rejected return in that same case. A row with zero `qty` carries the charge on its rejected stock quantity, and only the rejected return counts. The share adds the row charge times returned over carried; a row with no carried quantity adds nothing, and the share is not rounded here. Rejected quantity is billed only on a `Purchase Invoice` with `update_stock`, outside an internal transfer within one company, when the rejected material is valued.

**Settings**

- Buying Settings set_valuation_rate_for_rejected_materials and bill_for_rejected_quantity_in_purchase_invoice: both needed for a stock-updating purchase invoice to bill rejected quantity, unless the material comes from an in-transit warehouse.

**Edge cases**

- The share is computed from the original document figures, not from the return rates.

**Formula**

share = sum over original rows of row charge * returned qty / carried qty

**Evidence** [return_charges.py L67–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L67-L80) `ReturnChargesService.get_returned_base_share`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L85-L93) `is_rejected_material_valued`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseReceipt.test_return_of_rejected_qty_leaves_out_the_accepted_valuation_charge`, `TestPurchaseReceipt.test_return_of_rejected_only_row_leaves_out_the_charge_of_other_rows`

---

<a id="e-stk-rest-084"></a>

### E-STK-REST-084 · Steps of a valuation breakdown request

`report` · trigger `api:erpnext.stock.page.valuation_rate_breakdown.valuation_rate_breakdown.get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

`get_valuation_steps` checks access, takes the company from the warehouse, builds the item context and optional batch or serial focus, reads a window of ledger rows, builds entries and the opening balance, adds return details, serial or batch parts (only for items valued by part) and backdated information. With a focus the entries are rewritten for that part; without one, ledger problems and a repost start point are computed.

**Evidence** [valuation_rate_breakdown.py L31–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L31-L57) `get_valuation_steps`

---

<a id="e-stk-rest-085"></a>

### E-STK-REST-085 · Access check of the breakdown services

`permission` · trigger `api: get_valuation_steps, get_stock_breakdown and repost_from_entry` · applies to Valuation Rate Breakdown page · confidence high

The user needs read permission on `Stock Ledger Entry`, and the item and warehouse must exist and each be readable as a document. A missing item or warehouse raises a does-not-exist error with its escaped name.

**Refused when**

- No read permission on Stock Ledger Entry, the item or the warehouse.
- The item or warehouse does not exist.

**Evidence** [valuation_rate_breakdown.py L99–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L99-L107) `check_access`

**Tests cited** `TestValuationRateBreakdown.test_user_without_access_is_refused`

---

<a id="e-stk-rest-086"></a>

### E-STK-REST-086 · Result envelope of the breakdown

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The result carries the item context, warehouse, company, the company `default_currency`, entries, the opening balance, the repost status and an empty focus. The currency defines how values are displayed.

**Evidence** [valuation_rate_breakdown.py L110–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L110-L120) `make_result`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-087"></a>

### E-STK-REST-087 · Reposting requested from the breakdown

`posting` · trigger `api:erpnext.stock.page.valuation_rate_breakdown.valuation_rate_breakdown.repost_from_entry (POST only)` · applies to Repost Item Valuation · confidence high

`repost_from_entry` (POST only) refuses a missing or cancelled `Stock Ledger Entry`, then requires read access to the ledger, item and warehouse and create permission on `Repost Item Valuation`. It inserts and submits a repost based on `Item and Warehouse` with the item, warehouse, posting date and posting time of that entry, and returns its name. The company is taken from the warehouse during validation, which also requires write permission. It does not check that the entry has a ledger problem or that no repost is already queued; the repost document applies its own validations.

**Refused when**

- The ledger entry does not exist or is cancelled.
- No permission to create a repost.

**Evidence** [valuation_rate_breakdown.py L61–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L61-L85) `repost_from_entry`; [repost_item_valuation.py L375–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L375-L381) `RepostItemValuation.set_company`

**Tests cited** `TestValuationRateBreakdown.test_repost_needs_permission_to_create_reposts`, `TestValuationRateBreakdown.test_entry_that_does_not_add_up_is_flagged_and_repost_fixes_it`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-088"></a>

### E-STK-REST-088 · Stock breakdown is empty for pooled items

`report` · trigger `api:erpnext.stock.page.valuation_rate_breakdown.valuation_rate_breakdown.get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

`get_stock_breakdown` performs the same access checks and returns no stock parts and no gap for items not valued by batch or serial number; otherwise it summarises the stock up to the entry `upto`, which must belong to the item and warehouse.

**Edge cases**

- An empty `upto` for a batch or serial item is not guarded: no anchor is read and the summary has no row to total up to.

**Evidence** [valuation_rate_breakdown.py L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L89-L96) `get_stock_breakdown`; [valuation_rate_breakdown.py L232–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L232-L234) `get_anchor`

---

<a id="e-stk-rest-089"></a>

### E-STK-REST-089 · How an item is valued and by which method

`defaulting` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

An item is valued by serial number when it has serial numbers, else by batch when it has batches. It is valued by neither, so as one common stock, when it has neither, or when it has serial numbers and `use_serial_no_wise_valuation` is off, even if it also has batches. The valuation method is the item `valuation_method`, else that of the company. The context also carries the item name and stock unit, and for batch-valued items the kind of batch valuation ([E-STK-REST-150](/kb/rules/e-stk-rest-2/#e-stk-rest-150)).

**Evidence** [valuation_rate_breakdown.py L195–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L195-L211) `get_item_context`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [utils.py L579–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L589) `get_valuation_method`

---

<a id="e-stk-rest-090"></a>

### E-STK-REST-090 · Lot lists apply only to pooled items

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The method used to replay lots is the item valuation method for items not valued by batch or serial number, and none for items that are.

**Evidence** [valuation_rate_breakdown.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L191-L192) `get_lot_method`

---

<a id="e-stk-rest-091"></a>

### E-STK-REST-091 · Validation of the batch or serial focus

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Without `batch_no` or `serial_no` there is no focus; `batch_no` takes precedence. The record must belong to the item and be readable by the user. The focus is ignored when the item is not valued by that kind of part. Its label is the batch id or serial number, else the record name.

**Refused when**

- The batch or serial number does not belong to the item.
- No read permission on the batch or serial number.

**Evidence** [valuation_rate_breakdown.py L123–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L123-L144) `get_focus`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-092"></a>

### E-STK-REST-092 · Window of ledger rows shown

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The newest 50 uncancelled rows of the item and warehouse are read, plus one extra to detect earlier ones, and returned oldest first. They can be bounded by the entry `upto` (inclusive) or `before` (exclusive); when both are given, `upto` names the bounding entry and it is excluded. The extra row, when present, serves as the previous row for the opening balance and sets `has_earlier`.

**Evidence** [valuation_rate_breakdown.py L214–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L214-L229) `get_ledger_window`; [valuation_rate_breakdown.py L19–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L19-L27) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_older_entries_load_one_page_at_a_time`

---

<a id="e-stk-rest-093"></a>

### E-STK-REST-093 · First page starts at the last reset of stock

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

On a first load without `before` and without focus, the window is cut to start at the latest row that is a stock reconciliation or that follows a zero quantity; rows before it are dropped, the row just before becomes the previous row and `has_earlier` is set. A cut at the first row changes nothing.

**Evidence** [valuation_rate_breakdown.py L214–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L214-L229) `get_ledger_window`; [valuation_rate_breakdown.py L306–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L306-L313) `get_restart_index`; [valuation_rate_breakdown.py L316–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L316-L317) `is_reconciliation`

**Tests cited** `TestValuationRateBreakdown.test_window_starts_where_stock_was_last_zero`

---

<a id="e-stk-rest-094"></a>

### E-STK-REST-094 · Anchor entry must match item and warehouse

`validation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

An entry name passed as `upto` or `before` must be a ledger entry of the same item and warehouse, else the request is refused; no name means no bound. A cancelled entry is accepted as a bound, since only its posting time and creation are used.

**Refused when**

- The ledger entry does not belong to this item and warehouse.

**Evidence** [valuation_rate_breakdown.py L232–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L232-L247) `get_anchor`; [valuation_rate_breakdown.py L280–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L280-L283) `fetch_ledger_rows`; [valuation_rate_breakdown.py L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L89-L96) `get_stock_breakdown`

**Tests cited** `TestValuationRateBreakdown.test_entry_of_another_item_is_rejected`

---

<a id="e-stk-rest-095"></a>

### E-STK-REST-095 · Ledger query of the breakdown

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Only uncancelled rows of the item and warehouse are read, ordered by `posting_datetime` then `creation`, newest first, limited to one more than `PAGE_SIZE` 50. With a bounding entry, rows with an earlier posting time, or the same time and a creation up to it (strictly before for `before`), are included.

**Evidence** [valuation_rate_breakdown.py L250–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L250-L288) `fetch_ledger_rows`; [valuation_rate_breakdown.py L19–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L19-L27) `<module>`

---

<a id="e-stk-rest-096"></a>

### E-STK-REST-096 · Rows that moved a batch or serial number

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page, Stock Ledger Entry · confidence high

Under a batch or serial focus, only the rows that moved that part are read (`moves_focus`). A row qualifies when its bundle has a submitted (`docstatus` 1), not cancelled (`is_cancelled` 0) entry with the focused batch or serial number, or when it is an old-style row with no `serial_and_batch_bundle` that names it. For an old-style row a batch focus requires `batch_no` to equal the focused name, and a serial focus requires one whole line of the `serial_no` text to equal the focused name, so a serial number that is only part of a longer one does not match.

**Edge cases**

- Serial matching on old rows compares whole lines of the serial list, so one number does not match inside another.

**Evidence** [valuation_rate_breakdown.py L291–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L291-L303) `moves_focus`; [legacy.py L95–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L95-L99) `focus_condition`; [legacy.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L90-L92) `has_serial`

**Tests cited** `TestValuationRateBreakdown.test_batch_filter_shows_only_that_batch`, `TestValuationRateBreakdown.test_legacy_serial_entries_are_part_of_the_history`

---

<a id="e-stk-rest-097"></a>

### E-STK-REST-097 · Balance read from a ledger row

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The balance after a row is its `qty_after_transaction`, `stock_value` and `valuation_rate`, with lots parsed from `stock_queue` only for FIFO and LIFO. A missing row gives zeros. Lots with zero quantity are dropped, and unreadable queue text yields no lots.

**Evidence** [valuation_rate_breakdown.py L320–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L320-L329) `get_balance`; [valuation_rate_breakdown.py L332–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L332-L338) `parse_lots`

---

<a id="e-stk-rest-098"></a>

### E-STK-REST-098 · Entry figures derived from a ledger row

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Each entry carries date, voucher, `actual_qty`, `stock_value_difference`, and before and after balances taken from the previous and current row. Its rate is `incoming_rate` for inward rows, the absolute value change divided by quantity for outward rows and 0 without quantity. Queue methods also get the lot changes.

**Evidence** [valuation_rate_breakdown.py L356–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L356-L376) `build_entry`; [valuation_rate_breakdown.py L341–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L341-L353) `build_entries`

---

<a id="e-stk-rest-099"></a>

### E-STK-REST-099 · Kind of a ledger entry

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

An entry is a `reconciliation` for a stock reconciliation row that is not an adjustment entry; otherwise a `revaluation` when it moves no quantity, else `in` or `out` by the sign of the quantity.

**Evidence** [valuation_rate_breakdown.py L379–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L379-L385) `get_entry_kind`

---

<a id="e-stk-rest-100"></a>

### E-STK-REST-100 · Lots used and added by an entry

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Lots are totalled per rate before and after. A rate whose quantity fell is reported as used by the difference, and one whose quantity rose as added. Changes within the same rate net out.

**Evidence** [valuation_rate_breakdown.py L388–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L388-L395) `get_lot_changes`; [valuation_rate_breakdown.py L398–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L398-L403) `sum_lots_by_rate`

**Tests cited** `TestValuationRateBreakdown.test_fifo_issue_lists_the_lot_used`

---

<a id="e-stk-rest-101"></a>

### E-STK-REST-101 · Recognising return entries

`integration` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For voucher types Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice and Subcontracting Receipt, vouchers flagged `is_return` with a `return_against` mark their entries as returns. Each gets the original rate of the reversed document in the same item and warehouse, matched on direction: an outward return uses the original inward rate and vice versa.

**Evidence** [valuation_rate_breakdown.py L406–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L406-L421) `set_return_details`; [valuation_rate_breakdown.py L424–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L424-L432) `get_returns_of_type`

**Tests cited** `TestValuationRateBreakdown.test_purchase_return_shows_the_rate_used_and_the_original_rate`

---

<a id="e-stk-rest-102"></a>

### E-STK-REST-102 · Original rate of a reversed document

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Uncancelled rows with quantity of the original vouchers are weighted per voucher and direction: inward value is quantity times `incoming_rate`, outward value the absolute `stock_value_difference`; the rate is total value over total quantity.

**Formula**

original rate = total value / total quantity

**Evidence** [valuation_rate_breakdown.py L435–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L435-L449) `get_original_rates`; [valuation_rate_breakdown.py L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L452-L462) `get_weighted_rates`

---

<a id="e-stk-rest-103"></a>

### E-STK-REST-103 · Repost status of an item and warehouse

`state` · trigger `called-by:get_valuation_steps` · applies to Repost Item Valuation · confidence high

The status is `pending` when a submitted repost of the company is `Queued` or `In Progress`; else `failed` when the newest `Completed` or `Failed` one is `Failed`; else none. Relevant reposts are item-and-warehouse ones for the pair, or transaction ones whose voucher has a ledger row for the pair.

**Evidence** [valuation_rate_breakdown.py L465–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L465-L470) `get_repost_status`; [valuation_rate_breakdown.py L473–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L473-L502) `get_reposts`

**Tests cited** `TestValuationRateBreakdown.test_failed_repost_is_reported`, `TestValuationRateBreakdown.test_transaction_repost_is_shown_only_for_its_items`

---

<a id="e-stk-rest-104"></a>

### E-STK-REST-104 · Recomputing entries for one batch or serial number

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Under a focus, each entry with parts takes quantity, value change, before and after balances and rates from its first part only; the rates are absolute value over quantity, 0 without quantity. Entries without parts keep their pooled figures.

**Evidence** [valuation_rate_breakdown.py L167–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L167-L184) `focus_entry`; [valuation_rate_breakdown.py L187–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L187-L188) `unit_rate`

---

<a id="e-stk-rest-105"></a>

### E-STK-REST-105 · Opening and closing balances of a focused view

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

With a focus, every entry with parts is first recomputed ([E-STK-REST-104](/kb/rules/e-stk-rest-1/#e-stk-rest-104)). The opening balance is then the before-figures of the first entry, with no lots, and the focus carries the after quantity, value and rate of the last entry; all are zero with no entries. Ledger problem and repost-start checks are skipped.

**Evidence** [valuation_rate_breakdown.py L147–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L147-L164) `apply_focus`; [valuation_rate_breakdown.py L51–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L51-L55) `get_valuation_steps`

**Tests cited** `TestValuationRateBreakdown.test_serial_filter_follows_one_serial_number`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-106"></a>

### E-STK-REST-106 · Backdated information per entry

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For a non-empty window of ledger rows, each entry records when it was entered (`entered_on`, the row `creation`), how many later-dated entries already existed then (`later_dated_count`, 0 when none) and the earlier-dated changes that arrived afterwards (`changed_by`). Only entries with changes get `awaiting_recalculation`. Rates as they were when entered are computed only when some entry has changes and the method passed in can be replayed; the caller passes no method for items valued by batch or serial number, so those never get them. This runs for focused and unfocused views.

**Evidence** [backdated.py L14–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L14-L32) `set_backdated_details`; [valuation_rate_breakdown.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L46-L55) `get_valuation_steps`; [valuation_rate_breakdown.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L191-L192) `get_lot_method`

---

<a id="e-stk-rest-107"></a>

### E-STK-REST-107 · Awaiting recalculation and replayable methods

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A changed entry is awaiting recalculation while its ledger row `modified` time is earlier than the latest `changed_on` among its changes. Rates can be replayed only when the method is `Moving Average`, `FIFO` or `LIFO`.

**Evidence** [backdated.py L35–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L35-L36) `is_awaiting_recalculation`; [backdated.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L39-L40) `can_replay`; [backdated.py L9–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L9-L11) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_issue_waits_for_recalculation_until_repost_runs`

---

<a id="e-stk-rest-108"></a>

### E-STK-REST-108 · Counting later-dated entries that already existed

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Uncancelled rows of the pair posted after the earliest window row and created before the newest window row are read; for each entry the count is those posted later, created earlier and of a different voucher. Zero counts are omitted.

**Evidence** [backdated.py L43–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L43-L58) `get_later_dated_counts`; [backdated.py L61–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L61-L68) `count_later_dated`

**Tests cited** `TestValuationRateBreakdown.test_backdated_receipt_shows_the_rate_when_the_issue_was_entered`

---

<a id="e-stk-rest-109"></a>

### E-STK-REST-109 · Candidate rows that changed an entry

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Rows of the item and warehouse posted strictly before the latest posting time in the window are candidates in two cases: they are uncancelled and were created after the earliest creation time among the window rows, or they are cancelled and their `modified` time is after that earliest creation time. The candidates are ordered by posting time, then creation.

**Evidence** [backdated.py L71–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L71-L81) `get_late_rows`; [backdated.py L84–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L84-L103) `late_rows_query`

---

<a id="e-stk-rest-110"></a>

### E-STK-REST-110 · Changes attributed to an entry

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A candidate counts for an entry only when it belongs to a different voucher and has a strictly earlier posting time. It is `added` when it was created after the entry and is still uncancelled, and `cancelled` when it was created no later than the entry, is cancelled and was modified after the entry was created. A row created after the entry and already cancelled is ignored. One change is kept per voucher type, voucher number and kind, taken from the first such row in posting order; it carries the voucher, posting date and time, kind and `changed_on`, which is the `modified` time for a cancellation and the creation time for an addition.

**Evidence** [backdated.py L106–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L106-L127) `get_changed_by`; [backdated.py L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L130-L137) `get_change_kind`

**Tests cited** `TestValuationRateBreakdown.test_cancelled_earlier_receipt_is_listed_as_a_change`

---

<a id="e-stk-rest-111"></a>

### E-STK-REST-111 · Replaying rates as they were when entered

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

One replay span serves all changed entries of the page. It starts after the last uncancelled row posted before the earliest posting time among all their changes (latest by posting time, then creation) and ends at the latest posting time among the changed rows. When more than 2000 rows, cancelled ones included, lie in that span, no entry gets replayed rates. Otherwise each changed entry that the replay reaches gets `rate_when_entered` and `rate_after_when_entered`.

**Evidence** [backdated.py L140–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L140-L152) `set_rates_when_entered`; [backdated.py L155–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L155-L172) `get_start_row`; [backdated.py L175–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L175-L178) `is_too_long_to_replay`; [backdated.py L9–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L9-L11) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_backdated_receipt_shows_the_rate_when_the_issue_was_entered`, `TestValuationRateBreakdown.test_backdated_receipt_changes_the_fifo_lot_used`

---

<a id="e-stk-rest-112"></a>

### E-STK-REST-112 · Rows replayed for a span

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The history holds rows of the pair posted up to the end time and after the start row (later posting time, or same time and later creation), oldest first, including cancelled ones; queue methods also read `stock_queue`.

**Evidence** [backdated.py L181–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L181-L194) `get_history`; [backdated.py L197–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L197-L207) `history_query`

---

<a id="e-stk-rest-113"></a>

### E-STK-REST-113 · Which rows existed when an entry was entered

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A row existed for a target entry if it was created no later than the target and was not cancelled by then, judged by `modified` for cancelled rows.

**Evidence** [backdated.py L234–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L234-L238) `existed_when_entered`

---

<a id="e-stk-rest-114"></a>

### E-STK-REST-114 · Replaying the ledger up to one entry

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The replay starts from a book synchronised to the start row (an empty book when there is none) and processes the history in order, skipping rows that did not exist when the target entry was entered. A row that is uncancelled and not modified after the target was created only resynchronises the book to its stored balance. Every other row is re-applied without a return rate, so earlier returns among them leave at the book rate. The target is applied with its return rate and ends the replay; a target that is never reached yields nothing.

**Evidence** [backdated.py L217–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L217-L231) `replay_until`; [backdated.py L241–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L241-L246) `make_book`

**Tests cited** `TestValuationRateBreakdown.test_cancelled_earlier_receipt_is_listed_as_a_change`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-115"></a>

### E-STK-REST-115 · Return rate used in a replay

`defaulting` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Only an entry that is a return, has a negative quantity and has a non-zero original rate is replayed with that rate as the return rate. Every other target passes no return rate, so its outward movement is valued from the replayed book and its inward movement at its own receipt rate.

**Evidence** [backdated.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L210-L214) `get_return_rate`

**Tests cited** `TestValuationRateBreakdown.test_purchase_return_keeps_its_original_rate_when_entered`, `TestValuationRateBreakdown.test_fifo_purchase_return_replays_from_its_own_lot`

---

<a id="e-stk-rest-116"></a>

### E-STK-REST-116 · Moving average replay rules

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The moving average book starts at quantity 0 and rate 0; synchronising sets them from `qty_after_transaction` and `valuation_rate`. A reconciliation row ([E-STK-REST-119](/kb/rules/e-stk-rest-1/#e-stk-rest-119)) synchronises and reports that rate. A row without quantity revalues the book, spreading `stock_value_difference` over the held quantity (ignored when the held quantity is 0), and reports a rate of 0. An inward row uses `incoming_rate`; an outward row uses the return rate if given, else the current rate. Among outward rows only one with a return rate changes the average.

**Formula**

revalued rate = (held qty * rate + value change) / held qty

**Evidence** [backdated.py L250–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L250-L252) `MovingAverageBook.__init__`; [backdated.py L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L254-L256) `MovingAverageBook.sync`; [backdated.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L258-L276) `MovingAverageBook.apply`; [backdated.py L296–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L296-L298) `MovingAverageBook.revalue`

---

<a id="e-stk-rest-117"></a>

### E-STK-REST-117 · Moving average after a receipt or return

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

On a receipt the rate becomes the receipt rate when the held quantity or the resulting quantity is not above 0, else the weighted average. On a return at a given rate, a positive resulting quantity gives the weighted average with the return rate; otherwise the rate becomes the return rate when the result is exactly 0 or the held quantity was not negative; when stock was already negative and goes further below, the rate is left unchanged. The quantity is always increased by the signed movement.

**Formula**

rate = (held qty * rate + qty * movement rate) / (held qty + qty)

**Evidence** [backdated.py L278–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L278-L285) `MovingAverageBook.receive`; [backdated.py L287–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L287-L294) `MovingAverageBook.return_at`

---

<a id="e-stk-rest-118"></a>

### E-STK-REST-118 · Queue method replay rules

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The queue book holds lots of quantity and rate. A reconciliation replaces them with one lot at the row quantity and `valuation_rate`; a row without quantity changes nothing and reports rate 0. A receipt adds its quantity at `incoming_rate`: a lot with exactly the same rate as the last one is merged, a last lot with positive quantity is followed by a new lot, and an empty or negative last lot absorbs the receipt, taking the new rate only if the balance turns positive. An issue removes lots (oldest first for FIFO, newest first for LIFO) and its rate is the value removed divided by the quantity. With a return rate the first lot (FIFO, oldest match) or newest lot (LIFO) whose rate matches it is taken first. The resulting rate is total lot value over total lot quantity, 0 when the quantity is 0.

**Edge cases**

- Stock that runs out leaves a negative lot at the return rate, or else at the last consumed rate.
- Lot rates are matched after commercial rounding to 9 decimals; a remaining lot quantity within 7 decimals of zero is treated as zero.

**Evidence** [backdated.py L309–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L309-L327) `QueueBook.apply`; [backdated.py L302–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L302-L304) `QueueBook.__init__`; [backdated.py L329–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L329-L332) `QueueBook.rate_after`; [backdated.py L335–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L335-L341) `load_queue`; [valuation.py L78–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L78-L100) `FIFOValuation.add_stock`; [valuation.py L102–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L159) `FIFOValuation.remove_stock`; [valuation.py L186–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L186-L210) `LIFOValuation.add_stock`; [valuation.py L212–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L266) `LIFOValuation.remove_stock`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

---

<a id="e-stk-rest-119"></a>

### E-STK-REST-119 · Stored queue reload during replay

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Synchronising a queue book reloads the lots from a row `stock_queue`; unreadable text gives an empty queue. A reconciliation that is an adjustment entry is not treated as a reset.

**Evidence** [backdated.py L306–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L306-L307) `QueueBook.sync`; [backdated.py L344–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/backdated.py#L344-L345) `is_reconciliation`

---

<a id="e-stk-rest-120"></a>

### E-STK-REST-120 · Ledger self-checks are run on unfocused views

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Only when there is no batch or serial focus, each entry is checked against the row before it in the window, the first one against the row preceding the window; when there is no preceding row all previous figures count as 0. The checks run in the order quantity, value, rate, lots and outgoing rate, and an entry gets `ledger_problems` only when at least one fails. An entry awaiting recalculation is not checked, but its row still serves as the previous row of the next one.

**Evidence** [ledger_checks.py L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L13-L22) `set_ledger_problems`; [ledger_checks.py L29–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L29-L36) `get_row_problems`; [valuation_rate_breakdown.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L46-L55) `get_valuation_steps`

**Tests cited** `TestValuationRateBreakdown.test_entry_that_does_not_add_up_is_flagged_and_repost_fixes_it`

---
