---
title: "E-ACC-BANK: rules 241 to 360"
description: "Rule catalogue for Banking, statement import and bank reconciliation, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Banking, statement import and bank reconciliation](/kb/accounting/e-acc-bank/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-bank-241"></a>

### E-ACC-BANK-241 · Sales invoice candidates

`calculation` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Return each uncleared payment with null clearance on the selected ledger of a submitted sales invoice in ledger currency. Require positive payment or exact equality to the requested amount in exact mode. Return invoice name, payment amount and reference, empty reference date, customer, posting day and currency with no date restriction. Automatic mode requires matching reference.

**Conditions**

- Submission, ledger, currency, null clearance and amount conditions hold.
- Automatic flag exactly true adds reference equality.

**Formula**

Rank = 1 plus one each for matching reference, customer and payment amount.

**Evidence** [bank_reconciliation_tool.py L1737–1778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1737-L1778) `get_si_matching_query`

---

<a id="e-acc-bank-242"></a>

### E-ACC-BANK-242 · Purchase invoice candidates

`calculation` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Take submitted paid purchases in the requested currency on the chosen cash or bank account with null clearance. Require positive paid amount or equality to the requested amount in exact mode. Return invoice name, paid amount, supplier, posting date, currency and empty reference fields without a date filter.

**Conditions**

- The paid and submitted flags, ledger, currency, null clearance and amount test qualify.

**Formula**

Rank = 1 plus one each for matching supplier and equal amount.

**Evidence** [bank_reconciliation_tool.py L1781–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1781-L1814) `get_pi_matching_query`

---

<a id="e-acc-bank-243"></a>

### E-ACC-BANK-243 · Reconciliation defaults

`defaulting` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Offer company accounts belonging to the form company. On load default a missing company, set statement dates from one month before today through today and trigger account handling. Switching to reference filtering clears both statement dates, switching back clears both reference dates.

**Conditions**

- Only an absent company is defaulted.
- The selected filter determines which dates are cleared.

**Evidence** [bank_reconciliation_tool.js L5–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L5-L42) `<module>`

---

<a id="e-acc-bank-244"></a>

### E-ACC-BANK-244 · Tool actions and date guards

`validation` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Disable saving, build the tool on refresh or retrieval and offer an import form seeded with company and account. Automatic matching requires an account and sends both intervals and the switch. Building and automatic matching reject inverted complete bounds for the selected mode. Building clears the cards and requires company, account and statement end for cleared balance, then both statement dates and account to render the table.

**Conditions**

- Both active endpoints must exist for the comparison.
- Automatic matching needs the bank account and table rendering needs both statement dates.

**Refused when**

- An absent bank account prompts for selection on automatic matching.
- A start after the end raises the corresponding date error.

**Porting notes**

- Switching to reference mode clears the dates used by the table render guard.

**Evidence** [bank_reconciliation_tool.js L44–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L44-L95) `<module>`; [bank_reconciliation_tool.js L111–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L111-L142) `<module>`

---

<a id="e-acc-bank-245"></a>

### E-ACC-BANK-245 · Balance cutoffs

`calculation` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

An account change fetches ledger currency and redraws the summary. Account or start changes request opening balance through the previous day. Cleared balance uses the statement end itself. Missing prerequisites skip each request.

**Conditions**

- Company, bank account and the relevant statement endpoint are present.

**Formula**

Opening cutoff = start minus one day. Closing cutoff = end.

**Evidence** [bank_reconciliation_tool.js L97–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L97-L109) `<module>`; [bank_reconciliation_tool.js L144–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L144-L187) `<module>`

---

<a id="e-acc-bank-246"></a>

### E-ACC-BANK-246 · Closing difference

`calculation` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Display statement closing balance, cleared system balance and their difference in account currency. Initialize with numeric coercion and refresh the latter two after actions using the end-day balance. Color the difference successful only for raw subtraction equal to zero.

**Conditions**

- Refreshing requires bank account and statement end.

**Formula**

Difference = statement closing balance − cleared balance.

**Evidence** [number_card.js L9–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/number_card.js#L9-L46) `<module>`; [data_table_manager.js L178–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/data_table_manager.js#L178-L204) `<module>`

---

<a id="e-acc-bank-247"></a>

### E-ACC-BANK-247 · Maintain transaction table

`state` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Request transactions by bank account and statement bounds only. Use first-row currency and map names to row positions. After an action replace a row with a positive remainder or remove it and shift subsequent indices. Empty results hide the grid and show the empty state.

**Conditions**

- A returned transaction has positive remaining amount for replacement, otherwise it is removed.

**Evidence** [data_table_manager.js L4–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/data_table_manager.js#L4-L34) `<module>`; [data_table_manager.js L101–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/data_table_manager.js#L101-L174) `<module>`

---

<a id="e-acc-bank-248"></a>

### E-ACC-BANK-248 · Open voucher dialog

`defaulting` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

When the user opens the voucher dialog, the browser loads the bank transaction and offers only voucher types that apply to it. The transaction supplies the initial reference, dates and payment mode. The selected voucher type determines the additional fields sent to the server.

**Conditions**

- The transaction fetch succeeds.
- An applicability predicate must pass when supplied.

**Steps**

1. Fetch the selected transaction and enable payment and journal filters.
2. Merge existing voucher handlers over the built-ins, exclude handlers failing their applicability check and select the first remaining type if needed.
3. Default reference from statement reference or description, both dates from statement day and mode from transaction type.
4. Payments send project, cost center and selected bank account or tool account, journals send subtype and second account.

**Evidence** [dialog_manager.js L5–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L5-L46) `<module>`; [dialog_manager.js L67–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L67-L138) `<module>`

---

<a id="e-acc-bank-249"></a>

### E-ACC-BANK-249 · Voucher form restrictions

`validation` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Default to matching and to Payment Entry for creation. Creation requires reference number, posting day and reference day. Journals require subtype defaulting to Bank Entry and a company leaf counterpart. Payments require both party fields and expose project and a company leaf cost center. Party types come from boot account types and the company bank account selector appears with a party.

**Conditions**

- Mandatory details apply on creation and depend on selected type.

**Refused when**

- Missing required creation details prevent normal dialog submission.

**Evidence** [dialog_manager.js L250–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L250-L380) `<module>`; [dialog_manager.js L395–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L395-L482) `<module>`

---

<a id="e-acc-bank-250"></a>

### E-ACC-BANK-250 · Select matches

`integration` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Create checkboxes from registered reconciliation types plus exact amount and Bank Transaction. Changes send checked field names with the transaction and both date filters. Show remaining amounts in voucher currency and reference date or posting day, resetting selection on grid refresh. Matching submits each checked type, name and displayed amount, then updates the table and closes on success.

**Conditions**

- Checked rows participate in matching.
- No results show the empty state.

**Evidence** [dialog_manager.js L140–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L140-L171) `<module>`; [dialog_manager.js L215–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L215-L248) `<module>`; [dialog_manager.js L282–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L282-L330) `<module>`; [dialog_manager.js L545–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L545-L600) `<module>`

---

<a id="e-acc-bank-251"></a>

### E-ACC-BANK-251 · Create or edit from dialog

`state` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Reject creation without a handler. Ordinary creation or reference and party updates refresh the transaction display and close the dialog on success. Full-page editing requests an editable document, synchronizes it, tracks it against the transaction and opens its form instead.

**Conditions**

- The chosen action is creation, update or full-page editing.

**Refused when**

- A missing creation handler reports that the chosen type cannot be created.

**Evidence** [dialog_manager.js L602–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L602-L645) `<module>`

---

<a id="e-acc-bank-252"></a>

### E-ACC-BANK-252 · Reconcile after full-page submission

`automation` · trigger `client` · applies to Bank Reconciliation Tool · confidence high

Keep pending links in browser memory by type and name. Record the pre-save key and migrate a tracked mapping when saving changes the name. On submission consume the mapping before requesting reconciliation as newly created. Untracked forms skip this step.

**Conditions**

- A registered type has a tracked key and transaction.
- Migration requires an old key and changed name.

**Refused when**

- If reconciliation fails after submission the user is directed to match manually.

**Porting notes**

- A page reload loses pending state and a failed call has already consumed the mapping.

**Evidence** [dialog_manager.js L648–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L648-L713) `<module>`

---

<a id="e-acc-bank-253"></a>

### E-ACC-BANK-253 · Refresh bank mappings

`defaulting` · trigger `validate` · applies to Bank Statement Import · confidence high

When neither source exists, or a previous document shows a changed file or sheet URL, replace template options with a map from bank file fields to transaction fields and clear saved warnings. The last duplicate file key wins. Otherwise retain the existing options.

**Conditions**

- Both sources are empty or a stored source differs.

**Evidence** [bank_statement_import.py L56–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L56-L71) `BankStatementImport.validate`

---

<a id="e-acc-bank-254"></a>

### E-ACC-BANK-254 · Validate import source

`validation` · trigger `validate` · applies to Bank Statement Import · confidence high

Only a present attachment without a case-insensitive text suffix triggers importer creation and sheet validation here. The inherited factory prefers a sheet URL and otherwise checks attachment accessibility. A sheet requires HTTPS, exactly docs.google.com as authority and a path containing /spreadsheets/.

**Conditions**

- This validation branch needs a non-text attachment.
- The sheet validator runs only for a supplied URL.

**Refused when**

- A URL outside the required structure is rejected as invalid.
- An inaccessible attachment without a sheet produces a permission denial.

**Evidence** [bank_statement_import.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L73-L75) `BankStatementImport.validate`; [data_import.py L185–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L185-L188) `DataImport.validate_google_sheets_url`; [data_import.py L243–250](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L243-L250) `DataImport.get_importer`; [csvutils.py L275–283](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/csvutils.py#L275-L283) `validate_google_sheets_url`

---

<a id="e-acc-bank-255"></a>

### E-ACC-BANK-255 · Resolve import attachment

`permission` · trigger `called-by:BankStatementImport.start_import` · applies to Bank Statement Import · confidence high

Look up all file records matching the text URL and use the first downloadable attachment. One accessible association suffices.

**Conditions**

- The caller supplies a file URL.

**Refused when**

- No accessible match causes a file permission denial.

**Evidence** [bank_statement_import.py L465–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L465-L469) `get_accessible_file`; [utils.py L485–498](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L485-L498) `find_file_by_url`

---

<a id="e-acc-bank-256"></a>

### E-ACC-BANK-256 · Import preview

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_preview_from_template` · applies to Bank Statement Import · confidence high

Require access to the named import. Apply truthy file or sheet overrides and return nothing without either source. Set the delimiter flag to provided custom characters when enabled and present, otherwise to configured or standard comma, semicolon, tab and pipe characters under sniffing, otherwise null. Return importer preview plus up to 10 log entries by log index with row indices and success.

**Conditions**

- Import access is required and a source must exist for a preview.

**Settings**

- The `custom_delimiters` switch gives supplied `delimiter_options` precedence over `use_csv_sniffer`.

**Refused when**

- Denied document access blocks preview.

**Evidence** [bank_statement_import.py L238–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L238-L242) `get_preview_from_template`; [data_import.py L197–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L197-L209) `DataImport`; [data_import.py L156–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L156-L165) `DataImport.set_delimiters_flag`; [importer.py L104–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L104-L115) `Importer.get_data_for_import_preview`

---

<a id="e-acc-bank-257"></a>

### E-ACC-BANK-257 · Start from form

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.form_start_import` · applies to Bank Statement Import · confidence high

POST requires write access on the named statement import before invoking its start routine and returning that result.

**Conditions**

- The named import is writable.

**Refused when**

- Missing document write permission denies startup.

**Evidence** [bank_statement_import.py L245–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L245-L249) `form_start_import`

---

<a id="e-acc-bank-258"></a>

### E-ACC-BANK-258 · Preflight account column

`validation` · trigger `called-by:form_start_import` · applies to Bank Statement Import · confidence high

Check access to any attached file even with a sheet URL. Preview the stored import using the supplied sources and search serialized column metadata for the case-sensitive text Bank Account.

**Conditions**

- An attachment triggers the file check.
- The serialized preview must contain the account label.

**Refused when**

- A missing substring prompts for the account column.

**Porting notes**

- This is a substring check across serialized metadata.

**Evidence** [bank_statement_import.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L77-L87) `BankStatementImport.start_import`

---

<a id="e-acc-bank-259"></a>

### E-ACC-BANK-259 · Dispatch template job

`automation` · trigger `called-by:form_start_import` · applies to Bank Statement Import · confidence high

Tests or developer mode run immediately. Otherwise require an active scheduler. If the import-specific job identifier is already queued return null, else enqueue the worker on the default queue with timeout 6000 seconds, the import event, import identity, account, file path, sheet URL, bank and options. Return the job identifier.

**Conditions**

- Preflight passed and no matching job is enqueued.
- Only tests or developer mode bypass scheduler availability.

**Settings**

- The `developer_mode` configuration requests immediate execution.

**Refused when**

- An inactive scheduler outside immediate mode prevents importing.

**Evidence** [bank_statement_import.py L89–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L89-L115) `BankStatementImport.start_import`

---

<a id="e-acc-bank-260"></a>

### E-ACC-BANK-260 · Detect MT940

`validation` · trigger `called-by:convert_mt940_to_csv` · applies to Bank Statement Import · confidence high

Treat content as MT940 only if it contains all four colon-delimited tags 20, 25, 28C and 61. This check imposes no order or line position.

**Conditions**

- Every required marker occurs.

**Evidence** [bank_statement_import.py L266–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L266-L269) `is_mt940_format`

**Tests cited** `TestBankStatementImport.test_is_mt940_format_detection`

---

<a id="e-acc-bank-261"></a>

### E-ACC-BANK-261 · Normalize statement numbers

`defaulting` · trigger `called-by:convert_mt940_to_csv` · applies to Bank Statement Import · confidence high

Only complete lines beginning with the colon-delimited 28C tag followed immediately by at least six digits, optional slash and sequence digits and optional trailing whitespace qualify. Keep the last five statement digits and preserve the tag, sequence and whitespace. Replace every occurrence and leave other content unchanged.

**Conditions**

- At least one qualifying line exists.

**Evidence** [bank_statement_import.py L118–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L118-L146) `preprocess_mt940_content`; [bank_statement_import.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L132-L142) `preprocess_mt940_content.replace_statement_number`

**Tests cited** `TestBankStatementImport.test_preprocess_mt940_content_with_long_statement_number`, `TestBankStatementImport.test_preprocess_mt940_content_with_normal_statement_number`, `TestBankStatementImport.test_preprocess_mt940_content_without_sequence_number`, `TestBankStatementImport.test_preprocess_mt940_content_multiple_occurrences`, `TestBankStatementImport.test_preprocess_mt940_content_edge_cases`, `TestBankStatementImport.test_preprocess_mt940_content_with_full_mt940_document`

---

<a id="e-acc-bank-262"></a>

### E-ACC-BANK-262 · Recover transaction reference

`defaulting` · trigger `called-by:convert_mt940_to_csv` · applies to Bank Statement Import · confidence high

Trim the customer reference and append trimmed extra details only at exactly 16 characters before testing the result. Prefer that result unless empty or equal to NONREF ignoring case. Otherwise use trimmed bank reference, then trimmed statement reference, then blank. NOREF remains a usable value.

**Conditions**

- Only the exact length enables overflow joining.
- Missing or placeholder customer reference activates fallback.

**Evidence** [bank_statement_import.py L152–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L152-L170) `get_transaction_reference`; [bank_statement_import.py L149–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L149-L149) `<module>`

**Tests cited** `TestBankStatementImport.test_get_transaction_reference_uses_customer_reference`, `TestBankStatementImport.test_get_transaction_reference_rejoins_overflow`, `TestBankStatementImport.test_get_transaction_reference_falls_back_to_bank_reference_on_nonref`, `TestBankStatementImport.test_get_transaction_reference_falls_back_to_bank_reference_on_nonref_with_extra_details`, `TestBankStatementImport.test_get_transaction_reference_does_not_append_extra_details_below_16_chars`, `TestBankStatementImport.test_get_transaction_reference_keeps_noref_literal`

---

<a id="e-acc-bank-263"></a>

### E-ACC-BANK-263 · Authorize and parse MT940

`validation` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.convert_mt940_to_csv` · applies to Bank Statement Import · confidence medium

POST requires write permission on the import and a readable file. Check content markers and the import switch, preprocess the text and invoke the MT940 parser. Continue only with a nonempty result.

**Conditions**

- The file is accessible, recognizable and the option is enabled.

**Settings**

- The import flag `import_mt940_fromat` enables conversion.

**Refused when**

- Import write denial prevents conversion.
- Missing format markers lead to an invalid format error.
- A recognized file with the switch off prompts for enabling conversion.
- A preprocessing or parsing exception reports the underlying cause.
- Empty parser output is refused as missing valid transactions.

**Open questions**

- How does the external parser decode nonstandard transaction tags or encodings?

**Evidence** [bank_statement_import.py L173–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L173-L194) `convert_mt940_to_csv`; [pyproject.toml L24–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/pyproject.toml#L24-L27) `<module>`

---

<a id="e-acc-bank-264"></a>

### E-ACC-BANK-264 · MT940 CSV output

`calculation` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.convert_mt940_to_csv` · applies to Bank Statement Import · confidence high

Write columns in order for date, deposit, withdrawal, description, reference number, bank account and currency. Format the transaction date attribute or raw date object as year-month-day, otherwise stringify the raw value. Parse the first whitespace-separated amount token as a float, defaulting empty to zero. Prefer transaction details then extra details then blank, resolve the reference and use import account and transaction currency or blank. Save a timestamped private UTF-8 CSV on the import attachment field and return its URL.

**Conditions**

- The parser returned transactions.

**Formula**

Deposit = positive amount or blank. Withdrawal = absolute negative amount or blank. Zero leaves both blank.

**Evidence** [bank_statement_import.py L196–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L196-L235) `convert_mt940_to_csv`

---

<a id="e-acc-bank-265"></a>

### E-ACC-BANK-265 · Prepare import payload

`calculation` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

The statement importer updates the bank mapping and prepares the input rows, preferring an attachment over a sheet. It excludes entirely blank rows and preserves a previously recorded nonzero payload count.

**Conditions**

- The file path wins if supplied.
- Only falsy payload counts are initialized.

**Steps**

1. Update the bank mapping first.
2. Read the attached path in preference to the sheet as a Bank Transaction insert file.
3. Omit rows consisting entirely of nulls or empty strings, keeping whitespace and zero values.
4. If the import has no truthy payload count initialize it from this filtered list.

**Formula**

Initial payload count = retained rows − 1.

**Evidence** [bank_statement_import.py L272–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L272-L282) `parse_data_from_template`; [bank_statement_import.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L22-L22) `<module>`; [bank_statement_import.py L285–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L285-L299) `start_import`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-266"></a>

### E-ACC-BANK-266 · Persist new bank mapping

`state` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence medium

Load the bank and call deletion on every existing mapping child. Append one row per decoded `column_to_field_map` entry with key as file field and value as target, then save the bank.

**Porting notes**

- The loop deletes child documents without explicitly clearing the parent collection.

**Open questions**

- Does the parent save restore any previously deleted mapping rows?

**Evidence** [bank_statement_import.py L317–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L317-L326) `update_mapping_db`

---

<a id="e-acc-bank-267"></a>

### E-ACC-BANK-267 · Impose account on attachments

`defaulting` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

Only for an attachment add a missing Bank Account header or locate its last occurrence. Overwrite that position in each data row if the index is truthy, otherwise append the selected account. Sheets bypass this rewrite.

**Conditions**

- A file path exists.
- Only nonzero existing column indices are overwritten.

**Edge cases**

- An existing first-column header has index zero so the account is appended without another header.

**Evidence** [bank_statement_import.py L300–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L300-L302) `start_import`; [bank_statement_import.py L329–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L329-L343) `add_bank_account`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-268"></a>

### E-ACC-BANK-268 · Rewrite original attachment

`integration` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

Strip leading periods from the extension. For lowercase csv overwrite the original path with CSV rows. For xlsx or xls write a workbook with a sheet named trans at that path. Other extensions receive no rewrite.

**Conditions**

- The stripped extension matches one of the supported lowercase forms.

**Porting notes**

- Database rollback cannot restore overwritten file bytes.

**Evidence** [bank_statement_import.py L346–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L346-L359) `write_files`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-269"></a>

### E-ACC-BANK-269 · Clean workbook rows

`integration` · trigger `called-by:write_files` · applies to Bank Statement Import · confidence high

Use a supplied workbook or create a write-only one. Insert the sheet first, apply truthy widths by position and use bold Calibri on the first row. Except on Data Import Template and Data Export sheets, convert strings containing both angle brackets from HTML to unwrapped text without links, retaining raw input on parse failure. Remove illegal characters from string values, append each row, save and return true.

**Conditions**

- HTML cleanup applies only to strings on nonexempt sheets.
- Character filtering applies to string inputs.

**Evidence** [bank_statement_import.py L362–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L362-L399) `write_xlsx`; [xlsxutils.py L644–657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/xlsxutils.py#L644-L657) `handle_html`

---

<a id="e-acc-bank-270"></a>

### E-ACC-BANK-270 · Run generic importer

`integration` · trigger `called-by:BankStatementImport.start_import` · applies to Bank Statement Import · confidence high

After file preparation, the generic importer uses the sheet in preference to an attachment. If initialization or processing fails, the worker rolls back, records the import failure and still requests a refresh.

**Conditions**

- Mapping and file preparation succeeded before entering the guarded block.

**Steps**

1. Create the generic importer for the configured reference type and run it.
2. It reads the sheet ahead of the attachment when both exist and takes mapping, mode and delimiter options from the document.
3. If initialization or processing raises, roll back, persist Error and log the failure.
4. Always clear the import flag for this block and publish the refresh event afterwards.

**Refused when**

- An uncaught importer failure records an error state and failure log.

**Porting notes**

- Earlier mapping, file reads and rewrites are outside this exception handler.

**Evidence** [bank_statement_import.py L304–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L304-L314) `start_import`; [importer.py L87–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L87-L102) `Importer.__init__`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-271"></a>

### E-ACC-BANK-271 · Blocking import warnings

`state` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

Set import and email flags, clear previous warnings and recompute the payload count from parsed documents. For a nonconsole run with blocking warnings persist them, set Pending, notify the current user and return before importing. Otherwise create missing links and set a named import In Progress after remembering its prior state.

**Conditions**

- The worker starts generic import processing.
- Blocking warnings stop processing before insertion.

**Settings**

- The document’s `mute_emails` sets the runtime email flag.

**Refused when**

- Blocking file warnings return the import to Pending for correction.

**Evidence** [bank_statement_import.py L304–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L304-L306) `start_import`; [importer.py L117–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L117-L129) `Importer.before_import`; [importer.py L169–212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L169-L212) `Importer.import_data`

---

<a id="e-acc-bank-272"></a>

### E-ACC-BANK-272 · Retry and skip semantics

`automation` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

Reuse ordered logs only if a Data Import record with this name exists. After Partial Success, Error or Timed Out with at least as many logs as payloads, delete failures and retain successes. Skip a payload intersecting skipped row numbers or remembered rows, publishing skip progress. Remember successful rows and, for incomplete log sets, even unsuccessful rows. Resume the index from the last reused log.

**Conditions**

- Retry purge requires the listed prior states and a complete log set.
- A row intersection suppresses the entire payload.

**Settings**

- Site `data_import_batch_size` defaults to 1000 when falsy.

**Porting notes**

- Bank Statement Import and Data Import are distinct records, so existing log reuse is conditional.

**Evidence** [bank_statement_import.py L304–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L304-L306) `start_import`; [importer.py L213–300](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L213-L300) `Importer.import_data`

---

<a id="e-acc-bank-273"></a>

### E-ACC-BANK-273 · Import transaction boundaries

`state` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence medium

A registered provider owns row processing, otherwise dispatch to the configured insert or update mode. Ordinary inserts create a document with import attribution and submit only when the type is submittable and submission was requested. Each success logs row indices and document name then commits. Failure rolls back the current transaction, records exception and messages and emits failure progress. Nonconsole success progress is sent above five payloads.

**Conditions**

- A payload survived skipping.
- Submission requires both the metadata and import flag.

**Settings**

- The `submit_after_import` field controls submission.

**Refused when**

- Processing exceptions count as failed rows with details in the log.

**Open questions**

- Which additional providers or custom update policies are installed at the target site?

**Evidence** [bank_statement_import.py L304–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L304-L306) `start_import`; [importer.py L301–393](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L301-L393) `Importer.import_data`; [importer.py L534–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L534-L580) `Importer`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-274"></a>

### E-ACC-BANK-274 · Derive import outcome

`state` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

Reload logs and count successes and failures. Zero attempted payloads or exactly as many successes as attempts gives Success. Otherwise at least as many failures as attempts with no successes gives Error, mixed counts give Partial Success and remaining cases give Pending. Persist the state outside console mode and clear import and email flags.

**Conditions**

- The generic processing loop completes.

**Formula**

Attempts = total payloads − explicitly skipped payloads.

**Evidence** [bank_statement_import.py L304–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L304-L306) `start_import`; [importer.py L395–441](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L395-L441) `Importer`

**Tests cited** `TestBankStatementImport.test_csv_import_creates_bank_transactions`

---

<a id="e-acc-bank-275"></a>

### E-ACC-BANK-275 · Export failed rows

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.download_errored_template` · applies to Bank Statement Import · confidence high

Require access to the import and export a CSV with source headers and source rows whose numbers occur in unsuccessful logs. Deduplicate the recorded indices before selection.

**Conditions**

- The import is accessible.

**Refused when**

- Permission failure blocks failed-row download.

**Evidence** [bank_statement_import.py L252–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L252-L256) `download_errored_template`; [data_import.py L234–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L234-L235) `DataImport.export_errored_rows`; [importer.py L644–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L644-L673) `Importer.export_errored_rows`

---

<a id="e-acc-bank-276"></a>

### E-ACC-BANK-276 · Export import history

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.download_import_log` · applies to Bank Statement Import · confidence high

Require document access. Return a CSV in log index order with the first row number, outcome, successful document identity or failure messages and exception text.

**Conditions**

- The import is accessible.

**Refused when**

- Permission failure blocks log download.

**Evidence** [bank_statement_import.py L259–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L259-L263) `download_import_log`; [data_import.py L240–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L240-L241) `DataImport.download_import_log`; [importer.py L689–717](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L689-L717) `Importer.export_import_log`

---

<a id="e-acc-bank-277"></a>

### E-ACC-BANK-277 · Import counts

`calculation` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_import_status` · applies to Bank Statement Import · confidence high

Check document access, then return stored status and group the import’s log entries by success. Include successful and failed counts only for groups present. Empty logs yield a zero total.

**Conditions**

- The named import is accessible.

**Refused when**

- Access denial blocks status lookup.

**Formula**

Total records = sum of all group counts.

**Evidence** [bank_statement_import.py L402–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L402-L428) `get_import_status`

---

<a id="e-acc-bank-278"></a>

### E-ACC-BANK-278 · Import log rows

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_import_logs` · applies to Bank Statement Import · confidence high

Require Bank Statement Import type permission. Return at most 5000 logs for the supplied name by log index with success, document name, messages, exception and row indices.

**Conditions**

- Type access is granted.

**Refused when**

- Missing type permission denies access.

**Evidence** [bank_statement_import.py L431–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L431-L441) `get_import_logs`

---

<a id="e-acc-bank-279"></a>

### E-ACC-BANK-279 · New import form

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.upload_bank_statement` · applies to Bank Statement Import · confidence high

Require creation permission and return a new unsaved import. Copy supplied truthy company and bank account independently and leave other defaults in place.

**Conditions**

- Each optional value is copied only when truthy.

**Refused when**

- Missing import creation rights prevent opening the draft.

**Evidence** [bank_statement_import.py L444–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L444-L462) `upload_bank_statement`

---

<a id="e-acc-bank-280"></a>

### E-ACC-BANK-280 · Clean template logs

`state` · trigger `on_trash` · applies to Bank Statement Import · confidence high

The import inherits deletion of Data Import Log records whose import identifier matches its name.

**Conditions**

- The import is deleted.

**Evidence** [bank_statement_import.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L25) `<module>`; [data_import.py L252–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L252-L253) `DataImport.on_trash`

---

<a id="e-acc-bank-281"></a>

### E-ACC-BANK-281 · Import form constraints

`defaulting` · trigger `client` · applies to Bank Statement Import · confidence high

Limit accounts to company accounts for the selected company and target types to user-importable ones. Allow csv, xls, xlsx and upper or lowercase txt attachments. Show submission only for a submittable target. Blank templates request date, deposit, withdrawal, description, reference number, bank account and currency in that order.

**Conditions**

- A submittable target is required for the submission control.

**Evidence** [bank_statement_import.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L4-L14) `<module>`; [bank_statement_import.js L64–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L64-L81) `<module>`; [bank_statement_import.js L252–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L252-L285) `<module>`

---

<a id="e-acc-bank-282"></a>

### E-ACC-BANK-282 · Live progress and list state

`calculation` · trigger `client` · applies to Bank Statement Import · confidence high

Progress sets the form busy and refresh clears it before testing document identity. For matching progress show skip in preference to insert or update and floor remaining seconds below 60 or minutes otherwise. On equal current and total hide progress and refresh after 2000 milliseconds. Matching refresh events reload the document. The list tracks distinct busy names, overriding stored status with orange In Progress, otherwise showing Pending as Not Started and partial results orange, success green and errors red.

**Conditions**

- Progress display and document reload require matching identity.
- Completion requires current equal to total.

**Formula**

Percentage = floor(current × 100 ÷ total). Minutes = floor(estimated seconds ÷ 60).

**Evidence** [bank_statement_import.js L16–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L16-L62) `<module>`; [bank_statement_import_list.js L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import_list.js#L1-L33) `<module>`

---

<a id="e-acc-bank-283"></a>

### E-ACC-BANK-283 · Template actions

`state` · trigger `client` · applies to Bank Statement Import · confidence high

Enable save for dirty forms. A clean saved form with a source offers start for Pending or retry for any other nonsuccess state, otherwise a nonsuccess form offers save. Partial success enables failed-row export and both success states link to the target list. Show counts only outside Pending with nonzero totals, distinguishing insert from update and advising correction when failures exist. Error state offers reporting if the latest matching error log exists.

**Conditions**

- Status, source presence, saved state and error availability determine the actions.

**Porting notes**

- The start callback specifically tests for boolean true.

**Evidence** [bank_statement_import.js L83–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L83-L123) `<module>`; [bank_statement_import.js L134–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L134-L196) `<module>`; [bank_statement_import.js L216–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L216-L250) `<module>`

---

<a id="e-acc-bank-284"></a>

### E-ACC-BANK-284 · Text conversion and preview

`integration` · trigger `client` · applies to Bank Statement Import · confidence high

Toggling MT940 mode saves the form and hides custom delimiters and sheet input while enabled. With no source clear the preview. Otherwise convert text attachments case-insensitively before requesting preview, replace the file URL and initiate save. A dirty sheet edit refreshes actions only, while a clean edit or explicit refresh reloads preview. Ignore preview timestamp mismatch errors.

**Conditions**

- Conversion requires a text attachment.
- Preview requires a file or sheet.

**Porting notes**

- The conversion callback initiates save without returning the save promise.

**Evidence** [bank_statement_import.js L198–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L198-L214) `<module>`; [bank_statement_import.js L287–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L287-L353) `<module>`

---

<a id="e-acc-bank-285"></a>

### E-ACC-BANK-285 · Remap preview columns

`state` · trigger `client` · applies to Bank Statement Import · confidence high

Reuse an existing preview for the same target. Merge changed mappings into the saved column map, save and reload preview. Combine stored warnings with preview warnings, group truthy row numbers together and display other warnings by column when present. Hide an empty warning section.

**Conditions**

- Mapping changes initiate save and preview reload.

**Evidence** [bank_statement_import.js L356–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L356-L384) `<module>`; [bank_statement_import.js L405–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L405-L474) `<module>`

---

<a id="e-acc-bank-286"></a>

### E-ACC-BANK-286 · Import log display threshold

`integration` · trigger `client` · applies to Bank Statement Import · confidence high

Hide logs on new or busy forms. For saved idle imports, count matching log rows and offer export instead of rendering at 5000 or more. Below that threshold show nonempty logs with row indices, links for successes and details for failures. Failure-only mode omits successes and displays an empty failure state when needed.

**Conditions**

- The document is saved and idle.
- Rendering requires fewer than 5000 records and a nonempty response.

**Settings**

- The `show_failed_logs` switch suppresses successful entries.

**Evidence** [bank_statement_import.js L476–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L476-L601) `<module>`

---

<a id="e-acc-bank-287"></a>

### E-ACC-BANK-287 · Log currency

`defaulting` · trigger `before_validate` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Before validating a statement log use the cached ledger linked to its bank account and replace the currency with that ledger’s currency.

**Evidence** [bank_statement_import_log.py L63–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L63-L64) `BankStatementImportLog.before_validate`; [bank_statement_import_log.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L66-L68) `BankStatementImportLog.set_currency`

---

<a id="e-acc-bank-288"></a>

### E-ACC-BANK-288 · Importer transaction rights

`permission` · trigger `validate` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Check write, create and submit privileges on Bank Transaction in that order when validating the log. Stop at the first failed check.

**Conditions**

- All three privileges are required.

**Refused when**

- Missing write rights block importing.
- Missing creation rights block importing.
- Missing submission rights prevent importing and submitting transactions.

**Evidence** [bank_statement_import_log.py L70–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L70-L84) `BankStatementImportLog.validate`

---

<a id="e-acc-bank-289"></a>

### E-ACC-BANK-289 · Importer account

`validation` · trigger `validate` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

The statement import log first checks that the bank account is designated for company use. It rejects a party account at this stage. A company account must also be enabled.

**Conditions**

- The account is company-owned and enabled.

**Refused when**

- A party account prompts for a company account.
- A disabled account prompts for reactivation.

**Evidence** [bank_statement_import_log.py L86–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L86-L98) `BankStatementImportLog.validate`

---

<a id="e-acc-bank-290"></a>

### E-ACC-BANK-290 · Route by attachment

`automation` · trigger `before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Find the File by its URL and lowercase its extension. Before inserting the log, prepare tables and summarize them for PDF. Otherwise read the grid and detect its properties.

**Conditions**

- Only the PDF extension selects table processing.

**Evidence** [bank_statement_import_log.py L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L100-L106) `BankStatementImportLog.before_insert`; [bank_statement_import_log.py L171–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L171-L172) `BankStatementImportLog.get_file_doc`; [bank_statement_import_log.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L174-L175) `BankStatementImportLog.get_file_extension`; [bank_statement_import_log.py L177–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L177-L178) `BankStatementImportLog.is_pdf`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-291"></a>

### E-ACC-BANK-291 · Statement decryption key

`defaulting` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Return no key if the account is absent. Otherwise request the decrypted statement password on that bank account with missing-password exceptions disabled.

**Conditions**

- An account exists for decryption.

**Settings**

- Bank Account `statement_password` supplies the PDF key.

**Evidence** [bank_statement_import_log.py L180–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L180-L189) `BankStatementImportLog.get_statement_password`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-292"></a>

### E-ACC-BANK-292 · Read tabular bytes

`integration` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Read the attachment content using the matching CSV, XLSX or XLS reader. PDF processing is separate and this grid reader does not accept it.

**Conditions**

- The extension must be one of the three grid formats.

**Refused when**

- An unsupported extension causes a file type error listing supported statement formats.

**Evidence** [bank_statement_import_log.py L191–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L191-L217) `BankStatementImportLog.get_data`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`

---

<a id="e-acc-bank-293"></a>

### E-ACC-BANK-293 · Initialize grid

`automation` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Choose the detected header index, map that row and recompute the derived properties in that order. Unlike PDF handling there is no minimum header score here.

**Porting notes**

- An empty grid cannot supply the indexed header.

**Evidence** [bank_statement_import_log.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L115-L118) `BankStatementImportLog.set_file_properties`; [bank_statement_import_log.py L219–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L219-L224) `BankStatementImportLog.set_header_row_index`; [bank_statement_import_log.py L226–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L226-L231) `BankStatementImportLog.set_column_mapping`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-294"></a>

### E-ACC-BANK-294 · Refresh grid properties

`calculation` · trigger `called-by:BankStatementImportLog.set_file_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

The statement log recalculates its row boundaries, formats, balance, date range and totals from the extracted rows. Applying overrides runs the calculation again.

**Steps**

1. Re-extract rows, record first and last source positions and count accepted rows.
2. Detect amount and date formats, derive the closing balance and dates and finally calculate debit and credit totals.
3. Repeat after overrides.

**Formula**

Transaction count = length of the accepted row list.

**Evidence** [bank_statement_import_log.py L120–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L120-L142) `BankStatementImportLog.recompute_properties`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_csv_update_column_mapping`, `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-295"></a>

### E-ACC-BANK-295 · Grid totals

`calculation` · trigger `called-by:BankStatementImportLog.recompute_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Convert accepted rows using the log’s detected formats. Add only positive withdrawals to debits and positive deposits to credits. Count each side independently, so a row can contribute twice. Missing or zero amounts contribute nothing.

**Conditions**

- Each side must be positive to affect its sum and count.

**Formula**

Debits = sum of positive withdrawals. Credits = sum of positive deposits. Each count is the number of terms in that sum.

**Evidence** [bank_statement_import_log.py L144–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L144-L169) `BankStatementImportLog.set_total_debits_and_credits`; [bank_statement_import_log.py L321–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L321-L328) `BankStatementImportLog.get_final_transactions`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_sparsely_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_dr_only_statement_treats_unmarked_rows_as_deposits`, `TestBankStatementImportLog.test_leading_cr_dr_markers`, `TestBankStatementImportLog.test_partially_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_deposit_withdrawal_type_column`

---

<a id="e-acc-bank-296"></a>

### E-ACC-BANK-296 · Replace grid mapping

`state` · trigger `called-by:update_column_mapping` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Clear existing mapping children and append the supplied columns in order. Preserve the index, default a blank header to a one-based column label and a blank variable to the column prefix with underscore and zero-based index. Default a missing target to Do not import. On user override reread the file and recompute.

**Conditions**

- Overrides and initial mappings replace the whole table.
- An override triggers rereading.

**Evidence** [bank_statement_import_log.py L233–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L233-L249) `BankStatementImportLog.set_column_mapping_from_columns`; [bank_statement_import_log.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L251-L254) `BankStatementImportLog.apply_column_mapping`

**Tests cited** `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-297"></a>

### E-ACC-BANK-297 · Grid header override

`state` · trigger `called-by:set_header_index` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

For an index from zero through the last row, set it as header and replace the mapping only if at least one detected target is truthy and not Do not import. Otherwise retain the mapping. An out-of-range index sets the header to minus one without changing mappings. Always recompute from the file.

**Conditions**

- The index is in range and a meaningful target exists for remapping.

**Evidence** [bank_statement_import_log.py L256–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L256-L274) `BankStatementImportLog.apply_header_index`; [bank_statement_import_log.py L680–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L680-L682) `is_meaningful_mapping`

**Tests cited** `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-298"></a>

### E-ACC-BANK-298 · Grid target lookup

`defaulting` · trigger `called-by:BankStatementImportLog.recompute_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Build a target-to-index map from child rows except Do not import. Later entries for a target replace earlier ones. Extract rows with that map and the detected header.

**Conditions**

- The target differs from the skip option.

**Evidence** [bank_statement_import_log.py L276–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L276-L286) `BankStatementImportLog.get_transaction_rows`

**Tests cited** `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-299"></a>

### E-ACC-BANK-299 · Grid date range and closing value

`calculation` · trigger `called-by:BankStatementImportLog.recompute_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Skip undated rows and use datetime values directly or parse text using the selected date format. Record the earliest instant and the last row at the latest instant. Convert endpoints to days and parse the latter row’s balance numerically. With no dated rows both missing endpoints convert to the current date.

**Conditions**

- Only truthy dates participate.
- Equality with the current maximum replaces the closing value.

**Porting notes**

- A row with a different format can fail when parsed under the dominant format.

**Formula**

Start = day of minimum timestamp. End = day of maximum timestamp. Balance = parsed last balance at that maximum.

**Evidence** [bank_statement_import_log.py L288–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L288-L319) `BankStatementImportLog.set_closing_balance`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-300"></a>

### E-ACC-BANK-300 · Find header

`calculation` · trigger `called-by:BankStatementImportLog.set_header_row_index` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Count nonempty string cells containing any of date, amount, description, reference, transaction, type, cr, dr, deposit, withdrawal or balance as a case-insensitive substring. Each cell contributes at most once. Keep the earliest row attaining the highest score. Initialize both index and score to zero.

**Conditions**

- Only strings containing at least one keyword score.

**Formula**

Header index = first maximum of matching-cell counts, default zero.

**Evidence** [bank_statement_import_log.py L627–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L627-L646) `detect_header_row`; [bank_statement_import_log.py L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L575-L587) `<module>`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_pdf_set_table_header`, `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-301"></a>

### E-ACC-BANK-301 · Assign header roles

`defaulting` · trigger `called-by:BankStatementImportLog.set_column_mapping` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Visit nonempty string headers left to right. Strip, lowercase, replace spaces by underscores and remove periods and question marks for variable names. For matching, lowercase and remove periods only. Choose the first still-unused target whose alias occurs anywhere, otherwise mark it skipped. Test targets in the following order.

**Conditions**

- Only nonempty string headers participate and each target can be assigned once.

**Steps**

1. Date accepts date or transaction date. Debit/Credit accepts transaction type, cr/dr, dr/cr or either order of debit and credit separated by slash with either one space on both sides or none.
2. Withdrawal accepts withdrawal or debit. Deposit accepts deposit or credit. Amount accepts amount.
3. Description accepts description, particulars, remarks, narration, detail or reference. Reference accepts reference, ref, tran id, transaction id, cheque, check, id or chq. Balance accepts balance.

**Evidence** [bank_statement_import_log.py L649–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L649-L677) `detect_column_mapping`; [bank_statement_import_log.py L589–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L589-L606) `<module>`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_pdf_set_table_header`, `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-302"></a>

### E-ACC-BANK-302 · Profile headerless columns

`calculation` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Consider columns through the widest row. For each count present cells whose string is nonempty after trimming. Among them count recognizable date strings and values the numeric parser accepts, and total untrimmed string lengths. Empty columns receive all-zero statistics.

**Conditions**

- Only present cells with nonblank string representations enter the denominator.

**Formula**

Date fraction = date hits ÷ count. Numeric fraction = accepted amounts ÷ count. Mean length = total length ÷ count.

**Evidence** [bank_statement_import_log.py L685–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L685-L712) `guess_column_mapping_by_content`

**Tests cited** `TestBankStatementImportLog.test_headerless_content_mapping`

---

<a id="e-acc-bank-303"></a>

### E-ACC-BANK-303 · Infer headerless roles

`defaulting` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Assign Date to the first populated column with date fraction at least 0.6. Count other populated columns with numeric fraction at least 0.6 as numeric. Only a single numeric candidate becomes Amount. Choose the first longest mean text column among remaining populated columns as Description. Emit every position with empty header, indexed variable and a skip target for unused columns.

**Conditions**

- The date threshold applies until the first date assignment.
- Amount requires exactly one numeric candidate.

**Evidence** [bank_statement_import_log.py L714–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L714-L746) `guess_column_mapping_by_content`

**Tests cited** `TestBankStatementImportLog.test_headerless_content_mapping`

---

<a id="e-acc-bank-304"></a>

### E-ACC-BANK-304 · Detect transaction rows

`validation` · trigger `called-by:BankStatementImportLog.get_transaction_rows` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Start immediately after the zero-based header, treating null or minus one as no header. A missing mapping or index beyond row width returns null. Require a truthy date string or datetime converted to year-month-day for detection and a recognized date pattern. Among amount, withdrawal and deposit require at least one truthy raw and one truthy parsed value. Skip failures including all-zero flows.

**Conditions**

- The row is after the header, has a recognizable date and passes both amount checks.

**Evidence** [bank_statement_import_log.py L749–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L749-L800) `extract_transaction_rows`; [bank_statement_import_log.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L761-L765) `extract_transaction_rows.cell`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_pdf_junk_table_excluded`, `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-305"></a>

### E-ACC-BANK-305 · Retain raw row data

`calculation` · trigger `called-by:BankStatementImportLog.get_transaction_rows` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Record the detected format and original mapped values for date, amount, withdrawal, deposit, balance, reference, description, debit or credit, transaction type, included and excluded fees, party name, account number and IBAN. Return accepted rows with absolute inclusive source indices or null endpoints if none qualify.

**Conditions**

- Only mapped fields are copied for qualifying rows.

**Formula**

Absolute position = relative position + header index + 1.

**Evidence** [bank_statement_import_log.py L802–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L802-L819) `extract_transaction_rows`; [bank_statement_import_log.py L767–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L767-L774) `extract_transaction_rows`; [bank_statement_import_log.py L609–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L609-L624) `<module>`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-306"></a>

### E-ACC-BANK-306 · Recognize statement dates

`defaulting` · trigger `called-by:extract_transaction_rows` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Trim the input and take the first parsable format. First try day slash abbreviated month slash short then long year, space-separated day with abbreviated then full month for long then short year, then day hyphen abbreviated month hyphen long then short year. For numeric dates try hyphen, slash then dot separators, each with long then short year and day-month-year, month-day-year then year-month-day within each length. Immediately after numeric hyphens also try short year, abbreviated month and day with hyphens. If dates fail try time alone, then split at the first space and require a date followed by time. Time prefers a full-day clock then a half-day clock with meridiem, each trying hours and minutes with fractional seconds, whole seconds and finally no seconds.

**Conditions**

- Only a successful parse supplies a format.

**Evidence** [bank_statement_import_log.py L791–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L791-L793) `extract_transaction_rows`; [data.py L2678–2761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2678-L2761) `guess_date_format`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`

---

<a id="e-acc-bank-307"></a>

### E-ACC-BANK-307 · Numeric statement parser

`calculation` · trigger `called-by:extract_transaction_rows` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Falsy input including numeric zero returns null. Lowercase text and remove commas, spaces, cr and dr, then discard everything except digits, minus signs and decimal points. Convert the result or other truthy numeric input to floating point. A conversion value error yields null. Textual zero can therefore return zero.

**Conditions**

- Only truthy inputs reach conversion.

**Formula**

Parsed amount = floating value of the remaining signed decimal text or numeric input.

**Evidence** [bank_statement_import_log.py L1065–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1065-L1085) `get_float_amount`

**Tests cited** `TestBankStatementImportLog.test_amount_parser`

---

<a id="e-acc-bank-308"></a>

### E-ACC-BANK-308 · Validate amount direction marker

`validation` · trigger `called-by:get_file_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Only strings can carry a case-insensitive cr or dr marker. Accept a prefix after optional whitespace when the following character is not an ASCII letter, or a suffix at a word boundary preceded by start, whitespace, digit, period or closing parenthesis, with optional final period and whitespace. Remove just the matched letters for checking. Require at least one digit and at most three alphabetic characters in the remainder. Return lowercase marker or null.

**Conditions**

- A marker occurs at an eligible edge and the remainder passes digit and letter checks.

**Evidence** [bank_statement_import_log.py L1095–1122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1095-L1122) `get_amount_cr_dr_marker`; [bank_statement_import_log.py L1092–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1092-L1092) `<module>`

**Tests cited** `TestBankStatementImportLog.test_amount_cr_dr_marker`, `TestBankStatementImportLog.test_leading_cr_dr_markers`

---

<a id="e-acc-bank-309"></a>

### E-ACC-BANK-309 · Vote on formats

`calculation` · trigger `called-by:BankStatementImportLog.recompute_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Count each truthy date format starting with a zero vote for day/month/four-digit year. For amounts a truthy raw withdrawal or deposit votes separate columns and ends that row. Otherwise ignore absent amount. Vote first for a validated amount marker, then for a trimmed lowercased direction containing deposit or withdrawal, then exactly c or d, then containing cr, dr or debit, otherwise signed amount.

**Conditions**

- A truthy separate value or amount is needed for an amount vote.
- The first applicable mode wins within each row.

**Formula**

Winning frequency = maximum occurrence count for each format family.

**Evidence** [bank_statement_import_log.py L1125–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1125-L1184) `get_file_properties`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_sparsely_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_deposit_withdrawal_type_column`, `TestBankStatementImportLog.test_unrecognised_type_column_falls_back_to_signed_amount`, `TestBankStatementImportLog.test_blank_transaction_type_cell`

---

<a id="e-acc-bank-310"></a>

### E-ACC-BANK-310 · Resolve format ties

`defaulting` · trigger `called-by:BankStatementImportLog.recompute_properties` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

For date ties prefer the seeded day/month/four-digit year then first seen. Amount ties prefer separate columns, embedded markers, signed numbers, cr/dr direction, deposit/withdrawal direction then c/d direction. Without votes use signed numbers. Any embedded marker promotes a signed winner to embedded mode but does not displace another winning mode.

**Conditions**

- The marker override applies only to a signed winner when an embedded marker occurred.

**Evidence** [bank_statement_import_log.py L1132–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1132-L1145) `get_file_properties`; [bank_statement_import_log.py L1183–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1183-L1198) `get_file_properties`

**Tests cited** `TestBankStatementImportLog.test_sparsely_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_dr_only_statement_treats_unmarked_rows_as_deposits`, `TestBankStatementImportLog.test_leading_cr_dr_markers`, `TestBankStatementImportLog.test_partially_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_unrecognised_type_column_falls_back_to_signed_amount`

---

<a id="e-acc-bank-311"></a>

### E-ACC-BANK-311 · Embedded marker direction

`calculation` · trigger `called-by:compute_final_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

In embedded mode a cr marker makes a deposit and dr a withdrawal regardless of sign. An unmarked positive amount is a deposit only if the statement’s only observed marker is dr. Otherwise it is a withdrawal. A negative unmarked amount reverses that default. Invalid amounts become zero.

**Conditions**

- Embedded marker mode is selected.
- Only unmarked values use the set of markers and sign.

**Formula**

Chosen side = absolute parsed amount. Opposite side = zero.

**Evidence** [bank_statement_import_log.py L822–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L822-L834) `compute_final_transactions`; [bank_statement_import_log.py L841–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L841-L856) `compute_final_transactions.parse_amount`

**Tests cited** `TestBankStatementImportLog.test_sparsely_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_dr_only_statement_treats_unmarked_rows_as_deposits`, `TestBankStatementImportLog.test_leading_cr_dr_markers`, `TestBankStatementImportLog.test_partially_marked_cr_dr_amount_column`

---

<a id="e-acc-bank-312"></a>

### E-ACC-BANK-312 · Split and signed amounts

`calculation` · trigger `called-by:compute_final_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

In separate-column mode parse both fields independently and retain their signs or nulls. In signed mode a positive amount is a deposit and a negative amount is a withdrawal. Treat invalid signed amounts as zero.

**Conditions**

- Separate or signed amount mode applies.

**Formula**

Signed deposit = max(amount, zero). Signed withdrawal = max(−amount, zero).

**Evidence** [bank_statement_import_log.py L835–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L835-L839) `compute_final_transactions.parse_amount`; [bank_statement_import_log.py L858–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L858-L865) `compute_final_transactions.parse_amount`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_unrecognised_type_column_falls_back_to_signed_amount`

---

<a id="e-acc-bank-313"></a>

### E-ACC-BANK-313 · Direction-column amounts

`calculation` · trigger `called-by:compute_final_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Trim and lowercase the debit or credit field, treating blank as empty. Deposit when it contains cr in cr/dr mode, equals c in c/d mode or contains deposit in word mode. Otherwise withdraw in those modes, including blank directions. An unknown mode returns two zeros.

**Conditions**

- A direction-column mode selects its own deposit predicate.

**Formula**

Selected amount = absolute parsed amount or zero. The other side is zero.

**Evidence** [bank_statement_import_log.py L867–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L867-L881) `compute_final_transactions.parse_amount`

**Tests cited** `TestBankStatementImportLog.test_deposit_withdrawal_type_column`, `TestBankStatementImportLog.test_blank_transaction_type_cell`

---

<a id="e-acc-bank-314"></a>

### E-ACC-BANK-314 · Finalize rows

`state` · trigger `called-by:BankStatementImportLog.get_final_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Preserve input order and row fields. Replace dates with year-month-day using datetime formatting directly or parsing text with the chosen format first. Overwrite withdrawal and deposit with the split amounts.

**Conditions**

- Each detected row is processed.

**Evidence** [bank_statement_import_log.py L883–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L883-L901) `compute_final_transactions`

**Tests cited** `TestBankStatementImportLog.test_sample_statement_import_log`, `TestBankStatementImportLog.test_sparsely_marked_cr_dr_amount_column`, `TestBankStatementImportLog.test_deposit_withdrawal_type_column`

---

<a id="e-acc-bank-315"></a>

### E-ACC-BANK-315 · PDF union

`calculation` · trigger `called-by:get_statement_details` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Treat missing PDF table data as an empty list, decode strings as JSON and accept already decoded tables. Rebuild each included table and append its transactions in table order without sorting or deduplication. Missing inclusion flags mean included.

**Conditions**

- Explicitly excluded tables contribute nothing.

**Formula**

Final sequence = concatenation of included table results.

**Evidence** [bank_statement_import_log.py L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L334-L340) `BankStatementImportLog.get_pdf_tables`; [bank_statement_import_log.py L416–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L416-L424) `BankStatementImportLog.get_pdf_final_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-316"></a>

### E-ACC-BANK-316 · Prepare PDF page previews

`automation` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Read content and password, extract tables and render only distinct pages with tables. Hold the PNG bytes per page temporarily, record each table’s render scale and initialize image URLs to null.

**Conditions**

- The log uses a PDF attachment.

**Evidence** [bank_statement_import_log.py L342–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L342-L366) `BankStatementImportLog.prepare_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-317"></a>

### E-ACC-BANK-317 · PDF initial mapping

`defaulting` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Score each table independently. At a score of at least two use the detected header and its labels. Otherwise use a null header and infer columns from contents. Build transactions and formats per table, compute inclusion and serialize the full list.

**Conditions**

- The score threshold chooses label or content mapping.

**Evidence** [bank_statement_import_log.py L367–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L367-L381) `BankStatementImportLog.prepare_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_headerless_content_mapping`, `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-318"></a>

### E-ACC-BANK-318 · Attach private PDF images

`state` · trigger `after_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Once a PDF import log has its permanent name, the system attaches pending page images privately and stores their URLs in the table data. It skips this work if there are no pending images.

**Conditions**

- The inserted log is PDF and pending images exist.

**Steps**

1. After the PDF log receives its final name, create a private File per pending page with the log name and page number in its PNG filename, bypassing file insertion permission.
2. Assign URLs by page, update serialized tables without changing modification time and clear pending images.
3. With no pending bytes do nothing.

**Evidence** [bank_statement_import_log.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L108-L113) `BankStatementImportLog.after_insert`; [bank_statement_import_log.py L383–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L383-L397) `BankStatementImportLog.attach_pdf_page_images`; [bank_statement_import_log.py L399–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L399-L414) `BankStatementImportLog.save_page_image`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-319"></a>

### E-ACC-BANK-319 · PDF summary formats

`calculation` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Concatenate rebuilt transactions from included tables, defaulting missing inclusion flags to true. Use the first nonempty table’s formats while the date format is unset. Fall back to day/month/four-digit year and separate amount columns. Count all final rows.

**Conditions**

- Excluded tables do not contribute and only a nonempty table seeds formats.

**Formula**

Count = combined final row count.

**Evidence** [bank_statement_import_log.py L426–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L426-L442) `BankStatementImportLog.set_pdf_summary`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_pdf_full_lifecycle`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`

---

<a id="e-acc-bank-320"></a>

### E-ACC-BANK-320 · PDF totals and dates

`calculation` · trigger `called-by:BankStatementImportLog.before_insert` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Add each positive withdrawal to debits and each positive deposit to credits and count them separately. Among dated rows keep the minimum and maximum days and take the numeric balance from the last row on the maximum day. Leave missing endpoints null. Return the combined transactions.

**Conditions**

- Only positive amounts enter totals.
- Only dated rows affect dates and closing balance.

**Formula**

Each total = sum of positive values on its side. Each count = number of positive values on that side.

**Evidence** [bank_statement_import_log.py L444–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L444-L477) `BankStatementImportLog.set_pdf_summary`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`

---

<a id="e-acc-bank-321"></a>

### E-ACC-BANK-321 · Save table changes

`state` · trigger `called-by:update_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Serialize the supplied tables, recompute the log summary from those tables and save the log in that order.

**Evidence** [bank_statement_import_log.py L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L479-L486) `BankStatementImportLog.apply_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`, `TestBankStatementImportLog.test_pdf_set_table_header`

---

<a id="e-acc-bank-322"></a>

### E-ACC-BANK-322 · Guard final import

`validation` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.BankStatementImportLog.insert_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

POST silently returns for a Completed log. Otherwise recheck company ownership and enabled state and resolve currency from the linked ledger. Rebuild transactions from included PDF tables or reread and normalize the grid.

**Conditions**

- The log is not Completed and the company account is enabled.

**Refused when**

- A noncompany account prompts for company account selection.
- A disabled account prompts for reactivation.

**Evidence** [bank_statement_import_log.py L488–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L488-L518) `BankStatementImportLog.insert_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-323"></a>

### E-ACC-BANK-323 · Insert statement transactions

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.BankStatementImportLog.insert_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

When the statement passes the import checks, the importer creates and submits a separate Bank Transaction for each final row. Each starts as Unreconciled. The insertion loop does not recover from individual row failures.

**Conditions**

- Final import passed its guards and produced rows.

**Steps**

1. For each final row create and submit a Bank Transaction with initial Unreconciled status, date, account, withdrawal, deposit, description, reference, transaction type, ledger currency and account company.
2. The creation payload omits fee and counterparty fields.
3. No conflict check or per-row exception recovery occurs in this loop.

**Evidence** [bank_statement_import_log.py L520–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L520-L538) `BankStatementImportLog.insert_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-324"></a>

### E-ACC-BANK-324 · Statement insertion progress

`automation` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.BankStatementImportLog.insert_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

After each submission publish progress scoped to the log with current and total counts. Always publish a final 100 percent event with both counts equal to total, even with zero rows or a prior completion event.

**Conditions**

- Per-row events follow successful submissions.
- The final event follows normal loop completion.

**Formula**

Progress = nearest integer to current ÷ total × 100 with ties to even.

**Evidence** [bank_statement_import_log.py L538–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L538-L560) `BankStatementImportLog.insert_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-325"></a>

### E-ACC-BANK-325 · Finish statement import

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.BankStatementImportLog.insert_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

After inserting the transactions, the importer records a closing balance only if both the amount and end date are available. A zero amount qualifies. Missing balance information does not prevent rule evaluation or completion of the log.

**Conditions**

- Both balance and end day are required only for balance recording.
- Insertion must reach completion.

**Steps**

1. With a non-null closing balance including zero and an end date call the internal closing balance writer for the account and normalized end day.
2. Regardless of balance, request ordinary rule evaluation, set Completed and save the log.

**Porting notes**

- The evaluation enqueue precedes final save and has no explicit after-commit option.

**Evidence** [bank_statement_import_log.py L562–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L562-L572) `BankStatementImportLog.insert_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-326"></a>

### E-ACC-BANK-326 · Rebuild a PDF table

`calculation` · trigger `called-by:BankStatementImportLog.get_pdf_final_transactions` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Index each truthy non-skipped target by column position, with later duplicates winning. Extract rows using the table header, redetect formats and normalize the rows. Return the resulting transactions and both formats. Missing dates produce no accepted rows.

**Conditions**

- Only truthy mapped targets other than Do not import participate.

**Formula**

The output is the formatted sequence of qualifying rows for this table.

**Evidence** [bank_statement_import_log.py L904–920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L904-L920) `build_table_transactions`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_pdf_junk_table_excluded`, `TestBankStatementImportLog.test_pdf_table_without_description_still_importable`

---

<a id="e-acc-bank-327"></a>

### E-ACC-BANK-327 · Initial PDF inclusion

`defaulting` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Initially select a PDF table only if it produced transactions and has a Description mapping. The description requirement concerns initial selection, so users can still include a table without that column.

**Conditions**

- At least one transaction and a Description mapping are required.

**Evidence** [bank_statement_import_log.py L923–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L923-L940) `should_include_table`

**Tests cited** `TestBankStatementImportLog.test_pdf_junk_table_excluded`, `TestBankStatementImportLog.test_pdf_summary_box_not_auto_included`, `TestBankStatementImportLog.test_pdf_table_without_description_still_importable`

---

<a id="e-acc-bank-328"></a>

### E-ACC-BANK-328 · Normalize PDF cells

`defaulting` · trigger `called-by:extract_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Turn null into an empty string. Otherwise convert to text, replace each newline by a space and trim both ends.

**Conditions**

- Null cells bypass string conversion.

**Evidence** [bank_statement_import_log.py L943–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L943-L947) `_clean_cell`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`

---

<a id="e-acc-bank-329"></a>

### E-ACC-BANK-329 · PDF access checks

`validation` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Require pdfplumber support. Inspect the bytes with the PDF reader and for encrypted input attempt decryption with the supplied password or an empty string. Unencrypted files skip this check.

**Conditions**

- The parser dependency is required and encrypted files must decrypt.

**Refused when**

- A missing parser reports that PDF support needs the library.
- A failed decrypt prompts for the correct account statement password.

**Evidence** [bank_statement_import_log.py L950–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L950-L979) `extract_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_password_protected`

---

<a id="e-acc-bank-330"></a>

### E-ACC-BANK-330 · Extract page tables

`integration` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

The PDF importer detects tables separately on each page. Only pages with no initial detections get a second attempt using text on both axes. Empty tables are discarded without renumbering the retained tables.

**Conditions**

- A table needs at least one nonempty cleaned row.
- Fallback requires no initially detected tables.

**Steps**

1. Open with password or blank and enumerate pages starting at one.
2. Try default table detection, using text strategies on both axes only if no tables are found on that page.
3. Clean cells and discard empty rows and empty tables.
4. Keep each table separately with its original zero-based page-local index, page number, rows, bounding box and page dimensions rounded to two decimal places.

**Refused when**

- No usable table anywhere causes a detection error explaining that scanned images lack OCR support.

**Evidence** [bank_statement_import_log.py L980–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L980-L1015) `extract_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_multi_page_kept_separate_and_unioned`, `TestBankStatementImportLog.test_pdf_junk_table_excluded`, `TestBankStatementImportLog.test_pdf_no_tables_detected`

---

<a id="e-acc-bank-331"></a>

### E-ACC-BANK-331 · Crop a table region

`calculation` · trigger `called-by:reextract_pdf_table` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Use the one-based page and top-left PDF point coordinates. Clamp left and top into page bounds then impose at least one point of width and height after limiting right and bottom. Extract one cropped table with default then text strategies, clean cells and remove empty rows.

**Conditions**

- Text extraction is retried only for a falsy default result.

**Edge cases**

- A start on a far page edge can push the opposite edge beyond the page.

**Formula**

Right = max(left + 1, min(requested right, width)). Bottom = max(top + 1, min(requested bottom, height)).

**Evidence** [bank_statement_import_log.py L1018–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1018-L1041) `extract_table_in_bbox`

**Tests cited** `TestBankStatementImportLog.test_pdf_reextract_table_from_bbox`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`

---

<a id="e-acc-bank-332"></a>

### E-ACC-BANK-332 · Rasterize table pages

`calculation` · trigger `called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Open the PDF with password or blank and render only requested one-based pages to PNG at a default resolution of 150. Return page-indexed image bytes and pixels per PDF point.

**Conditions**

- Only page numbers in the requested set are rendered.

**Formula**

Scale = resolution ÷ 72.0 rounded to four decimal places.

**Evidence** [bank_statement_import_log.py L1044–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1044-L1062) `render_pdf_pages`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-333"></a>

### E-ACC-BANK-333 · Statement details

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.get_statement_details` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

GET requires document access and returns the log, display format, conflicts and normalized transactions. Translate day, numeric month, long and short year, abbreviated and full month and hour, minute and second directives to DD, MM, YYYY, YY, MMM, MMMM, HH, mm and ss respectively. Return stored tables and empty raw data for PDF or reread the grid and return its raw rows otherwise.

**Conditions**

- The caller has document access and the extension selects the response shape.

**Refused when**

- Denied document access prevents preview.

**Evidence** [bank_statement_import_log.py L1201–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1201-L1253) `get_statement_details`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`, `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-334"></a>

### E-ACC-BANK-334 · Date overlap advisory

`integration` · trigger `called-by:get_statement_details` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

List all submitted transactions on the bank account between both statement dates inclusive, ordered by date. Return name, date, withdrawal, deposit, description, reference and currency. No amount or reference equality is required.

**Conditions**

- The account matches, the parent is submitted and the date is in range.

**Evidence** [bank_statement_import_log.py L1400–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1400-L1416) `check_for_conflicts`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-335"></a>

### E-ACC-BANK-335 · Replace PDF tables

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.update_pdf_tables` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

A user with write access can replace the PDF tables on an unfinished statement log. The endpoint accepts structured tables or serialized input and returns the refreshed statement details.

**Conditions**

- The log is writable and not Completed.

**Steps**

1. POST requires log write access and an unfinished import.
2. Accept a list or decode JSON text, apply the supplied tables and return refreshed statement details.

**Refused when**

- Write denial blocks replacement.
- Completed logs are rejected as already imported.

**Evidence** [bank_statement_import_log.py L1256–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1256-L1273) `update_pdf_tables`

**Tests cited** `TestBankStatementImportLog.test_pdf_full_lifecycle`

---

<a id="e-acc-bank-336"></a>

### E-ACC-BANK-336 · Re-extract PDF selection

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.reextract_pdf_table` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

POST requires write access and an unfinished log. Decode a textual box, convert page and table index to integers and extract the region with numeric coordinates and account password. For the matching page and table replace rows and record the supplied coordinates rounded to two places.

**Conditions**

- The log is writable and not Completed.
- Only a matching page and table receive replacements.

**Refused when**

- Missing write permission blocks cropping.
- An already imported log refuses cropping.

**Evidence** [bank_statement_import_log.py L1276–1307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1276-L1307) `reextract_pdf_table`

**Tests cited** `TestBankStatementImportLog.test_pdf_reextract_table_from_bbox`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`

---

<a id="e-acc-bank-337"></a>

### E-ACC-BANK-337 · Remap after cropping

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.reextract_pdf_table` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Compare maximum old and new row widths, defaulting empty widths to zero. Preserve an existing mapping if widths agree, otherwise redetect from headers scoring at least two or use no header and content guesses. Refresh formats on the first matched table, keep inclusion unchanged, save tables and return details even if no table matched.

**Conditions**

- A page and index match is required for changes.
- Changed width or missing mapping triggers detection.

**Evidence** [bank_statement_import_log.py L1299–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1299-L1323) `reextract_pdf_table`

**Tests cited** `TestBankStatementImportLog.test_pdf_reextract_table_from_bbox`, `TestBankStatementImportLog.test_pdf_reextract_changed_bbox_updates_rows_and_transactions`

---

<a id="e-acc-bank-338"></a>

### E-ACC-BANK-338 · Change PDF header

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.set_pdf_table_header` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

On a writable unfinished statement log, the endpoint changes the header of the first table matching the requested page and table indices. An invalid row clears the header but retains the mappings. Even a request that matches no table returns refreshed details.

**Conditions**

- The log is writable and not Completed.
- An in-range row with meaningful labels is required to replace mappings.

**Steps**

1. POST requires write access to an unfinished log.
2. Convert indices to integers.
3. On the first matching page and table assign an in-range header, replacing mappings only when meaningful.
4. Otherwise clear the header to null and preserve mappings.
5. Refresh formats for the match, apply the tables and return details even without a match.

**Refused when**

- Missing write rights deny the change.
- Completed imports refuse header editing.

**Evidence** [bank_statement_import_log.py L1326–1364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1326-L1364) `set_pdf_table_header`

**Tests cited** `TestBankStatementImportLog.test_pdf_set_table_header`

---

<a id="e-acc-bank-339"></a>

### E-ACC-BANK-339 · Edit grid mappings

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.update_column_mapping` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

POST accepts a decoded list or JSON text on an unfinished log. Apply the column mapping, save and return refreshed details. There is no separate explicit write check before applying the mapping.

**Conditions**

- The log is not Completed.

**Refused when**

- An already imported statement refuses remapping.

**Evidence** [bank_statement_import_log.py L1367–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1367-L1381) `update_column_mapping`

**Tests cited** `TestBankStatementImportLog.test_csv_update_column_mapping`

---

<a id="e-acc-bank-340"></a>

### E-ACC-BANK-340 · Edit grid header

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.set_header_index` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

POST converts the header index to an integer, applies the override on an unfinished log, saves and returns refreshed details. There is no separate explicit write check before applying the override.

**Conditions**

- The log is not Completed.

**Refused when**

- A completed statement refuses header editing.

**Evidence** [bank_statement_import_log.py L1384–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1384-L1397) `set_header_index`

**Tests cited** `TestBankStatementImportLog.test_csv_set_header_index_preserves_mapping`

---

<a id="e-acc-bank-341"></a>

### E-ACC-BANK-341 · Importer navigation

`integration` · trigger `client` · applies to Bank Statement Import Log, Bank Statement Import Log Column Map · confidence high

Refreshing the log form directs users to the statement importer under the banking application.

**Evidence** [bank_statement_import_log.js L4–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.js#L4-L11) `<module>`

---

<a id="e-acc-bank-342"></a>

### E-ACC-BANK-342 · Generate a cheque format

`permission` · trigger `api:erpnext.accounts.doctype.cheque_print_template.cheque_print_template.create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

POST restricts generation to System Manager. Load the named template and reuse a same-named Print Format if present. Otherwise initialize a nonstandard custom Jinja format for Payment Entry under that name.

**Conditions**

- The caller passes the System Manager gate.
- Creation requires no existing same-name format.

**Refused when**

- An unauthorized caller is refused format generation.

**Evidence** [cheque_print_template.py L52–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L52-L69) `create_or_update_cheque_print_format`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`, `TestChequePrintTemplate.test_print_format_identity_permissions`

---

<a id="e-acc-bank-343"></a>

### E-ACC-BANK-343 · Physical cheque layout

`defaulting` · trigger `api:erpnext.accounts.doctype.cheque_print_template.cheque_print_template.create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

Use zero padding, configured cheque width and height and absolute top and left offsets in centimeters. Shift the whole layout vertically by the starting position only for A4. Place formatted reference date, escaped bank account number, party name, words, figures and company as signatory. When enabled add a centered bordered payee marking two centimeters wide with escaped configured text or translated fallback. Account, party and signature have six-centimeter minimum widths and figures four. Wrap words using configured width and line height.

**Conditions**

- A4 alone uses the vertical offset.
- The marking requires `is_account_payable`.

**Settings**

- Cheque Print Template `cheque_size` controls offset and `message_to_show` supplies marking text.

**Evidence** [cheque_print_template.py L71–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L71-L111) `create_or_update_cheque_print_format`; [cheque_print_template.py L121–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L121-L147) `create_or_update_cheque_print_format`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`

---

<a id="e-acc-bank-344"></a>

### E-ACC-BANK-344 · Printed amount selection

`calculation` · trigger `api:erpnext.accounts.doctype.cheque_print_template.cheque_print_template.create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

For Receive express the received amount in words using target account currency and format the received field numerically. Every other payment type uses the paid amount and source account currency. Generate words at rendering time.

**Conditions**

- Receive uses the target side and other types use the source side.

**Formula**

Printed value = received amount for Receive, otherwise paid amount.

**Evidence** [cheque_print_template.py L109–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L109-L120) `create_or_update_cheque_print_format`

**Tests cited** `TestChequePrintTemplate.test_cheque_amount_currency_and_print_language`

---

<a id="e-acc-bank-345"></a>

### E-ACC-BANK-345 · Prove existing format ownership

`validation` · trigger `api:erpnext.accounts.doctype.cheque_print_template.cheque_print_template.create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

Require a generated-format flag and a Payment Entry target. With a stored creation timestamp, compare normalized creation times. Without one require a nonstandard custom Jinja format with raw printing disabled and equal normalized signatures under the template message. New formats skip this check.

**Conditions**

- A format already exists.
- A stored timestamp takes priority over legacy signature recognition.

**Refused when**

- An existing format failing any ownership requirement must be renamed before generation can proceed.

**Evidence** [cheque_print_template.py L149–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L149-L171) `create_or_update_cheque_print_format`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`, `TestChequePrintTemplate.test_print_format_identity_permissions`

---

<a id="e-acc-bank-346"></a>

### E-ACC-BANK-346 · Canonicalize cheque layout

`calculation` · trigger `called-by:create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

Treat absent HTML as empty. Remove at most the first generator-shaped payee span with the expected borders, width, centering, absolute placement and whitespace if it contains escaped JSON text, plain text without angle or curly brackets or the exact configured message. Normalize centimeter top, left, width, height and line-height values to zero, collapse whitespace, trim and remove gaps between tags.

**Conditions**

- A payee region must match the generated structure to be removed.
- Dimension names cannot be preceded by a word character or hyphen.

**Steps**

1. Look for a span with a double-quoted style attribute. The top and left declarations use centimeter values with no space after the colon, a trailing semicolon each and a single space between declarations.
2. Require a newline and three tabs before the bottom and top border declarations, in that order. Both borders are solid and one pixel thick. Only the bottom declaration has a space after its colon. The declarations touch at the separating semicolon.
3. Require a width of two centimeters, centered text and absolute positioning, in that order. Each declaration starts after a semicolon and a space. Only the positioning value has a leading space. The style ends with a semicolon.
4. Require a newline and four tabs before the message and a newline and two tabs before the closing span. Remove only the first match. A supplied nonempty message is matched literally.
5. For a recognized dimension allow zero or one space after the colon and replace the number and its optional leading space with zero, retaining the centimeter unit. Then normalize whitespace and remove whitespace between adjacent tags.

**Formula**

A recognized dimension accepts an optional minus, digits, optional fraction and optional lowercase exponent with optional sign.

**Evidence** [cheque_print_template.py L185–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L185-L202) `get_cheque_print_format_signature`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`

---

<a id="e-acc-bank-347"></a>

### E-ACC-BANK-347 · Recognize older cheque fields

`defaulting` · trigger `called-by:create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

Canonical signatures equate the old account number fallback with the escaped bank number fallback. Normalize the earlier paid-or-received base word conversions with or without company currency and the current direction-aware conversion to the stored words marker. Equate the old formatted base amount fallback with current direction-aware numeric formatting. Other markup stays distinct.

**Conditions**

- Only the recognized literal template expressions are substituted.

**Evidence** [cheque_print_template.py L204–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L204-L217) `get_cheque_print_format_signature`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`

---

<a id="e-acc-bank-348"></a>

### E-ACC-BANK-348 · Record generated identity

`state` · trigger `api:erpnext.accounts.doctype.cheque_print_template.cheque_print_template.create_or_update_cheque_print_format` · applies to Cheque Print Template · confidence high

After creating a cheque print format or verifying ownership of an existing format, the system saves the markup and records the format’s creation time on the template. The caller receives the saved format.

**Conditions**

- Format creation or ownership checks succeeded.

**Steps**

1. Save the generated markup with permission bypass and directly set the template’s generated flag and format creation timestamp.
2. Return the saved format.

**Evidence** [cheque_print_template.py L173–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L173-L182) `create_or_update_cheque_print_format`

**Tests cited** `TestChequePrintTemplate.test_generated_print_format_ownership`, `TestChequePrintTemplate.test_print_format_identity_permissions`

---

<a id="e-acc-bank-349"></a>

### E-ACC-BANK-349 · Find legacy cheque messages

`permission` · trigger `called-by:patches.txt` · applies to Cheque Print Template · confidence high

Only System Manager may inspect matching nonstandard custom Jinja Payment Entry formats with raw printing off. Stop without templates. Find the payee region between the generated borders and reference-date span. Prefer the template’s saved message, otherwise build a reusable set of the fallback and its translations across all languages.

**Conditions**

- A format shares its name with a template and meets all format flags.

**Refused when**

- Missing System Manager rights block the legacy update.

**Evidence** [cheque_print_template.py L220–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L220-L254) `update_existing_cheque_print_formats`; [patches.txt L544–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches.txt#L544-L544) `<module>`

---

<a id="e-acc-bank-350"></a>

### E-ACC-BANK-350 · Escape recognized payee text

`state` · trigger `called-by:patches.txt` · applies to Cheque Print Template · confidence high

Compare captured text against the saved message or fallback translations and their escaped JSON forms. Log an item for manual review and preserve HTML when the match is missing or ambiguous. Skip already escaped matches. For a recognized raw match replace only the captured text with the escaped expression and save.

**Conditions**

- Only an exact raw match is rewritten.

**Evidence** [cheque_print_template.py L249–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L249-L282) `update_existing_cheque_print_formats`

---

<a id="e-acc-bank-351"></a>

### E-ACC-BANK-351 · Cheque preview

`defaulting` · trigger `client` · applies to Cheque Print Template · confidence high

For saved templates show a centimeter-positioned mock cheque with optional scanned image background, sample amount 1000 and escaped payee text when enabled. Offer creation or update according to the generated flag only to System Managers.

**Conditions**

- The template is saved.
- A scan enables the background and the role gates the action.

**Evidence** [cheque_print_template.js L6–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.js#L6-L66) `<module>`

---

<a id="e-acc-bank-352"></a>

### E-ACC-BANK-352 · Cheque generation action

`validation` · trigger `client` · applies to Cheque Print Template · confidence high

Require a clean form before requesting generation. Freeze interaction until completion. On initial creation open the returned format, otherwise reload the template and confirm update. Always restore interaction.

**Conditions**

- The template is clean and its previous generated flag selects the result action.

**Refused when**

- Unsaved edits prompt for a save before creating or updating.

**Evidence** [cheque_print_template.js L70–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.js#L70-L98) `<module>`

---

<a id="e-acc-bank-353"></a>

### E-ACC-BANK-353 · Provider validation order

`automation` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Currency exchange settings always receive the provider defaults before validation. Tests, installation and the setup wizard skip live checks. Outside those contexts even a disabled configuration must pass the parameter and result checks.

**Conditions**

- Tests, installation or setup wizard suppress the live checks.

**Steps**

1. Set provider defaults first, even in tests, installation and setup wizard.
2. Skip the live parameter and result checks in those three contexts only.
3. Otherwise run both in order without a disabled-state exemption.

**Evidence** [currency_exchange_settings.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L38-L43) `CurrencyExchangeSettings.validate`

---

<a id="e-acc-bank-354"></a>

### E-ACC-BANK-354 · Conversion provider defaults

`defaulting` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

For exchangerate.host require the access key before replacing both tables. Resolve the endpoint, set the single result key to result and add parameters for access key, unit amount, transaction date, source and target using keys `access_key`, amount, date, from and to respectively.

**Conditions**

- The provider is exchangerate.host.

**Settings**

- Currency Exchange Settings `access_key` supplies provider authorization.

**Refused when**

- An absent key prevents saving and identifies the provider.

**Evidence** [currency_exchange_settings.py L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L53-L71) `CurrencyExchangeSettings.set_parameters_and_result`

---

<a id="e-acc-bank-355"></a>

### E-ACC-BANK-355 · Frankfurter parameters

`defaulting` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

For frankfurter.dev or frankfurter.app reset both tables and use base for the source and symbols for the target. Traverse rates then target currency. For frankfurter.dev version two reset both, send date and read rate directly. Each preset refreshes its endpoint. Unrecognized providers retain their configuration.

**Conditions**

- One of the recognized Frankfurter identifiers is selected.

**Evidence** [currency_exchange_settings.py L72–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L72-L88) `CurrencyExchangeSettings.set_parameters_and_result`

---

<a id="e-acc-bank-356"></a>

### E-ACC-BANK-356 · Provider endpoint registry

`defaulting` · trigger `api:erpnext.accounts.doctype.currency_exchange_settings.currency_exchange_settings.get_api_endpoint` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Return null for absent or unknown providers. Use api.exchangerate.host/convert for exchangerate.host, api.frankfurter.app/&#123;transaction_date&#125; for frankfurter.app, api.frankfurter.dev/v1/&#123;transaction_date&#125; for frankfurter.dev and api.frankfurter.dev/v2/rate/&#123;from_currency&#125;/&#123;to_currency&#125; for frankfurter.dev - v2. Prefix HTTPS by default and HTTP only on request.

**Conditions**

- A known provider is required for a result.

**Settings**

- The `use_http` argument selects unencrypted HTTP.

**Evidence** [currency_exchange_settings.py L127–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L127-L149) `get_api_endpoint`

---

<a id="e-acc-bank-357"></a>

### E-ACC-BANK-357 · Test provider request

`validation` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Format each parameter value and endpoint with today’s date, USD source and INR target. Later equal parameter keys overwrite earlier ones. Issue a GET, check HTTP status and decode JSON. Return response and decoded value.

**Conditions**

- The live settings check runs outside bypass contexts.

**Settings**

- Site `currency_exchange_request_timeout` uses 10 seconds when falsy.

**Refused when**

- A request exception during the GET is reported with its cause.
- A failing status or invalid JSON propagates outside that handler.

**Evidence** [currency_exchange_settings.py L90–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L90-L111) `CurrencyExchangeSettings.validate_parameters`

---

<a id="e-acc-bank-358"></a>

### E-ACC-BANK-358 · Test response path

`validation` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Starting at the decoded value, index successive keys formatted with today, USD and INR. Require a strictly positive finite integer or float excluding booleans and numeric strings. Only after success set the stored URL to the actual response URL.

**Conditions**

- The sample request yielded a decoded response.

**Refused when**

- A path traversal failure reports an invalid key and response text.
- Boolean, nonnumeric, nonfinite and nonpositive results are rejected as invalid rates.

**Evidence** [currency_exchange_settings.py L113–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L113-L124) `CurrencyExchangeSettings.validate_result`

---

<a id="e-acc-bank-359"></a>

### E-ACC-BANK-359 · Invalidate provider cache

`state` · trigger `on_update` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Delete keys with the currency exchange rate prefix immediately and register the same deletion after commit. The second deletion catches old rates cached concurrently before commit.

**Evidence** [currency_exchange_settings.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L45-L51) `CurrencyExchangeSettings.on_update`; [currency_exchange_settings.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L46-L47) `CurrencyExchangeSettings.on_update.clear_rates`

**Tests cited** `TestCurrencyExchangeSettings.test_clear_provider_rates_after_commit`, `TestCurrencyExchangeSettings.test_provider_cache_is_isolated_between_sites`

---

<a id="e-acc-bank-360"></a>

### E-ACC-BANK-360 · Interactive provider presets

`defaulting` · trigger `client` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Changing provider or HTTP selection requests an endpoint. A falsy response preserves current fields. Otherwise clear both tables and replace the endpoint. For exchangerate.host add date, from and to with result, omitting access key and amount here. For the older Frankfurter variants add base and symbols with rates then target currency. For version two add date with rate. Refresh all fields.

**Conditions**

- Only a truthy endpoint triggers replacement.

**Evidence** [currency_exchange_settings.js L4–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.js#L4-L63) `<module>`

---
