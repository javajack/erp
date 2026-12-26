---
title: "E-ACC-BANK: rules 001 to 120"
description: "Rule catalogue for Banking, statement import and bank reconciliation, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Banking, statement import and bank reconciliation](/kb/accounting/e-acc-bank/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-bank-001"></a>

### E-ACC-BANK-001 · Bank identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank · confidence high

The framework defines Bank as enabled for import, renamable, tracked for changes, without a submission stage. The naming specification is `field:bank_name`. The default sort uses `creation` in descending order. The definition enables quick entry.

**Evidence** [bank.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.py#L12-L30) `<module>`; [bank.json L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.json#L1-L28) `<module>`; [bank.json L105–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.json#L105-L140) `<module>`

---

<a id="e-acc-bank-002"></a>

### E-ACC-BANK-002 · Bank fields from `bank_name`

`data-model` · trigger `called-by:metadata` · applies to Bank · confidence high

The Bank schema defines the following fields. The schema defines `bank_name` (Data), required, unique. The schema defines `swift_number` (Data), unique. The schema defines `website` (Data). The schema defines `bank_transaction_mapping` (Table) using `Bank Transaction Mapping`. The schema defines `plaid_access_token` (Password), read-only, hidden, excluded from copies. It also declares the display-only HTML fields `address_html` and `contact_html` and a collapsible `data_import_configuration_section`. The `swift_number` field is included in quick entry and in the import template.

**Evidence** [bank.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.py#L12-L30) `<module>`; [bank.json L29–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.json#L29-L104) `<module>`

---

<a id="e-acc-bank-003"></a>

### E-ACC-BANK-003 · Bank role grants

`permission` · trigger `called-by:metadata` · applies to Bank · confidence high

The role grants for Bank apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. Accounts Manager has select rights. Accounts User has select rights.

**Evidence** [bank.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.py#L12-L30) `<module>`; [bank.json L113–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.json#L113-L140) `<module>`

---

<a id="e-acc-bank-004"></a>

### E-ACC-BANK-004 · Bank Account identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The framework defines Bank Account as enabled for import, renamable, tracked for changes, without a submission stage. The default sort uses `creation` in descending order. List search uses `bank,account`.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L1–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L1-L43) `<module>`; [bank_account.json L239–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L239-L338) `<module>`

---

<a id="e-acc-bank-005"></a>

### E-ACC-BANK-005 · Bank Account fields from `account_name`

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The Bank Account schema defines the following fields. The schema defines `account_name` (Data), required. The schema defines `account` (Link) using `Account`. The schema defines `bank` (Link) using `Bank`, required. The schema defines `account_type` (Link) using `Bank Account Type`. The schema defines `account_subtype` (Link) using `Bank Account Subtype`. The form makes `account` visible when `is_company_account` is set. The form makes `account` mandatory when `is_company_account` is set.

**Conditions**

- The form makes `account` visible when `is_company_account` is set.
- The form makes `account` mandatory when `is_company_account` is set.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L44–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L44-L82) `<module>`

---

<a id="e-acc-bank-006"></a>

### E-ACC-BANK-006 · Bank Account fields from `disabled`

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The Bank Account schema defines the following fields. The schema defines `disabled` (Check) defaulting to `0`. The schema defines `is_default` (Check) defaulting to `0`. The schema defines `is_company_account` (Check) defaulting to `0`. The schema defines `company` (Link) using `Company`. The schema defines `is_credit_card` (Check) defaulting to `0`. The form makes `company` visible when `is_company_account` is set. The form makes `company` mandatory when `is_company_account` is set.

**Conditions**

- The form makes `company` visible when `is_company_account` is set.
- The form makes `company` mandatory when `is_company_account` is set.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L88–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L88-L236) `<module>`; [bank_account.json L237–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L237-L238) `<module>`

---

<a id="e-acc-bank-007"></a>

### E-ACC-BANK-007 · Bank Account fields from `section_break_11`

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The Bank Account schema defines the following fields. The schema defines `section_break_11` (Section Break). The schema defines `party_type` (Link) using `DocType`. The schema defines `party` (Dynamic Link) using `party_type`. The schema defines `iban` (Data) using `IBAN`, length `34`. The schema defines `branch_code` (Data). The form makes `section_break_11` visible when `is_company_account` is unset.

**Conditions**

- The form makes `section_break_11` visible when `is_company_account` is unset.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L113–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L113-L225) `<module>`

---

<a id="e-acc-bank-008"></a>

### E-ACC-BANK-008 · Bank Account fields from `bank_account_no`

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The Bank Account schema defines the following fields. The schema defines `bank_account_no` (Data), length `30`. The schema defines `statement_password` (Password). The schema defines `integration_id` (Data), read-only, hidden, unique, excluded from copies. The schema defines `last_integration_date` (Date). The schema defines `mask` (Data), read-only. It also declares the display-only HTML fields `address_html` and `contact_html`.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L155–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L155-L218) `<module>`

---

<a id="e-acc-bank-009"></a>

### E-ACC-BANK-009 · Bank Account role grants

`permission` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The role grants for Bank Account apply at the base level unless stated otherwise. Accounts Manager has create, delete, email, export, import, print, read, report, share, write rights. Accounts User has create, delete, email, export, print, read, report, share, write rights. Purchase Manager has select rights. Purchase Master Manager has select rights. Sales Master Manager has select rights. Sales User has select rights.

**Evidence** [bank_account.py L19–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L47) `<module>`; [bank_account.json L289–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L289-L338) `<module>`

---

<a id="e-acc-bank-010"></a>

### E-ACC-BANK-010 · Bank Account Balance identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Account Balance · confidence high

The framework defines Bank Account Balance as renamable, enabled for bulk editing, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [bank_account_balance.py L10–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L10-L23) `<module>`; [bank_account_balance.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.json#L1-L14) `<module>`; [bank_account_balance.json L45–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.json#L45-L107) `<module>`

---

<a id="e-acc-bank-011"></a>

### E-ACC-BANK-011 · Bank Account Balance fields from `bank_account`

`data-model` · trigger `called-by:metadata` · applies to Bank Account Balance · confidence high

The Bank Account Balance schema defines the following fields. The schema defines `bank_account` (Link) using `Bank Account`, required. The schema defines `date` (Date), required. The schema defines `balance` (Currency), required. The schema defines `company` (Link) using `Company`, read-only, fetched from `bank_account.company`.

**Evidence** [bank_account_balance.py L10–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L10-L23) `<module>`; [bank_account_balance.json L15–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.json#L15-L44) `<module>`

---

<a id="e-acc-bank-012"></a>

### E-ACC-BANK-012 · Bank Account Balance role grants

`permission` · trigger `called-by:metadata` · applies to Bank Account Balance · confidence high

The role grants for Bank Account Balance apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. Accounts User has create, delete, email, export, print, read, report, share, write rights. Accounts Manager has create, delete, email, export, print, read, report, share, write rights. Auditor has email, export, print, read, report, share rights.

**Evidence** [bank_account_balance.py L10–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L10-L23) `<module>`; [bank_account_balance.json L55–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.json#L55-L107) `<module>`

---

<a id="e-acc-bank-013"></a>

### E-ACC-BANK-013 · Bank Account Subtype identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Account Subtype · confidence high

The framework defines Bank Account Subtype as enabled for import, renamable, without a submission stage. The naming specification is `field:account_subtype`. The default sort uses `creation` in descending order. The definition enables quick entry.

**Evidence** [bank_account_subtype.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.py#L8-L18) `<module>`; [bank_account_subtype.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.json#L1-L14) `<module>`; [bank_account_subtype.json L21–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.json#L21-L71) `<module>`; [bank_account_subtype.json L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.json#L60-L70) `<module>`

---

<a id="e-acc-bank-014"></a>

### E-ACC-BANK-014 · Bank Account Subtype fields from `account_subtype`

`data-model` · trigger `called-by:metadata` · applies to Bank Account Subtype · confidence high

The Bank Account Subtype schema defines the following fields. The schema defines `account_subtype` (Data), unique.

**Evidence** [bank_account_subtype.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.py#L8-L18) `<module>`; [bank_account_subtype.json L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.json#L15-L20) `<module>`

---

<a id="e-acc-bank-015"></a>

### E-ACC-BANK-015 · Bank Account Subtype role grants

`permission` · trigger `called-by:metadata` · applies to Bank Account Subtype · confidence high

The role grants for Bank Account Subtype apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. Accounts Manager has create, delete, email, export, print, read, report, share, write rights. Accounts User has create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bank_account_subtype.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.py#L8-L18) `<module>`; [bank_account_subtype.json L29–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_subtype/bank_account_subtype.json#L29-L71) `<module>`

---

<a id="e-acc-bank-016"></a>

### E-ACC-BANK-016 · Bank Account Type identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Account Type · confidence high

The framework defines Bank Account Type as enabled for import, renamable, without a submission stage. The naming specification is `field:account_type`. The default sort uses `creation` in descending order. The definition enables quick entry.

**Evidence** [bank_account_type.py L9–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.py#L9-L19) `<module>`; [bank_account_type.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.json#L1-L14) `<module>`; [bank_account_type.json L21–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.json#L21-L71) `<module>`; [bank_account_type.json L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.json#L60-L70) `<module>`

---

<a id="e-acc-bank-017"></a>

### E-ACC-BANK-017 · Bank Account Type fields from `account_type`

`data-model` · trigger `called-by:metadata` · applies to Bank Account Type · confidence high

The Bank Account Type schema defines the following fields. The schema defines `account_type` (Data), unique.

**Evidence** [bank_account_type.py L9–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.py#L9-L19) `<module>`; [bank_account_type.json L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.json#L15-L20) `<module>`

---

<a id="e-acc-bank-018"></a>

### E-ACC-BANK-018 · Bank Account Type role grants

`permission` · trigger `called-by:metadata` · applies to Bank Account Type · confidence high

The role grants for Bank Account Type apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. Accounts Manager has create, delete, email, export, print, read, report, share, write rights. Accounts User has create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bank_account_type.py L9–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.py#L9-L19) `<module>`; [bank_account_type.json L29–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_type/bank_account_type.json#L29-L71) `<module>`

---

<a id="e-acc-bank-019"></a>

### E-ACC-BANK-019 · Bank Clearance identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance · confidence high

The framework defines Bank Clearance as a singleton, read-only, without a submission stage. The default sort uses `creation` in ascending order. Its toolbar is hidden, copying is allowed and quick entry is enabled.

**Evidence** [bank_clearance.py L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L19-L40) `<module>`; [bank_clearance.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L1-L20) `<module>`; [bank_clearance.json L88–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L88-L113) `<module>`; [bank_clearance.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L1-L8) `<module>`; [bank_clearance.json L86–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L86-L112) `<module>`

---

<a id="e-acc-bank-020"></a>

### E-ACC-BANK-020 · Bank Clearance fields from `account`

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance · confidence high

The Bank Clearance schema defines the following fields. The schema defines `account` (Link) using `Account`, required, fetched from `bank_account.account` only if empty. The schema defines `account_currency` (Link) using `Currency`, hidden. The schema defines `from_date` (Date), required. The schema defines `to_date` (Date), required. The schema defines `bank_account` (Link) using `Bank Account`.

**Evidence** [bank_clearance.py L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L19-L40) `<module>`; [bank_clearance.json L21–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L21-L63) `<module>`

---

<a id="e-acc-bank-021"></a>

### E-ACC-BANK-021 · Bank Clearance fields from `include_reconciled_entries`

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance · confidence high

The Bank Clearance schema defines the following fields. The schema defines `include_reconciled_entries` (Check) defaulting to `0`. The schema defines `include_pos_transactions` (Check) defaulting to `0`. The schema defines `payment_entries` (Table) using `Bank Clearance Detail`, bulk editable.

**Evidence** [bank_clearance.py L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L19-L40) `<module>`; [bank_clearance.json L64–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L64-L87) `<module>`

---

<a id="e-acc-bank-022"></a>

### E-ACC-BANK-022 · Bank Clearance role grants

`permission` · trigger `called-by:metadata` · applies to Bank Clearance · confidence high

The role grants for Bank Clearance apply at the base level unless stated otherwise. Accounts User has create, read, share, write rights.

**Evidence** [bank_clearance.py L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L19-L40) `<module>`; [bank_clearance.json L99–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L99-L113) `<module>`

---

<a id="e-acc-bank-023"></a>

### E-ACC-BANK-023 · Bank Clearance Detail identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance Detail · confidence high

The framework defines Bank Clearance Detail as a child table, without a submission stage. The default sort uses `creation` in ascending order. The definition enables quick entry.

**Evidence** [bank_clearance_detail.py L8–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.py#L8-L28) `<module>`; [bank_clearance_detail.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.json#L1-L18) `<module>`; [bank_clearance_detail.json L99–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.json#L99-L115) `<module>`; [bank_clearance_detail.json L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.json#L105-L115) `<module>`

---

<a id="e-acc-bank-024"></a>

### E-ACC-BANK-024 · Bank Clearance Detail fields from `payment_document`

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance Detail · confidence high

The Bank Clearance Detail schema defines the following fields. The schema defines `payment_document` (Link) using `DocType`. The schema defines `payment_entry` (Dynamic Link) using `payment_document`. The schema defines `against_account` (Data), read-only. The schema defines `amount` (Data), read-only. The schema defines `posting_date` (Date), read-only.

**Evidence** [bank_clearance_detail.py L8–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.py#L8-L28) `<module>`; [bank_clearance_detail.json L19–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.json#L19-L69) `<module>`

---

<a id="e-acc-bank-025"></a>

### E-ACC-BANK-025 · Bank Clearance Detail fields from `cheque_number`

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance Detail · confidence high

The Bank Clearance Detail schema defines the following fields. The schema defines `cheque_number` (Data), read-only. The schema defines `cheque_date` (Date), read-only. The schema defines `clearance_date` (Date).

**Evidence** [bank_clearance_detail.py L8–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.py#L8-L28) `<module>`; [bank_clearance_detail.json L70–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance_detail/bank_clearance_detail.json#L70-L98) `<module>`

---

<a id="e-acc-bank-026"></a>

### E-ACC-BANK-026 · Bank Guarantee identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The framework defines Bank Guarantee as submittable, enabled for bulk editing. The naming specification is `ACC-BG-.YYYY.-.#####`. The title uses `customer`. The default sort uses `creation` in descending order. Quick entry is enabled and list search uses `customer`.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L1-L44) `<module>`; [bank_guarantee.json L219–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L219-L265) `<module>`

---

<a id="e-acc-bank-027"></a>

### E-ACC-BANK-027 · Bank Guarantee fields from `bg_type`

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The Bank Guarantee schema defines the following fields. The schema defines `bg_type` (Select) with choices blank, `Receiving`, `Providing`, required. The schema defines `reference_doctype` (Link) using `DocType`. The schema defines `reference_docname` (Dynamic Link) using `reference_doctype`. The schema defines `customer` (Link) using `Customer`. The schema defines `supplier` (Link) using `Supplier`. The form makes `customer` visible when `reference_doctype` equals `Sales Order`. The form makes `supplier` visible when `reference_doctype` equals `Purchase Order`.

**Conditions**

- The form makes `customer` visible when `reference_doctype` equals `Sales Order`.
- The form makes `supplier` visible when `reference_doctype` equals `Purchase Order`.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L45–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L45-L77) `<module>`

---

<a id="e-acc-bank-028"></a>

### E-ACC-BANK-028 · Bank Guarantee fields from `project`

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The Bank Guarantee schema defines the following fields. The schema defines `project` (Link) using `Project`, editable after submission. The schema defines `amount` (Currency), required. The schema defines `start_date` (Date), required. The schema defines `validity` (Int). The schema defines `end_date` (Date), read-only.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L78–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L78-L112) `<module>`

---

<a id="e-acc-bank-029"></a>

### E-ACC-BANK-029 · Bank Guarantee fields from `bank`

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The Bank Guarantee schema defines the following fields. The schema defines `bank` (Link) using `Bank`. The schema defines `bank_account` (Link) using `Bank Account`. The schema defines `account` (Link) using `Account`, read-only. The schema defines `bank_account_no` (Data), read-only. The schema defines `iban` (Data) using `IBAN`, read-only.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L118–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L118-L153) `<module>`

---

<a id="e-acc-bank-030"></a>

### E-ACC-BANK-030 · Bank Guarantee fields from `branch_code`

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The Bank Guarantee schema defines the following fields. The schema defines `branch_code` (Data), read-only. The schema defines `swift_number` (Data), read-only. The schema defines `more_information` (Text Editor). The schema defines `bank_guarantee_number` (Data), unique. The schema defines `name_of_beneficiary` (Data).

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L154–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L154-L190) `<module>`

---

<a id="e-acc-bank-031"></a>

### E-ACC-BANK-031 · Bank Guarantee fields from `margin_money`

`data-model` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The Bank Guarantee schema defines the following fields. The schema defines `margin_money` (Currency). The schema defines `charges` (Currency). The schema defines `fixed_deposit_number` (Data). The schema defines `amended_from` (Link) using `Bank Guarantee`, read-only, excluded from copies.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L195–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L195-L218) `<module>`

---

<a id="e-acc-bank-032"></a>

### E-ACC-BANK-032 · Bank Guarantee role grants

`permission` · trigger `called-by:metadata` · applies to Bank Guarantee · confidence high

The role grants for Bank Guarantee apply at the base level unless stated otherwise. Accounts User has create, email, export, print, read, report, share, submit, write rights. Accounts Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights.

**Edge cases**

- Neither role is granted amend.

**Evidence** [bank_guarantee.py L10–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L43) `<module>`; [bank_guarantee.json L230–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.json#L230-L265) `<module>`

---

<a id="e-acc-bank-033"></a>

### E-ACC-BANK-033 · Bank Reconciliation Tool identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Reconciliation Tool · confidence high

The framework defines Bank Reconciliation Tool as a singleton, without a submission stage. The default sort uses `creation` in descending order. Its toolbar is hidden and quick entry is enabled.

**Evidence** [bank_reconciliation_tool.py L36–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L36-L55) `<module>`; [bank_reconciliation_tool.json L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L1-L25) `<module>`; [bank_reconciliation_tool.json L117–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L117-L144) `<module>`; [bank_reconciliation_tool.json L116–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L116-L142) `<module>`

---

<a id="e-acc-bank-034"></a>

### E-ACC-BANK-034 · Bank Reconciliation Tool fields from `company`

`data-model` · trigger `called-by:metadata` · applies to Bank Reconciliation Tool · confidence high

The Bank Reconciliation Tool schema defines the following fields. The schema defines `company` (Link) using `Company`, ignores user permissions. The schema defines `bank_account` (Link) using `Bank Account`. The schema defines `bank_statement_from_date` (Date). The schema defines `bank_statement_to_date` (Date). The schema defines `from_reference_date` (Date). The form makes `bank_statement_from_date` visible when `bank_account` is set and `filter_by_reference_date` is unset. The form makes `bank_statement_to_date` visible when `bank_account` is set and `filter_by_reference_date` is unset. The form makes `from_reference_date` visible when `filter_by_reference_date` is set.

**Conditions**

- The form makes `bank_statement_from_date` visible when `bank_account` is set and `filter_by_reference_date` is unset.
- The form makes `bank_statement_to_date` visible when `bank_account` is set and `filter_by_reference_date` is unset.
- The form makes `from_reference_date` visible when `filter_by_reference_date` is set.

**Evidence** [bank_reconciliation_tool.py L36–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L36-L55) `<module>`; [bank_reconciliation_tool.json L26–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L26-L97) `<module>`

---

<a id="e-acc-bank-035"></a>

### E-ACC-BANK-035 · Bank Reconciliation Tool fields from `to_reference_date`

`data-model` · trigger `called-by:metadata` · applies to Bank Reconciliation Tool · confidence high

The Bank Reconciliation Tool schema defines the following fields. The schema defines `to_reference_date` (Date). The schema defines `filter_by_reference_date` (Check) defaulting to `0`. The schema defines `account_currency` (Link) using `Currency`, hidden. The schema defines `account_opening_balance` (Currency) using `account_currency`, read-only. The schema defines `bank_statement_closing_balance` (Currency) using `account_currency`. The form makes `to_reference_date` visible when `filter_by_reference_date` is set. The form makes `account_opening_balance` visible when `bank_statement_from_date` is set. The form makes `bank_statement_closing_balance` visible when `bank_statement_to_date` is set. The display areas `reconciliation_tool_cards`, `reconciliation_tool_dt` and `no_bank_transactions` are HTML fields.

**Conditions**

- The form makes `to_reference_date` visible when `filter_by_reference_date` is set.
- The form makes `account_opening_balance` visible when `bank_statement_from_date` is set.
- The form makes `bank_statement_closing_balance` visible when `bank_statement_to_date` is set.

**Evidence** [bank_reconciliation_tool.py L36–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L36-L55) `<module>`; [bank_reconciliation_tool.json L59–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L59-L116) `<module>`; [bank_reconciliation_tool.json L76–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L76-L92) `<module>`

---

<a id="e-acc-bank-036"></a>

### E-ACC-BANK-036 · Bank Reconciliation Tool role grants

`permission` · trigger `called-by:metadata` · applies to Bank Reconciliation Tool · confidence high

The role grants for Bank Reconciliation Tool apply at the base level unless stated otherwise. System Manager has create, delete, email, print, read, share, write rights.

**Evidence** [bank_reconciliation_tool.py L36–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L36-L55) `<module>`; [bank_reconciliation_tool.json L128–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.json#L128-L144) `<module>`

---

<a id="e-acc-bank-037"></a>

### E-ACC-BANK-037 · Bank Statement Import identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The framework defines Bank Statement Import as tracked for changes, without a submission stage. The naming specification is `format:Bank Statement Import on {creation}`. The default sort uses `creation` in descending order. Its toolbar is hidden.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L1–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L1-L38) `<module>`; [bank_statement_import.json L226–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L226-L255) `<module>`; [bank_statement_import.json L225–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L225-L230) `<module>`

---

<a id="e-acc-bank-038"></a>

### E-ACC-BANK-038 · Bank Statement Import fields from `company`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The Bank Statement Import schema defines the following fields. The schema defines `company` (Link) using `Company`, required, set once. The schema defines `bank_account` (Link) using `Bank Account`, required, set once. The schema defines `bank` (Link) using `Bank`, read-only, set once, fetched from `bank_account.bank`. The schema defines `import_mt940_fromat` (Check) defaulting to `0`. The schema defines `custom_delimiters` (Check) defaulting to `0`. The form makes `bank` visible when `bank_account` is set.

**Conditions**

- The form makes `bank` visible when `bank_account` is set.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L39–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L39-L188) `<module>`; [bank_statement_import.json L189–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L189-L225) `<module>`

---

<a id="e-acc-bank-039"></a>

### E-ACC-BANK-039 · Bank Statement Import fields from `delimiter_options`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The Bank Statement Import schema defines the following fields. The schema defines `delimiter_options` (Data) defaulting to `,;\t|`. The schema defines `google_sheets_url` (Data). The schema defines `refresh_google_sheet` (Button). The schema defines `html_5` (HTML). The schema defines `import_file` (Attach). The form makes `delimiter_options` visible when `custom_delimiters` is set. The form makes `google_sheets_url` visible when `__islocal` is unset and `import_file` is unset. The form makes `refresh_google_sheet` visible when `google_sheets_url` is set and `__unsaved` is unset. The form makes `html_5` visible when `__islocal` is unset and `import_file` is unset. The form makes `import_file` visible when `__islocal` is unset.

**Conditions**

- The form makes `delimiter_options` visible when `custom_delimiters` is set.
- The form makes `google_sheets_url` visible when `__islocal` is unset and `import_file` is unset.
- The form makes `refresh_google_sheet` visible when `google_sheets_url` is set and `__unsaved` is unset.
- The form makes `html_5` visible when `__islocal` is unset and `import_file` is unset.
- The form makes `import_file` visible when `__islocal` is unset.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L71–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L71-L212) `<module>`

---

<a id="e-acc-bank-040"></a>

### E-ACC-BANK-040 · Bank Statement Import fields from `download_template`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The Bank Statement Import schema defines the following fields. The schema defines `download_template` (Button). The schema defines `status` (Select) with choices `Pending`, `Success`, `Partial Success`, `Error` defaulting to `Pending`, read-only, hidden. The schema defines `template_options` (Code) using `JSON`, read-only, hidden. The schema defines `use_csv_sniffer` (Check) defaulting to `0`, hidden. The schema defines `template_warnings` (Code) using `JSON`, hidden. The form makes `download_template` visible when `__islocal` is unset. The display areas `import_preview`, `import_log_preview` and `import_warnings` are HTML fields.

**Conditions**

- The form makes `download_template` visible when `__islocal` is unset.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L65–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L65-L214) `<module>`; [bank_statement_import.json L215–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L215-L219) `<module>`

---

<a id="e-acc-bank-041"></a>

### E-ACC-BANK-041 · Bank Statement Import fields from `show_failed_logs`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The Bank Statement Import schema defines the following fields. The schema defines `show_failed_logs` (Check) defaulting to `0`. The schema defines `reference_doctype` (Link) using `DocType` defaulting to `Bank Transaction`, required, hidden, set once. The schema defines `import_type` (Select) with choices blank, `Insert New Records`, `Update Existing Records` defaulting to `Insert New Records`, required, hidden, set once. The schema defines `submit_after_import` (Check) defaulting to `1`, hidden, set once. The schema defines `mute_emails` (Check) defaulting to `1`, hidden, set once.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L132–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L132-L194) `<module>`

---

<a id="e-acc-bank-042"></a>

### E-ACC-BANK-042 · Bank Statement Import role grants

`permission` · trigger `called-by:metadata` · applies to Bank Statement Import · confidence high

The role grants for Bank Statement Import apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bank_statement_import.py L25–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L25-L51) `<module>`; [bank_statement_import.json L236–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.json#L236-L255) `<module>`

---

<a id="e-acc-bank-043"></a>

### E-ACC-BANK-043 · Bank Statement Import Log identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The framework defines Bank Statement Import Log as renamable, without a submission stage. The naming specification is `hash`. The default sort uses `creation` in descending order.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L1–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L1-L34) `<module>`; [bank_statement_import_log.json L189–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L189-L219) `<module>`

---

<a id="e-acc-bank-044"></a>

### E-ACC-BANK-044 · Bank Statement Import Log fields from `bank_account`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The Bank Statement Import Log schema defines the following fields. The schema defines `bank_account` (Link) using `Bank Account`, required, restricted to company accounts. The schema defines `file` (Attach), required. The schema defines `status` (Select) with choices `Not Started`, `Completed` defaulting to `Not Started`, read-only. The schema defines `currency` (Link) using `Currency`, read-only. The schema defines `number_of_transactions` (Int), read-only, nonnegative.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L35–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L35-L152) `<module>`

---

<a id="e-acc-bank-045"></a>

### E-ACC-BANK-045 · Bank Statement Import Log fields from `start_date`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The Bank Statement Import Log schema defines the following fields. The schema defines `start_date` (Date), read-only. The schema defines `end_date` (Date), read-only. The schema defines `closing_balance` (Currency) using `currency`. The schema defines `total_debits` (Currency) using `currency`, read-only. The schema defines `total_credits` (Currency) using `currency`, read-only.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L52–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L52-L170) `<module>`

---

<a id="e-acc-bank-046"></a>

### E-ACC-BANK-046 · Bank Statement Import Log fields from `total_debit_transactions`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The Bank Statement Import Log schema defines the following fields. The schema defines `total_debit_transactions` (Int), read-only, nonnegative. The schema defines `total_credit_transactions` (Int), read-only, nonnegative. The schema defines `detected_date_format` (Data), read-only. The schema defines `detected_amount_format` (Select) with choices `Separate columns for withdrawal and deposit`, `Amount column has "CR"/"DR" values`, `Amount column has positive/negative values`, `Transaction type column has "CR"/"DR" values`, `Transaction type column has "Deposit"/"Withdrawal" values`, `Transaction type column has "C"/"D" values`, read-only. The schema defines `detected_header_index` (Int), read-only.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L90–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L90-L188) `<module>`

---

<a id="e-acc-bank-047"></a>

### E-ACC-BANK-047 · Bank Statement Import Log fields from `detected_transaction_starting_index`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The Bank Statement Import Log schema defines the following fields. The schema defines `detected_transaction_starting_index` (Int), read-only. The schema defines `detected_transaction_ending_index` (Int), read-only. The schema defines `column_mapping` (Table) using `Bank Statement Import Log Column Map`. The schema defines `pdf_tables` (JSON), read-only.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L109–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L109-L137) `<module>`

---

<a id="e-acc-bank-048"></a>

### E-ACC-BANK-048 · Bank Statement Import Log role grants

`permission` · trigger `called-by:metadata` · applies to Bank Statement Import Log · confidence high

The role grants for Bank Statement Import Log apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bank_statement_import_log.py L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L22-L61) `<module>`; [bank_statement_import_log.json L200–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.json#L200-L219) `<module>`

---

<a id="e-acc-bank-049"></a>

### E-ACC-BANK-049 · Bank Statement Import Log Column Map identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log Column Map · confidence high

The framework defines Bank Statement Import Log Column Map as a child table, renamable, enabled for bulk editing, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [bank_statement_import_log_column_map.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log_column_map/bank_statement_import_log_column_map.py#L8-L40) `<module>`; [bank_statement_import_log_column_map.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log_column_map/bank_statement_import_log_column_map.json#L1-L15) `<module>`; [bank_statement_import_log_column_map.json L44–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log_column_map/bank_statement_import_log_column_map.json#L44-L60) `<module>`

---

<a id="e-acc-bank-050"></a>

### E-ACC-BANK-050 · Bank Statement Import Log Column Map fields from `header_text`

`data-model` · trigger `called-by:metadata` · applies to Bank Statement Import Log Column Map · confidence high

The Bank Statement Import Log Column Map schema defines the following fields. The schema defines `header_text` (Data), required. The schema defines `index` (Int), required, nonnegative. The schema defines `maps_to` (Select) with choices `Do not import`, `Date`, `Withdrawal`, `Deposit`, `Amount`, `Description`, `Reference`, `Transaction Type`, `Debit/Credit`, `Balance`, `Included Fee`, `Excluded Fee`, `Party Name/Account Holder`, `Party Account No.`, `Party IBAN`, required. The schema defines `variable` (Data).

**Evidence** [bank_statement_import_log_column_map.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log_column_map/bank_statement_import_log_column_map.py#L8-L40) `<module>`; [bank_statement_import_log_column_map.json L16–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log_column_map/bank_statement_import_log_column_map.json#L16-L43) `<module>`

---

<a id="e-acc-bank-051"></a>

### E-ACC-BANK-051 · Bank Transaction identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The framework defines Bank Transaction as submittable, enabled for import, tracked for changes. The naming specification is `naming_series:`. The title uses `bank_account`. The default sort uses `date` in descending order.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L1–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L1-L50) `<module>`; [bank_transaction.json L280–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L280-L340) `<module>`

---

<a id="e-acc-bank-052"></a>

### E-ACC-BANK-052 · Bank Transaction fields from `naming_series`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The Bank Transaction schema defines the following fields. The schema defines `naming_series` (Select) with choices `ACC-BTN-.YYYY.-` defaulting to `ACC-BTN-.YYYY.-`, required, excluded from copies, set once. The schema defines `date` (Date). The schema defines `is_rule_evaluated` (Check) defaulting to `0`, read-only, editable after submission. The schema defines `matched_transaction_rule` (Link) using `Bank Transaction Rule`, read-only, editable after submission. The schema defines `status` (Select) with choices blank, `Pending`, `Settled`, `Unreconciled`, `Reconciled`, `Cancelled` defaulting to `Pending`.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L51–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L51-L199) `<module>`; [bank_transaction.json L200–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L200-L279) `<module>`

---

<a id="e-acc-bank-053"></a>

### E-ACC-BANK-053 · Bank Transaction fields from `bank_account`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The Bank Transaction schema defines the following fields. The schema defines `bank_account` (Link) using `Bank Account`. The schema defines `company` (Link) using `Company`, read-only, fetched from `bank_account.company`. The schema defines `amended_from` (Link) using `Bank Transaction`, read-only, excluded from copies. The schema defines `deposit` (Currency) using `currency`. The schema defines `withdrawal` (Currency) using `currency`.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L79–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L79-L209) `<module>`

---

<a id="e-acc-bank-054"></a>

### E-ACC-BANK-054 · Bank Transaction fields from `currency`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The Bank Transaction schema defines the following fields. The schema defines `currency` (Link) using `Currency`. The schema defines `description` (Small Text). The schema defines `reference_number` (Small Text), editable after submission. The schema defines `transaction_id` (Data), read-only. The schema defines `transaction_type` (Data), length `50`.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L103–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L103-L219) `<module>`

---

<a id="e-acc-bank-055"></a>

### E-ACC-BANK-055 · Bank Transaction fields from `payment_entries`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The Bank Transaction schema defines the following fields. The schema defines `payment_entries` (Table) using `Bank Transaction Payments`, editable after submission. The schema defines `allocated_amount` (Currency) using `currency`, read-only, editable after submission. The schema defines `unallocated_amount` (Currency) using `currency`, read-only, editable after submission. The schema defines `party_type` (Link) using `DocType`, editable after submission. The schema defines `party` (Dynamic Link) using `party_type`, editable after submission.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L135–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L135-L193) `<module>`

---

<a id="e-acc-bank-056"></a>

### E-ACC-BANK-056 · Bank Transaction fields from `bank_party_name`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The Bank Transaction schema defines the following fields. The schema defines `bank_party_name` (Data). The schema defines `bank_party_account_number` (Data). The schema defines `bank_party_iban` (Data) using `IBAN`. The schema defines `included_fee` (Currency) using `currency`, nonnegative. The schema defines `excluded_fee` (Currency) using `currency`, nonnegative.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L224–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L224-L263) `<module>`

---

<a id="e-acc-bank-057"></a>

### E-ACC-BANK-057 · Bank Transaction role grants

`permission` · trigger `called-by:metadata` · applies to Bank Transaction · confidence high

The role grants for Bank Transaction apply at the base level unless stated otherwise. System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights. Accounts Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights. Accounts User has create, delete, email, export, print, read, report, share, submit, write rights.

**Edge cases**

- No listed role is granted amend, and Accounts User has no cancel right.

**Evidence** [bank_transaction.py L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L12-L50) `<module>`; [bank_transaction.json L291–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L291-L340) `<module>`

---

<a id="e-acc-bank-058"></a>

### E-ACC-BANK-058 · Bank Transaction Mapping identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Mapping · confidence high

The framework defines Bank Transaction Mapping as a child table, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [bank_transaction_mapping.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_mapping/bank_transaction_mapping.py#L8-L22) `<module>`; [bank_transaction_mapping.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_mapping/bank_transaction_mapping.json#L1-L11) `<module>`; [bank_transaction_mapping.json L26–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_mapping/bank_transaction_mapping.json#L26-L38) `<module>`

---

<a id="e-acc-bank-059"></a>

### E-ACC-BANK-059 · Bank Transaction Mapping fields from `bank_transaction_field`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Mapping · confidence high

The Bank Transaction Mapping schema defines the following fields. The schema defines `bank_transaction_field` (Select), required. The schema defines `file_field` (Data), required.

**Edge cases**

- The `bank_transaction_field` choices are not stored in this definition. The bank form supplies them from Bank Transaction metadata.

**Evidence** [bank_transaction_mapping.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_mapping/bank_transaction_mapping.py#L8-L22) `<module>`; [bank_transaction_mapping.json L12–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_mapping/bank_transaction_mapping.json#L12-L25) `<module>`; [bank.js L23–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L23-L42) `<module>`

---

<a id="e-acc-bank-060"></a>

### E-ACC-BANK-060 · Bank Transaction Payments identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Payments · confidence high

The framework defines Bank Transaction Payments as a child table, tracked for changes, without a submission stage. The default sort uses `creation` in descending order. The definition enables quick entry.

**Evidence** [bank_transaction_payments.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.py#L8-L25) `<module>`; [bank_transaction_payments.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.json#L1-L14) `<module>`; [bank_transaction_payments.json L55–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.json#L55-L70) `<module>`; [bank_transaction_payments.json L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.json#L60-L70) `<module>`

---

<a id="e-acc-bank-061"></a>

### E-ACC-BANK-061 · Bank Transaction Payments fields from `payment_document`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Payments · confidence high

The Bank Transaction Payments schema defines the following fields. The schema defines `payment_document` (Link) using `DocType`, required. The schema defines `payment_entry` (Dynamic Link) using `payment_document`, required. The schema defines `allocated_amount` (Currency), required. The schema defines `clearance_date` (Date), read-only, excluded from copies. The schema defines `reconciliation_type` (Select) with choices `Matched`, `Voucher Created` defaulting to `Matched`, read-only. The form makes `clearance_date` visible when `docstatus` equals `1`.

**Conditions**

- The form makes `clearance_date` visible when `docstatus` equals `1`.

**Evidence** [bank_transaction_payments.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.py#L8-L25) `<module>`; [bank_transaction_payments.json L15–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_payments/bank_transaction_payments.json#L15-L54) `<module>`

---

<a id="e-acc-bank-062"></a>

### E-ACC-BANK-062 · Bank Transaction Rule identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule · confidence high

The framework defines Bank Transaction Rule as renamable, without a submission stage. The naming specification is `field:rule_name`. The default sort uses `creation` in descending order.

**Evidence** [bank_transaction_rule.py L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L57-L87) `<module>`; [bank_transaction_rule.json L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L1-L29) `<module>`; [bank_transaction_rule.json L141–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L141-L195) `<module>`

---

<a id="e-acc-bank-063"></a>

### E-ACC-BANK-063 · Bank Transaction Rule fields from `rule_name`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule · confidence high

The Bank Transaction Rule schema defines the following fields. The schema defines `rule_name` (Data), required, unique. The schema defines `transaction_type` (Select) with choices `Any`, `Withdrawal`, `Deposit` defaulting to `Any`, required. The schema defines `priority` (Int), required. The schema defines `min_amount` (Currency), nonnegative. The schema defines `max_amount` (Currency), nonnegative.

**Evidence** [bank_transaction_rule.py L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L57-L87) `<module>`; [bank_transaction_rule.json L30–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L30-L117) `<module>`

---

<a id="e-acc-bank-064"></a>

### E-ACC-BANK-064 · Bank Transaction Rule fields from `rule_description`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule · confidence high

The Bank Transaction Rule schema defines the following fields. The schema defines `rule_description` (Small Text). The schema defines `company` (Link) using `Company`, required. The schema defines `description_rules` (Table) using `Bank Transaction Rule Description Conditions`, required. The schema defines `classify_as` (Select) with choices `Bank Entry`, `Payment Entry`, `Transfer`, required. The schema defines `account` (Link) using `Account`.

**Evidence** [bank_transaction_rule.py L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L57-L87) `<module>`; [bank_transaction_rule.json L62–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L62-L124) `<module>`

---

<a id="e-acc-bank-065"></a>

### E-ACC-BANK-065 · Bank Transaction Rule fields from `bank_entry_type`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule · confidence high

The Bank Transaction Rule schema defines the following fields. The schema defines `bank_entry_type` (Select) with choices `Single Account`, `Multiple Accounts`. The schema defines `party_type` (Link) using `DocType`. The schema defines `party` (Dynamic Link) using `party_type`. The schema defines `accounts` (Table) using `Bank Transaction Rule Accounts`.

**Evidence** [bank_transaction_rule.py L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L57-L87) `<module>`; [bank_transaction_rule.json L100–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L100-L140) `<module>`

---

<a id="e-acc-bank-066"></a>

### E-ACC-BANK-066 · Bank Transaction Rule role grants

`permission` · trigger `called-by:metadata` · applies to Bank Transaction Rule · confidence high

The role grants for Bank Transaction Rule apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. Accounts User has create, delete, email, export, print, read, report, share, write rights. Accounts Manager has create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bank_transaction_rule.py L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L57-L87) `<module>`; [bank_transaction_rule.json L152–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.json#L152-L195) `<module>`

---

<a id="e-acc-bank-067"></a>

### E-ACC-BANK-067 · Bank Transaction Rule Accounts identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule Accounts · confidence high

The framework defines Bank Transaction Rule Accounts as a child table, renamable, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [bank_transaction_rule_accounts.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.py#L8-L26) `<module>`; [bank_transaction_rule_accounts.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.json#L1-L16) `<module>`; [bank_transaction_rule_accounts.json L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.json#L52-L68) `<module>`

---

<a id="e-acc-bank-068"></a>

### E-ACC-BANK-068 · Bank Transaction Rule Accounts fields from `account`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule Accounts · confidence high

The Bank Transaction Rule Accounts schema defines the following fields. The schema defines `account` (Link) using `Account`, required. The schema defines `party_type` (Link) using `Party Type`. The schema defines `party` (Dynamic Link) using `party_type`. The schema defines `debit` (Data). The schema defines `credit` (Data).

**Evidence** [bank_transaction_rule_accounts.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.py#L8-L26) `<module>`; [bank_transaction_rule_accounts.json L17–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.json#L17-L46) `<module>`

---

<a id="e-acc-bank-069"></a>

### E-ACC-BANK-069 · Bank Transaction Rule Accounts fields from `user_remark`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule Accounts · confidence high

The Bank Transaction Rule Accounts schema defines the following fields. The schema defines `user_remark` (Small Text).

**Evidence** [bank_transaction_rule_accounts.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.py#L8-L26) `<module>`; [bank_transaction_rule_accounts.json L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_accounts/bank_transaction_rule_accounts.json#L47-L51) `<module>`

---

<a id="e-acc-bank-070"></a>

### E-ACC-BANK-070 · Bank Transaction Rule Description Conditions identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule Description Conditions · confidence high

The framework defines Bank Transaction Rule Description Conditions as a child table, renamable, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [bank_transaction_rule_description_conditions.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_description_conditions/bank_transaction_rule_description_conditions.py#L8-L22) `<module>`; [bank_transaction_rule_description_conditions.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_description_conditions/bank_transaction_rule_description_conditions.json#L1-L12) `<module>`; [bank_transaction_rule_description_conditions.json L28–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_description_conditions/bank_transaction_rule_description_conditions.json#L28-L44) `<module>`

---

<a id="e-acc-bank-071"></a>

### E-ACC-BANK-071 · Bank Transaction Rule Description Conditions fields from `check`

`data-model` · trigger `called-by:metadata` · applies to Bank Transaction Rule Description Conditions · confidence high

The Bank Transaction Rule Description Conditions schema defines the following fields. The schema defines `check` (Select) with choices `Contains`, `Starts With`, `Ends With`, `Regex`, required. The schema defines `value` (Small Text), required.

**Evidence** [bank_transaction_rule_description_conditions.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_description_conditions/bank_transaction_rule_description_conditions.py#L8-L22) `<module>`; [bank_transaction_rule_description_conditions.json L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule_description_conditions/bank_transaction_rule_description_conditions.json#L13-L27) `<module>`

---

<a id="e-acc-bank-072"></a>

### E-ACC-BANK-072 · Cheque Print Template identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The framework defines Cheque Print Template as enabled for bulk editing, without a submission stage. The naming specification is `field:bank_name`. The attachment limit is one. The default sort uses `creation` in descending order.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L1–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L1-L52) `<module>`; [cheque_print_template.json L309–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L309-L363) `<module>`

---

<a id="e-acc-bank-073"></a>

### E-ACC-BANK-073 · Cheque Print Template fields from `has_print_format`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `has_print_format` (Check) defaulting to `0`, read-only, hidden, excluded from copies, permission level `1`. The schema defines `print_format_creation` (Datetime), read-only, hidden, excluded from copies, permission level `1`. The schema defines `bank_name` (Data), required, unique, excluded from copies. The schema defines `cheque_size` (Select) with choices blank, `Regular`, `A4` defaulting to `Regular`. The schema defines `starting_position_from_top_edge` (Float), precision `2`. The form makes `starting_position_from_top_edge` visible when `cheque_size` equals `A4`.

**Conditions**

- The form makes `starting_position_from_top_edge` visible when `cheque_size` equals `A4`.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L58–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L58-L106) `<module>`

---

<a id="e-acc-bank-074"></a>

### E-ACC-BANK-074 · Cheque Print Template fields from `cheque_width`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `cheque_width` (Float) defaulting to `20.00`, precision `2`. The schema defines `cheque_height` (Float) defaulting to `9.00`, precision `2`. The schema defines `scanned_cheque` (Attach). The schema defines `is_account_payable` (Check) defaulting to `1`. The schema defines `acc_pay_dist_from_top_edge` (Float) defaulting to `1.00`, precision `2`. The form makes `acc_pay_dist_from_top_edge` visible when `is_account_payable` is set.

**Conditions**

- The form makes `acc_pay_dist_from_top_edge` visible when `is_account_payable` is set.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L107–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L107-L143) `<module>`

---

<a id="e-acc-bank-075"></a>

### E-ACC-BANK-075 · Cheque Print Template fields from `acc_pay_dist_from_left_edge`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `acc_pay_dist_from_left_edge` (Float) defaulting to `9.00`, precision `2`. The schema defines `message_to_show` (Data) defaulting to `Acc. Payee`. The schema defines `date_dist_from_top_edge` (Float) defaulting to `1.00`, precision `2`. The schema defines `date_dist_from_left_edge` (Float) defaulting to `15.00`, precision `2`. The schema defines `payer_name_from_top_edge` (Float) defaulting to `2.00`, precision `2`. The form makes `acc_pay_dist_from_left_edge` visible when `is_account_payable` is set. The form makes `message_to_show` visible when `is_account_payable` is set.

**Conditions**

- The form makes `acc_pay_dist_from_left_edge` visible when `is_account_payable` is set.
- The form makes `message_to_show` visible when `is_account_payable` is set.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L144–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L144-L194) `<module>`

---

<a id="e-acc-bank-076"></a>

### E-ACC-BANK-076 · Cheque Print Template fields from `payer_name_from_left_edge`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `payer_name_from_left_edge` (Float) defaulting to `3.00`, precision `2`. The schema defines `amt_in_words_from_top_edge` (Float) defaulting to `3.00`, precision `2`. The schema defines `amt_in_words_from_left_edge` (Float) defaulting to `4.00`, precision `2`. The schema defines `amt_in_word_width` (Float) defaulting to `15.00`, precision `2`. The schema defines `amt_in_words_line_spacing` (Float) defaulting to `0.50`, precision `2`.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L195–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L195-L238) `<module>`

---

<a id="e-acc-bank-077"></a>

### E-ACC-BANK-077 · Cheque Print Template fields from `amt_in_figures_from_top_edge`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `amt_in_figures_from_top_edge` (Float) defaulting to `3.50`, precision `2`. The schema defines `amt_in_figures_from_left_edge` (Float) defaulting to `16.00`, precision `2`. The schema defines `acc_no_dist_from_top_edge` (Float) defaulting to `5.00`, precision `2`. The schema defines `acc_no_dist_from_left_edge` (Float) defaulting to `4.00`, precision `2`. The schema defines `signatory_from_top_edge` (Float) defaulting to `6.00`, precision `2`.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L244–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L244-L292) `<module>`

---

<a id="e-acc-bank-078"></a>

### E-ACC-BANK-078 · Cheque Print Template fields from `signatory_from_left_edge`

`data-model` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The Cheque Print Template schema defines the following fields. The schema defines `signatory_from_left_edge` (Float) defaulting to `15.00`, precision `2`.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L293–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L293-L299) `<module>`

---

<a id="e-acc-bank-079"></a>

### E-ACC-BANK-079 · Cheque Print Template role grants

`permission` · trigger `called-by:metadata` · applies to Cheque Print Template · confidence high

The role grants for Cheque Print Template apply at the base level unless stated otherwise. System Manager has create, delete, email, export, print, read, report, share, write rights. System Manager has read, write at level 1 rights. Accounts Manager has create, delete, email, export, print, read, report, share, write rights. Accounts User has email, export, print, read, report, share rights.

**Evidence** [cheque_print_template.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.py#L12-L47) `<module>`; [cheque_print_template.json L318–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cheque_print_template/cheque_print_template.json#L318-L363) `<module>`

---

<a id="e-acc-bank-080"></a>

### E-ACC-BANK-080 · Currency Exchange Settings identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings · confidence high

The framework defines Currency Exchange Settings as a singleton, tracked for changes, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [currency_exchange_settings.py L12–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L12-L36) `<module>`; [currency_exchange_settings.json L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L1-L23) `<module>`; [currency_exchange_settings.json L104–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L104-L138) `<module>`

---

<a id="e-acc-bank-081"></a>

### E-ACC-BANK-081 · Currency Exchange Settings fields from `disabled`

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings · confidence high

The Currency Exchange Settings schema defines the following fields. The schema defines `disabled` (Check) defaulting to `0`. The schema defines `service_provider` (Select) with choices `frankfurter.dev`, `exchangerate.host`, `frankfurter.dev - v2`, `Custom`, required. The schema defines `api_endpoint` (Data), required. The schema defines `use_http` (Check) defaulting to `0`. The schema defines `access_key` (Data). The form makes `api_endpoint` read-only when `service_provider` differs from `Custom`. The form makes `use_http` visible when `service_provider` differs from `Custom`. The form makes `access_key` visible when `service_provider` equals `exchangerate.host`.

**Conditions**

- The form makes `api_endpoint` read-only when `service_provider` differs from `Custom`.
- The form makes `use_http` visible when `service_provider` differs from `Custom`.
- The form makes `access_key` visible when `service_provider` equals `exchangerate.host`.

**Evidence** [currency_exchange_settings.py L12–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L12-L36) `<module>`; [currency_exchange_settings.json L29–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L29-L103) `<module>`

---

<a id="e-acc-bank-082"></a>

### E-ACC-BANK-082 · Currency Exchange Settings fields from `url`

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings · confidence high

The Currency Exchange Settings schema defines the following fields. The schema defines `url` (Data), read-only. The schema defines `req_params` (Table) using `Currency Exchange Settings Details`, required. The schema defines `result_key` (Table) using `Currency Exchange Settings Result`, required. The form makes `req_params` read-only when `service_provider` differs from `Custom`. The form makes `result_key` read-only when `service_provider` differs from `Custom`.

**Conditions**

- The form makes `req_params` read-only when `service_provider` differs from `Custom`.
- The form makes `result_key` read-only when `service_provider` differs from `Custom`.

**Evidence** [currency_exchange_settings.py L12–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L12-L36) `<module>`; [currency_exchange_settings.json L37–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L37-L77) `<module>`

---

<a id="e-acc-bank-083"></a>

### E-ACC-BANK-083 · Currency Exchange Settings role grants

`permission` · trigger `called-by:metadata` · applies to Currency Exchange Settings · confidence high

The role grants for Currency Exchange Settings apply at the base level unless stated otherwise. System Manager has create, delete, email, print, read, share, write rights. Accounts User has email, print, read, share rights.

**Evidence** [currency_exchange_settings.py L12–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L12-L36) `<module>`; [currency_exchange_settings.json L114–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L114-L138) `<module>`

---

<a id="e-acc-bank-084"></a>

### E-ACC-BANK-084 · Currency Exchange Settings Details identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings Details · confidence high

The framework defines Currency Exchange Settings Details as a child table, tracked for changes, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [currency_exchange_settings_details.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_details/currency_exchange_settings_details.py#L8-L22) `<module>`; [currency_exchange_settings_details.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_details/currency_exchange_settings_details.json#L1-L11) `<module>`; [currency_exchange_settings_details.json L26–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_details/currency_exchange_settings_details.json#L26-L40) `<module>`

---

<a id="e-acc-bank-085"></a>

### E-ACC-BANK-085 · Currency Exchange Settings Details fields from `key`

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings Details · confidence high

The Currency Exchange Settings Details schema defines the following fields. The schema defines `key` (Data), required. The schema defines `value` (Data), required.

**Evidence** [currency_exchange_settings_details.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_details/currency_exchange_settings_details.py#L8-L22) `<module>`; [currency_exchange_settings_details.json L12–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_details/currency_exchange_settings_details.json#L12-L25) `<module>`

---

<a id="e-acc-bank-086"></a>

### E-ACC-BANK-086 · Currency Exchange Settings Result identity and lifecycle

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings Result · confidence high

The framework defines Currency Exchange Settings Result as a child table, tracked for changes, without a submission stage. The default sort uses `creation` in descending order.

**Evidence** [currency_exchange_settings_result.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_result/currency_exchange_settings_result.py#L8-L21) `<module>`; [currency_exchange_settings_result.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_result/currency_exchange_settings_result.json#L1-L10) `<module>`; [currency_exchange_settings_result.json L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_result/currency_exchange_settings_result.json#L18-L32) `<module>`

---

<a id="e-acc-bank-087"></a>

### E-ACC-BANK-087 · Currency Exchange Settings Result fields from `key`

`data-model` · trigger `called-by:metadata` · applies to Currency Exchange Settings Result · confidence high

The Currency Exchange Settings Result schema defines the following fields. The schema defines `key` (Data), required.

**Evidence** [currency_exchange_settings_result.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_result/currency_exchange_settings_result.py#L8-L21) `<module>`; [currency_exchange_settings_result.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings_result/currency_exchange_settings_result.json#L11-L17) `<module>`

---

<a id="e-acc-bank-088"></a>

### E-ACC-BANK-088 · Linked contacts

`defaulting` · trigger `onload` · applies to Bank, Bank Account · confidence high

Opening a bank or bank account loads address and contact display lists into the document’s load response using its type and name.

**Evidence** [bank.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.py#L32-L34) `Bank.onload`; [bank_account.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L49-L51) `BankAccount.onload`; [address_and_contact.py L10–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L10-L16) `load_address_and_contact`

---

<a id="e-acc-bank-089"></a>

### E-ACC-BANK-089 · Remove bank links

`state` · trigger `on_trash` · applies to Bank, Bank Account · confidence high

Deleting either master looks up linked contacts and addresses. It deletes a parent with only one link and otherwise removes the first matching link and saves that parent. Deleting a bank account also directly deletes all its balance records.

**Conditions**

- The dynamic link matches both master type and name.

**Porting notes**

- The parent contact or address is deleted or saved without any permission override, so a user who lacks rights on that record can be blocked from deleting the bank or bank account.

**Evidence** [bank.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.py#L36-L37) `Bank.on_trash`; [bank_account.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L56-L60) `BankAccount.on_trash`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`

---

<a id="e-acc-bank-090"></a>

### E-ACC-BANK-090 · Contact panels

`defaulting` · trigger `client` · applies to Bank, Bank Account · confidence high

Refresh hides and clears contact and address panels for a local document and renders them for a saved one. The bank account form sets itself as the dynamic link target.

**Conditions**

- The form distinguishes local from stored records.

**Evidence** [bank.js L5–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L5-L16) `<module>`; [bank_account.js L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.js#L21-L30) `<module>`

---

<a id="e-acc-bank-091"></a>

### E-ACC-BANK-091 · Bank dashboard links

`data-model` · trigger `called-by:get_data` · applies to Bank · confidence high

The bank dashboard groups related Bank Account and Bank Guarantee records using their `bank` link.

**Evidence** [bank_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank_dashboard.py#L4-L8) `get_data`

---

<a id="e-acc-bank-092"></a>

### E-ACC-BANK-092 · Mapping target choices

`defaulting` · trigger `client` · applies to Bank · confidence high

On refresh the bank form requests Bank Transaction metadata and offers field names except section and column breaks in the mapping grid if present.

**Conditions**

- The mapping grid exists.

**Porting notes**

- The options are assigned outside the metadata callback.

**Evidence** [bank.js L5–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L5-L7) `<module>`; [bank.js L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L25-L42) `<module>`

---

<a id="e-acc-bank-093"></a>

### E-ACC-BANK-093 · Renew Plaid access

`integration` · trigger `client` · applies to Bank · confidence high

A bank with a token offers link renewal. It reads the environment, requests an update token by GET for this bank and opens Plaid Link using the stable script, reusing an existing script element. Success sends the response to update account identifiers and then confirms renewal.

**Conditions**

- The bank has `plaid_access_token` and the user requests renewal.

**Steps**

1. On the server require Plaid Settings access and read access to the Bank, refuse a Bank without a stored `plaid_access_token`, then request a token in update mode.

**Settings**

- Plaid Settings `plaid_env` selects the environment.

**Refused when**

- An empty link token is meant to be refused, but the check tests the pending call result rather than its value, so it never fires.
- Script or opening failure reports a connection issue and logs the error.
- The server refuses a Bank that is not linked with Plaid.

**Edge cases**

- The client asks for the token with GET while the server method is declared to accept only POST, so as written the declared request methods do not match.
- The success callback passes its second argument to the account-identifier update.

**Porting notes**

- The token check precedes promise resolution.

**Evidence** [bank.js L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L17-L21) `<module>`; [bank.js L44–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank/bank.js#L44-L132) `<module>`; [plaid_settings.py L371–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/erpnext_integrations/doctype/plaid_settings/plaid_settings.py#L371-L383) `get_link_token_for_update`

---

<a id="e-acc-bank-094"></a>

### E-ACC-BANK-094 · Account name

`naming` · trigger `autoname` · applies to Bank Account · confidence high

The bank account name joins `account_name` and `bank` with a hyphen surrounded by one space on each side.

**Evidence** [bank_account.py L53–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L53-L54) `BankAccount.autoname`

---

<a id="e-acc-bank-095"></a>

### E-ACC-BANK-095 · Company account links

`validation` · trigger `validate` · applies to Bank Account · confidence high

Validation checks company accounts before adjusting defaults. A company account needs a company and ledger account in that order, then undergoes ledger checks. Other accounts bypass these requirements.

**Conditions**

- The company flag `is_company_account` is set.

**Refused when**

- Missing company prompts for the company.
- Missing ledger link prompts for a company account.

**Evidence** [bank_account.py L62–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L62-L64) `BankAccount.validate`; [bank_account.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L66-L74) `BankAccount.validate_is_company_account`

---

<a id="e-acc-bank-096"></a>

### E-ACC-BANK-096 · Eligible bank ledger

`validation` · trigger `validate` · applies to Bank Account · confidence high

When a bank account is designated as a company account, the system checks the cached ledger record. It rejects a ledger belonging to another company, a group ledger or a ledger whose type is not Bank.

**Conditions**

- The account is being checked as a company account.

**Refused when**

- A different company causes a company mismatch error.
- A group or another type causes a bank leaf requirement error.

**Evidence** [bank_account.py L76–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L76-L83) `BankAccount.validate_account`

---

<a id="e-acc-bank-097"></a>

### E-ACC-BANK-097 · Exclusive ledger link

`validation` · trigger `validate` · applies to Bank Account · confidence high

A ledger selected for a company account must be unused by every other bank account, including disabled ones. The current name is exempt.

**Conditions**

- Another record links the same account under a different name.

**Refused when**

- The user receives the conflicting links and must choose another ledger.

**Evidence** [bank_account.py L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L85-L93) `BankAccount.validate_account`

---

<a id="e-acc-bank-098"></a>

### E-ACC-BANK-098 · Default account scope

`state` · trigger `validate` · applies to Bank Account · confidence high

Validating a disabled bank account clears its default flag (`is_default`). If the account is still marked default, the system directly writes `is_default` = 0 on the stored default records whose `party_type`, `party`, `is_company_account` and `company` all equal those of this account; the stored copy of this account is not excluded, and the save that follows writes its own flag again. Accounts that are not marked default leave their peers unchanged. Only the bank account records are written; this step does not touch a default stored on the company or the party.

**Conditions**

- The account is disabled or marked default.

**Edge cases**

- A filter value that is empty in the sense of null matches only stored null values, so for company accounts without a party the peers are those whose party fields are null.

**Porting notes**

- Concurrent saves can race between the bulk reset and the save.
- The reset is a direct database write, so the peer records get no validation or document events.

**Open questions**

- It was not established whether unset party fields can be stored as empty text, which the null filter would not match.

**Evidence** [bank_account.py L62–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L62-L64) `BankAccount.validate`; [bank_account.py L95–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L95-L111) `BankAccount.update_default_bank_account`; [query.py L767–784](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L767-L784) `Engine._build_criterion_for_simple_filter`

---

<a id="e-acc-bank-099"></a>

### E-ACC-BANK-099 · Party default

`defaulting` · trigger `called-by:get_party_bank_account (get_party_details, get_payment_entry, payment request creation)` · applies to Bank Account · confidence high

The party default lookup returns the name of an enabled bank account that is marked default for the given `party_type` and `party`, with no company or company-account filter, and returns nothing when none matches. Payment Entry party details call it only for a Customer or Supplier. Creating a payment from an order or invoice calls it for a Customer or Supplier to set `party_bank_account`, and also when no bank or cash account was resolved, in which case the ledger of the returned bank account is tried. Payment request creation calls it only when the caller passed `party_type`, and otherwise uses an empty value.

**Conditions**

- Both party keys match and the record is default and enabled.

**Evidence** [bank_account.py L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L114-L119) `get_party_bank_account`; [payment_entry.py L2978–2980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2978-L2980) `get_party_details`; [payment_entry.py L3213–3217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3213-L3217) `get_payment_entry`; [payment_entry.py L3269–3272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3269-L3272) `get_payment_entry`; [payment_request.py L825–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L831) `make_payment_request`

---

<a id="e-acc-bank-100"></a>

### E-ACC-BANK-100 · Company default precedence

`defaulting` · trigger `called-by:get_party_details (and any caller of get_default_company_bank_account)` · applies to Bank Account · confidence high

Prefer the party’s `default_bank_account` if found, enabled and in the requested company, without requiring the company-account flag. Otherwise seek an enabled company account marked default for that company. With `ignore_permissions` false return nothing unless the selected record grants select permission, without retrying the fallback.

**Conditions**

- The override passes the existence, company and disabled checks or a fallback is sought.
- Permission bypass defaults to true.

**Edge cases**

- Payment Entry party details call this lookup only for a Customer or Supplier and pass `ignore_permissions` as false.

**Evidence** [bank_account.py L122–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L122-L144) `get_default_company_bank_account`; [payment_entry.py L2978–2980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2978-L2980) `get_party_details`

---

<a id="e-acc-bank-101"></a>

### E-ACC-BANK-101 · Read bank details

`permission` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.get_bank_account_details` · applies to Bank Account · confidence high

The service requires read access to the named bank account before returning the cached ledger link, bank and account number as a mapping.

**Conditions**

- The caller can read the specified record.

**Refused when**

- Missing read permission blocks disclosure.

**Evidence** [bank_account.py L147–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L147-L152) `get_bank_account_details`

---

<a id="e-acc-bank-102"></a>

### E-ACC-BANK-102 · List company accounts

`integration` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.get_list` · applies to Bank Account · confidence high

GET lists company accounts for the supplied company, defaults first. Each result includes name, ledger, company, display name, default flag, bank, type, subtype, number, last integration date, credit card flag and the cached currency of the ledger.

**Conditions**

- Only company accounts qualify.
- Disabled accounts are excluded unless `show_disabled` is true.

**Evidence** [bank_account.py L155–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L155-L193) `get_list`

---

<a id="e-acc-bank-103"></a>

### E-ACC-BANK-103 · Account selectors

`defaulting` · trigger `client` · applies to Bank Account · confidence high

The account picker offers only Bank ledgers that are leaves in the selected company. The party type picker delegates to `get_party_type`.

**Evidence** [bank_account.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.js#L4-L20) `<module>`

---

<a id="e-acc-bank-104"></a>

### E-ACC-BANK-104 · Disconnect integration

`state` · trigger `client` · applies to Bank Account · confidence high

When an integration identifier exists, confirmation of the unlink action sets `integration_id` to empty on the form. Declining leaves it unchanged.

**Conditions**

- The identifier exists and the user confirms.

**Evidence** [bank_account.js L32–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.js#L32-L43) `<module>`

---

<a id="e-acc-bank-105"></a>

### E-ACC-BANK-105 · Balance as of date

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.get_closing_balance_as_per_statement` · applies to Bank Account Balance · confidence high

GET returns the latest visible statement balance and its date for the bank account on or before the requested date. If none qualifies it returns zero and a null date.

**Conditions**

- The account matches and the balance date does not exceed the cutoff.

**Evidence** [bank_account.py L196–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L196-L211) `get_closing_balance_as_per_statement`

---

<a id="e-acc-bank-106"></a>

### E-ACC-BANK-106 · Authorize balance change

`permission` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.set_closing_balance_as_per_statement` · applies to Bank Account Balance · confidence high

POST converts the bank account argument to text and requires a nonempty value and write permission on that account before passing the date and balance to the internal writer.

**Conditions**

- The account name is nonempty and writable.

**Refused when**

- An empty or unauthorized account produces a permission denial without a traceback.

**Evidence** [bank_account.py L214–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L214-L223) `set_closing_balance_as_per_statement`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestBankAccount.test_set_closing_balance_refuses_bank_account_outside_company_fence`, `TestBankAccount.test_set_closing_balance_refuses_bank_account_outside_bank_account_fence`

---

<a id="e-acc-bank-107"></a>

### E-ACC-BANK-107 · Replace or create balance

`state` · trigger `called-by:set_closing_balance_as_per_statement; called-by:bank statement import completion` · applies to Bank Account Balance · confidence high

The internal writer keeps one statement closing balance per bank account and date. If a `Bank Account Balance` exists for the pair, it loads it, replaces `balance` with the supplied figure and saves; otherwise it creates and saves a new record with the account, date and amount. Both paths save the document normally, so the balance validations and the user’s create or write rights on the balance record apply in addition to any check made by the caller. A completed bank statement import calls the writer with its `bank_account`, the calendar day of `end_date` and `closing_balance`, only when `closing_balance` is not null (zero is written) and `end_date` is set.

**Conditions**

- The existence check uses both the bank account and the date.
- The import path additionally needs a non-null closing balance and a set end date.

**Refused when**

- The public setter refuses an empty bank account or one the user may not write, with a permission denial.

**Porting notes**

- The lookup and insertion are separate operations.

**Evidence** [bank_account.py L226–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L226-L238) `_set_closing_balance_as_per_statement`; [bank_statement_import_log.py L562–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L562-L565) `BankStatementImportLog.insert_transactions`; [bank_account.py L214–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L214-L223) `set_closing_balance_as_per_statement`

**Tests cited** `TestBankAccountBalance.test_duplicate_balance_and_update`, `TestBankAccount.test_set_closing_balance_refuses_bank_account_outside_company_fence`

---

<a id="e-acc-bank-108"></a>

### E-ACC-BANK-108 · Balance ownership

`validation` · trigger `validate` · applies to Bank Account Balance · confidence high

When validating a statement closing balance, the system checks whether the linked bank account is marked as a company account. It rejects the balance if that designation is absent or false.

**Conditions**

- The linked company-account flag is false or missing.

**Refused when**

- When the linked account lacks the company designation, the user is told to use a company bank account for the closing balance.

**Evidence** [bank_account_balance.py L25–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L25-L27) `BankAccountBalance.validate`

---

<a id="e-acc-bank-109"></a>

### E-ACC-BANK-109 · Unique daily balance

`validation` · trigger `validate` · applies to Bank Account Balance · confidence high

The system rejects another balance name for the same account and date. Schema updates also create a database uniqueness constraint on that pair.

**Conditions**

- Another name has the same bank account and date.

**Refused when**

- A duplicate error identifies the account and formatted date.

**Evidence** [bank_account_balance.py L29–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L29-L38) `BankAccountBalance.validate`; [bank_account_balance.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account_balance/bank_account_balance.py#L41-L42) `on_doctype_update`

**Tests cited** `TestBankAccountBalance.test_duplicate_balance_and_update`

---

<a id="e-acc-bank-110"></a>

### E-ACC-BANK-110 · Guarantee party

`validation` · trigger `validate` · applies to Bank Guarantee · confidence high

A guarantee needs at least one customer or supplier. Supplying both passes this check.

**Conditions**

- Neither party is present.

**Refused when**

- Validation asks for a customer or supplier.

**Evidence** [bank_guarantee.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L45-L47) `BankGuarantee.validate`

---

<a id="e-acc-bank-111"></a>

### E-ACC-BANK-111 · Guarantee submission

`validation` · trigger `on_submit` · applies to Bank Guarantee · confidence high

Before accepting submission the system checks the guarantee number, beneficiary name and bank in that order. It stops at the first omission.

**Conditions**

- Submission requires all three values.

**Refused when**

- An absent number prompts for the guarantee identifier.
- An absent beneficiary prompts for the beneficiary name.
- An absent bank prompts for the institution.

**Evidence** [bank_guarantee.py L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L49-L55) `BankGuarantee.on_submit`

---

<a id="e-acc-bank-112"></a>

### E-ACC-BANK-112 · Order values for guarantees

`permission` · trigger `api:erpnext.accounts.doctype.bank_guarantee.bank_guarantee.get_voucher_details` · applies to Bank Guarantee · confidence high

The service requires a string reference and Bank Guarantee access. Receiving selects the Sales Order grand total, customer and project. Every other direction selects the Purchase Order grand total and supplier. There is no separate order permission check here.

**Conditions**

- The reference is text and guarantee permission passes.

**Refused when**

- A nonstring reference raises a type error.
- Missing guarantee permission blocks the lookup.

**Evidence** [bank_guarantee.py L58–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L58-L76) `get_voucher_details`

---

<a id="e-acc-bank-113"></a>

### E-ACC-BANK-113 · Guarantee company restrictions

`permission` · trigger `called-by:has_permission` · applies to Bank Guarantee · confidence high

Where company restrictions apply, list and document checks exclude guarantees linked to any nonempty disallowed company through bank account, ledger, project or the corresponding sales or purchase order. Blank links and blank companies do not block access. For write, submission and cancellation of an existing named record, also check stored links.

**Conditions**

- Allowed companies are nonempty.
- Dynamic links apply only for the matching order type.

**Refused when**

- A link to another restricted company denies document access.

**Evidence** [bank_guarantee.py L10–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L10-L40) `<module>`; [hooks.py L350–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L350-L361) `<module>`; [hooks.py L371–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L371-L382) `<module>`; [linked_company_permission.py L31–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L31-L37) `<module>`; [linked_company_permission.py L46–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L46-L110) `<module>`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`

---

<a id="e-acc-bank-114"></a>

### E-ACC-BANK-114 · Guarantee link choices

`defaulting` · trigger `client` · applies to Bank Guarantee · confidence high

The form copies ledger, account number, IBAN and branch from the bank account and SWIFT from the bank. It filters accounts by bank and company and projects by customer. It limits references to sales and purchase orders, setting sales for Receiving and purchase for Providing and leaving other directions alone.

**Conditions**

- The corresponding link or direction changes.

**Porting notes**

- The guarantee schema does not declare a company field.

**Evidence** [bank_guarantee.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.js#L4-L42) `<module>`

---

<a id="e-acc-bank-115"></a>

### E-ACC-BANK-115 · Apply order response

`defaulting` · trigger `client` · applies to Bank Guarantee · confidence high

When both reference fields exist the form requests values by guarantee direction and order name. It fills customer for sales references or supplier otherwise, plus project and amount from the grand total, only for truthy returned values. A zero total leaves the amount unchanged.

**Conditions**

- Both reference fields exist and a response supplies the corresponding value.

**Evidence** [bank_guarantee.js L44–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.js#L44-L64) `<module>`

---

<a id="e-acc-bank-116"></a>

### E-ACC-BANK-116 · Inclusive validity

`calculation` · trigger `client` · applies to Bank Guarantee · confidence high

Changing either start date or validity recalculates the guarantee end date in calendar days. The start counts as the first day.

**Conditions**

- Either input changes.

**Edge cases**

- A validity of zero gives an end date one day before the start date.
- Server validation of the guarantee only requires a customer or supplier and does not recompute `end_date`.

**Formula**

End date = start date + (validity − 1) days.

**Evidence** [bank_guarantee.js L66–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.js#L66-L73) `<module>`; [bank_guarantee.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L45-L47) `BankGuarantee.validate`

---

<a id="e-acc-bank-117"></a>

### E-ACC-BANK-117 · Rebuild clearance rows

`calculation` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.get_payment_entries` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Sort combined entries stably by posting day ascending, clear previous rows and append one per result. Format the absolute debit less credit using the row currency or default currency. Append the debit label only for a positive net, otherwise the credit label. Normalize posting date and discard source debit, credit and currency fields.

**Conditions**

- Entries have been fetched successfully.

**Settings**

- The integer `currency_precision` default controls display and falls back to 2 when falsy.

**Formula**

Net = numeric debit − numeric credit, with absent values treated as zero.

**Evidence** [bank_clearance.py L42–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L42-L70) `BankClearance.get_payment_entries`

**Tests cited** `TestBankClearance.test_bank_clearance`, `TestBankClearance.test_bank_clearance_with_loan`, `TestBankClearance.test_update_clearance_date_on_si`

---

<a id="e-acc-bank-118"></a>

### E-ACC-BANK-118 · Fetch clearance candidates

`integration` · trigger `called-by:BankClearance.get_payment_entries` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Collecting clearance candidates requires `from_date`, `to_date` and a ledger `account` that the user may read. The system then concatenates the rows of every `get_payment_entries_for_bank_clearance` hook in registration order, passing the two dates, the ledger, `bank_account` and the switches `include_reconciled_entries` and `include_pos_transactions`, and treats an empty response as no rows. The ERPNext provider accepts `bank_account` but filters only by the ledger, so choosing a bank account does not narrow its result. The Lending application, when installed, registers its own provider that adds loan disbursements (as credits) and loan repayments (as debits).

**Conditions**

- Both endpoints and a readable account are supplied.

**Refused when**

- Either missing endpoint prompts for both dates.
- A missing ledger prompts for an account.
- Missing ledger read permission blocks collection.

**Edge cases**

- The ERPNext provider applies no company filter; rows are selected by ledger and posting date.

**Evidence** [bank_clearance.py L72–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L72-L97) `BankClearance.get_entries_for_account`; [hooks.py L710–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L710-L712) `<module>`; [bank_clearance.py L257–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L257-L289) `get_payment_entries_for_bank_clearance`; [hooks.py L275–277](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L275-L277) `<module>`; [utils.py L12–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L12-L36) `get_payment_entries_for_bank_clearance`; [utils.py L43–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L43-L73) `get_payment_entries_for_bank_clearance`

**Tests cited** `TestBankClearance.test_bank_clearance`, `TestBankClearance.test_bank_clearance_with_loan`

---

<a id="e-acc-bank-119"></a>

### E-ACC-BANK-119 · Journal clearance totals

`calculation` · trigger `called-by:BankClearance.get_entries_for_account` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Select submitted non-opening journals for the ledger in the inclusive posting interval. Group by account and journal, returning separate account-currency debit and credit totals with cheque number and date, posting day, contra account, currency and clearance date. Order by posting day then descending name.

**Conditions**

- The ledger matches, submission is complete and `is_opening` is No.
- Unless `include_reconciled_entries` is set, only null or all-zero clearance dates qualify.

**Edge cases**

- The journal query applies no finance book or company filter. A journal with several rows on the ledger appears once, and its contra account comes from one of those rows.
- An entry whose `is_opening` value is not exactly No, including a null value, is left out.

**Formula**

Debit and credit each equal the sum of the corresponding account-currency amounts.

**Evidence** [bank_clearance.py L257–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L257-L299) `get_payment_entries_for_bank_clearance`

---

<a id="e-acc-bank-120"></a>

### E-ACC-BANK-120 · Payment clearance totals

`calculation` · trigger `called-by:BankClearance.get_entries_for_account` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Take submitted payments with either account matching and posting day in range inclusive, ordered by day then descending name. A source match credits paid amount plus taxes, using base taxes only for Pay in company source currency. Otherwise debit received amount plus taxes, using base taxes for company target currency. Include reference number and date, clearance date, party or if null opposite account, and target currency for a target match or source currency otherwise.

**Conditions**

- The company joins, the date and account qualify and the payment is submitted.
- Unless `include_reconciled_entries` is set the clearance date must be null or all zeros.

**Formula**

Matched side amount = paid or received principal + applicable taxes and charges. The other side is zero.

**Evidence** [bank_clearance.py L301–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L301-L372) `get_payment_entries_for_bank_clearance`

**Tests cited** `TestBankClearance.test_bank_clearance`

---
