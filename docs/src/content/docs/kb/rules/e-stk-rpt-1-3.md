---
title: "E-STK-RPT-1: rules 241 to 246"
description: "Rule catalogue for Stock reports (part 1), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Stock reports (part 1)](/kb/inventory/e-stk-rpt-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-1-241"></a>

### E-STK-RPT-1-241 · Traceability column set

`report` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

Serial number and warranty and maintenance expiry columns appear only if some row has a serial number, and batch and batch expiry columns only if some row has a batch. Backward shows a supplier column; Forward and Both show a customer column instead.

**Evidence** [serial_no_and_batch_traceability.py L623–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L623-L754) `ReportData.get_columns`; [serial_no_and_batch_traceability.py L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L23-L36) `check_has_serial_no_in_data`

---

<a id="e-stk-rpt-1-242"></a>

### E-STK-RPT-1-242 · Serial No Ledger selection

`report` · trigger `report:Serial No Ledger` · applies to Serial No Ledger, Stock Ledger Entry · confidence high

The report reads non-cancelled ledger entries up to the As On Date (today if empty) and time (midnight if empty), oldest first, for the item and for the warehouse with all its descendants. No company condition is applied by the reading query. With no entries it is empty.

**Edge cases**

- The Serial No form's View Ledgers button opens this report for that serial number as of now.

**Evidence** [serial_no_ledger.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L99-L108) `get_data`; [stock_ledger.py L2897–2909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2909) `get_stock_ledger_entries`; [stock_ledger.py L2863–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2863-L2876) `get_stock_ledger_entries`; [stock_ledger.py L2925–2929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2925-L2929) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-1-243"></a>

### E-STK-RPT-1-243 · Serial No Ledger movement rows

`calculation` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial No · confidence high

One row is produced per serial number per entry, taken from the entry's serial number text and from its bundle; entries without serial numbers produce none. Quantity is 1 when `actual_qty` is above 0 and -1 otherwise. A serial filter keeps only that number. For text serials the rate is the absolute value of `stock_value_difference` divided by `actual_qty`.

**Edge cases**

- An entry with serial text and zero quantity would divide by zero.

**Evidence** [serial_no_ledger.py L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L115-L127) `get_data`; [serial_no_ledger.py L148–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L148-L171) `get_data`

---

<a id="e-stk-rpt-1-244"></a>

### E-STK-RPT-1-244 · Serial numbers and rates from bundles

`calculation` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial and Batch Entry · confidence high

For bundled entries the serial numbers are the bundle's entries in row order, limited to the serial filter, and each rate is the absolute value of that entry's `stock_value_difference`.

**Evidence** [serial_no_ledger.py L174–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L174-L193) `get_serial_nos`

---

<a id="e-stk-rpt-1-245"></a>

### E-STK-RPT-1-245 · Status shown on a serial ledger row

`state` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial No · confidence high

A receipt (positive quantity) shows Active. Otherwise the status is Inactive, or Delivered for an outward movement other than Purchase Invoice and Purchase Receipt, or Consumed for a consuming Stock Entry. Disassemble and Material Receipt entries with negative quantity show Inactive. The report then shows Active for outward Stock Entry rows whose purpose is Material Transfer, Material Transfer for Manufacture or Send to Subcontractor.

**Evidence** [serial_no_ledger.py L129–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L129-L135) `get_data`; [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`; [serial_batch_bundle.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L35-L35) `<module>`

---

<a id="e-stk-rpt-1-246"></a>

### E-STK-RPT-1-246 · Party on a serial ledger row and columns

`report` · trigger `called-by:get_data` · applies to Serial No Ledger · confidence high

Purchase Invoice, Purchase Receipt and Subcontracting Receipt rows show the voucher's `supplier`; Sales Invoice and Delivery Note rows its `customer`; others have no party. Columns are posting date and time, voucher, company, warehouse, status, serial number, valuation rate, quantity, party type and party.

**Evidence** [serial_no_ledger.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L13-L14) `<module>`; [serial_no_ledger.py L137–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L137-L146) `get_data`; [serial_no_ledger.py L23–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L23-L96) `get_columns`; [serial_no_ledger.py L17–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L17-L20) `execute`

---
