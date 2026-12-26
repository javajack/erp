---
title: "E-ACC-SINV: rules 361 to 480"
description: "Rule catalogue for Sales invoice and point of sale, part 4 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 7 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-361"></a>

### E-ACC-SINV-361 · Select overdue rows

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping. Map sale customer address and payment schedule parent and detail references to Dunning. Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty. Forward `ignore_permissions` to mapping. The mapping forwards the optional target and has no explicit submitted-invoice validation. The bypass defaults off.

**Conditions**

- Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping.
- Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty.

**Steps**

1. Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping.
2. Map sale customer address and payment schedule parent and detail references to Dunning.
3. Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty.
4. Forward `ignore_permissions` to mapping.

**Porting notes**

- The callable accepts a permission bypass argument.

**Evidence** [sales_invoice.py L3835–3843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3835-L3843) `create_dunning`; [sales_invoice.py L3886–3907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3886-L3907) `create_dunning`; [sales_invoice.py L3836–3842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3836-L3842) `create_dunning`; [sales_invoice.py L3886–3907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3886-L3907) `create_dunning`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-362"></a>

### E-ACC-SINV-362 · Dunning defaults

`calculation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

When a company default Dunning Type exists set type, interest rate, income account, center and source language. Convert its numeric fee without explicit rounding. Otherwise leave defaults alone. The default lookup specifies no order. A zero conversion rate has no division guard.

**Conditions**

- When a company default Dunning Type exists set type, interest rate, income account, center and source language.
- Convert its numeric fee without explicit rounding.
- Otherwise leave defaults alone.

**Steps**

1. When a company default Dunning Type exists set type, interest rate, income account, center and source language.
2. Convert its numeric fee without explicit rounding.
3. Otherwise leave defaults alone.

**Formula**

Target fee equals type fee divided by target `conversion_rate`.

**Evidence** [sales_invoice.py L3845–3854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3845-L3854) `create_dunning.postprocess_dunning`

---

<a id="e-acc-sinv-363"></a>

### E-ACC-SINV-363 · Apply unallocated funds to installments

`calculation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs. Allocate the positive excess of summed term balances over invoice outstanding in ascending due date then index order. Update matching sale and schedule rows and remove those nonpositive at row precision. Use all source terms for allocation even if the mapped selection is smaller. Leave unrelated target rows intact and store the unrounded residual before the precision test.

**Conditions**

- When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs.

**Steps**

1. When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs.
2. Allocate the positive excess of summed term balances over invoice outstanding in ascending due date then index order.
3. Update matching sale and schedule rows and remove those nonpositive at row precision.

**Formula**

Each allocation equals the smaller of current term balance and unused excess. Subtract it from both.

**Evidence** [sales_invoice.py L3856–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3856-L3862) `create_dunning.postprocess_dunning`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`; [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`

---

<a id="e-acc-sinv-364"></a>

### E-ACC-SINV-364 · Opening debt and final reminder

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ. Validate the target then generate letter text only with a default type.

**Conditions**

- For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ.
- Validate the target then generate letter text only with a default type.

**Steps**

1. For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ.
2. Validate the target then generate letter text only with a default type.

**Refused when**

- An empty overdue table blocks creation because no overdue amounts remain.

**Evidence** [sales_invoice.py L3864–3884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3864-L3884) `create_dunning.postprocess_dunning`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`

---

<a id="e-acc-sinv-365"></a>

### E-ACC-SINV-365 · Multi-invoice payment protection

`validation` · trigger `on_cancel` · applies to Sales Invoice · confidence high

When automatic invoice payment unlinking is active, use the original for a linked return and the current name otherwise. For each negative matching reference of a submitted payment, regardless of reference type, check the whole payment. Block cancellation and link every match with more than one reference, retaining repeats, until the user cancels and amends those payments.

**Conditions**

- Automatic payment unlinking is enabled.
- Only negative matching allocations on submitted payments trigger inspection. A payment with multiple references blocks cancellation.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` defaults on.

**Refused when**

- Any such payment blocks cancellation and the user must cancel and amend the listed payments to release the allocation.

**Evidence** [sales_invoice.py L3910–3951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3910-L3951) `check_if_return_invoice_linked_with_payment_entry`; [sales_invoice.py L732–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L732-L734) `SalesInvoice.on_cancel`; [accounts_settings.json L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L154-L159) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-366"></a>

### E-ACC-SINV-366 · POS Closing Entry · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

POS Closing Entry is a submittable document. The schema always marks the following fields as required — `period_start_date`, `period_end_date`, `posting_date`, `company`, `pos_profile`, `user`, `pos_opening_entry`, `posting_time`. Change tracking is enabled.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L3-L3) `<module>`; [pos_closing_entry.json L43–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L43-L184) `<module>`; [pos_closing_entry.json L185–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L255) `<module>`; [pos_closing_entry.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L259-L259) `<module>`; [pos_closing_entry.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L269-L269) `<module>`; [pos_closing_entry.json L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L316-L319) `<module>`

---

<a id="e-acc-sinv-367"></a>

### E-ACC-SINV-367 · POS Closing Entry · document identifier

`naming` · trigger `autoname` · applies to POS Closing Entry · confidence high

Generate names from `POS-CLO-.YYYY.-.#####` with a year component and a five-place sequence.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L3-L3) `<module>`; [pos_closing_entry.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L259-L259) `<module>`; [pos_closing_entry.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L269-L269) `<module>`; [pos_closing_entry.json L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L316-L319) `<module>`

---

<a id="e-acc-sinv-368"></a>

### E-ACC-SINV-368 · POS Closing Entry · declared role grants

`permission` · trigger `permission` · applies to POS Closing Entry · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L272–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L272-L314) `<module>`

---

<a id="e-acc-sinv-369"></a>

### E-ACC-SINV-369 · POS Closing Entry · Apply the section collapse condition to section_break_13

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

On the POS Closing Entry form, evaluate the collapse condition for `section_break_13` when `docstatus` equals 0. Otherwise the section condition is inactive.

**Conditions**

- The form evaluates `docstatus` equals 0.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L122–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L122-L127) `<module>`

---

<a id="e-acc-sinv-370"></a>

### E-ACC-SINV-370 · POS Closing Entry · Show failure_description_section

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

On the POS Closing Entry form, show `failure_description_section`, `error_message` when `error_message` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `error_message` is true or populated.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L201–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L201-L215) `<module>`

---

<a id="e-acc-sinv-371"></a>

### E-ACC-SINV-371 · POS Closing Entry · Apply the section collapse condition to failure_description_section

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

On the POS Closing Entry form, evaluate the collapse condition for `failure_description_section` when `error_message` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `error_message` is true or populated.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L201-L208) `<module>`

---

<a id="e-acc-sinv-372"></a>

### E-ACC-SINV-372 · POS Closing Entry · initial values

`defaulting` · trigger `before_insert` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines initial values. Initialize `grand_total`, `net_total` to `0`. Initialize `period_end_date`, `posting_date` to `Today`. Initialize `status` to `Draft`. Initialize `posting_time` to `Now`.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L52–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L52-L59) `<module>`; [pos_closing_entry.json L64–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L64-L71) `<module>`; [pos_closing_entry.json L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L128-L141) `<module>`; [pos_closing_entry.json L185–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L195) `<module>`; [pos_closing_entry.json L216–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L216-L223) `<module>`

---

<a id="e-acc-sinv-373"></a>

### E-ACC-SINV-373 · POS Closing Entry · linked defaults

`defaulting` · trigger `client` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines linked defaults. Populate `period_start_date` from `pos_opening_entry.period_start_date`. Populate `company` from `pos_opening_entry.company` only if empty. Populate `pos_profile` from `pos_opening_entry.pos_profile` only if empty. Populate `user` from `pos_opening_entry.user`.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L43–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L43-L51) `<module>`; [pos_closing_entry.json L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L77-L86) `<module>`; [pos_closing_entry.json L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L91-L110) `<module>`

---

<a id="e-acc-sinv-374"></a>

### E-ACC-SINV-374 · POS Closing Entry · changes after submission

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines changes after submission. The schema permits post-submission updates to `status` subject to access and validation.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L185–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L195) `<module>`

---

<a id="e-acc-sinv-375"></a>

### E-ACC-SINV-375 · POS Closing Entry · copy exclusions

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines copy exclusions. Omit `amended_from`, `posting_time` when copying the document.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L168–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L168-L176) `<module>`; [pos_closing_entry.json L216–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L216-L223) `<module>`

---

<a id="e-acc-sinv-376"></a>

### E-ACC-SINV-376 · POS Closing Entry Detail · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry Detail · confidence high

POS Closing Entry Detail is a child table. The schema always marks the following fields as required — `mode_of_payment`, `opening_amount`, `closing_amount`. Change tracking is enabled.

**Evidence** [pos_closing_entry_detail.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.py#L8-L9) `<module>`; [pos_closing_entry_detail.json L15–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L15-L59) `<module>`; [pos_closing_entry_detail.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L64-L64) `<module>`; [pos_closing_entry_detail.json L68–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L68-L71) `<module>`

---

<a id="e-acc-sinv-377"></a>

### E-ACC-SINV-377 · POS Closing Entry Detail · initial values

`defaulting` · trigger `before_insert` · applies to POS Closing Entry Detail · confidence high

Count opening, closing, expected and difference amounts in company currency. Only closing is editable among these amounts and defaults to zero.

**Evidence** [pos_closing_entry_detail.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.py#L8-L9) `<module>`; [pos_closing_entry_detail.json L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L48-L56) `<module>`; [pos_closing_entry_detail.json L19–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L19-L56) `<module>`

---

<a id="e-acc-sinv-378"></a>

### E-ACC-SINV-378 · POS Closing Entry Taxes · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry Taxes · confidence high

POS Closing Entry Taxes is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_closing_entry_taxes.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.py#L8-L9) `<module>`; [pos_closing_entry_taxes.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L12-L28) `<module>`; [pos_closing_entry_taxes.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L33-L33) `<module>`; [pos_closing_entry_taxes.json L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L38-L41) `<module>`

---

<a id="e-acc-sinv-379"></a>

### E-ACC-SINV-379 · POS Customer Group · record structure

`data-model` · trigger `validate` · applies to POS Customer Group · confidence high

POS Customer Group is a child table. The schema always marks the following fields as required — `customer_group`.

**Evidence** [pos_customer_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.py#L8-L9) `<module>`; [pos_customer_group.json L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L11-L20) `<module>`; [pos_customer_group.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L25-L25) `<module>`; [pos_customer_group.json L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L29-L30) `<module>`

---

<a id="e-acc-sinv-380"></a>

### E-ACC-SINV-380 · POS Field · record structure

`data-model` · trigger `validate` · applies to POS Field · confidence high

POS Field is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_field.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.py#L9-L10) `<module>`; [pos_field.json L18–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L18-L67) `<module>`; [pos_field.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L72-L72) `<module>`; [pos_field.json L76–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L76-L79) `<module>`

---

<a id="e-acc-sinv-381"></a>

### E-ACC-SINV-381 · POS Field · initial values

`defaulting` · trigger `before_insert` · applies to POS Field · confidence high

The POS Field schema defines initial values. Initialize `reqd`, `read_only` to `0`.

**Evidence** [pos_field.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.py#L9-L10) `<module>`; [pos_field.json L45–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L45-L56) `<module>`

---

<a id="e-acc-sinv-382"></a>

### E-ACC-SINV-382 · POS Invoice · record structure

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

POS Invoice is a submittable document. The schema always marks the following fields as required — `naming_series`, `is_pos`, `company`, `posting_date`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `base_net_total`, `base_grand_total`, `grand_total`, `debit_to`. Change tracking is enabled. The title comes from `customer_name`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L5-L5) `<module>`; [pos_invoice.json L198–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L198-L340) `<module>`; [pos_invoice.json L341–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L341-L483) `<module>`; [pos_invoice.json L484–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L484-L626) `<module>`; [pos_invoice.json L627–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L627-L772) `<module>`; [pos_invoice.json L773–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L773-L915) `<module>`; [pos_invoice.json L916–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L916-L1062) `<module>`; [pos_invoice.json L1063–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1063-L1205) `<module>`; [pos_invoice.json L1206–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1348) `<module>`; [pos_invoice.json L1349–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1349-L1495) `<module>`; [pos_invoice.json L1496–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1496-L1638) `<module>`; [pos_invoice.json L1643–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1643-L1643) `<module>`; [pos_invoice.json L1698–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1698-L1703) `<module>`

---

<a id="e-acc-sinv-383"></a>

### E-ACC-SINV-383 · POS Invoice · document identifier

`naming` · trigger `autoname` · applies to POS Invoice · confidence high

Use the required, set-once `naming_series` field to generate the invoice name. The permitted patterns in order are `ACC-PSINV-.YYYY.-`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L5-L5) `<module>`; [pos_invoice.json L203–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L203-L215) `<module>`; [pos_invoice.json L1638–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1638-L1638) `<module>`; [pos_invoice.json L1643–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1643-L1643) `<module>`; [pos_invoice.json L1698–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1698-L1703) `<module>`

**Tests cited** `TestPOSInvoice.test_change_naming_series`

---

<a id="e-acc-sinv-384"></a>

### E-ACC-SINV-384 · POS Invoice · declared role grants

`permission` · trigger `permission` · applies to POS Invoice · confidence high

Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level. Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level. Accounts Manager has read, write rights at level 1. All has read rights at level 1. Sales Manager has read, select rights at the default level. Sales User has read, select rights at the default level.

**Conditions**

- Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level.
- Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level.
- Accounts Manager has read, write rights at level 1.
- All has read rights at level 1.
- Sales Manager has read, select rights at the default level.
- Sales User has read, select rights at the default level.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1646–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1646-L1694) `<module>`

---

<a id="e-acc-sinv-385"></a>

### E-ACC-SINV-385 · POS Invoice · Show customer_name

`data-model` · trigger `client` · applies to POS Invoice · confidence high

Require a customer to display the fetched read-only customer name and the collapsible currency and additional information sections. The currency section has a separate collapse dependency requiring a populated currency different from the company currency. The additional information section has no separate collapse predicate.

**Conditions**

- Visibility requires a customer. The collapse test requires a foreign currency.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L228–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L228-L239) `<module>`; [pos_invoice.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L499-L506) `<module>`; [pos_invoice.json L1302–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1302-L1308) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-386"></a>

### E-ACC-SINV-386 · POS Invoice · Show pos_profile

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, apply the visibility dependency to `pos_profile`, `cash_bank_account`, `base_change_amount`, `change_amount`, `account_for_change_amount`, `write_off_outstanding_amount_automatically` when `is_pos` is true or populated. Otherwise the visibility condition is false. The cash or bank account also has a hidden flag. Neither change amount copies forward. The base amount is read-only in company currency and the other uses invoice currency.

**Conditions**

- `is_pos` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L258–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L258-L265) `<module>`; [pos_invoice.json L1094–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1094-L1104) `<module>`; [pos_invoice.json L1148–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1148-L1157) `<module>`; [pos_invoice.json L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1162-L1178) `<module>`; [pos_invoice.json L1206–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1213) `<module>`

---

<a id="e-acc-sinv-387"></a>

### E-ACC-SINV-387 · POS Invoice · Show update_billed_amount_in_sales_order

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `update_billed_amount_in_sales_order`, `update_billed_amount_in_delivery_note` when `is_return` is true or populated and `return_against` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_return` is true or populated and `return_against` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L352–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L352-L358) `<module>`; [pos_invoice.json L1538–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1538-L1544) `<module>`

---

<a id="e-acc-sinv-388"></a>

### E-ACC-SINV-388 · POS Invoice · Show set_posting_time

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `set_posting_time` when `docstatus` equals 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `docstatus` equals 0.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L313–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L313-L320) `<module>`

---

<a id="e-acc-sinv-389"></a>

### E-ACC-SINV-389 · POS Invoice · Show return_against

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `return_against` when `return_against` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `return_against` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L341–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L341-L351) `<module>`

---

<a id="e-acc-sinv-390"></a>

### E-ACC-SINV-390 · POS Invoice · Apply the section collapse condition to currency_and_price_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `currency_and_price_list` when currency is set and differs from the company currency. Otherwise the section condition is inactive.

**Conditions**

- The form evaluates currency is set and differs from the company currency.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L499-L506) `<module>`

---

<a id="e-acc-sinv-391"></a>

### E-ACC-SINV-391 · POS Invoice · Show set_warehouse

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `set_warehouse` when `update_stock` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `update_stock` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L575–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L575-L582) `<module>`

---

<a id="e-acc-sinv-392"></a>

### E-ACC-SINV-392 · POS Invoice · Show last_scanned_warehouse

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `last_scanned_warehouse` when `last_scanned_warehouse` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `last_scanned_warehouse` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1597–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1597-L1603) `<module>`

---

<a id="e-acc-sinv-393"></a>

### E-ACC-SINV-393 · POS Invoice · Show packing_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `packing_list`, `packed_items` when `packed_items` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `packed_items` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L627–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L627-L642) `<module>`

---

<a id="e-acc-sinv-394"></a>

### E-ACC-SINV-394 · POS Invoice · Apply the section collapse condition to time_sheet_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `time_sheet_list` when `total_billing_amount` exceeds 0. Otherwise the section condition is inactive.

**Conditions**

- The form evaluates `total_billing_amount` exceeds 0.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L649–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L649-L655) `<module>`

---

<a id="e-acc-sinv-395"></a>

### E-ACC-SINV-395 · POS Invoice · Apply the section collapse condition to section_break_49

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `section_break_49` when `discount_amount` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `discount_amount` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L876–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L876-L882) `<module>`

---

<a id="e-acc-sinv-396"></a>

### E-ACC-SINV-396 · POS Invoice · Show coupon_code

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `coupon_code` when `coupon_code` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `coupon_code` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1523–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1523-L1530) `<module>`

---

<a id="e-acc-sinv-397"></a>

### E-ACC-SINV-397 · POS Invoice · Show payments_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payments_section` when `is_pos` strictly equals 1 or `advances` and `advances.length` exceeds 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `is_pos` strictly equals 1 or `advances` and `advances.length` exceeds 0.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1087–1093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1087-L1093) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-398"></a>

### E-ACC-SINV-398 · POS Invoice · Show payments

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payments` when `is_pos` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `is_pos` strictly equals 1.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1105–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1105-L1112) `<module>`

---

<a id="e-acc-sinv-399"></a>

### E-ACC-SINV-399 · POS Invoice · Show paid_amount

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `paid_amount` when `is_pos` is true or populated or `redeem_loyalty_points` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is true or populated or `redeem_loyalty_points` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1130–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1130-L1141) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-400"></a>

### E-ACC-SINV-400 · POS Invoice · Apply the section collapse condition to advances_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `advances_section` when `advances` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `advances` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1031–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1031-L1040) `<module>`

---

<a id="e-acc-sinv-401"></a>

### E-ACC-SINV-401 · POS Invoice · Show get_advances

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `get_advances` when `allocate_advances_automatically` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `allocate_advances_automatically` is false or empty.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1047–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1047-L1053) `<module>`

---

<a id="e-acc-sinv-402"></a>

### E-ACC-SINV-402 · POS Invoice · Show column_break4

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `column_break4` when `grand_total` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `grand_total` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1179–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1179-L1187) `<module>`

---

<a id="e-acc-sinv-403"></a>

### E-ACC-SINV-403 · POS Invoice · Apply the section collapse condition to column_break4

`data-model` · trigger `client` · applies to POS Invoice · confidence high

Visibility of the collapsible Write Off section requires a populated grand total. The separate collapse dependency tests the write-off amount.

**Conditions**

- The visibility test requires a truthy grand total and the collapse test requires a truthy write-off amount.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1179–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1179-L1187) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-404"></a>

### E-ACC-SINV-404 · POS Invoice · Lock write_off_amount

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, lock `write_off_amount` when `write_off_outstanding_amount_automatically` is true or populated. Otherwise this condition imposes no edit restriction.

**Conditions**

- `write_off_outstanding_amount_automatically` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1188–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1188-L1196) `<module>`

---

<a id="e-acc-sinv-405"></a>

### E-ACC-SINV-405 · POS Invoice · Show loyalty_points

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `loyalty_points`, `loyalty_amount`, `loyalty_redemption_account`, `loyalty_redemption_cost_center` when `redeem_loyalty_points` is true or populated. Otherwise the visibility condition is false. Points are integral and the amount is read-only in company currency. None of the four fields copies forward or explicitly allows submitted changes.

**Conditions**

- `redeem_loyalty_points` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L820–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L820-L837) `<module>`; [pos_invoice.json L860–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L860-L875) `<module>`

---

<a id="e-acc-sinv-406"></a>

### E-ACC-SINV-406 · POS Invoice · Apply the section collapse condition to payment_schedule_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `payment_schedule_section` when `is_pos` is false or empty and `is_return` is false or empty. Otherwise the section condition is inactive.

**Conditions**

- `is_pos` is false or empty and `is_return` is false or empty.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1063–1068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1063-L1068) `<module>`

---

<a id="e-acc-sinv-407"></a>

### E-ACC-SINV-407 · POS Invoice · Show payment_terms_template

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payment_terms_template`, `payment_schedule` when `is_pos` is false or empty and `is_return` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is false or empty and `is_return` is false or empty.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1069–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1069-L1086) `<module>`

---

<a id="e-acc-sinv-408"></a>

### E-ACC-SINV-408 · POS Invoice · Apply the section collapse condition to terms_section_break

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `terms_section_break` when `terms` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `terms` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1232–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1232-L1238) `<module>`

---

<a id="e-acc-sinv-409"></a>

### E-ACC-SINV-409 · POS Invoice · Apply the section collapse condition to customer_po_details

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `customer_po_details` when `po_no` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `po_no` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L385–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L385-L391) `<module>`

---

<a id="e-acc-sinv-410"></a>

### E-ACC-SINV-410 · POS Invoice · Apply the section collapse condition to sales_team_section_break

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `sales_team_section_break` when `sales_partner` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `sales_partner` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1404–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1404-L1413) `<module>`

---

<a id="e-acc-sinv-411"></a>

### E-ACC-SINV-411 · POS Invoice · Apply the section collapse condition to section_break2

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, evaluate the collapse condition for `section_break2` when `sales_team` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `sales_team` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1447–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1447-L1454) `<module>`

---

<a id="e-acc-sinv-412"></a>

### E-ACC-SINV-412 · POS Invoice · Show update_auto_repeat_reference

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `update_auto_repeat_reference` when `auto_repeat` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `auto_repeat` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1496–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1496-L1502) `<module>`

---

<a id="e-acc-sinv-413"></a>

### E-ACC-SINV-413 · POS Invoice · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice · confidence high

The POS Invoice schema defines initial values. Initialize `is_return`, `set_posting_time`, `update_billed_amount_in_sales_order`, `ignore_pricing_rule`, `update_stock`, `total_billing_amount`, `redeem_loyalty_points`, `allocate_advances_automatically`, `write_off_outstanding_amount_automatically`, `group_same_items`, `is_discounted` to `0`. Initialize `is_pos`, `update_billed_amount_in_delivery_note` to `1`. Initialize `posting_date` to `Today`. Initialize `posting_time` to `Now`. Initialize `apply_discount_on` to `Grand Total`. Initialize `status` to `Draft`. Initialize `is_opening` to `No`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L247–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L247-L257) `<module>`; [pos_invoice.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L266-L273) `<module>`; [pos_invoice.json L291–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L291-L320) `<module>`; [pos_invoice.json L352–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L352-L358) `<module>`; [pos_invoice.json L561–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L561-L569) `<module>`; [pos_invoice.json L590–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L590-L598) `<module>`; [pos_invoice.json L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L663-L671) `<module>`; [pos_invoice.json L838–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L838-L845) `<module>`; [pos_invoice.json L883–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L883-L890) `<module>`; [pos_invoice.json L1041–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1041-L1046) `<module>`; [pos_invoice.json L1206–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1213) `<module>`; [pos_invoice.json L1271–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1271-L1278) `<module>`; [pos_invoice.json L1325–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1325-L1332) `<module>`; [pos_invoice.json L1338–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1338-L1348) `<module>`; [pos_invoice.json L1379–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1379-L1388) `<module>`; [pos_invoice.json L1538–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1538-L1544) `<module>`

---

<a id="e-acc-sinv-414"></a>

### E-ACC-SINV-414 · POS Invoice · linked defaults

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice schema defines linked defaults. Populate `customer_name` from `customer.customer_name`. Populate `loyalty_program` from `customer.loyalty_program`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L228–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L228-L239) `<module>`; [pos_invoice.json L850–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L850-L859) `<module>`

---

<a id="e-acc-sinv-415"></a>

### E-ACC-SINV-415 · POS Invoice · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines changes after submission. The schema permits post-submission updates to `po_no`, `po_date`, `letter_head`, `group_same_items`, `select_print_heading`, `sales_team`, `from_date`, `to_date`, `auto_repeat`, `update_auto_repeat_reference`, `consolidated_invoice`, `title` subject to access and validation.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L392–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L392-L399) `<module>`; [pos_invoice.json L404–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L404-L409) `<module>`; [pos_invoice.json L1261–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1261-L1278) `<module>`; [pos_invoice.json L1290–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1290-L1301) `<module>`; [pos_invoice.json L1455–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1455-L1464) `<module>`; [pos_invoice.json L1470–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1470-L1502) `<module>`; [pos_invoice.json L1514–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1514-L1522) `<module>`; [pos_invoice.json L1628–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1628-L1635) `<module>`

---

<a id="e-acc-sinv-416"></a>

### E-ACC-SINV-416 · POS Invoice · field precision

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines field precision. Use 9 decimal places for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L517–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L517-L527) `<module>`; [pos_invoice.json L552–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L552-L560) `<module>`

---

<a id="e-acc-sinv-417"></a>

### E-ACC-SINV-417 · POS Invoice · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines copy exclusions. Omit `naming_series`, `is_return`, `posting_date`, `posting_time`, `due_date`, `amended_from`, `return_against`, `po_no`, `ignore_pricing_rule`, `other_charges_calculation`, `loyalty_points`, `loyalty_amount`, `redeem_loyalty_points`, `loyalty_program`, `loyalty_redemption_account`, `loyalty_redemption_cost_center`, `base_rounding_adjustment`, `rounding_adjustment`, `outstanding_amount`, `payment_terms_template`, `payment_schedule`, `base_paid_amount`, `paid_amount`, `base_change_amount`, `change_amount`, `write_off_amount`, `base_write_off_amount`, `select_print_heading`, `is_discounted`, `status`, `party_account_currency`, `remarks`, `from_date`, `to_date`, `auto_repeat`, `against_income_account`, `consolidated_invoice`, `item_wise_tax_details`, `title` when copying the document.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L203–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L203-L215) `<module>`; [pos_invoice.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L266-L273) `<module>`; [pos_invoice.json L291–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L291-L312) `<module>`; [pos_invoice.json L321–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L321-L351) `<module>`; [pos_invoice.json L392–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L392-L399) `<module>`; [pos_invoice.json L561–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L561-L569) `<module>`; [pos_invoice.json L779–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L779-L787) `<module>`; [pos_invoice.json L820–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L820-L845) `<module>`; [pos_invoice.json L850–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L850-L875) `<module>`; [pos_invoice.json L934–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L934-L942) `<module>`; [pos_invoice.json L982–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L982-L990) `<module>`; [pos_invoice.json L1020–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1020-L1030) `<module>`; [pos_invoice.json L1069–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1069-L1086) `<module>`; [pos_invoice.json L1117–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1117-L1125) `<module>`; [pos_invoice.json L1130–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1130-L1141) `<module>`; [pos_invoice.json L1148–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1148-L1157) `<module>`; [pos_invoice.json L1162–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1162-L1170) `<module>`; [pos_invoice.json L1188–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1188-L1205) `<module>`; [pos_invoice.json L1290–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1290-L1301) `<module>`; [pos_invoice.json L1325–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1325-L1332) `<module>`; [pos_invoice.json L1338–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1338-L1348) `<module>`; [pos_invoice.json L1369–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1369-L1378) `<module>`; [pos_invoice.json L1395–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1395-L1403) `<module>`; [pos_invoice.json L1470–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1470-L1495) `<module>`; [pos_invoice.json L1503–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1503-L1522) `<module>`; [pos_invoice.json L1604–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1604-L1612) `<module>`; [pos_invoice.json L1628–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1628-L1635) `<module>`

---

<a id="e-acc-sinv-418"></a>

### E-ACC-SINV-418 · POS Invoice · link permission exceptions

`permission` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines link permission exceptions. Skip user permission filtering for `amended_from`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L329–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L329-L340) `<module>`

---

<a id="e-acc-sinv-419"></a>

### E-ACC-SINV-419 · POS Invoice Item · record structure

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

POS Invoice Item is a child table. The schema always marks the following fields as required — `item_name`, `uom`, `conversion_factor`, `rate`, `amount`, `base_rate`, `base_amount`, `income_account`, `cost_center`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L3-L3) `<module>`; [pos_invoice_item.json L112–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L112-L258) `<module>`; [pos_invoice_item.json L259–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L259-L407) `<module>`; [pos_invoice_item.json L408–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L408-L555) `<module>`; [pos_invoice_item.json L556–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L695) `<module>`; [pos_invoice_item.json L696–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L696-L840) `<module>`; [pos_invoice_item.json L841–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L883) `<module>`; [pos_invoice_item.json L888–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L888-L888) `<module>`; [pos_invoice_item.json L893–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L893-L894) `<module>`

---

<a id="e-acc-sinv-420"></a>

### E-ACC-SINV-420 · POS Invoice Item · document identifier

`naming` · trigger `autoname` · applies to POS Invoice Item · confidence high

Use a random hash name for each child record. The schema declares no business numbering series for the item.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L3-L3) `<module>`; [pos_invoice_item.json L883–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L883-L883) `<module>`; [pos_invoice_item.json L888–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L888-L888) `<module>`; [pos_invoice_item.json L893–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L893-L894) `<module>`

---

<a id="e-acc-sinv-421"></a>

### E-ACC-SINV-421 · POS Invoice Item · Show has_item_scanned

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `has_item_scanned` when `barcode` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `barcode` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L833–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L833-L840) `<module>`

---

<a id="e-acc-sinv-422"></a>

### E-ACC-SINV-422 · POS Invoice Item · Show margin_type

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

Use price list rate as the visibility dependency for margin type and both discount inputs. Margin type allows blank, percentage or amount. Discount percentage has precision two and discount amount uses document currency.

**Conditions**

- A truthy list rate controls visibility of all three inputs.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L285–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L285-L292) `<module>`; [pos_invoice_item.json L313–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L313-L329) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-423"></a>

### E-ACC-SINV-423 · POS Invoice Item · Show margin_rate_or_amount

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `margin_rate_or_amount` when `margin_type` is true or populated and `price_list_rate` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L293–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L293-L299) `<module>`

---

<a id="e-acc-sinv-424"></a>

### E-ACC-SINV-424 · POS Invoice Item · Show rate_with_margin

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `rate_with_margin`, `base_rate_with_margin` when `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L300–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L300-L308) `<module>`; [pos_invoice_item.json L330–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L330-L338) `<module>`

---

<a id="e-acc-sinv-425"></a>

### E-ACC-SINV-425 · POS Invoice Item · Apply the section collapse condition to drop_ship

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, evaluate the collapse condition for `drop_ship` when `delivered_by_supplier` equals 1. Otherwise the section condition is inactive.

**Conditions**

- The form evaluates `delivered_by_supplier` equals 1.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L456–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L456-L462) `<module>`

---

<a id="e-acc-sinv-426"></a>

### E-ACC-SINV-426 · POS Invoice Item · Show finance_book

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `finance_book` when `asset` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `asset` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L506–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L506-L512) `<module>`

---

<a id="e-acc-sinv-427"></a>

### E-ACC-SINV-427 · POS Invoice Item · Show deferred_revenue_account

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `deferred_revenue_account`, `service_stop_date`, `service_start_date`, `service_end_date` when `enable_deferred_revenue` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `enable_deferred_revenue` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L531–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L531-L545) `<module>`; [pos_invoice_item.json L556–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L569) `<module>`

---

<a id="e-acc-sinv-428"></a>

### E-ACC-SINV-428 · POS Invoice Item · Apply the section collapse condition to warehouse_and_reference

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, evaluate the collapse condition for `warehouse_and_reference` when `serial_no` is true or populated or `batch_no` is true or populated. Otherwise the section condition is inactive.

**Conditions**

- `serial_no` is true or populated or `batch_no` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L602–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L602-L608) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-429"></a>

### E-ACC-SINV-429 · POS Invoice Item · Show quality_inspection

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `quality_inspection` when `__islocal` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `__islocal` is false or empty.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L629–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L629-L635) `<module>`

---

<a id="e-acc-sinv-430"></a>

### E-ACC-SINV-430 · POS Invoice Item · Show serial_and_batch_bundle

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `serial_and_batch_bundle` when `use_serial_batch_fields` strictly equals 0 or `serial_and_batch_bundle`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 0 or `serial_and_batch_bundle`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L841–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L849) `<module>`

---

<a id="e-acc-sinv-431"></a>

### E-ACC-SINV-431 · POS Invoice Item · Show incoming_rate

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `incoming_rate` when parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- Parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L648–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L657) `<module>`

---

<a id="e-acc-sinv-432"></a>

### E-ACC-SINV-432 · POS Invoice Item · Show section_break_tlhi

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `section_break_tlhi`, `serial_no`, `batch_no` when `use_serial_batch_fields` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 1.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L636–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L636-L643) `<module>`; [pos_invoice_item.json L666–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L666-L674) `<module>`; [pos_invoice_item.json L856–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L856-L860) `<module>`

---

<a id="e-acc-sinv-433"></a>

### E-ACC-SINV-433 · POS Invoice Item · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines initial values. Initialize `is_free_item`, `delivered_by_supplier`, `is_fixed_asset`, `enable_deferred_revenue`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `use_serial_batch_fields`, `mapped_additional_discount_amount` to `0`. Initialize `cost_center` to `:Company`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L408-L415) `<module>`; [pos_invoice_item.json L463–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L463-L470) `<module>`; [pos_invoice_item.json L489–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L489-L498) `<module>`; [pos_invoice_item.json L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L546-L551) `<module>`; [pos_invoice_item.json L658–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L658-L665) `<module>`; [pos_invoice_item.json L779–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L779-L791) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`; [pos_invoice_item.json L825–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L825-L840) `<module>`; [pos_invoice_item.json L850–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L850-L855) `<module>`; [pos_invoice_item.json L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L871-L881) `<module>`

---

<a id="e-acc-sinv-434"></a>

### E-ACC-SINV-434 · POS Invoice Item · linked defaults

`defaulting` · trigger `client` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines linked defaults. Populate `image` from `item_code.image`. Populate `grant_commission` from `item_code.grant_commission`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L193-L199) `<module>`; [pos_invoice_item.json L825–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L825-L832) `<module>`

---

<a id="e-acc-sinv-435"></a>

### E-ACC-SINV-435 · POS Invoice Item · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines changes after submission. The schema permits post-submission updates to `service_stop_date`, `actual_batch_qty`, `actual_qty`, `page_break` subject to access and validation.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L538-L545) `<module>`; [pos_invoice_item.json L685–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L685-L705) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`

---

<a id="e-acc-sinv-436"></a>

### E-ACC-SINV-436 · POS Invoice Item · lower bounds

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines lower bounds. Require a nonnegative value for `incoming_rate`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L648–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L657) `<module>`

---

<a id="e-acc-sinv-437"></a>

### E-ACC-SINV-437 · POS Invoice Item · field precision

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines field precision. Use 2 decimal places for `discount_percentage`. Use 9 decimal places for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L239–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L239-L246) `<module>`; [pos_invoice_item.json L313–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L313-L322) `<module>`; [pos_invoice_item.json L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L871-L881) `<module>`

---

<a id="e-acc-sinv-438"></a>

### E-ACC-SINV-438 · POS Invoice Item · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines copy exclusions. Omit `stock_qty`, `is_fixed_asset`, `asset`, `service_stop_date`, `service_start_date`, `service_end_date`, `target_warehouse`, `incoming_rate`, `allow_zero_valuation_rate`, `actual_batch_qty`, `sales_order`, `so_detail`, `delivery_note`, `dn_detail`, `page_break`, `pos_invoice_item`, `serial_and_batch_bundle` when copying the document.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L247-L254) `<module>`; [pos_invoice_item.json L489–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L489-L505) `<module>`; [pos_invoice_item.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L538-L545) `<module>`; [pos_invoice_item.json L556–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L569) `<module>`; [pos_invoice_item.json L619–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L619-L628) `<module>`; [pos_invoice_item.json L648–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L665) `<module>`; [pos_invoice_item.json L685–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L685-L695) `<module>`; [pos_invoice_item.json L712–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L712-L735) `<module>`; [pos_invoice_item.json L740–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L740-L763) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`; [pos_invoice_item.json L816–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L816-L824) `<module>`; [pos_invoice_item.json L841–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L849) `<module>`

---

<a id="e-acc-sinv-439"></a>

### E-ACC-SINV-439 · POS Invoice Item · link permission exceptions

`permission` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines link permission exceptions. Skip user permission filtering for `target_warehouse`, `pos_invoice_item`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L619–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L619-L628) `<module>`; [pos_invoice_item.json L816–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L816-L824) `<module>`

---

<a id="e-acc-sinv-440"></a>

### E-ACC-SINV-440 · POS Invoice Merge Log · record structure

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

POS Invoice Merge Log is a submittable document. The schema always marks the following fields as required — `posting_date`, `customer`, `pos_invoices`, `merge_invoices_based_on`, `posting_time`, `company`. Change tracking is enabled.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L26–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L26-L128) `<module>`; [pos_invoice_merge_log.json L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L132-L132) `<module>`; [pos_invoice_merge_log.json L137–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L137-L137) `<module>`; [pos_invoice_merge_log.json L196–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L196-L199) `<module>`

---

<a id="e-acc-sinv-441"></a>

### E-ACC-SINV-441 · POS Invoice Merge Log · declared role grants

`permission` · trigger `permission` · applies to POS Invoice Merge Log · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales User has create, delete, email, export, print, read, report, share, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales User has create, delete, email, export, print, read, report, share, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L139–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L139-L194) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-442"></a>

### E-ACC-SINV-442 · POS Invoice Merge Log · Show customer_group

`data-model` · trigger `client` · applies to POS Invoice Merge Log · confidence high

On the POS Invoice Merge Log form, show `customer_group` when `merge_invoices_based_on` equals 'Customer Group'. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `merge_invoices_based_on` equals 'Customer Group'.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L104–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L104-L111) `<module>`

---

<a id="e-acc-sinv-443"></a>

### E-ACC-SINV-443 · POS Invoice Merge Log · Require customer_group

`data-model` · trigger `client` · applies to POS Invoice Merge Log · confidence high

On the POS Invoice Merge Log form, require `customer_group` when `merge_invoices_based_on` equals 'Customer Group'. Otherwise this condition imposes no requirement.

**Conditions**

- The form evaluates `merge_invoices_based_on` equals 'Customer Group'.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L104–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L104-L111) `<module>`

---

<a id="e-acc-sinv-444"></a>

### E-ACC-SINV-444 · POS Invoice Merge Log · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

The POS Invoice Merge Log schema defines changes after submission. The schema permits post-submission updates to `consolidated_invoice`, `consolidated_credit_note` subject to access and validation.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L67–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L67-L74) `<module>`; [pos_invoice_merge_log.json L79–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L79-L86) `<module>`

---

<a id="e-acc-sinv-445"></a>

### E-ACC-SINV-445 · POS Invoice Merge Log · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

The POS Invoice Merge Log schema defines copy exclusions. Omit `amended_from`, `posting_time` when copying the document.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L58-L66) `<module>`; [pos_invoice_merge_log.json L112–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L112-L118) `<module>`

---

<a id="e-acc-sinv-446"></a>

### E-ACC-SINV-446 · POS Invoice Reference · record structure

`data-model` · trigger `validate` · applies to POS Invoice Reference · confidence high

POS Invoice Reference is a child table. The schema always marks the following fields as required — `pos_invoice`, `customer`, `posting_date`, `grand_total`. Change tracking is enabled.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L17–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L17-L71) `<module>`; [pos_invoice_reference.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L76-L76) `<module>`; [pos_invoice_reference.json L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L80-L83) `<module>`

---

<a id="e-acc-sinv-447"></a>

### E-ACC-SINV-447 · POS Invoice Reference · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice Reference · confidence high

The POS Invoice Reference schema defines initial values. Initialize `is_return` to `0`.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L54-L61) `<module>`

---

<a id="e-acc-sinv-448"></a>

### E-ACC-SINV-448 · POS Invoice Reference · linked defaults

`defaulting` · trigger `client` · applies to POS Invoice Reference · confidence high

The POS Invoice Reference schema defines linked defaults. Populate `customer` from `pos_invoice.customer`. Populate `posting_date` from `pos_invoice.posting_date`. Populate `grand_total` from `pos_invoice.grand_total`. Populate `is_return` from `pos_invoice.is_return`. Populate `return_against` from `pos_invoice.return_against`.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L29–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L29-L69) `<module>`

---

<a id="e-acc-sinv-449"></a>

### E-ACC-SINV-449 · POS Item Group · record structure

`data-model` · trigger `validate` · applies to POS Item Group · confidence high

POS Item Group is a child table. The schema always marks the following fields as required — `item_group`.

**Evidence** [pos_item_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.py#L8-L9) `<module>`; [pos_item_group.json L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L11-L20) `<module>`; [pos_item_group.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L25-L25) `<module>`; [pos_item_group.json L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L29-L30) `<module>`

---

<a id="e-acc-sinv-450"></a>

### E-ACC-SINV-450 · POS Opening Entry · record structure

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

Follow the POS-OPE prefix with the year and a zero-padded five-place counter. Require start, posting date, company, profile, cashier and opening balances. Default posting to today, manual posting-date selection off and status Draft. End date, amendment origin, status and closing reference are read-only, with the latter two allowing submitted updates. Enable submission and change tracking.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L3-L3) `<module>`; [pos_opening_entry.json L28–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L28-L134) `<module>`; [pos_opening_entry.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L139-L139) `<module>`; [pos_opening_entry.json L184–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L184-L187) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-451"></a>

### E-ACC-SINV-451 · POS Opening Entry · document identifier

`naming` · trigger `autoname` · applies to POS Opening Entry · confidence high

Generate names from `POS-OPE-.YYYY.-.#####` with a year component and a five-place sequence.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L3-L3) `<module>`; [pos_opening_entry.json L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L134-L134) `<module>`; [pos_opening_entry.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L139-L139) `<module>`; [pos_opening_entry.json L184–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L184-L187) `<module>`

---

<a id="e-acc-sinv-452"></a>

### E-ACC-SINV-452 · POS Opening Entry · declared role grants

`permission` · trigger `permission` · applies to POS Opening Entry · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L141–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L141-L183) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-453"></a>

### E-ACC-SINV-453 · POS Opening Entry · initial values

`defaulting` · trigger `before_insert` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines initial values. Initialize `set_posting_date` to `0`. Initialize `posting_date` to `Today`. Initialize `status` to `Draft`.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L46-L53) `<module>`; [pos_opening_entry.json L98–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L98-L113) `<module>`

---

<a id="e-acc-sinv-454"></a>

### E-ACC-SINV-454 · POS Opening Entry · changes after submission

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines changes after submission. The schema permits post-submission updates to `status`, `pos_closing_entry` subject to access and validation.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L104–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L104-L120) `<module>`

---

<a id="e-acc-sinv-455"></a>

### E-ACC-SINV-455 · POS Opening Entry · copy exclusions

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines copy exclusions. Omit `amended_from` when copying the document.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L89-L97) `<module>`

---

<a id="e-acc-sinv-456"></a>

### E-ACC-SINV-456 · POS Opening Entry Detail · record structure

`data-model` · trigger `validate` · applies to POS Opening Entry Detail · confidence high

POS Opening Entry Detail is a child table. The schema always marks the following fields as required — `mode_of_payment`, `opening_amount`. Change tracking is enabled.

**Evidence** [pos_opening_entry_detail.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.py#L9-L10) `<module>`; [pos_opening_entry_detail.json L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L12-L30) `<module>`; [pos_opening_entry_detail.json L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L35-L35) `<module>`; [pos_opening_entry_detail.json L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L39-L42) `<module>`

---

<a id="e-acc-sinv-457"></a>

### E-ACC-SINV-457 · POS Opening Entry Detail · initial values

`defaulting` · trigger `before_insert` · applies to POS Opening Entry Detail · confidence high

The POS Opening Entry Detail schema defines initial values. Initialize `opening_amount` to `0`.

**Evidence** [pos_opening_entry_detail.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.py#L9-L10) `<module>`; [pos_opening_entry_detail.json L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L20-L28) `<module>`

---

<a id="e-acc-sinv-458"></a>

### E-ACC-SINV-458 · POS Payment Method · record structure

`data-model` · trigger `validate` · applies to POS Payment Method · confidence high

POS Payment Method is a child table. The schema always marks the following fields as required — `mode_of_payment`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L38) `<module>`; [pos_payment_method.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L43-L43) `<module>`; [pos_payment_method.json L47–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L47-L48) `<module>`

---

<a id="e-acc-sinv-459"></a>

### E-ACC-SINV-459 · POS Payment Method · Show default

`data-model` · trigger `client` · applies to POS Payment Method · confidence high

On the POS Payment Method form, show `default` when parent `doctype` equals `POS Profile`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates parent `doctype` equals `POS Profile`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L20) `<module>`

---

<a id="e-acc-sinv-460"></a>

### E-ACC-SINV-460 · POS Payment Method · initial values

`defaulting` · trigger `before_insert` · applies to POS Payment Method · confidence high

The POS Payment Method schema defines initial values. Initialize `default`, `allow_in_returns` to `0`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L20) `<module>`; [pos_payment_method.json L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L29-L35) `<module>`

---

<a id="e-acc-sinv-461"></a>

### E-ACC-SINV-461 · POS Profile · record structure

`data-model` · trigger `validate` · applies to POS Profile · confidence high

POS Profile is a standalone non-submittable document. The schema always marks the following fields as required — `company`, `payments`, `currency`, `write_off_account`, `write_off_cost_center`, `warehouse`, `write_off_limit`. Renaming is allowed.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L3-L4) `<module>`; [pos_profile.json L89–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L89-L234) `<module>`; [pos_profile.json L235–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L235-L380) `<module>`; [pos_profile.json L381–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L381-L525) `<module>`; [pos_profile.json L526–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L526-L547) `<module>`; [pos_profile.json L578–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L578) `<module>`; [pos_profile.json L606–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L606-L607) `<module>`

---

<a id="e-acc-sinv-462"></a>

### E-ACC-SINV-462 · POS Profile · document identifier

`naming` · trigger `autoname` · applies to POS Profile · confidence high

The user supplies the record name. The schema also permits renaming after creation.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L3-L4) `<module>`; [pos_profile.json L578–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L578) `<module>`; [pos_profile.json L606–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L606-L607) `<module>`

---

<a id="e-acc-sinv-463"></a>

### E-ACC-SINV-463 · POS Profile · declared role grants

`permission` · trigger `permission` · applies to POS Profile · confidence high

Accounts Manager has create, delete, email, print, read, report, share, write rights at the default level. Accounts User has email, print, read, report rights at the default level. Sales Manager has select rights at the default level.

**Conditions**

- Accounts Manager has create, delete, email, print, read, report, share, write rights at the default level.
- Accounts User has email, print, read, report rights at the default level.
- Sales Manager has select rights at the default level.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L581–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L581-L604) `<module>`

---

<a id="e-acc-sinv-464"></a>

### E-ACC-SINV-464 · POS Profile · Show warehouse

`data-model` · trigger `client` · applies to POS Profile · confidence high

On the POS Profile form, show `warehouse` when `update_stock` is true or populated. Otherwise the visibility condition is false. The hidden, read-only stock flag defaults on. The warehouse field has an unconditional required flag.

**Conditions**

- `update_stock` is true or populated.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L318–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L318-L327) `<module>`; [pos_profile.json L334–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L334-L341) `<module>`

---

<a id="e-acc-sinv-465"></a>

### E-ACC-SINV-465 · POS Profile · initial values

`defaulting` · trigger `before_insert` · applies to POS Profile · confidence high

The POS Profile schema defines initial values. Initialize `disabled`, `ignore_pricing_rule`, `hide_unavailable_items`, `hide_images`, `auto_add_item_to_cart`, `allow_rate_change`, `allow_discount_change`, `validate_stock_on_save`, `disable_rounded_total`, `print_receipt_on_order_complete`, `allow_partial_payment` to `0`. Initialize `update_stock`, `write_off_limit`, `set_grand_total_to_default_mop` to `1`. Initialize `apply_discount_on` to `Grand Total`. Initialize `action_on_new_invoice` to `Always Ask`.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L89-L94) `<module>`; [pos_profile.json L290–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L290-L296) `<module>`; [pos_profile.json L328–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L328-L371) `<module>`; [pos_profile.json L381–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L381-L401) `<module>`; [pos_profile.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L423-L428) `<module>`; [pos_profile.json L437–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L437-L456) `<module>`

---

<a id="e-acc-sinv-466"></a>

### E-ACC-SINV-466 · POS Profile · linked defaults

`defaulting` · trigger `client` · applies to POS Profile · confidence high

The POS Profile schema defines linked defaults. Populate `country` from `company.country`.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L114-L119) `<module>`

---

<a id="e-acc-sinv-467"></a>

### E-ACC-SINV-467 · Printing field flags on a non-submittable profile

`data-model` · trigger `validate` · applies to POS Profile · confidence high

The schema marks letter head and print heading as allowable submitted updates. POS Profile itself is not declared submittable, so these flags do not establish a normal post-submission workflow. The profile uses a name set by the user.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L181–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L181-L190) `<module>`; [pos_profile.json L204–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L204-L212) `<module>`; [pos_profile.json L578–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L609) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-468"></a>

### E-ACC-SINV-468 · POS Profile User · record structure

`data-model` · trigger `validate` · applies to POS Profile User · confidence high

POS Profile User is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_profile_user.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.py#L8-L9) `<module>`; [pos_profile_user.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L12-L27) `<module>`; [pos_profile_user.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L32-L32) `<module>`; [pos_profile_user.json L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L36-L39) `<module>`

---

<a id="e-acc-sinv-469"></a>

### E-ACC-SINV-469 · POS Profile User · initial values

`defaulting` · trigger `before_insert` · applies to POS Profile User · confidence high

The POS Profile User schema defines initial values. Initialize `default` to `0`.

**Evidence** [pos_profile_user.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.py#L8-L9) `<module>`; [pos_profile_user.json L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L12-L18) `<module>`

---

<a id="e-acc-sinv-470"></a>

### E-ACC-SINV-470 · POS Search Fields · record structure

`data-model` · trigger `validate` · applies to POS Search Fields · confidence high

POS Search Fields is a child table. The schema always marks the following fields as required — `field`. Change tracking is enabled.

**Evidence** [pos_search_fields.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.py#L9-L10) `<module>`; [pos_search_fields.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.json#L12-L28) `<module>`; [pos_search_fields.json L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.json#L33-L39) `<module>`

---

<a id="e-acc-sinv-471"></a>

### E-ACC-SINV-471 · POS Settings · record structure

`data-model` · trigger `validate` · applies to POS Settings · confidence high

POS Settings is a singleton. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L16–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L16-L51) `<module>`; [pos_settings.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L55-L55) `<module>`; [pos_settings.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L60-L60) `<module>`; [pos_settings.json L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L90-L93) `<module>`

---

<a id="e-acc-sinv-472"></a>

### E-ACC-SINV-472 · POS Settings · declared role grants

`permission` · trigger `permission` · applies to POS Settings · confidence high

System Manager has email, print, read, share, write rights at the default level. Accounts Manager has email, print, read, share, write rights at the default level. Accounts User has read rights at the default level. Sales User has read rights at the default level.

**Conditions**

- System Manager has email, print, read, share, write rights at the default level.
- Accounts Manager has email, print, read, share, write rights at the default level.
- Accounts User has read rights at the default level.
- Sales User has read rights at the default level.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L62–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L62-L87) `<module>`

**Tests cited** `TestPOSSettings.test_pos_settings_write_access_is_limited_to_managers`, `TestPOSSettings.test_only_managers_can_change_pos_settings`

---

<a id="e-acc-sinv-473"></a>

### E-ACC-SINV-473 · POS Settings · initial values

`defaulting` · trigger `before_insert` · applies to POS Settings · confidence high

The POS Settings schema defines initial values. Initialize `post_change_gl_entries` to `0`. Initialize `invoice_type` to `Sales Invoice`.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L28-L35) `<module>`; [pos_settings.json L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L44-L51) `<module>`

---

<a id="e-acc-sinv-474"></a>

### E-ACC-SINV-474 · Sales Invoice · record structure

`data-model` · trigger `validate` · applies to Sales Invoice · confidence high

Sales Invoice is a submittable document. The schema always marks the following fields as required — `naming_series`, `customer`, `company`, `posting_date`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `base_net_total`, `base_grand_total`, `grand_total`, `debit_to`. Change tracking is enabled. The title comes from `customer_name`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L4-L4) `<module>`; [sales_invoice.json L246–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L246-L381) `<module>`; [sales_invoice.json L382–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L382-L526) `<module>`; [sales_invoice.json L527–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L527-L670) `<module>`; [sales_invoice.json L671–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L671-L818) `<module>`; [sales_invoice.json L819–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L819-L964) `<module>`; [sales_invoice.json L965–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L965-L1106) `<module>`; [sales_invoice.json L1107–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1107-L1250) `<module>`; [sales_invoice.json L1251–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1251-L1396) `<module>`; [sales_invoice.json L1397–1541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1397-L1541) `<module>`; [sales_invoice.json L1542–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1542-L1678) `<module>`; [sales_invoice.json L1679–1823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1679-L1823) `<module>`; [sales_invoice.json L1824–1970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1824-L1970) `<module>`; [sales_invoice.json L1971–2117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1971-L2117) `<module>`; [sales_invoice.json L2118–2262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2118-L2262) `<module>`; [sales_invoice.json L2263–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2263-L2358) `<module>`; [sales_invoice.json L2363–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2363-L2363) `<module>`; [sales_invoice.json L2374–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2374-L2374) `<module>`; [sales_invoice.json L2420–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2425) `<module>`

---

<a id="e-acc-sinv-475"></a>

### E-ACC-SINV-475 · Sales Invoice · document identifier

`naming` · trigger `autoname` · applies to Sales Invoice · confidence high

Use the required, set-once `naming_series` field to generate the invoice name. The permitted patterns in order are `ACC-SINV-.YYYY.-` and `ACC-SINV-RET-.YYYY.-`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L4-L4) `<module>`; [sales_invoice.json L253–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L253-L267) `<module>`; [sales_invoice.json L2363–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2363-L2363) `<module>`; [sales_invoice.json L2374–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2374-L2374) `<module>`; [sales_invoice.json L2420–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2425) `<module>`

**Tests cited** `TestSalesInvoice.test_sales_invoice_change_naming_series`

---

<a id="e-acc-sinv-476"></a>

### E-ACC-SINV-476 · Sales Invoice · declared role grants

`permission` · trigger `permission` · applies to Sales Invoice · confidence high

Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level. Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level. Accounts Manager has read, write rights at level 1. All has read rights at level 1.

**Conditions**

- Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level.
- Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level.
- Accounts Manager has read, write rights at level 1.
- All has read rights at level 1.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2377–2415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2377-L2415) `<module>`

---

<a id="e-acc-sinv-477"></a>

### E-ACC-SINV-477 · Sales Invoice · Show customer_name

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

Require a customer to display the fetched read-only customer name and the collapsible currency and additional information sections. The currency section has a separate collapse dependency requiring a populated currency different from the company currency. The additional information section has no separate collapse predicate.

**Conditions**

- Visibility requires a customer. The collapse test requires a foreign currency.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L283–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L283-L296) `<module>`; [sales_invoice.json L616–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L616-L625) `<module>`; [sales_invoice.json L1613–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1613-L1621) `<module>`

---

<a id="e-acc-sinv-478"></a>

### E-ACC-SINV-478 · Sales Invoice · Show set_posting_time

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `set_posting_time` when `docstatus` equals 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `docstatus` equals 0.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L410–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L410-L420) `<module>`

---

<a id="e-acc-sinv-479"></a>

### E-ACC-SINV-479 · Sales Invoice · Show pos_profile

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, apply the visibility dependency to `pos_profile`, `cash_bank_account`, `section_break_88`, `base_change_amount`, `change_amount`, `account_for_change_amount`, `write_off_section`, `write_off_outstanding_amount_automatically` when `is_pos` is true or populated. Otherwise the visibility condition is false. The cash or bank account also has a hidden flag. Neither change amount copies forward. The base amount is read-only in company currency and the other uses invoice currency.

**Conditions**

- `is_pos` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L331–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L331-L340) `<module>`; [sales_invoice.json L1355–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1355-L1368) `<module>`; [sales_invoice.json L1417–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1417-L1437) `<module>`; [sales_invoice.json L1444–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1444-L1465) `<module>`; [sales_invoice.json L1488–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1488-L1497) `<module>`; [sales_invoice.json L2074–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2074-L2084) `<module>`

---

<a id="e-acc-sinv-480"></a>

### E-ACC-SINV-480 · Sales Invoice · Show is_consolidated

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `is_consolidated` when `is_pos` is true or populated and `is_consolidated` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is true or populated and `is_consolidated` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1872–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1872-L1879) `<module>`

---
