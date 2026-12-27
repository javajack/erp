---
title: "E-ACC-RPT-CORE-2: rules 124 to 220"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 2), part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Financial statements, ledgers and receivable or payable reports (part 2)](/kb/accounting/e-acc-rpt-core-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-2-124"></a>

### E-ACC-RPT-CORE-2-124 · General Ledger: account, cost centre, voucher and project conditions

`report` · trigger `called-by:get_gl_entries` · applies to General Ledger · confidence high

Chosen accounts include all accounts inside their tree ranges, and chosen cost centres all cost centres inside theirs; an unknown cost centre is refused by the helper. A voucher number and an against voucher number match exactly. Chosen projects match exactly.

**Evidence** [general_ledger.py L247–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L247-L260) `get_conditions`; [general_ledger.py L327–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L327-L328) `get_conditions`; [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

---

<a id="e-acc-rpt-core-2-125"></a>

### E-ACC-RPT-CORE-2-125 · General Ledger: accounts including descendants

`calculation` · trigger `called-by:get_conditions, trial_balance_for_party` · applies to General Ledger, Trial Balance for Party · confidence high

A comma separated text is split into names. An empty list gives nothing, so no account condition is applied. Otherwise the result is every account lying within the tree range of any chosen account, the chosen ones included.

**Evidence** [general_ledger.py L388–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L388-L407) `get_accounts_with_children`

---

<a id="e-acc-rpt-core-2-126"></a>

### E-ACC-RPT-CORE-2-126 · General Ledger: leaving out revaluation and system generated note journals

`report` · trigger `called-by:get_conditions` · applies to General Ledger · confidence high

With `ignore_err`, all submitted Journal Entries of the company of type Exchange Rate Revaluation or Exchange Gain Or Loss are excluded. With `ignore_cr_dr_notes`, all submitted system generated Journal Entries of type Credit Note or Debit Note are excluded as well. Neither selection is limited by date. The excluded journal names are matched against the voucher number of every ledger entry, whatever its voucher type. Names already in the exclusion list, including ones supplied by the caller, are kept when the note journals are added, but the revaluation selection replaces the list when it finds journals.

**Evidence** [general_ledger.py L262–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L262-L293) `get_conditions`; [general_ledger.py L272–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L272-L293) `get_conditions`

**Tests cited** `TestGeneralLedger.test_ignore_exchange_rate_journals_filter`, `TestGeneralLedger.test_ignore_cr_dr_notes_filter`

---

<a id="e-acc-rpt-core-2-127"></a>

### E-ACC-RPT-CORE-2-127 · General Ledger: party conditions

`report` · trigger `called-by:get_conditions` · applies to General Ledger · confidence high

Grouping by party without a party type limits entries to party types Customer and Supplier. A chosen party type and chosen parties restrict the entries to them.

**Evidence** [general_ledger.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L295-L302) `get_conditions`

**Tests cited** `TestGeneralLedger.test_categorize_by_party_separates_party_types`

---

<a id="e-acc-rpt-core-2-128"></a>

### E-ACC-RPT-CORE-2-128 · General Ledger: date range and when earlier entries are read

`report` · trigger `called-by:get_conditions` · applies to General Ledger · confidence high

Entries are limited to posting dates up to the to date. A lower limit of the from date applies when opening balance calculation is disabled, or when no account and no party is chosen and the grouping is neither by account nor by party. Otherwise all earlier entries are read for the opening balance. Entries flagged as opening pass both date limits unless Accounts Settings `ignore_is_opening_check_for_reporting` is set. Both limits are inclusive.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`.

**Edge cases**

- With opening balance calculation disabled and the opening check active, opening-flagged entries dated before the from date are still read and count in the opening figures.
- The account and party test is made after the chosen accounts have been expanded.

**Evidence** [general_ledger.py L245–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L245-L245) `get_conditions`; [general_ledger.py L304–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L304-L325) `get_conditions`; [general_ledger.py L585–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L585-L597) `get_accountwise_gle`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-129"></a>

### E-ACC-RPT-CORE-2-129 · General Ledger: finance book conditions

`report` · trigger `called-by:get_conditions` · applies to General Ledger · confidence high

With `include_default_book_entries`: a chosen finance book that differs from the company default book is refused when the company has one; otherwise entries of the chosen book, or of the default book when none is chosen, are read together with entries without a book. Without that option, only the chosen book plus entries without a book are read, or only entries without a book.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen; the user is told to untick the option.

**Evidence** [general_ledger.py L330–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L330-L346) `get_conditions`

---

<a id="e-acc-rpt-core-2-130"></a>

### E-ACC-RPT-CORE-2-130 · General Ledger: cancelled entries, permissions and dimensions

`permission` · trigger `called-by:get_conditions` · applies to General Ledger · confidence high

Cancelled entries are excluded unless `show_cancelled_entries` is set. The record-level access conditions of the current user on GL Entry are applied. Each enabled accounting dimension with a filter value restricts the entries to it, widened to descendants for a tree-shaped dimension; a dimension on Finance Book is ignored here.

**Evidence** [general_ledger.py L348–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L348-L371) `get_conditions`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

---

<a id="e-acc-rpt-core-2-131"></a>

### E-ACC-RPT-CORE-2-131 · General Ledger: supplier invoice number of rows

`defaulting` · trigger `called-by:get_data_with_opening_closing` · applies to General Ledger · confidence high

Every entry gets the supplier invoice number (`bill_no`) of the submitted Purchase Invoice named as its against voucher, or empty text when there is none or the number is blank.

**Evidence** [general_ledger.py L410–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L410-L413) `set_bill_no`; [general_ledger.py L665–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L665-L674) `get_supplier_invoice_details`

---

<a id="e-acc-rpt-core-2-132"></a>

### E-ACC-RPT-CORE-2-132 · General Ledger: opening, total and closing labels

`report` · trigger `called-by:get_data_with_opening_closing` · applies to General Ledger · confidence high

The summary rows carry translated labels Opening, Total and Closing (Opening + Total) in the account column, wrapped in single quotes.

**Evidence** [general_ledger.py L416–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L416-L431) `get_translated_labels_for_totals`; [general_ledger.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L428-L431) `get_data_with_opening_closing.add_total_to_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-133"></a>

### E-ACC-RPT-CORE-2-133 · General Ledger: grouping key

`data-model` · trigger `called-by:initialize_gle_map, get_accountwise_gle` · applies to General Ledger · confidence high

Entries are grouped by party type and party when categorising by party, by account for the consolidated voucher and account choices, and otherwise by voucher type and voucher number. Each group gets its own zero opening, total and closing figures and entry list, in the order the groups first appear.

**Evidence** [general_ledger.py L498–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L498-L504) `get_group_by_fields`; [general_ledger.py L511–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L511-L522) `initialize_gle_map`

**Tests cited** `TestGeneralLedger.test_categorize_by_voucher_separates_voucher_types`

---

<a id="e-acc-rpt-core-2-134"></a>

### E-ACC-RPT-CORE-2-134 · General Ledger: layout of the result rows

`report` · trigger `called-by:get_result` · applies to General Ledger · confidence high

The overall Opening row comes first and the overall Total and Closing rows last. In between: with no grouping, the entries of all groups; with consolidated voucher grouping, the consolidated rows; with any other grouping, for every group that has entries an empty row, the group opening, its entries, its total and its closing, followed by one final empty row. Group opening and closing rows are left out when grouping by voucher; group totals are always shown. Without grouping the entries are still clustered by voucher type and number, in the order each voucher first appears.

**Porting notes**

- The empty separator rows carry only the two transaction currency fields with no value.

**Evidence** [general_ledger.py L427–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L427-L463) `get_data_with_opening_closing`; [general_ledger.py L464–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L464-L487) `get_data_with_opening_closing`; [general_ledger.py L498–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L498-L504) `get_group_by_fields`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-135"></a>

### E-ACC-RPT-CORE-2-135 · General Ledger: which amounts are opening, period and closing

`calculation` · trigger `called-by:get_data_with_opening_closing` · applies to General Ledger · confidence high

An entry dated before the from date, or flagged as opening while neither `show_opening_entries` nor `disable_opening_balance_calculation` is set, adds to opening and closing. Else an entry dated up to the to date, or flagged opening with `show_opening_entries`, adds to total and closing and is listed. Other entries are ignored. Unless grouping is consolidated, both the group figures and the overall figures are updated. The tests are made in this order, so an opening-flagged entry dated after the to date still counts as opening when neither option is set.

**Edge cases**

- With `disable_opening_balance_calculation` set and `show_opening_entries` off, an opening-flagged entry dated after the to date is read but ignored.

**Evidence** [general_ledger.py L575–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L575-L605) `get_accountwise_gle`

---

<a id="e-acc-rpt-core-2-136"></a>

### E-ACC-RPT-CORE-2-136 · General Ledger: consolidation by voucher

`calculation` · trigger `called-by:get_data_with_opening_closing` · applies to General Ledger · confidence high

With consolidated voucher grouping, period entries are merged when they share posting date, voucher type and number, account, party type and party; also creation time when Accounts Settings `enable_immutable_ledger` is set, and also the dimensions, cost centre and project when dimensions are included. After merging, each merged row is added to the overall total and closing.

**Settings**

- Accounts Settings `enable_immutable_ledger` keeps separately created entries apart.

**Evidence** [general_ledger.py L534–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L534-L534) `get_accountwise_gle`; [general_ledger.py L606–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L606-L636) `get_accountwise_gle`

---

<a id="e-acc-rpt-core-2-137"></a>

### E-ACC-RPT-CORE-2-137 · General Ledger: adding and netting amounts

`calculation` · trigger `called-by:get_accountwise_gle` · applies to General Ledger · confidence high

Adding an entry to a figure sums debit, credit and the account currency debit and credit; transaction currency amounts are summed only into merged entry rows. The figure is netted when it is an opening or closing updated by an opening entry, or when `show_net_values_in_party_account` is set and its account type is Receivable or Payable: debit minus credit is placed as an absolute value on the debit side, or on the credit side when negative, and the other side is zero, in both currencies. Against voucher texts of merged entries are joined by a comma.

**Edge cases**

- A consolidated row made of a single entry is never netted, because netting happens only when a second entry is added.
- Totals rows without an account are not netted by the party account option.
- An opening or closing figure that was netted by an opening entry is not netted again by a later period entry added without the netting option.

**Evidence** [general_ledger.py L531–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L531-L573) `get_accountwise_gle.update_value_in_dict`; [general_ledger.py L590–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L590-L603) `get_accountwise_gle`

---

<a id="e-acc-rpt-core-2-138"></a>

### E-ACC-RPT-CORE-2-138 · General Ledger: translated texts and account types

`data-model` · trigger `called-by:get_accountwise_gle` · applies to General Ledger · confidence high

Voucher subtype, remarks and party type of every entry are translated before the entry is totalled or listed. The account types used for netting are those of all accounts of the company. The group of an entry is determined before this translation.

**Evidence** [general_ledger.py L579–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L579-L583) `get_accountwise_gle`; [general_ledger.py L639–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L639-L644) `get_account_type_map`; [general_ledger.py L531–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L531-L532) `get_accountwise_gle`

---

<a id="e-acc-rpt-core-2-139"></a>

### E-ACC-RPT-CORE-2-139 · General Ledger: running balance and row currencies

`calculation` · trigger `called-by:get_result` · applies to General Ledger · confidence high

The balance column is a running sum of debit minus credit that is reset to zero at every row without a posting date, such as summary and separator rows, before that row adds its own debit minus credit. A summary row therefore shows its own net amount, and the entries after a group or overall Opening row continue from the opening net. Where no Opening row precedes the entries of a group, they start from zero. Every row is stamped with the account currency and the presentation currency of the report.

**Formula**

balance = previous balance + debit - credit

**Evidence** [general_ledger.py L647–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L647-L662) `get_result_as_list`; [general_ledger.py L677–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L677-L680) `get_balance`

---

<a id="e-acc-rpt-core-2-140"></a>

### E-ACC-RPT-CORE-2-140 · Financial Ratios: shape and sign of the account rows used

`report` · trigger `called-by:get_gl_data` · applies to Account, GL Entry · confidence high

Each account row that feeds the ratios carries its period amounts as debit minus credit, with the sign reversed for root types whose normal side is Credit, rounded to 3 decimals. An account and its ancestors are kept only when the account has an amount at or above the currency zero cutoff in some period, because the ratios report does not set the show-zero option. When rows remain, a total row (with no parent account and no group flag) and an empty row are appended to each root type.

**Porting notes**

- The row fields for the account and its parent hold translated account names, which the later category lookup then uses as record names.

**Evidence** [financial_statements.py L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L498-L507) `prepare_data`; [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`; [financial_statements.py L540–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L540-L561) `add_total_row`; [financial_statements.py L400–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L400-L410) `get_data`; [financial_statements.py L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L479-L489) `prepare_data`; [financial_ratios.py L204–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L204-L224) `get_gl_data`

---

<a id="e-acc-rpt-core-2-143"></a>

### E-ACC-RPT-CORE-2-143 · General Ledger: currency restriction when showing company currency

`validation` · trigger `called-by:general_ledger.execute, repost preview, stock ledger preview` · applies to General Ledger · confidence high

The column labels use the chosen presentation currency, or the company currency (of the given or default company), which is then written back into the filters. The report is refused when `show_amount_in_company_currency` is set and the presentation currency differs from the company currency. The check is made before any column is built. The repost accounting ledger preview passes only the company and `include_dimensions`, and the stock document ledger preview passes its own filters.

**Refused when**

- Company currency display is requested while another presentation currency is chosen.

**Evidence** [general_ledger.py L683–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L683-L700) `get_columns`; [repost_accounting_ledger.py L186–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L186-L187) `RepostAccountingLedger.generate_preview`; [stock_controller.py L2954–2954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2954-L2954) `get_accounting_ledger_preview`

**Tests cited** `TestGeneralLedger.test_company_currency_amounts_for_foreign_currency_account`

---

<a id="e-acc-rpt-core-2-144"></a>

### E-ACC-RPT-CORE-2-144 · General Ledger: columns

`report` · trigger `called-by:general_ledger.execute, repost preview, stock ledger preview` · applies to General Ledger · confidence high

Columns are a hidden entry id, posting date, account, debit, credit and balance in the presentation currency; transaction currency debit, credit and currency when requested; voucher type, subtype and number, against account, party type and party; party name unless both the Buying Settings supplier naming is Supplier Name and the Selling Settings customer naming is Customer Name; project, dimensions and cost centre when dimensions are included; against voucher type and number, supplier invoice number, and remarks when requested. The debit, credit and balance labels name the presentation currency. Project, dimension and cost centre columns appear in that order, and only dimensions that are not disabled get one. Transaction currency amounts are formatted in the currency of the row.

**Settings**

- Buying Settings `supp_master_name` and Selling Settings `cust_master_name`: the party name column is left out only when both use the name.
- Accounting Dimension records that are not disabled add columns.

**Evidence** [general_ledger.py L702–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L702-L771) `get_columns`; [general_ledger.py L773–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L773-L810) `get_columns`; [general_ledger.py L812–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L812-L866) `get_columns`; [accounting_dimension.py L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L306-L310) `get_accounting_dimensions`

**Tests cited** `TestGeneralLedger.test_dimension_columns_link_to_their_doctype`

---

<a id="e-acc-rpt-core-2-145"></a>

### E-ACC-RPT-CORE-2-145 · General Ledger: snapshot variant and its fallback

`report` · trigger `report:General Ledger when the Report record has snapshot_report enabled (called-by:execute_snapshot_report)` · applies to General Ledger · confidence high

The snapshot variant reads a synchronised analytical copy of GL Entry. When the user has record-level restrictions on GL Entry, the live report is run instead. If no synchronised copy exists, the request is refused. The copy run applies the same filter checks, currency choice, columns, totalling and running balance as the live report. The variant is used only when the Report record has `snapshot_report` enabled, which the shipped definition does not. The synchronised copy used is the newest submitted sync of GL Entry with no table still pending. Empty filters give empty columns and rows.

**Refused when**

- No synchronised copy of GL Entry is available.
- Printing in account currency is asked for without an account.

**Evidence** [general_ledger.py L869–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L869-L878) `execute_snapshot_report`; [general_ledger.py L881–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L881-L911) `_execute_with_duckdb_conn`; [general_ledger.py L904–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L904-L911) `get_result_duckdb`; [utils.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L520-L524) `has_gl_entry_restrictions`; [report.py L215–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L215-L219) `Report.execute_script_report`; [database.py L96–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/duckdb/database.py#L96-L109) `get_latest_complete_sync`; [general_ledger.py L881–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L881-L883) `_execute_with_duckdb_conn`; [general_ledger.json L38–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.json#L38-L44) `<module>`

**Tests cited** `TestGeneralLedger.test_snapshot_reports_use_live_data_for_restricted_users`

---

<a id="e-acc-rpt-core-2-146"></a>

### E-ACC-RPT-CORE-2-146 · General Ledger: entries read from the snapshot

`report` · trigger `called-by:get_result_duckdb` · applies to General Ledger · confidence high

The snapshot read returns the same fields, optional remarks, transaction currency and dimension fields, the same ordering choices, party names and presentation currency conversion as the live read. Remarks are cut to the Accounts Settings `general_ledger_remarks_length` when set. Unlike the live read, no record-level access condition on GL Entry is added, which is why restricted users are sent to the live report.

**Evidence** [general_ledger.py L914–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L914-L985) `get_gl_entries_duckdb`; [general_ledger.py L986–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L986-L1011) `get_gl_entries_duckdb`; [general_ledger.py L870–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L870-L871) `execute_snapshot_report`

---

<a id="e-acc-rpt-core-2-147"></a>

### E-ACC-RPT-CORE-2-147 · General Ledger: snapshot account, voucher, journal and party conditions

`report` · trigger `called-by:get_gl_entries_duckdb` · applies to General Ledger · confidence high

The snapshot conditions mirror the live ones: company; chosen accounts and cost centres with descendants; voucher and against voucher; exclusion of revaluation and exchange gain or loss journals (`ignore_err`) and of system generated credit and debit notes (`ignore_cr_dr_notes`); Customer and Supplier only when grouping by party without a party type; chosen party type and parties. Each condition applies only when its filter has a value, values are passed as bound parameters, and the journal exclusions cover submitted journals of the company without a date limit.

**Edge cases**

- A chosen cost centre list that expands to nothing would produce an empty list in the query condition.

**Evidence** [general_ledger.py L1014–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L1014-L1050) `_build_gl_conditions_duckdb`; [general_ledger.py L1052–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L1052-L1081) `_build_gl_conditions_duckdb`

---

<a id="e-acc-rpt-core-2-148"></a>

### E-ACC-RPT-CORE-2-148 · General Ledger: snapshot date and project conditions

`report` · trigger `called-by:get_gl_entries_duckdb` · applies to General Ledger · confidence high

Date limits of the snapshot read follow the same rules as the live report: the from date lower limit when opening calculation is disabled or neither account, party nor an account or party grouping is chosen, the to date upper limit always, and opening entries passing both unless the ignore setting is on. Chosen projects must match.

**Evidence** [general_ledger.py L1083–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L1083-L1109) `_build_gl_conditions_duckdb`; [general_ledger.py L1015–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L1015-L1015) `_build_gl_conditions_duckdb`

---

<a id="e-acc-rpt-core-2-149"></a>

### E-ACC-RPT-CORE-2-149 · Payment Ledger: entry and date check

`validation` · trigger `report:Payment Ledger` · applies to Payment Ledger · confidence high

The report refuses a start date later than the end date, then builds the columns, reads the entries, groups them and adds balance rows. The end date is compared only when both dates are given, and the columns are built before the entries are read.

**Refused when**

- The start date is later than the end date.

**Evidence** [payment_ledger.py L16–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L16-L21) `PaymentLedger.__init__`; [payment_ledger.py L263–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L263-L273) `PaymentLedger.run`; [payment_ledger.py L276–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L276-L279) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-2-150"></a>

### E-ACC-RPT-CORE-2-150 · Payment Ledger: filters on the entries

`report` · trigger `called-by:PaymentLedger.get_data` · applies to Payment Ledger · confidence high

Entries are restricted by company, chosen accounts, posting date from the start date and up to the end date inclusive, voucher number, against voucher number, party type and chosen parties, each only when given. Chosen accounts are matched exactly, without adding descendants, so a group account matches only entries posted on that name.

**Evidence** [payment_ledger.py L102–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L102-L127) `PaymentLedger.build_conditions`

---

<a id="e-acc-rpt-core-2-151"></a>

### E-ACC-RPT-CORE-2-151 · Payment Ledger: party user permissions

`permission` · trigger `called-by:PaymentLedger.get_data` · applies to Payment Ledger · confidence high

When the user has user permissions, for every party type that has some with an allowed list for Payment Ledger Entry, entries of that party type are kept only for allowed parties; other party types pass. Without the system setting `apply_strict_user_permissions`, entries with an empty party also pass.

**Evidence** [payment_ledger.py L129–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L129-L152) `PaymentLedger.build_conditions`

---

<a id="e-acc-rpt-core-2-152"></a>

### E-ACC-RPT-CORE-2-152 · Payment Ledger: entries read

`report` · trigger `called-by:PaymentLedger.run` · applies to Payment Ledger · confidence high

All fields of Payment Ledger entries that are not delinked and meet the conditions are read, further limited by the record-level access conditions on Payment Ledger Entry. No ordering is specified.

**Porting notes**

- The row order depends on the database.

**Evidence** [payment_ledger.py L154–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L154-L167) `PaymentLedger.get_data`

---

<a id="e-acc-rpt-core-2-153"></a>

### E-ACC-RPT-CORE-2-153 · Payment Ledger: grouping into increases and decreases

`calculation` · trigger `called-by:PaymentLedger.run` · applies to Payment Ledger · confidence high

Entries are grouped by against voucher type, against voucher number and party, or by party type and party when `group_party` is set. Within a group an entry with a positive amount is an increase and any other amount a decrease. Account currency amounts are carried only when `include_account_currency` is set. Groups appear in the order their first entry is read, and the currency carried on a row is the account currency of the entry. A zero amount counts as a decrease.

**Conditions**

- At least one entry was read; otherwise nothing is grouped.

**Evidence** [payment_ledger.py L23–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L23-L59) `PaymentLedger.init_voucher_dict`

---

<a id="e-acc-rpt-core-2-154"></a>

### E-ACC-RPT-CORE-2-154 · Payment Ledger: outstanding row per group

`calculation` · trigger `called-by:PaymentLedger.run` · applies to Payment Ledger · confidence high

Each group lists its increases then its decreases, followed by a row labelled as outstanding with the sum of the amounts, and in account currency when requested, using the currency and company of the first entry, and then an empty row. The sums are not rounded. The outstanding row puts its label in the against voucher number column, and the empty row carries only the currency and company.

**Formula**

outstanding = sum(amount) of the group

**Evidence** [payment_ledger.py L61–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L61-L100) `PaymentLedger.build_data`

---

<a id="e-acc-rpt-core-2-155"></a>

### E-ACC-RPT-CORE-2-155 · Payment Ledger: columns

`report` · trigger `report:Payment Ledger` · applies to Payment Ledger · confidence high

Columns are posting date, account, party type and party, voucher type and number, against voucher type and number, amount in company currency, the amount in account currency when requested, and a hidden account currency. The company currency amount is formatted in the default currency of the company of the row and the account currency amount in the currency of the row.

**Evidence** [payment_ledger.py L169–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L169-L247) `PaymentLedger.get_columns`; [payment_ledger.py L249–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.py#L249-L261) `PaymentLedger.get_columns`

---

<a id="e-acc-rpt-core-2-156"></a>

### E-ACC-RPT-CORE-2-156 · Profit and Loss: template reports and period list

`report` · trigger `report:Profit and Loss Statement` · applies to Profit and Loss Statement · confidence high

With a `report_template` the financial report engine produces the report and nothing else here runs. Otherwise the period list is built, grouped by dimension when `group_by_dimension` is set and plain time periods otherwise; with no periods the report returns nothing.

**Evidence** [profit_and_loss_statement.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L33-L40) `execute`; [financial_statements.py L151–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L151-L164) `build_period_list`

---

<a id="e-acc-rpt-core-2-157"></a>

### E-ACC-RPT-CORE-2-157 · Profit and Loss: income and expense data and result parts

`report` · trigger `report:Profit and Loss Statement` · applies to Profit and Loss Statement · confidence high

Income accounts (normal side Credit) and expense accounts (normal side Debit) are loaded for the periods with period closing entries ignored, accumulated only when `accumulated_values` is set. The rows are income, then expense, then the net profit row when it exists. The currency is the presentation currency, else the company default. The report returns columns, rows, chart and summary. Only entries from the start of the fiscal year of the first period up to the end of the last period are read. A root type with no accounts contributes no rows.

**Evidence** [profit_and_loss_statement.py L42–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L42-L92) `execute`; [profit_and_loss_statement.py L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L100-L100) `execute`; [financial_statements.py L365–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L365-L367) `get_data`; [financial_statements.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L380-L390) `get_data`

---

<a id="e-acc-rpt-core-2-158"></a>

### E-ACC-RPT-CORE-2-158 · Profit and Loss: net profit row

`calculation` · trigger `called-by:execute, execute_snapshot_report, cash_flow.execute, consolidated_financial_statement` · applies to Profit and Loss Statement · confidence high

For each period the net profit is the income total minus the expense total, each first rounded to 3 decimals and taken as 0 when that side has no data. The row total sums the periods that count for totals: only the last period with accumulated values, all periods otherwise (per dimension when grouped). The row is flagged to warn when negative and is produced only if some period is non-zero. The difference itself and the total are not rounded further. The currency of the row is the one passed by the caller, else the company default. The consolidated statement passes its company columns in place of periods, and the cash flow report replaces the row total with its own.

**Formula**

net profit = round(total income, 3) - round(total expense, 3)

**Evidence** [profit_and_loss_statement.py L153–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L153-L186) `get_net_profit_loss`; [financial_statements.py L198–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L198-L206) `get_period_keys_for_total`; [consolidated_financial_statement.py L221–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L221-L229) `get_income_expense_data`; [cash_flow.py L70–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L70-L79) `execute`

---

<a id="e-acc-rpt-core-2-159"></a>

### E-ACC-RPT-CORE-2-159 · Profit and Loss: summary cards

`calculation` · trigger `called-by:execute, execute_snapshot_report, consolidated_financial_statement` · applies to Profit and Loss Statement · confidence high

Total income, total expense and net profit are summed over the periods that count for totals from the total rows. With `accumulated_in_group_company` the consolidated period list is used. A single Yearly period labels the cards as this year. The profit indicator is Green when above zero and Red otherwise, including zero and a missing profit row. A side with no rows adds nothing, and each missing value counts as 0. With `accumulated_in_group_company` only the list entry equal to the chosen company is summed. The function returns the three cards and, separately, the net profit figure.

**Evidence** [profit_and_loss_statement.py L103–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L103-L150) `get_report_summary`; [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`; [consolidated_financial_statement.py L192–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L192-L200) `get_profit_loss_data`

---

<a id="e-acc-rpt-core-2-160"></a>

### E-ACC-RPT-CORE-2-160 · Profit and Loss: chart

`report` · trigger `called-by:execute, execute_snapshot_report, consolidated_financial_statement` · applies to Profit and Loss Statement · confidence high

The chart has one label per period and up to three series, income, expense and net profit, each only when it has data. It is a bar chart, or a line chart with accumulated values. The values of a series are the period values of the total row of that side, or of the net profit row, and a series is omitted when that row does not exist. Values are formatted as currency in the report currency. The consolidated statement passes its company columns, keyed by field name.

**Evidence** [profit_and_loss_statement.py L189–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L189-L222) `get_chart_data`; [consolidated_financial_statement.py L190–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L190-L190) `get_profit_loss_data`

---

<a id="e-acc-rpt-core-2-161"></a>

### E-ACC-RPT-CORE-2-161 · Profit and Loss: growth view

`calculation` · trigger `called-by:execute, execute_snapshot_report` · applies to Profit and Loss Statement · confidence high

In the Growth view each period after the first is replaced by the percentage change from the period before it: 100 when the previous value is 0 and the current one is positive, the relative change when the previous value is positive, and 0 in every other case, rounded to 2 decimals. Columns of different dimension values are not compared and missing values stay blank. The chart and summary keep the amounts.

**Edge cases**

- A negative previous value yields 0 growth.

**Evidence** [profit_and_loss_statement.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L94-L95) `execute`; [financial_statements.py L955–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L955-L982) `compute_growth_view_data`

---

<a id="e-acc-rpt-core-2-162"></a>

### E-ACC-RPT-CORE-2-162 · Profit and Loss: margin view

`calculation` · trigger `called-by:execute, execute_snapshot_report` · applies to Profit and Loss Statement · confidence high

In the Margin view each value is expressed as a percentage of the total income of the same period, rounded to 2 decimals. With zero total income the value is 0 when it is zero and blank otherwise; missing values are blank. Without income data the rows stay as amounts.

**Evidence** [profit_and_loss_statement.py L97–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L97-L98) `execute`; [financial_statements.py L987–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L987-L1018) `compute_margin_view_data`

---

<a id="e-acc-rpt-core-2-164"></a>

### E-ACC-RPT-CORE-2-164 · Profit and Loss: snapshot account figures

`calculation` · trigger `called-by:execute_snapshot_report` · applies to Profit and Loss Statement · confidence medium

For each root type the company accounts are loaded and arranged as a tree. For every period, debit and credit of non-cancelled, non period closing entries of the leaf accounts are summed per account and account currency inside the period, with the shared cost centre, project, finance book and dimension conditions (see [E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)), converted to the presentation currency if chosen and dated at the period end. Values are then rolled into parents, zero rows removed unless `show_zero_values`, and a total row added. A root type with no accounts gives nothing, and one with no ledger accounts gets no amounts. The lower bound of each read is the start of that period, not the start of the fiscal year, and no opening flag is considered. The presentation currency conversion is done without the report filters, so account currency amounts are never substituted. The total row is added only when rows remain.

**Porting notes**

- The summed rows carry no dimension field, so grouping by dimension has nothing to match in this variant.

**Evidence** [profit_and_loss_statement.py L282–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L282-L314) `_get_data_duckdb`; [profit_and_loss_statement.py L317–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L317-L350) `_load_gl_entries_duckdb`; [trial_balance.py L722–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L722-L726) `_fetch_gl_rows_duckdb`

---

<a id="e-acc-rpt-core-2-165"></a>

### E-ACC-RPT-CORE-2-165 · Profitability: dimension requirement and date checks

`validation` · trigger `report:Profitability Analysis` · applies to Profitability Analysis · confidence high

With the basis Accounting Dimension an accounting dimension must be chosen, and that dimension type becomes the basis. The fiscal year and date checks of the trial balance are then applied. Those checks require an existing fiscal year, fill a missing from date or to date with the year start or end, refuse a from date later than the to date, and then replace a from date or to date lying outside the fiscal year with the year start or end, telling the user.

**Refused when**

- The basis is Accounting Dimension and none is chosen.
- No fiscal year is chosen.
- The chosen fiscal year does not exist.
- The from date is later than the to date.

**Evidence** [profitability_analysis.py L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L23-L34) `execute`; [trial_balance.py L69–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L69-L108) `validate_filters`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-2-166"></a>

### E-ACC-RPT-CORE-2-166 · Profitability: rows by cost centre or project

`report` · trigger `called-by:execute` · applies to Profitability Analysis · confidence high

For Cost Center the company cost centres the user may list are read, ordered by name, as a tree; a cost centre whose parent is not visible becomes a root. For Project the listable company projects are read as a flat list ordered by name.

**Edge cases**

- A project basis gives every row as a root.

**Evidence** [profitability_analysis.py L42–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L42-L63) `get_accounts_data`

---

<a id="e-acc-rpt-core-2-167"></a>

### E-ACC-RPT-CORE-2-167 · Profitability: rows of another dimension and company permission

`permission` · trigger `called-by:get_accounts_data` · applies to Profitability Analysis · confidence high

For any other dimension type the user must have read permission on the company, else the report is refused. The records the user may list are read ordered by name, limited to the company when the type has a company column. When no company is given the permission test is skipped.

**Refused when**

- The user may not read the company.

**Edge cases**

- This company check is not applied to the cost centre and project bases.

**Evidence** [profitability_analysis.py L64–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L64-L73) `get_accounts_data`; [profitability_analysis.py L37–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L37-L39) `validate_company_permission`

---

<a id="e-acc-rpt-core-2-168"></a>

### E-ACC-RPT-CORE-2-168 · Profitability: assembling the data

`report` · trigger `called-by:execute` · applies to Profitability Analysis · confidence high

Without rows the result is empty. Otherwise the rows are arranged as a tree, the ledger field of the basis is looked up among the accounting dimensions including cost centre and project, entries are read, period closing entries being ignored unless `with_period_closing_entry` is set, amounts are computed and rolled up, and zero rows are removed unless `show_zero_values` is set. The tree arrangement stops below 20 levels and orders siblings by name, comparing the names as text, including when the name starts with a number; root ordering follows a comparison written for account root types, so the order of several roots is not guaranteed to be alphabetical. Only dimensions that are not disabled are searched, besides cost centre and project.

**Porting notes**

- The screen offers no filter for `with_period_closing_entry`, so closing entries are normally left out.

**Evidence** [profitability_analysis.py L76–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L76-L108) `get_data`; [accounting_dimension.py L369–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L369-L375) `get_dimensions`; [financial_statements.py L575–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L575-L596) `filter_accounts`; [financial_statements.py L602–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L602-L620) `sort_accounts`; [accounting_dimension.py L353–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L353-L353) `get_dimensions`

---

<a id="e-acc-rpt-core-2-169"></a>

### E-ACC-RPT-CORE-2-169 · Profitability: ledger entries counted

`report` · trigger `called-by:get_data` · applies to Profitability Analysis · confidence high

Entries of the company that have a value in the basis field and are not cancelled are read within the from and to dates (either bound optional), with period closing vouchers excluded when requested, finance book blank or among the selected ones, and the GL Entry access conditions applied. Each entry is classed by the root type of its account. Entries are ordered by the basis value and posting date. A from date and a to date are both inclusive.

**Evidence** [profitability_analysis.py L237–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L237-L258) `set_gl_entries_by_account`; [profitability_analysis.py L260–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L260-L279) `set_gl_entries_by_account`

---

<a id="e-acc-rpt-core-2-170"></a>

### E-ACC-RPT-CORE-2-170 · Profitability: finance books

`validation` · trigger `called-by:get_data` · applies to Profitability Analysis · confidence high

The chosen finance book is included. With `include_default_book_entries` the company default book is added, and a chosen book different from it is refused when the company has one.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [profitability_analysis.py L282–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L282-L294) `get_finance_books`

---

<a id="e-acc-rpt-core-2-171"></a>

### E-ACC-RPT-CORE-2-171 · Profitability: income, expense and gross result

`calculation` · trigger `called-by:get_data` · applies to Profitability Analysis · confidence high

Opening entries are skipped. For each row, income is the sum of credit minus debit of Income entries and expense the sum of debit minus credit of Expense entries, and gross profit or loss is income minus expense. The total row is summed from each row own amounts before any roll-up, so nothing is counted twice; it always counts as having a value and warns when negative. Entries of accounts with any other root type add nothing, and entries on a dimension value that has no listed row are left out of the total as well. Amounts are not rounded here.

**Formula**

gross = income - expense

**Evidence** [profitability_analysis.py L111–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L111-L146) `calculate_values`

---

<a id="e-acc-rpt-core-2-172"></a>

### E-ACC-RPT-CORE-2-172 · Profitability: roll-up to parents

`calculation` · trigger `called-by:get_data` · applies to Profitability Analysis · confidence high

Each profitability row carries three amounts, `income`, `expense` and `gross_profit_loss` (`value_fields`). Rows are processed from last to first, and each row that has a parent adds these three amounts to its parent; a row without a parent adds nothing. The same three fields are afterwards the ones prepared for output.

**Evidence** [profitability_analysis.py L149–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L149-L153) `accumulate_values_into_parents`; [profitability_analysis.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L20-L20) `<module>`; [profitability_analysis.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L150-L156) `accumulate_values_into_parents`; [profitability_analysis.py L172–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L172-L177) `prepare_data`

---

<a id="e-acc-rpt-core-2-173"></a>

### E-ACC-RPT-CORE-2-173 · Profitability: output rows and columns

`report` · trigger `report:Profitability Analysis` · applies to Profitability Analysis · confidence high

Each amount is rounded to 3 decimals, and a row has a value when any amount reaches the zero cutoff of the company currency. Rows carry the name, tree position, fiscal year, company currency and basis. An empty row and the total row follow. Columns are the basis record, a hidden currency, income, expense and gross profit or loss. The account name of a row is used as its label when present, else the record name. The total row is not rounded here. The zero row filter keeps a row with a value together with all its ancestors and keeps the total row; the empty separator row survives only when zero values are shown.

**Evidence** [profitability_analysis.py L156–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L156-L184) `prepare_data`; [profitability_analysis.py L187–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L187-L224) `get_columns`; [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`

---

<a id="e-acc-rpt-core-2-174"></a>

### E-ACC-RPT-CORE-2-174 · General Ledger: snapshot finance book, status and dimension conditions

`report` · trigger `called-by:get_gl_entries_duckdb` · applies to General Ledger · confidence high

The company default finance book is looked up when not yet known. With default book entries included, a different chosen book is refused when a default exists, and otherwise the chosen or default book plus blank entries are read; without that option only the chosen book plus blank, or blank only. Cancelled entries are excluded unless requested, and enabled dimensions other than Finance Book restrict the rows, with descendants for tree dimensions. A dimension filter given as a single value is treated as a one item list. A company without a default finance book accepts any chosen book.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [general_ledger.py L1111–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L1111-L1152) `_build_gl_conditions_duckdb`

---

<a id="e-acc-rpt-core-2-175"></a>

### E-ACC-RPT-CORE-2-175 · Trial Balance: the six amounts rolled up per account

`data-model` · trigger `called-by:trial balance roll-up and row preparation` · applies to Trial Balance · confidence high

Each trial balance row carries six amounts, `opening_debit`, `opening_credit`, `debit`, `credit`, `closing_debit` and `closing_credit` (`value_fields`); totals and roll-ups iterate over exactly these.

**Evidence** [trial_balance.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L33-L40) `<module>`; [trial_balance.py L452–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L452-L475) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-2-176"></a>

### E-ACC-RPT-CORE-2-176 · Share Balance: date required and per share type rows

`report` · trigger `report:Share Balance` · applies to Share Balance · confidence high

A date is required. Without a shareholder the report is empty. The blocks held are summed per share type into number of shares and amount. The average rate of a combined row is amount divided by shares, or 0 when the count is zero; a type with a single block shows that block rate. Each row shows the shareholder, share type, number of shares, average rate and amount. No company filter is offered on the screen.

**Refused when**

- No date is given.

**Formula**

average rate = total amount / total shares

**Evidence** [share_balance.py L11–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L11-L52) `execute`; [share_balance.py L55–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L55-L63) `get_columns`; [share_balance.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.js#L4-L20) `<module>`

---

<a id="e-acc-rpt-core-2-177"></a>

### E-ACC-RPT-CORE-2-177 · Share Balance: blocks held on the date

`calculation` · trigger `called-by:execute` · applies to Share Balance · confidence high

An unknown shareholder holds nothing. The holder transfers up to the date are split into received and sent: for a company shareholder every Issue counts as received, and otherwise a transfer is received when the holder is the receiving shareholder. Each share number range still held is shown as one block taken from the latest receipt covering it. Every transfer that is not received counts as sent, so for a company shareholder a Purchase of its company that does not name it as receiver lowers its holding.

**Evidence** [share_balance.py L66–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L66-L82) `get_all_shares`; [share_balance.py L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L118-L122) `is_received`; [share_balance.py L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L90-L93) `get_transfers`

---

<a id="e-acc-rpt-core-2-178"></a>

### E-ACC-RPT-CORE-2-178 · Share Balance: transfers considered

`report` · trigger `called-by:get_all_shares` · applies to Share Balance · confidence high

Submitted Share Transfers dated up to the report date in which the holder is the giver or receiver are read; for a company shareholder also Issue and Purchase transfers of its company. A company filter narrows them. They are ordered by date and creation time.

**Evidence** [share_balance.py L85–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L85-L115) `get_transfers`

---

<a id="e-acc-rpt-core-2-179"></a>

### E-ACC-RPT-CORE-2-179 · Share Balance: share number ranges still held

`calculation` · trigger `called-by:get_all_shares` · applies to Share Balance · confidence high

Each received range adds one and each sent range subtracts one over its share numbers, per share type. Ranges are split at every transfer boundary, and a segment is held when its running count is above zero. The result does not depend on the order in which the transfers were entered. The blocks come out ordered by share type and first share number, and neighbouring held segments are not joined into one.

**Evidence** [share_balance.py L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L125-L140) `get_held_ranges`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-180"></a>

### E-ACC-RPT-CORE-2-180 · Share Balance: value of a block

`calculation` · trigger `called-by:get_all_shares` · applies to Share Balance · confidence high

The receipt used for a block is the last received transfer of the share type whose range contains it. The block has to number minus from number plus one shares, the rate of that receipt, and an amount of shares times rate.

**Formula**

shares = to_no - from_no + 1; amount = shares x rate

**Evidence** [share_balance.py L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L143-L148) `get_last_receipt`; [share_balance.py L151–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.py#L151-L160) `get_block`

---

<a id="e-acc-rpt-core-2-181"></a>

### E-ACC-RPT-CORE-2-181 · Share Ledger: transfers listed

`report` · trigger `report:Share Ledger` · applies to Share Ledger · confidence high

A date is required, and without a shareholder the report is empty. All submitted Share Transfers dated up to that date in which the shareholder gives or receives are listed, ordered by date. For the type Transfer the other party is appended with to or from. The company is not filtered. Each row shows the shareholder, date, type, share type, number of shares, rate, amount, company and transfer name. Transfers of the same date have no further ordering.

**Refused when**

- No date is given.

**Edge cases**

- Issue transfers of a company shareholder that do not name it as giver or receiver are not listed, unlike in the balance report.

**Evidence** [share_ledger.py L9–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_ledger/share_ledger.py#L9-L46) `execute`; [share_ledger.py L49–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_ledger/share_ledger.py#L49-L61) `get_columns`; [share_ledger.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_ledger/share_ledger.py#L64-L76) `get_all_transfers`

---

<a id="e-acc-rpt-core-2-182"></a>

### E-ACC-RPT-CORE-2-182 · Trial Balance: entry sequence

`report` · trigger `report:Trial Balance` · applies to Trial Balance · confidence high

The report first checks the company permission, then the fiscal year and date filters, then builds the data and the columns.

**Evidence** [trial_balance.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L43-L48) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-183"></a>

### E-ACC-RPT-CORE-2-183 · Trial Balance: company permission

`permission` · trigger `called-by:trial_balance.execute, execute_snapshot_report, voucher_wise_balance, and other reports that import it` · applies to Trial Balance · confidence high

An empty company is not checked. Otherwise the report is refused when the user lacks select permission on Company, or has user permissions on Company that do not include this one. User permissions on records linked from the company are not considered.

**Refused when**

- The user is not permitted to view the company.

**Evidence** [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`; [voucher_wise_balance.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L17-L17) `execute`; [trial_balance.py L627–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L627-L627) `execute_snapshot_report`

---

<a id="e-acc-rpt-core-2-184"></a>

### E-ACC-RPT-CORE-2-184 · Trial Balance: fiscal year and date filters

`validation` · trigger `called-by:trial_balance, trial_balance_for_party, profitability_analysis, dimension_wise_accounts_balance_report, consolidated_trial_balance` · applies to Trial Balance, Trial Balance for Party, Profitability Analysis, Dimension-wise Accounts Balance Report · confidence high

A fiscal year is required and must exist. A missing from date becomes the fiscal year start and a missing to date its end. The from date may not be later than the to date. A from date or to date outside the fiscal year is then replaced by the year start or year end respectively, with a message to the user. The Dimension-wise Accounts Balance Report and Trial Balance for Party call these checks first, before anything else in their entry function.

**Refused when**

- No fiscal year is given.
- The fiscal year does not exist.
- The from date is later than the to date.

**Edge cases**

- The order check runs before the clamping, so clamping can produce a range that was not checked again.

**Evidence** [trial_balance.py L69–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L69-L91) `validate_filters`; [trial_balance.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L93-L108) `validate_filters`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`; [dimension_wise_accounts_balance_report.py L18–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L18-L19) `execute`; [trial_balance_for_party.py L16–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L16-L17) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestDimensionWiseAccountsBalance.test_requires_fiscal_year`

---

<a id="e-acc-rpt-core-2-185"></a>

### E-ACC-RPT-CORE-2-185 · Trial Balance: assembling the report

`report` · trigger `called-by:trial_balance.execute` · applies to Trial Balance · confidence high

All accounts of the company are read in tree order; with none the report has no data. Opening balances are computed separately, and period entries are summed per account from the from date to the to date, excluding opening entries (unless the ignore setting is on). Period closing vouchers are excluded unless `with_period_closing_entry_for_current_period` is set. Amounts are computed, rolled up, laid out and zero rows removed unless `show_zero_values` is set. The currency is the presentation currency, else the company currency. Period sums are read grouped by account.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`.

**Evidence** [trial_balance.py L111–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L111-L159) `get_data`; [financial_statements.py L743–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L743-L750) `get_accounting_entries`; [financial_statements.py L761–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L761-L762) `get_accounting_entries`

---

<a id="e-acc-rpt-core-2-186"></a>

### E-ACC-RPT-CORE-2-186 · Trial Balance: filters applied to period entries

`report` · trigger `called-by:get_data` · applies to Trial Balance · confidence high

Period entries exclude cancelled ones and are limited to the chosen projects and cost centres (with descendants), to the finance book rule and accounting dimensions, and to the record-level access conditions of the user. With a presentation currency the sums are converted. Both dates are inclusive, and opening-flagged entries are left out unless the ignore setting is on. The finance book rule applies here even when no Finance Book record exists: chosen book, company default book if included, or blank.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [financial_statements.py L786–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L786-L838) `apply_additional_conditions`; [financial_statements.py L686–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L686-L687) `set_gl_entries_by_account`; [financial_statements.py L766–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L766-L767) `get_accounting_entries`; [trial_balance.py L132–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L132-L143) `get_data`; [financial_statements.py L741–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L741-L750) `get_accounting_entries`; [financial_statements.py L823–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L823-L826) `apply_additional_conditions`

---

<a id="e-acc-rpt-core-2-187"></a>

### E-ACC-RPT-CORE-2-187 · Trial Balance: opening balances by root report type

`calculation` · trigger `called-by:get_data, consolidated_trial_balance` · applies to Trial Balance · confidence high

Opening balances are computed separately for Balance Sheet accounts and for Profit and Loss accounts and merged by account. Each gives opening debit and opening credit totals per account.

**Evidence** [trial_balance.py L162–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L162-L171) `get_opening_balances`; [trial_balance.py L227–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L227-L250) `get_rootwise_opening_balances`; [consolidated_trial_balance.py L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L180-L186) `get_company_wise_tb_data`

---

<a id="e-acc-rpt-core-2-188"></a>

### E-ACC-RPT-CORE-2-188 · Trial Balance: starting opening balances from a period closing

`calculation` · trigger `called-by:get_opening_balances` · applies to Trial Balance · confidence high

Unless Accounts Settings `ignore_account_closing_balance` is set or the user has record-level GL Entry restrictions, the latest submitted Period Closing Voucher of the company ending before the from date is used: its Account Closing Balance records, plus ledger entries from the day after its end up to the day before the from date when there is such a gap. Without such a voucher, all earlier ledger entries are summed. The ledger entries and closing records read here are further limited as described in [E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190), [E-ACC-RPT-CORE-2-191](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-191), [E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192) and [E-ACC-RPT-CORE-2-193](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-193), so not every earlier entry is counted.

**Settings**

- Accounts Settings `ignore_account_closing_balance`.

**Evidence** [trial_balance.py L179–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L179-L216) `get_rootwise_opening_balances`; [trial_balance.py L217–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L217-L225) `get_rootwise_opening_balances`

**Tests cited** `TestTrialBalance.test_opening_balances_follow_user_permissions`

---

<a id="e-acc-rpt-core-2-189"></a>

### E-ACC-RPT-CORE-2-189 · Trial Balance: translation of openings to the reporting currency

`calculation` · trigger `called-by:get_rootwise_opening_balances` · applies to Trial Balance, Consolidated Trial Balance · confidence high

When reporting currency amounts are requested by a caller, Balance Sheet openings of non equity accounts are the company currency amounts times the given exchange rate, while equity accounts (by root type or account type) and Profit and Loss openings use the stored reporting currency amounts. The consolidated trial balance is such a caller and passes the closing exchange rate.

**Formula**

opening = company currency amount x exchange rate, or the reporting currency amount

**Evidence** [trial_balance.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L238-L248) `get_rootwise_opening_balances`; [trial_balance.py L253–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L253-L264) `get_equity_accounts`; [trial_balance.py L294–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L294-L298) `get_opening_balance`; [consolidated_trial_balance.py L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L180-L186) `get_company_wise_tb_data`

---

<a id="e-acc-rpt-core-2-190"></a>

### E-ACC-RPT-CORE-2-190 · Trial Balance: which entries form an opening balance

`calculation` · trigger `called-by:get_rootwise_opening_balances` · applies to Trial Balance · confidence high

Amounts are summed per account of the report type. From a closing voucher they are the records of that voucher. Ledger entries in a gap after a closing are dated from the gap start to before the from date, excluding opening entries unless the ignore setting is on. Without a closing, entries before the from date plus, unless the ignore setting is on, opening entries of any date count. Cancelled ledger entries never count.

**Edge cases**

- Without a period closing, an opening entry dated after the to date is still included in the opening balance.

**Evidence** [trial_balance.py L277–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L277-L292) `get_opening_balance`; [trial_balance.py L300–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L300-L322) `get_opening_balance`

---

<a id="e-acc-rpt-core-2-191"></a>

### E-ACC-RPT-CORE-2-191 · Trial Balance: unclosed profit and loss and closing entries in openings

`calculation` · trigger `called-by:get_rootwise_opening_balances` · applies to Trial Balance · confidence high

Unless `show_unclosed_fy_pl_balances` is set, Profit and Loss openings from ledger entries only start at the fiscal year start. Unless `with_period_closing_entry_for_opening` is set, period closing entries are excluded from openings, both in closing balance records and in ledger entries.

**Settings**

- The screen defaults `with_period_closing_entry_for_opening` to on.

**Evidence** [trial_balance.py L324–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L324-L335) `get_opening_balance`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-192"></a>

### E-ACC-RPT-CORE-2-192 · Trial Balance: cost centre, project, finance book and dimension limits on openings

`report` · trigger `called-by:get_rootwise_opening_balances` · applies to Trial Balance · confidence high

Openings are limited to chosen cost centres with descendants and chosen projects. When any Finance Book exists: with default book entries included a different chosen book is refused and the chosen book, default book or blank are kept; otherwise the chosen book or blank. Accounting dimension filters apply with descendants for tree dimensions.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [trial_balance.py L337–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L337-L362) `get_opening_balance`; [trial_balance.py L364–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L364-L377) `get_opening_balance`

---

<a id="e-acc-rpt-core-2-193"></a>

### E-ACC-RPT-CORE-2-193 · Trial Balance: permissions and currency of openings

`permission` · trigger `called-by:get_rootwise_opening_balances` · applies to Trial Balance · confidence high

The record-level access conditions of the source doctype restrict the opening rows. With a presentation currency and no reporting currency translation they are converted to it.

**Evidence** [trial_balance.py L379–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L379-L387) `get_opening_balance`

**Tests cited** `TestTrialBalance.test_opening_balances_follow_user_permissions`

---

<a id="e-acc-rpt-core-2-194"></a>

### E-ACC-RPT-CORE-2-194 · Trial Balance: account amounts

`calculation` · trigger `called-by:get_data, get_data_duckdb, consolidated_trial_balance` · applies to Trial Balance · confidence high

Each account takes its opening debit and credit, adds its period entries (skipping opening entries unless the ignore setting is on), and has closing debit and closing credit equal to opening plus period on each side. With `show_net_values` the opening and closing pairs are then netted. A caller using the reporting currency translates non equity Balance Sheet entries at the exchange rate and others at their stored reporting amounts. The sums are not rounded. Which side a netted pair ends up on depends on the root type, as described in [E-ACC-RPT-CORE-2-195](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-195).

**Settings**

- The screen defaults `show_net_values` to on.

**Formula**

closing = opening + period, per side

**Evidence** [trial_balance.py L399–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L399-L434) `calculate_values`

---

<a id="e-acc-rpt-core-2-195"></a>

### E-ACC-RPT-CORE-2-195 · Trial Balance: netting opening and closing to one side

`calculation` · trigger `called-by:calculate_values, prepare_data` · applies to Trial Balance · confidence high

For the opening pair and the closing pair, the difference of the two sides is placed on whichever side is larger and the other side becomes zero. The account root type only decides which side is subtracted first and does not change the result. The period debit and credit are not netted.

**Evidence** [trial_balance.py L596–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L596-L608) `prepare_opening_closing`

---

<a id="e-acc-rpt-core-2-196"></a>

### E-ACC-RPT-CORE-2-196 · Trial Balance: roll-up and netting of group accounts

`calculation` · trigger `called-by:get_data` · applies to Trial Balance · confidence high

Accounts are processed from last to first, each adding its six amounts to its parent. With `show_net_values` rows are then netted a second time while being laid out. The child test looks up the account records by a field they do not carry, so it finds the list of root accounts and is true for every row; netting an already netted leaf changes nothing, so the visible effect is that group rows are netted after the roll-up. Which side a netted pair ends up on depends on the root type, as described in [E-ACC-RPT-CORE-2-195](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-195).

**Porting notes**

- Implement the intent as netting every account with children after the roll-up; the result is the same.

**Evidence** [trial_balance.py L468–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L468-L472) `accumulate_values_into_parents`; [trial_balance.py L480–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L480-L481) `prepare_data`; [trial_balance.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L33-L40) `<module>`; [financial_statements.py L578–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L578-L580) `filter_accounts`

---

<a id="e-acc-rpt-core-2-197"></a>

### E-ACC-RPT-CORE-2-197 · Trial Balance: rows and zero detection

`report` · trigger `called-by:get_data` · applies to Trial Balance · confidence high

Each row carries the account, parent, indent, dates, currency, group flag, account name (prefixed by the account number when set) and the six amounts. A row has a value when any amount reaches the zero cutoff of the currency. An empty row and the total row are appended. The amounts are not rounded. The later zero filter keeps a row with a value together with its ancestors and always keeps the total row; the empty separator row survives only when `show_zero_values` is set.

**Evidence** [trial_balance.py L483–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L483-L507) `prepare_data`; [trial_balance.py L512–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L512-L518) `prepare_data`; [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`; [trial_balance.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L155-L157) `get_data`

---

<a id="e-acc-rpt-core-2-198"></a>

### E-ACC-RPT-CORE-2-198 · Trial Balance: hiding group accounts

`report` · trigger `called-by:prepare_data` · applies to Trial Balance · confidence high

Without `show_group_accounts` only non group accounts are listed, all at indent zero.

**Settings**

- The screen defaults `show_group_accounts` to on.

**Evidence** [trial_balance.py L611–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L611-L617) `hide_group_accounts`; [trial_balance.py L509–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L509-L510) `prepare_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-199"></a>

### E-ACC-RPT-CORE-2-199 · Trial Balance: total row

`calculation` · trigger `called-by:prepare_data` · applies to Trial Balance · confidence high

The total row, which warns when negative, sums the six amounts of the top level accounts when group accounts are shown, and of all listed accounts when they are hidden. The total row is computed before zero rows are removed and is not netted, so both sides of a total can be non-zero.

**Evidence** [trial_balance.py L437–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L437-L465) `calculate_total_row`; [trial_balance.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L154-L157) `get_data`

---

<a id="e-acc-rpt-core-2-200"></a>

### E-ACC-RPT-CORE-2-200 · Trial Balance: snapshot variant

`report` · trigger `report:Trial Balance when the Report record has snapshot_report enabled` · applies to Trial Balance · confidence high

With record-level GL Entry restrictions the live report runs. Otherwise a synchronised copy of GL Entry is required, or the request is refused; company permission and date filters are checked before the data is built from the copy. The variant is used only when the Report record has `snapshot_report` enabled, which the shipped definition does not.

**Refused when**

- No synchronised copy of GL Entry is available.

**Evidence** [trial_balance.py L620–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L620-L633) `execute_snapshot_report`; [report.py L215–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L215-L219) `Report.execute_script_report`; [trial_balance.json L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.json#L38-L43) `<module>`

---

<a id="e-acc-rpt-core-2-201"></a>

### E-ACC-RPT-CORE-2-201 · Trial Balance: snapshot assembly

`report` · trigger `called-by:execute_snapshot_report` · applies to Trial Balance · confidence high

Accounts and settings come from the database and ledger amounts from the copy: period sums and openings are computed, amounts netted, rolled up, laid out and zero rows filtered exactly as in the live report. With no accounts there is no data.

**Evidence** [trial_balance.py L636–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L636-L666) `get_data_duckdb`

---

<a id="e-acc-rpt-core-2-202"></a>

### E-ACC-RPT-CORE-2-202 · Trial Balance: snapshot period entries

`calculation` · trigger `called-by:get_data_duckdb` · applies to Trial Balance · confidence high

Company entries that are not cancelled and dated from the from date to the to date are summed by account and account currency. Opening entries are excluded unless the ignore setting is on, and period closing vouchers unless `with_period_closing_entry_for_current_period` is set. The shared conditions apply and a presentation currency converts the sums.

**Evidence** [trial_balance.py L729–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L729-L749) `get_period_gl_entries_duckdb`; [trial_balance.py L713–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L713-L726) `_fetch_gl_rows_duckdb`

---

<a id="e-acc-rpt-core-2-203"></a>

### E-ACC-RPT-CORE-2-203 · Trial Balance: snapshot opening balances

`calculation` · trigger `called-by:get_data_duckdb` · applies to Trial Balance · confidence high

Openings are taken separately for Balance Sheet and Profit and Loss accounts and merged. Unless closing balances are ignored by setting, the latest earlier Period Closing Voucher supplies Account Closing Balance records (read from the database), and ledger entries after it up to the from date come from the copy; without one all earlier entries come from the copy. Debit and credit are totalled per account. Unlike the live report this path does not test record-level restrictions before using closing balances, because restricted users never reach it.

**Evidence** [trial_balance.py L752–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L752-L756) `get_opening_balances_duckdb`; [trial_balance.py L759–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L759-L796) `_get_rootwise_opening_duckdb`; [trial_balance.py L621–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L621-L622) `execute_snapshot_report`

---

<a id="e-acc-rpt-core-2-204"></a>

### E-ACC-RPT-CORE-2-204 · Trial Balance: snapshot ledger part of openings

`calculation` · trigger `called-by:_get_rootwise_opening_duckdb` · applies to Trial Balance · confidence high

Non cancelled company entries of accounts of the report type are used, none if there are no accounts. The date and opening flag rules, the fiscal year limit for Profit and Loss without `show_unclosed_fy_pl_balances`, the period closing exclusion without `with_period_closing_entry_for_opening`, the shared conditions and currency conversion follow the live report.

**Evidence** [trial_balance.py L799–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L799-L821) `_get_gl_entry_opening_duckdb`; [trial_balance.py L823–833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L823-L833) `_get_gl_entry_opening_duckdb`

---

<a id="e-acc-rpt-core-2-205"></a>

### E-ACC-RPT-CORE-2-205 · Profit and Loss: snapshot variant

`report` · trigger `report:Profit and Loss Statement when the Report record has snapshot_report enabled` · applies to Profit and Loss Statement · confidence high

The snapshot variant runs the live report when a report template is chosen or the user has record-level GL Entry restrictions, and refuses when GL Entry has no synchronised copy. Otherwise it assembles periods, rows, net profit, columns, chart, summary and views as the live report does, reading amounts from the copy. The variant is used only when the Report record has `snapshot_report` enabled, which the shipped definition does not. Unlike the live report it has no early return when the period list is empty.

**Refused when**

- No synchronised copy of GL Entry is available.

**Evidence** [profit_and_loss_statement.py L225–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L225-L279) `execute_snapshot_report`; [report.py L215–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L215-L219) `Report.execute_script_report`; [profit_and_loss_statement.json L38–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.json#L38-L44) `<module>`

---

<a id="e-acc-rpt-core-2-207"></a>

### E-ACC-RPT-CORE-2-207 · Party Trial Balance: parties listed

`permission` · trigger `called-by:get_data` · applies to Trial Balance for Party · confidence high

The parties are those of the chosen type the user may list, ordered by name, limited to the chosen party if given and to the parties allowed by company restriction of masters. The shown name is the party name field for Customer, Supplier, Employee and Member, the title for Shareholder and the identifier otherwise.

**Evidence** [trial_balance_for_party.py L28–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L28-L45) `get_data`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

**Tests cited** `TestTrialBalanceForParty.test_totals_cover_only_permitted_parties`

---

<a id="e-acc-rpt-core-2-208"></a>

### E-ACC-RPT-CORE-2-208 · Party Trial Balance: rows and closing balance

`calculation` · trigger `called-by:get_data` · applies to Trial Balance for Party · confidence high

Each party has its opening and period debit and credit rounded to the currency precision. Closing is opening plus period on each side, netted onto the larger side. An account filter includes descendant accounts. Amounts are in the company default currency. The closing figures are computed from the rounded opening and period figures and rounded again. An empty account filter limits nothing.

**Formula**

closing = net(opening + period)

**Evidence** [trial_balance_for_party.py L47–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L47-L54) `get_data`; [trial_balance_for_party.py L68–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L68-L88) `get_data`

**Tests cited** `TestTrialBalanceForParty.test_receipt_nets_invoice_in_closing`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-209"></a>

### E-ACC-RPT-CORE-2-209 · Party Trial Balance: which rows appear and totals

`calculation` · trigger `called-by:get_data` · applies to Trial Balance for Party · confidence high

With `exclude_zero_balance_parties` a party with zero closing on both sides is dropped, even when it had movement. Every other party appears only when at least one of its six amounts is non-zero or `show_zero_values` is set. The six amounts of the listed rows are summed into a final Totals row that is always added; the totals are not netted, so both closing totals can be non-zero.

**Settings**

- The screen defaults `exclude_zero_balance_parties` to on.

**Evidence** [trial_balance_for_party.py L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L90-L106) `get_data`

**Tests cited** `TestTrialBalanceForParty.test_exclude_zero_balance_parties`, `TestTrialBalanceForParty.test_totals_row_sums_party_rows`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-210"></a>

### E-ACC-RPT-CORE-2-210 · Party Trial Balance: opening per party

`calculation` · trigger `called-by:get_data` · applies to Trial Balance for Party · confidence high

Opening is the sum of non cancelled company entries of the party type with a party that are dated before the from date, or flagged as opening and dated up to the to date, then netted onto the larger side. Account and finance book limits apply. The netting is applied to each party sum over all its accounts. What the finance book limit keeps, and when it refuses the report, is stated in [E-ACC-RPT-CORE-2-212](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-212).

**Edge cases**

- The ignore opening check setting and record-level GL Entry conditions are not applied.

**Evidence** [trial_balance_for_party.py L110–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L110-L145) `get_opening_balances`

**Tests cited** `TestTrialBalanceForParty.test_prior_period_invoice_shown_as_opening`

---

<a id="e-acc-rpt-core-2-211"></a>

### E-ACC-RPT-CORE-2-211 · Party Trial Balance: movement per party

`calculation` · trigger `called-by:get_data` · applies to Trial Balance for Party · confidence high

Period debit and credit are the sums of non cancelled, non opening entries of the party type with a party, dated from the from date to the to date, with account and finance book limits. They are not netted. What the finance book limit keeps, and when it refuses the report, is stated in [E-ACC-RPT-CORE-2-212](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-212).

**Evidence** [trial_balance_for_party.py L149–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L149-L182) `get_balances_within_period`

**Tests cited** `TestTrialBalanceForParty.test_sales_invoice_shown_as_period_debit`, `TestTrialBalanceForParty.test_purchase_invoice_shown_as_supplier_credit`

---

<a id="e-acc-rpt-core-2-212"></a>

### E-ACC-RPT-CORE-2-212 · Party Trial Balance: finance book limit

`validation` · trigger `called-by:get_opening_balances, get_balances_within_period` · applies to Trial Balance for Party · confidence high

With no Finance Book defined nothing is limited. Otherwise entries of the chosen book or without a book are kept, plus the company default book with `include_default_book_entries`, where a different chosen book is refused.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [trial_balance_for_party.py L185–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L185-L197) `get_finance_book_condition`

**Tests cited** `TestTrialBalanceForParty.test_alternative_finance_book_entries_excluded`

---

<a id="e-acc-rpt-core-2-213"></a>

### E-ACC-RPT-CORE-2-213 · Party Trial Balance: netting a debit and credit pair

`calculation` · trigger `called-by:get_data, get_opening_balances` · applies to Trial Balance for Party · confidence high

When debit exceeds credit the difference goes to debit and credit is zero; otherwise the difference goes to credit and debit is zero.

**Evidence** [trial_balance_for_party.py L200–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L200-L208) `toggle_debit_credit`

---

<a id="e-acc-rpt-core-2-214"></a>

### E-ACC-RPT-CORE-2-214 · Party Trial Balance: columns

`report` · trigger `report:Trial Balance for Party` · applies to Trial Balance for Party · confidence high

Columns are the party, optionally its name, opening, period and closing debit and credit, and a hidden currency.

**Evidence** [trial_balance_for_party.py L211–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L211-L282) `get_columns`

---

<a id="e-acc-rpt-core-2-215"></a>

### E-ACC-RPT-CORE-2-215 · Party Trial Balance: when the party name column shows

`report` · trigger `report:Trial Balance for Party` · applies to Trial Balance for Party · confidence high

For Customer and Supplier the name column shows only when the Selling or Buying Settings naming is Naming Series; for every other party type it always shows.

**Evidence** [trial_balance_for_party.py L285–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.py#L285-L299) `is_party_name_visible`

---

<a id="e-acc-rpt-core-2-216"></a>

### E-ACC-RPT-CORE-2-216 · Voucher-wise Balance: date, company and permission checks

`validation` · trigger `report:Voucher-wise Balance` · applies to Voucher-wise Balance · confidence high

The from date may not be later than the to date when both are given; this is checked first. A company is then required, and the user must be permitted to view it: the report is refused when the user lacks select permission on Company, or has user permissions on Company that do not include this one.

**Refused when**

- No company is given.
- The user is not permitted to view the company.
- The from date is later than the to date.

**Evidence** [voucher_wise_balance.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L12-L21) `execute`; [trial_balance.py L62–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L62-L66) `validate_company_permission`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`

**Tests cited** `TestVoucherWiseBalance.test_company_is_mandatory`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-217"></a>

### E-ACC-RPT-CORE-2-217 · Voucher-wise Balance: unbalanced vouchers

`report` · trigger `called-by:voucher_wise_balance.execute` · applies to Voucher-wise Balance · confidence high

Non cancelled ledger entries are summed per voucher type and voucher number, and only vouchers whose total debit differs from total credit are returned. The result rows have no specified order. The entries considered are first limited by the company, voucher type and date filters described in [E-ACC-RPT-CORE-2-218](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-218).

**Porting notes**

- The comparison has no rounding tolerance and no record-level access conditions are applied.

**Evidence** [voucher_wise_balance.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L57-L71) `get_data`

**Tests cited** `TestVoucherWiseBalance.test_same_named_vouchers_of_different_types_reported_separately`

---

<a id="e-acc-rpt-core-2-218"></a>

### E-ACC-RPT-CORE-2-218 · Voucher-wise Balance: entry limits and columns

`report` · trigger `called-by:get_data` · applies to Voucher-wise Balance · confidence high

Entries are limited to the company and, when given, the voucher type, posting dates from the from date and up to the to date inclusive. The columns are voucher type, voucher number, debit and credit.

**Evidence** [voucher_wise_balance.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L74-L82) `apply_filters`; [voucher_wise_balance.py L24–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L24-L54) `get_columns`

---

<a id="e-acc-rpt-core-2-219"></a>

### E-ACC-RPT-CORE-2-219 · Party ledger summary: tree filters expanded to all descendants

`calculation` · trigger `called-by:PartyLedgerSummaryReport.validate_filters` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

For each non-empty filter among Customer Group, Territory, Supplier Group, Sales Partner, Sales Person and Cost Center, where the filter key is the snake-case form of the type name, the value is replaced by the chosen nodes plus all their descendants, with duplicates removed. A list is used as it is; a single text is trimmed, split at commas, empty pieces are dropped and each piece is trimmed. Descendants are the records strictly inside the node's tree range that the current user is allowed to list; a node with no room for children returns none without a list query.

**Edge cases**

- A node without descendants contributes only itself.
- A value that names no existing record has no tree range and the descendant lookup fails.
- Because a single chosen value is turned into a list here, the later party and ledger conditions can treat every one of these filters as a list.

**Porting notes**

- The result order is not defined because the values pass through a set.
- The descendant lookup is a framework function that applies the user permissions.

**Evidence** [customer_ledger_summary.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L19-L21) `<module>`; [customer_ledger_summary.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L59-L63) `PartyLedgerSummaryReport.update_hierarchical_filters`; [customer_ledger_summary.py L508–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L508-L518) `get_children`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

**Tests cited** `TestCustomerLedgerSummary.test_several_group_cost_centers_include_all_their_children`, `TestCustomerLedgerSummary.test_several_group_cost_centers_include_all_their_children`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-2-220"></a>

### E-ACC-RPT-CORE-2-220 · Trial Balance: snapshot shared conditions

`report` · trigger `called-by:get_period_gl_entries_duckdb, _get_gl_entry_opening_duckdb, the Profit and Loss and Balance Sheet snapshot reads` · applies to Trial Balance · confidence high

Cost centres include descendants and projects match the chosen ones. When a Finance Book exists, the default book rule and refusal match the live report and blank books are kept. Accounting dimension values apply, expanded for tree dimensions. No record-level access conditions are added, since restricted users are served by the live report. The finance book condition is applied only when at least one Finance Book record exists. A single project or dimension value is treated as a one item list. For a tree dimension, the list expanded with its descendants is also written back into the filters, so later users of the same filters see the expanded list.

**Refused when**

- Default book entries are included and a finance book different from the company default is chosen.

**Evidence** [trial_balance.py L669–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L669-L694) `_extra_gl_conditions`; [trial_balance.py L696–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L696-L710) `_extra_gl_conditions`; [profit_and_loss_statement.py L329–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L329-L329) `_load_gl_entries_duckdb`

---
