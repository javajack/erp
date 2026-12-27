---
title: "E-STK-RPT-1: rules 250 to 259"
description: "Rule catalogue for Stock reports (part 1), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Stock reports (part 1)](/kb/inventory/e-stk-rpt-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-1-250"></a>

### E-STK-RPT-1-250 · Finished item line lookup

`report` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Stock Entry · confidence high

The finished item is a Stock Entry line of the entry flagged `is_finished_item`, a specific line when named, returned with item, bundle, quantity and target warehouse. With several finished lines and none named, one is returned with no stated order.

**Evidence** [serial_no_and_batch_traceability.py L542–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L542-L561) `ReportData.get_finished_item_from_stock_entry`

---

<a id="e-stk-rpt-1-251"></a>

### E-STK-RPT-1-251 · Finished entries a material is mapped to

`report` · trigger `called-by:ReportData.process_manufacture_or_repack_entry` · applies to Serial No and Batch Traceability, Serial and Batch Entry · confidence high

The finished entries a material item is mapped to are found per Stock Entry: the mapped serial and batch numbers on the bundle entries of its non-finished lines select, among the bundle entries of finished lines, those with a matching serial number, or, for entries without a serial number, a matching batch. Without any mapping the result is empty. The result is cached per entry and item for the run.

**Evidence** [serial_no_and_batch_traceability.py L563–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L563-L606) `ReportData.get_mapped_fg_entries`

**Tests cited** `TestSerialNoAndBatchTraceability.test_auto_mapping_to_fg_batch`

---

<a id="e-stk-rpt-1-252"></a>

### E-STK-RPT-1-252 · Single serial or batch of a finished bundle

`report` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Serial and Batch Bundle · confidence high

A bundle's serial number is returned only if all its entries share one, and likewise its batch; otherwise it is left empty.

**Evidence** [serial_no_and_batch_traceability.py L608–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L608-L621) `ReportData.get_serial_batch_no`

---

<a id="e-stk-rpt-1-253"></a>

### E-STK-RPT-1-253 · Traceability result rows and columns

`report` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Purchase Receipt, Delivery Note · confidence high

The traced nodes are flattened depth first, each child one indent level below its parent, and a blank row is put before every top-level node when rows already exist, which also separates backward from forward results. Each row shows item, serial number, batch, warehouse, quantity, source document, item name, posting time, direction and expiry dates. A supplier is added for a Purchase Receipt source, a work order for a Stock Entry and a customer for a Delivery Note, each read from that document; other document types, including invoices, get none.

**Evidence** [serial_no_and_batch_traceability.py L83–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L83-L131) `ReportData.parse_batch_details`

---

<a id="e-stk-rpt-1-254"></a>

### E-STK-RPT-1-254 · Traceability column set

`report` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

The Traceability columns are item code, item name, serial number (only if some row has one), batch and batch expiry (only if some row has a batch), quantity, voucher type, source document, warehouse, posting date-time and work order, then Supplier when the direction is Backward and Customer otherwise (including Both), then warranty and maintenance expiry when serial numbers are present. The browser leaves quantity blank on rows without an item.

**Evidence** [serial_no_and_batch_traceability.py L623–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L623-L754) `ReportData.get_columns`; [serial_no_and_batch_traceability.py L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L23-L36) `check_has_serial_no_in_data`; [serial_no_and_batch_traceability.js L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.js#L59-L65) `<module>`

---

<a id="e-stk-rpt-1-255"></a>

### E-STK-RPT-1-255 · Serial No Ledger selection

`report` · trigger `report:Serial No Ledger` · applies to Serial No Ledger, Stock Ledger Entry · confidence high

The Serial No Ledger reads non-cancelled stock ledger entries with posting date-time at or before the As On Date (today when empty) and Posting Time (00:00:00 when empty), oldest first and then by creation, for the item and for the warehouse with its descendants when given. No company condition and no serial number condition is applied by this reading. With no entries the report is empty.

**Edge cases**

- The View Ledgers button of the Serial No form opens the report for that number as of now.
- The browser requires the item, limits it to serial-tracked items and prefills date and time with now; with an empty time only entries up to the start of the day count.
- Descendant warehouses are read with the user's permissions by the framework helper `get_descendants_of`.

**Evidence** [serial_no_ledger.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L99-L108) `get_data`; [stock_ledger.py L2863–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2863-L2876) `get_stock_ledger_entries`; [stock_ledger.py L2897–2909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2909) `get_stock_ledger_entries`; [stock_ledger.py L2923–2929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2923-L2929) `get_stock_ledger_entries`; [serial_no.js L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.js#L35-L39) `<module>`; [serial_no_ledger.js L4–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.js#L4-L68) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-256"></a>

### E-STK-RPT-1-256 · Serial No Ledger movement rows

`calculation` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial No · confidence high

The Serial No Ledger makes one row per serial number of each ledger entry, from the entry's serial number text (split on commas and new lines, blanks dropped) and from its bundle. Quantity is 1 when `actual_qty` is above 0 and -1 otherwise. A serial number filter keeps only that number. For text serial numbers the rate is the absolute value of `stock_value_difference` divided by `actual_qty`. An entry with neither serial text nor bundle gives no row.

**Edge cases**

- An entry with serial text and `actual_qty` of 0 causes a division by zero.
- A bundle of batch-only entries still produces rows with a blank serial number when no serial number filter is set (see the bundle rule).

**Evidence** [serial_no_ledger.py L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L115-L127) `get_data`; [serial_no_ledger.py L148–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L148-L171) `get_data`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-rpt-1-257"></a>

### E-STK-RPT-1-257 · Serial numbers and rates from bundles

`calculation` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial and Batch Entry · confidence high

For entries with a bundle, the rows come from the bundle's Serial and Batch Entry rows in row order, limited to the filtered serial number when given. Each shows the entry's serial number, which may be empty, and a rate equal to the absolute value of its `stock_value_difference`. The read ignores user permissions.

**Evidence** [serial_no_ledger.py L174–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L174-L193) `get_serial_nos`

---

<a id="e-stk-rpt-1-258"></a>

### E-STK-RPT-1-258 · Status shown on a serial ledger row

`state` · trigger `called-by:get_data` · applies to Serial No Ledger, Serial No · confidence high

The status of a Serial No Ledger row is Active when `actual_qty` is above 0. Otherwise it is Inactive, except that a negative quantity on a voucher other than Purchase Invoice or Purchase Receipt gives Delivered, or Consumed for a Stock Entry of purpose Manufacture, Material Issue, Repack or Material Consumption for Manufacture, and Inactive for a Stock Entry of purpose Disassemble or Material Receipt. The report then changes the status to Active for negative Stock Entry rows of purpose Material Transfer, Material Transfer for Manufacture or Send to Subcontractor.

**Evidence** [serial_no_ledger.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L122-L135) `get_data`; [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`; [serial_batch_bundle.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L29-L35) `<module>`

---

<a id="e-stk-rpt-1-259"></a>

### E-STK-RPT-1-259 · Party on a serial ledger row and columns

`report` · trigger `called-by:get_data` · applies to Serial No Ledger · confidence high

Purchase Invoice, Purchase Receipt and Subcontracting Receipt rows show the voucher's `supplier`; Sales Invoice and Delivery Note rows its `customer`; rows of any other voucher type have no party and no party type. Columns are posting date and time, voucher, company, warehouse, status, serial number, valuation rate, quantity, party type and party.

**Evidence** [serial_no_ledger.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L13-L14) `<module>`; [serial_no_ledger.py L137–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L137-L146) `get_data`; [serial_no_ledger.py L23–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L23-L96) `get_columns`; [serial_no_ledger.py L17–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L17-L20) `execute`

---
