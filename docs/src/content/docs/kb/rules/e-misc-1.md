---
title: "E-MISC: rules 001 to 120"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 1 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-001"></a>

### E-MISC-001 · Bulk Transaction Log: virtual, read-only summary record

`data-model` · trigger `client` · applies to Bulk Transaction Log · confidence high

`Bulk Transaction Log` is a virtual document type: it has no stored table of its own, it is flagged as created only by the system (`in_create`), and copying is allowed. It describes the result of a bulk create or submit run. Its list is sorted by `creation` and its title is the `date` field. It is not submittable, not a child table and not a single record; inserting it from the application does nothing because the controller's insert method is empty.

**Porting notes**

- A re-implementation can model it as a read-only view grouped by date over the detail log rows.

**Evidence** [bulk_transaction_log.json L1–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.json#L1-L85) `<module>`; [bulk_transaction_log.py L15–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L15-L31) `BulkTransactionLog`

---

<a id="e-misc-002"></a>

### E-MISC-002 · Bulk Transaction Log: fields

`data-model` · trigger `client` · applies to Bulk Transaction Log · confidence high

A `Bulk Transaction Log` shows four values, all read-only and none mandatory: `date` (Date, shown in the list and usable as a standard filter), `log_entries` (Int, shown in the list), `succeeded` (Int) and `failed` (Int). The values are computed when the record is loaded (see the controller rules of this package) and are never typed by a user.

**Evidence** [bulk_transaction_log.json L19–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.json#L19-L57) `<module>`; [bulk_transaction_log.py L24–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L24-L27) `BulkTransactionLog`

---

<a id="e-misc-003"></a>

### E-MISC-003 · Bulk Transaction Log: permissions

`permission` · trigger `client` · applies to Bulk Transaction Log · confidence high

Only the role System Manager has a permission row on `Bulk Transaction Log`. It grants create, delete, email, export, print, read, report, share and write. The controller's update and delete methods are empty, so writing or deleting a log has no effect on the underlying detail rows.

**Evidence** [bulk_transaction_log.json L68–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.json#L68-L79) `<module>`; [bulk_transaction_log.py L99–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L99-L100) `BulkTransactionLog.delete`; [bulk_transaction_log.py L96–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L96-L97) `BulkTransactionLog.db_update`

---

<a id="e-misc-004"></a>

### E-MISC-004 · Bulk Transaction Log form buttons

`automation` · trigger `client` · applies to Bulk Transaction Log · confidence high

On the `Bulk Transaction Log` form two buttons in a View group open the list of `Bulk Transaction Log Detail` filtered by the log's `date` and by `transaction_status` equal to Success or Failed respectively. A third button, to retry failed transactions, is added only when `failed` is non-zero; it calls `erpnext.utilities.bulk_transaction.retry` with the log's `date`.

**Conditions**

- The retry button is shown only when `failed` is non-zero

**Evidence** [bulk_transaction_log.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.js#L4-L35) `<module>`

---

<a id="e-misc-005"></a>

### E-MISC-005 · Bulk Transaction Log Detail: record of one converted or submitted document

`data-model` · trigger `client` · applies to Bulk Transaction Log Detail · confidence high

A `Bulk Transaction Log Detail` row records the outcome for one document in a bulk run. All fields are read-only and none is mandatory: `transaction_name` (link to a document whose type is given by `from_doctype`, indexed), `from_doctype` and `to_doctype` (links to DocType; `from_doctype` is indexed), `transaction_status` (free text), `error_description` (long text), `date` (indexed), `time`, and `retried` (integer count). `transaction_name`, `transaction_status`, `date` and `retried` appear in the list; `transaction_name`, `from_doctype` and `date` are standard filters.

**Evidence** [bulk_transaction_log_detail.json L19–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log_detail/bulk_transaction_log_detail.json#L19-L79) `<module>`; [bulk_transaction_log_detail.py L8–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log_detail/bulk_transaction_log_detail.py#L8-L27) `BulkTransactionLogDetail`

---

<a id="e-misc-006"></a>

### E-MISC-006 · Bulk Transaction Log Detail: flags and permissions

`permission` · trigger `client` · applies to Bulk Transaction Log Detail · confidence high

`Bulk Transaction Log Detail` is a stored, non-submittable document with change tracking (`track_changes`), renaming allowed and marked as created only by the system (`in_create`). The only permission row is for System Manager and grants create, delete, email, export, print, read, report, share and write. The controller adds no validation of its own, and its form script registers no handler.

**Evidence** [bulk_transaction_log_detail.json L1–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log_detail/bulk_transaction_log_detail.json#L1-L107) `<module>`; [bulk_transaction_log_detail.py L8–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log_detail/bulk_transaction_log_detail.py#L8-L27) `BulkTransactionLogDetail`; [bulk_transaction_log_detail.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log_detail/bulk_transaction_log_detail.js#L4-L8) `<module>`

---

<a id="e-misc-007"></a>

### E-MISC-007 · Code List: naming and identity

`naming` · trigger `client` · applies to Code List · confidence high

A `Code List` (a published list of codes used in e-invoicing) is named by whoever creates it: its `autoname` is prompt, so the user types the name, and renaming is allowed afterwards, as is copying (`allow_copy`). The `title` field is the display title and is shown in link fields instead of the name; searching also looks at `description`. The list is sorted by `creation`.

**Evidence** [code_list.json L1–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.json#L1-L113) `<module>`; [code_list.py L16–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L16-L33) `CodeList`

---

<a id="e-misc-008"></a>

### E-MISC-008 · Code List: fields

`data-model` · trigger `client` · applies to Code List · confidence high

A `Code List` holds `title`, `publisher` (standard filter), `version` (shown in the list), `description`, `canonical_uri` (shown in the list), `publisher_id` (standard filter), `url` (a Data field validated as a URL) and `default_common_code` (link to `Common Code`, meant to be used when no matching common code exists for a record). None of these fields is mandatory, read-only or defaulted in the definition. The document type is not submittable, is not a tree or child table and does not declare change tracking.

**Evidence** [code_list.json L23–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.json#L23-L78) `<module>`; [code_list.py L16–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L16-L33) `CodeList`

---

<a id="e-misc-009"></a>

### E-MISC-009 · Code List: permissions and linked Common Codes

`permission` · trigger `client` · applies to Code List, Common Code · confidence high

Only System Manager has a permission row on `Code List`, granting create, delete, email, export, print, read, report, share and write. The definition declares a connection to `Common Code` through the `code_list` field, so the form shows the codes that belong to the list.

**Evidence** [code_list.json L81–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.json#L81-L114) `<module>`; [code_list.py L16–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.py#L16-L33) `CodeList`

---

<a id="e-misc-010"></a>

### E-MISC-010 · Code List form: import button, delete confirmation and default-code filter

`automation` · trigger `client` · applies to Code List · confidence high

On a saved `Code List` (not a new one) the form offers a button that starts the Genericode import for that list. Deleting from the form is replaced: after checking the delete action the user must confirm a prompt that warns all associated `Common Code` documents are deleted too; on success the form is cleared and the browser goes back. The `default_common_code` picker only offers codes whose `code_list` is this list.

**Conditions**

- The import button requires `__islocal` to be false

**Edge cases**

- The cascading delete itself is performed by the server trash handler of `Code List`, not by this script

**Evidence** [code_list.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.js#L4-L41) `<module>`; [code_list.js L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list.js#L43-L49) `<module>`

---

<a id="e-misc-011"></a>

### E-MISC-011 · Genericode import: file upload step

`integration` · trigger `client` · applies to Code List, Common Code · confidence high

The Genericode import opens a file uploader that posts the file to `erpnext.edi.doctype.code_list.code_list_import.import_genericode` against document type `Code List`, passing the current list's name when started from a form and no name when started from a list view. Web links, private-or-public toggling and taking a photo are all disabled. After a successful upload the calling view is refreshed and the column selection dialog opens with the server's answer. The same entry point is a list-view button on both `Code List` and `Common Code`, and both list views hide the name column.

**Evidence** [code_list_import.js L3–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L3-L21) `<module>`; [code_list_list.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_list.js#L1-L8) `<module>`; [common_code_list.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code_list.js#L1-L8) `<module>`

---

<a id="e-misc-012"></a>

### E-MISC-012 · Genericode import: column mapping defaults

`defaulting` · trigger `client` · applies to Code List, Common Code · confidence high

The column dialog asks which file column supplies the title and which the code; both are mandatory choices among the file's columns. The title defaults to the first of `name`, `Name`, `code-name`, `scheme-name` that exists among the columns, and when none exists a hint tells the user to use the code column as title. The code column defaults to the first of `code`, `Code`, `value`. A description column choice, which may be left empty, is offered only when the file has more than 2 columns and defaults to the first of `description`, `Description`, `remark` (or their translations). For each filterable column returned by the server an optional filter-by-value choice is added.

**Evidence** [code_list_import.js L23–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L23-L95) `<module>`; [code_list_import.js L162–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L162-L164) `<module>`

---

<a id="e-misc-013"></a>

### E-MISC-013 · Genericode import: preview and submission

`integration` · trigger `client` · applies to Code List, Common Code · confidence high

The dialog previews the first 3 example values of the chosen title, code, description and filtered columns, truncating any text longer than 40 characters with an ellipsis and showing nothing for non-text values. The preview refreshes when the code, title or a filter choice changes; changing the description column alone does not refresh it. Pressing Import sends `code_list_name`, `file_name`, `code_column`, `title_column`, `description_column` and a `filters` map holding only the filter choices that have a value (keys without the `filter_` prefix) to `process_genericode_import`, closes the dialog immediately, and later reports how many common codes were created.

**Edge cases**

- The completion message reports the number of rows processed as returned by the server, which includes rows that updated an existing code

**Evidence** [code_list_import.js L109–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L109-L157) `<module>`; [code_list_import.js L166–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L166-L214) `<module>`; [code_list_import.js L216–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.js#L216-L219) `<module>`

---

<a id="e-misc-014"></a>

### E-MISC-014 · Common Code: naming

`naming` · trigger `client` · applies to Common Code · confidence high

A `Common Code` receives a random hash as its name (`autoname` hash). The `title` field is shown in link fields instead of the name, and searching uses `common_code` and `description`. The list is sorted by `creation`. The type is not submittable and does not declare change tracking.

**Evidence** [common_code.json L1–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.json#L1-L113) `<module>`; [common_code.py L15–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L15-L32) `CommonCode`

---

<a id="e-misc-015"></a>

### E-MISC-015 · Common Code: fields

`data-model` · trigger `client` · applies to Common Code · confidence high

A `Common Code` requires `code_list` (link to `Code List`, indexed), `title` (up to 300 characters) and `common_code` (up to 300 characters, indexed). It also has `applies_to` (a child table of dynamic links naming the records the code maps to), `description` (small text, shown in the list), `additional_data` (read-only code block that keeps raw source data) and `canonical_uri`, whose value is fetched from the parent list as `code_list.canonical_uri`.

**Evidence** [common_code.json L20–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.json#L20-L82) `<module>`; [common_code.py L15–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L15-L32) `CommonCode`

---

<a id="e-misc-016"></a>

### E-MISC-016 · Common Code: permissions and connection to lists

`permission` · trigger `client` · applies to Common Code · confidence high

Only System Manager has a permission row on `Common Code`, granting create, delete, email, export, print, read, report, share and write. Its form script registers no handler.

**Evidence** [common_code.json L94–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.json#L94-L105) `<module>`; [common_code.py L15–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.py#L15-L32) `CommonCode`; [common_code.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/common_code/common_code.js#L4-L8) `<module>`

---

<a id="e-misc-017"></a>

### E-MISC-017 · Import Supplier Invoice: fields

`data-model` · trigger `client` · applies to Import Supplier Invoice · confidence high

An `Import Supplier Invoice` record requires `company`, `item_code` (the item used on the imported lines), `supplier_group`, `tax_account`, `invoice_series` (a selection whose only option is ACC-PINV-.YYYY.-) and `default_buying_price_list`. `zip_file` holds the uploaded archive and is not mandatory. `status` is a read-only Data field. A button `import_invoices` runs the method `process_file_data`, and its help text says to attach the zip file first and to look in the Error Log for processing errors. The upload section is shown only after the record has been saved (`__islocal` false). The type is not submittable and tracks changes.

**Evidence** [import_supplier_invoice.json L21–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.json#L21-L94) `<module>`; [import_supplier_invoice.py L24–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L24-L51) `ImportSupplierInvoice`

---

<a id="e-misc-018"></a>

### E-MISC-018 · Import Supplier Invoice: module constant for return document types

`data-model` · trigger `called-by:ImportSupplierInvoice.import_zip_file` · applies to Import Supplier Invoice, Purchase Invoice · confidence high

The importer treats the Italian e-invoice document type codes TD04 (credit note) and TD08 (simplified credit note) as returns; they are held in the module constant `RETURN_DOCUMENT_TYPES`. Every other document type code is not a member of this return set.

**Evidence** [import_supplier_invoice.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L20-L21) `<module>`

---

<a id="e-misc-019"></a>

### E-MISC-019 · Import Supplier Invoice form: account and price-list filters

`validation` · trigger `client` · applies to Import Supplier Invoice · confidence high

The `tax_account` picker only lists accounts with `account_type` Tax belonging to the record's company. The `default_buying_price_list` picker only lists price lists whose currency equals the company's default currency. Both restrictions exist only in the browser.

**Conditions**

- A company has been chosen on the record

**Edge cases**

- A record saved through the API is not checked against either filter by this script

**Evidence** [import_supplier_invoice.js L13–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.js#L13-L30) `<module>`

---

<a id="e-misc-020"></a>

### E-MISC-020 · Import Supplier Invoice form: progress display and locking by status

`state` · trigger `client` · applies to Import Supplier Invoice · confidence high

The form listens for the realtime event `import_invoice_update` and shows a progress bar computed as `count` divided by `total` times 100, hiding it 1500 milliseconds after `count` reaches `total`. When `status` is File Import Completed or Processing File Data, the whole form is made read-only and the `import_invoices` button is hidden; for any other status the button is shown.

**Formula**

percent shown = count / total * 100

**Evidence** [import_supplier_invoice.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.js#L4-L12) `<module>`; [import_supplier_invoice.js L32–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.js#L32-L43) `<module>`

---

<a id="e-misc-021"></a>

### E-MISC-021 · Lower Deduction Certificate: naming

`naming` · trigger `client` · applies to Lower Deduction Certificate · confidence high

A `Lower Deduction Certificate` (a certificate that lets the company withhold less tax from a supplier) takes its name from `certificate_no` (`autoname` is field:certificate_no), so the certificate number is mandatory and unique across all certificates. The list is sorted by `creation`.

**Evidence** [lower_deduction_certificate.json L3–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.json#L3-L38) `<module>`; [lower_deduction_certificate.py L24–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L24-L50) `LowerDeductionCertificate`

---

<a id="e-misc-022"></a>

### E-MISC-022 · Lower Deduction Certificate: fields

`data-model` · trigger `client` · applies to Lower Deduction Certificate · confidence high

A `Lower Deduction Certificate` requires `supplier`, `pan_no` (fetched from `supplier.pan` only when the field is empty), `valid_from`, `valid_upto`, `rate` (a Percent, the TDS rate stated on the certificate), `certificate_limit` (Currency), `fiscal_year` (link to `Fiscal Year`), `tax_withholding_category`, `company` and `certificate_no`. The type is not submittable and tracks changes; no field is read-only or conditionally shown in the definition.

**Edge cases**

- The server controller can overwrite `pan_no` from the supplier tax id and can block changes once the certificate is used; see the controller rules

**Evidence** [lower_deduction_certificate.json L31–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.json#L31-L136) `<module>`; [lower_deduction_certificate.py L24–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L24-L50) `LowerDeductionCertificate`

---

<a id="e-misc-023"></a>

### E-MISC-023 · Lower Deduction Certificate: fields frozen after use (constant)

`data-model` · trigger `validate` · applies to Lower Deduction Certificate · confidence high

The module constant `FIELDS_FIXED_AFTER_USE` lists the fields of a certificate that are protected once it has been used: `company`, `supplier`, `tax_withholding_category`, `pan_no`, `rate`, `valid_from` and `valid_upto`. The limit amount, fiscal year and certificate number are not in the list.

**Evidence** [lower_deduction_certificate.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L13-L21) `<module>`

---

<a id="e-misc-024"></a>

### E-MISC-024 · Lower Deduction Certificate: permissions

`permission` · trigger `client` · applies to Lower Deduction Certificate · confidence high

The roles System Manager, Accounts Manager and Accounts User each hold the same permissions on `Lower Deduction Certificate`: create, delete, email, export, print, read, report, share and write. No other role has a permission row, and the form script registers no handler.

**Evidence** [lower_deduction_certificate.json L148–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.json#L148-L183) `<module>`; [lower_deduction_certificate.py L24–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L24-L50) `LowerDeductionCertificate`; [lower_deduction_certificate.js L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.js#L4-L7) `<module>`

---

<a id="e-misc-025"></a>

### E-MISC-025 · Plaid Settings: single settings record and fields

`data-model` · trigger `client` · applies to Plaid Settings · confidence high

`Plaid Settings` is a single settings record with change tracking. Its fields are `enabled` (Check, default 0), `automatic_sync` (Check, default 0, labelled as synchronising all accounts every hour, shown only when `enabled`), `plaid_client_id` (Data), `plaid_secret` (stored as a password), `plaid_env` (a selection of sandbox, development or production, with no default in the definition) and `enable_european_access` (Check, default 0). The section holding the connection details is shown only when `enabled`. The definition itself marks none of the credentials as mandatory.

**Evidence** [plaid_settings.json L19–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.json#L19-L94) `<module>`; [plaid_settings.py L17–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L17-L38) `PlaidSettings`

---

<a id="e-misc-026"></a>

### E-MISC-026 · Plaid Settings: permissions

`permission` · trigger `client` · applies to Plaid Settings · confidence high

Only System Manager has a permission row on `Plaid Settings`; it grants create, delete, email, print, read, share and write (no report or export right).

**Evidence** [plaid_settings.json L80–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.json#L80-L89) `<module>`; [plaid_settings.py L17–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L17-L38) `PlaidSettings`

---

<a id="e-misc-027"></a>

### E-MISC-027 · Plaid Settings form: mandatory credentials when enabled

`validation` · trigger `client` · applies to Plaid Settings · confidence high

When the user toggles `enabled` on the form, `plaid_client_id`, `plaid_secret` and `plaid_env` become required if it is ticked and optional if it is cleared. This requirement is applied only in the browser and only when the checkbox changes; merely loading a saved form does not reapply it.

**Evidence** [plaid_settings.js L7–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.js#L7-L11) `<module>`

---

<a id="e-misc-028"></a>

### E-MISC-028 · Plaid Settings form: link, reset and sync buttons

`automation` · trigger `client` · applies to Plaid Settings · confidence high

When `enabled` is set, the form shows three buttons. Link a new bank account and Reset Plaid Link both start the same Plaid Link flow. Sync Now calls `enqueue_synchronization` with the screen frozen and then tells the user the synchronisation started in the background and that new records will appear in the `Bank Transaction` list.

**Conditions**

- `enabled` is ticked

**Evidence** [plaid_settings.js L13–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.js#L13-L52) `<module>`

---

<a id="e-misc-029"></a>

### E-MISC-029 · Plaid Link: token retrieval and script loading

`integration` · trigger `client` · applies to Plaid Settings · confidence high

The Plaid Link flow requests the `transactions` product, uses the environment chosen in `plaid_env` and the site name as client name, and obtains a link token by calling `get_link_token` on the settings record. If no token is returned it stops with an error that points the user to the Error Log. It then loads Plaid's hosted script from cdn.plaid.com (only once per page: an existing script tag is reused) and opens the link window; a load error shows a message about failing to reach Plaid's authentication server.

**Refused when**

- No link token could be retrieved, so the user is told to check the Error Log
- The Plaid script fails to load or abort fires, and the user is told there was an issue connecting to Plaid

**Evidence** [plaid_settings.js L55–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.js#L55-L109) `<module>`; [plaid_settings.js L111–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.js#L111-L129) `<module>`

---

<a id="e-misc-030"></a>

### E-MISC-030 · Plaid Link: saving the institution and accounts after success

`integration` · trigger `client` · applies to Bank, Bank Account · confidence high

After the user finishes Plaid Link, the form asks for a `company` (mandatory). It then calls `add_institution` with the token and response, then `add_bank_accounts` with the response, the returned bank and the chosen company, and finally shows that bank accounts were added. The call to `add_bank_accounts` is started but not returned into the chain, so the success alert can appear before or regardless of whether the accounts were actually created.

**Porting notes**

- A re-implementation should wait for account creation to finish before reporting success

**Evidence** [plaid_settings.js L131–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.js#L131-L169) `<module>`

---

<a id="e-misc-031"></a>

### E-MISC-031 · Portal User: child table linking a portal login

`data-model` · trigger `client` · applies to Portal User, Customer, Supplier · confidence high

`Portal User` is a child table with a single mandatory, indexed field `user` (link to `User`), shown in the list. Renaming is allowed. It has no controller logic of its own and no permission rows; access follows the parent document.

**Evidence** [portal_user.json L1–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/portal_user/portal_user.json#L1-L34) `<module>`; [portal_user.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/portal_user/portal_user.py#L8-L23) `PortalUser`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-032"></a>

### E-MISC-032 · Rename Tool: single tool record and fields

`data-model` · trigger `client` · applies to Rename Tool · confidence high

`Rename Tool` is a single record used only to start bulk renames; the toolbar is hidden and it keeps at most 1 attachment. `select_doctype` is a link to DocType restricted to document types that allow renaming and whose module is not Core. `file_to_rename` is an attachment meant to be a comma-separated file with two columns, old name and new name. `rename_log` is a display area. None of the fields is mandatory in the definition.

**Evidence** [rename_tool.json L12–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.json#L12-L53) `<module>`; [rename_tool.py L16–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L16-L29) `RenameTool`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-033"></a>

### E-MISC-033 · Rename Tool: permissions

`permission` · trigger `client` · applies to Rename Tool · confidence high

Only System Manager has a permission row on `Rename Tool`, granting create, read, share and write.

**Evidence** [rename_tool.json L44–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.json#L44-L50) `<module>`; [rename_tool.py L16–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L16-L29) `RenameTool`

---

<a id="e-misc-034"></a>

### E-MISC-034 · Rename Tool form: upload and rename action

`automation` · trigger `client` · applies to Rename Tool · confidence high

The Rename Tool form disables saving, restricts the file picker to .csv files and replaces the primary action with Rename. Rename calls `rename_tool.upload` with `select_doctype` and `file_to_rename` while the screen is frozen. On success it says the rename jobs were enqueued and clears both fields; on failure it says they were not enqueued and leaves the fields as they are. In both cases the job overview is redrawn.

**Evidence** [rename_tool.js L5–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.js#L5-L50) `<module>`

---

<a id="e-misc-035"></a>

### E-MISC-035 · Rename Tool form: background job overview

`report` · trigger `client` · applies to Rename Tool · confidence high

The form shows counts of bulk rename background jobs by status. It reads the `RQ Job` list filtered to the statuses started, queued, finished and failed, counts only jobs whose name is the `rename_rows` method of the rename tool, and links each count to the job list on the long queue with the matching status. The list call passes no limit, so only the default page of jobs is counted.

**Edge cases**

- Jobs on any other method are ignored

**Evidence** [rename_tool.js L52–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.js#L52-L80) `<module>`

---

<a id="e-misc-036"></a>

### E-MISC-036 · South Africa VAT Settings: naming and fields

`data-model` · trigger `client` · applies to South Africa VAT Settings · confidence high

`South Africa VAT Settings` holds the VAT accounts reported in the South Africa VAT audit report. There is one record per company: it is named after `company` (`autoname` field:company), and `company` is mandatory and unique. The second field, the mandatory child table `vat_accounts`, lists rows of `South Africa VAT Account`. The record supports quick entry and tracks changes.

**Evidence** [south_africa_vat_settings.json L3–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.json#L3-L78) `<module>`; [south_africa_vat_settings.py L11–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L11-L31) `SouthAfricaVATSettings`

---

<a id="e-misc-037"></a>

### E-MISC-037 · South Africa VAT Settings: permissions

`permission` · trigger `client` · applies to South Africa VAT Settings · confidence high

Accounts Manager and Accounts User may create, delete, email, export, print, read, report, share and write `South Africa VAT Settings`. The Auditor role may only email, export, print, read, report and share. No System Manager row is declared.

**Evidence** [south_africa_vat_settings.json L40–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.json#L40-L72) `<module>`; [south_africa_vat_settings.py L11–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L11-L31) `SouthAfricaVATSettings`

---

<a id="e-misc-038"></a>

### E-MISC-038 · South Africa VAT Settings form: company and account filters

`validation` · trigger `client` · applies to South Africa VAT Settings · confidence high

The `company` picker lists only companies whose `country` is South Africa. In the `vat_accounts` table the `account` picker lists only non-group accounts (`is_group` 0) with `account_type` Tax that belong to the chosen company. The Tax account type restriction is enforced only here, not by the server controller.

**Refused when**

- Saving on the server is refused when an account in `vat_accounts` belongs to a company other than the `company` of the settings record; the user is told the row and account that do not belong to the company.
- Saving on the server is refused when an account in `vat_accounts` is a group account (`is_group` set); the user is told the row and account are a group.

**Evidence** [south_africa_vat_settings.js L5–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.js#L5-L22) `<module>`; [south_africa_vat_settings.py L57–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.py#L57-L66) `SouthAfricaVATSettings.validate_account`

---

<a id="e-misc-039"></a>

### E-MISC-039 · UAE VAT Account: child row

`data-model` · trigger `client` · applies to UAE VAT Account, UAE VAT Settings · confidence high

`UAE VAT Account` is a child table with one field, `account` (link to `Account`), which can be edited in quick entry and is shown in the list and preview. The definition does not mark it mandatory; the parent `UAE VAT Settings` controller refuses a row without an account. The row name is derived from the account (`autoname` account).

**Refused when**

- Saving the parent settings is refused when a row has no `account`; the user is told the account is mandatory on that row.
- Saving the parent settings is refused when the same account appears in more than one row; the user is told the row and account added twice.

**Evidence** [uae_vat_account.json L3–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_account/uae_vat_account.json#L3-L35) `<module>`; [uae_vat_settings.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L34-L43) `UAEVATSettings.validate_accounts`

---

<a id="e-misc-040"></a>

### E-MISC-040 · UAE VAT Settings: naming, fields and permissions

`data-model` · trigger `client` · applies to UAE VAT Settings · confidence high

`UAE VAT Settings` exists once per company: it is named after `company` (`autoname` field:company), with `company` mandatory and unique, and holds the mandatory child table `uae_vat_accounts` of `UAE VAT Account` rows. It supports quick entry and tracks changes. The definition declares no permission rows.

**Evidence** [uae_vat_settings.json L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.json#L1-L44) `<module>`; [uae_vat_settings.py L11–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L11-L28) `UAEVATSettings`

---

<a id="e-misc-041"></a>

### E-MISC-041 · UAE VAT Settings form: account filter

`validation` · trigger `client` · applies to UAE VAT Settings · confidence high

In the `uae_vat_accounts` table the `account` picker lists only accounts of the record's `company`. It does not restrict by account type or exclude group accounts in the browser; the server refuses group accounts.

**Refused when**

- Saving on the server is refused when the row account belongs to a company other than the `company` of the settings record; the user is told the row and account that do not belong to the company.
- Saving on the server is refused when the row account is a group account (`is_group` set); the user is told the row and account are a group.

**Evidence** [uae_vat_settings.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.js#L4-L14) `<module>`; [uae_vat_settings.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L45-L54) `UAEVATSettings.validate_account`

---

<a id="e-misc-042"></a>

### E-MISC-042 · Video: naming and fields

`data-model` · trigger `client` · applies to Video · confidence high

A `Video` is named after its `title` (`autoname` field:title), so the title is mandatory and unique; import and renaming are allowed and `image` serves as the record image. Also mandatory are `provider` (YouTube or Vimeo), `url` and `description`. `publish_date` and `duration` are optional. `image` is hidden and not copied to duplicates, and `youtube_video_id` is hidden and read-only.

**Evidence** [video.json L3–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.json#L3-L133) `<module>`; [video.py L19–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L19-L45) `Video`

---

<a id="e-misc-043"></a>

### E-MISC-043 · Video: statistics fields

`data-model` · trigger `client` · applies to Video · confidence high

`like_count`, `view_count`, `dislike_count` and `comment_count` are read-only Float fields that are not copied when a video is duplicated. The statistics section is declared to show only when `provider` is YouTube.

**Evidence** [video.json L77–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.json#L77-L123) `<module>`; [video.py L19–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L19-L45) `Video`

---

<a id="e-misc-044"></a>

### E-MISC-044 · Video: permissions

`permission` · trigger `client` · applies to Video · confidence high

A Desk User may create, delete, email, export, print, read, report, share and write `Video` records, but only the ones they own (`if_owner`). System Manager holds the same rights on all records.

**Evidence** [video.json L141–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.json#L141-L165) `<module>`; [video.py L19–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L19-L45) `Video`

---

<a id="e-misc-045"></a>

### E-MISC-045 · Video module: recognised YouTube hosts and id pattern

`validation` · trigger `validate` · applies to Video · confidence high

The video controller treats only `youtube.com`, `youtu.be` and `youtube-nocookie.com` (the constant `YOUTUBE_DOMAINS`) as YouTube hosts. A YouTube video identifier is exactly 11 characters drawn from letters, digits, underscore and hyphen. A host name may contain only lower-case letters, digits, dot and hyphen.

**Evidence** [video.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.py#L14-L16) `<module>`

---

<a id="e-misc-046"></a>

### E-MISC-046 · Video form: watch button

`automation` · trigger `client` · applies to Video · confidence high

The form offers a Watch Video button. For a provider other than YouTube it opens the `url` in a new tab with no opener, but only when it parses as an http or https address. For YouTube it plays the `youtube_video_id` if present, otherwise the `url` when that is a valid URL (an unsaved video has no id yet). In every other case the user is told the video URL is invalid.

**Refused when**

- A non-YouTube video whose URL is not a parseable http or https address cannot be opened
- A YouTube video with neither a video id nor a valid URL cannot be played

**Evidence** [video.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.js#L4-L19) `<module>`; [video.js L30–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.js#L30-L42) `<module>`

---

<a id="e-misc-047"></a>

### E-MISC-047 · Video form: statistics section visibility and list menu

`state` · trigger `client` · applies to Video, Video Settings · confidence high

For a YouTube video the form reads `enable_youtube_tracking` from `Video Settings` and shows the statistics section only when it is enabled. The `Video` list view adds a menu entry that opens `Video Settings`.

**Evidence** [video.js L21–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video.js#L21-L27) `<module>`; [video_list.js L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video/video_list.js#L1-L7) `<module>`

---

<a id="e-misc-048"></a>

### E-MISC-048 · Video Settings: fields

`data-model` · trigger `client` · applies to Video Settings · confidence high

`Video Settings` is a single settings record with change tracking and quick entry. `enable_youtube_tracking` defaults to 0. `api_key` and `frequency` are shown and mandatory only when tracking is enabled; `frequency` is one of 1 hr (the default), 6 hrs or Daily. `last_youtube_update` is a hidden read-only timestamp.

**Evidence** [video_settings.json L14–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.json#L14-L69) `<module>`; [video_settings.py L10–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L10-L28) `VideoSettings`

---

<a id="e-misc-049"></a>

### E-MISC-049 · Video Settings: permissions

`permission` · trigger `client` · applies to Video Settings · confidence high

Only System Manager has a permission row on `Video Settings`; it grants create, delete, email, print, read, share and write. The form script registers no handler.

**Evidence** [video_settings.json L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.json#L54-L63) `<module>`; [video_settings.py L10–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.py#L10-L28) `VideoSettings`; [video_settings.js L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/video_settings/video_settings.js#L4-L7) `<module>`

---

<a id="e-misc-050"></a>

### E-MISC-050 · Website Attribute: child row

`data-model` · trigger `client` · applies to Website Attribute · confidence high

`Website Attribute` is a child table with one mandatory field, `attribute` (link to `Item Attribute`), shown in the list; it supports quick entry and tracks changes. It has no controller logic and no permission rows.

**Evidence** [website_attribute.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/doctype/website_attribute/website_attribute.json#L1-L33) `<module>`; [website_attribute.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/doctype/website_attribute/website_attribute.py#L8-L23) `WebsiteAttribute`

---

<a id="e-misc-051"></a>

### E-MISC-051 · Website Filter Field: child row

`data-model` · trigger `client` · applies to Website Filter Field · confidence high

`Website Filter Field` is a child table with one optional autocomplete field, `fieldname`, shown in the list; it supports quick entry and tracks changes. It has no controller logic and no permission rows; the values offered by the autocomplete are not defined by this document type.

**Evidence** [website_filter_field.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/doctype/website_filter_field/website_filter_field.json#L1-L31) `<module>`; [website_filter_field.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/portal/doctype/website_filter_field/website_filter_field.py#L8-L23) `WebsiteFilterField`

---

<a id="e-misc-052"></a>

### E-MISC-052 · Electronic Invoice Register: filters and export button

`report` · trigger `report:Electronic Invoice Register` · applies to Sales Invoice · confidence high

The Electronic Invoice Register filters by `from_date` (default one month before today), `to_date` (default today), optional `customer` and a mandatory `company` (default the user's company). An Export E-Invoices button refuses with a message when the report has no rows; otherwise it opens `erpnext.regional.italy.utils.export_invoices` in a new window with the current filter values as JSON in the query string, and asks the user to enable pop-ups if the window is blocked.

**Refused when**

- There is no data to export
- The browser blocked the pop-up window

**Evidence** [electronic_invoice_register.js L4–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.js#L4-L55) `<module>`

---

<a id="e-misc-053"></a>

### E-MISC-053 · IRS 1099 report filters

`report` · trigger `report:IRS 1099` · applies to Supplier · confidence high

The IRS 1099 report requires `company` (default the user's company) and `fiscal_year` (default the fiscal year containing today); `supplier_group` is optional and empty by default.

**Evidence** [irs_1099.js L4–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.js#L4-L34) `<module>`

---

<a id="e-misc-054"></a>

### E-MISC-054 · UAE VAT 201 report filters and bold section rows

`report` · trigger `report:UAE VAT 201` · applies to Sales Invoice, Purchase Invoice · confidence high

The UAE VAT 201 report requires `company` (only companies whose country is United Arab Emirates are offered; default the user's company), `from_date` (default 3 months before today) and `to_date` (default today). The cell whose text equals the row's `legend` is shown in bold when that legend is one of the two section headings, for sales and other outputs or for expenses and other inputs.

**Evidence** [uae_vat_201.js L4–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.js#L4-L48) `<module>`

---

<a id="e-misc-055"></a>

### E-MISC-055 · VAT Audit Report filters

`report` · trigger `report:VAT Audit Report` · applies to Sales Invoice, Purchase Invoice · confidence high

The VAT Audit Report requires `company` (only South African companies are offered; default the user's company), `from_date` (default 2 months before today) and `to_date` (default today).

**Evidence** [vat_audit_report.js L4–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.js#L4-L37) `<module>`

---

<a id="e-misc-056"></a>

### E-MISC-056 · YouTube Interactions report filters

`report` · trigger `report:YouTube Interactions` · applies to Video · confidence high

The YouTube Interactions report has two optional filters: `from_date`, defaulting to 12 months before today, and `to_date`, defaulting to today.

**Evidence** [youtube_interactions.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/report/youtube_interactions/youtube_interactions.js#L4-L19) `<module>`

---

<a id="e-misc-057"></a>

### E-MISC-057 · Portal product search: paged loading

`report` · trigger `client` · applies to Item · confidence high

The product search page loads results through `product_search.get_product_list` with the current `start`, `search` and `product_group`, appending each returned block to the result table and advancing `start` by the number received. When fewer than 10 rows come back the More button is replaced by a message; otherwise it stays visible. The script raises an error if `start` was not initialised. The empty-result branch tests a jQuery object that always exists, so the no-products message is in practice never shown and the nothing-more message appears instead.

**Refused when**

- The product list is loaded before `start` has been initialised

**Edge cases**

- The click handler on the More button is bound again on every call, so repeated loads can fire multiple requests

**Evidence** [product_list.js L4–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/includes/product_list.js#L4-L53) `<module>`

---

<a id="e-misc-058"></a>

### E-MISC-058 · Supplier portal RFQ page: client calculation of quoted amounts

`calculation` · trigger `client` · applies to Request for Quotation, Supplier Quotation · confidence high

On the supplier's request-for-quotation page the supplier types a quantity and a rate per line. A blank or unparsable entry counts as 0. The line amount is rate times quantity, and the grand total is the sum of all line amounts; both are shown with 2 decimals in the document's number format, as are the edited quantity and rate. Changes are written into the in-page copy of the document (`doc`), which also takes `supplier`, `currency`, `number_format`, `buying_price_list` and the typed terms. No rounding is applied to the stored values and no taxes are computed.

**Edge cases**

- The grand total display is only refreshed while iterating the lines after a quantity or rate change

**Formula**

amount = rate * qty; grand_total = sum(amount)

**Evidence** [rfq.js L6–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/includes/rfq.js#L6-L72) `<module>`

---

<a id="e-misc-059"></a>

### E-MISC-059 · Supplier portal RFQ page: submit creates a supplier quotation

`automation` · trigger `client` · applies to Request for Quotation, Supplier Quotation · confidence high

Pressing the submit button posts the whole in-page document to `request_for_quotation.create_supplier_quotation`. When the server returns a quotation name, the button is hidden and the browser moves to that supplier quotation's page; when it returns nothing, the page stays as it is. Clicking a listed quotation opens its page under /quotations.

**Evidence** [rfq.js L74–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/includes/rfq.js#L74-L100) `<module>`

---

<a id="e-misc-060"></a>

### E-MISC-060 · Project portal page: task and issue status toggles

`report` · trigger `client` · applies to Project, Task, Issue · confidence high

On the customer-facing project page the Open/Completed switches for tasks and issues reload that list with the other status through the server method that returns the task or issue list, passing the `project` from the URL and `item_status`; the button label and its `data-status` attribute flip accordingly. If the server returns no message, the More button is hidden and a short notice is written, but both are immediately overwritten by the following lines that redisplay the content and the button.

**Evidence** [projects.js L2–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L2-L18) `<module>`; [projects.js L41–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L41-L67) `<module>`

---

<a id="e-misc-061"></a>

### E-MISC-061 · Project portal page: load more and file sizes

`report` · trigger `client` · applies to Project, Task, Issue, Timesheet · confidence high

More buttons for tasks, issues, time logs and timeline entries fetch the next rows through the matching `get_..._html` method, passing `project`, an offset `start` and, for tasks and issues, the status taken from the bold filter button (completed or open). The offset starts at 10, is shared by all four lists and grows by 10 after each response, so loading one list shifts the offset used by the others. When nothing comes back the More button is hidden. File sizes on the page are reformatted into readable units.

**Edge cases**

- The server returns up to 100 tasks per page (`limit_page_length`), so loading more tasks from offset 10 repeats tasks already shown.
- The script builds method names for the issue, timelog and timeline lists, while the project page module defines only `get_task_html` and `get_timesheet_html` for loading rows.

**Porting notes**

- Keep a separate offset per list instead of the shared one

**Open questions**

- Whether these script handlers match elements of the current page template was not established.

**Evidence** [projects.js L20–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L20-L39) `<module>`; [projects.js L69–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L69-L95) `<module>`; [projects.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L49-L51) `get_tasks`; [projects.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L62-L75) `get_task_html`; [projects.py L103–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L103-L104) `get_timesheet_html`

---

<a id="e-misc-062"></a>

### E-MISC-062 · Project portal page: unused close-item helper

`data-model` · trigger `client` · applies to Task, Issue · confidence medium

The page script defines a helper that would post to `projects.set_` plus the item type plus `_status` with `project` and `item_name`, but nothing in the script calls it.

**Open questions**

- Whether a template calls this helper is not visible here; it is declared inside a closure, so markup cannot reach it

**Evidence** [projects.js L97–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L97-L116) `<module>`

---

<a id="e-misc-063"></a>

### E-MISC-063 · Company currency resolution on forms

`defaulting` · trigger `client` · applies to all transactions · confidence high

The browser resolves a company's currency from the company's `default_currency`, falling back to the system default currency when the company has none or no company is known; when no company is passed, the current form's `company` is used. The list of presentation currencies offered to reports is every currency record loaded at boot, preceded by a blank entry.

**Evidence** [utils.js L8–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L8-L20) `<module>`

---

<a id="e-misc-064"></a>

### E-MISC-064 · Hiding serial and batch fields when disabled for the user

`state` · trigger `client` · applies to Stock Entry, Purchase Receipt, Purchase Invoice, Stock Reconciliation, Subcontracting Receipt, Sales Invoice, Delivery Note, Pick List, Asset Capitalization · confidence high

Nothing is changed unless the user default `enable_serial_and_batch_no_for_item`, read as an integer, is 0; an unset value also reads as 0, so the fields are then hidden. In that case `serial_and_batch_bundle`, `use_serial_batch_fields`, `serial_no` and `batch_no` are hidden and removed from the list view of the item table, each only when that table has the field. Stock Entry, Purchase Receipt, Purchase Invoice, Stock Reconciliation and Subcontracting Receipt also hide `add_serial_batch_bundle`; Stock Reconciliation also hides `reconcile_all_serial_batch`; Sales Invoice, Delivery Note and Pick List also hide `pick_serial_and_batch`; Purchase Receipt, Purchase Invoice and Subcontracting Receipt also hide `add_serial_batch_for_rejected_qty`, `rejected_serial_and_batch_bundle` and `rejected_serial_no`. The child table is `items`, except `locations` for Pick List and `stock_items` for Asset Capitalization. Subcontracting Receipt applies the same hiding to `supplied_items`, except for the three rejected fields.

**Conditions**

- User default `enable_serial_and_batch_no_for_item` is 0 or unset
- The `serial_no` field of the item table is not already marked hidden

**Evidence** [utils.js L22–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L22-L56) `<module>`; [utils.js L58–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L58-L110) `<module>`

---

<a id="e-misc-065"></a>

### E-MISC-065 · Naming series visibility and single-company hiding

`defaulting` · trigger `client` · applies to all transactions · confidence high

On a form whose naming rule is the Naming Series field, `naming_series` is shown only while the document is new. If the site knows exactly one company, an empty `company` field is set to it and the field is hidden; otherwise, when a last selected company is remembered, an empty `company` is filled with that one and the field stays visible.

**Evidence** [utils.js L113–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L133) `<module>`

---

<a id="e-misc-066"></a>

### E-MISC-066 · Client checks for perpetual inventory and stale exchange rates

`defaulting` · trigger `client` · applies to all transactions · confidence high

Perpetual inventory is considered enabled for a company when the company's `enable_perpetual_inventory` flag is set; with no company or no loaded company record the check gives no value. Stale exchange rates are allowed when the system default `allow_stale` is set.

**Evidence** [utils.js L135–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L146) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-067"></a>

### E-MISC-067 · Route to an adjustment journal entry

`automation` · trigger `client` · applies to Journal Entry · confidence high

A helper creates a new unsaved `Journal Entry` with one row per supplied account, copying `account`, `debit_in_account_currency` and `credit_in_account_currency` and leaving `party_type` blank, then opens it. A second helper opens the `Repost Item Valuation` list with the given filters.

**Evidence** [utils.js L152–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L152-L171) `<module>`

---

<a id="e-misc-068"></a>

### E-MISC-068 · Party dashboard indicators for billing and balance

`report` · trigger `client` · applies to Customer, Supplier · confidence high

When the party form arrives with `dashboard_info`, it shows dashboard figures from it. With more than one entry, one block per company is drawn with annual billing (`billing_this_year`), the balance (`balance_amount`) and, when non-zero, loyalty points. With exactly one entry it shows Annual Billing, the balance and non-zero loyalty points as separate indicators. In both layouts the balance is labelled total advance paid or total advance received when `balance_label` says so and total unpaid otherwise; it is green when `balance_label` is not Total Unpaid, and for Total Unpaid it is orange when the balance is non-zero and green when zero. Amounts are formatted in the currency carried by each entry. With no entry nothing is shown.

**Evidence** [utils.js L174–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L174-L213) `<module>`; [utils.js L242–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L242-L284) `<module>`

---

<a id="e-misc-069"></a>

### E-MISC-069 · Serial and batch numbers shortcut on submitted documents

`report` · trigger `client` · applies to all transactions · confidence high

On a submitted document (`docstatus` 1) that has items carrying a `serial_and_batch_bundle`, a View button opens the Serial and Batch Summary report filtered by voucher type, voucher number, company and with both dates equal to the posting date, or the transaction date when there is no posting date.

**Conditions**

- The document is submitted and has at least one item with a bundle

**Evidence** [utils.js L216–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L216-L240) `<module>`

---

<a id="e-misc-070"></a>

### E-MISC-070 · Grid value copy and override helpers

`defaulting` · trigger `client` · applies to all transactions · confidence high

Copying a value to all rows takes the edited row's value for a field, only when it is truthy, and writes it into every row of the table whose own value for that field is falsy; a numeric zero therefore is never copied and is overwritten in target rows. Overriding from the parent writes the parent document's `parent_fieldname` value into the field on every row, replacing existing values, but only when the parent value is truthy. The party name field for a party type is `customer_name`, `supplier_name`, `employee_name` or `member_name` for Customer, Supplier, Employee and Member; other party types have none.

**Evidence** [utils.js L288–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L288-L307) `<module>`; [utils.js L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L479-L486) `<module>`

---

<a id="e-misc-071"></a>

### E-MISC-071 · Report filters for accounting and inventory dimensions

`report` · trigger `client` · applies to reports · confidence high

Reports add one multi-select filter per accounting dimension the user may see (from `get_dimensions_for_user`) at a given position, unless a filter with that field name already exists. For inventory dimensions (from `get_inventory_dimensions`) a missing filter is inserted and an existing one is converted to a multi-select; in the Stock Balance report a newly inserted dimension filter is shown only when `show_dimension_wise_stock` is 1. Choices are limited by the site's link-results limit, default 10.

**Evidence** [utils.js L332–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L332-L392) `<module>`; [utils.js L541–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L541-L544) `<module>`

---

<a id="e-misc-072"></a>

### E-MISC-072 · Terms, bank account, auto repeat and quick-entry shortcuts

`automation` · trigger `client` · applies to all transactions · confidence high

Client helpers fetch a terms template's text through `get_terms_and_conditions` with the document as context (only when a template name is given), open a new `Bank Account` pre-filled with `party_type` and `party`, turn a document into an auto repeat schedule through `make_auto_repeat` and open it, and open a quick-entry dialog for any document type with preset field values.

**Evidence** [utils.js L309–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L309-L330) `<module>`; [utils.js L394–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L394-L406) `<module>`; [utils.js L488–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L488-L497) `<module>`

---

<a id="e-misc-073"></a>

### E-MISC-073 · Removing an empty first item row

`defaulting` · trigger `client` · applies to all transactions · confidence high

The first row of a child table counts as empty when the table has at least one row and that first row has no `item_code`; an empty table does not count. The removal helper then replaces the document's table with the rows after the first one. It returns the original array, which after the removal holds only the discarded blank row, so callers must not treat the return value as the remaining rows.

**Evidence** [utils.js L407–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L407-L431) `<module>`

---

<a id="e-misc-074"></a>

### E-MISC-074 · Tree view defaults respect user permissions

`permission` · trigger `client` · applies to Account, Cost Center · confidence high

The options offered for a tree filter such as company are the user's permitted records of that type when user permissions exist, otherwise all loaded records sorted by name, with duplicates removed. The default is the user's default value when it is among the options, else the first option. Tree nodes that are disabled get a Disabled badge and greyed label.

**Evidence** [utils.js L440–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L440-L477) `<module>`

---

<a id="e-misc-075"></a>

### E-MISC-075 · Warning when the payments application is missing

`integration` · trigger `client` · applies to Payment Gateway Account, Subscription Plan · confidence high

The Payment Gateway Account form on refresh, and the Subscription Plan form when its `subscription_plan` field changes, check the installed apps listed at boot: when versions are listed and `payments` is absent, the user is shown a message asking to install the payments app from the marketplace or GitHub. It is only a warning and blocks nothing. On the Payment Gateway Account form, refresh also makes `payment_gateway` read-only once the record has been saved.

**Evidence** [utils.js L499–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L499-L510) `<module>`; [payment_gateway_account.js L5–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.js#L5-L10) `<module>`; [subscription_plan.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.js#L4-L8) `<module>`

---

<a id="e-misc-076"></a>

### E-MISC-076 · Serial and batch bundle selection writes quantity and warehouse

`defaulting` · trigger `client` · applies to all transactions · confidence high

Opening the serial and batch selector on an item row first writes the caller's `type_of_transaction` onto the row, then loads the item's `has_batch_no` and `has_serial_no` onto it. When the dialog returns a bundle, the row receives `serial_and_batch_bundle` and `qty` equal to the absolute value of the bundle's `total_qty`, and the bundle's warehouse, if it has one, is written to the field the caller names (default `warehouse`). When the dialog returns nothing the row quantity and bundle are left unchanged.

**Formula**

qty = |bundle.total_qty|

**Evidence** [utils.js L512–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L512-L539) `<module>`

---

<a id="e-misc-077"></a>

### E-MISC-077 · Client fiscal year lookup

`defaulting` · trigger `client` · applies to all transactions · confidence high

The fiscal year for a date (today when blank) is taken from the boot-time `current_fiscal_year` when the date lies within its start and end inclusive. Otherwise, only if the date differs from today, the server method `get_fiscal_year` is called synchronously with the date and `raise_on_missing`, which defaults to true. By default only the fiscal year name is returned; when the caller sets `with_dates`, the whole record (name, start, end) is returned. A date equal to today that falls outside the cached year yields an empty string without a server call. Nothing is returned before setup is complete.

**Edge cases**

- Today outside the cached fiscal year returns an empty string

**Evidence** [utils.js L546–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L546-L581) `<module>`

---

<a id="e-misc-078"></a>

### E-MISC-078 · Letter head defaulted from company

`defaulting` · trigger `client` · applies to all transactions · confidence high

When a form has a `letter_head` field, it is set to the company's `default_letter_head` if the company has one; otherwise it is left unchanged.

**Evidence** [utils.js L583–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L583-L592) `<module>`

---

<a id="e-misc-079"></a>

### E-MISC-079 · Withholding amount on a tax withholding entry row

`calculation` · trigger `client` · applies to Tax Withholding Entry · confidence high

The withholding amount of a row is its taxable amount times its tax rate divided by 100. It is rounded to 0 decimals when the row's `tax_withholding_category` has `round_off_tax_amount` set, else to the field precision of `withholding_amount`. The amount is computed at once with the cached flag (unknown counts as not set), then the flag is read from the category and the amount recomputed if the flag changed. Rows with a non-zero `docstatus` are not touched.

**Conditions**

- The row is in draft

**Formula**

withholding_amount = round(taxable_amount * tax_rate / 100, digits)

**Evidence** [utils.js L594–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L594-L629) `<module>`

---

<a id="e-misc-080"></a>

### E-MISC-080 · Select alternate items dialog

`automation` · trigger `client` · applies to Work Order, Stock Entry, Subcontracting Order · confidence high

The alternate item dialog lists the child rows that pass the caller's `condition` (all rows when none is given) with their item, warehouse and available quantity (`actual_qty`, or the field the caller names). Alternate item choices come from `get_alternative_items` for the row's item. Changing the alternate item or warehouse in the dialog refreshes the displayed quantity through `get_latest_stock_qty` (0 when nothing is returned) only when both an item and a warehouse are present. On Update only rows with a non-blank alternate that differs from the current item are changed: the item field is overwritten with the alternate, the quantity is set back to its previous value (`required_qty` for Work Order Item rows, otherwise `qty`, written into `qty`), the replaced code is stored in the caller's original item field, and the item change handler runs. The warehouse edited in the dialog is not written back to the row. The dialog does not allow adding rows.

**Evidence** [utils.js L632–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L632-L717) `<module>`; [utils.js L719–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L719-L761) `<module>`

---

<a id="e-misc-081"></a>

### E-MISC-081 · Update Items dialog: editable fields

`automation` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The Update Items dialog is pre-filled from the rows of the table the caller names. It edits item code, UOM (mandatory, choices from the item's own UOM query), quantity, rate and description, with the item name read-only; quantity and rate use the precision of the document's item child type. When that child type has a `warehouse` field, a warehouse column is added that offers only non-group, enabled warehouses of the document's company. Item code and warehouse are read-only on rows that already exist, so a warehouse can be chosen only for new rows. Sales Order adds a mandatory delivery date (`delivery_date`) and Purchase Order a mandatory required-by date (`schedule_date`), each defaulting to the order header value, plus a conversion factor. A subcontracted Sales Order or Purchase Order that is not on the old subcontracting flow also requires `fg_item` (choices from `subcontracted_item_query`) and `fg_item_qty` (default 0). The item table itself is mandatory.

**Evidence** [utils.js L806–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L806-L823) `<module>`; [utils.js L825–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L825-L839) `<module>`; [utils.js L906–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L906-L978) `<module>`; [utils.js L980–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L980-L1052) `<module>`

---

<a id="e-misc-082"></a>

### E-MISC-082 · Update Items dialog: item details on a new row

`defaulting` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Changing the item in the dialog calls `get_item_details` with the document, the customer (`customer`, else `party_name`) or supplier, currency and conversion rates, the selling or else buying price list, company, the row's UOM and a quantity equal to the row quantity or 1. The dialog row keeps the conversion factor, UOM, quantity, rate and description the user already has and otherwise takes the returned values (rate falls back to `price_list_rate`); price list rate, item name, BOM (`bom_no`) and warehouse are overwritten from the response. Changing the UOM refetches the conversion factor through `get_conversion_factor` and applies it only when the call succeeded, the row still has that UOM and the factor differs. On a row that is new (no `docname`), a UOM change also refetches item details and updates only `price_list_rate`, not the rate.

**Evidence** [utils.js L770–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L770-L804) `<module>`; [utils.js L868–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L868-L902) `<module>`; [utils.js L922–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L922-L951) `<module>`

---

<a id="e-misc-083"></a>

### E-MISC-083 · Update Items dialog: apply changes and reserved stock warning

`automation` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

On Update, a Sales Order for which the caller reports reserved stock, that is not subcontracted and has no picked percentage (`per_picked` is zero or empty), first closes the dialog and asks the user to confirm that the reservation will be released; declining sends nothing. Rows without an item code are discarded and the rest are sent to `update_child_qty_rate` with the parent type, parent name and child table name; the form is reloaded after the call. Adding rows is disallowed when the caller does not pass `cannot_add_row`, and in that case the child table name sent is `items`; when the caller passes it, its value decides whether rows can be added and the caller's `child_docname` is sent.

**Evidence** [utils.js L763–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L763-L768) `<module>`; [utils.js L1054–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1054-L1064) `<module>`; [utils.js L1072–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1072-L1108) `<module>`

---

<a id="e-misc-084"></a>

### E-MISC-084 · Get items from source documents: already-selected warning

`validation` · trigger `client` · applies to all transactions · confidence high

Before mapping selected source documents into a transaction that has items, a blank first item row (no `item_code`) is removed. The quantities of target rows linked to any of the chosen sources are summed per item code. If at least one such row exists, each chosen source is loaded and, when any of its rows has a quantity greater than the summed quantity for that item code, the already-selected state is cleared for this and all later sources; while it is not cleared, a message says items from that source were already selected. This is only a warning: the message does not stop the run, and the mapping call is still made for every chosen source. The link to the source is the item table field whose options name the source document type.

**Edge cases**

- A source document that is not yet cached is loaded asynchronously, so the message can appear before its quantities have been compared

**Evidence** [utils.js L1114–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1114-L1166) `<module>`; [utils.js L1168–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1168-L1188) `<module>`

---

<a id="e-misc-085"></a>

### E-MISC-085 · Get items from source documents: selection dialog

`automation` · trigger `client` · applies to all transactions · confidence high

The source picker passes the caller's query filters and query method (when either is given), date field, setters and child item selection options to a multi-select dialog. For Purchase Receipt, Delivery Note and Purchase Invoice sources it offers a Merge taxes from multiple documents check when the target has a `taxes` field. Selecting nothing shows a message and keeps the dialog open; otherwise duplicate selections are removed, the dialog is hidden and the mapping runs. The extra dialog arguments, including the merge choice, are passed to the mapper only when child item selection is allowed or the source is a Purchase Receipt, Delivery Note or Pick List. When a source document type is given, the helper only builds and returns the dialog; a source name supplied up front is mapped without a dialog only when no source document type is given.

**Refused when**

- No source document was selected

**Edge cases**

- For a Purchase Invoice source without child item selection the merge taxes choice is not passed to the mapper

**Evidence** [utils.js L1191–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1191-L1257) `<module>`

---

<a id="e-misc-086"></a>

### E-MISC-086 · Link titles for Item, Employee and Project

`report` · trigger `client` · applies to Item, Employee, Project · confidence high

Links to Item, Employee and Project may be displayed with the record's title (`item_name`, `employee_name`, `project_name`) taken from the current row or document. A title is used only when there is a value and a title, the link either targets a type other than the field's own parent type or the value equals the document's name, and the title field is not fetched from a different link whose value is not this one. The result is value, colon, title when the title differs from the value and the field on the row holds this value; otherwise the title alone when the row's type is the field's parent type; otherwise the value alone.

**Evidence** [utils.js L1259–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1259-L1302) `<module>`

---

<a id="e-misc-087"></a>

### E-MISC-087 · Time zone hint on posting time

`defaulting` · trigger `client` · applies to Stock Reconciliation, Stock Entry, Stock Ledger Entry, Delivery Note, Purchase Receipt, Sales Invoice · confidence high

When the user's time zone differs from the system time zone, the `posting_time` field of these documents shows the system time zone as its description.

**Evidence** [utils.js L1304–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1304-L1322) `<module>`

---

<a id="e-misc-088"></a>

### E-MISC-088 · Service level agreement filters and headline on forms

`state` · trigger `client` · applies to Issue, other SLA-enabled documents · confidence high

For every document type listed as having service levels, loading a form that has an agreement fetches `get_service_level_agreement_filters` with the document type, agreement and customer, and limits `priority` and `service_level_agreement` choices to the returned names. On refresh, when status is not Closed and `agreement_status` is First Response Due or Resolution Due, the agreement is read: if the document status is one of its `pause_sla_on` statuses, a headline says the SLA is on hold since `on_hold_since` (shown as elapsed time); otherwise response and resolution times are shown ([E-MISC-089](/kb/rules/e-misc-1/#e-misc-089)). In every other case with an agreement the headline says fulfilled (green) when `agreement_status` is Fulfilled and failed (red) otherwise, so a Closed record whose agreement status is still a Due value reads as failed.

**Conditions**

- The document has a `service_level_agreement`

**Evidence** [utils.js L1325–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1325-L1358) `<module>`; [utils.js L1360–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1360-L1423) `<module>`

---

<a id="e-misc-089"></a>

### E-MISC-089 · Service level time-to-respond and time-to-resolve display

`calculation` · trigger `client` · applies to Issue, other SLA-enabled documents · confidence high

Time to respond is measured to `response_by`: while `first_responded_on` is empty it is the time left from the system clock; afterwards it reads Fulfilled (green) when `first_responded_on` is not later than `response_by`, otherwise Failed (red). Only when the agreement has `apply_sla_for_resolution` set is time to resolve shown, against `sla_resolution_by`; the choice between the two forms tests `resolution_date`, but the completed form compares with `sla_resolution_date`. A time left is humanised only when at least 44500 milliseconds remain, otherwise it reads Failed, coloured red unless `agreement_status` is Fulfilled; a humanised time is green.

**Edge cases**

- A record with `resolution_date` set but `sla_resolution_date` empty compares against the current moment

**Formula**

remaining = deadline - current system time

**Evidence** [utils.js L1428–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1428-L1481) `<module>`; [utils.js L1398–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1398-L1400) `<module>`

---

<a id="e-misc-090"></a>

### E-MISC-090 · Serial number range expansion

`calculation` · trigger `called-by:erpnext.stock.utils.get_serial_range` · applies to Serial No · confidence high

A range typed as start, separator, end is trimmed, split at the separator and expanded into serial numbers. Nothing is returned when the range string, the start or the end is missing, or when either the integer read from the end or the integer read from the trailing part of the start (as many characters as the end is long) is not a number. Each integer from the trailing start value to the end value inclusive is zero-padded to the end's length and appended to the unchanged leading part of the start.

**Edge cases**

- An end more than one below the start gives a negative array length, which raises an error
- An end exactly one below the start gives an empty list
- Integers are read with a parse that accepts trailing non-digits

**Formula**

count = end_int - start_int + 1

**Evidence** [utils.js L1498–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1498-L1530) `<module>`

---

<a id="e-misc-091"></a>

### E-MISC-091 · Barcode lookup for a row and task priority badge

`automation` · trigger `client` · applies to Item, Task · confidence high

Setting item details from a row barcode creates a scanner for the form with default options and calls its lookup with the row's `barcode`; the caller's callback receives the raw answer, with no handling here of an unknown code. A task priority is rendered with an icon for Urgent, High, Medium or Low (none for other values) followed by the translated, escaped priority; a blank priority renders nothing.

**Evidence** [utils.js L1493–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1493-L1496) `<module>`; [utils.js L1534–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1534-L1546) `<module>`

---

<a id="e-misc-092"></a>

### E-MISC-092 · Barcode scan: lookup and unknown results

`validation` · trigger `client` · applies to all transactions · confidence high

Processing a scan reads the form's scan field (`scan_barcode` by default) and clears it; an empty input does nothing. Otherwise the scan API (default `erpnext.stock.utils.scan_barcode`) is called with the value as `search_value` and a context of the form's `set_warehouse` and `company`. The scan fails when the answer is empty, or when it carries a warehouse but the document type has no `last_scanned_warehouse` field: a red alert is shown, the scan field is cleared, the items table is redrawn and the failure sound is played. An answer with a warehouse only sets the scan warehouse (any item in the same answer is ignored); any other answer updates the items table. The success or failure sound follows the outcome.

**Refused when**

- No item or warehouse matches the barcode
- A warehouse barcode is scanned on a form without `last_scanned_warehouse`

**Evidence** [barcode_scanner.js L2–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L2-L45) `<module>`; [barcode_scanner.js L48–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L48-L113) `<module>`

---

<a id="e-misc-093"></a>

### E-MISC-093 · Barcode scan: choosing the row to update

`defaulting` · trigger `client` · applies to all transactions · confidence high

A scanned item goes to the first row that has the same `item_code`; has the same UOM (not checked when the scan gives no UOM or a maximum-quantity field is configured); has the same warehouse as the last scanned warehouse, or else the answer's `default_warehouse`, when both sides have one; is not marked `has_item_scanned`; for a batch scan on a table with a batch field, has no batch or the same batch; and, when a maximum-quantity field exists and the row has any of the configured demand reference fields, has a quantity strictly below that maximum. Otherwise the first row without an item code is used. If neither exists a row is added, its row-add triggers run and the form's `has_items` flag is cleared; when new rows are forbidden the scan instead fails with a message that the maximum quantity was scanned.

**Conditions**

- Warehouse matching applies only when the document type has `last_scanned_warehouse` and the table has the warehouse field

**Refused when**

- New rows are not allowed and every matching row is full

**Evidence** [barcode_scanner.js L115–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L115-L142) `<module>`; [barcode_scanner.js L454–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L454-L494) `<module>`

---

<a id="e-misc-094"></a>

### E-MISC-094 · Barcode scan: values written to the row

`defaulting` · trigger `client` · applies to all transactions · confidence high

After the row is chosen, a serial number already found in the row's serial field aborts the scan with a warning. Otherwise these run in order: the serial and batch dialog is suppressed unless the item has batches and no batch was scanned, or has serials and no serial was scanned; the barcode is written; the last scanned warehouse is written; the quantity is increased ([E-MISC-095](/kb/rules/e-misc-1/#e-misc-095)); the serial number is appended on a new line; the batch is set; the scan field is cleared and the table redrawn; then the UOM is set unless a maximum-quantity field is configured; finally the scanner flags are reset. Each of barcode, warehouse, serial, batch and UOM is written only when there is a value and the row type has the field. The warehouse written is only the last scanned warehouse, never the answer's default warehouse.

**Refused when**

- The serial number is already on the row

**Edge cases**

- Duplicate serial detection is a substring test, so a serial contained in a longer one counts as a duplicate
- A row added for the scan stays in the table if the scan is then aborted

**Evidence** [barcode_scanner.js L138–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L138-L178) `<module>`; [barcode_scanner.js L389–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L389-L434) `<module>`; [barcode_scanner.js L445–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L445-L452) `<module>`

---

<a id="e-misc-095"></a>

### E-MISC-095 · Barcode scan: quantity increment and prompted quantity

`calculation` · trigger `client` · applies to all transactions · confidence high

Unless the per-scan dialog is used, each scan writes the row's `item_code`, sets `use_serial_batch_fields` to 1 and adds 1 to the row quantity (blank counts as 0). When the scanner is configured with `prompt_qty`, the user is asked for the quantity to add instead, and this takes precedence over the dialog. Otherwise, when the form's `has_items` flag is set, the per-scan dialog ([E-MISC-096](/kb/rules/e-misc-1/#e-misc-096)) opens and the quantity is not incremented here. The alert says either that the item was added (the chosen row had no item) or that the row quantity was increased by the added amount.

**Formula**

new quantity = old quantity + added

**Evidence** [barcode_scanner.js L115–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L115-L122) `<module>`; [barcode_scanner.js L180–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L180-L200) `<module>`; [barcode_scanner.js L436–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L436-L443) `<module>`

---

<a id="e-misc-096"></a>

### E-MISC-096 · Barcode scan: verification dialog for existing rows

`validation` · trigger `client` · applies to all transactions · confidence high

The per-scan dialog shows an editable quantity to scan (the row quantity, or 1) and a read-only scanned quantity starting at 1. Each further code is resolved through the scan API; an answer for another item plays the failure sound, shows a message and changes nothing. A matching answer adds 1 to the scanned quantity when it carries a batch or serial number or its barcode equals the dialog's barcode, and is otherwise ignored; a scanned batch replaces the dialog's batch, and a scanned serial is appended on a new line after being refused if it already appears as a whole line in the dialog. An answer that is empty is ignored.

**Refused when**

- A further scanned code belongs to another item: a message says it cannot be found for this item
- A serial number is already listed in this dialog: the user is told it was already scanned

**Edge cases**

- Nothing stops the scanned quantity from exceeding the quantity to scan

**Evidence** [barcode_scanner.js L235–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L235-L317) `<module>`; [barcode_scanner.js L319–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L319-L355) `<module>`

---

<a id="e-misc-097"></a>

### E-MISC-097 · Barcode scan: warehouse context

`state` · trigger `client` · applies to all transactions · confidence high

A warehouse answer stores the warehouse in `last_scanned_warehouse`; on first use that field is turned into a Warehouse link with a clear button. An alert lasting 6 seconds says the warehouse will be set in the row warehouse field of later scans. Later item scans write it to the row field named by the scanner's `warehouse_field` (default `warehouse`, or computed from the document). Clearing empties the field and tells the user, also for 6 seconds. Success and failure sounds play only when configured; other alerts last 3 seconds by default.

**Evidence** [barcode_scanner.js L424–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L424-L434) `<module>`; [barcode_scanner.js L496–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L496-L578) `<module>`; [barcode_scanner.js L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/barcode_scanner.js#L15-L15) `<module>`

---

<a id="e-misc-098"></a>

### E-MISC-098 · Party details loading: arguments and party type

`defaulting` · trigger `client` · applies to all transactions · confidence high

When a party changes, the form calls `erpnext.accounts.party.get_party_details` (unless another method is given). If the form has a customer (not on Purchase Order) or a Quotation/Opportunity `party_name`, the party is Customer, or the `quotation_to` value when it is Lead, Prospect or CRM Deal, with the default selling price list; otherwise a supplier is used with `bill_date` and the default buying price list. Nothing happens without a party. The posting or transaction date is sent, and payment terms are fetched unless `ignore_default_payment_terms_template`. Company addresses are passed for sales and purchase documents. When the caller supplies its own arguments, the form adds neither the posting date nor the payment terms flag (nor derives the party), although company, sales and purchase addresses are still added.

**Evidence** [party.js L6–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L6-L80) `<module>`; [party.js L426–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L426-L431) `<module>`

---

<a id="e-misc-099"></a>

### E-MISC-099 · Party details loading: required date and company

`validation` · trigger `client` · applies to all transactions · confidence high

Party details are refused, clearing the party field and showing an error, when the document has a `taxes` table and no posting or transaction date, or when no company is set.

**Refused when**

- The date needed for taxes is missing
- No company is selected

**Evidence** [party.js L82–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L82-L105) `<module>`; [party.js L433–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L433-L478) `<module>`

---

<a id="e-misc-100"></a>

### E-MISC-100 · Party details loading: applying the response

`defaulting` · trigger `client` · applies to all transactions · confidence high

When the same party is reloaded the current `currency` is sent so it is kept; for a new party the default price list for its party type is used and a fallback tax template is requested. The response is written onto the form, and the withholding category and group are remembered. If the form had a tax template and the response leaves none, only tax rows set by a shipping rule are kept and totals are recalculated.

**Evidence** [party.js L107–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L107-L154) `<module>`; [party.js L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L156-L160) `<module>`

---

<a id="e-misc-101"></a>

### E-MISC-101 · New transaction started from an item gets that item

`defaulting` · trigger `client` · applies to all transactions · confidence high

A new transaction with no items, opened directly after viewing an Item, receives a first row with that item.

**Evidence** [party.js L162–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L162-L174) `<module>`

---

<a id="e-misc-102"></a>

### E-MISC-102 · Address display and contact details refresh

`defaulting` · trigger `client` · applies to all transactions · confidence high

When an address field changes, its display field is filled from `get_address_display` or cleared when the address is empty; the field defaults to the customer address (not on Purchase Order) or supplier address. Contact fields come from `get_contact_details` for `contact_person`, and for Employee parties from the employee's contact details; with no contact or employee, all contact display, email, mobile, phone, designation and department fields are blanked. Nothing runs while party details are being applied.

**Evidence** [party.js L176–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L176-L202) `<module>`; [party.js L344–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L344-L390) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-103"></a>

### E-MISC-103 · Tax category and tax template from addresses

`defaulting` · trigger `client` · applies to all transactions · confidence high

For documents with a `taxes` table, changing an address requires a party and a date, then asks `get_address_tax_category` with the billing and shipping addresses, the party and, for POS, the POS profile. If the category differs it is set (which in turn refreshes taxes); if it is unchanged the taxes are refreshed directly.

**Refused when**

- No customer, supplier, lead or party name is set
- No posting or transaction date is set

**Evidence** [party.js L204–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L204-L264) `<module>`; [party.js L449–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L449-L457) `<module>`

---

<a id="e-misc-104"></a>

### E-MISC-104 · Selecting the tax template for a party

`defaulting` · trigger `client` · applies to all transactions · confidence high

`set_taxes` requires company, a party and a date, clearing the triggering field otherwise. The party type is Lead when a lead is set, else Customer (not on Purchase Order), Supplier, or the `quotation_to` type. It passes date, company, customer and supplier groups, tax category and the party's billing and shipping or dispatch addresses to `erpnext.accounts.party.set_taxes`, and writes a returned template into `taxes_and_charges`; an empty answer changes nothing.

**Refused when**

- Company is missing
- Party is missing
- Date is missing

**Evidence** [party.js L266–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L266-L342) `<module>`

---

<a id="e-misc-105"></a>

### E-MISC-105 · Company shipping address default

`defaulting` · trigger `client` · applies to all transactions · confidence high

The company shipping address is fetched with `get_shipping_address` for the company and current address and written with its display text. For inter-company or internally linked documents (any of `inter_company_order_reference`, `internal_invoice_reference`, `internal_order_reference`) the fetch is skipped only when the caller passed a callback, which is then run; without a callback the address is fetched as for any other document. Without a company the user is told to select one.

**Refused when**

- No company selected

**Evidence** [party.js L392–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L392-L424) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-106"></a>

### E-MISC-106 · Party account currency and mandatory-value helper

`validation` · trigger `client` · applies to all transactions · confidence high

A party's account currency is its `default_currency`, else the company currency. A required-value helper clears the triggering field and reports that the value must be entered first.

**Refused when**

- The required value is missing

**Evidence** [party.js L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L9-L12) `<module>`; [party.js L473–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L486) `<module>`

---

<a id="e-misc-107"></a>

### E-MISC-107 · Quick entry for parties: primary contact and address

`defaulting` · trigger `client` · applies to Customer, Supplier · confidence high

The quick entry dialog adds primary contact fields (first and last name shown only for company-type parties, email, mobile) and primary address fields. Address line 1, city and country are each mandatory once one of the other two is filled. On save the alias fields are renamed to `email_id`, `mobile_no`, `first_name`, `last_name` and `country`. A save error does not redirect to the full form.

**Evidence** [contact_address_quick_entry.js L6–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/contact_address_quick_entry.js#L6-L35) `<module>`; [contact_address_quick_entry.js L37–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/contact_address_quick_entry.js#L37-L116) `<module>`

---

<a id="e-misc-108"></a>

### E-MISC-108 · Shared link queries: party, item, employee and other lookups

`data-model` · trigger `client` · applies to all transactions · confidence high

Shared pickers route to server queries: user, lead, item (with optional caller filters), BOM, task, employee, and party, which also serves customer and supplier and filters to non-disabled parties of the document's company. A group-excluding filter keeps only records with `is_group` 0. The warehouse filter keeps non-group warehouses whose company is the document's or blank.

**Evidence** [queries.js L7–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L7-L42) `<module>`; [queries.js L172–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L172-L187) `<module>`

---

<a id="e-misc-109"></a>

### E-MISC-109 · Dependent pickers require their parent value

`validation` · trigger `client` · applies to all transactions · confidence high

Pickers filtered by customer, supplier or lead, and the contact and address pickers for a dynamically linked party, show an alert and scroll to the missing field when the parent value is empty. The company contact picker refuses outright without a company. Otherwise results are limited to records linked to that parent.

**Refused when**

- Company is not set when choosing a company contact

**Evidence** [queries.js L44–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L44-L111) `<module>`; [queries.js L144–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L144-L170) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-110"></a>

### E-MISC-110 · Company and dispatch address pickers with drop shipping

`defaulting` · trigger `client` · applies to all transactions · confidence high

Company address and dispatch address pickers list addresses linked to the document's company. When any item on the document is `delivered_by_supplier` (drop ship) the filter is removed so every address can be chosen. The company address picker alerts when no company is set.

**Evidence** [queries.js L113–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L113-L142) `<module>`

---

<a id="e-misc-111"></a>

### E-MISC-111 · Dimension query and warehouse query setup

`defaulting` · trigger `client` · applies to all transactions · confidence high

A dimension picker sends the dimension, the first non-empty account among the given account fields and the company to `get_filtered_dimensions`. A shared setup applies one query to every link field of a given target on the parent and all child tables. The item warehouse picker, once the row has an item, uses `warehouse_query` with an added bin filter on that item so stock quantities are listed.

**Evidence** [queries.js L189–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L189-L234) `<module>`; [queries.js L236–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L236-L250) `<module>`

---

<a id="e-misc-112"></a>

### E-MISC-112 · Stock forms: setup, new-record defaults and barcode on row

`defaulting` · trigger `client` · applies to Stock Entry, other stock documents · confidence high

Stock forms with a company apply the company warehouse filter to all warehouse links. Creating a batch from a row pre-fills `item`; creating a serial and batch bundle pre-fills item, warehouse (row, source or target warehouse) and voucher type. Entering a row barcode looks it up and sets the item with quantity 1. A helper treats a Stock Entry as a subcontracting or return transfer when its purpose is Send to Subcontractor, or Material Transfer with `is_return`.

**Evidence** [stock_controller.js L6–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L6-L45) `<module>`; [stock_controller.js L48–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L48-L65) `<module>`

---

<a id="e-misc-113"></a>

### E-MISC-113 · Stock forms: posting date and time editability

`state` · trigger `client` · applies to Stock Entry, other stock documents · confidence high

On draft documents an empty `posting_date` or `posting_time` is filled with the current date or time, and both are editable only when `set_posting_time` is ticked; otherwise, and on non-draft documents when the flag changes, both are read-only.

**Conditions**

- Document is draft for editing

**Evidence** [stock_controller.js L67–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L67-L95) `<module>`

---

<a id="e-misc-114"></a>

### E-MISC-114 · Ledger report shortcuts on posted documents

`report` · trigger `client` · applies to all transactions · confidence high

Documents with `docstatus` above 0 offer View buttons for Stock Ledger and General Ledger filtered by voucher number and company, from the posting date to the last modification date, including cancelled entries only when the document is cancelled. General Ledger is grouped by consolidated voucher.

**Evidence** [stock_controller.js L97–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L97-L138) `<module>`

---

<a id="e-misc-115"></a>

### E-MISC-115 · Ledger preview before submission

`report` · trigger `client` · applies to all transactions · confidence high

A saved draft offers preview buttons for the accounting ledger (when the user can read `GL Entry`) and the stock ledger (when the user can read `Stock Ledger Entry`), fetching columns and rows from `show_accounting_ledger_preview` or `show_stock_ledger_preview` and showing them in a filterable table with currency formatting. An empty accounting preview shows a no-impact message instead.

**Conditions**

- Document saved and in draft

**Evidence** [ledger_preview.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L4-L60) `<module>`; [ledger_preview.js L62–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L62-L104) `<module>`

---

<a id="e-misc-116"></a>

### E-MISC-116 · Unreconcile button on submitted vouchers

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

An UnReconcile action is offered on a submitted Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry that `doc_has_references` reports as referenced. For Journal Entries the voucher type must be Journal Entry, Bank Entry or Cash Entry; the condition excludes every other journal voucher type.

**Conditions**

- `docstatus` is 1

**Evidence** [unreconcile.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L4-L36) `<module>`

---

<a id="e-misc-117"></a>

### E-MISC-117 · Unreconcile dialog and selection mapping

`posting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry, Unreconcile Payment · confidence high

The dialog lists the allocations from `get_linked_payments_for_doc` with voucher type, number, allocated amount and currency. Selected rows are sent to `create_unreconcile_doc_for_selection`. For invoices the listed reference is the payment voucher and the invoice is the against voucher; for Payment Entry and Journal Entry the current document is the voucher and the listed reference is the against voucher. Selecting nothing shows a message. The dialog is built only for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, and opens only when the server returns an answer.

**Refused when**

- No allocation selected

**Evidence** [unreconcile.js L38–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L38-L64) `<module>`; [unreconcile.js L66–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L66-L158) `<module>`; [unreconcile.js L160–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L160-L167) `<module>`

---

<a id="e-misc-118"></a>

### E-MISC-118 · Landed cost and additional cost rows: account filter and amounts

`calculation` · trigger `client` · applies to Landed Cost Voucher, Stock Entry, Subcontracting Receipt · confidence high

The expense account picker on `taxes` (Landed Cost Voucher) or `additional_costs` (other documents) lists company accounts of type Tax, Chargeable, Income Account, Expenses Included In Valuation, Expenses Included In Asset Valuation, Expense Account, Direct Expense, Indirect Expense or Stock Received But Not Billed. Choosing an account sets its currency. In company currency the exchange rate is 1 and hidden; otherwise, when empty or 1, it is fetched for the posting date. `base_amount` is amount times exchange rate rounded to the field precision.

**Formula**

base_amount = round(amount * exchange_rate, precision(base_amount))

**Evidence** [landed_taxes_and_charges_common.js L2–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L2-L27) `<module>`; [landed_taxes_and_charges_common.js L29–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L29-L66) `<module>`; [landed_taxes_and_charges_common.js L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L68-L77) `<module>`

---

<a id="e-misc-119"></a>

### E-MISC-119 · Add Items selector dialog

`defaulting` · trigger `client` · applies to all transactions · confidence high

An Add Items button on the items grid opens a searchable item picker (search delayed by 500 milliseconds) using the caller's query and filters. Picking an item already on the document adds 1 to the quantity of the first row with it; otherwise a new row is added with quantity 1.

**Formula**

qty = qty + 1

**Evidence** [item_selector.js L17–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/item_selector.js#L17-L60) `<module>`; [item_selector.js L62–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/item_selector.js#L62-L114) `<module>`

---

<a id="e-misc-120"></a>

### E-MISC-120 · Accounting dimension filtering and defaults on new documents

`defaulting` · trigger `client` · applies to all transactions · confidence high

Forms load the dimensions the user may use (with cost centre and project; Project is then removed). Dimension pickers on the document and its child tables are filtered by the chosen account and company. On a new document with a company, each dimension's company default is written to the header field (if present) and to every item or account row; documents created by mapping are left alone when any dimension is already set. Payment Entry also keeps the list as `dimension_filters`. A helper copies a dimension from the first row to later rows.

**Evidence** [dimension_tree_filter.js L10–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L10-L54) `<module>`; [dimension_tree_filter.js L56–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L56-L79) `<module>`; [dimension_tree_filter.js L81–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L81-L118) `<module>`

---
