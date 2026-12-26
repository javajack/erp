---
title: "E-ACC-PAY: rules 485 to 563"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

`posting` · trigger `called-by:make_gl_entries` · applies to Payment Entry, GL Entry · confidence medium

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

**Edge cases**

- The offsetting rows are added only on forward posting. Cancellation reverses the rebuilt map, which has no offsetting rows, so under immutable ledger the stored offsets appear to receive no reversal.

**Open questions**

- Verify at runtime that immutable cancellation leaves the offsetting entries unreversed.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Offsetting ledger for source credit | Offsetting ledger for source debit | Original opposing amount divided equally among eligible dimensions in base and transaction currencies | Swap sides when reversing posted rows |

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L51) `make_gl_entries`; [general_ledger.py L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L110) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L113-L138) `get_accounting_dimensions_for_offsetting_entry`; [general_ledger.py L808–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L808-L846) `make_reverse_gl_entries`; [general_ledger.py L47–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L48) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L744–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L744-L744) `make_reverse_gl_entries`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Edge cases**

- The zero filter looks only at base amounts, so a row with a zero base and a nonzero account currency amount is dropped. A journal of type Exchange Gain Or Loss is exempt, a payment is not.

**Porting notes**

- Scanning the growing list for each key can take quadratic time.

**Formula**

For each matching key sum debits and credits separately in base, account and transaction currency before applying the rounded base zero test.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`; [general_ledger.py L351–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L351-L362) `merge_similar_entries`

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

When an invoice limit applies, a shortlist query runs first. It groups undelinked ledger rows by target voucher type, number and party, applying the target-number text, common, dimension and posting date filters, keeps groups whose account-currency sum is above zero, orders them ascending by the posting date of the voucher's own row and then voucher number, so the oldest come first, and takes at most the limit. Only if it returns rows are both following queries restricted to those numbers. The minimum and maximum outstanding bounds are not applied in the shortlist, and the final limit applies before held invoices and known returns are removed, so fewer rows than the limit can be shown.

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

<a id="e-acc-pay-505"></a>

### E-ACC-PAY-505 · Value and record cart points

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

The points are valued with the loyalty program named on the order, else the one on the customer. The program must belong to the order company. When there is a program and the points are not zero, they must be positive and not exceed the customer available points for that program on today (reading them needs permission on the customer). The value is points times the program `conversion_factor`, with no precision rounding, and must not exceed the order `grand_total` when rounded totals are disabled, else the `rounded_total`. The value is written to `loyalty_amount`, and `loyalty_points` is filled only when the order had none. Without a program or with zero points no value is returned.

**Conditions**

- The writable Shopping Cart sales order is being valued. An identified program must belong to its company.

**Settings**

- The order field `disable_rounded_total`, or the Global Defaults setting of the same name when the document has no such field, chooses the total compared.

**Refused when**

- A program that belongs to another company is refused.
- A negative number of points is refused.
- Points above the available balance are refused.
- A redemption value above the order total is refused.

**Formula**

Redemption = integer points × program conversion factor.

**Evidence** [loyalty_program.py L173–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L173-L219) `validate_loyalty_points`; [loyalty_program.py L222–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L225) `get_loyalty_program`; [loyalty_program.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L228-L230) `get_loyalty_amount`; [loyalty_program.py L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L90-L106) `get_loyalty_program_details_with_points`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`; [payment_request.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L953-L959) `apply_loyalty_points`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`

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

**Audit** round 3 (after the re-read): faithful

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

<a id="e-acc-pay-538"></a>

### E-ACC-PAY-538 · Payment tax grid pickers and row editing

`defaulting` · trigger `client` · applies to Payment Entry, Advance Taxes and Charges · confidence high

On Payment Entry the shared tax setup limits the tax `account_head` picker to company accounts typed Tax, Chargeable, Income Account or Expenses Included In Valuation and limits tax cost centers to company leaf records. When a tax row is opened, an Actual charge makes `tax_amount` editable and required and locks `rate`, and any other charge does the reverse.

**Steps**

1. The Expense Account variant is used only when the form tax table is Sales Taxes and Charges; Payment Entry names Advance Taxes and Charges, so it gets the income variant.
2. On client validation the field-level requirement on both `rate` and `tax_amount` is switched off for the grid.
3. Changing `row_id`, `rate`, `tax_amount` or `charge_type` also runs the shared charge check, which clears the offending value, marks the form invalid and stops with a message.
4. The shared check inspects previous-row references only when a row number is present, so defaulting a blank one is left to the Payment Entry recalculation.

**Refused when**

- Entering values without a charge type, a row reference on a charge type that cannot use one, a reference on the first row, or a reference to the current or a later row is rejected and the value cleared.

**Evidence** [payment_entry.js L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L5-L8) `<module>`; [accounts.js L8–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L8-L79) `<module>`; [accounts.js L81–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L81-L127) `<module>`; [accounts.js L158–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L158-L176) `<module>`

---

<a id="e-acc-pay-539"></a>

### E-ACC-PAY-539 · Fill tax rate and description from the account

`defaulting` · trigger `field-change:account_head` · applies to Advance Taxes and Charges · confidence high

Picking a tax account on an unsubmitted row looks up the account and overwrites the row `description` with the account name. Unless the charge type is Actual, the row `rate` is also set to the account tax rate or zero. An account chosen before a charge type is refused and cleared.

**Conditions**

- The row is not submitted.
- `account_head` is filled.

**Steps**

1. Refuse and clear the account when `charge_type` is blank.
2. Fetch `tax_rate` and `account_name`; the server requires select or read access on that account.
3. Set the rate except for Actual charges, then set the description.

**Refused when**

- Ask for the charge type first and clear the account.
- Deny the lookup to a user without access to the account.

**Evidence** [accounts.js L130–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L130-L157) `<module>`; [accounts_controller.py L3881–3887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3881-L3887) `get_tax_rate`; [payment_entry.js L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L8-L8) `<module>`

---

<a id="e-acc-pay-540"></a>

### E-ACC-PAY-540 · Payment Entry type and header fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The Payment Entry header records the series, direction, order status, posting date, company, payment mode and company bank account as follows.

**Steps**

1. `naming_series` is a Select offering ACC-PAY-.YYYY.-; mandatory, set only once, hidden in print.
2. `payment_type` is a Select offering Receive, Pay, Internal Transfer; mandatory, hidden in print.
3. `payment_order_status` is a Select offering Initiated, Payment Ordered; read-only, hidden, not copied.
4. `posting_date` is a Date; mandatory, default Today.
5. `company` is a Link to Company; mandatory, hidden in print, remembers the last choice.
6. `mode_of_payment` is a Link to Mode of Payment; optional with no other constraint.
7. `bank_account` is a Link to Bank Account; shown only when `payment_type` is Receive or Pay.
8. `mode_of_payment` can also be filled by data import templates, as can `party_type`, `reference_no` and `reference_date`.

**Evidence** [payment_entry.json L112–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L112-L169) `<module>`; [payment_entry.json L529–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L529-L551) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`; [payment_entry.json L176–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L176-L186) `<module>`; [payment_entry.json L411–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L411-L431) `<module>`

---

<a id="e-acc-pay-541"></a>

### E-ACC-PAY-541 · Payment Entry party and withholding fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The party block of a Payment Entry is declared with these types, visibility conditions and fetched values.

**Steps**

1. The layout block `party_section` is shown only when `payment_type` is Receive or Pay.
2. `party_type` is a Link to DocType; hidden in print, indexed, shown only when `payment_type` is Receive or Pay and the record is a draft.
3. `party` is a Dynamic Link whose target type is taken from `party_type`; shown only when `payment_type` is Receive or Pay and `party_type` is filled.
4. `party_name` is a Data; editable after submission, shown only when `payment_type` is Receive or Pay and `party_type` is filled.
5. `book_advance_payments_in_separate_party_account` is a Check; read-only, default 0, fetched from `company.book_advance_payments_in_separate_party_account`, not copied.
6. `reconcile_on_advance_payment_date` is a Check; read-only, hidden, default 0, fetched from `company.reconcile_on_advance_payment_date`, not copied.
7. `apply_tds` is a Check; default 0, shown only when `party_type` is Supplier.
8. `tax_withholding_category` is a Link to Tax Withholding Category; shown only when `apply_tds` is on, mandatory when `apply_tds` is on.
9. `party_bank_account` is a Link to Bank Account; shown only when `party` is filled.
10. `contact_person` is a Link to Contact; shown only when `party` is filled and `party_type` is not Employee.
11. `contact_email` is a Data validated as Email; read-only, shown only when there is a `contact_person` or an Employee party, and `contact_email` is filled.

**Evidence** [payment_entry.json L170–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L170-L223) `<module>`; [payment_entry.json L536–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L536-L542) `<module>`; [payment_entry.json L577–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L577-L584) `<module>`; [payment_entry.json L693–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L693-L701) `<module>`; [payment_entry.json L716–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L716-L725) `<module>`; [payment_entry.json L736–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L736-L742) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-542"></a>

### E-ACC-PAY-542 · Payment Entry ledger account and bank reference fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The ledgers paid from and to, their types and currencies, and the bank reference fields of a Payment Entry are declared as follows.

**Steps**

1. `paid_from` is a Link to Account; mandatory, hidden in print, shown only when `payment_type` is Internal Transfer or Pay, or `party` is filled.
2. `paid_from_account_type` is a Data; hidden, fetched from `paid_from.account_type`.
3. `paid_from_account_currency` is a Link to Currency; mandatory, read-only, hidden in print, shown only when `paid_from` is filled.
4. `paid_to` is a Link to Account; mandatory, hidden in print, shown only when `payment_type` is Internal Transfer or Receive, or `party` is filled.
5. `paid_to_account_type` is a Data; hidden, fetched from `paid_to.account_type`.
6. `paid_to_account_currency` is a Link to Currency; mandatory, read-only, hidden in print, shown only when `paid_to` is filled.
7. `reference_no` is a Data; shown only when both `paid_from` and `paid_to` are filled, mandatory when either ledger account type is Bank.
8. `reference_date` is a Date; indexed, shown only when both `paid_from` and `paid_to` are filled, mandatory when either ledger account type is Bank.
9. `clearance_date` is a Date; read-only, not copied, hidden in print, shown only when the record is submitted.

**Evidence** [payment_entry.json L229–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L229-L273) `<module>`; [payment_entry.json L411–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L411-L440) `<module>`; [payment_entry.json L659–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L659-L672) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-543"></a>

### E-ACC-PAY-543 · Payment Entry amount and exchange rate fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The paid and received amounts, their after-tax and company currency copies and the two exchange rates are declared as follows.

**Steps**

1. The layout block `payment_amounts_section` is shown only when both `paid_to` and `paid_from` are filled.
2. `paid_amount` is a Currency in the currency named by `paid_from_account_currency`; mandatory.
3. `paid_amount_after_tax` is a Currency in the currency named by `paid_from_account_currency`; read-only, hidden.
4. `source_exchange_rate` is a Float; mandatory, precision 9, hidden in print.
5. `base_paid_amount` is a Currency in the company default currency; mandatory, read-only, hidden in print.
6. `base_paid_amount_after_tax` is a Currency in the company default currency; read-only, hidden.
7. `received_amount` is a Currency in the currency named by `paid_to_account_currency`; mandatory, hidden in print.
8. `received_amount_after_tax` is a Currency in the currency named by `paid_to_account_currency`; read-only, hidden, shown only when `received_amount` is nonzero and the type is not Internal Transfer.
9. `target_exchange_rate` is a Float; mandatory, precision 9, hidden in print.
10. `base_received_amount` is a Currency in the company default currency; mandatory, read-only, hidden in print, shown only when `received_amount` is nonzero.
11. `base_received_amount_after_tax` is a Currency in the company default currency; read-only, hidden, shown only when `received_amount` is nonzero.

**Evidence** [payment_entry.json L274–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L274-L335) `<module>`; [payment_entry.json L625–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L625-L658) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-544"></a>

### E-ACC-PAY-544 · Payment Entry reference and allocation fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The reference grid, its fetch buttons, the allocation totals, the unallocated and difference amounts and the write-off button are declared as follows.

**Steps**

1. The layout block `section_break_14` is shown only when `party`, `paid_from`, `paid_to`, `paid_amount` and `received_amount` are all filled.
2. `get_outstanding_invoices` is a Button; shown only when the record is a draft.
3. `get_outstanding_orders` is a Button; shown only when the record is a draft.
4. `references` is a Table to Payment Entry Reference; optional with no other constraint.
5. `payment_term_discounts_calculated` is a Check; read-only, hidden, default 0, not copied.
6. `total_allocated_amount` is a Currency; read-only, hidden in print, shown only when `paid_amount`, `received_amount` and `references` are present.
7. `base_total_allocated_amount` is a Currency in the company default currency; read-only, hidden in print.
8. `unallocated_amount` is a Currency; hidden in print, shown only when `paid_amount`, `received_amount` and `references` are present.
9. `difference_amount` is a Currency in the company default currency; read-only, hidden in print, shown only when both `paid_amount` and `received_amount` are nonzero.
10. `write_off_difference_amount` is a Button; shown only when `difference_amount` is nonzero.

**Evidence** [payment_entry.json L336–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L336-L396) `<module>`; [payment_entry.json L681–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L681-L692) `<module>`; [payment_entry.json L781–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L781-L789) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-545"></a>

### E-ACC-PAY-545 · Payment Entry tax, deduction and dimension fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The tax templates and tax grid, tax totals, deductions, withholding entries and accounting dimension fields of a Payment Entry are declared as follows.

**Steps**

1. `purchase_taxes_and_charges_template` is a Link to Purchase Taxes and Charges Template; shown only when `party_type` is Supplier.
2. `sales_taxes_and_charges_template` is a Link to Sales Taxes and Charges Template; shown only when `party_type` is Customer.
3. `taxes` is a Table to Advance Taxes and Charges; shown only when `party_type` is Supplier or Customer.
4. `base_total_taxes_and_charges` is a Currency in the company default currency; read-only.
5. `total_taxes_and_charges` is a Currency; read-only.
6. The layout block `deductions_or_loss_section` is shown only when both `paid_amount` and `received_amount` are nonzero is collapsible and opens when `deductions` has content.
7. `deductions` is a Table to Payment Entry Deduction; optional with no other constraint.
8. The layout block `section_tax_withholding_entry` is shown only when `apply_tds` is on is collapsible and opens when `apply_tds` is on and the record is a draft.
9. `tax_withholding_group` is a Link to Tax Withholding Group; optional with no other constraint.
10. `ignore_tax_withholding_threshold` is a Check; default 0.
11. `override_tax_withholding_entries` is a Check; default 0.
12. `tax_withholding_entries` is a Table to Tax Withholding Entry; read-only when `override_tax_withholding_entries` is off.
13. The layout block `accounting_dimensions_section` is collapsible.
14. `project` is a Link to Project; editable after submission, hidden in print.
15. `cost_center` is a Link to Cost Center; editable after submission.

**Evidence** [payment_entry.json L156–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L156-L162) `<module>`; [payment_entry.json L397–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L397-L410) `<module>`; [payment_entry.json L448–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L448-L455) `<module>`; [payment_entry.json L552–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L552-L557) `<module>`; [payment_entry.json L591–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L591-L624) `<module>`; [payment_entry.json L743–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L743-L775) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-546"></a>

### E-ACC-PAY-546 · Payment Entry status, remarks and printing fields

`data-model` · trigger `schema` · applies to Payment Entry · confidence high

The status, remarks, opening flag, printing, linking and repetition fields of a Payment Entry are declared as follows.

**Steps**

1. The layout block `section_break_12` is shown only when `paid_from`, `paid_to`, `paid_amount` and `received_amount` are all filled is collapsible.
2. `status` is a Select offering blank, Draft, Submitted, Cancelled; read-only, default Draft, not copied.
3. `custom_remarks` is a Check; default 0.
4. `remarks` is a Small Text; not copied, read-only when `custom_remarks` is off.
5. `base_in_words` is a Small Text; read-only, hidden in print.
6. `is_opening` is a Select offering No, Yes; default No, hidden in print, indexed, shown only when `book_advance_payments_in_separate_party_account` is on.
7. `title` is a Data; read-only, hidden, hidden in print.
8. `letter_head` is a Link to Letter Head; hidden in print.
9. `print_heading` is a Link to Print Heading; hidden in print.
10. `bank` is a Read Only; fetched from `bank_account.bank`.
11. `bank_account_no` is a Read Only; fetched from `bank_account.bank_account_no`.
12. `payment_order` is a Link to Payment Order; read-only, not copied, hidden in print.
13. `in_words` is a Small Text; read-only, hidden in print.
14. `amended_from` is a Link to Payment Entry; read-only, not copied, hidden in print.
15. `auto_repeat` is a Link to Auto Repeat; read-only, editable after submission, not copied, hidden in print.

**Evidence** [payment_entry.json L441–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L441-L447) `<module>`; [payment_entry.json L456–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L456-L528) `<module>`; [payment_entry.json L562–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L562-L576) `<module>`; [payment_entry.json L702–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L702-L715) `<module>`; [payment_entry.json L726–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L726-L735) `<module>`; [payment_entry.py L68–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L156) `PaymentEntry`

---

<a id="e-acc-pay-547"></a>

### E-ACC-PAY-547 · Payment Request type, party and source fields

`data-model` · trigger `schema` · applies to Payment Request · confidence high

The request direction, date, series, company, payment mode, party and source document fields of a Payment Request are declared as follows.

**Steps**

1. `payment_request_type` is a Select offering Outward, Inward; mandatory, default Inward.
2. `transaction_date` is a Date; optional with no other constraint.
3. `failed_reason` is a Data; read-only, hidden, not copied, hidden in print.
4. `naming_series` is a Select offering ACC-PRQ-.YYYY.-; mandatory, set only once, not copied, hidden in print.
5. `company` is a Link to Company; read-only.
6. `mode_of_payment` is a Link to Mode of Payment; optional with no other constraint.
7. `party_type` is a Link to DocType; optional with no other constraint.
8. `party` is a Dynamic Link whose target type is taken from `party_type`; optional with no other constraint.
9. `party_name` is a Data; read-only.
10. `reference_doctype` is a Link to DocType; read-only, not copied, hidden in print, hidden in reports.
11. `reference_name` is a Dynamic Link whose target type is taken from `reference_doctype`; read-only, not copied, hidden in print, indexed.

**Evidence** [payment_request.json L72–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L72-L150) `<module>`; [payment_request.json L413–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L413-L421) `<module>`; [payment_request.json L433–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L433-L439) `<module>`; [payment_request.json L451–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L451-L456) `<module>`; [payment_request.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L61-L128) `PaymentRequest`

---

<a id="e-acc-pay-548"></a>

### E-ACC-PAY-548 · Payment Request amount and subscription fields

`data-model` · trigger `schema` · applies to Payment Request · confidence high

The schedule reference grid, requested and outstanding amounts, currencies and subscription fields of a Payment Request are declared as follows.

**Steps**

1. `payment_reference` is a Table to Payment Reference; read-only.
2. `grand_total` is a Currency in the currency named by `currency`; mandatory, cannot be negative, read-only when `payment_reference` has at least one row.
3. `currency` is a Link to Currency; read-only.
4. `is_a_subscription` is a Check; default 0.
5. `outstanding_amount` is a Currency in the currency named by `party_account_currency`; read-only, cannot be negative, shown only when the record is submitted.
6. `party_account_currency` is a Link to Currency; read-only.
7. The layout block `subscription_section` is shown only when `is_a_subscription` is on.
8. `subscription_plans` is a Table to Subscription Plan Detail; optional with no other constraint.
9. Help text defines `grand_total` as an amount in the transaction currency and `outstanding_amount` as an amount in the currency of the party bank account.

**Evidence** [payment_request.json L156–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L156-L195) `<module>`; [payment_request.json L422–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L422-L432) `<module>`; [payment_request.json L444–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L444-L450) `<module>`; [payment_request.json L470–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L470-L476) `<module>`; [payment_request.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L61-L128) `PaymentRequest`

---

<a id="e-acc-pay-549"></a>

### E-ACC-PAY-549 · Payment Request bank and dimension fields

`data-model` · trigger `schema` · applies to Payment Request · confidence high

The bank account details fetched onto a Payment Request and its cost center and project are declared as follows.

**Steps**

1. The layout block `bank_account_details` is collapsible.
2. `bank_account` is a Link to Bank Account; optional with no other constraint.
3. `bank` is a Link to Bank; read-only, fetched from `bank_account.bank`.
4. `bank_account_no` is a Read Only; fetched from `bank_account.bank_account_no`.
5. `account` is a Read Only; fetched from `bank_account.account`.
6. `iban` is a Read Only with option IBAN; fetched from `bank_account.iban`.
7. `branch_code` is a Read Only; fetched from `bank_account.branch_code` only when empty.
8. `swift_number` is a Read Only; fetched from `bank.swift_number`.
9. The layout block `accounting_dimensions_section` is collapsible.
10. `cost_center` is a Link to Cost Center; optional with no other constraint.
11. `project` is a Link to Project; optional with no other constraint.

**Evidence** [payment_request.json L196–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L196-L273) `<module>`; [payment_request.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L61-L128) `PaymentRequest`

---

<a id="e-acc-pay-550"></a>

### E-ACC-PAY-550 · Payment Request message, gateway and status fields

`data-model` · trigger `schema` · applies to Payment Request · confidence high

The recipient message, payment gateway, status, order link and payment link fields of a Payment Request are declared as follows.

**Steps**

1. The layout block `recipient_and_message` is shown only when `payment_request_type` is Inward.
2. `print_format` is a Select; shown only when `payment_channel` is Email or blank.
3. `email_to` is a Data; optional with no other constraint.
4. `subject` is a Data; shown only when `payment_channel` is Email or blank.
5. `payment_gateway_account` is a Link to Payment Gateway Account; shown only when `payment_request_type` is Inward.
6. `status` is a Select offering blank, Draft, Requested, Initiated, Partially Paid, Payment Ordered, Paid, Failed, Cancelled; read-only, hidden, default Draft.
7. `make_sales_invoice` is a Check; read-only, hidden, default 0, shown only when `reference_doctype` is Sales Order.
8. The layout block `section_break_10` is shown only when `payment_request_type` is Inward, or `payment_channel` is Email or blank.
9. `message` is a Text; shown only when `payment_channel` is Email or blank.
10. `message_examples` is a HTML; hidden in print, shown only when `payment_channel` is Email or blank.
11. `mute_email` is a Check; read-only, hidden, default 0, not copied, hidden in print, hidden in reports.
12. The layout block `section_break_7` is shown only when `payment_request_type` is Inward is collapsible and opens when `payment_gateway_account` is filled.
13. `payment_gateway` is a Read Only; fetched from `payment_gateway_account.payment_gateway`.
14. `payment_account` is a Read Only; read-only, fetched from `payment_gateway_account.payment_account`.
15. `payment_channel` is a Select offering blank, Email, Phone, Other; read-only, fetched from `payment_gateway_account.payment_channel`, shown only when `payment_channel` is Phone.
16. `payment_order` is a Link to Payment Order; read-only.
17. `amended_from` is a Link to Payment Request; read-only, not copied, hidden in print.
18. `payment_url` is a Data validated as URL; read-only, maximum length 500.
19. `phone_number` is a Data; optional with no other constraint.

**Evidence** [payment_request.json L274–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L274-L412) `<module>`; [payment_request.json L461–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.json#L461-L465) `<module>`; [payment_request.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L61-L128) `PaymentRequest`

---

<a id="e-acc-pay-551"></a>

### E-ACC-PAY-551 · Amounts are computed before taxes are recalculated

`calculation` · trigger `validate` · applies to Payment Entry · confidence high

Validation computes received, company-currency, allocated, unallocated, exchange and difference amounts first and only afterwards recalculates the tax rows and after-tax totals; the amounts are not computed a second time. The included-tax figure used in the unallocated and difference amounts is therefore taken from `base_tax_amount` as it stood on the tax rows before this validation, as sent by the client or left by an earlier save. Tax initialization does not clear `base_tax_amount`; it is rewritten only by the later tax calculation.

**Steps**

1. Run `set_amounts`.
2. Run the amount check.
3. Run `apply_taxes`, then the after-tax totals.

**Edge cases**

- A payment created by code with an included tax and no prior `base_tax_amount` gets unallocated and difference amounts that ignore that tax on this pass.

**Porting notes**

- To reproduce the results exactly, keep this order; a port that recalculates taxes first would produce different balances for stale or missing tax amounts.

**Evidence** [payment_entry.py L191–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L191-L194) `PaymentEntry.validate`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1968–1974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1968-L1974) `PaymentEntry.initialize_taxes`; [payment_entry.py L2017–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2017-L2018) `PaymentEntry.calculate_taxes`

---

<a id="e-acc-pay-552"></a>

### E-ACC-PAY-552 · Payment Entry rows fail the party check

`validation` · trigger `validate` · applies to Payment Entry · confidence medium

Payment Entry is listed as an allowed reference type for Customer and Supplier, but a named reference of any type other than Journal Entry must carry a field named after the party type (`customer` or `supplier`) equal to the payment's party. The Payment Entry definition shipped by ERPNext has no such field, so validating a payment with an allocated Payment Entry reference is refused as not associated with the party. Allocations of this type made by reconciliation on submitted payments do not pass through this validation.

**Conditions**

- Party type is Customer or Supplier.
- The row references a Payment Entry, has a name and a non-zero allocation.

**Refused when**

- The referenced payment is reported as not associated with the party.

**Open questions**

- A custom field added by a site or another application with the party type name would change the outcome.

**Evidence** [payment_entry.py L858–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L858-L864) `PaymentEntry.get_valid_reference_doctypes`; [payment_entry.py L813–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L813-L819) `PaymentEntry.validate_reference_documents`; [payment_entry.py L88–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L88-L155) `PaymentEntry`

---

<a id="e-acc-pay-553"></a>

### E-ACC-PAY-553 · Withholding overwrites paid amount after tax

`calculation` · trigger `validate` · applies to Payment Entry · confidence medium

When withholding applies, updating the withholding tax rows ends by re-applying all payment taxes, after validation has already computed the four after-tax totals. Re-applying sets `paid_amount_after_tax` to `base_paid_amount` and, if there are tax rows, finally to the running total of the last row, both in company currency (with inclusive taxes, via the exclusive base first). `base_paid_amount_after_tax`, `received_amount_after_tax` and `base_received_amount_after_tax` are not recomputed, so they reflect the tax amounts present before withholding was recalculated.

**Conditions**

- Withholding applies to the payment ([E-ACC-PAY-404](/kb/rules/e-acc-pay-4/#e-acc-pay-404)).

**Edge cases**

- In a foreign-currency payment the stored `paid_amount_after_tax` is then a company-currency figure.

**Open questions**

- No test was found that asserts the after-tax totals of a payment with withholding.

**Evidence** [payment_entry.py L193–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L193-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L815–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L815-L816) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`; [payment_entry.py L1976–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1976-L1976) `PaymentEntry.initialize_taxes`; [payment_entry.py L2047–2048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2047-L2048) `PaymentEntry.calculate_taxes`; [payment_entry.py L1202–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1202-L1222) `PaymentEntry.set_amounts_after_tax`

---

<a id="e-acc-pay-554"></a>

### E-ACC-PAY-554 · HRMS replaces reference rules for payments

`integration` · trigger `called-by:PaymentEntry.validate_reference_documents,PaymentEntry.set_missing_ref_details` · applies to Payment Entry · confidence high

When HRMS is installed it replaces the Payment Entry class. Allowed reference types for an Employee become Expense Claim, Journal Entry, Employee Advance, Leave Encashment and Gratuity; Customer, Supplier and Shareholder lists are unchanged. The reference refresh is also replaced: for allocated rows it reads employee documents through HRMS and others through the standard lookup without passing the party account, requiring read access in both cases. A row with a non-zero `exchange_gain_loss` is never refreshed, whatever the document state, and during submit or cancel each changed field is written directly to the database even on a new record. HRMS also registers Expense Claim as an invoice type and Leave Encashment, Gratuity and Employee Advance as payable advance types.

**Conditions**

- The HRMS application is installed.

**Refused when**

- The user has no read access to a referenced document.

**Evidence** [hooks.py L167–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L167-L172) `<module>`; [employee_payment_entry.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L22-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [employee_payment_entry.py L32–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L32-L75) `EmployeePaymentEntry.set_missing_ref_details`; [employee_payment_entry.py L256–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L256-L262) `get_payment_reference_details`; [hooks.py L288–290](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L290) `<module>`; [payment_entry.py L858–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L858-L864) `PaymentEntry.get_valid_reference_doctypes`

---

<a id="e-acc-pay-555"></a>

### E-ACC-PAY-555 · Reverse GST paid on an advance

`posting` · trigger `called-by:PaymentEntry.build_gl_map (India regional override of add_regional_gl_entries)` · applies to Payment Entry · India-specific · confidence high

For a company in India, building the payment ledger map also reverses GST paid on the advance for each Sales Invoice or Journal Entry reference. Each GST account total from the payment tax rows is apportioned by the reference base amount over the base paid amount less included taxes, and the party account is credited against the reference while each GST account is debited against the payment.

**Conditions**

- The payment has tax rows and at least one uses a GST account of the company.
- Only Sales Invoice and Journal Entry references are processed.

**Steps**

1. Total the base tax amount of the GST tax rows by account.
2. Multiply each total by the reference base allocation and divide by the taxable base, rounded at base tax amount precision; a zero taxable base gives zero.
3. When the payment has no unallocated amount, the last reference instead takes each total less the shares of the other rows.
4. Date the rows on the later of the payment date and the referenced voucher date.
5. Convert the tax total to party currency with the payment rate, or one, at allocated amount precision.
6. Skip a reference already posted with the same date, detail and remark, recreating only its delinked payment ledger row.
7. Credit the party account of the reference and debit the tax accounts, tagged with the reference row name.

**Refused when**

- Refuse when the tax total in party currency plus the allocation exceeds the reference outstanding amount by more than 1, naming both figures and the reference.

**Edge cases**

- A reversal larger than the outstanding by 1 or less is tolerated.
- Reposting the recreated payment ledger row uses the advance adjustment flag and does not update outstanding.
- The limit check uses the reference row outstanding amount, looked up live when the row has none; in a reconciliation posting the allocation is first added back.
- When the payment is cancelled, `make_gl_entries` rebuilds the map and this override returns no rows for a reference already posted, so the reversal routine never sees them.

**Formula**

Share = round(account tax total × base allocation / (base paid amount − included taxes), tax precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Each GST account for its share | Party account of the reference for the total share | Proportionate GST on the allocation | No reversing entry is generated for these rows. On cancellation the rebuilt payment map omits them because the general entries already exist. They are flagged cancelled with all general rows of the voucher when the immutable ledger is off; with it on they stay unreversed. |

**Evidence** [payment_entry.py L1515–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1515-L1517) `PaymentEntry.build_gl_map`; [payment_entry.py L3940–3942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3940-L3942) `add_regional_gl_entries`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L401-L403) `<module>`; [payment_entry.py L162–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L171) `update_gl_for_advance_gst_reversal`; [payment_entry.py L173–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L173-L286) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L289–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L289-L346) `get_proportionate_taxes_for_reversal`; [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [general_ledger.py L902–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L911) `set_as_cancel`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-pay-556"></a>

### E-ACC-PAY-556 · Add reconciliation status to retrieved purchase invoices

`integration` · trigger `api:get_outstanding_reference_documents (India compliance override of the whitelisted method)` · applies to Payment Entry, Purchase Invoice · India-specific · confidence high

With the India compliance app installed, the outstanding documents request runs the standard retrieval first and then, when the result holds purchase invoices, attaches each invoice reconciliation status, read through a permission-filtered list and defaulting to empty text.

**Conditions**

- At least one returned row is a Purchase Invoice.

**Edge cases**

- The status is added to every returned row, so non-invoice rows receive empty text.
- Internal validation calls use the underlying retrieval and do not pass through this override.

**Evidence** [payment_entry.py L2510–2520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2510-L2520) `get_outstanding_reference_documents`; [hooks.py L668–672](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L668-L672) `<module>`; [payment_entry.py L26–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L26-L45) `get_outstanding_reference_documents`; [payment_entry.py L48–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L48-L62) `get_reconciliation_status_for_invoice_list`; [payment_entry.py L501–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L501-L503) `PaymentEntry.validate_allocated_amount_with_latest_data`

---

<a id="e-acc-pay-557"></a>

### E-ACC-PAY-557 · Draft when no bank or cash account is found

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence medium

When draft generation resolves no bank or cash account, it still builds the Payment Entry: the party side gets the party ledger and the other side of `paid_from` and `paid_to` starts blank. For a Customer or Supplier, the company default bank account ledger, if one exists, then fills that blank side. No early discount deduction is added and exchange rates and totals are not computed during generation, although the paid and received amounts were already reduced by any eligible discount.

**Conditions**

- No bank or cash account was resolved, also after the party bank account retry.

**Edge cases**

- A discounted draft generated this way has reduced amounts with no matching deduction.

**Porting notes**

- Decide explicitly whether to refuse generation here instead of returning a partial draft.

**Open questions**

- Saving such a draft depends on mandatory-field checks outside this function; no test exercises the case.

**Evidence** [payment_entry.py L3224–3232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3224-L3232) `get_payment_entry`; [payment_entry.py L3247–3272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3247-L3272) `get_payment_entry`; [payment_entry.py L3339–3350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3339-L3350) `get_payment_entry`; [payment_entry.py L421–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L421-L427) `PaymentEntry.set_bank_account_data`; [journal_entry.py L1443–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1443-L1444) `get_default_bank_cash_account`

---

<a id="e-acc-pay-558"></a>

### E-ACC-PAY-558 · Restore request statuses when an order is cancelled

`state` · trigger `on_cancel` · applies to Payment Order, Payment Request · confidence high

When a payment order of type Payment Request is cancelled, every distinct request named on its rows gets a new status, written in one bulk update. The status is derived from the request's current `outstanding_amount` against its requested amount in party account currency at `outstanding_amount` precision. It is Initiated for an Outward request or Requested otherwise when nothing has been paid, Paid when the outstanding is zero or less, and Partially Paid in between. The outstanding amount itself is not changed.

**Conditions**

- The order type is Payment Request.

**Steps**

1. Collect the distinct request names from the order rows.
2. Load each request with its requested amount in party currency.
3. Derive each status and write all of them together.

**Edge cases**

- The requests are not filtered by document status.
- Overlaps [E-ACC-PAY-055](/kb/rules/e-acc-pay-1/#e-acc-pay-055), which states the cancel handling of the whole order.

**Evidence** [payment_order.py L175–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L175-L190) `PaymentOrder.reset_payment_request_status`; [payment_order.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L163-L167) `PaymentOrder.update_payment_status`; [payment_order.py L54–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L54-L55) `PaymentOrder.get_reference_names`; [payment_request.py L1289–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1289-L1308) `get_payment_requests_with_total_requested`; [payment_request.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1311-L1315) `get_payment_request_status`

---

<a id="e-acc-pay-560"></a>

### E-ACC-PAY-560 · India: add pending GST to payment amounts offered for reconciliation

`calculation` · trigger `called-by:PaymentReconciliation.get_payment_entries` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

For India the advance-payment provider is replaced. It takes the core candidates and, when reconciliation conditions were passed, adds the GST still pending on each taxed payment entry. Pending GST is the credit minus the debit booked on the company's GST accounts by that payment, converted to party currency with the payment exchange rate and rounded at the precision of Sales Invoice `outstanding_amount` for the row currency. It is spread over all candidate rows of the same payment in proportion to their amounts, rounding the running share so the shares add up to the pending figure.

**Conditions**

- The India regional override is active for the current company or country.
- Conditions were passed and candidates exist.
- Only GL rows that are not cancelled, of voucher type Payment Entry, with `total_taxes_and_charges` other than zero, count.
- A payment with no tax row or a zero total candidate amount is left unchanged.

**Open questions**

- The override looks up the company by passing the list of party ledgers to a single-value lookup on Account; how the framework resolves that list was not established from the code.

**Formula**

pending = round((tax_amount − tax_amount_reversed) / exchange_rate); row share = round(pending × running amount / total amount) − previous running share; row amount increases by its share

**Evidence** [payment_reconciliation.py L220–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L220-L231) `PaymentReconciliation.get_payment_entries`; [payment_entry.py L372–392](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L372-L392) `get_advance_payment_entries_for_regional`; [payment_entry.py L387–423](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L387-L423) `get_advance_payment_entries_for_regional`; [payment_entry.py L497–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L497-L538) `get_taxes_summary`; [payment_entry.py L489–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L489-L494) `get_payment_exchange_rate`; [hooks.py L378–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L388) `<module>`; [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`

---

<a id="e-acc-pay-561"></a>

### E-ACC-PAY-561 · India: reduce allocations of GST-bearing advances to the taxable share

`calculation` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

For India, before allocations are applied, every allocation row whose payment entry booked GST on the company's GST accounts is rewritten. `amount` and `unreconciled_amount` become the payment's header `unallocated_amount`, and `allocated_amount` is multiplied by the taxable share of the payment and rounded at its field precision. The taxable amount is the base paid amount less GST included in the paid amount, and the share is taxable amount over taxable amount plus GST booked as credit. The difference amount already on the row is not recomputed.

**Conditions**

- The India regional override is active and there are allocation rows.
- The company has GST accounts and at least one allocation row refers to a Payment Entry with `total_taxes_and_charges` other than zero.
- Rows are matched to tax data by reference name only.

**Edge cases**

- This runs after the manual allocation checks of [E-ACC-PAY-140](/kb/rules/e-acc-pay-2/#e-acc-pay-140), which therefore see the amounts before the reduction.
- The GST total used for the share is the credit side only; debits that reversed it are not subtracted here.
- Several rows of one payment all receive the same header unallocated amount.

**Open questions**

- A rewritten `unreconciled_amount` is later compared with the reference row amount for payments linked to an order ([E-ACC-PAY-455](/kb/rules/e-acc-pay-4/#e-acc-pay-455)); whether such rows then fail that check was not established.

**Formula**

paid_proportion = taxable_amount / (taxable_amount + tax_amount); allocated_amount = round(allocated_amount × paid_proportion)

**Evidence** [payment_entry.py L429–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L429-L462) `adjust_allocations_for_taxes_in_payment_reconciliation`; [payment_entry.py L497–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L497-L538) `get_taxes_summary`; [payment_entry.py L540–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L540-L551) `get_taxes_summary`; [payment_entry.py L465–486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L465-L486) `get_included_taxes_query`; [hooks.py L392–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L392-L394) `<module>`; [payment_reconciliation.py L573–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L573-L574) `PaymentReconciliation.reconcile_allocations`

---

<a id="e-acc-pay-562"></a>

### E-ACC-PAY-562 · Create a request from the source form

`integration` · trigger `client` · applies to Payment Request, Sales Order, Sales Invoice, Purchase Order, Purchase Invoice · confidence high

The Payment Request button on a source form first fetches the unclaimed payment schedules ([E-ACC-PAY-226](/kb/rules/e-acc-pay-2/#e-acc-pay-226)). If there are none, or Accounts Settings `fetch_payment_schedule_in_payment_request` is off, it creates a request directly. Otherwise a dialog lists the schedules, all pre-selected, in the document currency; at least one must stay selected. The call sends the source type and name, the contact e-mail as `recipient_id`, direction Inward for Sales Order and Sales Invoice and Outward otherwise, the matching party type and party, and in the dialog case the selected rows as `schedules`. The returned request is opened in its form and is not asked to be submitted.

**Conditions**

- The button is offered to a user who may create a Payment Request, and only on a submitted source document.
- On a Sales Order the order is not Closed and `per_billed` is below 100 plus the over-billing allowance; an order On Hold still offers it.
- On a Sales Invoice the invoice is not a return and `outstanding_amount` is above zero.
- On a Purchase Order the order is neither Closed nor On Hold and `per_billed` is below 100.
- On a Purchase Invoice the invoice has a positive outstanding amount, is not a return and is not on hold.

**Settings**

- Accounts Settings `fetch_payment_schedule_in_payment_request` (on by default) turns the schedule selection dialog on.
- Accounts Settings `over_billing_allowance` widens the Sales Order condition.

**Refused when**

- The dialog does not proceed when no schedule is selected, and asks the user to select one.

**Evidence** [transaction.js L491–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L491-L545) `<module>`; [transaction.js L600–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L600-L634) `<module>`; [sales_order.js L1205–1212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1205-L1212) `<module>`; [sales_order.js L1032–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1032-L1033) `<module>`; [sales_invoice.js L144–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L144-L150) `<module>`; [purchase_order.js L435–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L435-L441) `<module>`; [purchase_invoice.js L144–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L144-L155) `<module>`; [accounts_settings.json L732–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L732-L735) `<module>`; [payment_request.py L1492–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1492-L1505) `get_available_payment_schedules`; [sales_order.js L989–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L989-L989) `<module>`; [sales_invoice.js L102–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L102-L102) `<module>`; [purchase_order.js L310–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L310-L310) `<module>`; [purchase_order.js L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L374-L375) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-pay-563"></a>

### E-ACC-PAY-563 · Unreconcile action and dialog on vouchers

`automation` · trigger `client:refresh` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Submitted sales invoices, purchase invoices, payment entries and journal entries of type Journal Entry, Bank Entry or Cash Entry offer an UnReconcile action when the server reference count is non-zero. The dialog lists the live linked references and requires at least one ticked row. For an invoice each ticked row becomes a selection with the linked document as voucher and the invoice as the against-voucher; for a payment or journal the open document is the voucher and the linked document is the target. The selections are sent to the server creation method.

**Refused when**

- Confirming with no row ticked shows a no-selection message.

**Edge cases**

- System credit or debit note journals get no action button, so their legacy unlinking is reached only through the Unreconcile Payment form.

**Evidence** [unreconcile.js L4–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L4-L70) `<module>`; [unreconcile.js L113–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/unreconcile.js#L113-L168) `<module>`; [unreconcile_payment.py L386–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L386-L388) `create_unreconcile_doc_for_selection`

---
