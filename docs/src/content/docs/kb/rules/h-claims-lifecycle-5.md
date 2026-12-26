---
title: "H-CLAIMS-LIFECYCLE: rules 481 to 600"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 5 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-481"></a>

### H-CLAIMS-LIFECYCLE-481 · Expense Claim · Total Exchange Gain/Loss

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `total_exchange_gain_loss` uses company default currency and is read-only. Show it when `total_exchange_gain_loss` is set.

**Conditions**

- Show it when `total_exchange_gain_loss` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L499–506](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L499-L506) `<module>`

---

<a id="h-claims-lifecycle-482"></a>

### H-CLAIMS-LIFECYCLE-482 · Expense Claim Account · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Account · confidence high

Expense Claim Account is defined as a child table. Default ordering is by `creation` descending.

**Evidence** [expense_claim_account.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.py#L8-L8) `<module>`; [expense_claim_account.json L33–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.json#L33-L33) `<module>`; [expense_claim_account.json L28–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.json#L28-L28) `<module>`; [expense_claim_account.json L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.json#L37-L37) `<module>`; [expense_claim_account.json L38–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.json#L38-L38) `<module>`

---

<a id="h-claims-lifecycle-483"></a>

### H-CLAIMS-LIFECYCLE-483 · Expense Claim Account · Company and Default Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Account · confidence high

The Link field `company` links to Company. The Link field `default_account` links to Account and is required.

**Evidence** [expense_claim_account.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.py#L8-L8) `<module>`; [expense_claim_account.json L12–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_account/expense_claim_account.json#L12-L26) `<module>`

---

<a id="h-claims-lifecycle-484"></a>

### H-CLAIMS-LIFECYCLE-484 · Expense Claim Advance · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

Expense Claim Advance is defined as a child table. Default ordering is by `creation` descending.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L189–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L189-L189) `<module>`; [expense_claim_advance.json L184–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L184-L184) `<module>`; [expense_claim_advance.json L194–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L194-L194) `<module>`; [expense_claim_advance.json L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L195-L195) `<module>`

---

<a id="h-claims-lifecycle-485"></a>

### H-CLAIMS-LIFECYCLE-485 · Expense Claim Advance · Employee Advance and Posting Date

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Link field `employee_advance` links to Employee Advance and is required, excluded on copy. The Date field `posting_date` holds a calendar date and is read-only.

**Conditions**

- The Date field `posting_date` holds a calendar date and is read-only.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L27–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L27-L48) `<module>`

---

<a id="h-claims-lifecycle-486"></a>

### H-CLAIMS-LIFECYCLE-486 · Expense Claim Advance · Advance Paid and Unclaimed Amount

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `advance_paid` uses the currency specified by `currency` and is read-only. The Currency field `unclaimed_amount` uses the currency specified by `currency` and is required, read-only, excluded on copy.

**Conditions**

- The Currency field `advance_paid` uses the currency specified by `currency` and is read-only.
- The Currency field `unclaimed_amount` uses the currency specified by `currency` and is required, read-only, excluded on copy.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L49–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L49-L72) `<module>`

---

<a id="h-claims-lifecycle-487"></a>

### H-CLAIMS-LIFECYCLE-487 · Expense Claim Advance · Allocated Amount and Advance Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `allocated_amount` uses the currency specified by `currency` and is restricted to nonnegative values, excluded on copy. The Link field `advance_account` links to Account and is hidden.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L73–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L73-L93) `<module>`

---

<a id="h-claims-lifecycle-488"></a>

### H-CLAIMS-LIFECYCLE-488 · Expense Claim Advance · Returned Amount

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `return_amount` uses the currency specified by `currency` and is read-only. Show it when `return_amount` is set.

**Conditions**

- Show it when `return_amount` is set.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L98–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L98-L105) `<module>`

---

<a id="h-claims-lifecycle-489"></a>

### H-CLAIMS-LIFECYCLE-489 · Expense Claim Advance · Advance Paid (Company Currency) and Unclaimed Amount (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `base_advance_paid` uses company default currency and is read-only. The Currency field `base_unclaimed_amount` uses company default currency and is read-only, excluded on copy.

**Conditions**

- The Currency field `base_advance_paid` uses company default currency and is read-only.
- The Currency field `base_unclaimed_amount` uses company default currency and is read-only, excluded on copy.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L106–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L106-L127) `<module>`

---

<a id="h-claims-lifecycle-490"></a>

### H-CLAIMS-LIFECYCLE-490 · Expense Claim Advance · Allocated Amount (Company Currency) and Exchange Rate

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `base_allocated_amount` uses company default currency and is read-only, excluded on copy. The Float field `exchange_rate` holds a numeric value and is read-only. Its precision is 9 decimal places.

**Conditions**

- The Currency field `base_allocated_amount` uses company default currency and is read-only, excluded on copy.
- The Float field `exchange_rate` holds a numeric value and is read-only.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L128–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L128-L149) `<module>`

---

<a id="h-claims-lifecycle-491"></a>

### H-CLAIMS-LIFECYCLE-491 · Expense Claim Advance · Exchange Gain/Loss

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Currency field `exchange_gain_loss` uses company default currency and is read-only. Show it when `exchange_gain_loss` is set.

**Conditions**

- Show it when `exchange_gain_loss` is set.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L150–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L150-L157) `<module>`

---

<a id="h-claims-lifecycle-492"></a>

### H-CLAIMS-LIFECYCLE-492 · Expense Claim Advance · Payment Entry Reference and Reference Type

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Data field `payment_entry_reference` holds text or display content and is read-only, hidden, excluded on copy. The Select field `reference_type` offers a blank option, Payment Entry, Journal Entry and is read-only, excluded on copy.

**Conditions**

- The Data field `payment_entry_reference` holds text or display content and is read-only, hidden, excluded on copy.
- The Select field `reference_type` offers a blank option, Payment Entry, Journal Entry and is read-only, excluded on copy.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L158–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L158-L174) `<module>`

---

<a id="h-claims-lifecycle-493"></a>

### H-CLAIMS-LIFECYCLE-493 · Expense Claim Advance · Reference Name

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Advance · confidence high

The Dynamic Link field `reference_name` targets the type specified by `reference_type` and is read-only, excluded on copy.

**Conditions**

- The Dynamic Link field `reference_name` targets the type specified by `reference_type` and is read-only, excluded on copy.

**Evidence** [expense_claim_advance.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.py#L8-L8) `<module>`; [expense_claim_advance.json L175–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_advance/expense_claim_advance.json#L175-L182) `<module>`

---

<a id="h-claims-lifecycle-494"></a>

### H-CLAIMS-LIFECYCLE-494 · Expense Claim Detail · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

Expense Claim Detail is defined as a child table. Default ordering is by `creation` descending.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L163–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L163-L163) `<module>`; [expense_claim_detail.json L158–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L158-L158) `<module>`; [expense_claim_detail.json L167–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L167-L167) `<module>`; [expense_claim_detail.json L168–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L168-L168) `<module>`

---

<a id="h-claims-lifecycle-495"></a>

### H-CLAIMS-LIFECYCLE-495 · Expense Claim Detail · Expense Date and Expense Claim Type

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Date field `expense_date` holds a calendar date. Its default is Today. The Link field `expense_type` links to Expense Claim Type and is required.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L26–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L26-L52) `<module>`

---

<a id="h-claims-lifecycle-496"></a>

### H-CLAIMS-LIFECYCLE-496 · Expense Claim Detail · Default Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Link field `default_account` links to Account and is read-only, hidden. Show it when `expense_type` is set.

**Conditions**

- Show it when `expense_type` is set.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L53–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L53-L61) `<module>`

---

<a id="h-claims-lifecycle-497"></a>

### H-CLAIMS-LIFECYCLE-497 · Expense Claim Detail · Description and Amount

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Text Editor field `description` holds text or display content. The Currency field `amount` uses the currency specified by `currency` and is required, restricted to nonnegative values, excluded on copy.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L62–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L62-L85) `<module>`

---

<a id="h-claims-lifecycle-498"></a>

### H-CLAIMS-LIFECYCLE-498 · Expense Claim Detail · Sanctioned Amount and Cost Center

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Currency field `sanctioned_amount` uses the currency specified by `currency` and is restricted to nonnegative values. The Link field `cost_center` links to Cost Center and is allowed to change after submission.

**Conditions**

- The Link field `cost_center` links to Cost Center and is allowed to change after submission.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L90–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L90-L108) `<module>`

---

<a id="h-claims-lifecycle-499"></a>

### H-CLAIMS-LIFECYCLE-499 · Expense Claim Detail · Project and Amount (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Link field `project` links to Project and is allowed to change after submission. The Currency field `base_amount` uses company default currency and is restricted to nonnegative values.

**Conditions**

- The Link field `project` links to Project and is allowed to change after submission.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L118–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L118-L143) `<module>`

---

<a id="h-claims-lifecycle-500"></a>

### H-CLAIMS-LIFECYCLE-500 · Expense Claim Detail · Sanctioned Amount (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Detail · confidence high

The Currency field `base_sanctioned_amount` uses company default currency and is restricted to nonnegative values.

**Evidence** [expense_claim_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.py#L8-L8) `<module>`; [expense_claim_detail.json L144–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L144-L155) `<module>`

---

<a id="h-claims-lifecycle-501"></a>

### H-CLAIMS-LIFECYCLE-501 · Expense Claim Type · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Expense Claim Type · confidence high

Expense Claim Type is defined as a standalone record without submission. Use the value of `expense_type` as identifier. The definition enables import, renaming. Default ordering is by `creation` ascending.

**Conditions**

- Expense Claim Type is defined as a standalone record without submission.

**Steps**

1. Expense Claim Type is defined as a standalone record without submission.
2. Use the value of `expense_type` as identifier.
3. The definition enables import, renaming.
4. Default ordering is by `creation` ascending.

**Evidence** [expense_claim_type.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L10-L10) `<module>`; [expense_claim_type.json L55–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L55-L55) `<module>`; [expense_claim_type.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L5-L5) `<module>`; [expense_claim_type.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L3-L3) `<module>`; [expense_claim_type.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L4-L4) `<module>`; [expense_claim_type.json L80–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L80-L80) `<module>`; [expense_claim_type.json L81–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L81-L81) `<module>`

---

<a id="h-claims-lifecycle-502"></a>

### H-CLAIMS-LIFECYCLE-502 · Expense Claim Type · role grants

`permission` · trigger `called-by:DocType` · applies to Expense Claim Type · confidence high

At permission level 0 the HR Manager role receives the following rights on Expense Claim Type — create, email, print, read, report, share, write. At permission level 0 the Employee role receives the following rights on Expense Claim Type — read. At permission level 0 the HR User role receives the following rights on Expense Claim Type — create, read, write.

**Evidence** [expense_claim_type.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L10-L10) `<module>`; [expense_claim_type.json L57–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L57-L78) `<module>`

---

<a id="h-claims-lifecycle-503"></a>

### H-CLAIMS-LIFECYCLE-503 · Expense Claim Type · Expense Claim Type and Description

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Type · confidence high

The Data field `expense_type` holds text or display content and is required, unique. The Small Text field `description` holds text or display content.

**Evidence** [expense_claim_type.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L10-L10) `<module>`; [expense_claim_type.json L18–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L18-L35) `<module>`

---

<a id="h-claims-lifecycle-504"></a>

### H-CLAIMS-LIFECYCLE-504 · Expense Claim Type · Accounts and Deferred Expense Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim Type · confidence high

The Table field `accounts` contains Expense Claim Account. The Check field `deferred_expense_account` holds a boolean choice. Its default is 0.

**Evidence** [expense_claim_type.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L10-L10) `<module>`; [expense_claim_type.json L36–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L36-L47) `<module>`

---

<a id="h-claims-lifecycle-505"></a>

### H-CLAIMS-LIFECYCLE-505 · Expense Taxes and Charges · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

Expense Taxes and Charges is defined as a child table. Use a random hash as the identifier. The definition enables change tracking. Default ordering is by `creation` ascending.

**Steps**

1. Expense Taxes and Charges is defined as a child table.
2. Use a random hash as the identifier.
3. The definition enables change tracking.
4. Default ordering is by `creation` ascending.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L135–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L135-L135) `<module>`; [expense_taxes_and_charges.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L3-L3) `<module>`; [expense_taxes_and_charges.json L143–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L143-L144) `<module>`; [expense_taxes_and_charges.json L130–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L130-L130) `<module>`; [expense_taxes_and_charges.json L140–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L140-L140) `<module>`; [expense_taxes_and_charges.json L141–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L141-L141) `<module>`

---

<a id="h-claims-lifecycle-506"></a>

### H-CLAIMS-LIFECYCLE-506 · Expense Taxes and Charges · Account Head and Cost Center

`data-model` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

The Link field `account_head` links to Account and is required, allowed to change after submission. The Link field `cost_center` links to Cost Center and is allowed to change after submission. Its default is :Company.

**Conditions**

- The Link field `account_head` links to Account and is required, allowed to change after submission.
- The Link field `cost_center` links to Cost Center and is allowed to change after submission.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L30–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L30-L51) `<module>`

---

<a id="h-claims-lifecycle-507"></a>

### H-CLAIMS-LIFECYCLE-507 · Expense Taxes and Charges · Description and Rate

`data-model` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

The Small Text field `description` holds text or display content and is required. The Float field `rate` holds a numeric value.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L52–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L52-L70) `<module>`

---

<a id="h-claims-lifecycle-508"></a>

### H-CLAIMS-LIFECYCLE-508 · Expense Taxes and Charges · Amount and Total

`data-model` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

The Currency field `tax_amount` uses the currency specified by `currency` and is restricted to nonnegative values. The Currency field `total` uses the currency specified by `currency` and is read-only.

**Conditions**

- The Currency field `total` uses the currency specified by `currency` and is read-only.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L71–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L71-L88) `<module>`

---

<a id="h-claims-lifecycle-509"></a>

### H-CLAIMS-LIFECYCLE-509 · Expense Taxes and Charges · Project and Total (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

The Link field `project` links to Project and is allowed to change after submission. The Currency field `base_total` uses company default currency and is read-only.

**Conditions**

- The Link field `project` links to Project and is allowed to change after submission.
- The Currency field `base_total` uses company default currency and is read-only.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L102–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L102-L120) `<module>`

---

<a id="h-claims-lifecycle-510"></a>

### H-CLAIMS-LIFECYCLE-510 · Expense Taxes and Charges · Amount (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Taxes and Charges · confidence high

The Currency field `base_tax_amount` uses company default currency and is read-only.

**Conditions**

- The Currency field `base_tax_amount` uses company default currency and is read-only.

**Evidence** [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L121–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L121-L128) `<module>`

---

<a id="h-claims-lifecycle-511"></a>

### H-CLAIMS-LIFECYCLE-511 · Full and Final Asset · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

Full and Final Asset is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L108–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L108-L108) `<module>`; [full_and_final_asset.json L114–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L114-L115) `<module>`; [full_and_final_asset.json L103–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L103-L103) `<module>`; [full_and_final_asset.json L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L111-L111) `<module>`; [full_and_final_asset.json L112–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L112-L112) `<module>`

---

<a id="h-claims-lifecycle-512"></a>

### H-CLAIMS-LIFECYCLE-512 · Full and Final Asset · Reference and Status

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

The Link field `reference` links to Asset Movement and is required, read-only. The Select field `status` offers Owned, Returned and is required.

**Conditions**

- The Link field `reference` links to Asset Movement and is required, read-only.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L21–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L21-L39) `<module>`

---

<a id="h-claims-lifecycle-513"></a>

### H-CLAIMS-LIFECYCLE-513 · Full and Final Asset · Description and Asset Name

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

The Small Text field `description` holds text or display content. The Data field `asset_name` holds text or display content and is read-only.

**Conditions**

- The Data field `asset_name` holds text or display content and is read-only.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L40–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L40-L52) `<module>`

---

<a id="h-claims-lifecycle-514"></a>

### H-CLAIMS-LIFECYCLE-514 · Full and Final Asset · Date and Action

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

The Datetime field `date` holds a timestamp and is read-only. The Select field `action` offers Return, Recover Cost and is required. Its default is Return.

**Conditions**

- The Datetime field `date` holds a timestamp and is read-only.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L53–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L53-L72) `<module>`

---

<a id="h-claims-lifecycle-515"></a>

### H-CLAIMS-LIFECYCLE-515 · Full and Final Asset · Cost

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

The Currency field `cost` holds a numeric value and is restricted to nonnegative values. Require it when the action is Recover Cost. Make it read-only when the action is not Recover Cost.

**Conditions**

- Require it when the action is Recover Cost.
- Make it read-only when the action is not Recover Cost.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L77–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L77-L86) `<module>`

---

<a id="h-claims-lifecycle-516"></a>

### H-CLAIMS-LIFECYCLE-516 · Full and Final Asset · Account and Actual Cost

`data-model` · trigger `called-by:DocType` · applies to Full and Final Asset · confidence high

The Link field `account` links to Account. The Currency field `actual_cost` holds a numeric value and is read-only.

**Conditions**

- The Currency field `actual_cost` holds a numeric value and is read-only.

**Evidence** [full_and_final_asset.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.py#L8-L8) `<module>`; [full_and_final_asset.json L87–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_asset/full_and_final_asset.json#L87-L100) `<module>`

---

<a id="h-claims-lifecycle-517"></a>

### H-CLAIMS-LIFECYCLE-517 · Full and Final Outstanding Statement · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

Full and Final Outstanding Statement is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L93–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L93-L93) `<module>`; [full_and_final_outstanding_statement.json L99–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L99-L100) `<module>`; [full_and_final_outstanding_statement.json L88–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L88-L88) `<module>`; [full_and_final_outstanding_statement.json L96–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L96-L96) `<module>`; [full_and_final_outstanding_statement.json L97–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L97-L97) `<module>`

---

<a id="h-claims-lifecycle-518"></a>

### H-CLAIMS-LIFECYCLE-518 · Full and Final Outstanding Statement · Status and Remark

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

The Select field `status` offers Settled, Unsettled. Its default is Unsettled. The Small Text field `remark` holds text or display content.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L23–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L23-L36) `<module>`

---

<a id="h-claims-lifecycle-519"></a>

### H-CLAIMS-LIFECYCLE-519 · Full and Final Outstanding Statement · Reference Document

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

The Dynamic Link field `reference_document` targets the type specified by `reference_document_type`. Show it when `reference_document_type` is set. Require it when `reference_document_type` is set.

**Conditions**

- Show it when `reference_document_type` is set.
- Require it when `reference_document_type` is set.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L37–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L37-L47) `<module>`

---

<a id="h-claims-lifecycle-520"></a>

### H-CLAIMS-LIFECYCLE-520 · Full and Final Outstanding Statement · Component and Account

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

The Data field `component` holds text or display content and is required. The Link field `account` links to Account.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L48–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L48-L63) `<module>`

---

<a id="h-claims-lifecycle-521"></a>

### H-CLAIMS-LIFECYCLE-521 · Full and Final Outstanding Statement · Amount and Reference Document Type

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

The Currency field `amount` holds a numeric value and is restricted to nonnegative values. The Link field `reference_document_type` links to DocType.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L64–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L64-L79) `<module>`

---

<a id="h-claims-lifecycle-522"></a>

### H-CLAIMS-LIFECYCLE-522 · Full and Final Outstanding Statement · Paid via Salary Slip

`data-model` · trigger `called-by:DocType` · applies to Full and Final Outstanding Statement · confidence high

The Check field `paid_via_salary_slip` holds a boolean choice. Its default is 0.

**Evidence** [full_and_final_outstanding_statement.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.py#L8-L8) `<module>`; [full_and_final_outstanding_statement.json L80–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_outstanding_statement/full_and_final_outstanding_statement.json#L80-L85) `<module>`

---

<a id="h-claims-lifecycle-523"></a>

### H-CLAIMS-LIFECYCLE-523 · Full and Final Statement · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

Full and Final Statement is defined as a submittable document. Generate identifiers with the pattern `HR-FNF-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables change tracking. Default ordering is by `creation` descending. Its connections include Journal Entry records whose `accounts` rows (Journal Entry Account) name this statement in `reference_name`.

**Conditions**

- Generate identifiers with the pattern `HR-FNF-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Full and Final Statement is defined as a submittable document.
2. Generate identifiers with the pattern `HR-FNF-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables change tracking.
5. Default ordering is by `creation` descending.
6. Its connections include Journal Entry records whose `accounts` rows (Journal Entry Account) name this statement in `reference_name`.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L204–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L204-L204) `<module>`; [full_and_final_statement.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L3-L3) `<module>`; [full_and_final_statement.json L251–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L251-L251) `<module>`; [full_and_final_statement.json L252–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L252-L253) `<module>`; [full_and_final_statement.json L191–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L191-L191) `<module>`; [full_and_final_statement.json L248–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L248-L248) `<module>`; [full_and_final_statement.json L249–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L249-L249) `<module>`; [full_and_final_statement.json L192–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L192-L200) `<module>`

---

<a id="h-claims-lifecycle-524"></a>

### H-CLAIMS-LIFECYCLE-524 · Full and Final Statement · role grants

`permission` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

At permission level 0 the System Manager role receives the following rights on Full and Final Statement — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Full and Final Statement — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR Manager role receives the following rights on Full and Final Statement — cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L207–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L207-L246) `<module>`

---

<a id="h-claims-lifecycle-525"></a>

### H-CLAIMS-LIFECYCLE-525 · Full and Final Statement · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L36–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L36-L50) `<module>`

---

<a id="h-claims-lifecycle-526"></a>

### H-CLAIMS-LIFECYCLE-526 · Full and Final Statement · Designation and Status

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Link field `designation` links to Designation and is read-only. Fetch its value from `employee.designation`. The Select field `status` offers Paid, Unpaid, Cancelled and is read-only. Its default is Unpaid.

**Conditions**

- The Link field `designation` links to Designation and is read-only.
- The Select field `status` offers Paid, Unpaid, Cancelled and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L51–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L51-L70) `<module>`

---

<a id="h-claims-lifecycle-527"></a>

### H-CLAIMS-LIFECYCLE-527 · Full and Final Statement · Department and Amended From

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`. The Link field `amended_from` links to Full and Final Statement and is read-only, excluded on copy.

**Conditions**

- The Link field `department` links to Department and is read-only.
- The Link field `amended_from` links to Full and Final Statement and is read-only, excluded on copy.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L71–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L71-L87) `<module>`

---

<a id="h-claims-lifecycle-528"></a>

### H-CLAIMS-LIFECYCLE-528 · Full and Final Statement · assets_allocated and Relieving Date 

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Table field `assets_allocated` contains Full and Final Asset. The Date field `relieving_date` holds a calendar date and is read-only. Fetch its value from `employee.relieving_date`.

**Conditions**

- The Date field `relieving_date` holds a calendar date and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L98–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L98-L109) `<module>`

---

<a id="h-claims-lifecycle-529"></a>

### H-CLAIMS-LIFECYCLE-529 · Full and Final Statement · Date of Joining and Company

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Date field `date_of_joining` holds a calendar date and is read-only. Fetch its value from `employee.date_of_joining`. The Link field `company` links to Company and is read-only. Fetch its value from `employee.company`.

**Conditions**

- The Date field `date_of_joining` holds a calendar date and is read-only.
- The Link field `company` links to Company and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L110–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L110-L132) `<module>`

---

<a id="h-claims-lifecycle-530"></a>

### H-CLAIMS-LIFECYCLE-530 · Full and Final Statement · payables and receivables

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Table field `payables` contains Full and Final Outstanding Statement. The Table field `receivables` contains Full and Final Outstanding Statement.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L137–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L137-L146) `<module>`

---

<a id="h-claims-lifecycle-531"></a>

### H-CLAIMS-LIFECYCLE-531 · Full and Final Statement · Transaction Date and Total Payable Amount

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Date field `transaction_date` holds a calendar date and is required. The Currency field `total_payable_amount` holds a numeric value and is read-only.

**Conditions**

- The Currency field `total_payable_amount` holds a numeric value and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L152–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L152-L170) `<module>`

---

<a id="h-claims-lifecycle-532"></a>

### H-CLAIMS-LIFECYCLE-532 · Full and Final Statement · Total Receivable Amount and Total Asset Recovery Cost

`data-model` · trigger `called-by:DocType` · applies to Full and Final Statement · confidence high

The Currency field `total_receivable_amount` holds a numeric value and is read-only. The Currency field `total_asset_recovery_cost` holds a numeric value and is read-only.

**Conditions**

- The Currency field `total_receivable_amount` holds a numeric value and is read-only.
- The Currency field `total_asset_recovery_cost` holds a numeric value and is read-only.

**Evidence** [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L175–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L175-L187) `<module>`

---

<a id="h-claims-lifecycle-533"></a>

### H-CLAIMS-LIFECYCLE-533 · Travel Itinerary · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

Travel Itinerary is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L116–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L116-L116) `<module>`; [travel_itinerary.json L123–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L123-L124) `<module>`; [travel_itinerary.json L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L111-L111) `<module>`; [travel_itinerary.json L120–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L120-L120) `<module>`; [travel_itinerary.json L121–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L121-L121) `<module>`

---

<a id="h-claims-lifecycle-534"></a>

### H-CLAIMS-LIFECYCLE-534 · Travel Itinerary · Travel From and Travel To

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Data field `travel_from` holds text or display content. The Data field `travel_to` holds text or display content.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L25–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L25-L36) `<module>`

---

<a id="h-claims-lifecycle-535"></a>

### H-CLAIMS-LIFECYCLE-535 · Travel Itinerary · Mode of Travel and Meal Preference

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Select field `mode_of_travel` offers a blank option, Flight, Train, Taxi, Rented Car. The Select field `meal_preference` offers a blank option, Vegetarian, Non-Vegetarian, Gluten Free, Non Diary.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L37–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L37-L49) `<module>`

---

<a id="h-claims-lifecycle-536"></a>

### H-CLAIMS-LIFECYCLE-536 · Travel Itinerary · Travel Advance Required

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Check field `travel_advance_required` holds a boolean choice. Its default is 0.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L50–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L50-L55) `<module>`

---

<a id="h-claims-lifecycle-537"></a>

### H-CLAIMS-LIFECYCLE-537 · Travel Itinerary · Advance Amount

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Data field `advance_amount` holds text or display content. Show it when `travel_advance_required` is set.

**Conditions**

- Show it when `travel_advance_required` is set.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L56–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L56-L61) `<module>`

---

<a id="h-claims-lifecycle-538"></a>

### H-CLAIMS-LIFECYCLE-538 · Travel Itinerary · Departure Datetime and Arrival Datetime

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Datetime field `departure_date` holds a timestamp. The Datetime field `arrival_date` holds a timestamp.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L66–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L66-L76) `<module>`

---

<a id="h-claims-lifecycle-539"></a>

### H-CLAIMS-LIFECYCLE-539 · Travel Itinerary · Lodging Required

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Check field `lodging_required` holds a boolean choice. Its default is 0.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L77–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L77-L82) `<module>`

---

<a id="h-claims-lifecycle-540"></a>

### H-CLAIMS-LIFECYCLE-540 · Travel Itinerary · Preferred Area for Lodging

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Data field `preferred_area_for_lodging` holds text or display content. Show it when `lodging_required` is set.

**Conditions**

- Show it when `lodging_required` is set.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L83–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L83-L88) `<module>`

---

<a id="h-claims-lifecycle-541"></a>

### H-CLAIMS-LIFECYCLE-541 · Travel Itinerary · Check-in Date

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Date field `check_in_date` holds a calendar date. Show it when `lodging_required` is set.

**Conditions**

- Show it when `lodging_required` is set.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L89–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L89-L94) `<module>`

---

<a id="h-claims-lifecycle-542"></a>

### H-CLAIMS-LIFECYCLE-542 · Travel Itinerary · Check-out Date

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Date field `check_out_date` holds a calendar date. Show it when `lodging_required` is set.

**Conditions**

- Show it when `lodging_required` is set.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L95–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L95-L100) `<module>`

---

<a id="h-claims-lifecycle-543"></a>

### H-CLAIMS-LIFECYCLE-543 · Travel Itinerary · Other Details

`data-model` · trigger `called-by:DocType` · applies to Travel Itinerary · confidence high

The Small Text field `other_details` holds text or display content.

**Evidence** [travel_itinerary.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.py#L8-L8) `<module>`; [travel_itinerary.json L105–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_itinerary/travel_itinerary.json#L105-L109) `<module>`

---

<a id="h-claims-lifecycle-544"></a>

### H-CLAIMS-LIFECYCLE-544 · Travel Request · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Travel Request · confidence high

Travel Request is defined as a submittable document. Generate identifiers with the pattern `HR-TRQ-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables import, change tracking. Default ordering is by `creation` descending. List search uses `employee_name`, and the link display mode is Search.

**Conditions**

- Generate identifiers with the pattern `HR-TRQ-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Travel Request is defined as a submittable document.
2. Generate identifiers with the pattern `HR-TRQ-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables import, change tracking.
5. Default ordering is by `creation` descending.
6. List search uses `employee_name`, and the link display mode is Search.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L236–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L236-L236) `<module>`; [travel_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L4-L4) `<module>`; [travel_request.json L258–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L258-L258) `<module>`; [travel_request.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L3-L3) `<module>`; [travel_request.json L259–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L259-L260) `<module>`; [travel_request.json L230–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L230-L230) `<module>`; [travel_request.json L255–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L255-L255) `<module>`; [travel_request.json L256–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L256-L256) `<module>`; [travel_request.json L231–231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L231-L231) `<module>`; [travel_request.json L254–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L254-L254) `<module>`

---

<a id="h-claims-lifecycle-545"></a>

### H-CLAIMS-LIFECYCLE-545 · Travel Request · role grants

`permission` · trigger `called-by:DocType` · applies to Travel Request · confidence high

At permission level 0 the System Manager role receives the following rights on Travel Request — create, delete, email, export, print, read, report, share, write.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L239–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L239-L252) `<module>`

---

<a id="h-claims-lifecycle-546"></a>

### H-CLAIMS-LIFECYCLE-546 · Travel Request · Travel Type and Travel Funding

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Select field `travel_type` offers a blank option, Domestic, International and is required. The Select field `travel_funding` offers a blank option, Require Full Funding, Fully Sponsored, Partially Sponsored, Require Partial Funding.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L44–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L44-L57) `<module>`

---

<a id="h-claims-lifecycle-547"></a>

### H-CLAIMS-LIFECYCLE-547 · Travel Request · Copy of Invitation/Announcement and Purpose of Travel

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Attach field `travel_proof` holds an attachment. The Link field `purpose_of_travel` links to Purpose of Travel and is required.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L58–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L58-L74) `<module>`

---

<a id="h-claims-lifecycle-548"></a>

### H-CLAIMS-LIFECYCLE-548 · Travel Request · Details of Sponsor (Name, Location) and Any other details

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Data field `details_of_sponsor` holds text or display content. The Small Text field `description` holds text or display content.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L75–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L75-L90) `<module>`

---

<a id="h-claims-lifecycle-549"></a>

### H-CLAIMS-LIFECYCLE-549 · Travel Request · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L97–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L97-L111) `<module>`

---

<a id="h-claims-lifecycle-550"></a>

### H-CLAIMS-LIFECYCLE-550 · Travel Request · Contact Number and Contact Email

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Data field `cell_number` holds text or display content. Fetch its value from `employee.cell_number`. The Data field `prefered_email` holds text or display content. Fetch its value from `employee.prefered_email`.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L112–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L112-L123) `<module>`

---

<a id="h-claims-lifecycle-551"></a>

### H-CLAIMS-LIFECYCLE-551 · Travel Request · Date of Birth and Identification Document Type

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Date field `date_of_birth` holds a calendar date and is read-only. Fetch its value from `employee.date_of_birth`. The Link field `personal_id_type` links to Employee Document Type. Limit the choice to document types with `has_number` enabled.

**Conditions**

- The Date field `date_of_birth` holds a calendar date and is read-only.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L128–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L128-L141) `<module>`

---

<a id="h-claims-lifecycle-552"></a>

### H-CLAIMS-LIFECYCLE-552 · Travel Request · Identification Document Number and Passport Number

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Data field `personal_id_number` holds text or display content. The Data field `passport_number` holds text or display content. Fetch its value from `employee.passport_number`.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L142–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L142-L152) `<module>`

---

<a id="h-claims-lifecycle-553"></a>

### H-CLAIMS-LIFECYCLE-553 · Travel Request · itinerary and Cost Center

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Table field `itinerary` contains Travel Itinerary. The Link field `cost_center` links to Cost Center.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L158–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L158-L173) `<module>`

---

<a id="h-claims-lifecycle-554"></a>

### H-CLAIMS-LIFECYCLE-554 · Travel Request · Costing and Name of Organizer

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Table field `costings` contains Travel Request Costing. The Data field `name_of_organizer` holds text or display content.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L174–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L174-L190) `<module>`

---

<a id="h-claims-lifecycle-555"></a>

### H-CLAIMS-LIFECYCLE-555 · Travel Request · Address of Organizer and Other Details

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Data field `address_of_organizer` holds text or display content. The Text field `other_details` holds text or display content.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L191–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L191-L200) `<module>`

---

<a id="h-claims-lifecycle-556"></a>

### H-CLAIMS-LIFECYCLE-556 · Travel Request · Amended From and Company

`data-model` · trigger `called-by:DocType` · applies to Travel Request · confidence high

The Link field `amended_from` links to Travel Request and is read-only, excluded on copy. The Link field `company` links to Company and is read-only. Fetch its value from `employee.company`.

**Conditions**

- The Link field `amended_from` links to Travel Request and is read-only, excluded on copy.
- The Link field `company` links to Company and is read-only.

**Evidence** [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L201–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L201-L227) `<module>`

---

<a id="h-claims-lifecycle-557"></a>

### H-CLAIMS-LIFECYCLE-557 · Travel Request Costing · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Travel Request Costing · confidence high

Travel Request Costing is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [travel_request_costing.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.py#L8-L8) `<module>`; [travel_request_costing.json L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L67-L67) `<module>`; [travel_request_costing.json L74–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L74-L75) `<module>`; [travel_request_costing.json L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L62-L62) `<module>`; [travel_request_costing.json L71–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L71-L71) `<module>`; [travel_request_costing.json L72–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L72-L72) `<module>`

---

<a id="h-claims-lifecycle-558"></a>

### H-CLAIMS-LIFECYCLE-558 · Travel Request Costing · Expense Type and Sponsored Amount

`data-model` · trigger `called-by:DocType` · applies to Travel Request Costing · confidence high

The Link field `expense_type` links to Expense Claim Type. The Currency field `sponsored_amount` uses company default currency and is restricted to nonnegative values.

**Evidence** [travel_request_costing.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.py#L8-L8) `<module>`; [travel_request_costing.json L17–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L17-L35) `<module>`

---

<a id="h-claims-lifecycle-559"></a>

### H-CLAIMS-LIFECYCLE-559 · Travel Request Costing · Funded Amount and Total Amount

`data-model` · trigger `called-by:DocType` · applies to Travel Request Costing · confidence high

The Currency field `funded_amount` uses company default currency and is restricted to nonnegative values. The Currency field `total_amount` uses company default currency and is restricted to nonnegative values.

**Evidence** [travel_request_costing.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.py#L8-L8) `<module>`; [travel_request_costing.json L36–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L36-L51) `<module>`

---

<a id="h-claims-lifecycle-560"></a>

### H-CLAIMS-LIFECYCLE-560 · Travel Request Costing · Comments

`data-model` · trigger `called-by:DocType` · applies to Travel Request Costing · confidence high

The Small Text field `comments` holds text or display content.

**Evidence** [travel_request_costing.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.py#L8-L8) `<module>`; [travel_request_costing.json L56–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request_costing/travel_request_costing.json#L56-L60) `<module>`

---

<a id="h-claims-lifecycle-561"></a>

### H-CLAIMS-LIFECYCLE-561 · Vehicle Log · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

Vehicle Log is defined as a submittable document. Use the selected naming series. The definition enables import, change tracking. Default ordering is by `creation` descending.

**Steps**

1. Vehicle Log is defined as a submittable document.
2. Use the selected naming series.
3. The definition enables import, change tracking.
4. Default ordering is by `creation` descending.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L176–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L176-L176) `<module>`; [vehicle_log.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L4-L4) `<module>`; [vehicle_log.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L3-L3) `<module>`; [vehicle_log.json L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L197-L198) `<module>`; [vehicle_log.json L171–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L171-L171) `<module>`; [vehicle_log.json L194–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L194-L194) `<module>`; [vehicle_log.json L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L195-L195) `<module>`

---

<a id="h-claims-lifecycle-562"></a>

### H-CLAIMS-LIFECYCLE-562 · Vehicle Log · role grants

`permission` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

At permission level 0 the Fleet Manager role receives the following rights on Vehicle Log — cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L178–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L178-L193) `<module>`

---

<a id="h-claims-lifecycle-563"></a>

### H-CLAIMS-LIFECYCLE-563 · Vehicle Log · Series and License Plate

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Select field `naming_series` offers HR-VLOG-.YYYY.- and is required, excluded on copy, set only once. The Link field `license_plate` links to Vehicle and is required.

**Conditions**

- The Select field `naming_series` offers HR-VLOG-.YYYY.- and is required, excluded on copy, set only once.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L40–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L40-L58) `<module>`

---

<a id="h-claims-lifecycle-564"></a>

### H-CLAIMS-LIFECYCLE-564 · Vehicle Log · Employee and Model

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Link field `employee` links to Employee and is required. Fetch its value from `license_plate.employee` only when empty. The Read Only field `model` holds text or display content. Fetch its value from `license_plate.model`.

**Conditions**

- Fetch its value from `license_plate.employee` only when empty.

**Edge cases**

- Fetch its value from `license_plate.employee` only when empty.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L59–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L59-L79) `<module>`

---

<a id="h-claims-lifecycle-565"></a>

### H-CLAIMS-LIFECYCLE-565 · Vehicle Log · Make and Date

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Read Only field `make` holds text or display content. Fetch its value from `license_plate.make`. The Date field `date` holds a calendar date and is required.

**Conditions**

- The Read Only field `make` holds text or display content.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L80–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L80-L96) `<module>`

---

<a id="h-claims-lifecycle-566"></a>

### H-CLAIMS-LIFECYCLE-566 · Vehicle Log · Current Odometer value  and Fuel Qty

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Int field `odometer` holds a numeric value and is required, restricted to nonnegative values. The Float field `fuel_qty` holds a numeric value and is restricted to nonnegative values.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L97–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L97-L115) `<module>`

---

<a id="h-claims-lifecycle-567"></a>

### H-CLAIMS-LIFECYCLE-567 · Vehicle Log · Fuel Price and Supplier

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Currency field `price` holds a numeric value and is restricted to nonnegative values. The Link field `supplier` links to Supplier.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L116–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L116-L131) `<module>`

---

<a id="h-claims-lifecycle-568"></a>

### H-CLAIMS-LIFECYCLE-568 · Vehicle Log · Invoice Ref and service_detail

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Data field `invoice` holds text or display content. The Table field `service_detail` contains Vehicle Service.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L132–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L132-L147) `<module>`

---

<a id="h-claims-lifecycle-569"></a>

### H-CLAIMS-LIFECYCLE-569 · Vehicle Log · Amended From and Last Odometer Value 

`data-model` · trigger `called-by:DocType` · applies to Vehicle Log · confidence high

The Link field `amended_from` links to Vehicle Log and is read-only, excluded on copy. The Int field `last_odometer` holds a numeric value and is required, read-only. Fetch its value from `license_plate.last_odometer`.

**Conditions**

- The Link field `amended_from` links to Vehicle Log and is read-only, excluded on copy.
- The Int field `last_odometer` holds a numeric value and is required, read-only.

**Evidence** [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L148–164](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L148-L164) `<module>`

---

<a id="h-claims-lifecycle-570"></a>

### H-CLAIMS-LIFECYCLE-570 · Vehicle Service · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Vehicle Service · confidence high

Vehicle Service is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [vehicle_service.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.py#L8-L8) `<module>`; [vehicle_service.json L53–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L53-L53) `<module>`; [vehicle_service.json L60–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L60-L61) `<module>`; [vehicle_service.json L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L48-L48) `<module>`; [vehicle_service.json L57–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L57-L57) `<module>`; [vehicle_service.json L58–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L58-L58) `<module>`

---

<a id="h-claims-lifecycle-571"></a>

### H-CLAIMS-LIFECYCLE-571 · Vehicle Service · Service Item and Type

`data-model` · trigger `called-by:DocType` · applies to Vehicle Service · confidence high

The Link field `service_item` links to Vehicle Service Item and is required. The Select field `type` offers a blank option, Inspection, Service, Change and is required.

**Evidence** [vehicle_service.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.py#L8-L8) `<module>`; [vehicle_service.json L15–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L15-L30) `<module>`

---

<a id="h-claims-lifecycle-572"></a>

### H-CLAIMS-LIFECYCLE-572 · Vehicle Service · Frequency and Expense

`data-model` · trigger `called-by:DocType` · applies to Vehicle Service · confidence high

The Select field `frequency` offers a blank option, Mileage, Monthly, Quarterly, Half Yearly, Yearly and is required. The Currency field `expense_amount` holds a numeric value and is required, restricted to nonnegative values.

**Evidence** [vehicle_service.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.py#L8-L8) `<module>`; [vehicle_service.json L31–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service/vehicle_service.json#L31-L46) `<module>`

---

<a id="h-claims-lifecycle-573"></a>

### H-CLAIMS-LIFECYCLE-573 · Vehicle Service Item · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Vehicle Service Item · confidence high

Vehicle Service Item is defined as a standalone record without submission. Use the value of `service_item` as identifier. The definition enables import, renaming. Default ordering is by `creation` descending.

**Conditions**

- Vehicle Service Item is defined as a standalone record without submission.

**Steps**

1. Vehicle Service Item is defined as a standalone record without submission.
2. Use the value of `service_item` as identifier.
3. The definition enables import, renaming.
4. Default ordering is by `creation` descending.

**Evidence** [vehicle_service_item.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.py#L8-L8) `<module>`; [vehicle_service_item.json L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L32-L32) `<module>`; [vehicle_service_item.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L5-L5) `<module>`; [vehicle_service_item.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L3-L3) `<module>`; [vehicle_service_item.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L4-L4) `<module>`; [vehicle_service_item.json L49–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L49-L49) `<module>`; [vehicle_service_item.json L50–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L50-L50) `<module>`

---

<a id="h-claims-lifecycle-574"></a>

### H-CLAIMS-LIFECYCLE-574 · Vehicle Service Item · role grants

`permission` · trigger `called-by:DocType` · applies to Vehicle Service Item · confidence high

At permission level 0 the System Manager role receives the following rights on Vehicle Service Item — create, delete, email, export, print, read, report, share, write.

**Evidence** [vehicle_service_item.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.py#L8-L8) `<module>`; [vehicle_service_item.json L35–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L35-L48) `<module>`

---

<a id="h-claims-lifecycle-575"></a>

### H-CLAIMS-LIFECYCLE-575 · Vehicle Service Item · Service Item

`data-model` · trigger `called-by:DocType` · applies to Vehicle Service Item · confidence high

The Data field `service_item` holds text or display content and is required, unique, available in quick entry.

**Evidence** [vehicle_service_item.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.py#L8-L8) `<module>`; [vehicle_service_item.json L15–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L15-L24) `<module>`

---

<a id="h-claims-lifecycle-576"></a>

### H-CLAIMS-LIFECYCLE-576 · Authorize mapping

`permission` · trigger `called-by:get_mapped_doc` · applies to Asset Request, Employee Onboarding, Delivery Trip · confidence high

For the movement, employee and claim factories, use a new target when none is provided or deserialize a supplied string. With ordinary permissions check target creation before loading the source. Load the source by name without the mapper cache and require read rights. Run the target’s pre-mapping event, map fields and children, run any factory callback and the post-mapping event and mark the result for loading. In strict mode delay the create check until this result is populated.

**Conditions**

- For the movement, employee and claim factories, use a new target when none is provided or deserialize a supplied string.
- With ordinary permissions check target creation before loading the source.
- Load the source by name without the mapper cache and require read rights.
- In strict mode delay the create check until this result is populated.

**Settings**

- System Settings `apply_strict_user_permissions` defaults off and moves the create check to the end when enabled.

**Refused when**

- Refuse an unreadable source document.
- Deny a target the caller cannot create, before mapping in ordinary mode or after mapping in strict mode.

**Evidence** [asset_request.py L113–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L113-L140) `make_asset_movement`; [asset_request.py L118–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L118-L140) `make_asset_movement.set_missing_values`; [employee_onboarding.py L72–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L72-L97) `make_employee`; [employee_onboarding.py L77–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L77-L97) `make_employee.set_missing_values`; [expense_claim.py L978–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L978-L989) `make_expense_claim_for_delivery_trip`; [mapper.py L58–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L58-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`; [system_settings.json L262–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L262-L268) `<module>`

---

<a id="h-claims-lifecycle-577"></a>

### H-CLAIMS-LIFECYCLE-577 · Copy common fields before factory overrides

`defaulting` · trigger `called-by:get_mapped_doc` · applies to Asset Request, Employee Onboarding, Delivery Trip · confidence high

Check explicit source equality restrictions first. Copy same-name target fields except source copy exclusions, table fields, system defaults and child bookkeeping. Ignore null and empty strings but retain zero. For a blank link with no source value use the source name when the link targets its type or its parent name for a matching parent type. Explicit field pairs then override for non-null, nonempty source values and a truthy source index is carried over. For populated links fetch missing or Read Only dependent fields unless excluded, ignoring null and empty fetched values and ending that link’s fetch on load failure.

**Conditions**

- Copy same-name target fields except source copy exclusions, table fields, system defaults and child bookkeeping.
- For a blank link with no source value use the source name when the link targets its type or its parent name for a matching parent type.
- For populated links fetch missing or Read Only dependent fields unless excluded, ignoring null and empty fetched values and ending that link’s fetch on load failure.

**Steps**

1. Check explicit source equality restrictions first.
2. Copy same-name target fields except source copy exclusions, table fields, system defaults and child bookkeeping.
3. Ignore null and empty strings but retain zero.
4. For a blank link with no source value use the source name when the link targets its type or its parent name for a matching parent type.
5. Explicit field pairs then override for non-null, nonempty source values and a truthy source index is carried over.
6. For populated links fetch missing or Read Only dependent fields unless excluded, ignoring null and empty fetched values and ending that link’s fetch on load failure.

**Refused when**

- For a failed source equality restriction identify the required field and value and stop mapping.

**Edge cases**

- Ignore null and empty strings but retain zero.
- For a blank link with no source value use the source name when the link targets its type or its parent name for a matching parent type.
- For populated links fetch missing or Read Only dependent fields unless excluded, ignoring null and empty fetched values and ending that link’s fetch on load failure.

**Evidence** [asset_request.py L113–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L113-L140) `make_asset_movement`; [asset_request.py L118–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L118-L140) `make_asset_movement.set_missing_values`; [employee_onboarding.py L72–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L72-L97) `make_employee`; [employee_onboarding.py L77–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L77-L97) `make_employee.set_missing_values`; [expense_claim.py L978–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L978-L989) `make_expense_claim_for_delivery_trip`; [mapper.py L103–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L103-L126) `get_mapped_doc`; [mapper.py L178–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L189) `map_doc`; [mapper.py L192–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L243) `map_fields`; [mapper.py L246–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L246-L265) `map_fetch_fields`

**Tests cited** `TestAssetRequest.test_issue_request_maps_to_an_issue_movement`, `TestAssetRequest.test_return_request_maps_to_a_receipt_movement`, `TestAssetRequest.test_only_an_approved_request_maps_to_a_movement`, `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`, `TestExpenseClaim.test_expense_claim_against_delivery_trip`

---

<a id="h-claims-lifecycle-578"></a>

### H-CLAIMS-LIFECYCLE-578 · Copy eligible child tables

`defaulting` · trigger `called-by:get_mapped_doc` · applies to Asset Request, Employee Onboarding, Delivery Trip · confidence high

The three factories specify no child maps. For each source table accept implicit mapping only if the same target field has the same child type and neither side excludes copying. If selected children are provided for that field skip unselected names. Map each accepted row to a new child with the source parent available for link defaults, clear its index and append it before factory postprocessing.

**Conditions**

- For each source table accept implicit mapping only if the same target field has the same child type and neither side excludes copying.
- If selected children are provided for that field skip unselected names.
- Map each accepted row to a new child with the source parent available for link defaults, clear its index and append it before factory postprocessing.

**Steps**

1. The three factories specify no child maps.
2. For each source table accept implicit mapping only if the same target field has the same child type and neither side excludes copying.
3. If selected children are provided for that field skip unselected names.
4. Map each accepted row to a new child with the source parent available for link defaults, clear its index and append it before factory postprocessing.

**Edge cases**

- The three factories specify no child maps.
- If selected children are provided for that field skip unselected names.

**Evidence** [asset_request.py L113–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L113-L140) `make_asset_movement`; [asset_request.py L118–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L118-L140) `make_asset_movement.set_missing_values`; [employee_onboarding.py L72–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L72-L97) `make_employee`; [employee_onboarding.py L77–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L77-L97) `make_employee.set_missing_values`; [expense_claim.py L978–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L978-L989) `make_expense_claim_for_delivery_trip`; [mapper.py L107–169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L107-L169) `get_mapped_doc`; [mapper.py L268–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L268-L277) `map_child_doc`

---

<a id="h-claims-lifecycle-579"></a>

### H-CLAIMS-LIFECYCLE-579 · Register claim accounting interfaces

`integration` · trigger `called-by:hooks` · applies to Expense Claim · confidence high

HRMS registers Expense Claim as an invoice, a bank reconciliation type, an audit trail type and a permitted repost type. Accounting dimensions also cover Expense Claim Detail and Expense Taxes and Charges. The default global search index for Expense Claim is 21. The HRMS payable advance list includes Employee Advance, Leave Encashment and Gratuity.

**Steps**

1. HRMS registers Expense Claim as an invoice, a bank reconciliation type, an audit trail type and a permitted repost type.
2. Accounting dimensions also cover Expense Claim Detail and Expense Taxes and Charges.
3. The default global search index for Expense Claim is 21.
4. The HRMS payable advance list includes Employee Advance, Leave Encashment and Gratuity.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [hooks.py L288–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L304) `<module>`; [hooks.py L325–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L325-L337) `<module>`; [hooks.py L419–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L419-L419) `<module>`

---

<a id="h-claims-lifecycle-580"></a>

### H-CLAIMS-LIFECYCLE-580 · Balance conflicting dimensions

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

On forward posting join enabled dimensions to company details configured for automatic balancing. For each dimension with more than one distinct value across rows, including missing values, create one offset per original row, appending all offsets afterward. Copy the row but replace account and cached currency, identify the dimension in remarks and clear party and against voucher fields. Swap debit and credit and divide by the number of qualifying dimensions without explicit rounding, copying base amounts to account amounts and doing the swap and division separately for transaction amounts. With none qualifying create no offsets.

**Conditions**

- For each dimension with more than one distinct value across rows, including missing values, create one offset per original row, appending all offsets afterward.
- Swap debit and credit and divide by the number of qualifying dimensions without explicit rounding, copying base amounts to account amounts and doing the swap and division separately for transaction amounts.

**Steps**

1. On forward posting join enabled dimensions to company details configured for automatic balancing.
2. For each dimension with more than one distinct value across rows, including missing values, create one offset per original row, appending all offsets afterward.
3. Copy the row but replace account and cached currency, identify the dimension in remarks and clear party and against voucher fields.
4. Swap debit and credit and divide by the number of qualifying dimensions without explicit rounding, copying base amounts to account amounts and doing the swap and division separately for transaction amounts.
5. With none qualifying create no offsets.

**Settings**

- Accounting Dimension Detail `automatically_post_balancing_accounting_entry` selects the `offsetting_account` for the company.

**Edge cases**

- For each dimension with more than one distinct value across rows, including missing values, create one offset per original row, appending all offsets afterward.
- With none qualifying create no offsets.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Dimension offset account on original credits | Dimension offset account on original debits | Equal shares of base and transaction amounts | Forward offsets are skipped by the cancellation dispatcher. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L110) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L113-L138) `get_accounting_dimensions_for_offsetting_entry`

---

<a id="h-claims-lifecycle-581"></a>

### H-CLAIMS-LIFECYCLE-581 · Respect closed accounting periods

`validation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

On forward posting and reversal use the first supplied row’s company, voucher type and posting date to find enabled accounting periods containing that date inclusively and closing this document type. Without a match allow posting. With matches consider only the first, without explicit ordering, and permit a user holding its nonempty exempt role.

**Conditions**

- Without a match allow posting.
- With matches consider only the first, without explicit ordering, and permit a user holding its nonempty exempt role.

**Steps**

1. On forward posting and reversal use the first supplied row’s company, voucher type and posting date to find enabled accounting periods containing that date inclusively and closing this document type.
2. Without a match allow posting.
3. With matches consider only the first, without explicit ordering, and permit a user holding its nonempty exempt role.

**Settings**

- Accounting Period `exempted_role` grants the exception.

**Refused when**

- For a closed period without a matching exemption deny creation or cancellation and identify the period.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [general_ledger.py L755–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L775) `make_reverse_gl_entries`

---

<a id="h-claims-lifecycle-582"></a>

### H-CLAIMS-LIFECYCLE-582 · Block disabled accounts

`validation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

After adding offsets and checking the period, intersect all populated batch accounts with disabled non-group accounts of the first row’s company. An empty intersection permits forward processing.

**Conditions**

- After adding offsets and checking the period, intersect all populated batch accounts with disabled non-group accounts of the first row’s company.

**Refused when**

- For any match refuse posting and list the disabled accounts.

**Edge cases**

- An empty intersection permits forward processing.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L157) `validate_disabled_accounts`

---

<a id="h-claims-lifecycle-583"></a>

### H-CLAIMS-LIFECYCLE-583 · Select a cost center allocation

`defaulting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For each forward row use the latest submitted allocation for its main cost center in the batch company effective on or before posting, breaking ties by latest creation. Cache the lookup per request and read the chosen percentages in index order. With no percentages retain the row. Otherwise outside reposting check the original cost center budget using debit less credit after rounding each at company ledger debit precision. A row on the company rounding account moves entirely to the first subcenter, while other rows split.

**Conditions**

- For each forward row use the latest submitted allocation for its main cost center in the batch company effective on or before posting, breaking ties by latest creation.
- Otherwise outside reposting check the original cost center budget using debit less credit after rounding each at company ledger debit precision.
- A row on the company rounding account moves entirely to the first subcenter, while other rows split.

**Steps**

1. For each forward row use the latest submitted allocation for its main cost center in the batch company effective on or before posting, breaking ties by latest creation.
2. Cache the lookup per request and read the chosen percentages in index order.
3. With no percentages retain the row.
4. Otherwise outside reposting check the original cost center budget using debit less credit after rounding each at company ledger debit precision.
5. A row on the company rounding account moves entirely to the first subcenter, while other rows split.

**Settings**

- Company `round_off_account` bypasses percentage splitting.

**Edge cases**

- With no percentages retain the row.
- Otherwise outside reposting check the original cost center budget using debit less credit after rounding each at company ledger debit precision.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `get_cost_center_allocation_data`

---

<a id="h-claims-lifecycle-584"></a>

### H-CLAIMS-LIFECYCLE-584 · Split ledger amounts by cumulative share

`calculation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For a split row copy all context to each successive subcenter. Independently allocate debit and credit in base, account and transaction currencies. Use company ledger debit precision for both base and account values. Use transaction debit precision for the transaction currency or the same company precision if that currency is absent. Start cumulative percentage and all previously allocated values at zero and retain each rounded cumulative result for the next subtraction.

**Conditions**

- Use transaction debit precision for the transaction currency or the same company precision if that currency is absent.

**Steps**

1. For a split row copy all context to each successive subcenter.
2. Independently allocate debit and credit in base, account and transaction currencies.
3. Use company ledger debit precision for both base and account values.
4. Use transaction debit precision for the transaction currency or the same company precision if that currency is absent.
5. Start cumulative percentage and all previously allocated values at zero and retain each rounded cumulative result for the next subtraction.

**Edge cases**

- Start cumulative percentage and all previously allocated values at zero and retain each rounded cumulative result for the next subtraction.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Cumulative amount = round(original × cumulative percent / 100, applicable digits). Current share = round(cumulative amount − previous cumulative amount, applicable digits).

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L210–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L225) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L238–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L238-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [general_ledger.py L257–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L257-L281) `split_gl_entry_by_cost_center_allocation`

---

<a id="h-claims-lifecycle-585"></a>

### H-CLAIMS-LIFECYCLE-585 · Merge and prune forward rows

`calculation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Keep rows flagged to skip merging separately. Otherwise group by account, cost center, party and type, voucher detail, against voucher and type, project, finance book, voucher number, advance type and number and all accounting dimensions, using an empty string for absent keys. Add numeric debits and credits separately to the first match in each currency. After merging drop claim rows whose base debit and credit both round to zero at the company ledger debit precision. The zero exception for Exchange Gain Or Loss journals does not apply to a claim.

**Conditions**

- Keep rows flagged to skip merging separately.
- Otherwise group by account, cost center, party and type, voucher detail, against voucher and type, project, finance book, voucher number, advance type and number and all accounting dimensions, using an empty string for absent keys.
- After merging drop claim rows whose base debit and credit both round to zero at the company ledger debit precision.

**Steps**

1. Keep rows flagged to skip merging separately.
2. Otherwise group by account, cost center, party and type, voucher detail, against voucher and type, project, finance book, voucher number, advance type and number and all accounting dimensions, using an empty string for absent keys.
3. Add numeric debits and credits separately to the first match in each currency.
4. After merging drop claim rows whose base debit and credit both round to zero at the company ledger debit precision.
5. The zero exception for Exchange Gain Or Loss journals does not apply to a claim.

**Edge cases**

- Keep rows flagged to skip merging separately.
- Otherwise group by account, cost center, party and type, voucher detail, against voucher and type, project, finance book, voucher number, advance type and number and all accounting dimensions, using an empty string for absent keys.
- After merging drop claim rows whose base debit and credit both round to zero at the company ledger debit precision.
- The zero exception for Exchange Gain Or Loss journals does not apply to a claim.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Each merged side equals the sum of that side in that currency.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`

---

<a id="h-claims-lifecycle-586"></a>

### H-CLAIMS-LIFECYCLE-586 · Normalize debit and credit signs

`calculation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Treat each base, account and transaction pair independently. If both sides are negative and equal, make both positive. Next, for a negative debit subtract it from credit and zero debit, then for a still-negative credit subtract it from debit and zero credit. Only when `post_net_value` is enabled and both values remain nonzero, subtract the smaller from the larger and clear the smaller, clearing both on equality. Claim ledger rows never set `post_net_value`, so for a claim the netting step does not apply.

**Conditions**

- The claim is being posted forward and the row pairs have been merged.

**Formula**

A net debit is the positive part of debit less credit and a net credit is the positive part of credit less debit.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [expense_claim.py L269–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L269-L287) `ExpenseClaim.get_gl_entries`

---

<a id="h-claims-lifecycle-587"></a>

### H-CLAIMS-LIFECYCLE-587 · Test the posting imbalance

`calculation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For a forward claim batch with multiple rows, after creating payment ledger entries, round each base debit and credit in place at company ledger debit precision and each transaction debit and credit at the transaction debit precision or base precision when currency is absent. Sum signed differences and round base at company digits and transaction at the maximum transaction digits. If absolute base difference is at least one unit of the last decimal place and at most 0.5, construct a rounding adjustment. Repeat the difference calculation and allowance check even if no adjustment was made.

**Conditions**

- For a forward claim batch with multiple rows, after creating payment ledger entries, round each base debit and credit in place at company ledger debit precision and each transaction debit and credit at the transaction debit precision or base precision when currency is absent.
- If absolute base difference is at least one unit of the last decimal place and at most 0.5, construct a rounding adjustment.
- Repeat the difference calculation and allowance check even if no adjustment was made.

**Steps**

1. For a forward claim batch with multiple rows, after creating payment ledger entries, round each base debit and credit in place at company ledger debit precision and each transaction debit and credit at the transaction debit precision or base precision when currency is absent.
2. Sum signed differences and round base at company digits and transaction at the maximum transaction digits.
3. If absolute base difference is at least one unit of the last decimal place and at most 0.5, construct a rounding adjustment.
4. Repeat the difference calculation and allowance check even if no adjustment was made.

**Refused when**

- If the absolute base difference exceeds 0.5 before adjustment, report the unbalanced voucher and difference.
- If it exceeds 0.5 on the second check, again reject the unbalanced voucher.

**Edge cases**

- Repeat the difference calculation and allowance check even if no adjustment was made.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Difference = round(sum of rounded debits less rounded credits). Minimum unit = 1 / 10 ^ precision.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L51-L61) `make_gl_entries`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [general_ledger.py L444–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L450) `save_entries`; [general_ledger.py L510–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L540) `process_debit_credit_difference`; [general_ledger.py L543–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L543-L564) `get_debit_credit_difference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`; [general_ledger.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L576-L581) `raise_debit_credit_not_equal_error`

---

<a id="h-claims-lifecycle-588"></a>

### H-CLAIMS-LIFECYCLE-588 · Book the rounding difference

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Resolve the company rounding account or default expense account, using claim cost center when populated before the company rounding center. For any opening row use the opening rounding account. Remove all existing contributions on the chosen account from the base and transaction differences and round the revised base difference at company precision. Reuse the last matching row, removing it and stopping if the absolute revised base difference is below one minimum unit. Otherwise create a row if needed with first-row voucher, company, posting date and remarks. Clear party and against voucher, use the selected cost center, preserve opening classification and populate dimensions.

**Conditions**

- Resolve the company rounding account or default expense account, using claim cost center when populated before the company rounding center.
- Reuse the last matching row, removing it and stopping if the absolute revised base difference is below one minimum unit.
- Otherwise create a row if needed with first-row voucher, company, posting date and remarks.

**Steps**

1. Resolve the company rounding account or default expense account, using claim cost center when populated before the company rounding center.
2. For any opening row use the opening rounding account.
3. Remove all existing contributions on the chosen account from the base and transaction differences and round the revised base difference at company precision.
4. Reuse the last matching row, removing it and stopping if the absolute revised base difference is below one minimum unit.
5. Otherwise create a row if needed with first-row voucher, company, posting date and remarks.
6. Clear party and against voucher, use the selected cost center, preserve opening classification and populate dimensions.

**Settings**

- Company `round_off_account` falls back to `default_expense_account`. Company `round_off_cost_center` supplies a missing center and `round_off_for_opening` selects the opening account.

**Refused when**

- Without a regular account or fallback require a company rounding account.
- Without a resolved center require the company rounding center.
- For opening entries missing the opening account require it on the company.

**Edge cases**

- Otherwise create a row if needed with first-row voucher, company, posting date and remarks.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rounding account for a negative difference | Rounding account for a positive difference | Absolute revised base difference in company and account currencies and independent signed transaction difference | Forward balancing is skipped in the supplied cancellation batch. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L530–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L530-L531) `process_debit_credit_difference`; [general_ledger.py L584–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L584-L588) `has_opening_entries`; [general_ledger.py L591–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L661) `make_round_off_gle`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

---

<a id="h-claims-lifecycle-589"></a>

### H-CLAIMS-LIFECYCLE-589 · Attach rounding dimensions

`defaulting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

If dimensions exist and every one is defined on the voucher, read their stored header values by voucher name and copy all of them. Otherwise take nonempty defaults only for the company where the account report type is Profit and Loss with the profit-and-loss requirement or Balance Sheet with the balance-sheet requirement. Unmatched defaults do not change the row.

**Conditions**

- If dimensions exist and every one is defined on the voucher, read their stored header values by voucher name and copy all of them.
- Otherwise take nonempty defaults only for the company where the account report type is Profit and Loss with the profit-and-loss requirement or Balance Sheet with the balance-sheet requirement.

**Steps**

1. If dimensions exist and every one is defined on the voucher, read their stored header values by voucher name and copy all of them.
2. Otherwise take nonempty defaults only for the company where the account report type is Profit and Loss with the profit-and-loss requirement or Balance Sheet with the balance-sheet requirement.
3. Unmatched defaults do not change the row.

**Edge cases**

- Otherwise take nonempty defaults only for the company where the account report type is Profit and Loss with the profit-and-loss requirement or Balance Sheet with the balance-sheet requirement.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L652–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L652-L661) `make_round_off_gle`; [general_ledger.py L664–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L664-L691) `update_accounting_dimensions`

---

<a id="h-claims-lifecycle-590"></a>

### H-CLAIMS-LIFECYCLE-590 · Check freeze and closing dates

`validation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

On ordinary forward posting use the first posting date. For reversal use the cancellation date if supplied or assigned by immutable accounting, otherwise the original date. For non-advance adjustments enforce the company freeze date inclusively unless a non-Administrator holds the allowed role. Any opening row requires no submitted Period Closing Voucher for the company. In all cases compare the validation date with the maximum submitted company period end when present.

**Conditions**

- For reversal use the cancellation date if supplied or assigned by immutable accounting, otherwise the original date.
- For non-advance adjustments enforce the company freeze date inclusively unless a non-Administrator holds the allowed role.
- Any opening row requires no submitted Period Closing Voucher for the company.
- In all cases compare the validation date with the maximum submitted company period end when present.

**Steps**

1. On ordinary forward posting use the first posting date.
2. For reversal use the cancellation date if supplied or assigned by immutable accounting, otherwise the original date.
3. For non-advance adjustments enforce the company freeze date inclusively unless a non-Administrator holds the allowed role.
4. Any opening row requires no submitted Period Closing Voucher for the company.
5. In all cases compare the validation date with the maximum submitted company period end when present.

**Settings**

- Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` set the freeze and its exception.

**Refused when**

- For a frozen date without exemption deny changes and report the cutoff.
- For opening entries after any submitted closing voucher refuse a new opening.
- On or before the last closed period end deny posting and report that cutoff.

**Edge cases**

- For reversal use the cancellation date if supplied or assigned by immutable accounting, otherwise the original date.
- Any opening row requires no submitted Period Closing Voucher for the company.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L450–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L450-L459) `save_entries`; [general_ledger.py L742–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L745) `make_reverse_gl_entries`; [general_ledger.py L755–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L775) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [general_ledger.py L873–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L884) `validate_opening_entry_against_pcv`; [general_ledger.py L887–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L887-L899) `validate_against_pcv`

---

<a id="h-claims-lifecycle-591"></a>

### H-CLAIMS-LIFECYCLE-591 · Apply account dimension restrictions

`validation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Join enabled filters to applicable accounts and optionally allowed values. Group by field and account, retaining the first mandatory and restriction flags and collecting all truthy dimension values without explicit ordering. For every matching forward row check mandatory presence first. A populated value must belong to the set in Allow mode and be outside it in other modes. Use the translated field label or a readable form of the field name if metadata is missing.

**Conditions**

- Group by field and account, retaining the first mandatory and restriction flags and collecting all truthy dimension values without explicit ordering.
- A populated value must belong to the set in Allow mode and be outside it in other modes.
- Use the translated field label or a readable form of the field name if metadata is missing.

**Steps**

1. Join enabled filters to applicable accounts and optionally allowed values.
2. Group by field and account, retaining the first mandatory and restriction flags and collecting all truthy dimension values without explicit ordering.
3. For every matching forward row check mandatory presence first.
4. A populated value must belong to the set in Allow mode and be outside it in other modes.
5. Use the translated field label or a readable form of the field name if metadata is missing.

**Refused when**

- When a mandatory value is absent require that dimension for the account.
- In Allow mode reject a supplied unlisted value and identify account and dimension.
- In other modes reject a supplied listed value and identify account and dimension.

**Edge cases**

- Use the translated field label or a readable form of the field name if metadata is missing.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L450–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L450-L459) `save_entries`; [general_ledger.py L914–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L949) `validate_allowed_dimensions`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`

---

<a id="h-claims-lifecycle-592"></a>

### H-CLAIMS-LIFECYCLE-592 · Submit ledger records

`integration` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For each accepted forward row and each qualifying reversal create and submit a GL Entry without permission checks or update notifications. Carry repost, reversal and advance adjustment flags and default outstanding updates to Yes. Ignore links for cancelled rows or immutable accounting. For claim rows check the expense budget after submission only outside reposting and when the entry is marked uncancelled.

**Conditions**

- For each accepted forward row and each qualifying reversal create and submit a GL Entry without permission checks or update notifications.
- For claim rows check the expense budget after submission only outside reposting and when the entry is marked uncancelled.

**Steps**

1. For each accepted forward row and each qualifying reversal create and submit a GL Entry without permission checks or update notifications.
2. Carry repost, reversal and advance adjustment flags and default outstanding updates to Yes.
3. Ignore links for cancelled rows or immutable accounting.
4. For claim rows check the expense budget after submission only outside reposting and when the entry is marked uncancelled.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [general_ledger.py L462–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L462-L480) `make_entry`; [general_ledger.py L845–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L845-L846) `make_reverse_gl_entries`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

---

<a id="h-claims-lifecycle-593"></a>

### H-CLAIMS-LIFECYCLE-593 · Detach an exchange journal

`state` · trigger `on_cancel` · applies to Expense Claim · confidence high

The claim cancellation handler replaces the inherited accounting handler and does not call it, so the shared cancellation of exchange gain or loss journals, which also only covers Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, never runs for a claim. Its unlink step clears the reference and advance fields on the account rows of any journal pointing at the claim, including the exchange journal. The journal itself stays submitted.

**Edge cases**

- A separate caller may arrange linked cancellations before the document handler.

**Porting notes**

- Decide whether cancelling a claim should also reverse its exchange journal.

**Evidence** [expense_claim.py L210–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L210-L225) `ExpenseClaim.on_cancel`; [accounts_controller.py L2410–2427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2427) `AccountsController.on_cancel`; [utils.py L872–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L895) `cancel_exchange_gain_loss_journal`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`

---

<a id="h-claims-lifecycle-594"></a>

### H-CLAIMS-LIFECYCLE-594 · Guard deletion and clean repost references

`validation` · trigger `on_trash` · applies to Expense Claim · confidence high

The claim inherits the accounting deletion handler. Reject cancellation-state deletion under immutable accounting. Otherwise process payment ledger repost items before accounting ledger repost items, by voucher type and number. For each group first check cancelled rows. Remove matches grouped by parent type and name from the respective repost voucher or voucher list, saving parents without permissions, links or submitted-edit validation.

**Conditions**

- Otherwise process payment ledger repost items before accounting ledger repost items, by voucher type and number.
- For each group first check cancelled rows.
- Remove matches grouped by parent type and name from the respective repost voucher or voucher list, saving parents without permissions, links or submitted-edit validation.

**Steps**

1. The claim inherits the accounting deletion handler.
2. Reject cancellation-state deletion under immutable accounting.
3. Otherwise process payment ledger repost items before accounting ledger repost items, by voucher type and number.
4. For each group first check cancelled rows.
5. Remove matches grouped by parent type and name from the respective repost voucher or voucher list, saving parents without permissions, links or submitted-edit validation.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off.

**Refused when**

- If immutable accounting is active refuse deletion of a cancelled transaction.
- For cancelled repost references show parent links and require deleting those reposts first.

**Edge cases**

- Otherwise process payment ledger repost items before accounting ledger repost items, by voucher type and number.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [accounts_controller.py L547–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L594) `AccountsController._remove_references_in_repost_doctypes`; [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

---

<a id="h-claims-lifecycle-595"></a>

### H-CLAIMS-LIFECYCLE-595 · Remove unreconciliation and inventory references

`state` · trigger `on_trash` · applies to Expense Claim · confidence high

After repost cleanup group unreconciliation rows referring to the claim by parent, remove each matching allocation and save without permissions, link or submitted-edit checks. Cancel submitted unreconciliation documents whose voucher number matches the claim name and delete all such documents regardless of type or status. Delete every nonsubmitted serial and batch bundle with this voucher type and number and all batches referencing it by type and name.

**Conditions**

- After repost cleanup group unreconciliation rows referring to the claim by parent, remove each matching allocation and save without permissions, link or submitted-edit checks.

**Steps**

1. After repost cleanup group unreconciliation rows referring to the claim by parent, remove each matching allocation and save without permissions, link or submitted-edit checks.
2. Cancel submitted unreconciliation documents whose voucher number matches the claim name and delete all such documents regardless of type or status.
3. Delete every nonsubmitted serial and batch bundle with this voucher type and number and all batches referencing it by type and name.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [accounts_controller.py L516–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L516-L545) `AccountsController._remove_references_in_unreconcile`; [accounts_controller.py L613–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L613-L615) `AccountsController.on_trash`; [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`

---

<a id="h-claims-lifecycle-596"></a>

### H-CLAIMS-LIFECYCLE-596 · Delete optional ledger history

`state` · trigger `on_trash` · applies to Expense Claim · confidence high

Only when deletion of linked ledgers is enabled remove payment, general, stock and advance payment ledger rows for this voucher type and number. Also remove delinked payment rows pointing against it. Against-side advance ledger deletion requires an advance registration, absent for claims in the HRMS list. Exchange journal deletion is limited to sales and purchase invoices, payments and journals, excluding the claim itself. With the switch off leave these rows alone.

**Conditions**

- Only when deletion of linked ledgers is enabled remove payment, general, stock and advance payment ledger rows for this voucher type and number.
- Against-side advance ledger deletion requires an advance registration, absent for claims in the HRMS list.

**Steps**

1. Only when deletion of linked ledgers is enabled remove payment, general, stock and advance payment ledger rows for this voucher type and number.
2. Also remove delinked payment rows pointing against it.
3. Against-side advance ledger deletion requires an advance registration, absent for claims in the HRMS list.
4. Exchange journal deletion is limited to sales and purchase invoices, payments and journals, excluding the claim itself.
5. With the switch off leave these rows alone.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` defaults off.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [accounts_controller.py L617–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L617-L641) `AccountsController.on_trash`; [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–290](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L290) `<module>`; [accounts_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L269-L274) `<module>`

---

<a id="h-claims-lifecycle-597"></a>

### H-CLAIMS-LIFECYCLE-597 · Check the saved promotion link

`validation` · trigger `validate` · applies to Salary Structure Assignment, Employee Promotion · confidence high

The generated assignment identifies the promotion in a read-only, indexed link shown only when populated and excluded from ordinary duplication. On assignment validation after date checks skip a blank link. Otherwise read employee and document status on the promotion, taking an update lock for an insert or a changed link. Even an unchanged link must still identify a submitted promotion for this employee.

**Conditions**

- The generated assignment identifies the promotion in a read-only, indexed link shown only when populated and excluded from ordinary duplication.
- On assignment validation after date checks skip a blank link.
- Otherwise read employee and document status on the promotion, taking an update lock for an insert or a changed link.
- Even an unchanged link must still identify a submitted promotion for this employee.

**Steps**

1. The generated assignment identifies the promotion in a read-only, indexed link shown only when populated and excluded from ordinary duplication.
2. On assignment validation after date checks skip a blank link.
3. Otherwise read employee and document status on the promotion, taking an update lock for an insert or a changed link.
4. Even an unchanged link must still identify a submitted promotion for this employee.

**Refused when**

- For a missing promotion, another employee or an unsubmitted promotion require a submitted promotion for the assignment employee.

**Edge cases**

- On assignment validation after date checks skip a blank link.
- Otherwise read employee and document status on the promotion, taking an update lock for an insert or a changed link.
- Even an unchanged link must still identify a submitted promotion for this employee.

**Evidence** [employee_promotion.py L217–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L217-L233) `make_salary_structure_assignment`; [salary_structure_assignment.py L89–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L89-L92) `SalaryStructureAssignment.validate`; [salary_structure_assignment.py L136–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L136-L159) `SalaryStructureAssignment.validate_employee_promotion`; [salary_structure_assignment.json L165–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L165-L174) `<module>`

**Tests cited** `TestEmployeePromotion.test_duplicate_of_assignment_drops_promotion_link`, `TestEmployeePromotion.test_assignment_must_match_promotion_employee`

---

<a id="h-claims-lifecycle-598"></a>

### H-CLAIMS-LIFECYCLE-598 · Serialize new salary assignment links

`validation` · trigger `validate` · applies to Salary Structure Assignment, Employee Promotion · confidence high

Only when inserting a linked assignment or changing its promotion, follow the promotion lock with a locking query for assignment names and statuses below cancellation linked to that promotion, excluding this name when supplied. The query has no explicit ordering. A resave retaining the same link skips this duplicate check.

**Conditions**

- Only when inserting a linked assignment or changing its promotion, follow the promotion lock with a locking query for assignment names and statuses below cancellation linked to that promotion, excluding this name when supplied.

**Steps**

1. Only when inserting a linked assignment or changing its promotion, follow the promotion lock with a locking query for assignment names and statuses below cancellation linked to that promotion, excluding this name when supplied.
2. The query has no explicit ordering.
3. A resave retaining the same link skips this duplicate check.

**Refused when**

- If any other draft or submitted assignment is found identify the promotion and first duplicate and deny the save.

**Edge cases**

- The query has no explicit ordering.

**Porting notes**

- Both locking reads belong in the same transaction. The preview and factory checks alone cannot serialize assignment creation.

**Evidence** [employee_promotion.py L217–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L217-L233) `make_salary_structure_assignment`; [salary_structure_assignment.py L140–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L140-L150) `SalaryStructureAssignment.validate_employee_promotion`; [salary_structure_assignment.py L159–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L159-L170) `SalaryStructureAssignment.validate_employee_promotion`; [salary_structure_assignment.py L574–587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L574-L587) `get_promotion_assignments`

**Tests cited** `TestEmployeePromotion.test_assignment_is_created_once`, `TestEmployeePromotion.test_assignment_can_be_cancelled_on_its_own_and_created_again`

---

<a id="h-claims-lifecycle-599"></a>

### H-CLAIMS-LIFECYCLE-599 · Describe the promoted role

`integration` · trigger `called-by:render_promotion_letter_preview` · applies to Employee Promotion · confidence high

Both standard letters retain only changes with a truthy new value. For more than two, preserve row order in a list in the plain letter or a table in the detailed letter, omitting role specifics in the opening. Otherwise use the last designation, grade and department of their respective kinds and describe the remaining changes in order. Prefer the new designation with any grade, then grade alone, else the current employee designation, and use changed department or the promotion department. Show employee name for a supervisor and department name for a department with identifier fallback, user full name for approver fields and raw values otherwise. Both formats state the promotion date.

**Conditions**

- Both standard letters retain only changes with a truthy new value.
- Otherwise use the last designation, grade and department of their respective kinds and describe the remaining changes in order.
- Show employee name for a supervisor and department name for a department with identifier fallback, user full name for approver fields and raw values otherwise.

**Steps**

1. Both standard letters retain only changes with a truthy new value.
2. For more than two, preserve row order in a list in the plain letter or a table in the detailed letter, omitting role specifics in the opening.
3. Otherwise use the last designation, grade and department of their respective kinds and describe the remaining changes in order.
4. Prefer the new designation with any grade, then grade alone, else the current employee designation, and use changed department or the promotion department.
5. Show employee name for a supervisor and department name for a department with identifier fallback, user full name for approver fields and raw values otherwise.
6. Both formats state the promotion date.

**Edge cases**

- Otherwise use the last designation, grade and department of their respective kinds and describe the remaining changes in order.
- Show employee name for a supervisor and department name for a department with identifier fallback, user full name for approver fields and raw values otherwise.

**Evidence** [employee_promotion.js L280–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L280-L299) `<module>`; [promotion_letter.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/print_format/promotion_letter/promotion_letter.json#L13-L13) `<module>`; [promotion_letter_with_salary_break_up.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/print_format/promotion_letter_with_salary_break_up/promotion_letter_with_salary_break_up.json#L13-L13) `<module>`; [promotion_letter_role.html L3–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/templates/includes/promotion_letter_role.html#L3-L54) `<module>`

**Tests cited** `TestEmployeePromotion.test_promotion_letters_render`, `TestEmployeePromotion.test_promotion_letters_name_role_and_team`, `TestEmployeePromotion.test_promotion_letters_name_two_changes_and_list_more`

---

<a id="h-claims-lifecycle-600"></a>

### H-CLAIMS-LIFECYCLE-600 · Select letter pay and terms

`integration` · trigger `called-by:render_promotion_letter_preview` · applies to Employee Promotion · confidence high

Only a truthy revised annual cost displays compensation, including the prior cost when truthy and formatting money in salary currency. The detailed version includes component, cycle and annual values. The plain version omits that table and shows estimated pretax take-home only for a truthy cycle amount on a final summary row, using lowercased structure frequency or monthly. Sanitize terms only when nonempty after removing tags and trimming in the plain letter or removing the editor wrapper, closing division tags and empty break paragraphs and trimming in the detailed letter. Both include acceptance and signature content, using the Employee name linked to the owner’s user or the owner’s full name as signatory.

**Conditions**

- Only a truthy revised annual cost displays compensation, including the prior cost when truthy and formatting money in salary currency.
- The plain version omits that table and shows estimated pretax take-home only for a truthy cycle amount on a final summary row, using lowercased structure frequency or monthly.
- Sanitize terms only when nonempty after removing tags and trimming in the plain letter or removing the editor wrapper, closing division tags and empty break paragraphs and trimming in the detailed letter.

**Steps**

1. Only a truthy revised annual cost displays compensation, including the prior cost when truthy and formatting money in salary currency.
2. The detailed version includes component, cycle and annual values.
3. The plain version omits that table and shows estimated pretax take-home only for a truthy cycle amount on a final summary row, using lowercased structure frequency or monthly.
4. Sanitize terms only when nonempty after removing tags and trimming in the plain letter or removing the editor wrapper, closing division tags and empty break paragraphs and trimming in the detailed letter.
5. Both include acceptance and signature content, using the Employee name linked to the owner’s user or the owner’s full name as signatory.

**Edge cases**

- Sanitize terms only when nonempty after removing tags and trimming in the plain letter or removing the editor wrapper, closing division tags and empty break paragraphs and trimming in the detailed letter.

**Evidence** [employee_promotion.js L280–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L280-L299) `<module>`; [promotion_letter.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/print_format/promotion_letter/promotion_letter.json#L13-L13) `<module>`; [promotion_letter_with_salary_break_up.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/print_format/promotion_letter_with_salary_break_up/promotion_letter_with_salary_break_up.json#L13-L13) `<module>`

**Tests cited** `TestEmployeePromotion.test_promotion_letters_render`

---
