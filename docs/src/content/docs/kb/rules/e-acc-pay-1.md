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

**Evidence** [advance_payment_ledger_entry.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L1-L31) `<module>`; [advance_payment_ledger_entry.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L1-L140) `<module>`; [advance_payment_ledger_entry.json L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L141-L143) `<module>`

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

**Evidence** [mode_of_payment.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L1-L28) `<module>`; [mode_of_payment.json L1–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.json#L1-L115) `<module>`

---

<a id="e-acc-pay-003"></a>

### E-ACC-PAY-003 · Mode of Payment Account schema

`data-model` · trigger `schema` · applies to Mode of Payment Account · confidence high

Mode of Payment Account is a child table. The schema grants no separate role permissions.

**Steps**

1. The Link field `company` is optional by default. Its schema option is `Company`.
2. The Link field `default_account` is optional by default. Its schema option is `Account`.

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

**Evidence** [overdue_payment.py L1–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.py#L1-L37) `<module>`; [overdue_payment.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L1-L140) `<module>`; [overdue_payment.json L141–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/overdue_payment/overdue_payment.json#L141-L179) `<module>`

---

<a id="e-acc-pay-005"></a>

### E-ACC-PAY-005 · Payment Entry schema

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

Payment Entry is a submittable document. Its naming rule is `naming_series:`. The schema grants these operations by role. Accounts User can amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write. Accounts Manager can amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write. The document permits import. The document supports automatic repetition. The document tracks changes.

**Conditions**

- The Link field `bank_account` is optional by default. Its schema option is `Bank Account`. Display this field when `payment_type` is one of ("Receive", "Pay").
- The Section Break field `party_section` is optional by default. Display this field when `payment_type` is one of ("Receive", "Pay").
- The Link field `party_type` is optional by default. Its schema option is `DocType`. Display this field when `payment_type` is one of ("Receive", "Pay") and `docstatus`=0.
- The Dynamic Link field `party` is optional by default. Its schema option is `party_type`. Display this field when `payment_type` is one of ("Receive", "Pay") and `party_type`.
- The Data field `party_name` is optional by default. It allows edits after submission. Display this field when `payment_type` is one of ("Receive", "Pay") and `party_type`.
- The Check field `apply_tds` is optional by default. It defaults to `0`. Display this field when `party_type` = 'Supplier'.
- The Link field `tax_withholding_category` is optional by default. Its schema option is `Tax Withholding Category`. Display this field when `apply_tds`. The field becomes required when `apply_tds`.
- The Link field `party_bank_account` is optional by default. Its schema option is `Bank Account`. Display this field when `party`.
- The Link field `contact_person` is optional by default. Its schema option is `Contact`. Display this field when `party` and `party_type` ≠ "Employee".
- The Data field `contact_email` is optional by default. Its schema option is `Email`. It is read-only. Display this field when (`contact_person` or `party_type` = "Employee") and `contact_email`.
- The Link field `paid_from` is required. Its schema option is `Account`. Display this field when (`payment_type` is one of ("Internal Transfer", "Pay") or `party`).
- The Link field `paid_from_account_currency` is required. Its schema option is `Currency`. It is read-only. Display this field when `paid_from`.
- The Data field `reference_no` is optional by default. Display this field when (`paid_from` and `paid_to`). The field becomes required when (`paid_from_account_type` = 'Bank' or `paid_to_account_type` = 'Bank').
- The Link field `paid_to` is required. Its schema option is `Account`. Display this field when (`payment_type` is one of ("Internal Transfer", "Receive") or `party`).
- The Link field `paid_to_account_currency` is required. Its schema option is `Currency`. It is read-only. Display this field when `paid_to`.
- The Date field `reference_date` is optional by default. Display this field when (`paid_from` and `paid_to`). The field becomes required when (`paid_from_account_type` = 'Bank' or `paid_to_account_type` = 'Bank').
- The Date field `clearance_date` is optional by default. It is read-only. It is excluded from copying. Display this field when `docstatus`=1.
- The Section Break field `payment_amounts_section` is optional by default. Display this field when (`paid_to` and `paid_from`).
- The Currency field `received_amount_after_tax` is optional by default. Its schema option is `paid_to_account_currency`. It is read-only. It is hidden. Display this field when `received_amount` and `payment_type` ≠ 'Internal Transfer'.
- The Currency field `base_received_amount` is required. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `received_amount`.
- The Currency field `base_received_amount_after_tax` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. It is hidden. Display this field when `received_amount`.
- The Section Break field `section_break_14` is optional by default. Display this field when (`party` and `paid_from` and `paid_to` and `paid_amount` and `received_amount`).
- The Button field `get_outstanding_invoices` is optional by default. Display this field when `docstatus`=0.
- The Button field `get_outstanding_orders` is optional by default. Display this field when `docstatus`=0.
- The Currency field `total_allocated_amount` is optional by default. It is read-only. Display this field when (`paid_amount` and `received_amount` and `references`).
- The Currency field `unallocated_amount` is optional by default. Display this field when (`paid_amount` and `received_amount` and `references`).
- The Currency field `difference_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when (`paid_amount` and `received_amount`).
- The Button field `write_off_difference_amount` is optional by default. Display this field when `difference_amount`.
- The Link field `purchase_taxes_and_charges_template` is optional by default. Its schema option is `Purchase Taxes and Charges Template`. Display this field when `party_type` = 'Supplier'.
- The Link field `sales_taxes_and_charges_template` is optional by default. Its schema option is `Sales Taxes and Charges Template`. Display this field when `party_type` = 'Customer'.
- The Table field `taxes` is optional by default. Its schema option is `Advance Taxes and Charges`. Display this field when `party_type` = 'Supplier' or `party_type` = 'Customer'.
- The Section Break field `deductions_or_loss_section` is optional by default. Display this field when (`paid_amount` and `received_amount`).
- The Section Break field `section_tax_withholding_entry` is optional by default. Display this field when `apply_tds`.
- The Table field `tax_withholding_entries` is optional by default. Its schema option is `Tax Withholding Entry`. Editing is disabled when absent `override_tax_withholding_entries`.
- The Section Break field `section_break_12` is optional by default. Display this field when (`paid_from` and `paid_to` and `paid_amount` and `received_amount`).
- The Small Text field `remarks` is optional by default. It is excluded from copying. Editing is disabled when `custom_remarks` = 0.
- The Select field `is_opening` is optional by default and allows `No / Yes`. It defaults to `No`. Display this field when `book_advance_payments_in_separate_party_account` = 1.

**Steps**

1. The Select field `naming_series` is required and allows `ACC-PAY-.YYYY.-`. Omit this field from print.
2. The Select field `payment_type` is required and allows `Receive / Pay / Internal Transfer`. Omit this field from print.
3. The Select field `payment_order_status` is optional by default and allows `Initiated / Payment Ordered`. It is read-only. It is hidden. It is excluded from copying.
4. The Date field `posting_date` is required. It defaults to `Today`.
5. The Link field `company` is required. Its schema option is `Company`. Omit this field from print. Remember the last selection.
6. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`.
7. The Link field `bank_account` is optional by default. Its schema option is `Bank Account`. Display this field when `payment_type` is one of ("Receive", "Pay").
8. The Section Break field `party_section` is optional by default. Display this field when `payment_type` is one of ("Receive", "Pay").
9. The Link field `party_type` is optional by default. Its schema option is `DocType`. Display this field when `payment_type` is one of ("Receive", "Pay") and `docstatus`=0. Omit this field from print.
10. The Dynamic Link field `party` is optional by default. Its schema option is `party_type`. Display this field when `payment_type` is one of ("Receive", "Pay") and `party_type`.
11. The Data field `party_name` is optional by default. It allows edits after submission. Display this field when `payment_type` is one of ("Receive", "Pay") and `party_type`.
12. The Check field `book_advance_payments_in_separate_party_account` is optional by default. It is read-only. It is excluded from copying. It defaults to `0`. It fetches from `company.book_advance_payments_in_separate_party_account`.
13. The Check field `reconcile_on_advance_payment_date` is optional by default. It is read-only. It is hidden. It is excluded from copying. It defaults to `0`. It fetches from `company.reconcile_on_advance_payment_date`.
14. The Check field `apply_tds` is optional by default. It defaults to `0`. Display this field when `party_type` = 'Supplier'.
15. The Link field `tax_withholding_category` is optional by default. Its schema option is `Tax Withholding Category`. Display this field when `apply_tds`. The field becomes required when `apply_tds`.
16. The Link field `party_bank_account` is optional by default. Its schema option is `Bank Account`. Display this field when `party`.
17. The Link field `contact_person` is optional by default. Its schema option is `Contact`. Display this field when `party` and `party_type` ≠ "Employee".
18. The Data field `contact_email` is optional by default. Its schema option is `Email`. It is read-only. Display this field when (`contact_person` or `party_type` = "Employee") and `contact_email`.
19. The Link field `paid_from` is required. Its schema option is `Account`. Display this field when (`payment_type` is one of ("Internal Transfer", "Pay") or `party`). Omit this field from print.
20. The Data field `paid_from_account_type` is optional by default. It is hidden. It fetches from `paid_from.account_type`.
21. The Link field `paid_from_account_currency` is required. Its schema option is `Currency`. It is read-only. Display this field when `paid_from`. Omit this field from print.
22. The Data field `reference_no` is optional by default. Display this field when (`paid_from` and `paid_to`). The field becomes required when (`paid_from_account_type` = 'Bank' or `paid_to_account_type` = 'Bank').
23. The Link field `paid_to` is required. Its schema option is `Account`. Display this field when (`payment_type` is one of ("Internal Transfer", "Receive") or `party`). Omit this field from print.
24. The Data field `paid_to_account_type` is optional by default. It is hidden. It fetches from `paid_to.account_type`.
25. The Link field `paid_to_account_currency` is required. Its schema option is `Currency`. It is read-only. Display this field when `paid_to`. Omit this field from print.
26. The Date field `reference_date` is optional by default. Display this field when (`paid_from` and `paid_to`). The field becomes required when (`paid_from_account_type` = 'Bank' or `paid_to_account_type` = 'Bank').
27. The Date field `clearance_date` is optional by default. It is read-only. It is excluded from copying. Display this field when `docstatus`=1. Omit this field from print.
28. The Section Break field `payment_amounts_section` is optional by default. Display this field when (`paid_to` and `paid_from`).
29. The Currency field `paid_amount` is required. Its schema option is `paid_from_account_currency`.
30. The Currency field `paid_amount_after_tax` is optional by default. Its schema option is `paid_from_account_currency`. It is read-only. It is hidden.
31. The Float field `source_exchange_rate` is required. It uses precision `9`. Omit this field from print.
32. The Currency field `base_paid_amount` is required. Its schema option is `Company:company:default_currency`. It is read-only. Omit this field from print.
33. The Currency field `base_paid_amount_after_tax` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. It is hidden.
34. The Currency field `received_amount` is required. Its schema option is `paid_to_account_currency`. Omit this field from print.
35. The Currency field `received_amount_after_tax` is optional by default. Its schema option is `paid_to_account_currency`. It is read-only. It is hidden. Display this field when `received_amount` and `payment_type` ≠ 'Internal Transfer'.
36. The Float field `target_exchange_rate` is required. It uses precision `9`. Omit this field from print.
37. The Currency field `base_received_amount` is required. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when `received_amount`. Omit this field from print.
38. The Currency field `base_received_amount_after_tax` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. It is hidden. Display this field when `received_amount`.
39. The Section Break field `section_break_14` is optional by default. Display this field when (`party` and `paid_from` and `paid_to` and `paid_amount` and `received_amount`).
40. The Button field `get_outstanding_invoices` is optional by default. Display this field when `docstatus`=0.
41. The Button field `get_outstanding_orders` is optional by default. Display this field when `docstatus`=0.
42. The Table field `references` is optional by default. Its schema option is `Payment Entry Reference`.
43. The Check field `payment_term_discounts_calculated` is optional by default. It is read-only. It is hidden. It is excluded from copying. It defaults to `0`.
44. The Currency field `total_allocated_amount` is optional by default. It is read-only. Display this field when (`paid_amount` and `received_amount` and `references`). Omit this field from print.
45. The Currency field `base_total_allocated_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Omit this field from print.
46. The Currency field `unallocated_amount` is optional by default. Display this field when (`paid_amount` and `received_amount` and `references`). Omit this field from print.
47. The Currency field `difference_amount` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only. Display this field when (`paid_amount` and `received_amount`). Omit this field from print.
48. The Button field `write_off_difference_amount` is optional by default. Display this field when `difference_amount`.
49. The Link field `purchase_taxes_and_charges_template` is optional by default. Its schema option is `Purchase Taxes and Charges Template`. Display this field when `party_type` = 'Supplier'.
50. The Link field `sales_taxes_and_charges_template` is optional by default. Its schema option is `Sales Taxes and Charges Template`. Display this field when `party_type` = 'Customer'.
51. The Table field `taxes` is optional by default. Its schema option is `Advance Taxes and Charges`. Display this field when `party_type` = 'Supplier' or `party_type` = 'Customer'.
52. The Currency field `base_total_taxes_and_charges` is optional by default. Its schema option is `Company:company:default_currency`. It is read-only.
53. The Currency field `total_taxes_and_charges` is optional by default. It is read-only.
54. The Section Break field `deductions_or_loss_section` is optional by default. Display this field when (`paid_amount` and `received_amount`).
55. The Table field `deductions` is optional by default. Its schema option is `Payment Entry Deduction`.
56. The Section Break field `section_tax_withholding_entry` is optional by default. Display this field when `apply_tds`.
57. The Link field `tax_withholding_group` is optional by default. Its schema option is `Tax Withholding Group`.
58. The Check field `ignore_tax_withholding_threshold` is optional by default. It defaults to `0`.
59. The Check field `override_tax_withholding_entries` is optional by default. It defaults to `0`.
60. The Table field `tax_withholding_entries` is optional by default. Its schema option is `Tax Withholding Entry`. Editing is disabled when absent `override_tax_withholding_entries`.
61. The Link field `project` is optional by default. Its schema option is `Project`. It allows edits after submission. Omit this field from print.
62. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`. It allows edits after submission.
63. The Section Break field `section_break_12` is optional by default. Display this field when (`paid_from` and `paid_to` and `paid_amount` and `received_amount`).
64. The Select field `status` is optional by default and allows a blank or `Draft / Submitted / Cancelled`. It is read-only. It is excluded from copying. It defaults to `Draft`.
65. The Check field `custom_remarks` is optional by default. It defaults to `0`.
66. The Small Text field `remarks` is optional by default. It is excluded from copying. Editing is disabled when `custom_remarks` = 0.
67. The Small Text field `base_in_words` is optional by default. It is read-only. Omit this field from print.
68. The Select field `is_opening` is optional by default and allows `No / Yes`. It defaults to `No`. Display this field when `book_advance_payments_in_separate_party_account` = 1. Omit this field from print.
69. The Data field `title` is optional by default. It is read-only. It is hidden. Omit this field from print.
70. The Link field `letter_head` is optional by default. Its schema option is `Letter Head`. Omit this field from print.
71. The Link field `print_heading` is optional by default. Its schema option is `Print Heading`. Omit this field from print.
72. The Read Only field `bank` is optional by default. It fetches from `bank_account.bank`.
73. The Read Only field `bank_account_no` is optional by default. It fetches from `bank_account.bank_account_no`.
74. The Link field `payment_order` is optional by default. Its schema option is `Payment Order`. It is read-only. It is excluded from copying. Omit this field from print.
75. The Small Text field `in_words` is optional by default. It is read-only. Omit this field from print.
76. The Link field `amended_from` is optional by default. Its schema option is `Payment Entry`. It is read-only. It is excluded from copying. Omit this field from print.
77. The Link field `auto_repeat` is optional by default. Its schema option is `Auto Repeat`. It is read-only. It is excluded from copying. It allows edits after submission. Omit this field from print.

**Evidence** [payment_entry.py L68–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L157) `PaymentEntry`; [payment_entry.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L1-L140) `<module>`; [payment_entry.json L141–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L141-L280) `<module>`; [payment_entry.json L281–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L281-L420) `<module>`; [payment_entry.json L421–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L421-L560) `<module>`; [payment_entry.json L561–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L561-L700) `<module>`; [payment_entry.json L701–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L701-L840) `<module>`; [payment_entry.json L841–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L841-L851) `<module>`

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

**Evidence** [payment_entry_deduction.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_deduction/payment_entry_deduction.py#L1-L28) `<module>`; [payment_entry_deduction.json L1–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_deduction/payment_entry_deduction.json#L1-L84) `<module>`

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

**Evidence** [payment_entry_reference.py L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.py#L1-L41) `<module>`; [payment_entry_reference.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L1-L140) `<module>`; [payment_entry_reference.json L141–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.json#L141-L200) `<module>`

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

**Audit** round 1: incomplete, then corrected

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

**Evidence** [payment_order_reference.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order_reference/payment_order_reference.py#L1-L31) `<module>`; [payment_order_reference.json L1–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order_reference/payment_order_reference.json#L1-L122) `<module>`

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

**Evidence** [payment_reconciliation.py L1–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L1-L71) `<module>`; [payment_reconciliation.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L1-L140) `<module>`; [payment_reconciliation.json L141–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.json#L141-L264) `<module>`

**Audit** round 1: incomplete, then corrected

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

**Evidence** [payment_reconciliation_invoice.py L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_invoice/payment_reconciliation_invoice.py#L1-L29) `<module>`; [payment_reconciliation_invoice.json L1–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_invoice/payment_reconciliation_invoice.json#L1-L90) `<module>`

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

**Evidence** [payment_reconciliation_payment.py L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_payment/payment_reconciliation_payment.py#L1-L33) `<module>`; [payment_reconciliation_payment.json L1–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation_payment/payment_reconciliation_payment.json#L1-L123) `<module>`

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

### E-ACC-PAY-016 · Payment Request schema

`data-model` · trigger `schema` · applies to Payment Request · confidence high

Payment Request is a submittable document. Its naming rule is `naming_series:`. The schema grants these operations by role. Accounts User can create, delete, email, export, print, read, report, share, write. Accounts Manager can amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Conditions**

- The Currency field `grand_total` is required. Its schema option is `currency`. It must be nonnegative. Editing is disabled when `payment_reference` count&gt;0.
- The Currency field `outstanding_amount` is optional by default. Its schema option is `party_account_currency`. It must be nonnegative. It is read-only. Display this field when `docstatus` = 1.
- The Section Break field `subscription_section` is optional by default. Display this field when `is_a_subscription`.
- The Section Break field `recipient_and_message` is optional by default. Display this field when `payment_request_type` = 'Inward'.
- The Select field `print_format` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
- The Data field `subject` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
- The Link field `payment_gateway_account` is optional by default. Its schema option is `Payment Gateway Account`. Display this field when `payment_request_type` = 'Inward'.
- The Check field `make_sales_invoice` is optional by default. It is read-only. It is hidden. It defaults to `0`. Display this field when `reference_doctype`="Sales Order".
- The Section Break field `section_break_10` is optional by default. Display this field when `payment_request_type` = 'Inward' or `payment_channel` = "Email" or (absent `payment_channel`).
- The Text field `message` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
- The HTML field `message_examples` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
- The Section Break field `section_break_7` is optional by default. Display this field when `payment_request_type` = 'Inward'.
- The Select field `payment_channel` is optional by default and allows a blank or `Email / Phone / Other`. It is read-only. It fetches from `payment_gateway_account.payment_channel`. Display this field when `payment_channel`="Phone".

**Steps**

1. The Select field `payment_request_type` is required and allows `Outward / Inward`. It defaults to `Inward`.
2. The Date field `transaction_date` is optional by default.
3. The Data field `failed_reason` is optional by default. It is read-only. It is hidden. It is excluded from copying. Omit this field from print.
4. The Select field `naming_series` is required and allows `ACC-PRQ-.YYYY.-`. It is excluded from copying. Omit this field from print.
5. The Link field `company` is optional by default. Its schema option is `Company`. It is read-only.
6. The Link field `mode_of_payment` is optional by default. Its schema option is `Mode of Payment`.
7. The Link field `party_type` is optional by default. Its schema option is `DocType`.
8. The Dynamic Link field `party` is optional by default. Its schema option is `party_type`.
9. The Data field `party_name` is optional by default. It is read-only.
10. The Link field `reference_doctype` is optional by default. Its schema option is `DocType`. It is read-only. It is excluded from copying. Omit this field from print.
11. The Dynamic Link field `reference_name` is optional by default. Its schema option is `reference_doctype`. It is read-only. It is excluded from copying. Omit this field from print.
12. The Table field `payment_reference` is optional by default. Its schema option is `Payment Reference`. It is read-only.
13. The Currency field `grand_total` is required. Its schema option is `currency`. It must be nonnegative. Editing is disabled when `payment_reference` count&gt;0.
14. The Link field `currency` is optional by default. Its schema option is `Currency`. It is read-only.
15. The Check field `is_a_subscription` is optional by default. It defaults to `0`.
16. The Currency field `outstanding_amount` is optional by default. Its schema option is `party_account_currency`. It must be nonnegative. It is read-only. Display this field when `docstatus` = 1.
17. The Link field `party_account_currency` is optional by default. Its schema option is `Currency`. It is read-only.
18. The Section Break field `subscription_section` is optional by default. Display this field when `is_a_subscription`.
19. The Table field `subscription_plans` is optional by default. Its schema option is `Subscription Plan Detail`.
20. The Link field `bank_account` is optional by default. Its schema option is `Bank Account`.
21. The Link field `bank` is optional by default. Its schema option is `Bank`. It is read-only. It fetches from `bank_account.bank`.
22. The Read Only field `bank_account_no` is optional by default. It fetches from `bank_account.bank_account_no`.
23. The Read Only field `account` is optional by default. It fetches from `bank_account.account`.
24. The Read Only field `iban` is optional by default. Its schema option is `IBAN`. It fetches from `bank_account.iban`.
25. The Read Only field `branch_code` is optional by default. It fetches from `bank_account.branch_code`. Fetch the value only when empty.
26. The Read Only field `swift_number` is optional by default. It fetches from `bank.swift_number`.
27. The Link field `cost_center` is optional by default. Its schema option is `Cost Center`.
28. The Link field `project` is optional by default. Its schema option is `Project`.
29. The Section Break field `recipient_and_message` is optional by default. Display this field when `payment_request_type` = 'Inward'.
30. The Select field `print_format` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
31. The Data field `email_to` is optional by default.
32. The Data field `subject` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
33. The Link field `payment_gateway_account` is optional by default. Its schema option is `Payment Gateway Account`. Display this field when `payment_request_type` = 'Inward'.
34. The Select field `status` is optional by default and allows a blank or `Draft / Requested / Initiated / Partially Paid / Payment Ordered / Paid / Failed / Cancelled`. It is read-only. It is hidden. It defaults to `Draft`.
35. The Check field `make_sales_invoice` is optional by default. It is read-only. It is hidden. It defaults to `0`. Display this field when `reference_doctype`="Sales Order".
36. The Section Break field `section_break_10` is optional by default. Display this field when `payment_request_type` = 'Inward' or `payment_channel` = "Email" or (absent `payment_channel`).
37. The Text field `message` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`).
38. The HTML field `message_examples` is optional by default. Display this field when `payment_channel` = "Email" or (absent `payment_channel`). Omit this field from print.
39. The Check field `mute_email` is optional by default. It is read-only. It is hidden. It is excluded from copying. It defaults to `0`. Omit this field from print.
40. The Section Break field `section_break_7` is optional by default. Display this field when `payment_request_type` = 'Inward'.
41. The Read Only field `payment_gateway` is optional by default. It fetches from `payment_gateway_account.payment_gateway`.
42. The Read Only field `payment_account` is optional by default. It is read-only. It fetches from `payment_gateway_account.payment_account`.
43. The Select field `payment_channel` is optional by default and allows a blank or `Email / Phone / Other`. It is read-only. It fetches from `payment_gateway_account.payment_channel`. Display this field when `payment_channel`="Phone".
44. The Link field `payment_order` is optional by default. Its schema option is `Payment Order`. It is read-only.
45. The Link field `amended_from` is optional by default. Its schema option is `Payment Request`. It is read-only. It is excluded from copying. Omit this field from print.
46. The Data field `payment_url` is optional by default. Its schema option is `URL`. It is read-only.
47. The Data field `phone_number` is optional by default.

**Evidence** [payment_request.py L1–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1-L39) `<module>`; [payment_request.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L1-L140) `<module>`; [payment_request.json L141–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L141-L280) `<module>`; [payment_request.json L281–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L281-L420) `<module>`; [payment_request.json L421–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L421-L524) `<module>`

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

**Audit** round 1: incomplete, then corrected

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

**Evidence** [payment_term.py L1–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.py#L1-L38) `<module>`; [payment_term.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.json#L1-L140) `<module>`; [payment_term.json L141–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.json#L141-L194) `<module>`

---

<a id="e-acc-pay-019"></a>

### E-ACC-PAY-019 · Payment Terms Template schema

`data-model` · trigger `schema` · applies to Payment Terms Template · confidence high

Payment Terms Template is a document without submission. Its naming rule is `field:template_name`. The schema grants these operations by role. System Manager can create, delete, email, export, print, read, report, share, write. Accounts User can create, delete, email, export, print, read, report, share, write. Accounts Manager can create, delete, email, export, print, read, report, share, write. HR Manager can select. Maintenance Manager can read. Maintenance User can read. Purchase Manager can read. Purchase Master Manager can select. Purchase User can read. Sales Manager can read. Sales Master Manager can select. Sales User can read. The document permits renaming. The document permits import. The document tracks changes.

**Steps**

1. The Data field `template_name` is optional by default. It must be unique.
2. The Check field `allocate_payment_based_on_payment_terms` is optional by default. It defaults to `0`.
3. The Table field `terms` is required. Its schema option is `Payment Terms Template Detail`.

**Evidence** [payment_terms_template.py L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L1-L28) `<module>`; [payment_terms_template.json L1–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.json#L1-L125) `<module>`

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

**Evidence** [payment_terms_template_detail.py L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.py#L1-L41) `<module>`; [payment_terms_template_detail.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.json#L1-L140) `<module>`; [payment_terms_template_detail.json L141–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template_detail/payment_terms_template_detail.json#L141-L167) `<module>`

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

**Evidence** [process_payment_reconciliation.py L1–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L1-L40) `<module>`; [process_payment_reconciliation.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L1-L140) `<module>`; [process_payment_reconciliation.json L141–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.json#L141-L196) `<module>`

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

**Evidence** [process_payment_reconciliation_log.py L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.py#L1-L31) `<module>`; [process_payment_reconciliation_log.json L1–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L1-L140) `<module>`; [process_payment_reconciliation_log.json L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.json#L141-L143) `<module>`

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

On update, refresh the target voucher balance only for a supported advance target with `update_outstanding` set to Yes and no `is_reverse_depr_entry` flag. Otherwise leave the balance alone. Pass no account or party constraints. The eligible types combine both advance hook lists, each empty when absent. ERPNext supplies Sales Order and Purchase Order. See [E-ACC-PAY-449](/kb/rules/e-acc-pay-4/#e-acc-pay-449) through [E-ACC-PAY-451](/kb/rules/e-acc-pay-4/#e-acc-pay-451) for the resulting order updates.

**Conditions**

- On update, refresh the target voucher balance only for a supported advance target with `update_outstanding` set to Yes and no `is_reverse_depr_entry` flag.
- Otherwise leave the balance alone.

**Steps**

1. On update, refresh the target voucher balance only for a supported advance target with `update_outstanding` set to Yes and no `is_reverse_depr_entry` flag.
2. Otherwise leave the balance alone.
3. Pass no account or party constraints.

**Open questions**

- Which additional voucher types do extensions register?

**Evidence** [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_payment`

---

<a id="e-acc-pay-027"></a>

### E-ACC-PAY-027 · Advance indexes

`integration` · trigger `on_doctype_update` · applies to Advance Payment Ledger Entry · confidence high

Schema updates index both voucher identities separately. Each index pairs type with number.

**Conditions**

- Each index pairs type with number.

**Evidence** [advance_payment_ledger_entry.py L41–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L41-L50) `on_doctype_update`

**Audit** round 1: faithful, then none-needed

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

Look up each default account in cache. If it is missing or belongs to a different company, reject it and identify the mismatched account, company and mode.

**Conditions**

- If it is missing or belongs to a different company, reject it and identify the mismatched account, company and mode.

**Refused when**

- If it is missing or belongs to a different company, reject it and identify the mismatched account, company and mode.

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

**Audit** round 1: faithful, then none-needed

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

For a disabled mode collect every POS Profile naming it through POS Payment Method. If any exist, block saving and list the profiles that must remove the mode.

**Conditions**

- If any exist, block saving and list the profiles that must remove the mode.

**Refused when**

- If any exist, block saving and list the profiles that must remove the mode.

**Evidence** [mode_of_payment.py L71–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L71-L83) `ModeofPayment.validate_pos_mode_of_payment`

**Tests cited** `TestModeofPayment.test_disabling_mode_referenced_by_pos_profile_is_blocked`, `TestModeofPayment.test_disabling_unreferenced_mode_succeeds`

---

<a id="e-acc-pay-033"></a>

### E-ACC-PAY-033 · Transaction mode

`validation` · trigger `validate` · applies to Mode of Payment, Payment Entry, Payment Request · confidence high

Payment Entry and Payment Request validation skip this check when the mode of payment is empty. If a mode is supplied and the cached enabled flag is missing or false, validation rejects that mode and tells the user which mode is unavailable.

**Conditions**

- Payment Entry and Payment Request validation skip this check when the mode of payment is empty.
- If a mode is supplied and the cached enabled flag is missing or false, validation rejects that mode and tells the user which mode is unavailable.

**Refused when**

- Reject a supplied mode whose cached enabled flag is false or absent and identify it as unavailable.

**Evidence** [mode_of_payment.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L86-L88) `validate_enabled_mode_of_payment`; [payment_request.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L133-L133) `PaymentRequest.validate`; [payment_entry.py L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L179-L179) `PaymentEntry.validate`

**Tests cited** `TestModeofPayment.test_disabled_mode_cannot_be_used_on_transactions`

---

<a id="e-acc-pay-034"></a>

### E-ACC-PAY-034 · Live request balance

`defaulting` · trigger `called-by:PaymentEntryReference.payment_request_outstanding` · applies to Payment Entry Reference · confidence high

If there is a linked payment request, return its stored outstanding amount each time the property is read. Otherwise return no value.

**Conditions**

- If there is a linked payment request, return its stored outstanding amount each time the property is read.
- Otherwise return no value.

**Evidence** [payment_entry_reference.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry_reference/payment_entry_reference.py#L42-L46) `PaymentEntryReference.payment_request_outstanding`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-035"></a>

### E-ACC-PAY-035 · Gateway identity

`naming` · trigger `autoname` · applies to Payment Gateway Account · confidence high

The gateway account name combines the payment gateway, currency and company abbreviation in that order. A hyphen with a space on each side separates adjacent values.

**Conditions**

- A hyphen with a space on each side separates adjacent values.

**Evidence** [payment_gateway_account.py L27–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L27-L29) `PaymentGatewayAccount.autoname`

---

<a id="e-acc-pay-036"></a>

### E-ACC-PAY-036 · Company gateway default

`defaulting` · trigger `validate` · applies to Payment Gateway Account · confidence high

Refresh currency from the cached payment account. When marked default, clear all other defaults in that company. If no other default exists there, force this record to be default even when the user tried to clear it.

**Conditions**

- When marked default, clear all other defaults in that company.
- If no other default exists there, force this record to be default even when the user tried to clear it.

**Steps**

1. Refresh currency from the cached payment account.
2. When marked default, clear all other defaults in that company.
3. If no other default exists there, force this record to be default even when the user tried to clear it.

**Porting notes**

- Concurrent saves can both observe no other default.

**Evidence** [payment_gateway_account.py L31–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L31-L35) `PaymentGatewayAccount.validate`; [payment_gateway_account.py L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L37-L44) `PaymentGatewayAccount.update_default_payment_gateway`; [payment_gateway_account.py L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.py#L46-L50) `PaymentGatewayAccount.set_as_default_if_not_set`

**Audit** round 1: faithful, then none-needed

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

**Evidence** [payment_terms_template.py L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L47-L55) `PaymentTermsTemplate.validate_terms`

**Tests cited** `TestPaymentTermsTemplate.test_duplicate_terms`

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

---

<a id="e-acc-pay-042"></a>

### E-ACC-PAY-042 · List party filter

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

When the party type filter exists, restrict it on load to keys of the boot party account type map.

**Conditions**

- When the party type filter exists, restrict it on load to keys of the boot party account type map.

**Evidence** [payment_entry_list.js L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry_list.js#L1-L13) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-043"></a>

### E-ACC-PAY-043 · Gateway form

`defaulting` · trigger `client` · applies to Payment Gateway Account · confidence high

Filter payment accounts by company. On refresh check for the payments app and lock the gateway for saved records.

**Evidence** [payment_gateway_account.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account.js#L4-L21) `<module>`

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

---

<a id="e-acc-pay-046"></a>

### E-ACC-PAY-046 · Lock order sources

`validation` · trigger `validate` · applies to Payment Order · confidence high

Check company bank, references and competing orders in that sequence. Use `payment_request` for request orders and `reference_name` otherwise. Without type or distinct nonempty keys skip source lookup. Otherwise fetch company and statuses for all keys, locking for update only at submitted status, and check every row including blank ones. Use request status or entry `payment_order_status` for the order marker.

**Conditions**

- Use `payment_request` for request orders and `reference_name` otherwise.
- Without type or distinct nonempty keys skip source lookup.
- Otherwise fetch company and statuses for all keys, locking for update only at submitted status, and check every row including blank ones.

**Steps**

1. Check company bank, references and competing orders in that sequence.
2. Use `payment_request` for request orders and `reference_name` otherwise.
3. Without type or distinct nonempty keys skip source lookup.
4. Otherwise fetch company and statuses for all keys, locking for update only at submitted status, and check every row including blank ones.
5. Use request status or entry `payment_order_status` for the order marker.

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

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-053"></a>

### E-ACC-PAY-053 · Company bank assignment

`validation` · trigger `called-by:PaymentOrder.validate` · applies to Payment Order · confidence high

For an enabled bank account supplied on the order, the validator requires a company account owned by the order company. It refuses other accounts and identifies the required company. On success it copies the bank and ledger to the order.

**Conditions**

- The order supplies a company bank account and the lookup has returned an enabled record.
- For an enabled bank account supplied on the order, the validator requires a company account owned by the order company.

**Steps**

1. For an enabled bank account supplied on the order, the validator requires a company account owned by the order company.
2. It refuses other accounts and identifies the required company.
3. On success it copies the bank and ledger to the order.

**Refused when**

- Reject a noncompany account or one owned elsewhere and identify the required company.

**Evidence** [payment_order.py L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L147-L155) `PaymentOrder.validate_company_bank_account`; [payment_order.py L134–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L134-L144) `PaymentOrder.validate_company_bank_account`

---

<a id="e-acc-pay-054"></a>

### E-ACC-PAY-054 · Reserve on submit

`state` · trigger `on_submit` · applies to Payment Order · confidence high

For request orders mark the distinct referenced requests Payment Ordered in bulk if present. For other orders set each source `payment_order_status` to Payment Ordered.

**Conditions**

- For request orders mark the distinct referenced requests Payment Ordered in bulk if present.

**Evidence** [payment_order.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L157-L158) `PaymentOrder.on_submit`; [payment_order.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L163-L173) `PaymentOrder.update_payment_status`; [payment_order.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L193-L197) `set_payment_requests_as_ordered`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

---

<a id="e-acc-pay-055"></a>

### E-ACC-PAY-055 · Release on cancellation

`state` · trigger `on_cancel` · applies to Payment Order · confidence high

For request orders retrieve total requested per source and bulk reset each status using current outstanding, requested total and request outstanding precision. For other orders set each source order marker to Initiated.

**Evidence** [payment_order.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L160-L161) `PaymentOrder.on_cancel`; [payment_order.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L163-L173) `PaymentOrder.update_payment_status`; [payment_order.py L175–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L175-L190) `PaymentOrder.reset_payment_request_status`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

---

<a id="e-acc-pay-056"></a>

### E-ACC-PAY-056 · Authorize order children

`permission` · trigger `called-by:get_mop_query,get_supplier_query` · applies to Payment Order · confidence high

Return nothing for a missing or nonexistent parent. Check select permission for select-only users and read otherwise. Deny access if the user lacks that permission on this order.

**Conditions**

- Check select permission for select-only users and read otherwise.
- Deny access if the user lacks that permission on this order.

**Steps**

1. Return nothing for a missing or nonexistent parent.
2. Check select permission for select-only users and read otherwise.
3. Deny access if the user lacks that permission on this order.

**Refused when**

- When the user lacks the applicable select or read permission on this order, the lookup reports an access denial.

**Evidence** [payment_order.py L200–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L200-L212) `_readable_payment_order`

---

<a id="e-acc-pay-057"></a>

### E-ACC-PAY-057 · Search order modes

`integration` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.get_mop_query` · applies to Payment Order · confidence high

Without an authorized parent return an empty list. Return a page from the supplied offset and length of its child modes containing the search pattern, without sorting or deduplication. The search puts the input between percent signs without escaping SQL pattern wildcards. Duplicate values can recur.

**Conditions**

- Without an authorized parent return an empty list.
- Return a page from the supplied offset and length of its child modes containing the search pattern, without sorting or deduplication.

**Evidence** [payment_order.py L217–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L217-L229) `get_mop_query`

---

<a id="e-acc-pay-058"></a>

### E-ACC-PAY-058 · Search unpaid suppliers

`integration` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.get_supplier_query` · applies to Payment Order · confidence high

Without an authorized parent return an empty list. Page matching supplier substrings at the requested offset and length without sorting, including only children without `payment_reference`. The search puts the input between percent signs without escaping SQL pattern wildcards. Duplicate values can recur.

**Conditions**

- Without an authorized parent return an empty list.
- Page matching supplier substrings at the requested offset and length without sorting, including only children without `payment_reference`.

**Evidence** [payment_order.py L234–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L234-L250) `get_supplier_query`

---

<a id="e-acc-pay-059"></a>

### E-ACC-PAY-059 · Start supplier journal

`permission` · trigger `api:erpnext.accounts.doctype.payment_order.payment_order.make_payment_records` · applies to Payment Order · confidence high

Accept POST, load the order by name and check document permission before starting a journal for the supplier and optional mode. Deny access if the document permission check fails.

**Conditions**

- Accept POST, load the order by name and check document permission before starting a journal for the supplier and optional mode.
- Deny access if the document permission check fails.

**Refused when**

- Deny access if the document permission check fails.

**Evidence** [payment_order.py L254–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L254-L257) `make_payment_records`; [payment_order.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L253-L254) `<module>`

---

<a id="e-acc-pay-060"></a>

### E-ACC-PAY-060 · Claim unpaid rows

`validation` · trigger `called-by:make_journal_entry` · applies to Payment Order · confidence high

Select matching supplier rows with no payment reference and matching mode if supplied. Lock their database records and drop rows now carrying a payment reference. Missing keys survive the second check. If none remain, stop and report that journals already exist for that supplier.

**Conditions**

- Select matching supplier rows with no payment reference and matching mode if supplied.
- If none remain, stop and report that journals already exist for that supplier.

**Steps**

1. Select matching supplier rows with no payment reference and matching mode if supplied.
2. Lock their database records and drop rows now carrying a payment reference.
3. Missing keys survive the second check.
4. If none remain, stop and report that journals already exist for that supplier.

**Refused when**

- If none remain, stop and report that journals already exist for that supplier.

**Evidence** [payment_order.py L294–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L294-L316) `get_unpaid_rows`

**Tests cited** `TestPaymentOrder.test_journal_entry_skips_rows_claimed_after_payment_order_was_loaded`

**Audit** round 1: faithful, then none-needed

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

The supplier journal debits the supplier account once per unpaid row in account currency, retaining the underlying reference type and name. It credits the order ledger once for their sum in account currency. The service saves the draft with mandatory checks bypassed, records its name on the selected order rows and announces the journal. The draft remains unsubmitted.

**Conditions**

- It credits the order ledger once for their sum in account currency.
- The service saves the draft with mandatory checks bypassed, records its name on the selected order rows and announces the journal.

**Steps**

1. The supplier journal debits the supplier account once per unpaid row in account currency, retaining the underlying reference type and name.
2. It credits the order ledger once for their sum in account currency.
3. The service saves the draft with mandatory checks bypassed, records its name on the selected order rows and announces the journal.
4. The draft remains unsubmitted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier ledger | Order account | Each row amount in account currency against their sum | Journal lifecycle handles reversal |

**Evidence** [payment_order.py L273–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L273-L291) `make_journal_entry`; [payment_order.py L319–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L319-L323) `set_payment_reference`; [payment_order.py L260–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L260-L272) `make_journal_entry`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`, `TestPaymentOrder.test_partial_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-063"></a>

### E-ACC-PAY-063 · Order journal synchronization

`state` · trigger `called-by:JournalEntry.update_payment_order_requests` · applies to Payment Order · confidence high

Without a payment order do nothing. Otherwise update requests from journal allocations with the cancellation flag. On cancellation additionally mark affected requests ordered again and clear payment references matching both this order and journal.

**Conditions**

- Without a payment order do nothing.
- Otherwise update requests from journal allocations with the cancellation flag.

**Steps**

1. Without a payment order do nothing.
2. Otherwise update requests from journal allocations with the cancellation flag.
3. On cancellation additionally mark affected requests ordered again and clear payment references matching both this order and journal.

**Evidence** [payment_order.py L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L336-L345) `update_payment_requests_from_journal_entry`; [payment_order.py L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L333) `clear_payment_reference`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-064"></a>

### E-ACC-PAY-064 · Apply partial journal debits

`calculation` · trigger `called-by:update_payment_requests_from_journal_entry` · applies to Payment Order · confidence high

Sum account currency debits by complete reference type and name. Walk this order’s rows linked to this journal and a request in index order. Take the lesser of row amount and remaining debit for its key, subtract it from that pool and emit only positive allocations against the request. The query also requires Payment Order as parent type. Missing amounts become zero. Even a negative minimum changes the pool before the positive allocation test.

**Conditions**

- Take the lesser of row amount and remaining debit for its key, subtract it from that pool and emit only positive allocations against the request.

**Steps**

1. Sum account currency debits by complete reference type and name.
2. Walk this order’s rows linked to this journal and a request in index order.
3. Take the lesser of row amount and remaining debit for its key, subtract it from that pool and emit only positive allocations against the request.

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

**Evidence** [payment_order.js L25–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L25-L45) `<module>`; [payment_order.js L54–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L54-L115) `<module>`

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

**Audit** round 1: faithful, then none-needed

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

**Evidence** [process_payment_reconciliation.py L44–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L44-L46) `ProcessPaymentReconciliation.validate`; [process_payment_reconciliation.py L48–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L48-L55) `ProcessPaymentReconciliation.validate_receivable_payable_account`

**Tests cited** `TestProcessPaymentReconciliation.test_receivable_account_must_belong_to_company`

---

<a id="e-acc-pay-070"></a>

### E-ACC-PAY-070 · Process liquidity ledger

`validation` · trigger `called-by:ProcessPaymentReconciliation.validate` · applies to Process Payment Reconciliation · confidence high

Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Conditions**

- Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Refused when**

- Reject a supplied bank or cash account whose stored company differs and tell the user which account fails ownership.

**Evidence** [process_payment_reconciliation.py L57–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L57-L64) `ProcessPaymentReconciliation.validate_bank_cash_account`

**Tests cited** `TestProcessPaymentReconciliation.test_bank_cash_account_must_belong_to_company`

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

**Tests cited** `TestProcessPaymentReconciliation.test_submit_sets_status_to_queued`

---

<a id="e-acc-pay-073"></a>

### E-ACC-PAY-073 · Cancel processing

`state` · trigger `on_cancel` · applies to Process Payment Reconciliation · confidence high

Set the process to Cancelled and set a found log for that process to Cancelled too. No worker is stopped explicitly here.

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

Load the reconciliation singleton and overwrite company, party type and party, party and advance ledgers, bank or cash ledger, cost center and both invoice and payment date bounds from the process. Set both selection limits to 1000.

**Conditions**

- The worker constructs the matching session using the supplied process.

**Evidence** [process_payment_reconciliation.py L101–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L101-L124) `get_pr_instance`

**Tests cited** `TestProcessPaymentReconciliation.test_get_pr_instance_copies_filters_and_caps_limits`, `TestProcessPaymentReconciliation.test_get_pr_instance_copies_bank_cash_and_cost_center`

---

<a id="e-acc-pay-076"></a>

### E-ACC-PAY-076 · Job identity

`automation` · trigger `called-by:fetch_and_allocate,reconcile,reconcile_based_on_filters,trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

Consider a job active when its exact name occurs in the job names reported for the current site.

**Conditions**

- Consider a job active when its exact name occurs in the job names reported for the current site.

**Evidence** [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`

**Tests cited** `TestProcessPaymentReconciliation.test_job_status_without_system_manager`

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

**Evidence** [process_payment_reconciliation.py L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L132-L138) `pause_job_for_doc`

---

<a id="e-acc-pay-078"></a>

### E-ACC-PAY-078 · Start authorization

`permission` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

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

**Evidence** [process_payment_reconciliation.py L142–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L159) `trigger_job_for_doc`; [process_payment_reconciliation.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L141-L142) `<module>`

---

<a id="e-acc-pay-079"></a>

### E-ACC-PAY-079 · Dispatch or resume

`automation` · trigger `api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

With an active scheduler, change Queued to Running or change Paused and its existing log to Running. Other states do nothing. Unless the process start job already exists, queue asynchronous filter processing on the long queue after commit for a fresh start and immediately for a resume. An inactive scheduler displays a warning and starts nothing. The named process requires write permission or access is denied. The name must be present, write access granted and automatic reconciliation enabled as in [E-ACC-PAY-078](/kb/rules/e-acc-pay-1/#e-acc-pay-078). The status changes precede the job check, even if no new job starts.

**Conditions**

- With an active scheduler, change Queued to Running or change Paused and its existing log to Running.
- Unless the process start job already exists, queue asynchronous filter processing on the long queue after commit for a fresh start and immediately for a resume.
- The named process requires write permission or access is denied.

**Steps**

1. With an active scheduler, change Queued to Running or change Paused and its existing log to Running.
2. Other states do nothing.
3. Unless the process start job already exists, queue asynchronous filter processing on the long queue after commit for a fresh start and immediately for a resume.
4. An inactive scheduler displays a warning and starts nothing.
5. The named process requires write permission or access is denied.

**Refused when**

- The named process requires write permission or access is denied.

**Evidence** [process_payment_reconciliation.py L142–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L149) `trigger_job_for_doc`; [process_payment_reconciliation.py L160–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L160-L191) `trigger_job_for_doc`; [process_payment_reconciliation.py L146–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L146-L151) `trigger_job_for_doc`

---

<a id="e-acc-pay-080"></a>

### E-ACC-PAY-080 · Cron registration

`automation` · trigger `scheduler:configured minutes` · applies to Process Payment Reconciliation · confidence high

Serialize registration by locking the Scheduler Event metadata. Find or insert the process event by method and target, then update or create a logged, enabled cron job by method ignoring permissions. Step the minute field from zero by the argument, default 15, falling back for false values to Accounts Settings `auto_reconciliation_job_trigger` then 15. Disabled `auto_reconcile_payments` warns and skips dispatch.

**Conditions**

- Disabled `auto_reconcile_payments` warns and skips dispatch.

**Steps**

1. Serialize registration by locking the Scheduler Event metadata.
2. Find or insert the process event by method and target, then update or create a logged, enabled cron job by method ignoring permissions.
3. Step the minute field from zero by the argument, default 15, falling back for false values to Accounts Settings `auto_reconciliation_job_trigger` then 15.
4. Disabled `auto_reconcile_payments` warns and skips dispatch.

**Settings**

- Accounts Settings `auto_reconciliation_job_trigger` controls minute spacing.

**Evidence** [process_payment_reconciliation.py L194–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L206) `trigger_reconciliation_for_queued_docs`; [utils.py L2857–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2900) `sync_auto_reconcile_config`

---

<a id="e-acc-pay-081"></a>

### E-ACC-PAY-081 · Queue sampling

`automation` · trigger `scheduler:configured minutes` · applies to Process Payment Reconciliation · confidence high

When automatic reconciliation and scheduling are active, the dispatcher scans submitted Queued processes from newest to oldest. It takes the first process for each combination of company, party type, party, party ledger and advance ledger, treating missing key values as blank. It stops at `reconciliation_queue_size` or five if that value is false and triggers each selected name. Inactive scheduling or disabled automation produces a warning and no dispatch. Only exact equality to the queue size ends collection early. Each selected process still goes through the write and setting checks of [E-ACC-PAY-078](/kb/rules/e-acc-pay-1/#e-acc-pay-078).

**Conditions**

- Accounts Settings must allow automatic reconciliation for the scheduled dispatcher to select jobs.
- When automatic reconciliation and scheduling are active, the dispatcher scans submitted Queued processes from newest to oldest.
- It takes the first process for each combination of company, party type, party, party ledger and advance ledger, treating missing key values as blank.
- It stops at `reconciliation_queue_size` or five if that value is false and triggers each selected name.

**Steps**

1. When automatic reconciliation and scheduling are active, the dispatcher scans submitted Queued processes from newest to oldest.
2. It takes the first process for each combination of company, party type, party, party ledger and advance ledger, treating missing key values as blank.
3. It stops at `reconciliation_queue_size` or five if that value is false and triggers each selected name.
4. Inactive scheduling or disabled automation produces a warning and no dispatch.

**Settings**

- Accounts Settings `reconciliation_queue_size` limits distinct groups.

**Evidence** [process_payment_reconciliation.py L208–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L208-L240) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L223–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L223-L224) `trigger_reconciliation_for_queued_docs.get_filters_as_tuple`; [process_payment_reconciliation.py L194–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L206) `trigger_reconciliation_for_queued_docs`

---

<a id="e-acc-pay-082"></a>

### E-ACC-PAY-082 · Prepare allocation

`automation` · trigger `called-by:trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

Given a process, create a Running log bypassing permissions if absent. For new or unallocated logs enqueue asynchronous fetch and allocation after commit on the long queue with timeout 3600 unless already running. The existing-log job name uses two underscores after the process prefix instead of one.

**Conditions**

- Given a process, create a Running log bypassing permissions if absent.
- For new or unallocated logs enqueue asynchronous fetch and allocation after commit on the long queue with timeout 3600 unless already running.
- The existing-log job name uses two underscores after the process prefix instead of one.

**Steps**

1. Given a process, create a Running log bypassing permissions if absent.
2. For new or unallocated logs enqueue asynchronous fetch and allocation after commit on the long queue with timeout 3600 unless already running.
3. The existing-log job name uses two underscores after the process prefix instead of one.

**Evidence** [process_payment_reconciliation.py L243–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L243-L286) `reconcile_based_on_filters`

---

<a id="e-acc-pay-083"></a>

### E-ACC-PAY-083 · Resume allocation

`automation` · trigger `called-by:trigger_job_for_doc` · applies to Process Payment Reconciliation · confidence high

For an allocated but unreconciled log name the reconciliation job by process and first and last pending batch indices, omitting indices for no rows. Unless active, enqueue asynchronously after commit on the long queue with timeout 3600. A reconciled log marks its process Completed.

**Conditions**

- Unless active, enqueue asynchronously after commit on the long queue with timeout 3600.

**Steps**

1. For an allocated but unreconciled log name the reconciliation job by process and first and last pending batch indices, omitting indices for no rows.
2. Unless active, enqueue asynchronously after commit on the long queue with timeout 3600.
3. A reconciled log marks its process Completed.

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

Only for a supplied process with an existing unallocated log, load filters and outstanding entries. If both sides have rows, allocate them and append each result under the log with cleared name and false reconciliation flag. Even with no pairs mark allocated, count all children, zero the processed count and save bypassing permissions.

**Conditions**

- Only for a supplied process with an existing unallocated log, load filters and outstanding entries.
- If both sides have rows, allocate them and append each result under the log with cleared name and false reconciliation flag.
- Even with no pairs mark allocated, count all children, zero the processed count and save bypassing permissions.

**Steps**

1. Only for a supplied process with an existing unallocated log, load filters and outstanding entries.
2. If both sides have rows, allocate them and append each result under the log with cleared name and false reconciliation flag.
3. Even with no pairs mark allocated, count all children, zero the processed count and save bypassing permissions.

**Evidence** [process_payment_reconciliation.py L337–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L337-L371) `fetch_and_allocate`

---

<a id="e-acc-pay-086"></a>

### E-ACC-PAY-086 · Start first batch

`automation` · trigger `called-by:reconcile_based_on_filters` · applies to Process Payment Reconciliation · confidence high

Name the job using the first and last indices of the next allocation group when present, otherwise use a process-wide reconciliation name. Unless already running, enqueue asynchronous reconciliation after commit on the long queue with timeout 3600. This step follows the allocation log save and also runs for an empty plan.

**Conditions**

- Name the job using the first and last indices of the next allocation group when present, otherwise use a process-wide reconciliation name.
- Unless already running, enqueue asynchronous reconciliation after commit on the long queue with timeout 3600.

**Evidence** [process_payment_reconciliation.py L373–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L373-L391) `fetch_and_allocate`; [process_payment_reconciliation.py L342–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L342-L346) `fetch_and_allocate`; [process_payment_reconciliation.py L368–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L368-L371) `fetch_and_allocate`

---

<a id="e-acc-pay-087"></a>

### E-ACC-PAY-087 · Recheck worker balances

`automation` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

With process and log and unequal processed and total counts, append the next batch to a configured reconciliation instance. Reload payments and invoices for the explicit invoice keys and validate before reconciling, passing the currency mismatch result as the skip flag. For a Payment Entry reload it, bypass submitted-edit validation, fill missing details only for batch references and save. Only the invoice lookup receives the explicit voucher list. Payment lookup uses the ordinary process filters. There is no status gate at batch entry.

**Conditions**

- With process and log and unequal processed and total counts, append the next batch to a configured reconciliation instance.
- Reload payments and invoices for the explicit invoice keys and validate before reconciling, passing the currency mismatch result as the skip flag.
- For a Payment Entry reload it, bypass submitted-edit validation, fill missing details only for batch references and save.

**Steps**

1. With process and log and unequal processed and total counts, append the next batch to a configured reconciliation instance.
2. Reload payments and invoices for the explicit invoice keys and validate before reconciling, passing the currency mismatch result as the skip flag.
3. For a Payment Entry reload it, bypass submitted-edit validation, fill missing details only for batch references and save.

**Evidence** [process_payment_reconciliation.py L394–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L394-L438) `reconcile`; [process_payment_reconciliation.py L394–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L394-L408) `reconcile`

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

On any batch exception roll back, then write a contextual traceback if available to log and process. Mark both Partially Reconciled when prior counts are both nonzero and processed is below total, otherwise Failed.

**Conditions**

- On any batch exception roll back, then write a contextual traceback if available to log and process.
- Mark both Partially Reconciled when prior counts are both nonzero and processed is below total, otherwise Failed.

**Evidence** [process_payment_reconciliation.py L454–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L454-L485) `reconcile`

**Tests cited** `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`

---

<a id="e-acc-pay-090"></a>

### E-ACC-PAY-090 · Worker continuation

`automation` · trigger `called-by:fetch_and_allocate,reconcile_based_on_filters,reconcile` · applies to Process Payment Reconciliation · confidence high

Equal initial counts, including zero, mark the log Reconciled with its flag true and the process Completed. Otherwise the finalizer still compares the original counts. Unless Paused it schedules the next indexed or empty reconciliation batch asynchronously after commit on the long queue with timeout 3600 if that job is absent. Failure and cancellation alone do not suppress continuation. The next invocation reads the new count.

**Conditions**

- Equal initial counts, including zero, mark the log Reconciled with its flag true and the process Completed.
- Otherwise the finalizer still compares the original counts.
- Unless Paused it schedules the next indexed or empty reconciliation batch asynchronously after commit on the long queue with timeout 3600 if that job is absent.

**Steps**

1. Equal initial counts, including zero, mark the log Reconciled with its flag true and the process Completed.
2. Otherwise the finalizer still compares the original counts.
3. Unless Paused it schedules the next indexed or empty reconciliation batch asynchronously after commit on the long queue with timeout 3600 if that job is absent.

**Porting notes**

- Failure and cancellation do not suppress this continuation. A currently running name can also prevent retry.

**Evidence** [process_payment_reconciliation.py L486–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L486-L514) `reconcile`; [process_payment_reconciliation.py L394–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L394-L407) `reconcile`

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

Decode string filters as JSON. With filters return a submitted Running or Paused process matching company, party type, party and party ledger. Without filters seek only submitted Running work. Return no name if absent.

**Conditions**

- With filters return a submitted Running or Paused process matching company, party type, party and party ledger.
- Without filters seek only submitted Running work.
- Return no name if absent.

**Steps**

1. Decode string filters as JSON.
2. With filters return a submitted Running or Paused process matching company, party type, party and party ledger.
3. Without filters seek only submitted Running work.
4. Return no name if absent.

**Evidence** [process_payment_reconciliation.py L549–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L549-L571) `is_any_doc_running`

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

**Audit** round 1: incomplete, then corrected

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

**Formula**

For nonzero reconciled entries use 100 times reconciled entries divided by total allocations.

**Evidence** [process_payment_reconciliation_log.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation_log/process_payment_reconciliation_log.js#L4-L16) `<module>`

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

Reject a voucher type other than Payment Entry or Journal Entry and list those choices. Otherwise proceed to voucher permissions.

**Conditions**

- Reject a voucher type other than Payment Entry or Journal Entry and list those choices.
- Otherwise proceed to voucher permissions.

**Refused when**

- Reject a voucher type other than Payment Entry or Journal Entry and list those choices.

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

Before submission index live links by reference type and name with later duplicates winning. Reject a selected row absent from the lookup and identify the unlinked pair and row. For matches overwrite account, party type, party, allocation and account currency even if fetched values are missing.

**Conditions**

- Before submission index live links by reference type and name with later duplicates winning.
- Reject a selected row absent from the lookup and identify the unlinked pair and row.
- For matches overwrite account, party type, party, allocation and account currency even if fetched values are missing.

**Steps**

1. Before submission index live links by reference type and name with later duplicates winning.
2. Reject a selected row absent from the lookup and identify the unlinked pair and row.
3. For matches overwrite account, party type, party, allocation and account currency even if fetched values are missing.

**Refused when**

- Reject a selected row absent from the lookup and identify the unlinked pair and row.

**Evidence** [unreconcile_payment.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L61-L62) `UnreconcilePayment.before_submit`; [unreconcile_payment.py L64–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L64-L80) `UnreconcilePayment.set_allocations_from_ledger`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-103"></a>

### E-ACC-PAY-103 · Read allocations

`integration` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.UnreconcilePayment.get_allocations_from_payment` · applies to Unreconcile Payment · confidence high

Fetch linked payments using this company and voucher identity. The reference population helper appends every result without clearing earlier rows.

**Conditions**

- The reference population helper appends every result without clearing earlier rows.

**Evidence** [unreconcile_payment.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L83-L88) `UnreconcilePayment.get_allocations_from_payment`; [unreconcile_payment.py L90–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L90-L94) `UnreconcilePayment.add_references`

---

<a id="e-acc-pay-104"></a>

### E-ACC-PAY-104 · Submit unlink

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

Handle legacy return exchange cancellation first. For each allocation load its target, unlink it for the specified voucher number, cancel linked exchange journals for the pair and refresh outstanding by target, account and party including schedule updates. Mark the child unlinked in storage.

**Steps**

1. Handle legacy return exchange cancellation first.
2. For each allocation load its target, unlink it for the specified voucher number, cancel linked exchange journals for the pair and refresh outstanding by target, account and party including schedule updates.
3. Mark the child unlinked in storage.

**Evidence** [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`, `TestUnreconcilePayment.test_03_unreconciliation_on_multi_currency_invoice`, `TestUnreconcilePayment.test_04_unreconciliation_on_multi_currency_invoice`, `TestUnreconcilePayment.test_05_unreconcile_order`, `TestUnreconcilePayment.test_unreconcile_advance_from_journal_entry`

---

<a id="e-acc-pay-105"></a>

### E-ACC-PAY-105 · Legacy eligibility

`validation` · trigger `called-by:UnreconcilePayment.on_submit` · applies to Unreconcile Payment · confidence high

Proceed only for a submitted system-generated Journal Entry of type Credit Note or Debit Note with exactly two rows. Require journal write access. Exactly one row must name a return sales or purchase invoice and the selection must include it. Use the other row as invoice and proceed to uniqueness checks only with legacy candidates. Deny the operation if journal write access fails.

**Conditions**

- Proceed only for a submitted system-generated Journal Entry of type Credit Note or Debit Note with exactly two rows.
- Require journal write access.
- Exactly one row must name a return sales or purchase invoice and the selection must include it.
- Use the other row as invoice and proceed to uniqueness checks only with legacy candidates.
- Deny the operation if journal write access fails.

**Steps**

1. Proceed only for a submitted system-generated Journal Entry of type Credit Note or Debit Note with exactly two rows.
2. Require journal write access.
3. Exactly one row must name a return sales or purchase invoice and the selection must include it.
4. Use the other row as invoice and proceed to uniqueness checks only with legacy candidates.
5. Deny the operation if journal write access fails.

**Refused when**

- Deny the operation if journal write access fails.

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

**Audit** round 1: faithful, then none-needed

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

For a supplied company and non-invoice voucher identity group linked payment ledger rows from that number against other numbers by target number. Return target identity, company, account, party and account currency with absolute net amounts including zero and append advances. Missing input yields no rows. Refuse access without permission on the named voucher. The source type is not a filter and the query sets neither ordering nor a limit.

**Conditions**

- Return target identity, company, account, party and account currency with absolute net amounts including zero and append advances.
- Refuse access without permission on the named voucher.

**Steps**

1. For a supplied company and non-invoice voucher identity group linked payment ledger rows from that number against other numbers by target number.
2. Return target identity, company, account, party and account currency with absolute net amounts including zero and append advances.
3. Missing input yields no rows.
4. Refuse access without permission on the named voucher.

**Refused when**

- Refuse access without permission on the named voucher.

**Formula**

Allocated = absolute value of summed account currency amounts.

**Evidence** [unreconcile_payment.py L292–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L292-L301) `get_linked_payments_for_doc`; [unreconcile_payment.py L328–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L328-L358) `get_linked_payments_for_doc`

**Tests cited** `TestUnreconcilePayment.test_05_unreconcile_order`

---

<a id="e-acc-pay-112"></a>

### E-ACC-PAY-112 · Advance links

`calculation` · trigger `called-by:get_linked_payments_for_doc` · applies to Unreconcile Payment · confidence high

Group linked Submit advances for the company and voucher number by target number without filtering source type. Return only positive absolute totals with target identity, company and currency without an account field. The result supplies currency under the advance field rather than the account currency key, so [E-ACC-PAY-102](/kb/rules/e-acc-pay-1/#e-acc-pay-102) may write a missing account currency.

**Conditions**

- Group linked Submit advances for the company and voucher number by target number without filtering source type.
- Return only positive absolute totals with target identity, company and currency without an account field.

**Formula**

Allocated = absolute value of summed advance amounts.

**Evidence** [unreconcile_payment.py L361–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L361-L383) `get_linked_advances`; [unreconcile_payment.py L79–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L79-L80) `UnreconcilePayment.set_allocations_from_ledger`

**Tests cited** `TestUnreconcilePayment.test_06_unreconcile_advance_from_payment_entry`

---

<a id="e-acc-pay-113"></a>

### E-ACC-PAY-113 · Selection preflight

`permission` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.create_unreconcile_doc_for_selection` · applies to Unreconcile Payment · confidence high

For nonempty POST selections decode JSON strings and validate every row before creation. Reject types outside Payment Entry and Journal Entry and list supported choices. Refuse a blank stringified voucher number or missing write permission with an access denial.

**Conditions**

- For nonempty POST selections decode JSON strings and validate every row before creation.
- Reject types outside Payment Entry and Journal Entry and list supported choices.
- Refuse a blank stringified voucher number or missing write permission with an access denial.

**Steps**

1. For nonempty POST selections decode JSON strings and validate every row before creation.
2. Reject types outside Payment Entry and Journal Entry and list supported choices.
3. Refuse a blank stringified voucher number or missing write permission with an access denial.

**Refused when**

- Reject types outside Payment Entry and Journal Entry and list supported choices.
- Refuse a blank stringified voucher number or missing write permission with an access denial.

**Evidence** [unreconcile_payment.py L387–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L387-L399) `create_unreconcile_doc_for_selection`; [unreconcile_payment.py L386–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L386-L387) `<module>`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`

**Tests cited** `TestUnreconcilePayment.test_create_unreconcile_doc_for_selection_respects_user_permission`

---

<a id="e-acc-pay-114"></a>

### E-ACC-PAY-114 · Selection submission

`state` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.create_unreconcile_doc_for_selection` · applies to Unreconcile Payment · confidence high

Create one unlink document per selection with its company and source identity. Populate live allocations and retain only exact target type and number matches. Save and submit even if filtering leaves no rows.

**Conditions**

- Create one unlink document per selection with its company and source identity.
- Populate live allocations and retain only exact target type and number matches.
- Save and submit even if filtering leaves no rows.

**Steps**

1. Create one unlink document per selection with its company and source identity.
2. Populate live allocations and retain only exact target type and number matches.
3. Save and submit even if filtering leaves no rows.

**Evidence** [unreconcile_payment.py L401–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L401-L415) `create_unreconcile_doc_for_selection`

**Tests cited** `TestUnreconcilePayment.test_create_unreconcile_doc_for_selection_respects_user_permission`

---

<a id="e-acc-pay-115"></a>

### E-ACC-PAY-115 · Unlink form

`defaulting` · trigger `client` · applies to Unreconcile Payment · confidence high

On refresh restrict types to Payment Entry and Journal Entry and names to submitted company vouchers. The allocations action clears the grid before querying and appends each returned row.

**Conditions**

- The allocations action clears the grid before querying and appends each returned row.

**Evidence** [unreconcile_payment.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.js#L4-L39) `<module>`

---

<a id="e-acc-pay-116"></a>

### E-ACC-PAY-116 · Transient reconciliation

`defaulting` · trigger `called-by:PaymentReconciliation.__init__,PaymentReconciliation.load_from_db` · applies to Payment Reconciliation · confidence high

After superclass construction initialize empty common, dimension and date filters and load dimensions including cost center and project. Loading creates blank party, company, accounts, dates, names, cost center and amount bounds with both limits 50. Save, insert, update and delete do nothing. Loading also resets the modification timestamp to null for document calls. Only enabled dimensions are loaded before appending cost center and project. The list, count and statistics methods return no result.

**Conditions**

- The constructor initializes filters after its superclass call. Loading resets the transient data. Persistence operations are stubs.

**Steps**

1. Initialize empty common, dimension and date filters and load dimensions including cost center and project.
2. Loading creates blank party, company, accounts, dates, names, cost center and amount bounds with both limits 50.
3. Save, insert, update and delete do nothing.

**Evidence** [payment_reconciliation.py L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L72-L77) `PaymentReconciliation.__init__`; [payment_reconciliation.py L83–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L83-L109) `PaymentReconciliation.load_from_db`; [payment_reconciliation.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L111-L112) `PaymentReconciliation.save`; [payment_reconciliation.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L126-L127) `PaymentReconciliation.db_insert`; [payment_reconciliation.py L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L129-L130) `PaymentReconciliation.db_update`; [payment_reconciliation.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L132-L133) `PaymentReconciliation.delete`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`; [payment_reconciliation.py L114–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L114-L124) `PaymentReconciliation`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-pay-117"></a>

### E-ACC-PAY-117 · Selection limits

`validation` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Validate payment then invoice limits before loading payments then invoices. Ignore false values and replace other inputs by integer conversion. Reject a converted negative limit and identify which limit needs a nonnegative integer. On conversion type or value failure report the same requirement for that field.

**Conditions**

- Validate payment then invoice limits before loading payments then invoices.
- Reject a converted negative limit and identify which limit needs a nonnegative integer.

**Steps**

1. Validate payment then invoice limits before loading payments then invoices.
2. Ignore false values and replace other inputs by integer conversion.
3. Reject a converted negative limit and identify which limit needs a nonnegative integer.
4. On conversion type or value failure report the same requirement for that field.

**Refused when**

- Reject a converted negative limit and identify which limit needs a nonnegative integer.
- On conversion type or value failure report the same requirement for that field.

**Evidence** [payment_reconciliation.py L136–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L136-L139) `PaymentReconciliation.get_unreconciled_entries`; [payment_reconciliation.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L141-L150) `PaymentReconciliation.validate_limits`

**Tests cited** `TestPaymentReconciliation.test_payment_reconciliation_limits_validation`

---

<a id="e-acc-pay-118"></a>

### E-ACC-PAY-118 · Payment priority

`defaulting` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Check mandatory filters, concatenate payment entries then journals then return notes only for Customer or Supplier. Apply a truthy payment limit before sorting ascending by posting date with today for missing dates. Replace the payment grid and overwrite each advance indicator from `book_advance_payments_in_separate_party_account`.

**Conditions**

- Check mandatory filters, concatenate payment entries then journals then return notes only for Customer or Supplier.
- Apply a truthy payment limit before sorting ascending by posting date with today for missing dates.

**Steps**

1. Check mandatory filters, concatenate payment entries then journals then return notes only for Customer or Supplier.
2. Apply a truthy payment limit before sorting ascending by posting date with today for missing dates.
3. Replace the payment grid and overwrite each advance indicator from `book_advance_payments_in_separate_party_account`.

**Evidence** [payment_reconciliation.py L152–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L172) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L376–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L376-L382) `PaymentReconciliation.add_payment_entries`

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
