---
title: "E-ACC-PAY: rules 481 to 537"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pay-481"></a>

### E-ACC-PAY-481 · Gateway navigation

`integration` · trigger `called-by:get_data` · applies to Payment Gateway Account · confidence high

Show requests through `payment_gateway_account` and subscription plans through `payment_gateway` on the gateway dashboard.

**Evidence** [payment_gateway_account_dashboard.py L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account_dashboard.py#L1-L6) `get_data`

---

<a id="e-acc-pay-482"></a>

### E-ACC-PAY-482 · Order navigation

`integration` · trigger `called-by:get_data` · applies to Payment Order · confidence high

Use `payment_order` as the shared link to payments and journals from the order dashboard.

**Evidence** [payment_order_dashboard.py L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order_dashboard.py#L1-L5) `get_data`

---

<a id="e-acc-pay-483"></a>

### E-ACC-PAY-483 · Request navigation

`integration` · trigger `called-by:get_data` · applies to Payment Request · confidence high

Show entries and orders under payments. Internal lookup uses references with `payment_request` for entries and `payment_order` for orders.

**Conditions**

- Internal lookup uses references with `payment_request` for entries and `payment_order` for orders.

**Evidence** [payment_request_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request_dashboard.py#L4-L14) `get_data`

---

<a id="e-acc-pay-484"></a>

### E-ACC-PAY-484 · Term navigation

`integration` · trigger `called-by:get_data` · applies to Payment Term · confidence high

Use `payment_term` to link sales and purchase invoices and orders, quotations and payment terms templates.

**Evidence** [payment_term_dashboard.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term_dashboard.py#L4-L12) `get_data`

---

<a id="e-acc-pay-485"></a>

### E-ACC-PAY-485 · Template navigation

`integration` · trigger `called-by:get_data` · applies to Payment Terms Template · confidence high

Use `payment_terms_template` for sales and purchase invoices and orders and quotations. Customers, suppliers and their groups link by `payment_terms` instead.

**Evidence** [payment_terms_template_dashboard.py L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template_dashboard.py#L4-L19) `get_data`

---

<a id="e-acc-pay-486"></a>

### E-ACC-PAY-486 · Log navigation

`integration` · trigger `called-by:get_data` · applies to Process Payment Reconciliation · confidence high

Find related Process Payment Reconciliation Log records through their `process_pr` link.

**Evidence** [process_payment_reconciliation_dashboard.py L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation_dashboard.py#L4-L15) `get_data`

---

<a id="e-acc-pay-487"></a>

### E-ACC-PAY-487 · Dimension offsets

`posting` · trigger `called-by:make_gl_entries` · applies to Payment Entry, GL Entry · confidence high

Before posting a nonempty payment batch outside cancellation, select enabled accounting dimensions whose company detail enables automatic balancing and whose values across the rows have more than one distinct value. Without any such dimensions leave the batch unchanged. Otherwise append a copy of each original row for each qualifying dimension using its offsetting account and cached currency. Clear party, party type and target identity and record the dimension in the remarks. Divide the opposite base and transaction sides by the number of qualifying dimensions and use the resulting base amounts also as account amounts.

**Conditions**

- The ledger map contains payment entries.
- Before posting a nonempty payment batch outside cancellation, select enabled accounting dimensions whose company detail enables automatic balancing and whose values across the rows have more than one distinct value.
- Without any such dimensions leave the batch unchanged.
- Otherwise append a copy of each original row for each qualifying dimension using its offsetting account and cached currency.

**Steps**

1. Before posting a nonempty payment batch outside cancellation, select enabled accounting dimensions whose company detail enables automatic balancing and whose values across the rows have more than one distinct value.
2. Without any such dimensions leave the batch unchanged.
3. Otherwise append a copy of each original row for each qualifying dimension using its offsetting account and cached currency.
4. Clear party, party type and target identity and record the dimension in the remarks.
5. Divide the opposite base and transaction sides by the number of qualifying dimensions and use the resulting base amounts also as account amounts.

**Settings**

- Accounting Dimension Detail `automatically_post_balancing_accounting_entry` enables automatic offsets in its company.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Offsetting ledger for source credit | Offsetting ledger for source debit | Original opposing amount divided equally among eligible dimensions in base and transaction currencies | Swap sides when reversing posted rows |

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L51) `make_gl_entries`; [general_ledger.py L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L110) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L113-L138) `get_accounting_dimensions_for_offsetting_entry`; [general_ledger.py L808–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L808-L846) `make_reverse_gl_entries`

---

<a id="e-acc-pay-488"></a>

### E-ACC-PAY-488 · Closed periods

`validation` · trigger `called-by:make_gl_entries,make_reverse_gl_entries` · applies to Payment Entry, GL Entry · confidence high

For a nonempty payment posting or cancellation, use the first ledger row’s company, voucher type and posting date to look for an enabled period with the type marked closed and the date inside the inclusive period. Cancellation still checks the input row even when the reversal has a different effective date. Allow the operation without a match or if the first matching period specifies an exempt role that the current user holds. Otherwise reject posting or cancellation and identify the closed period.

**Conditions**

- The ledger map contains payment entries.
- For a nonempty payment posting or cancellation, use the first ledger row’s company, voucher type and posting date to look for an enabled period with the type marked closed and the date inside the inclusive period.
- Cancellation still checks the input row even when the reversal has a different effective date.
- Allow the operation without a match or if the first matching period specifies an exempt role that the current user holds.
- Otherwise reject posting or cancellation and identify the closed period.

**Steps**

1. For a nonempty payment posting or cancellation, use the first ledger row’s company, voucher type and posting date to look for an enabled period with the type marked closed and the date inside the inclusive period.
2. Cancellation still checks the input row even when the reversal has a different effective date.
3. Allow the operation without a match or if the first matching period specifies an exempt role that the current user holds.
4. Otherwise reject posting or cancellation and identify the closed period.

**Settings**

- Accounting Period `exempted_role` allows members to pass the period check.

**Refused when**

- If the period is closed for this voucher type and the user lacks an applicable exemption, block posting or cancellation and name the closed period.

**Porting notes**

- The query gives no ordering for overlapping periods.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L51) `make_gl_entries`; [general_ledger.py L160–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L191) `validate_accounting_period`; [general_ledger.py L755–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L768) `make_reverse_gl_entries`

---

<a id="e-acc-pay-489"></a>

### E-ACC-PAY-489 · Disabled posting accounts

`validation` · trigger `called-by:make_gl_entries` · applies to Payment Entry, GL Entry · confidence high

Outside cancellation, check all named accounts in the payment map after dimension offsets and period validation. Intersect these accounts with disabled leaf accounts of the first row’s company. An empty intersection passes. If any used ledger is in that set, block posting and list the disabled accounts.

**Conditions**

- The ledger map contains payment entries.
- Outside cancellation, check all named accounts in the payment map after dimension offsets and period validation.
- Intersect these accounts with disabled leaf accounts of the first row’s company.
- If any used ledger is in that set, block posting and list the disabled accounts.

**Steps**

1. Outside cancellation, check all named accounts in the payment map after dimension offsets and period validation.
2. Intersect these accounts with disabled leaf accounts of the first row’s company.
3. An empty intersection passes.
4. If any used ledger is in that set, block posting and list the disabled accounts.

**Refused when**

- If any used ledger is in that set, block posting and list the disabled accounts.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L51) `make_gl_entries`; [general_ledger.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L157) `validate_disabled_accounts`

---

<a id="e-acc-pay-490"></a>

### E-ACC-PAY-490 · Select cost center distribution

`defaulting` · trigger `called-by:process_gl_map` · applies to Payment Entry, GL Entry · confidence high

For each row in a nonempty payment map, before merging, find the latest submitted allocation for its main cost center and the first row’s company effective on or before the first row’s posting date. Break equal effective dates by newest creation and read percentages in child index order. Without allocation rows retain the original row. Otherwise check the main center budget on the difference of separately rounded debit and credit unless reposting. Assign the company round-off ledger wholly to the first child center and split all other accounts.

**Conditions**

- The input payment map is nonempty.
- For each row in a nonempty payment map, before merging, find the latest submitted allocation for its main cost center and the first row’s company effective on or before the first row’s posting date.
- Without allocation rows retain the original row.
- Otherwise check the main center budget on the difference of separately rounded debit and credit unless reposting.

**Steps**

1. For each row in a nonempty payment map, before merging, find the latest submitted allocation for its main cost center and the first row’s company effective on or before the first row’s posting date.
2. Break equal effective dates by newest creation and read percentages in child index order.
3. Without allocation rows retain the original row.
4. Otherwise check the main center budget on the difference of separately rounded debit and credit unless reposting.
5. Assign the company round-off ledger wholly to the first child center and split all other accounts.

**Porting notes**

- The lookup is cached for the request.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `<module>`

---

<a id="e-acc-pay-491"></a>

### E-ACC-PAY-491 · Cumulative allocation rounding

`calculation` · trigger `called-by:distribute_gl_based_on_cost_center_allocation` · applies to Payment Entry, GL Entry · confidence high

For each payment row use the latest submitted allocation for its main center and the first row’s company effective by the first row’s posting date, breaking date ties by newest creation. Process children in index order. Keep rows without allocation. Unless reposting, call the main-center budget check with expense as rounded debit less rounded credit. Move the whole round-off account row to the first child. Otherwise split each side independently by the rounded product of the original field and cumulative percentage divided by 100 less the prior rounded result (initially zero), rounding the difference again. Use a truthy supplied precision or company-currency debit precision for base and account values and transaction debit precision when transaction currency exists. Without transaction currency use the same precision as for base amounts. Each share is a copy assigned to the corresponding child center. The expense comparison uses debit and credit each rounded separately at the effective base precision. No check or split is made when the selected allocation has no children.

**Conditions**

- A nonempty payment map is being processed.
- Only rows with allocation children undergo the main budget check outside reposting, and only non-round-off rows split.
- A supplied precision of zero falls back to the company debit precision.

**Formula**

For each field, cumulative amount = round(original amount × running percentage / 100, field precision). Child amount = round(cumulative amount − preceding cumulative amount, field precision), starting with zero allocated.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L248–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L255) `<module>`; [general_ledger.py L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L257-L280) `split_gl_entry_by_cost_center_allocation`; [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-492"></a>

### E-ACC-PAY-492 · Merge payment ledger inputs

`calculation` · trigger `called-by:process_gl_map` · applies to Payment Entry, GL Entry · confidence high

When merging is enabled, append rows marked `_skip_merge` directly. For each other row compare account, cost center, party and type, voucher detail, target number and type, project, finance book, voucher number, advance type and number, and every accounting dimension, substituting empty text for absent keys. Add matching rows into the first match, retaining its other attributes. Append each unmatched row. Drop payment rows when both base sides round to zero at supplied precision or, if false, company currency debit precision. Disabling the merge skips this grouping and zero filter.

**Conditions**

- The input payment map is nonempty.
- When merging is enabled, append rows marked `_skip_merge` directly.
- Drop payment rows when both base sides round to zero at supplied precision or, if false, company currency debit precision.
- Disabling the merge skips this grouping and zero filter.

**Steps**

1. When merging is enabled, append rows marked `_skip_merge` directly.
2. For each other row compare account, cost center, party and type, voucher detail, target number and type, project, finance book, voucher number, advance type and number, and every accounting dimension, substituting empty text for absent keys.
3. Add matching rows into the first match, retaining its other attributes.
4. Append each unmatched row.
5. Drop payment rows when both base sides round to zero at supplied precision or, if false, company currency debit precision.
6. Disabling the merge skips this grouping and zero filter.

**Settings**

- Accounts Settings `merge_similar_account_heads` enables grouping for the ordinary payment map.

**Porting notes**

- Scanning the growing list for each key can take quadratic time.

**Formula**

For each matching key sum debits and credits separately in base, account and transaction currency before applying the rounded base zero test.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`

**Tests cited** `TestPaymentEntry.test_payment_entry_merges_gl_entries_with_same_account_head`, `TestPaymentEntry.test_payment_entry_does_not_merge_gl_entries_when_setting_disabled`

---

<a id="e-acc-pay-493"></a>

### E-ACC-PAY-493 · Signed ledger normalization

`calculation` · trigger `called-by:process_gl_map` · applies to Payment Entry, GL Entry · confidence high

After any merging, process debit and credit independently for each base, account and transaction currency pair in every payment row. When both sides are equal and negative make both positive first. Move a negative debit to credit by subtracting it from credit and setting debit to zero. Then move any remaining negative credit in the opposite direction. Only when `post_net_value` is set and both sides remain nonzero, offset them and keep the difference on the larger side, clearing both for a tie.

**Conditions**

- The input payment map is nonempty.
- After any merging, process debit and credit independently for each base, account and transaction currency pair in every payment row.
- When both sides are equal and negative make both positive first.
- Only when `post_net_value` is set and both sides remain nonzero, offset them and keep the difference on the larger side, clearing both for a tie.

**Steps**

1. After any merging, process debit and credit independently for each base, account and transaction currency pair in every payment row.
2. When both sides are equal and negative make both positive first.
3. Move a negative debit to credit by subtracting it from credit and setting debit to zero.
4. Then move any remaining negative credit in the opposite direction.
5. Only when `post_net_value` is set and both sides remain nonzero, offset them and keep the difference on the larger side, clearing both for a tie.

**Formula**

For net posting after sign correction, debit = max(corrected debit − corrected credit, 0) and credit = max(corrected credit − corrected debit, 0).

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestPaymentEntry.test_payment_against_negative_sales_invoice`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-494"></a>

### E-ACC-PAY-494 · Supplier account selection and access

`permission` · trigger `called-by:make_payment_records` · applies to Payment Order · confidence high

Resolve one account for the supplier and order company before adding debits. With no supplier use the company payable default. Otherwise prefer the supplier mapping, then supplier group mapping, then company payable default. Each mapping takes at most one Party Account by parent type, parent and company and caches both ledgers. If an existing ledger currency differs or the account is missing with an existing currency, use the historical account. Each historical lookup takes one unordered submitted, uncancelled GL row for the same company, party type and party. Finally fall back to the company default for the party account type. Check any resolved account for select access for select-only users and read access otherwise.

**Conditions**

- The journal builder has found unpaid supplier rows. It requests the standard account only.

**Refused when**

- The resolver requires a party type, which this caller fixes as Supplier.
- A missing company stops resolution with a company selection request.
- Insufficient account rights stop journal construction with a generic account access denial.

**Evidence** [payment_order.py L260–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L260-L273) `make_journal_entry`; [party.py L503–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L514) `get_party_account`; [party.py L524–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L524-L524) `get_party_account`; [party.py L527–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L567) `find_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`; [party.py L596–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L596-L610) `get_party_account_from_settings`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-495"></a>

### E-ACC-PAY-495 · Party identity on draft journal debits

`defaulting` · trigger `called-by:make_payment_records` · applies to Payment Order · confidence high

For every selected unpaid row the journal builder assigns Supplier as party type and the selected supplier as party on the debit. It carries the row’s reference type and name. The single balancing credit has no party assigned here.

**Conditions**

- The supplier account lookup has completed and unpaid rows remain.

**Evidence** [payment_order.py L272–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L272-L286) `make_journal_entry`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-496"></a>

### E-ACC-PAY-496 · Normalize selected voucher numbers in place

`defaulting` · trigger `api:erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment.create_unreconcile_doc_for_selection` · applies to Unreconcile Payment · confidence high

After checking each voucher type, the selection endpoint converts the voucher number to text and writes it back on that selection. The permission check and document creation use the converted number. A caller passing a list sees these mutations even if a later row fails.

**Conditions**

- Selections are nonempty and the current type is supported.

**Refused when**

- An unsupported type stops processing and names the permitted choices.
- A blank converted number or missing write permission causes access denial.

**Evidence** [unreconcile_payment.py L388–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L388-L405) `create_unreconcile_doc_for_selection`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`

**Tests cited** `TestUnreconcilePayment.test_create_unreconcile_doc_for_selection_respects_user_permission`

---

<a id="e-acc-pay-497"></a>

### E-ACC-PAY-497 · Voucher and outstanding aggregates

`calculation` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Sum active payment ledger base and account amounts by voucher type, number, party type and party, separately by source and by target. Apply common filters and any voucher sets to both sides, testing types and numbers independently and using an unescaped contains pattern for an optional name. Date and dimension filters restrict the source aggregate only. Left join targets to sources on the grouping keys plus account, even though account is outside the grouping. Return source dates, currency, center and remarks. For account outstanding, positive minimum and maximum are inclusive lower and upper bounds respectively. Negative bounds reverse those comparisons and zero bounds are skipped. Invoice mode requires positive account outstanding, otherwise payment mode requires negative. A truthy final limit has no explicit final sort.

**Conditions**

- The reconciliation lookup requests invoices or return payments. Only linked ledger rows enter either sum.

**Formula**

Paid in each currency = source sum minus target sum.

**Evidence** [payment_reconciliation.py L344–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L344-L357) `PaymentReconciliation.get_dr_or_cr_notes`; [payment_reconciliation.py L394–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L394-L406) `PaymentReconciliation.get_invoice_entries`; [utils.py L2499–2543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2499-L2543) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2577–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2577-L2682) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2684–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2684-L2721) `QueryPaymentLedger.get_voucher_outstandings`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-498"></a>

### E-ACC-PAY-498 · Invoice shortlist before final limit

`report` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Before the aggregate query, group linked ledger rows by target type, number and party type and name. Apply target filters, common filters, dimensions and posting dates. Keep positive account sums and order by latest posting date among self-referencing rows then voucher number, applying the invoice limit. Only if rows result, restrict both subsequent queries by those numbers. The final limit still applies before held invoices or known returns are removed.

**Conditions**

- Invoice mode has a truthy limit. Explicit nonempty voucher lists bypass it.

**Evidence** [payment_reconciliation.py L394–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L394-L418) `PaymentReconciliation.get_invoice_entries`; [utils.py L2544–2575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2544-L2575) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2676–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2676-L2682) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentReconciliation.test_filter_invoice_limit`, `TestProcessPaymentReconciliation.test_worker_reconciles_queued_invoice_outside_selection_limit`

---

<a id="e-acc-pay-499"></a>

### E-ACC-PAY-499 · Invoice residual threshold and hold

`calculation` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Match the party type, party and account list. Use the first ledger’s type or infer Receivable for Asset and Payable otherwise. Without an account use the registered party account type. Keep account outstanding strictly above half a unit at Sales Invoice outstanding precision, falling back to two places for false precision. Recheck both bounds inclusively when both are truthy. For Supplier exclude Purchase Invoices on hold for that supplier with no release date or a release after today. Sort by due date ascending, substituting today for missing dates, before the caller removes known returns and sorts by posting date.

**Conditions**

- Apply to invoice candidates after the payment ledger query.

**Formula**

Payment amount = account invoice amount less account outstanding.

**Evidence** [payment_reconciliation.py L384–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L424) `PaymentReconciliation.get_invoice_entries`; [utils.py L1360–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1360-L1375) `get_held_invoices`; [utils.py L1378–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1454) `get_outstanding_invoices`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-500"></a>

### E-ACC-PAY-500 · Rebuild the trusted portal request

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Discard client options except type, name and submission choice. Require an existing submitted Sales Order or Sales Invoice with a text name and website read access. Return those arguments with Shopping Cart and the loaded document. Website access checks portal roles and matches the named record against Portal User parents for the session user. A supplier field takes precedence over the customer field when choosing the parent type.

**Conditions**

- Shopping Cart was supplied, the caller has the Customer role and lacks request creation rights.

**Refused when**

- An unsupported portal type or nontext name causes access denial.
- A nonexistent portal source causes access denial.
- An unsubmitted source or failed website access check causes access denial.

**Evidence** [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [payment_request.py L705–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L705-L712) `make_payment_request`; [payment_request.py L929–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L929-L943) `get_portal_payment_args`; [website_list_for_contact.py L286–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L316) `get_customers_suppliers`; [website_list_for_contact.py L319–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L351) `has_website_permission`

**Tests cited** `TestPaymentRequest.test_portal_customer_payment_permissions`

---

<a id="e-acc-pay-501"></a>

### E-ACC-PAY-501 · Gateway fallback during construction

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Use the supplied gateway account key even when its value is false. Only an absent key selects a default gateway account for the argument company, itself defaulted from the source when false. Fetch one name, gateway, ledger, channel and message. A missing result becomes an empty mapping and construction continues without gateway metadata.

**Conditions**

- The authorized source has been loaded or supplied.

**Evidence** [payment_request.py L724–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L724-L728) `make_payment_request`; [payment_request.py L1169–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1169-L1183) `get_gateway_details`; [payment_request.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L849-L852) `make_payment_request`

---

<a id="e-acc-pay-502"></a>

### E-ACC-PAY-502 · Recheck payment existence before pricing

`calculation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Run a fresh existence query even after the initial schedule check. Each query joins payment headers below cancelled status to references on parent and matches source name alone with a one-row limit. If a payment appears between checks, preserve selections but use gateway-ledger source availability for the initial total. Otherwise selected rows supply their raw sum.

**Conditions**

- An initial match with selections stops processing. Without selections the second lookup still runs and the source amount applies.

**Refused when**

- A payment at the first check prevents a schedule request and the user is told a payment exists.

**Formula**

Initial total = sum of selected payment amounts only with selections and no second match, otherwise the amount under [E-ACC-PAY-209](/kb/rules/e-acc-pay-2/#e-acc-pay-209) or [E-ACC-PAY-210](/kb/rules/e-acc-pay-2/#e-acc-pay-210).

**Evidence** [payment_request.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L732-L744) `make_payment_request`; [payment_request.py L776–782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L776-L782) `make_payment_request`; [payment_request.py L1037–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1037-L1052) `get_existing_payment_entry`

**Tests cited** `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`

---

<a id="e-acc-pay-503"></a>

### E-ACC-PAY-503 · Find earlier schedule reservations

`validation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Join Payment Reference children by parent to requests with the same source name, regardless of source type. Count only document status below two and business status Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid. Use every match without explicit sorting or limiting, so selection of the first conflicting parent has no tie breaker.

**Conditions**

- The creator received at least one selected schedule.

**Evidence** [payment_request.py L747–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L747-L764) `make_payment_request`; [payment_request.py L1508–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1508-L1530) `get_existing_payment_references`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-504"></a>

### E-ACC-PAY-504 · Apply cart loyalty before settling requests

`state` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Convert a truthy loyalty input to integer, trying numeric truncation on failure and defaulting to zero. Require a writable Shopping Cart order. Validate program value and reserved points as in [E-ACC-PAY-505](/kb/rules/e-acc-pay-5/#e-acc-pay-505) and [E-ACC-PAY-205](/kb/rules/e-acc-pay-2/#e-acc-pay-205), write the order directly and subtract the returned value before checking existing requests. A missing program or zero converted points returns no redemption and triggers the enrollment error. Deduct reservations from other submitted, wholly unbilled, non-Closed Shopping Cart orders for the same customer and company. Floor free points at zero and reject a claim above that balance before updating the order.

**Conditions**

- The loaded source is Sales Order and loyalty input is truthy. Portal reconstruction discards that input.

**Refused when**

- Reject redemption outside Shopping Cart orders and explain the cart restriction.
- Deny users without order write access.
- If loyalty validation returns no value report missing customer enrollment.
- Reject requested points above that result and explain how many remain free.

**Formula**

Adjusted amount = initial amount less redemption value.

**Evidence** [payment_request.py L787–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L787-L790) `make_payment_request`; [payment_request.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L946-L959) `apply_loyalty_points`; [payment_request.py L962–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L962-L994) `validate_loyalty_points_used_in_other_orders`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [payment_request.py L940–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L940-L943) `get_portal_payment_args`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-505"></a>

### E-ACC-PAY-505 · Value and record cart points

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Prefer the order program then the customer program. For nonzero points with a program, require customer access and use current eligible points as in [E-ACC-PAY-205](/kb/rules/e-acc-pay-2/#e-acc-pay-205) for that program. Multiply by the cached conversion factor without precision rounding. Compare against grand total when rounding is disabled on the document or, if the field is unavailable, in Global Defaults. Otherwise compare against rounded total. Set the loyalty amount and fill points only if previously false and different. Without a program or with zero points no value is returned.

**Conditions**

- The writable Shopping Cart sales order is being valued. An identified program must belong to its company.

**Refused when**

- A program from another company fails company validation.
- Negative points are refused as invalid.
- Customer access is required to read program details.
- Points above availability cause an insufficient balance error.
- Value above the order total is refused as excessive.
- If loyalty validation returns no value report missing customer enrollment.

**Formula**

Redemption = integer points × program conversion factor.

**Evidence** [payment_request.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L953-L959) `apply_loyalty_points`; [loyalty_program.py L173–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L173-L230) `validate_loyalty_points`; [loyalty_program.py L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L90-L106) `get_loyalty_program_details_with_points`; [loyalty_program.py L133–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L133-L134) `get_loyalty_program_details`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-506"></a>

### E-ACC-PAY-506 · Existing balances for cart branching

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Sum outstanding for submitted requests matching both loaded source type and name, converting a missing sum to zero. For a cart with a nonzero result repeat independently for Initiated, Partially Paid, Payment Ordered and Paid. Divide each aggregate by the source conversion rate if transaction and party currencies differ, with no extra rounding or zero-rate guard. A nonzero subset triggers subtraction of the full first result.

**Conditions**

- The first query follows initial pricing. Only carts with existing outstanding need the second query.

**Formula**

Existing balance = summed party outstanding divided by conversion rate for different currencies, otherwise the sum.

**Evidence** [payment_request.py L790–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L790-L790) `make_payment_request`; [payment_request.py L798–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L798-L804) `make_payment_request`; [payment_request.py L1142–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1142-L1166) `get_existing_payment_request_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`

---

<a id="e-acc-pay-507"></a>

### E-ACC-PAY-507 · Replace outstanding cart requests

`state` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Select submitted Draft or Requested requests by exact source pair. Before cancelling any, check for Authorized or Completed Integration Requests linked by Payment Request type and a selected name. Otherwise cancel each request with permission bypass only for portal calls and set all its Queued integrations to Cancelled. No matches cause no changes.

**Conditions**

- A cart has existing outstanding but no outstanding in the advanced status subset of [E-ACC-PAY-506](/kb/rules/e-acc-pay-5/#e-acc-pay-506).

**Refused when**

- An authorized or completed integration blocks cancellation as already processed.

**Evidence** [payment_request.py L798–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L798-L809) `make_payment_request`; [payment_request.py L1102–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1102-L1139) `get_irequest_status`; [payment_request.py L1477–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1477-L1488) `get_irequests_of_payment_request`

**Tests cited** `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-508"></a>

### E-ACC-PAY-508 · Separate direction and party defaults

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Keep truthy explicit direction and party type independently. Default direction to Outward for a Purchase Order or Purchase Invoice argument and Inward otherwise. Default party type to Supplier for a loaded Purchase Order or Purchase Invoice and Customer otherwise. A supplied source can therefore produce different classifications.

**Conditions**

- A new request is needed. Draft reuse skips these defaults.

**Evidence** [payment_request.py L724–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L724-L724) `make_payment_request`; [payment_request.py L825–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L837) `make_payment_request`

---

<a id="e-acc-pay-509"></a>

### E-ACC-PAY-509 · Initialize the request principal

`calculation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Store the computed amount as grand total in the loaded source currency when creating the request, before applying schedule references. This assignment includes any prior loyalty or outstanding subtraction and does not by itself round the result.

**Conditions**

- No existing draft was reused. Initial pricing succeeded and any subtraction of existing requests left a nonzero balance.

**Refused when**

- A false starting amount stops creation as already paid.
- Zero after existing request subtraction stops creation as already requested.

**Formula**

Initial stored principal = priced amount minus applicable redemption and applicable existing outstanding.

**Evidence** [payment_request.py L779–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L779-L811) `make_payment_request`; [payment_request.py L825–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L832) `make_payment_request`; [payment_request.py L846–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L846-L857) `make_payment_request`; [payment_request.py L883–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L883-L884) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`

---

<a id="e-acc-pay-510"></a>

### E-ACC-PAY-510 · Choose the subject identifier

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Construct the subject from the input document name. Even when a supplied source has a different name, use that source for the reference keys, company and fallback owner recipient while retaining the input name in the subject.

**Conditions**

- The creator is initializing a new request.

**Evidence** [payment_request.py L724–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L724-L724) `make_payment_request`; [payment_request.py L832–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L832-L832) `make_payment_request`; [payment_request.py L858–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L858-L863) `make_payment_request`

---

<a id="e-acc-pay-511"></a>

### E-ACC-PAY-511 · Party-only bank ownership alternative

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_bank_account_query` · applies to Payment Request · confidence high

Start with a predicate accepting an empty account name. Company input replaces it with company ownership. A complete party adds its noncompany accounts as an alternative, leaving the empty-name alternative intact when no company is supplied. Permissions and enabled status still apply to either alternative. An incomplete party without company returns no rows. Company accounts must have the company marker and match the selected company.

**Conditions**

- The caller supplies a company or both party type and party.

**Evidence** [payment_request.py L1422–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1422-L1440) `get_bank_account_query`; [payment_request.py L1422–1445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1422-L1445) `get_bank_account_query`

---

<a id="e-acc-pay-512"></a>

### E-ACC-PAY-512 · Bank search pattern semantics

`report` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_bank_account_query` · applies to Payment Request · confidence high

Surround the search text with percent wildcards on the selected search field. The input percent and underscore characters remain active SQL wildcards. Sort matching enabled and accessible rows by name and apply the requested limit and offset. Return name, bank and ledger as list rows.

**Conditions**

- The bank search has company or complete party filters and applies the ownership test in [E-ACC-PAY-511](/kb/rules/e-acc-pay-5/#e-acc-pay-511).

**Evidence** [payment_request.py L1417–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1417-L1424) `<module>`; [payment_request.py L1437–1446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1437-L1446) `get_bank_account_query`; [payment_request.py L1426–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1426-L1434) `get_bank_account_query`

---

<a id="e-acc-pay-513"></a>

### E-ACC-PAY-513 · Subscription price list contribution

`calculation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence medium

Use the first Item Price for the item and list, trying the variant template only when no direct price exists. No list or price contributes zero. Request selling quotation pricing for a cart with quantity and stock quantity equal to the row quantity, unit conversion and list currency, without a customer or company. Apply any rate override, percentage or fixed margin, then a percentage or fixed discount. A false final rate becomes zero.

**Conditions**

- The plan uses price list pricing and passes plan read permission.

**Refused when**

- Plan read access is required.

**Open questions**

- Which external pricing rules win for a particular catalog? The product formatter also reads the original price outside its conditional assignment when no pricing result is returned.

**Formula**

Contribution = adjusted unit price multiplied by the default proration factor of one.

**Evidence** [payment_request.py L325–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L325-L329) `PaymentRequest.validate_subscription_details`; [subscription_plan.py L45–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L70) `get_plan_rate`; [product.py L10–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L10-L82) `get_price`; [product.py L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L105-L115) `get_price`

---

<a id="e-acc-pay-514"></a>

### E-ACC-PAY-514 · Schedule total used for rounding tolerance

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount` · applies to Payment Request · confidence high

Prefer nonzero rounded totals independently in both currencies, otherwise grand totals. Deduct corresponding write-offs only on sales and purchase invoices. For a truthy total advance and company-currency party, subtract it from base then divide by conversion rate at grand total precision. Otherwise subtract a truthy advance from transaction total then multiply by conversion rate at base grand total precision. Return transaction total first. If party currency is missing, resolve it for a known party and type in the company.

**Conditions**

- The source has a schedule and the request needs a rounding allowance.

**Formula**

With an advance in company currency, transaction amount = round((base principal − advance) ÷ conversion rate). In the other advance case base amount = round((transaction principal − advance) × conversion rate).

**Evidence** [payment_request.py L1025–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1025-L1034) `get_payment_schedule_rounding_difference`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_payment_request_for_all_terms_of_rounded_up_schedule`

---

<a id="e-acc-pay-515"></a>

### E-ACC-PAY-515 · Schedule totals supersede earlier pricing

`calculation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Both a reused draft and a new request replace the total on applying selected schedules. Preserve prior rows and append incoming rows unless their schedule was among nonempty prior IDs. Sum numeric amounts from the entire resulting table without extra rounding, overriding even an amount reduced for points or existing requests. Only the reused draft saves immediately at this step.

**Conditions**

- Selections are present and earlier pricing checks have passed. Without selections the draft keeps its existing amount.

**Refused when**

- Zero after subtraction of existing requests prevents merging and reports an existing request.

**Formula**

Final merged total = sum of all retained and appended reference amounts.

**Evidence** [payment_request.py L787–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L787-L811) `make_payment_request`; [payment_request.py L818–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L818-L823) `make_payment_request`; [payment_request.py L856–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L856-L856) `make_payment_request`; [payment_request.py L883–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L883-L884) `make_payment_request`; [payment_request.py L997–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L997-L1003) `apply_payment_references`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`, `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-516"></a>

### E-ACC-PAY-516 · Find a settled successor notice

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For a submitted Dunning with a nonempty set of entirely named schedules, find distinct submitted notices for the same customer, company and currency sharing a schedule, dated no earlier and with either later posting or later creation. Take the first covering every original schedule with charge at least the original after rounding each at original dunning amount precision. It must have no live unpaid overdue rows and no positive base charge remaining when successor relief is ignored. No explicit sort or limit applies.

**Conditions**

- Check when generating from Dunning or validating a linked deduction with no previous version or a previous draft.

**Refused when**

- During validation a settled successor blocks the deduction and identifies both notices.
- During generation a settled successor blocks payment and identifies both notices.

**Evidence** [payment_entry.py L255–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L255-L261) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L3189–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3189-L3190) `get_payment_entry`; [dunning.py L382–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L382-L417) `Dunning.get_settled_successor`; [dunning.py L369–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L369-L380) `Dunning.get_unpaid_base_dunning_amount`; [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`

---

<a id="e-acc-pay-517"></a>

### E-ACC-PAY-517 · Live overdue balances

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry` · applies to Payment Entry · confidence high

Fetch the named sales invoices and all their Sales Invoice schedule rows for invoices with scheduled overdue items. Iterate overdue rows in source order. In account mode for different currencies multiply the row balance by invoice rate and round at overdue outstanding precision, and multiply schedule balances by rate without that rounding. In transaction mode instead divide invoice outstanding by rate. Apply any positive excess of summed schedule balances over invoice outstanding as payments in ascending due date and index order, taking at most each balance. Cap a scheduled row by its remaining schedule balance or zero if absent. Cap unscheduled transaction rows by transaction outstanding and all account or same-currency rows by stored invoice outstanding. Require positive stored outstanding and positive result.

**Conditions**

- Dunning generation requests account amounts. Settlement checks use transaction amounts. No overdue rows produce an empty result.

**Formula**

Unassigned payments = maximum of zero and schedule sum less invoice outstanding in the working currency.

**Evidence** [payment_entry.py L3293–3306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3293-L3306) `get_payment_entry`; [payment_entry.py L3607–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3607-L3617) `set_grand_total_and_outstanding_amount`; [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`; [dunning.py L507–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L532) `get_invoice_outstanding`; [dunning.py L677–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L677-L721) `get_invoices_with_payment_schedules`

---

<a id="e-acc-pay-518"></a>

### E-ACC-PAY-518 · Live collection charge

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry` · applies to Payment Entry · confidence high

For each notice sum negative linked deductions on its income account from submitted Customer receipts for its customer and company. Negate that sum, defaulting missing collections to zero. Subtract from the base charge and round at base dunning precision. A false base charge returns zero immediately. Suppress a positive balance for a settled successor unless explicitly ignoring successors. To obtain notice currency divide by numeric conversion rate or one and round at dunning amount precision.

**Conditions**

- The source is Dunning. Only a positive remaining base charge becomes a deduction.

**Formula**

Remaining base charge = round(original charge plus signed qualifying deductions).

**Evidence** [payment_entry.py L3308–3318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3308-L3318) `get_payment_entry`; [payment_entry.py L3607–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3607-L3617) `set_grand_total_and_outstanding_amount`; [dunning.py L369–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L369-L380) `Dunning.get_unpaid_base_dunning_amount`; [dunning.py L419–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L419-L424) `Dunning.get_unpaid_dunning_amount`; [dunning.py L616–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L616-L647) `get_paid_dunning_amount`

---

<a id="e-acc-pay-519"></a>

### E-ACC-PAY-519 · Refresh linked dunning status

`state` · trigger `on_submit, on_cancel and called-by:update_voucher_outstanding` · applies to Payment Entry · confidence high

On payment submission and cancellation take distinct deduction notices and all notices linked through submitted overdue rows sharing their schedules. Recheck submitted notices only. For a changed nonreturn Sales Invoice outstanding balance, the ledger refresh instead starts with submitted overdue links to that invoice and checks related submitted Unresolved notices on decreases or Resolved notices on increases. Respect manual resolution for this invoice route and for indirectly linked notices by leaving Resolved notices with no successor and no unpaid installment alone. Otherwise seek a settled successor only for unpaid charges with no unpaid installments. Set Unresolved for unpaid installments or uncovered unpaid charges and Resolved otherwise. Write status and successor together with notification only on change.

**Conditions**

- Skip an empty set of linked notices. Direct deduction links bypass manual resolution protection.

**Evidence** [payment_entry.py L273–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L273-L281) `PaymentEntry.on_submit`; [payment_entry.py L385–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L385-L386) `PaymentEntry.on_cancel`; [utils.py L2370–2370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2370) `update_voucher_outstanding`; [dunning.py L535–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L580) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L724–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L724-L736) `get_related_dunnings`

---

<a id="e-acc-pay-520"></a>

### E-ACC-PAY-520 · Inherited payment cancellation cleanup

`state` · trigger `on_cancel` · applies to Payment Entry · confidence high

Find Bank Transaction parents by exact payment type and number, skip cancelled parents and remove matching payment rows, saving each modified transaction. The credit or debit note and common-party helpers are invoice-only. Cancel all linked submitted system exchange journals as in [E-ACC-PAY-313](/kb/rules/e-acc-pay-3/#e-acc-pay-313). If invoice cancellation unlinking is enabled, also unlink vouchers targeting this Payment Entry through [E-ACC-PAY-461](/kb/rules/e-acc-pay-4/#e-acc-pay-461) through [E-ACC-PAY-464](/kb/rules/e-acc-pay-4/#e-acc-pay-464) without a payment number restriction.

**Conditions**

- Payment Entry invokes parent cancellation before reversing withholding and requests.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` defaults on and this branch includes Payment Entry.

**Evidence** [payment_entry.py L366–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L366-L382) `PaymentEntry.on_cancel`; [accounts_controller.py L2392–2408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2392-L2408) `AccountsController.cancel_system_generated_credit_debit_notes`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [utils.py L949–953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L953) `cancel_common_party_journal`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [bank_transaction.py L569–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L569-L592) `get_reconciled_bank_transactions`; [accounts_settings.json L153–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L153-L159) `<module>`

---

<a id="e-acc-pay-521"></a>

### E-ACC-PAY-521 · Default and complete payment contacts

`defaulting` · trigger `called-by:PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

For nonemployees missing a contact during defaulting take one Contact dynamically linked to the party type and name, primary or billing, sorting primary then billing descending. For a named contact copy identity, display name, email, mobile, phone, designation and department. Clear all seven without a contact. For Employee instead use employee name, cell, designation and department and the first available preferred, company or personal email or user ID. Clear contact person and phone.

**Conditions**

- Defaulting requires a party. Generation also completes the source contact before filling missing values.

**Refused when**

- A missing employee stops contact completion with an employee lookup error.

**Evidence** [payment_entry.py L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L646-L652) `PaymentEntry.set_missing_values`; [payment_entry.py L3241–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3241-L3245) `get_payment_entry`; [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`; [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `get_default_contact`; [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`

---

<a id="e-acc-pay-522"></a>

### E-ACC-PAY-522 · Stored payment exchange rates

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Missing currencies give no rate. Validate both currency names and use one when equal. Default a missing date to today. For payment lookups take a single direct Currency Exchange by pair dated on or before the chosen date, newest date then descending name, with no buying or selling restriction. When stale rates are disabled require a date strictly later than the chosen date less the configured days. Accept a direct zero. With no direct record try the inverse of a truthy opposite rate. With neither, return zero if exchange lookup is disabled, otherwise proceed to [E-ACC-PAY-523](/kb/rules/e-acc-pay-5/#e-acc-pay-523).

**Conditions**

- Payment needs a rate with no explicit buying or selling side.

**Settings**

- Accounts Settings allows stale rates by default and defaults the age window to one day.

**Refused when**

- Nontext or nonexistent currencies are refused as invalid.
- An invalid date stops the lookup.

**Formula**

Inverse rate = one divided by a nonzero reverse rate.

**Evidence** [payment_entry.py L759–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L759-L781) `PaymentEntry.set_source_exchange_rate`; [payment_entry.py L3640–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3640-L3646) `set_paid_amount_and_received_amount`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L101–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L137) `get_exchange_rate`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [accounts_settings.json L201–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L201-L218) `<module>`

**Tests cited** `TestPaymentEntry.test_payment_entry_retrieves_last_exchange_rate`

---

<a id="e-acc-pay-523"></a>

### E-ACC-PAY-523 · Pegged and provider payment rates

`integration` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

With pegging enabled index Pegged Currencies details by source. For two pegs divide target ratio by source ratio and multiply by the same-date base rate when bases differ. A sole source pegged to target returns its ratio and a sole target pegged to source returns the reciprocal. Without a truthy result use the date and currency pair cache. A miss requires a system user. Substitute peg bases in configured endpoint and parameters, use configured timeout or ten seconds and follow configured result keys. Reject boolean provider results and require a finite positive rate before caching for six hours. Validate cached rates too, then multiply by target ratio and divide by source ratio when applicable. Propagate permission failures, but log other provider failures, request manual rate entry and return zero.

**Conditions**

- Stored rates failed and external lookup is enabled. Peg calculation precedes the provider exception handler.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` defaults off.

**Refused when**

- A cache miss for a nonsystem user is refused for lack of external rate access.
- A boolean provider result fails conversion and triggers the manual-rate warning.
- A nonpositive or nonfinite provider rate fails before caching and triggers the warning.
- An invalid cached rate also triggers the warning and zero result.

**Evidence** [payment_entry.py L3640–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3640-L3646) `set_paid_amount_and_received_amount`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`; [accounts_settings.json L601–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L601-L609) `<module>`

---

<a id="e-acc-pay-524"></a>

### E-ACC-PAY-524 · Check payment posting balance

`calculation` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

After payment ledger creation round both base sides in place at company currency debit precision. Round transaction sides at transaction debit precision for that currency or base precision without it. Round summed debit less credit independently at base precision and the largest transaction precision respectively. Reject an absolute base gap above five smallest base units. From one through five units pass both differences to [E-ACC-PAY-314](/kb/rules/e-acc-pay-3/#e-acc-pay-314). Repeat the rounding, summation and upper limit check even if no adjustment was made. The exchange journal exception cannot exempt Payment Entry.

**Conditions**

- Posting is forward with more than one surviving row.
- Only the absolute base imbalance triggers adjustment or rejection.

**Refused when**

- If the initial base gap exceeds the allowance, identify the unbalanced voucher and difference.
- If the recomputed gap exceeds the allowance, report the voucher and remaining difference.

**Formula**

One base unit = ten raised to negative base precision. Allowance = five times this unit.

**Evidence** [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L51-L61) `make_gl_entries`; [general_ledger.py L444–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L455) `save_entries`; [general_ledger.py L510–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L581) `process_debit_credit_difference`; [general_ledger.py L248–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L255) `get_transaction_currency_precision`

**Tests cited** `TestPaymentEntry.test_gl_of_multi_currency_payment_with_taxes`

---

<a id="e-acc-pay-525"></a>

### E-ACC-PAY-525 · Enforce closed books on payments and reversals

`validation` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

After the freeze check use the first company and posting date, substituting an effective reversal date if provided. Any opening flag of Yes makes the whole batch opening. Reject an opening batch if any submitted Period Closing Voucher exists for the company. For all batches reject dates on or before the maximum period end across submitted company closings. No closing means neither restriction applies.

**Conditions**

- The forward or reversing map is nonempty.
- Opening status triggers the additional existence check.

**Refused when**

- An opening after any submitted closing is refused as an invalid opening.
- A posting through the latest closed end is refused with that date.

**Evidence** [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [general_ledger.py L755–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L775) `make_reverse_gl_entries`; [general_ledger.py L873–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L899) `validate_opening_entry_against_pcv`

---

<a id="e-acc-pay-526"></a>

### E-ACC-PAY-526 · Enforce ledger dimension filters

`validation` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

Join enabled dimension filters to applicable accounts and left join their allowed values, without sorting or limiting. Group by dimension field and account, retaining the first mandatory and restriction flags and all truthy values. Before each forward row submission reject a missing mandatory dimension on the matching account. For a populated dimension, Allow requires membership and every other mode forbids membership. Reversal goes directly to submission.

**Conditions**

- The forward map reaches general ledger saving and the filter account matches.
- Only populated dimensions are checked for value membership.

**Refused when**

- Identify the required dimension and account if missing.
- Report the value, dimension and account for a value outside an allowed list.
- Report the value, dimension and account for a prohibited value.

**Evidence** [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [general_ledger.py L845–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L845-L846) `make_reverse_gl_entries`; [general_ledger.py L914–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L949) `validate_allowed_dimensions`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`

---

<a id="e-acc-pay-527"></a>

### E-ACC-PAY-527 · Submit each general ledger row

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

Submit a new general entry for each accepted row ignoring permissions, suppress update notification and carry adjustment, repost and reversal flags. A false outstanding option becomes Yes. Ignore links for cancelled rows or immutable books. After submission invoke the expense budget check for payments outside reposting with cancellation flag equal to zero, including active immutable offsets.

**Conditions**

- Forward rows pass dimension checks. Reversals require base or account activity.
- Expense validation requires no repost and an uncancelled general ledger row for the payment.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Processed debit account | Processed credit account | Normalized and balanced amounts from the payment map. | Swap all pairs and submit offsets under E-ACC-PAY-474. |

**Evidence** [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L444–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L480) `save_entries`; [general_ledger.py L818–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L818-L846) `make_reverse_gl_entries`

**Tests cited** `TestPaymentEntry.test_gl_of_multi_currency_payment_with_taxes`, `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`

---

<a id="e-acc-pay-528"></a>

### E-ACC-PAY-528 · Select the withholding rate and company account

`defaulting` · trigger `validate` · applies to Payment Entry · confidence high

Resolve the party tax identifier from the party master unless regionally overridden. For the payment category take the first rate row whose inclusive dates contain the posting date and whose group matches after string conversion. Use the first account row matching the payment company. These lookups also precede processing overridden entries. The payment bypasses category thresholds as in [E-ACC-PAY-405](/kb/rules/e-acc-pay-4/#e-acc-pay-405).

**Conditions**

- Payment withholding applies, including during an override.

**Refused when**

- Without a date and group match report missing withholding data for the posting date.
- Without a company account row identify the company and category needing a ledger.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L350–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L350-L367) `TaxWithholdingController`; [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L1217–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1217-L1229) `PaymentTaxWithholding`; [tax_withholding_entry.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1277-L1283) `PaymentTaxWithholding._is_threshold_crossed_for_category`; [tax_withholding_category.py L93–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L93-L111) `TaxWithholdingCategory.get_applicable_tax_row`; [tax_withholding_category.py L114–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L114-L173) `TaxWithholdingDetails`; [tax_withholding_category.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L252-L255) `<module>`

---

<a id="e-acc-pay-529"></a>

### E-ACC-PAY-529 · Determine remaining certificate capacity

`calculation` · trigger `validate` · applies to Payment Entry · confidence high

For Supplier only, fetch all Lower Deduction Certificates for the company and category valid on the posting date inclusive, matching PAN to a truthy tax identifier or otherwise matching supplier. There is no status filter, ordering or limit. Group submitted Settled and Over Withheld taxable sums by candidate certificate for the same company, party type and category, matching tax identifier if present or party otherwise. Subtract usage or zero from the limit. Ignore zero balances and keep the last nonzero result per category with its rate and identity. Negative capacity cannot fund a deduction.

**Conditions**

- Only Supplier uses certificates. A nonempty category list is required.
- Use the tax identifier instead of party when present.

**Formula**

Capacity = certificate limit less signed qualifying taxable amounts.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L356–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L356-L367) `TaxWithholdingController._get_category_details`; [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L427–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L427-L428) `TaxWithholdingController._create_entries_for_category`; [tax_withholding_entry.py L1006–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1006-L1012) `TaxWithholdingController._merge_entries`; [tax_withholding_category.py L132–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L132-L174) `TaxWithholdingDetails.get`; [tax_withholding_category.py L175–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L175-L207) `TaxWithholdingDetails.get_ldc_details`; [tax_withholding_category.py L209–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L229) `TaxWithholdingDetails.get_valid_ldc_records`; [tax_withholding_category.py L231–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L231-L249) `TaxWithholdingDetails.get_ldc_utilization_by_category`

---

<a id="e-acc-pay-530"></a>

### E-ACC-PAY-530 · Split and round automatic withholding

`calculation` · trigger `validate` · applies to Payment Entry · confidence high

Clear existing entries during automatic generation. For the nonzero signed basis start with only the current payment in the over-withheld queue. Except for a return linked to an invoice, process positive certificate capacity first, taking the lesser of signed taxable amount and capacity with the certificate reason, link and rate. A null rate falls back to the category rate. Reduce capacity and taxable amount by the part used. Discard exhausted amounts after rounding the remainder in its original sign direction at withholding precision. Process remaining basis at the category rate. Keep rows linked to the payment, recording withholding identity and posting date, blank taxable identity and date, party, company, tax identifier, category, rate and payment conversion rate. Round taxable amount at withholding precision and compute tax from the part before that rounding.

**Conditions**

- Withholding applies without override.
- A zero basis creates no rows. A certificate requires positive capacity and no linked return.

**Settings**

- Tax Withholding Category `round_off_tax_amount` defaults off and selects whole units when enabled.

**Formula**

Withholding = processed basis × rate divided by 100, rounded at withholding amount precision or to whole units when category rounding is enabled.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L354–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L354-L354) `TaxWithholdingController.__init__`; [tax_withholding_entry.py L378–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L433) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L510–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L510-L527) `TaxWithholdingController._process_ldc_entries`; [tax_withholding_entry.py L759–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L759-L779) `TaxWithholdingController._create_default_entry`; [tax_withholding_entry.py L993–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L993-L1023) `TaxWithholdingController._merge_entries`; [tax_withholding_entry.py L1069–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1069-L1116) `TaxWithholdingController._process_over_withheld_entries`; [tax_withholding_entry.py L1118–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1118-L1146) `TaxWithholdingController._create_base_entry`; [tax_withholding_entry.py L1246–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1246-L1275) `PaymentTaxWithholding.get_conversion_rate`; [tax_withholding_category.json L74–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L74-L79) `<module>`

---

<a id="e-acc-pay-531"></a>

### E-ACC-PAY-531 · Update payment taxes from withholding

`calculation` · trigger `validate` · applies to Payment Entry · confidence high

Include only entries naming this payment as withholding document. Sum the withholding amounts by category and separately by category ledger. Skip rounded zero ledger totals. Reuse the last flagged tax row per ledger or append a flagged Actual charge in Total with ledger as description and payment center or company default. Write the rounded tax amount, suppress recomputation, preserve the unrounded base sum as fixed base tax and use Add for Customer or Deduct otherwise. Initialize item details if absent and remove prior details of a reused row. The ordinary payment has no item rows to distribute across. Remove all flagged taxes with false amounts and reapply payment taxes before checking each entry.

**Conditions**

- Applicable withholding processes even overridden entries.
- Only current withholding names contribute. Only nonzero rounded totals update or add charges.

**Formula**

Tax amount = sum of withholding for this ledger divided by one and rounded at the payment tax amount precision.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L781–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L781-L832) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L834–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L834-L864) `TaxWithholdingController._set_item_wise_tax_for_tds`; [tax_withholding_entry.py L904–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L904-L928) `TaxWithholdingController._get_category_withholding_map`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`; [tax_withholding_entry.py L1252–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1257) `PaymentTaxWithholding.get_tax_row_conversion_rate`

---

<a id="e-acc-pay-532"></a>

### E-ACC-PAY-532 · Validate withholding links and amount

`validation` · trigger `validate` · applies to Payment Entry · confidence high

Retain a truthy supplied status. Otherwise use Cancelled for cancelled rows, Under Withheld if both withholding name and reason are absent, Over Withheld if taxable name is absent, and Settled otherwise, in that priority. A different type or name makes an identity different from the parent. Refuse two different identities together. Only with a withholding name and no reason compare the stored amount with taxable amount times the percentage rate rounded at withholding amount precision. Allow absolute discrepancy through 0.5 inclusive.

**Conditions**

- After applicable tax recalculation check each entry.
- Only the amount comparison is waived by a reason or missing withholding name.

**Refused when**

- If neither link identifies the parent, reject the row for conflicting document links.
- If the discrepancy exceeds 0.5, report the row, recorded and expected withholding.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L54–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L54-L105) `TaxWithholdingEntry.set_status`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`

---

<a id="e-acc-pay-533"></a>

### E-ACC-PAY-533 · Select precision on payment forms

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

For form precision use the specified row or current document, resolving field metadata in its parent or name context. With no current form the precision helper returns the system float precision. In metadata use a truthy explicit precision converted to integer. Otherwise Currency uses a nonblank currency precision including zero or counts decimal places in its format, zero without a decimal separator. Use currency-specific format only if enabled and available, then system format, then comma groups with two decimal places. Other fields take integer float precision or three. The exchange and write-off helpers request deduction amount metadata directly without a row. For currency options naming a field, try the row then form. For three colon-separated parts use the middle field from row, form or user defaults to look up the last field on the first type then its cached type. Fall back to system currency or USD. Currency-specific formatting defaults off.

**Conditions**

- When field precision is requested, explicit metadata precedes defaults.
- Only a missing currency precision requires the format.

**Settings**

- System `currency_precision`, `float_precision`, `use_number_format_from_currency` and `number_format` determine the fallback.

**Evidence** [payment_entry.js L1300–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1300-L1308) `<module>`; [payment_entry.js L1345–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1345-L1347) `<module>`; [payment_entry.js L1998–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1998-L2000) `<module>`; [number_format.js L182–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L182-L206) `<module>`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `<module>`; [meta.js L335–366](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L335-L366) `<module>`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`

---

<a id="e-acc-pay-534"></a>

### E-ACC-PAY-534 · Round numeric values in the browser

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Null or empty inputs become zero. On text with spaces and a nonnumeric first part retain the last part. Strip grouping, normalize the decimal separator and parse a floating prefix, using zero on parse failure. Without precision keep the number. Otherwise choose the supplied method, system method or legacy banker rounding. Scale magnitude, round to a nearest integer, then restore scale and sign. Legacy first fixes the scaled magnitude to eight decimals and sends exact halves to even only with false precision, otherwise upward. Modern banker rounding sends ties to even when distance from half is strictly below epsilon if epsilon is below half, otherwise only for exact halves. Commercial rounding adds epsilon before nearest rounding only below a quarter. Modern and commercial return zero directly for zero.

**Conditions**

- Only a nonnull precision invokes rounding.
- Outside tie handling the magnitude rounds to nearest with halves upward.

**Settings**

- The browser uses the boot default `rounding_method` when no method is supplied.

**Refused when**

- An unrecognized method throws an error naming that method.

**Formula**

Scale = ten raised to integer precision. Epsilon = two raised to (base-two logarithm of scaled magnitude minus 52).

**Evidence** [payment_entry.js L1300–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1300-L1308) `<module>`; [payment_entry.js L1690–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1690-L1718) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L77–88](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L77-L88) `<module>`; [number_format.js L182–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L182-L206) `<module>`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `<module>`

---

<a id="e-acc-pay-535"></a>

### E-ACC-PAY-535 · Match prior withholding on submission

`state` · trigger `on_submit` · applies to Payment Entry · confidence high

For a different taxable identity find Under Withheld rows by that type and name. Otherwise for a different withholding identity find Over Withheld rows by that type and name. Require the same category and submitted rows without an explicit sort or limit. Match the corresponding amount, always taxable at a false rate. Skip opposite signs and take the smaller magnitude of old amount and remaining demand. The proportion is matched magnitude divided by old magnitude or zero for a zero denominator. For a full match write Duplicate, the current rate, opposite identity and date, and current opposite amount times proportion. Clear the reason unless filling the taxable side, when currency, conversion, reason and certificate come from the current entry. Reduce demand and stop at zero.

**Conditions**

- The submitted entry is Settled and one link differs from the parent.
- Zero demand still enters the loop. Partial matching follows [E-ACC-PAY-536](/kb/rules/e-acc-pay-5/#e-acc-pay-536).

**Refused when**

- Exhausting the query without breaking for fulfilled demand reports the row, required status and remaining amount.

**Evidence** [payment_entry.py L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L269-L269) `PaymentEntry.on_submit`; [tax_withholding_entry.py L99–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L99-L117) `TaxWithholdingEntry`; [tax_withholding_entry.py L118–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L118-L215) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L217–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L217-L241) `TaxWithholdingEntry._get_values_to_update`; [tax_withholding_entry.py L1157–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1160) `TaxWithholdingController.on_submit`

---

<a id="e-acc-pay-536"></a>

### E-ACC-PAY-536 · Split a partially matched withholding row

`calculation` · trigger `on_submit` · applies to Payment Entry · confidence high

Keep the signed residual on the old matching amount field. First compute the opposite field for the chosen link as the old value times the unmatched fraction rounded to that field precision, then write the matching residual over its field. Insert a copy with the Duplicate updates of [E-ACC-PAY-535](/kb/rules/e-acc-pay-5/#e-acc-pay-535) but set both amounts from old amounts times the matched fraction. If the rate changed, a false new rate zeroes withholding. Otherwise a changed rate recomputes taxable from proportional withholding at taxable precision. After successful matching renumber all submitted withholding rows for affected parent type and name pairs in returned order starting at one, with no explicit sort or modification timestamp change.

**Conditions**

- The old matching magnitude exceeds the matched magnitude.
- Only a changed rate triggers the additional recalculation.

**Formula**

Residual = original sign × (old magnitude − matched magnitude). Recalculated taxable = round(proportional withholding × 100 divided by new rate).

**Evidence** [payment_entry.py L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L269-L269) `PaymentEntry.on_submit`; [tax_withholding_entry.py L118–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L118-L153) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L156–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L156-L208) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L215-L215) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L217–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L217-L251) `TaxWithholdingEntry._get_values_to_update`; [tax_withholding_entry.py L1157–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1160) `TaxWithholdingController.on_submit`; [tax_withholding_entry.py L1533–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1533-L1546) `_reset_idx`

---

<a id="e-acc-pay-537"></a>

### E-ACC-PAY-537 · Reopen withholding on cancellation

`state` · trigger `on_cancel` · applies to Payment Entry · confidence high

Match other submitted rows by category and both document identities. For a different taxable link clear withholding identity, date, amount, reason and certificate and set Under Withheld. Otherwise for a different withholding link and nonnegative taxable amount clear taxable identity and date and set Over Withheld. For negative taxable amounts instead assign each old row its own withholding identity and date as taxable data. When its withholding is nonzero also insert an Under Withheld copy with absolute taxable amount, zero withheld and blank reason and withholding identity and date. Reindex the affected parents as in [E-ACC-PAY-536](/kb/rules/e-acc-pay-5/#e-acc-pay-536). With both links local leave other rows unchanged.

**Conditions**

- The cancelled payment row was Settled or Duplicate.
- A different taxable identity takes priority. The extra copy requires a different withholding identity, negative current taxable and nonzero old withholding.

**Evidence** [payment_entry.py L381–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L381-L381) `PaymentEntry.on_cancel`; [tax_withholding_entry.py L99–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L99-L105) `TaxWithholdingEntry`; [tax_withholding_entry.py L254–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L254-L297) `TaxWithholdingEntry._clear_old_references`; [tax_withholding_entry.py L299–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L299-L342) `TaxWithholdingEntry._handle_return_invoice_cancellation`; [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [tax_withholding_entry.py L1533–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1533-L1546) `_reset_idx`

---
