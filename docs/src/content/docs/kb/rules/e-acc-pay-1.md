---
title: "E-ACC-PAY: rules 001 to 120"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pay-001"></a>

### E-ACC-PAY-001 · Advance Payment Ledger Entry schema

`data-model` · trigger `schema` · applies to Advance Payment Ledger Entry · confidence high

Advance Payment Ledger Entry is a document without submission. The schema grants these operations by role. Accounts User can email, export, print, read, report, share. Accounts Manager can email, export, print, read, report, share. Auditor can email, export, print, read, report, share. The document permits renaming.

**Conditions**

- The Float field `exchange_rate` is optional by default. It is read-only. It uses precision `9`. Display this field when `exchange_rate`.
- The Currency field `base_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `base_amount`.

**Steps**

1. The Link field `company` is optional by default. Its schema option is `Company`. It is read-only.
2. The Link field `voucher_type` is optional by default. Its schema option is `DocType`. It is read-only.
3. The Dynamic Link field `voucher_no` is optional by default. Its schema option is `voucher_type`. It is read-only.
4. The Link field `against_voucher_type` is optional by default. Its schema option is `DocType`. It is read-only.
5. The Dynamic Link field `against_voucher_no` is optional by default. Its schema option is `against_voucher_type`. It is read-only.
6. The Link field `currency` is optional by default. Its schema option is `Currency`. It is read-only.
7. The Float field `exchange_rate` is optional by default. It is read-only. It uses precision `9`. Display this field when `exchange_rate`.
8. The Currency field `amount` is optional by default. Its schema option is `currency`. It is read-only.
9. The Currency field `base_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `base_amount`.
10. The Data field `event` is optional by default. It is read-only.
11. The Check field `delinked` is optional by default. It is read-only. It defaults to `0`.
12. The type is flagged `in_create`, so users do not create these records from the form interface.

**Evidence** [advance_payment_ledger_entry.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L1-L31) `<module>`; [advance_payment_ledger_entry.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L1-L140) `<module>`; [advance_payment_ledger_entry.json L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L141-L143) `<module>`; [advance_payment_ledger_entry.json L102–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L102-L102) `<module>`

---

<a id="e-acc-pay-002"></a>

### E-ACC-PAY-002 · Mode of Payment schema

`data-model` · trigger `schema` · applies to Mode of Payment · confidence high

Mode of Payment is a document without submission. Its naming rule is `field:mode_of_payment`. The schema grants these operations by role. Accounts Manager can create, email, print, read, report, share, write. Accounts User can read, report. HR User can select. HR Manager can select. Maintenance Manager can select. Maintenance User can select. Purchase Manager can select. Purchase User can select. Sales Manager can select. Sales User can select. The document permits renaming. The document permits import.

**Steps**

1. The Data field `mode_of_payment` is required. It must be unique.
2. The Check field `enabled` is optional by default. It defaults to `1`.
3. The Select field `type` is optional by default and allows `Cash / Bank / General / Phone`.
4. The Table field `accounts` is optional by default. Its schema option is `Mode of Payment Account`.
5. Quick entry is enabled, names of this type are translated and appear in global search.

**Evidence** [mode_of_payment.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L1-L28) `<module>`; [mode_of_payment.json L1–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.json#L1-L115) `<module>`; [mode_of_payment.json L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.json#L108-L108) `<module>`; [mode_of_payment.json L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.json#L110-L110) `<module>`; [mode_of_payment.json L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.json#L114-L114) `<module>`

---

<a id="e-acc-pay-003"></a>

### E-ACC-PAY-003 · Mode of Payment Account schema

`data-model` · trigger `schema` · applies to Mode of Payment Account · confidence high

Mode of Payment Account is a child table. The schema grants no separate role permissions.

**Steps**

1. The Link field `company` is optional by default. Its schema option is `Company`.
2. The Link field `default_account` is optional by default. Its schema option is `Account`.
3. The help text of `default_account` states that it is filled in automatically on a POS Invoice when this payment mode is picked.

**Evidence** [mode_of_payment_account.py L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment_account/mode_of_payment_account.py#L1-L24) `<module>`; [mode_of_payment_account.json L1–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment_account/mode_of_payment_account.json#L1-L39) `<module>`

---

<a id="e-acc-pay-004"></a>

### E-ACC-PAY-004 · Overdue Payment schema

`data-model` · trigger `schema` · applies to Overdue Payment · confidence high

Overdue Payment is a child table. The schema grants no separate role permissions. The document tracks changes.

**Conditions**

- The Currency field `paid_amount` is optional by default. Its schema option is `currency`. Display this field when `paid_amount`.
- The Currency field `discounted_amount` is optional by default. It is read-only. It defaults to `0`. Display this field when `discounted_amount`.

**Steps**

1. The Link field `sales_invoice` is required. Its schema option is `Sales Invoice`. It is read-only.
2. The Data field `payment_schedule` is optional by default. It is read-only. Omit this field from print.
3. The Int field `dunning_level` is optional by default. It is read-only. It defaults to `1`.
4. The Link field `payment_term` is optional by default. Its schema option is `Payment Term`. It is read-only. Omit this field from print.
5. The Small Text field `description` is optional by default. It is read-only. It fetches from `payment_term.description`.
6. The Date field `due_date` is optional by default. It is read-only.
7. The Data field `overdue_days` is optional by default. It is read-only.
8. The Date field `interest_from` is optional by default. It is read-only.
9. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`. It is read-only.
10. The Percent field `invoice_portion` is optional by default. It is read-only.
11. The Currency field `payment_amount` is optional by default. Its schema option is `currency`. It is read-only.
12. The Currency field `outstanding` is optional by default. Its schema option is `currency`. It is read-only. It fetches from `payment_amount`.
13. The Currency field `paid_amount` is optional by default. Its schema option is `currency`. Display this field when `paid_amount`.
14. The Currency field `discounted_amount` is optional by default. It is read-only. It defaults to `0`. Display this field when `discounted_amount`. Omit this field from print.
15. The Currency field `interest` is optional by default. Its schema option is `currency`. It is read-only.
16. Quick entry is enabled. The help text says `interest_from` is the due date, or the date of the latest earlier dunning that was paid, and that the description block is collapsible.

**Evidence** [overdue_payment.py L1–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.py#L1-L37) `<module>`; [overdue_payment.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L1-L140) `<module>`; [overdue_payment.json L141–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L141-L179) `<module>`; [overdue_payment.json L174–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L174-L174) `<module>`; [overdue_payment.json L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L17-L17) `<module>`; [overdue_payment.json L138–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L138-L138) `<module>`; [overdue_payment.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L39-L39) `<module>`

---

<a id="e-acc-pay-005"></a>

### E-ACC-PAY-005 · Payment Entry document definition

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

Payment Entry is a submittable document named from its chosen naming series, with tracked changes, data import and auto repeat. Only Accounts User and Accounts Manager hold rights on it. Its fields are described in [E-ACC-PAY-540](/kb/rules/e-acc-pay-5/#e-acc-pay-540) to [E-ACC-PAY-546](/kb/rules/e-acc-pay-5/#e-acc-pay-546).

**Steps**

1. Both roles can amend, cancel, create, delete, email, export, import, print, read, report, share, submit and write.
2. The list and links show the `title` field and the name appears in global search.
3. An upload-first creation workflow is enabled.
4. Payment Entry is linked from Bank Transaction child rows of type Bank Transaction Payments through their `payment_entry` field.

**Evidence** [payment_entry.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L5-L5) `<module>`; [payment_entry.json L793–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L793-L793) `<module>`; [payment_entry.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L4-L4) `<module>`; [payment_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L3-L3) `<module>`; [payment_entry.json L850–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L850-L850) `<module>`; [payment_entry.json L849–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L849-L849) `<module>`; [payment_entry.json L845–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L845-L845) `<module>`; [payment_entry.json L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L10-L10) `<module>`; [payment_entry.json L795–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L795-L795) `<module>`; [payment_entry.json L799–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L799-L799) `<module>`; [payment_entry.json L810–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L810-L810) `<module>`; [payment_entry.json L810–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L810-L849) `<module>`; [payment_entry.json L795–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L795-L804) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-006"></a>

### E-ACC-PAY-006 · Payment Entry Deduction schema

`data-model` · trigger `schema` · applies to Payment Entry Deduction · confidence high

Payment Entry Deduction is a child table. The schema grants no separate role permissions.

**Conditions**

- The Check field `is_exchange_gain_loss` is optional by default. It is read-only. It defaults to `0`. Display this field when `is_exchange_gain_loss`.

**Steps**

1. The Link field `account` is required. Its schema option is `Account`.
2. The Link field `cost_center` is required. Its schema option is `Cost Center`. It allows edits after submission. Omit this field from print.
3. The Currency field `amount` is required. Its schema option is `Company:company:default_currency`.
4. The Check field `is_exchange_gain_loss` is optional by default. It is read-only. It defaults to `0`. Display this field when `is_exchange_gain_loss`.
5. The Small Text field `description` is optional by default.
6. The Link field `dunning` is optional by default. Its schema option is `Dunning`. It is read-only. It is excluded from copying. Omit this field from print.
7. Quick entry is enabled.

**Evidence** [payment_entry_deduction.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_deduction/payment_entry_deduction.py#L1-L28) `<module>`; [payment_entry_deduction.json L1–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_deduction/payment_entry_deduction.json#L1-L84) `<module>`; [payment_entry_deduction.json L79–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_deduction/payment_entry_deduction.json#L79-L79) `<module>`

---

<a id="e-acc-pay-007"></a>

### E-ACC-PAY-007 · Payment Entry Reference schema

`data-model` · trigger `schema` · applies to Payment Entry Reference · confidence high

Payment Entry Reference is a child table. The schema grants no separate role permissions. The document tracks changes.

**Conditions**

- The Float field `payment_term_outstanding` is optional by default. It is read-only. Display this field when `payment_term`.
- The Float field `exchange_rate` is optional by default. It is read-only. Display this field when (`reference_doctype`='Purchase Invoice').
- The Currency field `exchange_gain_loss` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `exchange_gain_loss`.
- The Float field `payment_request_outstanding` is optional by default. It is read-only. Display this field when `payment_request` and `payment_request_outstanding`.

**Steps**

1. The Link field `reference_doctype` is required. Its schema option is `DocType`.
2. The Dynamic Link field `reference_name` is required. Its schema option is `reference_doctype`.
3. The Date field `due_date` is optional by default. It is read-only.
4. The Data field `bill_no` is optional by default. It is read-only. It is excluded from copying.
5. The Link field `payment_term` is optional by default. Its schema option is `Payment Term`.
6. The Float field `payment_term_outstanding` is optional by default. It is read-only. Display this field when `payment_term`.
7. The Currency field `payment_term_discount` is optional by default. It is read-only. It is excluded from copying.
8. The Data field `account_type` is optional by default.
9. The Data field `payment_type` is optional by default.
10. The Date field `reconcile_effect_on` is optional by default. It is read-only.
11. The Currency field `total_amount` is optional by default. It is read-only. Omit this field from print.
12. The Currency field `outstanding_amount` is optional by default. It is read-only.
13. The Currency field `allocated_amount` is optional by default.
14. The Float field `exchange_rate` is optional by default. It is read-only. Display this field when (`reference_doctype`='Purchase Invoice'). Omit this field from print.
15. The Currency field `exchange_gain_loss` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `exchange_gain_loss`.
16. The Link field `account` is optional by default. Its schema option is `Account`.
17. The Link field `payment_request` is optional by default. Its schema option is `Payment Request`.
18. The Float field `payment_request_outstanding` is optional by default. It is read-only. Display this field when `payment_request` and `payment_request_outstanding`.
19. The Link field `advance_voucher_type` is optional by default. Its schema option is `DocType`. It is read-only.
20. The Dynamic Link field `advance_voucher_no` is optional by default. Its schema option is `advance_voucher_type`. It is read-only.
21. Quick entry is enabled. `payment_request_outstanding` is a virtual field that is not stored. The help text of `payment_term_discount` says the discount is applied in the currency of the referenced document. Both reference fields are indexed.

**Evidence** [payment_entry_reference.py L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.py#L1-L41) `<module>`; [payment_entry_reference.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L1-L140) `<module>`; [payment_entry_reference.json L141–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L141-L200) `<module>`; [payment_entry_reference.json L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L194-L194) `<module>`; [payment_entry_reference.json L150–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L150-L150) `<module>`; [payment_entry_reference.json L177–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L177-L177) `<module>`; [payment_entry_reference.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L39-L39) `<module>`

---

<a id="e-acc-pay-008"></a>

### E-ACC-PAY-008 · Payment Gateway Account schema

`data-model` · trigger `schema` · applies to Payment Gateway Account · confidence high

Payment Gateway Account is a document without submission. The schema grants these operations by role. Accounts Manager can create, delete, email, export, print, read, report, share, write. The form remembers the company and omits it from print. The channel defaults to Email and also permits a blank value, Phone or Other, even though the generated type omits Other.

**Conditions**

- The Section Break field `payment_request_message` is optional by default. Display this field when `payment_channel` = 'Email' or (absent `payment_channel`).

**Steps**

1. The Link field `payment_gateway` is required. Its schema option is `Payment Gateway`.
2. The Select field `payment_channel` is optional by default and allows a blank or `Email / Phone / Other`. It defaults to `Email`.
3. The Link field `company` is required. Its schema option is `Company`. Omit this field from print. Remember the last selection.
4. The Check field `is_default` is optional by default. It defaults to `0`.
5. The Link field `payment_account` is required. Its schema option is `Account`.
6. The Read Only field `currency` is optional by default. It fetches from `payment_account.account_currency`.
7. The Section Break field `payment_request_message` is optional by default. Display this field when `payment_channel` = 'Email' or (absent `payment_channel`).
8. The Small Text field `message` is optional by default. It defaults to a prompt to follow the payment link.
9. The HTML field `message_examples` is optional by default.

**Evidence** [payment_gateway_account.py L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L1-L26) `<module>`; [payment_gateway_account.json L1–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.json#L1-L113) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-009"></a>

### E-ACC-PAY-009 · Payment Order schema

`data-model` · trigger `schema` · applies to Payment Order · confidence high

Payment Order is a submittable document. Its naming rule is `naming_series:`. The schema grants these operations by role. Accounts User can amend, cancel, create, delete, email, export, print, read, report, share, submit, write. Accounts Manager can amend, cancel, create, delete, email, export, print, read, report, share, submit, write. The document tracks changes.

**Conditions**

- The Link field `party` is optional by default. Its schema option is `Supplier`. Display this field when `payment_order_type`='Payment Request'.
- The Link field `company_bank` is optional by default. Its schema option is `Bank`. It fetches from `company_bank_account.bank`. Display this field when `company_bank_account`.
- The Data field `account` is optional by default. It fetches from `company_bank_account.account`. Display this field when `company_bank_account`.

**Steps**

1. The Select field `naming_series` is required and allows `PMO-`. It is excluded from copying. It defaults to `PMO-`.
2. The Link field `company` is required. Its schema option is `Company`.
3. The Select field `payment_order_type` is required and allows a blank or `Payment Request / Payment Entry`. It is read-only.
4. The Link field `party` is optional by default. Its schema option is `Supplier`. Display this field when `payment_order_type`='Payment Request'.
5. The Date field `posting_date` is optional by default. It defaults to `Today`.
6. The Link field `company_bank` is optional by default. Its schema option is `Bank`. It fetches from `company_bank_account.bank`. Display this field when `company_bank_account`.
7. The Link field `company_bank_account` is required. Its schema option is `Bank Account`.
8. The Data field `account` is optional by default. It fetches from `company_bank_account.account`. Display this field when `company_bank_account`.
9. The Table field `references` is required. Its schema option is `Payment Order Reference`.
10. The Link field `amended_from` is optional by default. Its schema option is `Payment Order`. It is read-only. It is excluded from copying. Omit this field from print.

**Evidence** [payment_order.py L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L1-L44) `<module>`; [payment_order.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.json#L1-L140) `<module>`; [payment_order.json L141–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.json#L141-L156) `<module>`

---

<a id="e-acc-pay-010"></a>

### E-ACC-PAY-010 · Payment Order Reference schema

`data-model` · trigger `schema` · applies to Payment Order Reference · confidence high

Payment Order Reference is a child table. The schema grants no separate role permissions. The document tracks changes.

**Steps**

1. The Link field `reference_doctype` is required. Its schema option is `DocType`. It is read-only.
2. The Dynamic Link field `reference_name` is required. Its schema option is `reference_doctype`. It is read-only.
3. The Currency field `amount` is required. It is read-only.
4. The Link field `supplier` is optional by default. Its schema option is `Supplier`. It is read-only.
5. The Link field `payment_request` is optional by default. Its schema option is `Payment Request`. It is read-only.
6. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`. It is read-only. It fetches from `payment_request.mode_of_payment`.
7. The Link field `bank_account` is required. Its schema option is `Bank Account`. It is read-only.
8. The Link field `account` is optional by default. Its schema option is `Account`. It is read-only.
9. The Data field `payment_reference` is optional by default. It is read-only. It is excluded from copying. Omit this field from print.
10. Quick entry is enabled.

**Evidence** [payment_order_reference.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order_reference/payment_order_reference.py#L1-L31) `<module>`; [payment_order_reference.json L1–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order_reference/payment_order_reference.json#L1-L122) `<module>`; [payment_order_reference.json L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order_reference/payment_order_reference.json#L117-L117) `<module>`

---

<a id="e-acc-pay-011"></a>

### E-ACC-PAY-011 · Payment Reconciliation schema

`data-model` · trigger `schema` · applies to Payment Reconciliation · confidence high

Payment Reconciliation is a singleton. The schema grants these operations by role. Accounts Manager can create, delete, read, share, write. Accounts User can create, delete, read, share, write. The document is virtual. The Company link ignores user permissions. The form describes the bank filter for journals, the advance filter for Payment Entries against that account, and first-in first-out allocation without selections. Each limit defaults to 50 and zero requests all rows.

**Conditions**

- The Dynamic Link field `party` is required. Its schema option is `party_type`. Display this field when `party_type`.
- The Link field `receivable_payable_account` is required. Its schema option is `Account`. Display this field when `company` and `party`.
- The Link field `default_advance_account` is optional by default. Its schema option is `Account`. Display this field when `party`. The field becomes required when `party_type`.
- The Section Break field `col_break1` is optional by default. Display this field when `receivable_payable_account`.
- The Section Break field `accounting_dimensions_section` is optional by default. Display this field when `receivable_payable_account`.
- The Section Break field `sec_break1` is optional by default. Display this field when (`payments`) count or (`invoices`) count.
- The Section Break field `sec_break2` is optional by default. Display this field when `allocation`.

**Steps**

1. The Link field `company` is required. Its schema option is `Company`. Ignore user permissions on this link.
2. The Link field `party_type` is required. Its schema option is `DocType`.
3. The Dynamic Link field `party` is required. Its schema option is `party_type`. Display this field when `party_type`.
4. The Link field `receivable_payable_account` is required. Its schema option is `Account`. Display this field when `company` and `party`.
5. The Link field `default_advance_account` is optional by default. Its schema option is `Account`. Display this field when `party`. The field becomes required when `party_type`.
6. The Section Break field `col_break1` is optional by default. Display this field when `receivable_payable_account`.
7. The Date field `from_invoice_date` is optional by default.
8. The Date field `from_payment_date` is optional by default.
9. The Currency field `minimum_invoice_amount` is optional by default.
10. The Currency field `minimum_payment_amount` is optional by default.
11. The Date field `to_invoice_date` is optional by default.
12. The Date field `to_payment_date` is optional by default.
13. The Currency field `maximum_invoice_amount` is optional by default.
14. The Currency field `maximum_payment_amount` is optional by default.
15. The Int field `invoice_limit` is optional by default. It defaults to `50`.
16. The Int field `payment_limit` is optional by default. It defaults to `50`.
17. The Link field `bank_cash_account` is optional by default. Its schema option is `Account`.
18. The Section Break field `accounting_dimensions_section` is optional by default. Display this field when `receivable_payable_account`.
19. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`.
20. The Link field `project` is optional by default. Its schema option is `Project`.
21. The Section Break field `sec_break1` is optional by default. Display this field when (`payments`) count or (`invoices`) count.
22. The Data field `invoice_name` is optional by default.
23. The Table field `invoices` is optional by default. Its schema option is `Payment Reconciliation Invoice`.
24. The Data field `payment_name` is optional by default.
25. The Table field `payments` is optional by default. Its schema option is `Payment Reconciliation Payment`.
26. The Section Break field `sec_break2` is optional by default. Display this field when `allocation`.
27. The Table field `allocation` is optional by default. Its schema option is `Payment Reconciliation Allocation`.
28. The toolbar is hidden, copying the form content is allowed, and the two filter sections are collapsible and start open while the invoice grid is empty.

**Evidence** [payment_reconciliation.py L1–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L1-L71) `<module>`; [payment_reconciliation.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L1-L140) `<module>`; [payment_reconciliation.json L141–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L141-L264) `<module>`; [payment_reconciliation.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L3-L3) `<module>`; [payment_reconciliation.json L233–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L233-L233) `<module>`; [payment_reconciliation.json L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L83-L83) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-012"></a>

### E-ACC-PAY-012 · Payment Reconciliation Allocation schema

`data-model` · trigger `schema` · applies to Payment Reconciliation Allocation · confidence high

Payment Reconciliation Allocation is a child table. The schema grants no separate role permissions. The document tracks changes. The document is virtual.

**Steps**

1. The Link field `reference_type` is required. Its schema option is `DocType`. It is read-only.
2. The Dynamic Link field `reference_name` is required. Its schema option is `reference_type`. It is read-only.
3. The Data field `reference_row` is optional by default. It is read-only. It is hidden.
4. The Link field `invoice_type` is required. Its schema option is `DocType`. It is read-only.
5. The Dynamic Link field `invoice_number` is required. Its schema option is `invoice_type`. It is read-only.
6. The Currency field `allocated_amount` is required. Its schema option is `currency`.
7. The Currency field `unreconciled_amount` is optional by default. Its schema option is `currency`. It is read-only. It is hidden.
8. The Currency field `amount` is optional by default. Its schema option is `currency`. It is read-only. It is hidden.
9. The Data field `is_advance` is optional by default. It is read-only. It is hidden.
10. The Currency field `difference_amount` is optional by default. Its schema option is `Currency`. It is read-only.
11. The Date field `gain_loss_posting_date` is optional by default.
12. The Date field `debit_or_credit_note_posting_date` is optional by default.
13. The Link field `difference_account` is optional by default. Its schema option is `Account`. It is read-only.
14. The Float field `exchange_rate` is optional by default. It is read-only.
15. The Link field `currency` is optional by default. Its schema option is `Currency`. It is hidden.
16. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`.

**Evidence** [payment_reconciliation_allocation.py L1–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_allocation/payment_reconciliation_allocation.py#L1-L38) `<module>`; [payment_reconciliation_allocation.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_allocation/payment_reconciliation_allocation.json#L1-L140) `<module>`; [payment_reconciliation_allocation.json L141–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_allocation/payment_reconciliation_allocation.json#L141-L193) `<module>`

---

<a id="e-acc-pay-013"></a>

### E-ACC-PAY-013 · Payment Reconciliation Invoice schema

`data-model` · trigger `schema` · applies to Payment Reconciliation Invoice · confidence high

Payment Reconciliation Invoice is a child table. The schema grants no separate role permissions. The document tracks changes. The document is virtual.

**Steps**

1. The Select field `invoice_type` is optional by default and allows `Sales Invoice / Purchase Invoice / Journal Entry`. It is read-only.
2. The Dynamic Link field `invoice_number` is optional by default. Its schema option is `invoice_type`. It is read-only.
3. The Date field `invoice_date` is optional by default. It is read-only.
4. The Currency field `amount` is optional by default. Its schema option is `currency`. It is read-only.
5. The Currency field `outstanding_amount` is optional by default. Its schema option is `currency`. It is read-only.
6. The Link field `currency` is optional by default. Its schema option is `Currency`. It is hidden.
7. The Float field `exchange_rate` is optional by default. It is hidden.
8. Quick entry is enabled.

**Evidence** [payment_reconciliation_invoice.py L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_invoice/payment_reconciliation_invoice.py#L1-L29) `<module>`; [payment_reconciliation_invoice.json L1–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_invoice/payment_reconciliation_invoice.json#L1-L90) `<module>`; [payment_reconciliation_invoice.json L85–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_invoice/payment_reconciliation_invoice.json#L85-L85) `<module>`

---

<a id="e-acc-pay-014"></a>

### E-ACC-PAY-014 · Payment Reconciliation Payment schema

`data-model` · trigger `schema` · applies to Payment Reconciliation Payment · confidence high

Payment Reconciliation Payment is a child table. The schema grants no separate role permissions. The document is virtual.

**Steps**

1. The Link field `reference_type` is optional by default. Its schema option is `DocType`. It is read-only.
2. The Dynamic Link field `reference_name` is optional by default. Its schema option is `reference_type`. It is read-only.
3. The Date field `posting_date` is optional by default. It is read-only.
4. The Data field `is_advance` is optional by default. It is read-only. It is hidden.
5. The Data field `reference_row` is optional by default. It is read-only. It is hidden.
6. The Currency field `amount` is optional by default. Its schema option is `currency`. It is read-only.
7. The Currency field `difference_amount` is optional by default. Its schema option is `currency`. It is read-only.
8. The Small Text field `remarks` is optional by default. It is read-only.
9. The Link field `currency` is optional by default. Its schema option is `Currency`. It is hidden.
10. The Float field `exchange_rate` is optional by default. It is hidden.
11. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`.
12. Quick entry is enabled.

**Evidence** [payment_reconciliation_payment.py L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_payment/payment_reconciliation_payment.py#L1-L33) `<module>`; [payment_reconciliation_payment.json L1–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_payment/payment_reconciliation_payment.json#L1-L123) `<module>`; [payment_reconciliation_payment.json L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_payment/payment_reconciliation_payment.json#L119-L119) `<module>`

---

<a id="e-acc-pay-015"></a>

### E-ACC-PAY-015 · Payment Reference schema

`data-model` · trigger `schema` · applies to Payment Reference · confidence high

Payment Reference is a child table. The schema grants no separate role permissions. The document permits renaming.

**Steps**

1. The Link field `payment_term` is optional by default. Its schema option is `Payment Term`.
2. The Link field `payment_schedule` is optional by default. Its schema option is `Payment Schedule`. It is read-only. It allows edits after submission.
3. The Small Text field `description` is optional by default.
4. The Date field `due_date` is optional by default.
5. The Currency field `amount` is optional by default. Its schema option is `currency`. It uses precision `2`.
6. The Link field `currency` is optional by default. Its schema option is `Currency`. It is read-only. It is hidden. Omit this field from print.

**Evidence** [payment_reference.py L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reference/payment_reference.py#L1-L27) `<module>`; [payment_reference.json L1–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reference/payment_reference.json#L1-L99) `<module>`

---

<a id="e-acc-pay-016"></a>

### E-ACC-PAY-016 · Payment Request document definition

`data-model` · trigger `schema` · applies to Payment Request · confidence high

Payment Request is a submittable document named from its naming series. Accounts Manager can submit, cancel and amend it while Accounts User can only create and maintain records. Its fields are described in [E-ACC-PAY-547](/kb/rules/e-acc-pay-5/#e-acc-pay-547) to [E-ACC-PAY-550](/kb/rules/e-acc-pay-5/#e-acc-pay-550).

**Steps**

1. Accounts User can create, delete, email, export, print, read, report, share and write.
2. Accounts Manager can amend, cancel, create, delete, email, export, print, read, report, share, submit and write.
3. The type is flagged `in_create`, so it is not created from the form interface, and it offers a preview popup.

**Evidence** [payment_request.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L3-L3) `<module>`; [payment_request.json L480–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L480-L480) `<module>`; [payment_request.json L482–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L482-L482) `<module>`; [payment_request.json L520–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L520-L520) `<module>`; [payment_request.json L490–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L490-L525) `<module>`; [payment_request.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L61-L128) `PaymentRequest`

---

<a id="e-acc-pay-017"></a>

### E-ACC-PAY-017 · Payment Schedule schema

`data-model` · trigger `schema` · applies to Payment Schedule · confidence high

Payment Schedule is a child table. The schema grants no separate role permissions. The document tracks changes. Quick entry is enabled. Fetch the term description only when empty and hide term and invoice portion in print. A discount requires its date and the discount type defaults to Percentage.

**Conditions**

- The Int field `credit_days` is optional by default. It must be nonnegative. It is read-only. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month').
- The Int field `credit_months` is optional by default. It must be nonnegative. It is read-only. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'.
- The Date field `discount_date` is optional by default. Display this field when `discount`. The field becomes required when `discount`.
- The Select field `discount_validity_based_on` is optional by default and allows a blank or `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It is read-only. Display this field when `discount`.
- The Int field `discount_validity` is optional by default. It is read-only. Display this field when `discount_validity_based_on`.
- The Currency field `paid_amount` is optional by default. Its schema option is `currency`. Display this field when `paid_amount`.
- The Currency field `discounted_amount` is optional by default. It is read-only. It defaults to `0`. Display this field when `discounted_amount`.
- The Currency field `base_paid_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `base_paid_amount`.

**Steps**

1. The Link field `payment_term` is optional by default. Its schema option is `Payment Term`. Omit this field from print.
2. The Small Text field `description` is optional by default. It fetches from `payment_term.description`. Fetch the value only when empty.
3. The Date field `due_date` is required.
4. The Percent field `invoice_portion` is optional by default. Omit this field from print.
5. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`.
6. The Select field `due_date_based_on` is optional by default and allows a blank or `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It is read-only.
7. The Int field `credit_days` is optional by default. It must be nonnegative. It is read-only. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month').
8. The Int field `credit_months` is optional by default. It must be nonnegative. It is read-only. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'.
9. The Date field `discount_date` is optional by default. Display this field when `discount`. The field becomes required when `discount`.
10. The Float field `discount` is optional by default. It fetches from `payment_term.discount`.
11. The Select field `discount_type` is optional by default and allows `Percentage / Amount`. It defaults to `Percentage`. It fetches from `payment_term.discount_type`.
12. The Select field `discount_validity_based_on` is optional by default and allows a blank or `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It is read-only. Display this field when `discount`.
13. The Int field `discount_validity` is optional by default. It is read-only. Display this field when `discount_validity_based_on`.
14. The Currency field `payment_amount` is required. Its schema option is `currency`.
15. The Currency field `outstanding` is optional by default. Its schema option is `currency`. It is read-only. It fetches from `payment_amount`.
16. The Currency field `paid_amount` is optional by default. Its schema option is `currency`. Display this field when `paid_amount`.
17. The Currency field `discounted_amount` is optional by default. It is read-only. It defaults to `0`. Display this field when `discounted_amount`.
18. The Currency field `base_payment_amount` is optional by default. Its schema option is `Company:company:default_currency`.
19. The Currency field `base_outstanding` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only.
20. The Currency field `base_paid_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `base_paid_amount`.

**Evidence** [payment_schedule.py L1–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_schedule/payment_schedule.py#L1-L52) `<module>`; [payment_schedule.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_schedule/payment_schedule.json#L1-L140) `<module>`; [payment_schedule.json L141–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_schedule/payment_schedule.json#L141-L235) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-018"></a>

### E-ACC-PAY-018 · Payment Term schema

`data-model` · trigger `schema` · applies to Payment Term · confidence high

Payment Term is a document without submission. Its naming rule is `field:payment_term_name`. The schema grants these operations by role. System Manager can create, delete, email, export, print, read, report, share, write. Accounts Manager can create, delete, email, export, print, read, report, share, write. Accounts User can create, delete, email, export, print, read, report, share, write. Maintenance Manager can select. Maintenance User can select. Purchase Manager can select. Purchase User can select. Sales Manager can select. Sales User can select. The document permits renaming. The document permits import. The document tracks changes.

**Conditions**

- The Int field `credit_days` is optional by default. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month').
- The Int field `credit_months` is optional by default. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'.
- The Select field `discount_validity_based_on` is optional by default and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It defaults to `Day(s) after invoice date`. Display this field when `discount`.
- The Int field `discount_validity` is optional by default. Display this field when `discount`. The field becomes required when `discount`.

**Steps**

1. The Data field `payment_term_name` is optional by default. It must be unique.
2. The Float field `invoice_portion` is optional by default.
3. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`.
4. The Select field `due_date_based_on` is optional by default and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`.
5. The Int field `credit_days` is optional by default. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month').
6. The Int field `credit_months` is optional by default. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'.
7. The Select field `discount_type` is optional by default and allows `Percentage / Amount`. It defaults to `Percentage`.
8. The Float field `discount` is optional by default.
9. The Select field `discount_validity_based_on` is optional by default and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It defaults to `Day(s) after invoice date`. Display this field when `discount`.
10. The Int field `discount_validity` is optional by default. Display this field when `discount`. The field becomes required when `discount`.
11. The Small Text field `description` is optional by default.
12. Quick entry is enabled.

**Evidence** [payment_term.py L1–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.py#L1-L38) `<module>`; [payment_term.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.json#L1-L140) `<module>`; [payment_term.json L141–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.json#L141-L194) `<module>`; [payment_term.json L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.json#L189-L189) `<module>`

---

<a id="e-acc-pay-019"></a>

### E-ACC-PAY-019 · Payment Terms Template schema

`data-model` · trigger `schema` · applies to Payment Terms Template · confidence high

Payment Terms Template is a document without submission. Its naming rule is `field:template_name`. The schema grants these operations by role. System Manager can create, delete, email, export, print, read, report, share, write. Accounts User can create, delete, email, export, print, read, report, share, write. Accounts Manager can create, delete, email, export, print, read, report, share, write. HR Manager can select. Maintenance Manager can read. Maintenance User can read. Purchase Manager can read. Purchase Master Manager can select. Purchase User can read. Sales Manager can read. Sales Master Manager can select. Sales User can read. The document permits renaming. The document permits import. The document tracks changes.

**Steps**

1. The Data field `template_name` is optional by default. It must be unique.
2. The Check field `allocate_payment_based_on_payment_terms` is optional by default. It defaults to `0`.
3. The Table field `terms` is required. Its schema option is `Payment Terms Template Detail`.
4. The help text of `allocate_payment_based_on_payment_terms` says that the paid amount is split and allocated to each term according to the amounts in the payment schedule.

**Evidence** [payment_terms_template.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L1-L28) `<module>`; [payment_terms_template.json L1–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.json#L1-L125) `<module>`; [payment_terms_template.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.json#L33-L33) `<module>`

---

<a id="e-acc-pay-020"></a>

### E-ACC-PAY-020 · Payment Terms Template Detail schema

`data-model` · trigger `schema` · applies to Payment Terms Template Detail · confidence high

Payment Terms Template Detail is a child table. The schema grants no separate role permissions. The document tracks changes.

**Conditions**

- The Int field `credit_days` is optional by default. It must be nonnegative. It defaults to `0`. It fetches from `payment_term.credit_days`. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month').
- The Int field `credit_months` is optional by default. It must be nonnegative. It defaults to `0`. It fetches from `payment_term.credit_months`. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'.
- The Select field `discount_validity_based_on` is optional by default and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It defaults to `Day(s) after invoice date`. It fetches from `payment_term.discount_validity_based_on`. Display this field when `discount`.
- The Int field `discount_validity` is optional by default. It fetches from `payment_term.discount_validity`. Display this field when `discount`. The field becomes required when `discount`.

**Steps**

1. The Link field `payment_term` is optional by default. Its schema option is `Payment Term`.
2. The Small Text field `description` is optional by default. It fetches from `payment_term.description`.
3. The Float field `invoice_portion` is required. It fetches from `payment_term.invoice_portion`. Fetch the value only when empty.
4. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`. It fetches from `payment_term.mode_of_payment`.
5. The Select field `due_date_based_on` is required and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It fetches from `payment_term.due_date_based_on`. Fetch the value only when empty.
6. The Int field `credit_days` is optional by default. It must be nonnegative. It defaults to `0`. It fetches from `payment_term.credit_days`. Display this field when `due_date_based_on` is one of ('Day(s) after invoice date', 'Day(s) after the end of the invoice month'). Fetch the value only when empty.
7. The Int field `credit_months` is optional by default. It must be nonnegative. It defaults to `0`. It fetches from `payment_term.credit_months`. Display this field when `due_date_based_on`='Month(s) after the end of the invoice month'. Fetch the value only when empty.
8. The Select field `discount_type` is optional by default and allows `Percentage / Amount`. It defaults to `Percentage`. It fetches from `payment_term.discount_type`. Fetch the value only when empty.
9. The Float field `discount` is optional by default. It fetches from `payment_term.discount`. Fetch the value only when empty.
10. The Select field `discount_validity_based_on` is optional by default and allows `Day(s) after invoice date / Day(s) after the end of the invoice month / Month(s) after the end of the invoice month`. It defaults to `Day(s) after invoice date`. It fetches from `payment_term.discount_validity_based_on`. Display this field when `discount`. Fetch the value only when empty.
11. The Int field `discount_validity` is optional by default. It fetches from `payment_term.discount_validity`. Display this field when `discount`. The field becomes required when `discount`. Fetch the value only when empty.
12. Quick entry is enabled.

**Evidence** [payment_terms_template_detail.py L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.py#L1-L41) `<module>`; [payment_terms_template_detail.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.json#L1-L140) `<module>`; [payment_terms_template_detail.json L141–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.json#L141-L167) `<module>`; [payment_terms_template_detail.json L162–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.json#L162-L162) `<module>`

---

<a id="e-acc-pay-021"></a>

### E-ACC-PAY-021 · Process Payment Reconciliation schema

`data-model` · trigger `schema` · applies to Process Payment Reconciliation · confidence high

Process Payment Reconciliation is a submittable document. Its naming rule is `format:ACC-PPR-{#####}`. The schema grants these operations by role. Accounts Manager can amend, cancel, create, delete, read, share, submit, write. Accounts User can amend, cancel, create, delete, read, share, submit, write.

**Conditions**

- The Link field `default_advance_account` is optional by default. Its schema option is `Account`. Display this field when `party`. The field becomes required when `party_type`.
- The Long Text field `error_log` is optional by default. Display this field when `error_log`.

**Steps**

1. The Link field `company` is required. Its schema option is `Company`.
2. The Link field `party_type` is required. Its schema option is `DocType`.
3. The Dynamic Link field `party` is required. Its schema option is `party_type`.
4. The Link field `receivable_payable_account` is required. Its schema option is `Account`.
5. The Link field `default_advance_account` is optional by default. Its schema option is `Account`. Display this field when `party`. The field becomes required when `party_type`.
6. The Date field `from_invoice_date` is optional by default.
7. The Date field `to_invoice_date` is optional by default.
8. The Date field `from_payment_date` is optional by default.
9. The Date field `to_payment_date` is optional by default.
10. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`.
11. The Link field `bank_cash_account` is optional by default. Its schema option is `Account`.
12. The Select field `status` is optional by default and allows a blank or `Queued / Running / Paused / Completed / Partially Reconciled / Failed / Cancelled`. It is read-only. It allows edits after submission.
13. The Long Text field `error_log` is optional by default. Display this field when `error_log`.
14. The Link field `amended_from` is optional by default. Its schema option is `Process Payment Reconciliation`. It is read-only. It is excluded from copying. Omit this field from print.
15. The record is titled by `company` and opens in list view by default. The help text of `default_advance_account` says only Payment Entries made against that advance account are supported.

**Evidence** [process_payment_reconciliation.py L1–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L1-L40) `<module>`; [process_payment_reconciliation.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L1-L140) `<module>`; [process_payment_reconciliation.json L141–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L141-L196) `<module>`; [process_payment_reconciliation.json L195–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L195-L195) `<module>`; [process_payment_reconciliation.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L5-L5) `<module>`; [process_payment_reconciliation.json L148–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L148-L148) `<module>`

---

<a id="e-acc-pay-022"></a>

### E-ACC-PAY-022 · Process Payment Reconciliation Log schema

`data-model` · trigger `schema` · applies to Process Payment Reconciliation Log · confidence high

Process Payment Reconciliation Log is a document without submission. Its naming rule is `format:PPR-LOG-{##}`. The schema grants these operations by role. Accounts Manager can delete, email, export, print, read, report. Accounts User can delete, email, export, print, read, report.

**Conditions**

- The Long Text field `error_log` is optional by default. It is read-only. Display this field when `error_log`.

**Steps**

1. The Link field `process_pr` is required. Its schema option is `Process Payment Reconciliation`. It is read-only.
2. The Select field `status` is optional by default and allows `Running / Paused / Reconciled / Partially Reconciled / Failed / Cancelled`. It is read-only.
3. The Check field `allocated` is optional by default. It is read-only. It defaults to `0`.
4. The Check field `reconciled` is optional by default. It is read-only. It defaults to `0`.
5. The Int field `total_allocations` is optional by default. It is read-only.
6. The Int field `reconciled_entries` is optional by default. It is read-only.
7. The Long Text field `error_log` is optional by default. It is read-only. Display this field when `error_log`.
8. The Table field `allocations` is optional by default. Its schema option is `Process Payment Reconciliation Log Allocations`. It is read-only.
9. Records are not created from the form interface, the list opens by default, and search covers `allocated`, `reconciled`, `total_allocations` and `reconciled_entries`.

**Evidence** [process_payment_reconciliation_log.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.py#L1-L31) `<module>`; [process_payment_reconciliation_log.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L1-L140) `<module>`; [process_payment_reconciliation_log.json L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L141-L143) `<module>`; [process_payment_reconciliation_log.json L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L110-L110) `<module>`; [process_payment_reconciliation_log.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L5-L5) `<module>`; [process_payment_reconciliation_log.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L139-L139) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-023"></a>

### E-ACC-PAY-023 · Process Payment Reconciliation Log Allocations schema

`data-model` · trigger `schema` · applies to Process Payment Reconciliation Log Allocations · confidence high

Process Payment Reconciliation Log Allocations is a child table. The schema grants no separate role permissions. The document tracks changes.

**Steps**

1. The Link field `reference_type` is required. Its schema option is `DocType`. It is read-only.
2. The Dynamic Link field `reference_name` is required. Its schema option is `reference_type`. It is read-only.
3. The Data field `reference_row` is optional by default. It is read-only. It is hidden.
4. The Link field `invoice_type` is required. Its schema option is `DocType`. It is read-only.
5. The Dynamic Link field `invoice_number` is required. Its schema option is `invoice_type`. It is read-only.
6. The Currency field `allocated_amount` is required. Its schema option is `currency`.
7. The Currency field `unreconciled_amount` is optional by default. Its schema option is `currency`. It is read-only. It is hidden.
8. The Currency field `amount` is optional by default. Its schema option is `currency`. It is read-only. It is hidden.
9. The Data field `is_advance` is optional by default. It is read-only. It is hidden.
10. The Currency field `difference_amount` is optional by default. Its schema option is `Currency`. It is read-only.
11. The Date field `gain_loss_posting_date` is optional by default.
12. The Link field `difference_account` is optional by default. Its schema option is `Account`. It is read-only.
13. The Float field `exchange_rate` is optional by default. It is read-only.
14. The Link field `currency` is optional by default. Its schema option is `Currency`. It is hidden.
15. The Check field `reconciled` is optional by default. It defaults to `0`.

**Evidence** [process_payment_reconciliation_log_allocations.py L1–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log_allocations/process_payment_reconciliation_log_allocations.py#L1-L37) `<module>`; [process_payment_reconciliation_log_allocations.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log_allocations/process_payment_reconciliation_log_allocations.json#L1-L140) `<module>`; [process_payment_reconciliation_log_allocations.json L141–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log_allocations/process_payment_reconciliation_log_allocations.json#L141-L176) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-024"></a>

### E-ACC-PAY-024 · Unreconcile Payment schema

`data-model` · trigger `schema` · applies to Unreconcile Payment · confidence high

Unreconcile Payment is a submittable document. The schema grants these operations by role. Accounts Manager can create, delete, read, select, share, submit, write. Accounts User can create, delete, read, select, share, submit, write. The document tracks changes.

**Steps**

1. The Link field `company` is optional by default. Its schema option is `Company`.
2. The Link field `voucher_type` is optional by default. Its schema option is `DocType`.
3. The Dynamic Link field `voucher_no` is optional by default. Its schema option is `voucher_type`.
4. The Button field `get_allocations` is optional by default.
5. The Table field `allocations` is optional by default. Its schema option is `Unreconcile Payment Entries`.
6. The Link field `amended_from` is optional by default. Its schema option is `Unreconcile Payment`. It is read-only. It is excluded from copying. Omit this field from print.

**Evidence** [unreconcile_payment.py L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L1-L44) `<module>`; [unreconcile_payment.json L1–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.json#L1-L93) `<module>`

---

<a id="e-acc-pay-025"></a>

### E-ACC-PAY-025 · Unreconcile Payment Entries schema

`data-model` · trigger `schema` · applies to Unreconcile Payment Entries · confidence high

Unreconcile Payment Entries is a child table. The schema grants no separate role permissions. The document permits renaming.

**Steps**

1. The Data field `account` is optional by default. It is read-only.
2. The Data field `party_type` is optional by default. It is read-only.
3. The Data field `party` is optional by default. It is read-only.
4. The Link field `reference_doctype` is optional by default. Its schema option is `DocType`.
5. The Dynamic Link field `reference_name` is optional by default. Its schema option is `reference_doctype`.
6. The Currency field `allocated_amount` is optional by default. Its schema option is `account_currency`. It is read-only.
7. The Link field `account_currency` is optional by default. Its schema option is `Currency`. It is read-only.
8. The Check field `unlinked` is optional by default. It is read-only. It defaults to `0`.

**Evidence** [unreconcile_payment_entries.py L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment_entries/unreconcile_payment_entries.py#L1-L30) `<module>`; [unreconcile_payment_entries.json L1–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment_entries/unreconcile_payment_entries.json#L1-L87) `<module>`

---

<a id="e-acc-pay-026"></a>

### E-ACC-PAY-026 · Advance refresh

`state` · trigger `on_update` · applies to Advance Payment Ledger Entry · confidence medium

Whenever an advance payment ledger row is updated through its save or submit cycle, the voucher it points to has its advance balance refreshed only if `against_voucher_type` is a registered advance type, the row flag `update_outstanding` equals the text Yes and the global flag `is_reverse_depr_entry` is not set. The refresh passes no account or party, so it covers the whole voucher. The ledger writer copies its `update_outstanding` argument, which defaults to Yes, onto each row it submits, so a caller that passes No suppresses this refresh. Otherwise nothing is changed. Registered advance types combine the receivable and payable hook lists; ERPNext supplies Sales Order and Purchase Order, and installed applications may add more.

**Conditions**

- `against_voucher_type` is in the combined advance type lists.
- The row flag `update_outstanding` is Yes.
- The global flag `is_reverse_depr_entry` is not set.

**Evidence** [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_payment`

---

<a id="e-acc-pay-027"></a>

### E-ACC-PAY-027 · Advance indexes

`integration` · trigger `on_doctype_update` · applies to Advance Payment Ledger Entry · confidence high

Schema updates index both voucher identities separately. Each index pairs type with number.

**Conditions**

- Each index pairs type with number.

**Evidence** [advance_payment_ledger_entry.py L41–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L41-L50) `on_doctype_update`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-028"></a>

### E-ACC-PAY-028 · Unique companies

`validation` · trigger `validate` · applies to Mode of Payment · confidence high

Validate accounts first, then company uniqueness, then use in point of sale profiles. Reject a repeated company anywhere in the account rows and identify the duplication.

**Conditions**

- Reject a repeated company anywhere in the account rows and identify the duplication.

**Refused when**

- Reject a repeated company anywhere in the account rows and identify the duplication.

**Evidence** [mode_of_payment.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L29-L32) `ModeofPayment.validate`; [mode_of_payment.py L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L34-L41) `ModeofPayment.validate_repeating_companies`

**Tests cited** `TestModeofPayment.test_repeating_company_throws`

---

<a id="e-acc-pay-029"></a>

### E-ACC-PAY-029 · Account owner

`validation` · trigger `called-by:ModeofPayment.validate` · applies to Mode of Payment · confidence high

On saving a Mode of Payment, each account row's `default_account` is looked up (cached) for its company, group flag, type and disabled flag. If no account is found, which includes a row whose `default_account` is empty, or the account belongs to a company other than the row's company, the save is refused and the message names the account, the company and the mode. The rows are checked in table order and the first failing check stops the save.

**Conditions**

- Runs for every account row on every save.

**Refused when**

- The default account is empty or unknown, or belongs to another company than the row.

**Evidence** [mode_of_payment.py L43–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L43-L56) `ModeofPayment.validate_accounts`

**Tests cited** `TestModeofPayment.test_account_of_wrong_company_throws`

---

<a id="e-acc-pay-030"></a>

### E-ACC-PAY-030 · Allowed ledgers

`validation` · trigger `called-by:ModeofPayment.validate` · applies to Mode of Payment · confidence high

Each default account for a mode of payment must be a leaf ledger of type Bank, Cash or Receivable. The validator rejects group accounts and all other types and identifies the row requiring a different account.

**Conditions**

- Each default account for a mode of payment must be a leaf ledger of type Bank, Cash or Receivable.
- The validator rejects group accounts and all other types and identifies the row requiring a different account.

**Refused when**

- Reject a group or any type outside Bank, Cash and Receivable and tell the user which row needs an eligible ledger.

**Evidence** [mode_of_payment.py L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L58-L63) `ModeofPayment.validate_accounts`

**Tests cited** `TestModeofPayment.test_invalid_default_accounts_are_rejected`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-031"></a>

### E-ACC-PAY-031 · Active account

`validation` · trigger `called-by:ModeofPayment.validate` · applies to Mode of Payment · confidence high

If the default account on a payment mode row is disabled, validation stops and identifies the row and account. An enabled account passes this check.

**Conditions**

- If the default account on a payment mode row is disabled, validation stops and identifies the row and account.

**Refused when**

- If the default account is disabled, stop and identify the row and inactive account.

**Evidence** [mode_of_payment.py L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L64-L69) `ModeofPayment.validate_accounts`

**Tests cited** `TestModeofPayment.test_invalid_default_accounts_are_rejected`

---

<a id="e-acc-pay-032"></a>

### E-ACC-PAY-032 · Disabling a mode

`validation` · trigger `called-by:ModeofPayment.validate` · applies to Mode of Payment · confidence high

On saving a Mode of Payment that is not `enabled`, the system collects the parent of every POS Payment Method row under any POS Profile that names this mode, without filtering on the state of the profile. If at least one exists, the save is refused and the message lists those profiles, which must remove the mode first. An enabled mode skips this check.

**Conditions**

- `enabled` is off.

**Refused when**

- If any exist, block saving and list the profiles that must remove the mode.

**Evidence** [mode_of_payment.py L71–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L71-L83) `ModeofPayment.validate_pos_mode_of_payment`

**Tests cited** `TestModeofPayment.test_disabling_mode_referenced_by_pos_profile_is_blocked`, `TestModeofPayment.test_disabling_unreferenced_mode_succeeds`

---

<a id="e-acc-pay-033"></a>

### E-ACC-PAY-033 · Transaction mode

`validation` · trigger `validate` · applies to Payment Entry, Payment Request, Sales Invoice, POS Invoice · confidence high

A non-empty mode of payment whose cached `enabled` flag is false or missing is refused with a message naming the mode; an empty value passes. Payment Entry and Payment Request run this check in their validation. A Sales Invoice or POS Invoice that is flagged `is_pos` runs it for every row of `payments`, except when the invoice carries the `is_consolidated` flag, because consolidation reposts payments that were already accepted.

**Conditions**

- A mode of payment is supplied.
- For invoices, `is_pos` is set and `is_consolidated` is not.

**Refused when**

- Reject a supplied mode whose cached enabled flag is false or absent and identify it as unavailable.

**Evidence** [mode_of_payment.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L86-L88) `validate_enabled_mode_of_payment`; [payment_request.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L133-L133) `PaymentRequest.validate`; [payment_entry.py L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L179-L179) `PaymentEntry.validate`; [sales_invoice.py L1427–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1427-L1431) `SalesInvoice.validate_pos`; [sales_invoice.py L385–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L385-L386) `SalesInvoice.validate`

**Tests cited** `TestModeofPayment.test_disabled_mode_cannot_be_used_on_transactions`

---

<a id="e-acc-pay-034"></a>

### E-ACC-PAY-034 · Live request balance

`defaulting` · trigger `called-by:PaymentEntryReference.payment_request_outstanding` · applies to Payment Entry Reference · confidence high

If there is a linked payment request, return its stored outstanding amount each time the property is read. Otherwise return no value.

**Conditions**

- The row has a `payment_request`.

**Evidence** [payment_entry_reference.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.py#L42-L46) `PaymentEntryReference.payment_request_outstanding`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-035"></a>

### E-ACC-PAY-035 · Gateway identity

`naming` · trigger `autoname` · applies to Payment Gateway Account · confidence high

The gateway account name combines the payment gateway, currency and company abbreviation in that order. A hyphen with a space on each side separates adjacent values. The currency is filled from `payment_account.account_currency` before the name is built. The name is set only when the record is created, so a later change of account or currency does not rename it.

**Conditions**

- A hyphen with a space on each side separates adjacent values.

**Evidence** [payment_gateway_account.py L27–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L27-L29) `PaymentGatewayAccount.autoname`; [payment_gateway_account.json L41–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.json#L41-L47) `<module>`; [document.py L732–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L732-L734) `Document.insert`

---

<a id="e-acc-pay-036"></a>

### E-ACC-PAY-036 · Company gateway default

`defaulting` · trigger `validate` · applies to Payment Gateway Account · confidence high

On every save of a Payment Gateway Account the currency is refreshed from the cached payment account. When the record is marked default (`is_default`), the default flag is cleared on every other gateway account of the same company. Then, if no other record of that company is marked default, this record is marked default even when the user had cleared the flag. There is one default per company, not per gateway or currency.

**Porting notes**

- Concurrent saves can both observe no other default.

**Evidence** [payment_gateway_account.py L31–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L31-L35) `PaymentGatewayAccount.validate`; [payment_gateway_account.py L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L37-L44) `PaymentGatewayAccount.update_default_payment_gateway`; [payment_gateway_account.py L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L46-L50) `PaymentGatewayAccount.set_as_default_if_not_set`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-037"></a>

### E-ACC-PAY-037 · Complete term coverage

`validation` · trigger `validate` · applies to Payment Terms Template · confidence high

Before checking individual terms, sum numeric invoice portions treating missing values as zero. Reject the template if the sum rounded to two places differs from 100 and explain that the portions must cover the full invoice. The numeric conversions and configured rounding method follow [E-ACC-PAY-477](/kb/rules/e-acc-pay-4/#e-acc-pay-477) and [E-ACC-PAY-478](/kb/rules/e-acc-pay-4/#e-acc-pay-478).

**Conditions**

- Before checking individual terms, sum numeric invoice portions treating missing values as zero.
- Reject the template if the sum rounded to two places differs from 100 and explain that the portions must cover the full invoice.

**Refused when**

- Reject the template if the sum rounded to two places differs from 100 and explain that the portions must cover the full invoice.

**Edge cases**

- A template with no term rows has a total of zero and is therefore rejected.
- The portions of all rows are added before rounding; only the total is rounded, so individual portions are not rounded.

**Formula**

Rounded sum of invoice portions = 100.

**Evidence** [payment_terms_template.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L29-L31) `PaymentTermsTemplate.validate`; [payment_terms_template.py L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L33-L39) `PaymentTermsTemplate.validate_invoice_portion`

**Tests cited** `TestPaymentTermsTemplate.test_create_template`

---

<a id="e-acc-pay-038"></a>

### E-ACC-PAY-038 · Term links

`validation` · trigger `called-by:PaymentTermsTemplate.validate` · applies to Payment Terms Template · confidence high

When `allocate_payment_based_on_payment_terms` is enabled, refuse any row without a payment term and identify its position. Otherwise this check allows blank links.

**Conditions**

- When `allocate_payment_based_on_payment_terms` is enabled, refuse any row without a payment term and identify its position.
- Otherwise this check allows blank links.

**Settings**

- The template allocation switch requires term links.

**Refused when**

- When `allocate_payment_based_on_payment_terms` is enabled, refuse any row without a payment term and identify its position.

**Evidence** [payment_terms_template.py L41–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L41-L46) `PaymentTermsTemplate.validate_terms`

---

<a id="e-acc-pay-039"></a>

### E-ACC-PAY-039 · Duplicate term timing

`validation` · trigger `called-by:PaymentTermsTemplate.validate` · applies to Payment Terms Template · confidence high

Compare each term, credit days, credit months and due date basis together against earlier rows. Reject a repeated tuple as a possible duplicate and identify the later row.

**Conditions**

- Reject a repeated tuple as a possible duplicate and identify the later row.

**Refused when**

- Reject a repeated tuple as a possible duplicate and identify the later row.

**Edge cases**

- The invoice portion is not part of the compared values, so two rows that differ only in portion are rejected.
- Two rows without a payment term that share the timing values are also rejected as duplicates.

**Evidence** [payment_terms_template.py L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L47-L55) `PaymentTermsTemplate.validate_terms`

**Tests cited** `TestPaymentTermsTemplate.test_duplicate_terms`, `TestPaymentTermsTemplate.test_duplicate_terms`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-040"></a>

### E-ACC-PAY-040 · Advance labels

`defaulting` · trigger `client` · applies to Advance Payment Ledger Entry · confidence high

On form refresh the advance ledger displays the amount in the row currency and the base amount in the company currency.

**Evidence** [advance_payment_ledger_entry.js L4–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.js#L4-L9) `<module>`

---

<a id="e-acc-pay-041"></a>

### E-ACC-PAY-041 · Mode account picker

`defaulting` · trigger `client` · applies to Mode of Payment · confidence high

Restrict each default account to enabled non-group Bank, Cash or Receivable accounts of the row company.

**Evidence** [mode_of_payment.js L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.js#L4-L18) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-042"></a>

### E-ACC-PAY-042 · List party filter

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

When the party type filter exists, restrict it on load to keys of the boot party account type map.

**Conditions**

- When the party type filter exists, restrict it on load to keys of the boot party account type map.

**Evidence** [payment_entry_list.js L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry_list.js#L1-L13) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-043"></a>

### E-ACC-PAY-043 · Gateway form

`defaulting` · trigger `client` · applies to Payment Gateway Account · confidence high

Payment Gateway Account form: the payment account picker is limited to accounts of the chosen company. On every refresh the form checks whether the payments app is installed and shows a message with install links when the boot version list lacks it, and on saved records `payment_gateway` is made read-only.

**Evidence** [payment_gateway_account.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.js#L4-L21) `<module>`; [utils.js L498–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L498-L510) `<module>`

---

<a id="e-acc-pay-044"></a>

### E-ACC-PAY-044 · Discount guidance

`defaulting` · trigger `client` · applies to Payment Term · confidence high

On load and changes to the discount or its type, describe a nonzero discount as a fixed sum for Amount and as a percentage of invoice value otherwise. Zero does not clear an earlier description here.

**Conditions**

- On load and changes to the discount or its type, describe a nonzero discount as a fixed sum for Amount and as a percentage of invoice value otherwise.

**Evidence** [payment_term.js L3–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.js#L3-L24) `<module>`

---

<a id="e-acc-pay-045"></a>

### E-ACC-PAY-045 · Grid requirement

`validation` · trigger `client` · applies to Payment Terms Template · confidence high

On refresh or a change of allocation mode, require the term link in the grid exactly when term allocation is selected.

**Conditions**

- On refresh or a change of allocation mode, require the term link in the grid exactly when term allocation is selected.

**Evidence** [payment_terms_template.js L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.js#L4-L18) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-046"></a>

### E-ACC-PAY-046 · Lock order sources

`validation` · trigger `validate` · applies to Payment Order · confidence high

Check company bank, references and competing orders in that sequence. Use `payment_request` for request orders and `reference_name` otherwise. Without type or distinct nonempty keys skip source lookup. Otherwise fetch company and statuses for all keys, locking for update only at submitted status, and check every row including blank ones. Use request status or entry `payment_order_status` for the order marker.

**Conditions**

- A payment order type and at least one nonempty source name are needed for the source lookup.

**Steps**

1. Check the company bank account.
2. Check the source documents.
3. Check that no other submitted order holds a source.

**Evidence** [payment_order.py L45–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L45-L48) `PaymentOrder.validate`; [payment_order.py L51–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L51-L52) `PaymentOrder.reference_field`; [payment_order.py L54–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L54-L55) `PaymentOrder.get_reference_names`; [payment_order.py L57–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L57-L75) `PaymentOrder.validate_references`

**Tests cited** `TestPaymentOrder.test_payment_order_submit_rereads_payment_request_status`, `TestPaymentOrder.test_payment_order_submit_rereads_payment_entry_order_status`

---

<a id="e-acc-pay-047"></a>

### E-ACC-PAY-047 · Submitted source

`validation` · trigger `called-by:PaymentOrder.validate_references` · applies to Payment Order · confidence high

When the order has a source type and source names, every row must resolve to a submitted source. A missing or unsubmitted source stops validation and the error identifies the row that needs a submitted document.

**Conditions**

- The order has a source type and at least one nonempty source name. Once that condition holds, the order checks every reference row.
- When the order has a source type and source names, every row must resolve to a submitted source.

**Refused when**

- Reject any missing or unsubmitted source and tell the user which row requires a submitted document.

**Evidence** [payment_order.py L77–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L77-L84) `PaymentOrder.validate_reference`; [payment_order.py L57–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L57-L75) `PaymentOrder.validate_references`

**Tests cited** `TestPaymentOrder.test_payment_order_references_must_be_submitted_and_not_in_another_order`

---

<a id="e-acc-pay-048"></a>

### E-ACC-PAY-048 · Source company

`validation` · trigger `called-by:PaymentOrder.validate_references` · applies to Payment Order · confidence high

If a source names a different company, refuse it and show both companies and the row. An absent source company passes.

**Conditions**

- The order has a source type and at least one nonempty source name. Once that condition holds, the order checks every reference row.
- If a source names a different company, refuse it and show both companies and the row.

**Refused when**

- If a source names a different company, refuse it and show both companies and the row.

**Evidence** [payment_order.py L86–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L86-L91) `PaymentOrder.validate_reference`; [payment_order.py L57–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L57-L75) `PaymentOrder.validate_references`

**Tests cited** `TestPaymentOrder.test_payment_order_accepts_payment_request_without_company`

---

<a id="e-acc-pay-049"></a>

### E-ACC-PAY-049 · Paid source

`validation` · trigger `called-by:PaymentOrder.validate_references` · applies to Payment Order · confidence high

The order validator checks the status of each source. A source already marked Paid prevents the order from proceeding and the error identifies the settled document.

**Conditions**

- The order has a source type and at least one nonempty source name. Once that condition holds, the order checks every reference row.

**Refused when**

- If the source status is Paid, refuse the row and identify the already settled document.

**Evidence** [payment_order.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L93-L98) `PaymentOrder.validate_reference`; [payment_order.py L57–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L57-L75) `PaymentOrder.validate_references`

**Tests cited** `TestPaymentOrder.test_payment_order_submit_rereads_payment_request_status`

---

<a id="e-acc-pay-050"></a>

### E-ACC-PAY-050 · Source reservation

`validation` · trigger `called-by:PaymentOrder.validate_references` · applies to Payment Order · confidence high

Only at submitted document status, reject a source marked Payment Ordered and report its existing reservation.

**Conditions**

- The order has a source type and at least one nonempty source name. Once that condition holds, the order checks every reference row.
- Only at submitted document status, reject a source marked Payment Ordered and report its existing reservation.

**Refused when**

- Only at submitted document status, reject a source marked Payment Ordered and report its existing reservation.

**Evidence** [payment_order.py L100–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L100-L105) `PaymentOrder.validate_reference`; [payment_order.py L57–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L57-L75) `PaymentOrder.validate_references`

**Tests cited** `TestPaymentOrder.test_payment_order_submit_rereads_payment_entry_order_status`

---

<a id="e-acc-pay-051"></a>

### E-ACC-PAY-051 · Competing orders

`validation` · trigger `called-by:PaymentOrder.validate` · applies to Payment Order · confidence high

Skip if type or names are absent. Search submitted orders of the same type excluding the current name or blank, joining references by parent. On the first matching source refuse and name the competing order.

**Conditions**

- Skip if type or names are absent.

**Steps**

1. Skip if type or names are absent.
2. Search submitted orders of the same type excluding the current name or blank, joining references by parent.
3. On the first matching source refuse and name the competing order.

**Refused when**

- On the first matching source refuse and name the competing order.

**Evidence** [payment_order.py L107–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L107-L132) `PaymentOrder.validate_references_not_in_other_orders`

**Tests cited** `TestPaymentOrder.test_payment_order_references_must_be_submitted_and_not_in_another_order`, `TestPaymentOrder.test_payment_entry_order_ignores_payment_request_order_with_same_reference_name`

---

<a id="e-acc-pay-052"></a>

### E-ACC-PAY-052 · Bank availability

`validation` · trigger `called-by:PaymentOrder.validate` · applies to Payment Order · confidence high

Skip a blank company bank link here. If the cached bank account is absent or disabled, refuse and identify the unavailable bank account.

**Conditions**

- Skip a blank company bank link here.
- If the cached bank account is absent or disabled, refuse and identify the unavailable bank account.

**Refused when**

- If the cached bank account is absent or disabled, refuse and identify the unavailable bank account.

**Evidence** [payment_order.py L134–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L134-L145) `PaymentOrder.validate_company_bank_account`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-053"></a>

### E-ACC-PAY-053 · Company bank assignment

`validation` · trigger `called-by:PaymentOrder.validate` · applies to Payment Order · confidence high

For an enabled bank account supplied on the order, the validator requires a company account owned by the order company. It refuses other accounts and identifies the required company. On success it copies the bank and ledger to the order. The copied fields are `company_bank` and `account`.

**Conditions**

- The order supplies a company bank account and the lookup has returned an enabled record.
- For an enabled bank account supplied on the order, the validator requires a company account owned by the order company.

**Refused when**

- Reject a noncompany account or one owned elsewhere and identify the required company.

**Evidence** [payment_order.py L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L147-L155) `PaymentOrder.validate_company_bank_account`; [payment_order.py L134–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L134-L144) `PaymentOrder.validate_company_bank_account`; [payment_order.py L154–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L154-L155) `PaymentOrder.validate_company_bank_account`

---

<a id="e-acc-pay-054"></a>

### E-ACC-PAY-054 · Reserve on submit

`state` · trigger `on_submit` · applies to Payment Order · confidence high

Submitting a Payment Order of type Payment Request sets the status of all distinct referenced requests to Payment Ordered in one update, and does nothing when there are none. For any other order type, each row source (`reference_name`) gets `payment_order_status` Payment Ordered.

**Evidence** [payment_order.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L157-L158) `PaymentOrder.on_submit`; [payment_order.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L163-L173) `PaymentOrder.update_payment_status`; [payment_order.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L193-L197) `set_payment_requests_as_ordered`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

---

<a id="e-acc-pay-055"></a>

### E-ACC-PAY-055 · Release on cancellation

`state` · trigger `on_cancel` · applies to Payment Order · confidence high

Cancelling a Payment Order of type Payment Request reloads each referenced request with its requested amount in party account currency ([E-ACC-PAY-218](/kb/rules/e-acc-pay-2/#e-acc-pay-218)) and writes a new status in bulk. If the requested total is above 0 and the outstanding amount is at least that total, both rounded at the request `outstanding_amount` precision, the status is Initiated for an Outward request and Requested otherwise. If not, it is Paid when outstanding is 0 or less, else Partially Paid. For other order types each row source gets `payment_order_status` Initiated, without checking other documents.

**Formula**

reopened when total_requested &gt; 0 and round(outstanding) &gt;= round(total_requested)

**Evidence** [payment_order.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L160-L161) `PaymentOrder.on_cancel`; [payment_order.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L163-L173) `PaymentOrder.update_payment_status`; [payment_order.py L175–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L175-L190) `PaymentOrder.reset_payment_request_status`; [payment_request.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1311-L1315) `get_payment_request_status`; [payment_request.py L1305–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1305-L1306) `get_payment_requests_with_total_requested`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-056"></a>

### E-ACC-PAY-056 · Authorize order children

`permission` · trigger `called-by:get_mop_query,get_supplier_query` · applies to Payment Order · confidence high

The payment order lookup helper takes the parent order name from the search filters. It returns nothing when the name is missing or no Payment Order with that name exists, and the calling lookup then answers with an empty list. Otherwise it checks the current user against that order, asking for select permission when the user holds select but not read on Payment Order and for read permission in every other case, and returns the order name when the check passes.

**Conditions**

- The permission check runs only when the supplied parent exists.

**Refused when**

- When the user lacks the applicable select or read permission on this order, the lookup is refused as an access denial.

**Evidence** [payment_order.py L200–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L200-L212) `_readable_payment_order`; [__init__.py L611–620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L611-L620) `only_has_select_perm`

---

<a id="e-acc-pay-057"></a>

### E-ACC-PAY-057 · Search order modes

`integration` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.get_mop_query, client` · applies to Payment Order · confidence high

The mode-of-payment search for an order dialog first passes the framework search-input wrapper, which validates the search field name, converts the start offset and page length to integers and answers with an empty list when the named `doctype` does not exist. It also answers with an empty list without an authorized parent order. Otherwise it returns the `mode_of_payment` values of that order's reference rows whose mode contains the typed text, paged by the offset and length, with no sorting and no deduplication. The listing does not exclude rows already paid by a journal and does not depend on the chosen supplier.

**Conditions**

- The caller supplies the parent order in the filters and is authorized as in [E-ACC-PAY-056](/kb/rules/e-acc-pay-1/#e-acc-pay-056).
- The typed text is placed between percent signs without escaping, so percent and underscore typed by the user act as wildcards.

**Refused when**

- A search field name that fails the framework sanitizer is refused as an invalid search field.

**Edge cases**

- The same mode appears once per matching row, so duplicates can occur.

**Evidence** [payment_order.py L217–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L217-L229) `get_mop_query`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`

---

<a id="e-acc-pay-058"></a>

### E-ACC-PAY-058 · Search unpaid suppliers

`integration` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.get_supplier_query, client` · applies to Payment Order · confidence high

The supplier search for an order dialog first passes the framework search-input wrapper, which validates the search field name, converts the start offset and page length to integers and answers with an empty list when the named `doctype` does not exist. It also answers with an empty list without an authorized parent order. Otherwise it returns the `supplier` of the order's reference rows that contain the typed text and have no `payment_reference` yet, paged by the offset and length, with no sorting and no deduplication. A supplier with several unpaid rows is therefore listed once per row.

**Conditions**

- The caller supplies the parent order in the filters and is authorized as in [E-ACC-PAY-056](/kb/rules/e-acc-pay-1/#e-acc-pay-056).
- Only rows with an unset `payment_reference` are offered.

**Refused when**

- A search field name that fails the framework sanitizer is refused as an invalid search field.

**Edge cases**

- Percent and underscore typed by the user act as wildcards.

**Evidence** [payment_order.py L234–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L234-L250) `get_supplier_query`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`

---

<a id="e-acc-pay-059"></a>

### E-ACC-PAY-059 · Start supplier journal

`permission` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.make_payment_records, client` · applies to Payment Order · confidence high

Creating supplier journals from a payment order is an externally callable action that accepts only POST requests. It loads the order by `name` and runs the document permission check with its default permission type, which is read. It then builds the journal for the given `supplier` and optional `mode_of_payment` and returns no value. The action itself tests neither the order's document status nor its order type.

**Conditions**

- The user must have read permission on the named Payment Order.
- Saving the new journal is subject to Journal Entry permissions, see [E-ACC-PAY-062](/kb/rules/e-acc-pay-1/#e-acc-pay-062).

**Refused when**

- A user without read permission on the order is refused with a permission error.

**Evidence** [payment_order.py L254–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L254-L257) `make_payment_records`; [payment_order.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L253-L254) `<module>`; [document.py L650–653](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L650-L653) `Document.check_permission`

---

<a id="e-acc-pay-060"></a>

### E-ACC-PAY-060 · Claim unpaid rows

`validation` · trigger `called-by:make_journal_entry` · applies to Payment Order · confidence high

Before building a supplier journal the service selects the order rows whose `supplier` equals the requested supplier, that have no `payment_reference`, and, when a mode of payment was given, whose `mode_of_payment` equals it. It then reads those rows again from the database with a row lock and drops any that have acquired a `payment_reference` in the meantime, so two concurrent requests cannot claim the same row. A row for which the locked read returns nothing is kept. When no row remains, the action is refused.

**Conditions**

- The locked re-read happens only when the first selection is not empty.

**Steps**

1. Select matching supplier rows with no payment reference and matching mode if supplied.
2. Lock their database records and drop rows now carrying a payment reference.
3. Missing keys survive the second check.
4. If none remain, stop and report that journals already exist for that supplier.

**Refused when**

- When no matching unpaid row remains, the user is told that journal entries already exist for that supplier. The same message appears when the supplier or mode simply matches no row on the order.

**Porting notes**

- The row lock is held until the surrounding database transaction ends, which is what protects the later write of `payment_reference`.

**Evidence** [payment_order.py L294–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L294-L316) `get_unpaid_rows`

**Tests cited** `TestPaymentOrder.test_journal_entry_skips_rows_claimed_after_payment_order_was_loaded`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-061"></a>

### E-ACC-PAY-061 · New supplier journal

`defaulting` · trigger `called-by:make_payment_records` · applies to Payment Order · confidence high

Use the unpaid rows and create a journal linked to the order in its company dated today. Use Cash Entry only for a supplied mode of type Cash, otherwise Bank Entry. The mode lookup includes all names and types without an enabled filter. The action itself imposes no order status or order type check.

**Conditions**

- Use Cash Entry only for a supplied mode of type Cash, otherwise Bank Entry.

**Evidence** [payment_order.py L260–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L260-L272) `make_journal_entry`; [payment_order.py L253–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L253-L257) `<module>`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-062"></a>

### E-ACC-PAY-062 · Journal draft and claim

`integration` · trigger `called-by:make_payment_records` · applies to Payment Order · confidence high

The supplier journal gets one debit line per selected unpaid order row, for the row's `amount` in account currency, carrying the row's reference type and name. It gets a single credit line on the order's `account` for the unrounded sum of those amounts in account currency. The service saves it as a draft with mandatory-field checks bypassed and without bypassing permissions, writes the journal name into `payment_reference` of the selected order rows with a direct database update, and tells the user the document type and name. The service does not submit the journal.

**Conditions**

- At least one unpaid row remains after [E-ACC-PAY-060](/kb/rules/e-acc-pay-1/#e-acc-pay-060).

**Steps**

1. Append one supplier debit per unpaid row, see [E-ACC-PAY-494](/kb/rules/e-acc-pay-5/#e-acc-pay-494) and [E-ACC-PAY-495](/kb/rules/e-acc-pay-5/#e-acc-pay-495) for the account and party.
2. Append one credit on the order account for the sum of the row amounts.
3. Save the draft with `ignore_mandatory` set.
4. Store the journal name on the selected order rows.
5. Show the created journal.

**Refused when**

- A user without create permission on Journal Entry cannot save the draft and the whole action fails.

**Edge cases**

- The row amounts are the request outstanding in party account currency (see [E-ACC-PAY-222](/kb/rules/e-acc-pay-2/#e-acc-pay-222)) and the same figures are summed into the credit as account currency of the order account, with no currency conversion here.
- The draft Bank Entry carries no reference number or date from this service, and journal submission refuses a Bank Entry without both, so the user has to add them first.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier account, one line per order row | Order account (the company bank account ledger) | Row amount in account currency; the credit is their sum | No ledger entry exists until the draft is submitted; reversal then follows journal cancellation |

**Evidence** [payment_order.py L273–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L273-L291) `make_journal_entry`; [payment_order.py L319–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L319-L323) `set_payment_reference`; [payment_order.py L260–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L260-L272) `make_journal_entry`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [payment_request.py L1366–1384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1366-L1384) `make_payment_order`; [payment_order.py L134–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L134-L155) `PaymentOrder.validate_company_bank_account`; [document.py L730–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L730) `Document.insert`; [journal_entry.py L683–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L689) `JournalEntry.validate_cheque_info`; [journal_entry.py L217–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L218) `JournalEntry.on_submit`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`, `TestPaymentOrder.test_partial_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-063"></a>

### E-ACC-PAY-063 · Order journal synchronization

`state` · trigger `called-by:JournalEntry.update_payment_order_requests` · applies to Payment Order · confidence high

When a journal with a `payment_order` is submitted or cancelled, the order rows that point at that journal and carry a payment request are turned into request allocations ([E-ACC-PAY-064](/kb/rules/e-acc-pay-1/#e-acc-pay-064)) and applied to the requests, subtracting on submit and adding back on cancel ([E-ACC-PAY-217](/kb/rules/e-acc-pay-2/#e-acc-pay-217)). On cancel the service then overwrites the status of every request that received a positive allocation with Payment Ordered, replacing the status just derived, and clears `payment_reference` on all rows of this order that point at this journal so they can be paid again. A journal without a payment order does nothing.

**Conditions**

- The journal has a `payment_order`.
- The status override and the reference clearing happen only on cancellation.

**Steps**

1. Build the allocations from the journal debits.
2. Update request outstanding and status with the cancellation flag.
3. On cancellation set the affected requests to Payment Ordered.
4. On cancellation clear the journal name from the order rows.

**Edge cases**

- When no request received an allocation, no request status is written on cancellation, but matching rows are still cleared.
- A submission that would drive a request outstanding below zero is refused by [E-ACC-PAY-217](/kb/rules/e-acc-pay-2/#e-acc-pay-217).

**Evidence** [payment_order.py L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L336-L345) `update_payment_requests_from_journal_entry`; [payment_order.py L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L333) `clear_payment_reference`; [payment_order.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L193-L197) `set_payment_requests_as_ordered`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-064"></a>

### E-ACC-PAY-064 · Apply partial journal debits

`calculation` · trigger `called-by:update_payment_requests_from_journal_entry` · applies to Payment Order · confidence high

To find what a journal paid on each payment request, the service first adds up `debit_in_account_currency` of every journal line that has both a reference type and a reference name, grouped by that pair. It then walks the order's reference rows that point at this journal and carry a payment request, in row order. Each row takes the smaller of its `amount` and the debit still unused for its reference pair, that value is removed from the pool, and an allocation against the row's request is produced only when the value is above zero. Missing amounts count as zero.

**Conditions**

- Take the lesser of row amount and remaining debit for its key, subtract it from that pool and emit only positive allocations against the request.

**Steps**

1. Sum account currency debits by complete reference type and name.
2. Walk this order’s rows linked to this journal and a request in index order.
3. Take the lesser of row amount and remaining debit for its key, subtract it from that pool and emit only positive allocations against the request.

**Edge cases**

- Debit beyond the sum of the matching order rows is applied to no request.
- If the user lowers a debit in the draft journal before submitting, earlier rows are filled first and later rows receive less or nothing.
- No rounding is applied in this step.
- A negative minimum changes the pool even though no allocation is produced.

**Formula**

Allocation = minimum of row amount and unused matching debit.

**Evidence** [payment_order.py L348–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L348-L374) `get_payment_request_allocations`

**Tests cited** `TestPaymentOrder.test_partial_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-065"></a>

### E-ACC-PAY-065 · Order bank changes

`defaulting` · trigger `client` · applies to Payment Order · confidence high

Offer enabled company accounts of this company only and disable manual reference additions. Changing company clears company bank account, bank and ledger.

**Conditions**

- Offer enabled company accounts of this company only and disable manual reference additions.

**Evidence** [payment_order.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L4-L24) `<module>`

---

<a id="e-acc-pay-066"></a>

### E-ACC-PAY-066 · Order imports

`defaulting` · trigger `client` · applies to Payment Order · confidence high

Drafts offer both imports. A first row lacking a source name clears the whole grid before importing. Preselect Supplier and the form supplier or blank, filtering submitted Initiated records by company and bank. For entries use the order status, exclude Receive, match company bank account and source ledger and use posting date. With rows and a type the removal attempt always reduces to the request label and targets a differently named group.

**Conditions**

- A first row lacking a source name clears the whole grid before importing.
- With rows and a type the removal attempt always reduces to the request label and targets a differently named group.

**Steps**

1. Drafts offer both imports.
2. A first row lacking a source name clears the whole grid before importing.
3. Preselect Supplier and the form supplier or blank, filtering submitted Initiated records by company and bank.
4. For entries use the order status, exclude Receive, match company bank account and source ledger and use posting date.
5. With rows and a type the removal attempt always reduces to the request label and targets a differently named group.

**Edge cases**

- The import filters read `supplier` and `bank` from the order, but Payment Order declares `party` (labelled Supplier) and `company_bank` instead, so the party preset is always blank and the bank filter carries no value from this form.

**Evidence** [payment_order.js L25–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L25-L45) `<module>`; [payment_order.js L54–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L54-L115) `<module>`; [payment_order.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.json#L1-L140) `<module>`

---

<a id="e-acc-pay-067"></a>

### E-ACC-PAY-067 · Supplier dialog

`integration` · trigger `client` · applies to Payment Order · confidence high

Only submitted request orders offer journal creation. Query supplier and mode by order, require supplier alone and call the payment records action with both selections and order name. Hide the dialog and refresh on callback.

**Conditions**

- Only submitted request orders offer journal creation.
- Query supplier and mode by order, require supplier alone and call the payment records action with both selections and order name.

**Steps**

1. Only submitted request orders offer journal creation.
2. Query supplier and mode by order, require supplier alone and call the payment records action with both selections and order name.
3. Hide the dialog and refresh on callback.

**Evidence** [payment_order.js L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L47-L52) `<module>`; [payment_order.js L117–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L117-L168) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-068"></a>

### E-ACC-PAY-068 · Discard

`state` · trigger `on_discard` · applies to Process Payment Reconciliation · confidence high

Discarding a reconciliation process writes Cancelled directly to its status.

**Evidence** [process_payment_reconciliation.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L41-L42) `ProcessPaymentReconciliation.on_discard`

---

<a id="e-acc-pay-069"></a>

### E-ACC-PAY-069 · Process party ledger

`validation` · trigger `validate` · applies to Process Payment Reconciliation · confidence high

Check the party ledger before the cash ledger. Reject a supplied receivable or payable whose stored company differs and identify the required company and account.

**Conditions**

- Check the party ledger before the cash ledger.
- Reject a supplied receivable or payable whose stored company differs and identify the required company and account.

**Refused when**

- Reject a supplied receivable or payable whose stored company differs and identify the required company and account.

**Edge cases**

- An account name that does not exist has no stored company and is refused the same way.
- A blank receivable or payable field skips the check.

**Evidence** [process_payment_reconciliation.py L44–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L44-L46) `ProcessPaymentReconciliation.validate`; [process_payment_reconciliation.py L48–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L48-L55) `ProcessPaymentReconciliation.validate_receivable_payable_account`

**Tests cited** `TestProcessPaymentReconciliation.test_receivable_account_must_belong_to_company`, `TestProcessPaymentReconciliation.test_receivable_account_must_belong_to_company`

---

<a id="e-acc-pay-070"></a>

### E-ACC-PAY-070 · Process liquidity ledger

`validation` · trigger `called-by:ProcessPaymentReconciliation.validate` · applies to Process Payment Reconciliation · confidence high

Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Conditions**

- Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Refused when**

- Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Edge cases**

- A blank bank or cash field skips the check, and an account name that does not exist is refused.

**Evidence** [process_payment_reconciliation.py L57–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L57-L64) `ProcessPaymentReconciliation.validate_bank_cash_account`

**Tests cited** `TestProcessPaymentReconciliation.test_bank_cash_account_must_belong_to_company`, `TestProcessPaymentReconciliation.test_bank_cash_account_must_belong_to_company`

---

<a id="e-acc-pay-071"></a>

### E-ACC-PAY-071 · Save reset

`state` · trigger `before_save` · applies to Process Payment Reconciliation · confidence high

Before saving, clear both process status and error text to empty strings.

**Conditions**

- Before saving, clear both process status and error text to empty strings.

**Evidence** [process_payment_reconciliation.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L66-L68) `ProcessPaymentReconciliation.before_save`

---

<a id="e-acc-pay-072"></a>

### E-ACC-PAY-072 · Queue process

`state` · trigger `on_submit` · applies to Process Payment Reconciliation · confidence high

Submission stores Queued and resets the error log to a null value.

**Evidence** [process_payment_reconciliation.py L70–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L70-L72) `ProcessPaymentReconciliation.on_submit`

**Tests cited** `TestProcessPaymentReconciliation.test_submit_sets_status_to_queued`, `TestProcessPaymentReconciliation.test_submit_sets_status_to_queued`

---

<a id="e-acc-pay-073"></a>

### E-ACC-PAY-073 · Cancel processing

`state` · trigger `on_cancel` · applies to Process Payment Reconciliation · confidence high

Set the process to Cancelled and set a found log for that process to Cancelled too. No worker is stopped explicitly here.

**Edge cases**

- Cancellation changes only the two status values. It does not reverse reconciliations that were already made.
- When no log exists only the process record changes.

**Evidence** [process_payment_reconciliation.py L74–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L74-L78) `ProcessPaymentReconciliation.on_cancel`

---

<a id="e-acc-pay-074"></a>

### E-ACC-PAY-074 · Progress lookup

`report` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.get_reconciled_count` · applies to Process Payment Reconciliation · confidence high

With a name, check process read access and return reconciled entries as processed and total allocations as total from one linked log. Return an empty mapping without a name or log. Deny progress to callers without read permission.

**Conditions**

- With a name, check process read access and return reconciled entries as processed and total allocations as total from one linked log.
- Return an empty mapping without a name or log.
- Deny progress to callers without read permission.

**Steps**

1. With a name, check process read access and return reconciled entries as processed and total allocations as total from one linked log.
2. Return an empty mapping without a name or log.
3. Deny progress to callers without read permission.

**Refused when**

- Deny progress to callers without read permission.

**Evidence** [process_payment_reconciliation.py L82–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L82-L98) `get_reconciled_count`

---

<a id="e-acc-pay-075"></a>

### E-ACC-PAY-075 · Worker filters

`defaulting` · trigger `called-by:fetch_and_allocate,reconcile` · applies to Process Payment Reconciliation · confidence high

For a background run, the system builds an in-memory matching session of the `Payment Reconciliation` document and copies eleven values from the process record into it: `company`, `party_type`, `party`, `receivable_payable_account`, `default_advance_account`, `bank_cash_account`, `cost_center`, `from_invoice_date`, `to_invoice_date`, `from_payment_date` and `to_payment_date`. It then sets both `invoice_limit` and `payment_limit` to 1000. The session is rebuilt from blank values each time, so the minimum and maximum amount filters and the payment and invoice name filters stay empty, and nothing is saved.

**Conditions**

- A matching step of the background reconciliation asks for the session of an existing process record.

**Edge cases**

- A blank value on the process record is copied as blank.
- No project or other accounting dimension is copied from the process record.

**Evidence** [process_payment_reconciliation.py L101–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L101-L124) `get_pr_instance`; [payment_reconciliation.py L83–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L83-L110) `PaymentReconciliation.load_from_db`; [payment_reconciliation.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L111-L112) `PaymentReconciliation.save`

**Tests cited** `TestProcessPaymentReconciliation.test_get_pr_instance_copies_filters_and_caps_limits`, `TestProcessPaymentReconciliation.test_get_pr_instance_copies_bank_cash_and_cost_center`, `TestProcessPaymentReconciliation.test_get_pr_instance_copies_filters_and_caps_limits`, `TestProcessPaymentReconciliation.test_get_pr_instance_copies_bank_cash_and_cost_center`

---

<a id="e-acc-pay-076"></a>

### E-ACC-PAY-076 · Job identity

`automation` · trigger `called-by:trigger_job_for_doc,reconcile_based_on_filters,fetch_and_allocate,reconcile,process_period_closing_voucher` · applies to Process Payment Reconciliation · confidence high

A background job counts as active when its exact name occurs among the job names that the queue system reports for the current site. Both waiting jobs and running jobs of every queue are inspected, and jobs of other sites are ignored. The period-closing voucher process uses the same test.

**Conditions**

- The caller supplies the job name to look for.

**Porting notes**

- The test followed by an enqueue is not atomic, so two concurrent callers can both find no job and queue it twice.

**Evidence** [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`; [background_jobs.py L594–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L594-L619) `get_jobs`; [process_period_closing_voucher.py L360–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L360-L368) `<module>`

**Tests cited** `TestProcessPaymentReconciliation.test_job_status_without_system_manager`, `TestProcessPaymentReconciliation.test_job_status_without_system_manager`

---

<a id="e-acc-pay-077"></a>

### E-ACC-PAY-077 · Pause work

`state` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.pause_job_for_doc` · applies to Process Payment Reconciliation · confidence high

Given a name and write permission, set the process and any located log to Paused without checking earlier status. Without a name do nothing. Refuse users lacking write permission.

**Conditions**

- Given a name and write permission, set the process and any located log to Paused without checking earlier status.
- Without a name do nothing.

**Steps**

1. Given a name and write permission, set the process and any located log to Paused without checking earlier status.
2. Without a name do nothing.
3. Refuse users lacking write permission.

**Refused when**

- Refuse users lacking write permission.

**Edge cases**

- The action does not look at the document status, so a draft or cancelled process can also be marked Paused.
- A job that is already executing is not stopped by this action itself; only the stored statuses change.

**Porting notes**

- The status values are written directly to the database without running document validation or events.

**Evidence** [process_payment_reconciliation.py L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L132-L138) `pause_job_for_doc`

---

<a id="e-acc-pay-078"></a>

### E-ACC-PAY-078 · Start authorization

`permission` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.trigger_job_for_doc; called-by:trigger_reconciliation_for_queued_docs` · applies to Process Payment Reconciliation · confidence high

The POST action ignores a missing name and checks write permission before the automation switch. Refuse callers without write access to this process. If `auto_reconcile_payments` is off, refuse and direct the user to Accounts Settings.

**Conditions**

- The POST action ignores a missing name and checks write permission before the automation switch.
- Refuse callers without write access to this process.
- If `auto_reconcile_payments` is off, refuse and direct the user to Accounts Settings.

**Steps**

1. The POST action ignores a missing name and checks write permission before the automation switch.
2. Refuse callers without write access to this process.
3. If `auto_reconcile_payments` is off, refuse and direct the user to Accounts Settings.

**Settings**

- Accounts Settings `auto_reconcile_payments` gates manual runs too.

**Refused when**

- Refuse callers without write access to this process.
- If `auto_reconcile_payments` is off, refuse and direct the user to Accounts Settings.

**Edge cases**

- The scheduled starter of queued processes calls this same function, so the same checks apply to it.

**Evidence** [process_payment_reconciliation.py L142–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L159) `trigger_job_for_doc`; [process_payment_reconciliation.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L141-L142) `<module>`; [process_payment_reconciliation.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L235-L237) `trigger_reconciliation_for_queued_docs`

---

<a id="e-acc-pay-079"></a>

### E-ACC-PAY-079 · Dispatch or resume

`automation` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

When the scheduler is active, the start action looks at the stored status of the named process. A Queued process is set to Running. A Paused process is set to Running, and its reconciliation log, if one exists, is also set to Running. In both cases a job running `reconcile_based_on_filters` is queued on the long queue under the name `start_processing_` followed by the process name, unless a job with that name is already active. A fresh start queues the job after the database transaction commits, while a resume queues it at once. Any other status leaves everything unchanged without a message, and an inactive scheduler only shows a warning.

**Conditions**

- The caller supplies a process name, has write permission on it and Accounts Settings `auto_reconcile_payments` is on ([E-ACC-PAY-078](/kb/rules/e-acc-pay-1/#e-acc-pay-078)).
- The scheduler counts as inactive when the site is in maintenance mode, the scheduler is paused in the site configuration or the scheduler is disabled.

**Steps**

1. With an active scheduler, change Queued to Running or change Paused and its existing log to Running.
2. Other states do nothing.
3. Unless the process start job already exists, queue asynchronous filter processing on the long queue after commit for a fresh start and immediately for a resume.
4. An inactive scheduler displays a warning and starts nothing.
5. The named process requires write permission or access is denied.

**Settings**

- Accounts Settings `auto_reconcile_payments` must be on.

**Refused when**

- A caller without write permission on the process is refused.
- When automatic reconciliation is switched off the action is refused and the user is directed to Accounts Settings.

**Edge cases**

- The status is changed before the job check, so a process can show Running even when no new job is queued.

**Porting notes**

- A resume enqueues before commit, so a worker may start before the Running status is visible.

**Evidence** [process_payment_reconciliation.py L142–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L191) `trigger_job_for_doc`; [scheduler.py L153–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L153-L167) `is_scheduler_inactive`

---

<a id="e-acc-pay-080"></a>

### E-ACC-PAY-080 · Cron registration

`automation` · trigger `scheduler:configured minutes` · applies to Process Payment Reconciliation · confidence high

Register the queued-process dispatcher as a cron job. The interval is the value passed in (default 15); a false value falls back to Accounts Settings `auto_reconciliation_job_trigger` and then to 15. A row lock on the Scheduler Event metadata serializes concurrent registrations. One Scheduler Event per target and method is found or inserted. The Scheduled Job Type for the method is updated or created with that event, a `cron_format` stepping the minute field from zero by the interval, frequency Cron, logging on and not stopped, ignoring permissions.

**Settings**

- Accounts Settings `auto_reconciliation_job_trigger` sets the minute step when no true value is passed.

**Edge cases**

- Saving Accounts Settings with automation disabled neither stops nor removes an existing job; the dispatcher's own setting check is what then skips work.
- An interval that does not divide an hour evenly gives an uneven gap at the hour boundary, because cron steps restart every hour.
- A migration patch re-registers the job with the stored interval when `auto_reconcile_payments` is on.

**Evidence** [utils.py L2857–2902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2902) `sync_auto_reconcile_config`; [restore_auto_reconciliation_job.py L6–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/restore_auto_reconciliation_job.py#L6-L10) `execute`; [accounts_settings.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L193-L194) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [process_payment_reconciliation.py L194–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L198) `trigger_reconciliation_for_queued_docs`

---

<a id="e-acc-pay-081"></a>

### E-ACC-PAY-081 · Queue sampling

`automation` · trigger `scheduler:configured minutes` · applies to Process Payment Reconciliation · confidence high

The dispatcher does nothing but warn when `auto_reconcile_payments` is off or the scheduler is inactive. Otherwise it walks submitted Queued processes from newest to oldest and keeps the first for each combination of company, party type, party, receivable or payable account and default advance account, with blank values treated as empty text. It stops once the list length equals `reconciliation_queue_size` (5 if false) and then triggers each selected process.

**Conditions**

- `auto_reconcile_payments` is enabled.
- The scheduler is active.

**Steps**

1. List submitted Queued processes by creation, newest first.
2. Load each one and build its five-field key, keeping the first per key up to the queue size.
3. Trigger each kept name; a triggered Queued process is marked Running and a `start_processing_` job is queued after commit unless one of that name exists.

**Settings**

- Accounts Settings `auto_reconcile_payments` gates dispatch.
- Accounts Settings `reconciliation_queue_size` caps the processes started per run.

**Edge cases**

- Bank or cash account, cost center and date filters are not part of the key, so processes differing only in them count as duplicates in one run.
- Running or Paused processes are not considered when building keys, so a Queued process can start while another with the same key is still running.
- The cap counts per run only, not the number of processes already running.

**Evidence** [process_payment_reconciliation.py L194–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L240) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L160–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L160-L172) `trigger_job_for_doc`

---

<a id="e-acc-pay-082"></a>

### E-ACC-PAY-082 · Prepare allocation

`automation` · trigger `called-by:trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

Starting or resuming a supplied process looks up its log by `process_pr` only. When none exists it creates one with status Running, ignoring permissions, and queues fetch-and-allocate under the job name `process_{doc}_fetch_and_allocate`. When a log exists but is not allocated it queues the same function under `process__{doc}_fetch_and_allocate`, with two underscores. Each job is queued after commit on the long queue with timeout 3600, unless a queued or running job already has that exact name.

**Conditions**

- A process name is supplied; otherwise nothing happens.

**Edge cases**

- Because the two job names differ, resuming before the first fetch job has finished does not detect it and can queue a second fetch job.

**Evidence** [process_payment_reconciliation.py L243–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L243-L286) `reconcile_based_on_filters`; [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`; [background_jobs.py L594–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L594-L619) `get_jobs`

---

<a id="e-acc-pay-083"></a>

### E-ACC-PAY-083 · Resume allocation

`automation` · trigger `called-by:trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

For a log that is allocated but not reconciled, resuming names the reconcile job from the process and the first and last row indices of the next pending group, or `process_{doc}_reconcile` when no row is pending, and queues it after commit on the long queue with timeout 3600 unless that name is already queued or running. For a log already flagged reconciled it sets the process status to Completed and leaves the log status unchanged.

**Evidence** [process_payment_reconciliation.py L287–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L287-L306) `reconcile_based_on_filters`

---

<a id="e-acc-pay-084"></a>

### E-ACC-PAY-084 · Group work

`automation` · trigger `called-by:fetch_and_allocate,reconcile,reconcile_based_on_filters` · applies to Process Payment Reconciliation · confidence high

For a log select the lowest index unreconciled row and return all unreconciled rows sharing its reference type and name in index order. Return an empty list without a log or match.

**Conditions**

- Return an empty list without a log or match.

**Evidence** [process_payment_reconciliation.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L309-L334) `get_next_allocation`

---

<a id="e-acc-pay-085"></a>

### E-ACC-PAY-085 · Persist allocation plan

`automation` · trigger `called-by:reconcile_based_on_filters` · applies to Process Payment Reconciliation · confidence high

Fetch-and-allocate runs only for a supplied process whose log exists and is not yet allocated. It copies the process filters into a reconciliation tool with invoice and payment limits of 1000, loads unreconciled entries and, only when both lists are non-empty, allocates them first in, first out. Each result row is appended to the log with its name cleared and reconciled false. In every case the log is then marked allocated, its total is the row count, its processed count is zero, and it is saved ignoring permissions.

**Steps**

1. Load payments, sorted by posting date after the limit is applied, and outstanding invoices, sorted by posting date.
2. For each payment consume invoices in that order, allocating the smaller of the remaining payment and the invoice outstanding.
3. Drop zero allocations, append the rest to the log and save it.

**Settings**

- The limit of 1000 invoices and 1000 payments is fixed for background processing.

**Edge cases**

- An exception while fetching or allocating is not caught here: the log stays unallocated and the process stays Running with no error recorded on it.
- The payment limit truncates the concatenation of payment entries, journal entries and credit or debit notes before sorting, so payment entries are favoured over older documents of the other kinds.
- An empty plan is still saved as allocated with a total of zero.

**Evidence** [process_payment_reconciliation.py L337–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L337-L371) `fetch_and_allocate`; [process_payment_reconciliation.py L121–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L121-L124) `get_pr_instance`; [payment_reconciliation.py L163–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L163-L170) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L420–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L420-L424) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L503–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L503-L544) `PaymentReconciliation.allocate_entries`

**Tests cited** `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`

---

<a id="e-acc-pay-086"></a>

### E-ACC-PAY-086 · Start first batch

`automation` · trigger `called-by:reconcile_based_on_filters` · applies to Process Payment Reconciliation · confidence high

After saving the plan, fetch-and-allocate names the reconcile job from the first and last row indices of the next pending group, or `process_{doc}_reconcile` when there is none, and queues it after commit on the long queue with timeout 3600 unless that name is already queued or running. This also happens for an empty plan, so the reconcile step can close the process.

**Edge cases**

- The process status is not read here, so a process paused or cancelled during allocation still gets its first reconcile job queued.

**Evidence** [process_payment_reconciliation.py L368–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L368-L391) `fetch_and_allocate`

---

<a id="e-acc-pay-087"></a>

### E-ACC-PAY-087 · Recheck worker balances

`automation` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

A reconcile job with a log whose processed count differs from its total loads the next pending group into a reconciliation tool built from the process filters. It reloads unreconciled payments and only the invoices named in the group, without the invoice limit, validates the stored rows against them and posts the reconciliation, telling the posting step to skip reference detail updates when the account currencies of any pair differ. When the group's source is a Payment Entry it then reloads it, allows the submitted document to change, fills missing details for the group's invoices only and saves it.

**Conditions**

- The processed count and total on the log differ.

**Steps**

1. Append the pending log rows as allocation rows.
2. Reload payments and the named invoices.
3. Validate allocations, then reconcile.
4. For a Payment Entry source, refresh the new references and save.

**Refused when**

- A row whose allocated amount exceeds the remaining payment amount stored on it stops the batch.
- A row whose allocation exceeds the freshly loaded invoice outstanding by more than 0.009 stops the batch; an invoice no longer outstanding counts as zero.
- A batch with no row carrying an invoice and an allocated amount stops.

**Edge cases**

- The worker does not call the manual reconcile action, so no running-job check applies, and it reads no process status or docstatus before posting.
- The remaining payment amount is the one stored at planning time; a changed payment is only caught by the posting step's own recheck.

**Evidence** [process_payment_reconciliation.py L394–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L394-L438) `reconcile`; [payment_reconciliation.py L394–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L394-L406) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L757–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L757-L792) `PaymentReconciliation.validate_allocation`

**Tests cited** `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`, `TestProcessPaymentReconciliation.test_worker_reconciles_queued_invoice_outside_selection_limit`

---

<a id="e-acc-pay-088"></a>

### E-ACC-PAY-088 · Checkpoint

`state` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

Flag the batch children by name as reconciled and replace the log count with the number of reconciled rows for this log.

**Conditions**

- Flag the batch children by name as reconciled and replace the log count with the number of reconciled rows for this log.

**Evidence** [process_payment_reconciliation.py L440–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L440-L452) `reconcile`

**Tests cited** `TestProcessPaymentReconciliation.test_worker_reconciles_queued_invoice_outside_selection_limit`

---

<a id="e-acc-pay-089"></a>

### E-ACC-PAY-089 · Batch rollback

`state` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

Any exception in a batch rolls back the transaction, undoing that batch's postings and row flags while earlier batches stay committed. A traceback with context, when available, is written to the error log of both the log and the process. Both are then marked Partially Reconciled if the count read before the batch was non-zero and below the total, otherwise Failed.

**Edge cases**

- The status is written without looking at the current one, so it can overwrite Paused or Cancelled.

**Evidence** [process_payment_reconciliation.py L454–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L454-L485) `reconcile`

**Tests cited** `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`

---

<a id="e-acc-pay-090"></a>

### E-ACC-PAY-090 · Worker continuation

`automation` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

A reconcile job whose processed count equals the total, including zero, marks the log Reconciled with its flag set and the process Completed. A job that runs a batch does not complete the process itself: its final step compares the counts read before the batch and, unless the process status is Paused, computes the next job name and queues it if absent. After a successful batch the name differs and the chain continues. After a failed batch the rolled-back rows give the same name as the running job, so the duplicate check finds it and nothing is queued.

**Conditions**

- Only Paused stops continuation.

**Edge cases**

- A process cancelled while the chain is running is not stopped: the next batch still runs, and the closing job overwrites the Cancelled status with Completed and the log status with Reconciled.
- The equal-counts branch inside the batch path's final step cannot be reached, because the counts it tests are not updated during the batch.
- A process left Failed or Partially Reconciled gets no automatic retry.

**Evidence** [process_payment_reconciliation.py L394–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L394-L407) `reconcile`; [process_payment_reconciliation.py L486–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L486-L514) `reconcile`; [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`; [background_jobs.py L594–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L594-L619) `get_jobs`; [process_payment_reconciliation.py L74–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L74-L78) `ProcessPaymentReconciliation.on_cancel`

---

<a id="e-acc-pay-091"></a>

### E-ACC-PAY-091 · Currency skip flag

`calculation` · trigger `called-by:reconcile` · applies to Process Payment Reconciliation · confidence high

For each side of each allocation read the first unordered receivable or payable ledger account currency by voucher type and number, using null for no result. Return true on any mismatch, otherwise false including two missing values. The join does not filter on cancellation, submission, party or company and has no ordering.

**Conditions**

- Return true on any mismatch, otherwise false including two missing values.

**Formula**

Skip flag = any unequal currency pair.

**Evidence** [process_payment_reconciliation.py L517–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L517-L545) `check_multi_currency`; [process_payment_reconciliation.py L521–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L521-L535) `check_multi_currency.get_account_currency`

---

<a id="e-acc-pay-092"></a>

### E-ACC-PAY-092 · Find active work

`integration` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.is_any_doc_running` · applies to Process Payment Reconciliation · confidence high

The lookup accepts filters as a mapping or JSON text. With filters it returns one submitted process in Running or Paused state matching company, party type, party and receivable or payable account. Without filters it returns any submitted Running process. It returns nothing when none matches.

**Edge cases**

- The method is whitelisted and performs no permission check.
- A filter key left out is matched as an empty value rather than ignored.
- The advance account, cost center and date filters are not compared.
- [E-ACC-PAY-135](/kb/rules/e-acc-pay-2/#e-acc-pay-135) describes its use to block manual reconciliation.

**Evidence** [process_payment_reconciliation.py L548–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L548-L571) `is_any_doc_running`

---

<a id="e-acc-pay-093"></a>

### E-ACC-PAY-093 · Log company restrictions

`permission` · trigger `called-by:has_permission,get_permission_query_conditions` · applies to Process Payment Reconciliation Log · confidence high

When allowed companies restrict the user, exclude logs linked through `process_pr` to a nonblank company outside that set in lists and document checks. For write, submit or cancel of existing records also inspect the persisted link. Without restrictions the hook adds no filter.

**Conditions**

- When allowed companies restrict the user, exclude logs linked through `process_pr` to a nonblank company outside that set in lists and document checks.
- Without restrictions the hook adds no filter.

**Steps**

1. When allowed companies restrict the user, exclude logs linked through `process_pr` to a nonblank company outside that set in lists and document checks.
2. For write, submit or cancel of existing records also inspect the persisted link.
3. Without restrictions the hook adds no filter.

**Evidence** [process_payment_reconciliation_log.py L17–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.py#L17-L29) `ProcessPaymentReconciliationLog`; [linked_company_permission.py L26–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L26-L109) `<module>`; [hooks.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L364-L364) `<module>`; [hooks.py L385–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L385-L385) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-094"></a>

### E-ACC-PAY-094 · Process selectors

`defaulting` · trigger `client` · applies to Process Payment Reconciliation · confidence high

Use registered party types. Offer company leaves for the registered party account type, cost centers and Bank or Cash accounts. For advances require Liability Receivable for Customer and Asset Payable otherwise.

**Conditions**

- For advances require Liability Receivable for Customer and Asset Payable otherwise.

**Steps**

1. Use registered party types.
2. Offer company leaves for the registered party account type, cost centers and Bank or Cash accounts.
3. For advances require Liability Receivable for Customer and Asset Payable otherwise.

**Evidence** [process_payment_reconciliation.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.js#L4-L51) `<module>`

---

<a id="e-acc-pay-095"></a>

### E-ACC-PAY-095 · Process controls

`calculation` · trigger `client` · applies to Process Payment Reconciliation · confidence high

For submitted Queued or Paused processes offer start or resume, for Running offer pause, and alert and reload on successful calls. For submitted Completed, Running, Paused or Partially Reconciled records fetch progress. Show zero with no processed rows except completed empty work shows 100 percent.

**Conditions**

- Show zero with no processed rows except completed empty work shows 100 percent.

**Steps**

1. For submitted Queued or Paused processes offer start or resume, for Running offer pause, and alert and reload on successful calls.
2. For submitted Completed, Running, Paused or Partially Reconciled records fetch progress.
3. Show zero with no processed rows except completed empty work shows 100 percent.

**Formula**

Progress for positive counts = processed divided by total times 100.

**Evidence** [process_payment_reconciliation.js L52–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.js#L52-L112) `<module>`

---

<a id="e-acc-pay-096"></a>

### E-ACC-PAY-096 · Process party reset

`defaulting` · trigger `client` · applies to Process Payment Reconciliation · confidence high

Company changes clear party and both accounts. Party type clears party. Party changes clear both accounts and request both when party and type exist and the main account is empty. On a successful truthy response a string sets main only. For any array assign indexes zero and one to main and advance, leaving advance unset for a single element. Refresh after the callback. For a named Customer, Supplier or Student, the resolver checks the advance account too when found. It tries party then group then company, using the Customer Group and advance received default for customers and Supplier Group and advance paid default otherwise. See [E-ACC-PAY-494](/kb/rules/e-acc-pay-5/#e-acc-pay-494) for the account access test. The callback assigns neither account on an exception or a false result. An empty array is truthy and supplies no value at either index.

**Conditions**

- Company, party type and party changes trigger different resets. The callback requires no exception and a truthy response for assignment.

**Refused when**

- The account resolver denies access if the user cannot read or select the resolved account as required.

**Evidence** [process_payment_reconciliation.js L113–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.js#L113-L149) `<module>`; [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [party.py L579–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L593) `get_party_advance_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-097"></a>

### E-ACC-PAY-097 · Process indicators

`defaulting` · trigger `client` · applies to Process Payment Reconciliation · confidence high

Filter by the displayed status. Use orange for queued, paused or partial, green for complete, blue for running and red for failure. There is no color mapping for Cancelled.

**Evidence** [process_payment_reconciliation_list.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation_list.js#L1-L15) `<module>`

---

<a id="e-acc-pay-098"></a>

### E-ACC-PAY-098 · Log progress

`calculation` · trigger `client` · applies to Process Payment Reconciliation Log · confidence high

Show progress only for Completed, Running, Paused and Partially Reconciled. Zero reconciled rows give zero except Completed with no allocations gives 100 percent.

**Conditions**

- Show progress only for Completed, Running, Paused and Partially Reconciled.
- Zero reconciled rows give zero except Completed with no allocations gives 100 percent.

**Edge cases**

- The status list tested for the progress bar includes Completed, which a log never has, and omits Reconciled, Failed and Cancelled, which it can have. A fully reconciled log therefore shows no progress bar.

**Formula**

For nonzero reconciled entries use 100 times reconciled entries divided by total allocations.

**Evidence** [process_payment_reconciliation_log.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.js#L4-L16) `<module>`; [process_payment_reconciliation_log.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L1-L140) `<module>`

---

<a id="e-acc-pay-099"></a>

### E-ACC-PAY-099 · Log indicators

`defaulting` · trigger `client` · applies to Process Payment Reconciliation Log · confidence high

Use orange for partial or paused, green for reconciled, red for failed or cancelled and blue for running. Filter by the displayed status.

**Evidence** [process_payment_reconciliation_log_list.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log_list.js#L1-L15) `<module>`

---

<a id="e-acc-pay-100"></a>

### E-ACC-PAY-100 · Supported vouchers

`validation` · trigger `validate` · applies to Unreconcile Payment · confidence high

Validation rejects a voucher type other than Payment Entry or Journal Entry and names the permitted choices, then checks voucher permissions.

**Refused when**

- Only Payment Entry and Journal Entry vouchers can be unreconciled.

**Edge cases**

- The server does not check that the voucher is submitted or belongs to the chosen company; only the form's voucher picker filters on these.

**Evidence** [unreconcile_payment.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L45-L50) `UnreconcilePayment.validate`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`

---

<a id="e-acc-pay-101"></a>

### E-ACC-PAY-101 · Unlink authority

`permission` · trigger `called-by:UnreconcilePayment.validate` · applies to Unreconcile Payment · confidence high

Skip these checks only under `ignore_permissions`. Require write access to the payment voucher and user permission on each allocation target. Deny unlinking without voucher write access. Deny a target excluded by user permissions. Each check stringifies the name, denies empty names and missing documents, and restores the previous message log after checking. Denial suppresses traceback.

**Conditions**

- Skip these checks only under `ignore_permissions`.
- Require write access to the payment voucher and user permission on each allocation target.
- Deny unlinking without voucher write access.

**Steps**

1. Skip these checks only under `ignore_permissions`.
2. Require write access to the payment voucher and user permission on each allocation target.
3. Deny unlinking without voucher write access.
4. Deny a target excluded by user permissions.

**Refused when**

- Deny unlinking without voucher write access.
- Deny a target excluded by user permissions.

**Evidence** [unreconcile_payment.py L52–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L52-L59) `UnreconcilePayment.validate_voucher_permissions`; [__init__.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L228) `_is_permitted`; [__init__.py L230–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L258) `require_permission`

**Tests cited** `TestUnreconcilePayment.test_unreconcile_document_fences_the_vouchers`

---

<a id="e-acc-pay-102"></a>

### E-ACC-PAY-102 · Restore authoritative amounts

`validation` · trigger `before_submit` · applies to Unreconcile Payment · confidence high

Before submission the live links of the voucher are indexed by reference type and name, a later duplicate replacing an earlier one. A selected row with no live link is rejected. For each match the account, party type, party, allocated amount and account currency are overwritten from the lookup, so values supplied by the client are discarded.

**Refused when**

- A selected reference that is not currently allocated against the voucher is rejected, naming the row, reference and voucher.

**Edge cases**

- Links that come only from advance records supply no account, party or account currency, so those fields are cleared.
- With no company on the document the lookup is empty and every row is rejected.
- A document with no rows passes this check and submits.
- Two rows naming the same reference are both accepted and processed.
- The live lookup still checks the current user's permission on the voucher, even when the document ignores permissions.

**Evidence** [unreconcile_payment.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L61-L62) `UnreconcilePayment.before_submit`; [unreconcile_payment.py L64–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L64-L80) `UnreconcilePayment.set_allocations_from_ledger`; [unreconcile_payment.py L370–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L370-L383) `get_linked_advances`; [unreconcile_payment.py L295–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L295-L296) `get_linked_payments_for_doc`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-103"></a>

### E-ACC-PAY-103 · Read allocations

`integration` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.UnreconcilePayment.get_allocations_from_payment` · applies to Unreconcile Payment · confidence high

The document method returns the live linked references for its company and voucher. The population helper appends every result to the allocations table without removing existing rows. The form's button clears the table before adding the returned rows.

**Evidence** [unreconcile_payment.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L82-L88) `UnreconcilePayment.get_allocations_from_payment`; [unreconcile_payment.py L90–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L90-L94) `UnreconcilePayment.add_references`; [unreconcile_payment.js L23–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.js#L23-L40) `<module>`

---

<a id="e-acc-pay-104"></a>

### E-ACC-PAY-104 · Submit unlink

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

On submission the legacy return exchange check runs first. Then each selected row is processed in order: load the referenced document, unlink the voucher from it, cancel exchange journals linking the pair, refresh the referenced document's outstanding or advance total including its payment schedule, and mark the row unlinked. [E-ACC-PAY-461](/kb/rules/e-acc-pay-4/#e-acc-pay-461) to [E-ACC-PAY-465](/kb/rules/e-acc-pay-4/#e-acc-pay-465) detail these steps and [E-ACC-PAY-105](/kb/rules/e-acc-pay-1/#e-acc-pay-105) to [E-ACC-PAY-108](/kb/rules/e-acc-pay-1/#e-acc-pay-108) the legacy check.

**Steps**

1. Cancel a qualifying legacy exchange journal.
2. For each row unlink journal, payment, ledger and invoice advance references.
3. Cancel linked exchange journals.
4. Refresh the reference and flag the row unlinked.

**Edge cases**

- The controller defines no cancel handler, so the unlinking is not reversed by the document itself.
- A document submitted with no rows changes nothing except for the legacy check.
- A referenced order gets no exchange journal cancellation and has its advance paid total recomputed instead of an outstanding amount.

**Evidence** [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [utils.py L878–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L878-L878) `cancel_exchange_gain_loss_journal`; [utils.py L2327–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2327-L2330) `update_voucher_outstanding`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`, `TestUnreconcilePayment.test_03_unreconciliation_on_multi_currency_invoice`, `TestUnreconcilePayment.test_04_unreconciliation_on_multi_currency_invoice`, `TestUnreconcilePayment.test_05_unreconcile_order`, `TestUnreconcilePayment.test_unreconcile_advance_from_journal_entry`

---

<a id="e-acc-pay-105"></a>

### E-ACC-PAY-105 · Legacy eligibility

`validation` · trigger `called-by:UnreconcilePayment.on_submit` · applies to Unreconcile Payment · confidence high

Legacy handling applies only when the voucher is a submitted, system-generated Journal Entry of type Credit Note or Debit Note with exactly two rows. Write permission on it is required. Exactly one row must name a return sales or purchase invoice and the selected references must include it. The other row is taken as the invoice side, and the uniqueness checks run only when legacy exchange journal candidates are found.

**Conditions**

- The voucher being unreconciled is a Journal Entry.

**Steps**

1. Proceed only for a submitted system-generated Journal Entry of type Credit Note or Debit Note with exactly two rows.
2. Require journal write access.
3. Exactly one row must name a return sales or purchase invoice and the selection must include it.
4. Use the other row as invoice and proceed to uniqueness checks only with legacy candidates.
5. Deny the operation if journal write access fails.

**Refused when**

- A user without write permission on the legacy journal is refused.

**Edge cases**

- The write check on this journal applies even when the unreconcile document ignores permissions.
- A journal that fails any structural test is skipped silently and normal unlinking continues.
- The matched exchange journal is cancelled under the user's own cancel permission.

**Evidence** [unreconcile_payment.py L116–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L116-L153) `UnreconcilePayment.cancel_legacy_return_exchange_journal`

---

<a id="e-acc-pay-106"></a>

### E-ACC-PAY-106 · Find legacy exchange journals

`integration` · trigger `called-by:UnreconcilePayment.cancel_legacy_return_exchange_journal` · applies to Unreconcile Payment · confidence high

Inspect submitted exchange journals linked to the return. If any directly references this journal discard the entire candidate set. Otherwise retain only two-row same-company journals with exactly one return-account row matching return identity and party type and name. Its counterpart must reference the return document type and match the invoice number when specified. Candidates come from submitted Journal Entry Account rows referencing the return and submitted system-generated Exchange Gain Or Loss parents among their parent names.

**Conditions**

- If any directly references this journal discard the entire candidate set.
- Otherwise retain only two-row same-company journals with exactly one return-account row matching return identity and party type and name.
- Its counterpart must reference the return document type and match the invoice number when specified.

**Steps**

1. Inspect submitted exchange journals linked to the return.
2. If any directly references this journal discard the entire candidate set.
3. Otherwise retain only two-row same-company journals with exactly one return-account row matching return identity and party type and name.
4. Its counterpart must reference the return document type and match the invoice number when specified.

**Evidence** [unreconcile_payment.py L175–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L175-L209) `UnreconcilePayment.get_legacy_return_exchange_journals`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pay-107"></a>

### E-ACC-PAY-107 · Legacy uniqueness

`validation` · trigger `called-by:UnreconcilePayment.cancel_legacy_return_exchange_journal` · applies to Unreconcile Payment · confidence high

Find submitted journal parents linked to the return, intersect with submitted invoice links when the invoice is named and restrict to submitted system journals in the same company of the same voucher type. Unless the only such parent is this journal and exactly one exchange candidate exists, stop and request manual review and cancellation of the matching pair.

**Conditions**

- Find submitted journal parents linked to the return, intersect with submitted invoice links when the invoice is named and restrict to submitted system journals in the same company of the same voucher type.
- Unless the only such parent is this journal and exactly one exchange candidate exists, stop and request manual review and cancellation of the matching pair.

**Refused when**

- Unless the only such parent is this journal and exactly one exchange candidate exists, stop and request manual review and cancellation of the matching pair.

**Evidence** [unreconcile_payment.py L211–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L211-L253) `UnreconcilePayment.validate_legacy_return_exchange_journal`

---

<a id="e-acc-pay-108"></a>

### E-ACC-PAY-108 · Legacy amount proof

`calculation` · trigger `called-by:UnreconcilePayment.on_submit` · applies to Unreconcile Payment · confidence high

Use return account currency debit less credit and the exchange journal’s total debit precision. Subtract the rounded reconciliation-rate product from the separately rounded return conversion-rate product. Reject an earlier-created exchange journal or a nonzero rounded residual of its net base debits on that account less this difference and identify the mismatched pair. Otherwise cancel the exchange journal.

**Conditions**

- Reject an earlier-created exchange journal or a nonzero rounded residual of its net base debits on that account less this difference and identify the mismatched pair.
- Otherwise cancel the exchange journal.

**Steps**

1. Use return account currency debit less credit and the exchange journal’s total debit precision.
2. Subtract the rounded reconciliation-rate product from the separately rounded return conversion-rate product.
3. Reject an earlier-created exchange journal or a nonzero rounded residual of its net base debits on that account less this difference and identify the mismatched pair.
4. Otherwise cancel the exchange journal.

**Refused when**

- Reject an earlier-created exchange journal or a nonzero rounded residual of its net base debits on that account less this difference and identify the mismatched pair.

**Formula**

Difference = round(net × return rate) − round(net × row rate).

**Evidence** [unreconcile_payment.py L154–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L154-L173) `UnreconcilePayment.cancel_legacy_return_exchange_journal`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-109"></a>

### E-ACC-PAY-109 · Count references

`report` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.doc_has_references` · applies to Unreconcile Payment · confidence high

Require both document type and name or report the missing identity. Deny counting without document read access. For sales and purchase invoices count linked negative payment ledger rows against the name from Payment Entry or Journal Entry. Otherwise count linked payment ledger rows from that number against another number plus linked Submit advances from that type and number. Count rows without grouping or a company filter.

**Conditions**

- Require both document type and name or report the missing identity.
- Deny counting without document read access.
- Otherwise count linked payment ledger rows from that number against another number plus linked Submit advances from that type and number.
- Count rows without grouping or a company filter.

**Steps**

1. Require both document type and name or report the missing identity.
2. Deny counting without document read access.
3. For sales and purchase invoices count linked negative payment ledger rows against the name from Payment Entry or Journal Entry.
4. Otherwise count linked payment ledger rows from that number against another number plus linked Submit advances from that type and number.
5. Count rows without grouping or a company filter.

**Refused when**

- Require both document type and name or report the missing identity.
- Deny counting without document read access.

**Evidence** [unreconcile_payment.py L257–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L257-L288) `doc_has_references`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`

**Tests cited** `TestUnreconcilePayment.test_reference_count_needs_voucher_read`

---

<a id="e-acc-pay-110"></a>

### E-ACC-PAY-110 · Invoice payment lookup

`calculation` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.get_linked_payments_for_doc` · applies to Unreconcile Payment · confidence high

Require company, type and number or return an empty list. Deny the lookup without permission on the named document. For sales or purchase invoices select linked negative company payment ledger entries against that number from Payment Entry or Journal Entry. Group by voucher and target numbers, returning positive absolute sums in account currency with payer voucher identity, company, ledger, party and currency. The sign filter uses the base amount. The query omits target type from the filter and groups neither account nor party. It specifies no order or limit.

**Conditions**

- Require company, type and number or return an empty list.
- Deny the lookup without permission on the named document.
- Group by voucher and target numbers, returning positive absolute sums in account currency with payer voucher identity, company, ledger, party and currency.

**Steps**

1. Require company, type and number or return an empty list.
2. Deny the lookup without permission on the named document.
3. For sales or purchase invoices select linked negative company payment ledger entries against that number from Payment Entry or Journal Entry.
4. Group by voucher and target numbers, returning positive absolute sums in account currency with payer voucher identity, company, ledger, party and currency.

**Refused when**

- Deny the lookup without permission on the named document.

**Formula**

Allocated = absolute value of summed account currency amounts.

**Evidence** [unreconcile_payment.py L292–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L292-L327) `get_linked_payments_for_doc`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-111"></a>

### E-ACC-PAY-111 · Other payment links

`calculation` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.get_linked_payments_for_doc` · applies to Unreconcile Payment · confidence high

For a voucher other than a sales or purchase invoice, the lookup groups the company's live payment ledger rows from that voucher against other documents by target number and returns target type and name, company, account, party type, party, account currency and the absolute summed account currency amount, keeping zero sums. Advance links for the voucher are appended.

**Refused when**

- A user without permission on the named voucher is refused.

**Edge cases**

- The voucher type is not part of the query filter.
- No ordering or row limit is set.
- The same target can appear twice, once from the payment ledger and once from advance records.
- Missing company, type or name returns an empty list.

**Formula**

Allocated = absolute value of the summed account currency amounts.

**Evidence** [unreconcile_payment.py L292–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L292-L301) `get_linked_payments_for_doc`; [unreconcile_payment.py L328–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L328-L358) `get_linked_payments_for_doc`

**Tests cited** `TestUnreconcilePayment.test_05_unreconcile_order`

---

<a id="e-acc-pay-112"></a>

### E-ACC-PAY-112 · Advance links

`calculation` · trigger `called-by:get_linked_payments_for_doc` · applies to Unreconcile Payment · confidence high

Advance links are the company's live advance ledger rows of event Submit from the voucher, summed by target number, returning only positive absolute totals with company, target type and name and currency. No account, party or account currency is returned.

**Edge cases**

- The currency is returned as `currency`, not under the account currency key the submit step copies, so [E-ACC-PAY-102](/kb/rules/e-acc-pay-1/#e-acc-pay-102) leaves that field empty.
- The source voucher type is not filtered.

**Formula**

Allocated = absolute value of the summed advance amounts.

**Evidence** [unreconcile_payment.py L361–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L361-L383) `get_linked_advances`; [unreconcile_payment.py L79–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L79-L80) `UnreconcilePayment.set_allocations_from_ledger`

**Tests cited** `TestUnreconcilePayment.test_06_unreconcile_advance_from_payment_entry`

---

<a id="e-acc-pay-113"></a>

### E-ACC-PAY-113 · Selection preflight

`permission` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.create_unreconcile_doc_for_selection` · applies to Unreconcile Payment · confidence high

The POST method ignores an empty selection and decodes JSON text. It checks every row before creating anything: the voucher type must be Payment Entry or Journal Entry, the voucher number is converted to text and written back into the row, and it must be non-empty and writable by the user.

**Refused when**

- Only Payment Entry and Journal Entry vouchers are accepted.
- A blank voucher number or missing write permission on the voucher is refused.

**Edge cases**

- A caller passing a list sees the converted voucher numbers in that list, including when a later row fails.

**Evidence** [unreconcile_payment.py L386–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L386-L398) `create_unreconcile_doc_for_selection`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`

**Tests cited** `TestUnreconcilePayment.test_create_unreconcile_doc_for_selection_respects_user_permission`

---

<a id="e-acc-pay-114"></a>

### E-ACC-PAY-114 · Selection submission

`state` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.create_unreconcile_doc_for_selection` · applies to Unreconcile Payment · confidence high

After all rows pass, one unreconcile document is created per selection, without grouping, with the row's company and voucher. It loads the live allocations, keeps only those whose reference type and name equal the row's against-voucher type and number, then saves and submits, even when none remains.

**Edge cases**

- A selection that matches no live allocation still produces a submitted document that unlinks no reference.
- The company comes from the request; without it the live lookup is empty.

**Evidence** [unreconcile_payment.py L401–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L401-L415) `create_unreconcile_doc_for_selection`; [unreconcile_payment.py L295–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L295-L295) `get_linked_payments_for_doc`

**Tests cited** `TestUnreconcilePayment.test_create_unreconcile_doc_for_selection_respects_user_permission`

---

<a id="e-acc-pay-115"></a>

### E-ACC-PAY-115 · Unlink form

`defaulting` · trigger `client` · applies to Unreconcile Payment · confidence high

On refresh restrict types to Payment Entry and Journal Entry and names to submitted company vouchers. The allocations action clears the grid before querying and appends each returned row.

**Conditions**

- The allocations action clears the grid before querying and appends each returned row.

**Evidence** [unreconcile_payment.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.js#L4-L39) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-116"></a>

### E-ACC-PAY-116 · Transient reconciliation

`defaulting` · trigger `called-by:PaymentReconciliation.__init__, PaymentReconciliation.load_from_db` · applies to Payment Reconciliation · confidence high

Payment Reconciliation is a working document that is never stored. When an instance is constructed it creates three empty filter lists (common, accounting dimension and ledger posting date) and loads the enabled accounting dimensions plus `cost_center` and `project`. Loading it returns a blank record in which company, party, party type, both ledgers, cash ledger, dates, names, cost center, amount bounds and the modification timestamp are empty and `invoice_limit` and `payment_limit` are 50. Saving, database insert, database update and delete do nothing, and the list, count and statistics queries return nothing.

**Conditions**

- Every value the user sees comes from the request payload, not from the database.

**Porting notes**

- The persisted-document interface is stubbed out, so all state lives in the client between calls.

**Evidence** [payment_reconciliation.py L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L72-L77) `PaymentReconciliation.__init__`; [payment_reconciliation.py L83–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L83-L109) `PaymentReconciliation.load_from_db`; [payment_reconciliation.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L111-L112) `PaymentReconciliation.save`; [payment_reconciliation.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L126-L127) `PaymentReconciliation.db_insert`; [payment_reconciliation.py L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L129-L130) `PaymentReconciliation.db_update`; [payment_reconciliation.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L132-L133) `PaymentReconciliation.delete`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`; [payment_reconciliation.py L114–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L114-L124) `PaymentReconciliation`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-pay-117"></a>

### E-ACC-PAY-117 · Selection limits

`validation` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.get_unreconciled_entries, called-by:PaymentReconciliation.reconcile, called-by:fetch_and_allocate` · applies to Payment Reconciliation · confidence high

When unreconciled entries are fetched, the service checks `payment_limit` and then `invoice_limit` before loading payments and invoices. A false value such as zero or empty is left as it is. Any other value is converted to a whole number and stored back, and a converted value below zero or a value that cannot be converted is refused with a message naming the field.

**Conditions**

- Payments are loaded first and invoices second.

**Refused when**

- A limit that converts to a negative whole number is refused, saying that field must be a non-negative integer.
- A limit that raises a type or value error on conversion is refused with the same message.

**Edge cases**

- A fractional number between minus one and one truncates to zero, which later means no limit.
- The fetch also runs again after a manual reconciliation ([E-ACC-PAY-135](/kb/rules/e-acc-pay-2/#e-acc-pay-135)) and inside the automatic reconciliation job, whose instance has both limits set to 1000.

**Evidence** [payment_reconciliation.py L136–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L136-L139) `PaymentReconciliation.get_unreconciled_entries`; [payment_reconciliation.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L141-L150) `PaymentReconciliation.validate_limits`; [process_payment_reconciliation.py L121–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L121-L123) `get_pr_instance`; [process_payment_reconciliation.py L348–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L348-L349) `fetch_and_allocate`; [payment_reconciliation.py L623–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L623-L623) `PaymentReconciliation.reconcile`

**Tests cited** `TestPaymentReconciliation.test_payment_reconciliation_limits_validation`

---

<a id="e-acc-pay-118"></a>

### E-ACC-PAY-118 · Payment priority

`defaulting` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries, called-by:reconcile` · applies to Payment Reconciliation · confidence high

To list unmatched payments the service first checks the mandatory selections ([E-ACC-PAY-137](/kb/rules/e-acc-pay-2/#e-acc-pay-137)). It then joins, in this order, payment entry candidates, journal candidates and, only when the party type is Customer or Supplier, return invoice candidates. When `payment_limit` is set, the joined list is cut to that many entries before it is sorted, so payment entries take precedence over journals and journals over returns. The kept entries are sorted by posting date ascending, using today for a missing date, and replace the payments grid. Each grid row gets `is_advance` from the candidate's `book_advance_payments_in_separate_party_account` value.

**Conditions**

- Return notes are sought only for Customer and Supplier.

**Steps**

1. Check the mandatory selections.
2. Collect payment entries, then journals, then return notes.
3. Cut to the payment limit.
4. Sort by posting date.
5. Rebuild the payments grid.

**Edge cases**

- Journal and return candidates carry no `book_advance_payments_in_separate_party_account` value, so their rows end with an empty `is_advance`, discarding the advance marker the journal query returned.

**Evidence** [payment_reconciliation.py L152–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L172) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L376–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L376-L382) `PaymentReconciliation.add_payment_entries`; [payment_reconciliation.py L279–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L279-L279) `PaymentReconciliation.get_jv_entries`; [process_payment_reconciliation.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L418-L418) `reconcile`

**Tests cited** `TestPaymentReconciliation.test_cr_note_payment_limit_filter`

---

<a id="e-acc-pay-119"></a>

### E-ACC-PAY-119 · Dimension access

`permission` · trigger `called-by:PaymentReconciliation.get_payment_entries,PaymentReconciliation.get_jv_entries,PaymentReconciliation.build_dimensions_filter_conditions` · applies to Payment Reconciliation · confidence high

Resolve allowed documents for each dimension and reference type from current session user permissions. If both a value and restrictions exist and the value is outside the set, deny access naming the dimension and value. Include permissions with no applicability restriction or matching the reference document type, without selecting a default.

**Conditions**

- The session user has permission constraints for the dimension and the reference type when the explicit-value restriction applies.
- If both a value and restrictions exist and the value is outside the set, deny access naming the dimension and value.

**Refused when**

- If both a value and restrictions exist and the value is outside the set, deny access naming the dimension and value.

**Evidence** [payment_reconciliation.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L80-L81) `PaymentReconciliation.user_permissions`; [payment_reconciliation.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L174-L175) `PaymentReconciliation.get_permitted_dimension_values`; [payment_reconciliation.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L177-L182) `PaymentReconciliation.validate_permitted_dimension_value`; [permissions.py L809–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L825) `get_allowed_docs_for_doctype`

**Tests cited** `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

---

<a id="e-acc-pay-120"></a>

### E-ACC-PAY-120 · Blank dimension values

`permission` · trigger `called-by:PaymentReconciliation.build_dimensions_filter_conditions,PaymentReconciliation.get_jv_entries` · applies to Payment Reconciliation · confidence high

With `apply_strict_user_permissions` require membership in the allowed set. Otherwise also allow blank and null values. Strict user permissions default off.

**Conditions**

- With `apply_strict_user_permissions` require membership in the allowed set.
- Otherwise also allow blank and null values.

**Settings**

- System Settings `apply_strict_user_permissions` excludes empty dimensions when filtering by allowed values.

**Evidence** [payment_reconciliation.py L184–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L184-L188) `PaymentReconciliation.get_user_permission_dimension_condition`; [system_settings.json L262–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L262-L268) `<module>`

**Tests cited** `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

---
