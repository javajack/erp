---
title: "E-MISC: rules 614 to 632"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 6 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-614"></a>

### E-MISC-614 · Link-check exemptions, similar item grouping and record extras

`data-model` · trigger `feature configuration` · applies to all transactions · confidence high

Links held by Asset Activity and Tax Withholding Entry are ignored when a linked document is deleted. Grouping of similar items uses the fields `qty` and `amount`. Every record timeline is extended with its linked call logs, item search is registered as a local search index and a Find Item bot parser is registered.

**Evidence** [hooks.py L778–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L778-L783) `<module>`; [hooks.py L798–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L798-L798) `<module>`; [hooks.py L427–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L427) `<module>`; [hooks.py L623–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L623-L625) `<module>`

---

<a id="e-misc-615"></a>

### E-MISC-615 · Bulk log list count

`report` · trigger `api: virtual doctype count` · applies to Bulk Transaction Log · confidence high

The record count of the list requires read permission and is the number of distinct detail dates that satisfy the date filters. No dashboard statistics are produced.

**Refused when**

- Refused when the user may not read Bulk Transaction Log.

**Evidence** [bulk_transaction_log.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/bulk_transaction/doctype/bulk_transaction_log/bulk_transaction_log.py#L85-L94) `BulkTransactionLog.get_count`

**Tests cited** `TestBulkTransactionLog.test_list_and_count_keep_the_filter_operator`

---

<a id="e-misc-616"></a>

### E-MISC-616 · Uploading a genericode file

`integration` · trigger `api:erpnext.edi.doctype.code_list.code_list_import.import_genericode` · applies to Code List · confidence high

The POST method requires create permission on Code List before reading anything. It takes the uploaded file, imports it into the list named by the request value `docname` when given, and returns the list, the stored file and the column information. A remote file address, a file that does not match the selected list and XML that cannot be parsed are each turned into a refusal.

**Refused when**

- Refused when the user may not create a Code List.
- Refused when the file address points to a remote URL.
- Refused when the file does not match the selected Code List.
- Refused when the content is not well formed XML.

**Evidence** [code_list_import.py L26–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L26-L51) `import_genericode`

---

<a id="e-misc-617"></a>

### E-MISC-617 · Starting the import of common codes

`permission` · trigger `api:erpnext.edi.doctype.code_list.code_list_import.process_genericode_import` · applies to Common Code, Code List · confidence high

The POST method requires create permission on Common Code and permission on the named Code List. The chosen code, title and description column names and the filter columns and values arrive HTML escaped from the dialog and are unescaped before matching the raw file. A missing title or description column stays unset and missing filters mean no filtering. The number of imported rows is returned.

**Refused when**

- Refused when the user may not create Common Codes.
- Refused when the user has no permission on the Code List.

**Evidence** [code_list_import.py L160–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/edi/doctype/code_list/code_list_import.py#L160-L185) `process_genericode_import`

**Tests cited** `TestCodeListImport.test_process_genericode_import_filters_on_values_with_special_characters`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-618"></a>

### E-MISC-618 · Link token for a new bank link

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_link_token` · applies to Plaid Settings · confidence high

The Plaid Settings form asks for a link token for linking a new bank account. The method is exposed on the document class and itself checks no permission.

**Open questions**

- Whether the framework requires read permission on the document for this form method is decided outside this code.

**Evidence** [plaid_settings.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L34-L38) `PlaidSettings.get_link_token`

---

<a id="e-misc-619"></a>

### E-MISC-619 · Plaid configuration for clients

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_plaid_configuration` · applies to Plaid Settings · confidence high

The POST method requires permission on Plaid Settings. When `enabled` is on it returns the environment, a new link token and the site name; otherwise it returns the word disabled.

**Settings**

- Plaid Settings `enabled`.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L41–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L41-L55) `get_plaid_configuration`

---

<a id="e-misc-620"></a>

### E-MISC-620 · Queueing a synchronisation per linked account

`automation` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.enqueue_synchronization` · applies to Plaid Settings, Bank Account, Bank Transaction · confidence high

The POST method, also used by the Sync Now button and the scheduler, requires permission on Plaid Settings. One background job is queued for every company Bank Account with a non-empty `integration_id` that is not disabled.

**Refused when**

- Refused when the user lacks permission on Plaid Settings.

**Evidence** [plaid_settings.py L353–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L353-L368) `enqueue_synchronization`

**Tests cited** `TestPlaidSettings.test_scheduled_sync_skips_disabled_accounts`

---

<a id="e-misc-621"></a>

### E-MISC-621 · Refreshing an existing Plaid link

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.get_link_token_for_update (POST)` · applies to Bank, Plaid Settings · confidence high

To re-authorise a bank that is already linked, the caller asks for a link token in update mode through a method that accepts POST only. The caller needs permission on Plaid Settings and read permission on that Bank. The stored `plaid_access_token` of the bank is decrypted and a new link token is requested from Plaid for it with `update_mode` true. Nothing is written locally, but the request creates a token at Plaid.

**Refused when**

- Refused when the caller lacks permission on Plaid Settings.
- Refused when the caller may not read the Bank.
- Refused when the Bank has no stored access token; the user is told the bank is not linked with Plaid.
- Refused when Plaid reports an API error; the error text is shown as an authentication failure.

**Edge cases**

- On an invalid request error from Plaid the user is only warned to check the client id and secret, and no token is returned.

**Porting notes**

- The Bank form calls `get_link_token_for_update` with the GET verb while the server accepts POST only.
- The Bank form tests the pending request (`xcall`), not its result, for an empty token, so that client check never fires.

**Evidence** [plaid_settings.py L371–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L371-L383) `get_link_token_for_update`; [plaid_connector.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_connector.py#L57-L71) `PlaidConnector.get_link_token`; [bank.js L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L57-L67) `<module>`

---

<a id="e-misc-622"></a>

### E-MISC-622 · Refresh Plaid Link button on the Bank form

`integration` · trigger `client` · applies to Bank · confidence medium

The Bank form shows a button to refresh the Plaid link only when the record has a `plaid_access_token`. It reads `plaid_env` from Plaid Settings, asks the server for an update-mode link token, loads the Plaid script and opens the Plaid dialog. On success the dialog metadata is sent to `update_bank_account_ids` and a confirmation is shown.

**Open questions**

- The form requests the link token with the GET method while the server method accepts only POST, so the request appears to be refused; this was not run.

**Evidence** [bank.js L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L17-L21) `<module>`; [bank.js L51–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L51-L62) `<module>`; [bank.js L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L120-L132) `<module>`; [plaid_settings.py L371–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L371-L383) `get_link_token_for_update`

---

<a id="e-misc-623"></a>

### E-MISC-623 · Re-reading linked accounts after a Plaid refresh

`integration` · trigger `api:erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings.update_bank_account_ids (POST)` · applies to Bank Account, Bank, Account · confidence high

After a link refresh, the caller sends the Plaid response. With permission on Plaid Settings, the system loads the Bank named after the institution in the response, builds the expected bank account name as the account name, a hyphen with spaces and the institution name, resolves the company from that name (rule [E-MISC-288](/kb/rules/e-misc-3/#e-misc-288)), and runs the same add-or-update of bank accounts used when first linking, returning its result.

**Refused when**

- Refused when the caller lacks permission on Plaid Settings.
- Refused by the document load when no Bank has the institution name.

**Edge cases**

- The company is chosen from the single account named in `account`, and is then used for every account that the add-or-update step processes.

**Evidence** [plaid_settings.py L400–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L400-L408) `update_bank_account_ids`

---

<a id="e-misc-624"></a>

### E-MISC-624 · Document data of an import run

`data-model` · trigger `validate (mandatory fields of the document definition)` · applies to Import Supplier Invoice · confidence high

Import Supplier Invoice requires `company`, `item_code` (the one item used for every imported line), `supplier_group` (for new suppliers), `tax_account`, `invoice_series` (the only choice is ACC-PINV-.YYYY.-) and `default_buying_price_list`. The `zip_file` attachment is not mandatory, `status` is read-only, and the button `import_invoices` calls `process_file_data`.

**Evidence** [import_supplier_invoice.json L1–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.json#L1-L108) `<module>`; [import_supplier_invoice.py L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L43-L45) `ImportSupplierInvoice.validate`

---

<a id="e-misc-626"></a>

### E-MISC-626 · Starting an invoice import

`state` · trigger `api:erpnext.regional.doctype.import_supplier_invoice.import_supplier_invoice.ImportSupplierInvoice.process_file_data (POST)` · applies to Import Supplier Invoice · confidence high

Starting the import requires write permission on the record. The `status` is set to Processing File Data and committed at once, and the run `import_xml_data` is queued on the long queue with a timeout of 3600 seconds. The method is a POST document method that the `import_invoices` button of the record names (`process_file_data`).

**Refused when**

- Refused when the caller has no write permission on the record.

**Porting notes**

- The server does not check the current status or that an archive is attached, so a run can be started again; the status stays Processing File Data if the background job dies before saving.

**Evidence** [import_supplier_invoice.py L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.py#L193-L199) `ImportSupplierInvoice.process_file_data`; [import_supplier_invoice.json L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/import_supplier_invoice/import_supplier_invoice.json#L62-L68) `<module>`

---

<a id="e-misc-628"></a>

### E-MISC-628 · VAT settings records for UAE and South Africa

`data-model` · trigger `validate (document definition)` · applies to UAE VAT Settings, South Africa VAT Settings · confidence high

Both settings documents hold one record per company, named by the unique `company` field. UAE VAT Settings requires the table `uae_vat_accounts`; South Africa VAT Settings requires `company` and the table `vat_accounts`. South Africa VAT Settings grants permissions to Accounts Manager, Accounts User and Auditor, while the UAE definition itself lists no permissions.

**Evidence** [uae_vat_settings.json L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.json#L1-L44) `<module>`; [south_africa_vat_settings.json L1–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.json#L1-L79) `<module>`; [uae_vat_settings.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/uae_vat_settings/uae_vat_settings.py#L26-L28) `UAEVATSettings.validate`

---

<a id="e-misc-630"></a>

### E-MISC-630 · Empty rename file

`automation` · trigger `api:erpnext.utilities.doctype.rename_tool.rename_tool.upload` · applies to Rename Tool · confidence high

When the CSV file of an upload (rule [E-MISC-495](/kb/rules/e-misc-5/#e-misc-495)) has no rows, no rename job is queued, no error is raised and the file is still deleted.

**Evidence** [rename_tool.py L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L49-L63) `upload`

---

<a id="e-misc-632"></a>

### E-MISC-632 · Operations that expose the company to regional code

`automation` · trigger `called-by:party address lookup, transaction validation, ledger row building, tax breakup and round-off account lookup` · applies to all transactions · confidence high

The company of the operation is placed in the request flag `company` while regional code runs: regional address details of transaction types, regional and e-invoice validations on validate, regional ledger fields of each ledger row, the itemised tax breakup and the lookup of accounts to which round off applies. The flag is removed when the block ends (rule [E-MISC-533](/kb/rules/e-misc-5/#e-misc-533)). The flag helper sets the flag to the given value and removes it afterwards even when the block raises; it does not restore a value that was there before.

**Evidence** [party.py L345–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L347) `set_address_details`; [accounts_controller.py L393–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L395) `AccountsController.validate`; [accounts_controller.py L1724–1725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1725) `AccountsController.get_gl_dict`; [taxes_and_totals.py L1469–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1469-L1473) `get_itemised_tax_breakup_html`; [taxes_and_totals.py L1491–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1491-L1492) `get_round_off_applicable_accounts`; [regional.py L7–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/regional.py#L7-L13) `temporary_flag`

---
