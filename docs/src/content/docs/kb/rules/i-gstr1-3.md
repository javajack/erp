---
title: "I-GSTR1: rules 242 to 311"
description: "Rule catalogue for GSTR-1: data, sections, books mapping, filing and logs, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [GSTR-1: data, sections, books mapping, filing and logs](/kb/india-gst/i-gstr1/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr1-242"></a>

### I-GSTR1-242 · Confirm a reset

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

After passing the pending-action check warn that reset will remove saved details. On confirmation send the current nil checkbox as a boolean, display reset progress and start polling after the action callback.

**Conditions**

- A refused override or declined confirmation sends no reset.

**Refused when**

- The confirmation asks the user to accept removal of saved return details before reset.

**Evidence** [gstr_1.js L2391–2406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2391-L2406) `<module>`

---

<a id="i-gstr1-243"></a>

### I-GSTR1-243 · React to proceed results

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Copy the form’s nil flag into controller data, refresh the empty message and send the boolean choice. Handle an immediate message or start polling if absent. Ready to File hides books, unfiled, reconciliation and errors, activates the filing tab, sets controller status and refreshes. Any other supplied filing status restores Upload, lists differing categories and offers to clear the display and synchronise unfiled data.

**Conditions**

- A response without filing status leaves the readiness display unchanged.

**Refused when**

- When categories disagree the dialog requests synchronisation and names the affected categories.

**Evidence** [gstr_1.js L2408–2422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2408-L2422) `<module>`; [gstr_1.js L2511–2552](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2511-L2552) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-244"></a>

### I-GSTR1-244 · Guard browser actions and transmit force

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

An idle check permits the action. Treat an active proceed request as upload for the warning. Accepting an override clears the marker, reenables controls and sets the force flag. On dispatch record the action, disable upload, reset, file and return-to-upload controls, overlay additional arguments on the captured filters, suffix the action with an underscore and gstr1 and send force or false.

**Conditions**

- The confirmation appears only for a truthy active marker. Cancellation or dismissing the warning blocks the new action.

**Refused when**

- An active operation requires explicit override to continue.

**Edge cases**

- The separate force flag can remain set for a subsequent dispatch.

**Porting notes**

- Reenabling clears the action marker but does not reset the separate force flag.

**Evidence** [gstr_1.js L2445–2459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2445-L2459) `<module>`; [gstr_1.js L2578–2631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2578-L2631) `<module>`

---

<a id="i-gstr1-245"></a>

### I-GSTR1-245 · Poll action status on a fixed schedule

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

An action's status is polled with the filters captured when the controller was built. The delays before successive polls are 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000 milliseconds; a resumed request polls at once and continues from the second delay. A response without a status code (`status_cd`) stops polling and leaves the controls as they are. While the status is IP and the retry index is below the number of delays, another poll is scheduled; the poll after the last listed delay therefore gets an undefined delay, and if it still returns IP it is handled as a final result ([I-GSTR1-246](/kb/rules/i-gstr1-3/#i-gstr1-246)).

**Conditions**

- Retries start at index zero.

**Edge cases**

- At the extra poll the timer receives an undefined delay.

**Evidence** [gstr_1.js L2333–2344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2333-L2344) `<module>`; [gstr_1.js L2461–2503](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2461-L2503) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-246"></a>

### I-GSTR1-246 · Complete polled actions

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

A polled result that is not rescheduled ([I-GSTR1-245](/kb/rules/i-gstr1-3/#i-gstr1-245)) is handled by the browser as follows. An upload with status P goes to filing preparation and nothing else happens. An upload with status PE first shows and activates the errors tab and then continues like every other result. The browser re-enables the action buttons; for status ER it raises the error explanation from the portal report, which ends the handling; after a reset it clears the view, regenerates the data and reloads it; after `proceed_to_file` it handles the response and then treats the action as upload for the notification. Finally it shows the success, partial, failure or pending alert only when the page is still the return route and the GSTIN, month or quarter and year on the form match the response.

**Conditions**

- Only an upload with status P returns before the action buttons are re-enabled.
- An upload with status PE does not return early, so it also reaches the re-enabling and the alert.
- The route and filter match applies only to the final alert.

**Refused when**

- For status ER the buttons are re-enabled and the returned error explanation is raised; no alert follows.

**Evidence** [gstr_1.js L2475–2509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2475-L2509) `<module>`; [gstr_1.js L2554–2576](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2554-L2576) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="i-gstr1-247"></a>

### I-GSTR1-247 · Validate the currency of proposed journal lines

`validation` · trigger `validate` · applies to Journal Entry, GSTR-1 · India-specific · confidence high

Journal validation reads each account’s currency, falling back to company currency. A company-currency account uses exchange rate one. For ordinary journals round each account-currency side to its field precision, multiply by exchange rate and round again to the matching company-side precision. The return helper supplies no explicit multi-currency switch.

**Conditions**

- A foreign currency requires multi-currency mode. The special multi-currency exchange gain or loss journal bypasses this conversion and the zero-row check.

**Refused when**

- A foreign account without multi-currency mode is rejected with instructions to enable that mode.
- A row with zero debit and credit is rejected and identified by row number.

**Evidence** [gstr_1.py L425–438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L438) `make_journal_entry`; [journal_entry.py L141–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L141-L148) `JournalEntry.validate`; [journal_entry.py L975–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L975-L979) `JournalEntry.validate_debit_credit_amount`; [journal_entry.py L1005–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1005-L1025) `JournalEntry.validate_multi_currency`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [journal_entry.py L1040–1043](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1040-L1043) `JournalEntry.set_exchange_rate`

---

<a id="i-gstr1-248"></a>

### I-GSTR1-248 · Require balanced submitted journals

`validation` · trigger `before_submit` · applies to Journal Entry, GSTR-1 · India-specific · confidence high

Accumulate company debit and credit separately, rounding each row to its field precision and the running sum to the corresponding total precision on each addition. Compute the difference at its own precision. Ordinary submission checks the difference before posting.

**Conditions**

- The submission balance check skips data import and multi-currency exchange gain or loss. Both sides cannot be populated on one row.

**Refused when**

- A row with both debit and credit is refused because the same line cannot carry both sides.
- A nonzero required balance difference stops submission and reports the discrepancy.

**Formula**

Difference = total debit minus total credit rounded at difference precision.

**Evidence** [gstr_1.py L425–438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L438) `make_journal_entry`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`; [journal_entry.py L981–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L981-L988) `JournalEntry.validate_total_debit_and_credit`

---

<a id="i-gstr1-249"></a>

### I-GSTR1-249 · Post a submitted return adjustment

`posting` · trigger `on_submit` · applies to Journal Entry, GSTR-1 · India-specific · confidence high

The return helper saves first and submits on request. Journal submission maps ordinary nonzero rows to GL accounts with company and account sides rounded at their field precisions. Transaction currency defaults to company currency at rate one, or the first foreign currency and rate on a multi-currency entry. Use the rounded account amount when currencies match and otherwise divide the rounded company amount by the transaction rate. After checks and processing, post a nonempty batch with multiple rows through payment-ledger handling and general ledger saving. Before posting, the batch is refused for a closed accounting period or a disabled account, and saving refuses a frozen date or a date in a closed period.

**Conditions**

- The return helper submits only when `auto_submit` equals 1. An empty processed batch does not save GL entries. Ordinary journals request outstanding updates.

**Steps**

1. Build ledger rows for nonzero journal lines.
2. Resolve transaction currency and calculate rounded sides.
3. Process and check the resulting batch.
4. Apply payment-ledger handling and save the general ledger entries.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls merging. When `use_legacy_budget_controller` is false the general ledger invokes budget validation for ordinary journals.

**Refused when**

- A processed batch with just one entry is rejected as an invalid posting with a possible account selection problem.
- A posting date in a closed accounting period for this voucher type is refused unless the user has the exempted role.
- A line on a disabled account of the company is refused.
- A posting date on or before the company’s frozen-till date is refused unless the user holds the allowed role and is not Administrator.
- A posting date on or before the latest submitted period closing date is refused.
- An opening entry is refused once a period closing voucher is submitted.

**Formula**

Transaction amount = rounded account amount for matching currency, otherwise rounded base amount divided by transaction exchange rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Each validated debit line account. | Each validated credit line account. | Journal amounts at field precision in company and account currencies, with transaction conversion as specified. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L1254–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1273) `JournalEntry.make_gl_entries`; [general_ledger.py L30–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L68) `make_gl_entries`; [general_ledger.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L157) `validate_disabled_accounts`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [general_ledger.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L451-L455) `save_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [general_ledger.py L873–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L899) `validate_against_pcv`

---

<a id="i-gstr1-250"></a>

### I-GSTR1-250 · Reverse the linked journal independently

`posting` · trigger `on_cancel` · applies to Journal Entry, GSTR-1 · India-specific · confidence high

Cancelling the Journal Entry rebuilds its GL mapping and, when nonempty, reverses that mapping: cancel payment-ledger effects, check the accounting period against the original posting date, then check freezing and period closing against the effective reversal date. In a mutable ledger mark originals cancelled, by voucher because rebuilt rows carry no names, and mark reversals cancelled, keeping the source date. In an immutable ledger reversals stay active, default to the cancellation day and originals are not marked. Each nonzero movement swaps debit and credit in company, account and transaction currencies and records a cancellation remark naming the voucher. Linked exchange gain or loss journals are then cancelled, tax withholding cancellation runs and advance and asset references are unlinked.

**Conditions**

- This applies to cancellation of a submitted Journal Entry, not to changing return status. The normal call supplies neither partial cancellation nor a replacement date.

**Steps**

1. Run payment-ledger cancellation and the accounting restrictions.
2. Mark originals cancelled when required by the ledger mode.
3. Write swapped entries with the reversal date and markers.
4. Cancel linked exchange journals and run the withholding and unlinking steps.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes dates and cancellation markers.

**Refused when**

- A closed accounting period for this voucher type blocks cancellation unless the user has the exempted role.
- A reversal date on or before the frozen-till date is refused unless the user holds the allowed role and is not Administrator.
- A reversal date on or before the latest submitted period closing date is refused.
- An opening entry cannot be reversed once a period closing voucher is submitted.

**Porting notes**

- The reversal is derived from a freshly built mapping rather than the stored, merged ledger rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The former credit account. | The former debit account. | Original amount on each currency basis. | The cancellation itself makes the opposite posting. |

**Evidence** [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [general_ledger.py L873–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L899) `validate_against_pcv`; [journal_entry.py L333–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L336) `JournalEntry.on_cancel`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-251"></a>

### I-GSTR1-251 · Connect sales changes to the log

`automation` · trigger `called-by:validate_backdated_transaction` · applies to Sales Invoice, GST Return Log · India-specific · confidence high

Route submission and pre-cancellation through the filing-date check of [I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113). Before updating a submitted invoice also run it for changed port, shipping bill number or shipping bill date. This allows authorised changes to invalidate the posting month and, where applicable, add an action comment.

**Conditions**

- Skip opening invoices. Without a company GSTIN the company must be in India and its GST category must differ from Unregistered. Shipping validation requires at least one changed shipping field.

**Evidence** [gst_return_log.py L308–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L318) `update_is_not_latest_gstr1_data`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [sales_invoice.py L115–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L115-L120) `on_submit`; [sales_invoice.py L144–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L150) `before_cancel`; [sales_invoice.py L188–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L188-L195) `validate_shipping_fields_after_submit`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `ignore_gst_validations`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [hooks.py L266–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L281) `<module>`

---

<a id="i-gstr1-252"></a>

### I-GSTR1-252 · Recheck changed addresses on submitted sales

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, GST Return Log · India-specific · confidence high

For a submitted sales invoice synchronise changed address-dependent values first. Reject a switch of GST scope. If customer or supplier address changed or the place of supply changed, check for an electronic invoice or waybill before the filing-date check in [I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113).

**Conditions**

- Require submitted status, active GST validation and Sales Invoice for the filing check. The scope test requires the scope field and precedes the change short circuit.

**Refused when**

- A change in GST scope is refused with instructions to cancel and amend.
- An existing electronic waybill or invoice blocks address or supply changes until cancelled.

**Evidence** [gst_return_log.py L308–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L318) `update_is_not_latest_gstr1_data`; [gst_settings.py L650–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L650-L674) `restrict_gstr_1_transaction_for`; [transaction.py L2129–2132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2129-L2132) `<module>`; [transaction.py L2160–2193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2193) `sync_address_dependent_fields_after_submit`; [hooks.py L266–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L275) `<module>`

---

<a id="i-gstr1-253"></a>

### I-GSTR1-253 · Connect payment changes to the log

`automation` · trigger `called-by:validate_backdated_transaction` · applies to Payment Entry, GST Return Log · India-specific · confidence high

On customer payment submission and before cancellation of a taxed payment, scan tax rows until the first nonzero GST amount. Run the filing-date guard in [I-GSTR1-113](/kb/rules/i-gstr1-1/#i-gstr1-113) once for that action. Ordinary, reverse-charge and refund tax types qualify.

**Conditions**

- Submission requires Customer. The cancellation path requires taxes but has no party test here. Zero or unrecognised tax rows do not trigger the guard.

**Evidence** [gst_return_log.py L308–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L318) `update_is_not_latest_gstr1_data`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [payment_entry.py L92–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L92-L96) `on_submit`; [payment_entry.py L104–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L104-L108) `before_cancel`; [payment_entry.py L111–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L111-L115) `validate_backdated_transaction`; [hooks.py L213–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L213-L219) `<module>`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`

---

<a id="i-gstr1-254"></a>

### I-GSTR1-254 · Recheck the token and clear it when renewal is refused

`state` · trigger `called-by:auto_refresh_authtoken` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Immediately before a renewal, nothing is sent when the loaded credential has no token, no expiry, or an expiry at or before the current time. A renewal flag is set for the request and cleared on every exit. While it is set, an invalid public key error is treated as an authorisation failure. On a returned authorisation failure the token and session IP are cleared only on the Returns credential matching GSTIN, username and the old token, the GST Settings cache is cleared and the change is committed outside tests.

**Conditions**

- A token replaced by a new login while the renewal was running does not match and is kept.
- An expiry equal to the current time can pass the job's selection but fails this check.

**Edge cases**

- An invalid public key error during renewal therefore does not fetch a new certificate or retry.

**Evidence** [gstr_utils.py L63–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L63-L97) `auto_refresh_authtoken`; [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [taxpayer_base.py L282–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L282-L292) `TaxpayerAuthenticate.get_auth_token`; [taxpayer_base.py L294–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L294-L312) `TaxpayerAuthenticate.reset_auth_token`; [taxpayer_base.py L468–478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L468-L478) `TaxpayerBaseAPI.is_ignored_error`

**Tests cited** `TestReturnsLogin.test_failed_renew_asks_for_otp`, `TestReturnsLogin.test_failed_renew_keeps_a_new_login`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-255"></a>

### I-GSTR1-255 · Persist login token fields

`state` · trigger `called-by:TaxpayerBaseAPI.process_response` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Response processing persists login data only for a response that carries a truthy `auth_token`. It then puts that token on the client, and also a session expiry when `expiry` is truthy and a decrypted session key when `sek` is truthy. The values are written to the GST Credential row of the same GSTIN, username and Returns service (the session key base64 encoded), and the GST Settings cache is cleared. Expiry or session key arriving without a token is not stored.

**Conditions**

- Only a response with a truthy token reaches the persisting step.

**Edge cases**

- `authenticate_otp` processes the returned response a second time, so the same token can be written twice and the expiry is recomputed from the later time.

**Formula**

Session expiry = current time + min(integer portal expiry, 360) minutes.

**Evidence** [gstr_utils.py L45–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L45-L52) `authenticate_otp`; [taxpayer_base.py L219–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L219-L252) `TaxpayerAuthenticate.decrypt_response`; [taxpayer_base.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L30-L30) `<module>`; [taxpayer_base.py L408–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L417) `TaxpayerBaseAPI.process_response`; [taxpayer_base.py L413–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L413-L417) `TaxpayerBaseAPI.decrypt_response`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-256"></a>

### I-GSTR1-256 · Establish the taxpayer session

`validation` · trigger `called-by:TaxpayerBaseAPI.setup` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Set up Returns credentials without requiring a password. Include registration, its state prefix, username, a 32-character transaction identifier and session IP. Request authentication when a token is absent or an OTP supplied and return OTP-related interruptions. Add return type and role or period headers when supplied. A returned authorisation failure starts authentication again. For encrypted data verify a supplied integrity tag before decoding the result.

**Conditions**

- Sandbox is unsupported. Integrity comparison requires response data and a supplied tag.

**Settings**

- GST Settings `sandbox_mode` prevents taxpayer setup.

**Refused when**

- Sandbox mode prevents Returns access and reports the unsupported mode.
- A failed integrity check refuses the payload and identifies a message authentication mismatch.
- A portal reply with status code 0 whose error code is not in the ignored list stops the request with the portal's message (or the whole response).
- An invalid-public-key reply triggers a refresh of the portal certificate and is refused with a message about the key.

**Evidence** [gstr_utils.py L38–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L60) `request_otp`; [taxpayer_base.py L338–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L338-L353) `TaxpayerBaseAPI.setup`; [taxpayer_base.py L355–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L355-L391) `TaxpayerBaseAPI._request`; [taxpayer_base.py L408–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L432) `TaxpayerBaseAPI.decrypt_response`; [taxpayer_base.py L451–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L466) `TaxpayerBaseAPI.handle_error_response`

---

<a id="i-gstr1-257"></a>

### I-GSTR1-257 · Advance field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The advance conversion table applies the following field correspondences in order. It maps `flag` without renaming, `pos` to `place_of_supply`, `diff_percent` to `diff_percentage`, `itms` to `items`, `rt` to `tax_rate`. It maps `ad_amt` to `total_taxable_value`, `iamt` to `total_igst_amount`, `camt` to `total_cgst_amount`, `samt` to `total_sgst_amount`, `csamt` to `total_cess_amount`. It maps `error_cd` to `error_code`, `error_msg` to `error_message`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [advances.py L19–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L19-L32) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestAT.test_convert_to_internal_data_format`, `TestAT.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-258"></a>

### I-GSTR1-258 · Registered invoice field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The registered invoice conversion table applies the following field correspondences in order. It maps `flag` without renaming, `inum` to `document_number`, `idt` to `document_date`, `val` to `document_value`, `pos` to `place_of_supply`. It maps `rchrg` to `reverse_charge`, `inv_typ` to `document_type`, `diff_percent` to `diff_percentage`, `itms` to `items`, `itm_det` to `item_details`. It maps `rt` to `tax_rate`, `txval` to `taxable_value`, `iamt` to `igst_amount`, `camt` to `cgst_amount`, `samt` to `sgst_amount`. It maps `csamt` to `cess_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [b2b.py L11–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L11-L28) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestB2B.test_convert_to_internal_data_format`, `TestB2B.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-259"></a>

### I-GSTR1-259 · Large consumer invoice field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The large consumer invoice conversion table applies the following field correspondences in order. It maps `flag` without renaming, `inum` to `document_number`, `idt` to `document_date`, `val` to `document_value`, `diff_percent` to `diff_percentage`. It maps `itms` to `items`, `itm_det` to `item_details`, `rt` to `tax_rate`, `txval` to `taxable_value`, `iamt` to `igst_amount`. It maps `csamt` to `cess_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [b2cl.py L12–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L12-L24) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestB2CL.test_convert_to_internal_data_format`, `TestB2CL.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-260"></a>

### I-GSTR1-260 · Other consumer field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The other consumer conversion table applies the following field correspondences in order. It maps `flag` without renaming, `txval` to `total_taxable_value`, `typ` to `document_type`, `diff_percent` to `diff_percentage`, `pos` to `place_of_supply`. It maps `rt` to `tax_rate`, `iamt` to `total_igst_amount`, `camt` to `total_cgst_amount`, `samt` to `total_sgst_amount`, `csamt` to `total_cess_amount`. It maps `error_cd` to `error_code`, `error_msg` to `error_message`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [b2cs.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L13-L26) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestB2CS.test_convert_to_internal_data_format`, `TestB2CS.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-261"></a>

### I-GSTR1-261 · Registered note field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The registered note conversion table applies the following field correspondences in order. It maps `flag` without renaming, `ntty` to `transaction_type`, `nt_num` to `document_number`, `nt_dt` to `document_date`, `pos` to `place_of_supply`. It maps `rchrg` to `reverse_charge`, `inv_typ` to `document_type`, `val` to `document_value`, `diff_percent` to `diff_percentage`, `itms` to `items`. It maps `rt` to `tax_rate`, `txval` to `taxable_value`, `iamt` to `igst_amount`, `samt` to `sgst_amount`, `camt` to `cgst_amount`. It maps `csamt` to `cess_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [cdnr.py L18–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L18-L35) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestCDNR.test_convert_to_internal_data_format`, `TestCDNR.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-262"></a>

### I-GSTR1-262 · Unregistered note field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The unregistered note conversion table applies the following field correspondences in order. It maps `flag` without renaming, `typ` to `document_type`, `ntty` to `transaction_type`, `nt_num` to `document_number`, `nt_dt` to `document_date`. It maps `val` to `document_value`, `pos` to `place_of_supply`, `diff_percent` to `diff_percentage`, `itms` to `items`, `rt` to `tax_rate`. It maps `txval` to `taxable_value`, `iamt` to `igst_amount`, `csamt` to `cess_amount`, `error_cd` to `error_code`, `error_msg` to `error_message`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [cdnur.py L16–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L16-L32) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestCDNUR.test_convert_to_internal_data_format`, `TestCDNUR.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-263"></a>

### I-GSTR1-263 · Issued range field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The issued range conversion table applies the following field correspondences in order. It maps `from` to `from_sr_no`, `to` to `to_sr_no`, `totnum` to `total_count`, `cancel` to `cancelled_count`, `net_issue` without renaming. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [doc_issue.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L11-L17) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestDOC_ISSUE.test_convert_to_internal_data_format`, `TestDOC_ISSUE.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-264"></a>

### I-GSTR1-264 · Export field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The export conversion table applies the following field correspondences in order. It maps `flag` without renaming, `inum` to `document_number`, `idt` to `document_date`, `val` to `document_value`, `sbpcode` to `shipping_port_code`. It maps `sbnum` to `shipping_bill_number`, `sbdt` to `shipping_bill_date`, `itms` to `items`, `txval` to `taxable_value`, `rt` to `tax_rate`. It maps `iamt` to `igst_amount`, `csamt` to `cess_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [exports.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L13-L26) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestExports.test_convert_to_internal_data_format`, `TestExports.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-265"></a>

### I-GSTR1-265 · HSN field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The hsn conversion table applies the following field correspondences in order. It maps `hsn_sc` to `hsn_code`, `desc` to `description`, `uqc` to `uom`, `qty` to `quantity`, `txval` to `total_taxable_value`. It maps `iamt` to `total_igst_amount`, `camt` to `total_cgst_amount`, `samt` to `total_sgst_amount`, `csamt` to `total_cess_amount`, `rt` to `tax_rate`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [hsn.py L18–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L18-L29) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestHSNSUM.test_convert_to_internal_data_format`, `TestHSNSUM.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-266"></a>

### I-GSTR1-266 · Nil supply field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The nil supply conversion table applies the following field correspondences in order. It maps `sply_ty` to `document_type`, `expt_amt` to `exempted_amount`, `nil_amt` to `nil_rated_amount`, `ngsup_amt` to `non_gst_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [nil_rated.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L11-L16) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestNilRated.test_convert_to_internal_data_format`, `TestNilRated.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-267"></a>

### I-GSTR1-267 · Operator field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The operator conversion table applies the following field correspondences in order. It maps `etin` to `ecommerce_gstin`, `suppval` to `total_taxable_value`, `igst` to `total_igst_amount`, `cgst` to `total_cgst_amount`, `sgst` to `total_sgst_amount`. It maps `cess` to `total_cess_amount`, `flag` without renaming. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [supecom.py L9–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L9-L17) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestSUPECOM.test_convert_to_internal_data_format`, `TestSUPECOM.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

---

<a id="i-gstr1-268"></a>

### I-GSTR1-268 · Map filed and actual summary amounts

`integration` · trigger `called-by:to_canonical` · applies to GSTR-1 · India-specific · confidence high

The summary reader maps `sec_nm` and then `typ` to `description`, so the latter wins when both exist. It maps `ttl_rec` to `no_of_records`, `ttl_val` to `total_document_value` and `ttl_tax` to `total_taxable_value`. The fields `ttl_igst`, `ttl_cgst`, `ttl_sgst` and `ttl_cess` populate `total_igst_amount`, `total_cgst_amount`, `total_sgst_amount` and `total_cess_amount` respectively. It maps `act_val` and `act_tax` to `actual_document_value` and `actual_taxable_value`. The four fields `act_igst`, `act_sgst`, `act_cgst` and `act_cess` become `actual_igst`, `actual_sgst`, `actual_cgst` and `actual_cess` respectively. Fields not in the summary key table are dropped.

**Conditions**

- Only present source fields participate. Apply the special overrides in [I-GSTR1-088](/kb/rules/i-gstr1-1/#i-gstr1-088) afterwards.

**Evidence** [summary.py L132–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L132-L146) `read_row`; [summary.py L17–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L17-L47) `<module>`; [gstr1.py L47–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L94) `<module>`; [steps.py L13–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L15) `pick`

**Tests cited** `TestKeyTables.test_summary_table_is_not_reversible_and_does_not_have_to_be`

---

<a id="i-gstr1-269"></a>

### I-GSTR1-269 · Map summary treatment and serial fields

`integration` · trigger `called-by:to_canonical` · applies to GSTR-1 · India-specific · confidence high

The portal treatment fields `ttl_expt_amt`, `ttl_ngsup_amt` and `ttl_nilsup_amt` supply totals for `exempted_amount`, `non_gst_amount` and `nil_rated_amount` respectively. Construct the three destination names by adding the prefix `total_` to the treatment names. The portal fields `ttl_doc_issued` and `ttl_doc_cancelled` supply `total_count` and `cancelled_count`.

**Conditions**

- Only supplied fields are mapped. The separate overrides in [I-GSTR1-088](/kb/rules/i-gstr1-1/#i-gstr1-088) depend on the section code.

**Evidence** [summary.py L132–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L132-L146) `read_row`; [summary.py L17–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L17-L47) `<module>`; [gstr1.py L47–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L94) `<module>`; [steps.py L13–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L15) `pick`

**Tests cited** `TestSummary.test_document_ranges_count_what_was_issued`

---

<a id="i-gstr1-270"></a>

### I-GSTR1-270 · Translate portal summary section codes into category names

`integration` · trigger `called-by:to_canonical` · applies to GSTR-1 · India-specific · confidence high

The description of a summary line is translated from the portal's code. `AT`, `B2B`, `B2CL`, `B2CS`, `TXPD`, `EXP`, `CDNR`, `CDNUR`, `SUPECOM`, `HSN` (older returns), `HSN_B2B`, `HSN_B2C`, `NIL`, `DOC_ISSUE` and `TTL_LIAB` become the matching category, subcategory or total-liability names, with `TXPD` meaning adjusted advances. `B2B_4A`, `B2B_4B`, `B2B_6C`, `B2B_SEZWP` and `B2B_SEZWOP` become regular, reverse-charge, deemed export, SEZ paid and SEZ unpaid. `B2BA`, its five variants and `ATA`, `B2CLA`, `B2CSA`, `TXPDA`, `EXPA`, `CDNRA`, `CDNURA` and `SUPECOMA` become the same names marked as amended. The `ECOM` and `ECOMA` family codes and any unknown value are kept as they are.

**Conditions**

- The line type `typ` replaces the section name `sec_nm` as the description when both are present, and it is translated by the same table.
- The reader's index key uses `sec_nm`, but the overview later indexes rows by this description.

**Evidence** [summary.py L132–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L132-L146) `read_row`; [summary.py L49–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L49-L119) `<module>`; [summary.py L149–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L149-L171) `to_canonical`; [gstr1.py L6–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L6-L44) `<module>`; [summary.py L17–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L17-L47) `<module>`

**Tests cited** `TestSummary.test_an_amended_ecommerce_section_names_its_subsections`, `TestSummary.test_a_summary_without_subsections_falls_back_to_our_own`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-271"></a>

### I-GSTR1-271 · Translate selected portal sections to template sheet names

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

For template selection translate `b2b` to `b2b,sez,de`, `nil` to `exemp`, `txpd` to `atadj`, `doc_issue` to `docs` and `supeco` to `eco`. Translate `hsn_b2b` to `hsn(b2b)` and `hsn_b2c` to `hsn(b2c)`. The keys `exp`, `b2cl`, `b2cs`, `cdnr`, `cdnur`, `at` and `hsn` keep their spellings.

**Conditions**

- Only recognised keys supply sheet names after section expansion in [I-GSTR1-189](/kb/rules/i-gstr1-2/#i-gstr1-189).

**Evidence** [gstr_1_export.py L71–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L71-L77) `_get_excel_sheet_names`; [gstr1.py L219–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L259) `<module>`; [gstr1.py L345–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L345-L360) `<module>`; [gstr1.py L171–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L171-L175) `<module>`

**Tests cited** `TestGSTR1Export.test_non_hsn_section_returns_single_sheet`, `TestGSTR1Export.test_hsn_pre_bifurcation_returns_single_sheet`, `TestGSTR1Export.test_hsn_post_bifurcation_returns_both_split_sheets`, `TestGSTR1Export.test_supeco_resolves_to_eco_sheet`, `TestGSTR1Export.test_unknown_section_returns_empty_list`

---

<a id="i-gstr1-272"></a>

### I-GSTR1-272 · Select shared invoice detail columns

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

On both tabs the registered groups show date, linked invoice number, customer registration and name, invoice type, reverse charge, place, taxable value, integrated, central and state tax, cess and face value. The books tab uses these columns for large consumer sales too. Registered notes on both tabs and unregistered notes in books add the transaction type first. Exports on both tabs keep date, invoice number, customer name, type, shipping bill number and date, port, rate, taxable value, integrated tax, cess and face value.

**Conditions**

- The ordinary full tax columns omit rate unless the caller requests it. Export tax columns omit place.

**Evidence** [gstr_1.js L910–1010](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L910-L1010) `<module>`; [gstr_1.js L1012–1066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1012-L1066) `<module>`; [gstr_1.js L1235–1333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1235-L1333) `<module>`; [gstr_1.js L1336–1368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1368) `<module>`; [gstr_1.js L1554–1583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1583) `<module>`

---

<a id="i-gstr1-273"></a>

### I-GSTR1-273 · Select government consumer and note detail columns

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For large consumer invoices show date, linked invoice number, customer name, place, rate, taxable value, integrated tax, cess and face value. Unregistered notes also identify the transaction type and document type. Other consumer totals show type, place, rate, taxable value and all four tax components. Nil rows show type, nil, exempt, non-GST and total taxable amounts. Reconciliation uses the filing layout with a detail control, status and differences.

**Conditions**

- The filing tab chooses a layout by subtype. The unfiled and reconciliation tabs inherit those choices.

**Evidence** [gstr_1.js L1235–1325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1235-L1325) `<module>`; [gstr_1.js L1554–1583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1583) `<module>`; [gstr_1.js L1782–1904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1782-L1904) `<module>`; [gstr_1.js L1915–1926](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1915-L1926) `<module>`; [gstr_1.js L1928–1935](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1928-L1935) `<module>`; [gstr_1.js L1953–1982](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1953-L1982) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-274"></a>

### I-GSTR1-274 · Display supporting schedules in the return

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Legacy and split HSN detail show code, description, unit, quantity, tax rate, taxable value and the four taxes. Operator detail shows a type description, operator GSTIN and name, taxable value and the four taxes. Issued-document detail shows the document nature, first and last serial numbers and total, draft and cancelled counts. Both advance schedules show place of supply, tax rate, taxable value and the four taxes; in the books tab they begin with a date, a document number and the customer name, where receipts link the number to Payment Entry and adjustments link it to Sales Invoice.

**Conditions**

- These layouts apply to the matching detail section. Separate status fields depend on the tab.

**Evidence** [gstr_1.js L1067–1169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1067-L1169) `<module>`; [gstr_1.js L1171–1231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1171-L1231) `<module>`; [gstr_1.js L1235–1284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1235-L1284) `<module>`; [gstr_1.js L1336–1368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1368) `<module>`; [gstr_1.js L1554–1583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1583) `<module>`; [gstr_1.js L1505–1551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1505-L1551) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-275"></a>

### I-GSTR1-275 · Preserve nil invoice identity in the books view

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For each nil books row show the transaction type, date, linked invoice number, buyer registration and name, document type, three separate treatment amounts and document value. The filing layout instead shows the treatment amounts and total taxable value against the description without the individual invoice identifiers.

**Conditions**

- The chosen tab determines the layout for the nil section.

**Evidence** [gstr_1.js L1440–1503](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1440-L1503) `<module>`; [gstr_1.js L1336–1368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1368) `<module>`; [gstr_1.js L1827–1862](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1827-L1862) `<module>`

---

<a id="i-gstr1-276"></a>

### I-GSTR1-276 · Drill from summary to category detail

`report` · trigger `client` · applies to GSTR-1 · confidence high

On each return tab the Detailed view starts disabled. Clicking a category link in the summary stores that category as the filter category, switches every shown tab to the detailed view of that category and enables the view switch. A category without a column definition on a tab leaves that tab's table as it was. In the detailed view, clicking a cell of a filterable column adds an equals filter on the trimmed cell text, or removes it if the same filter already exists, and applies the filters. The back arrow returns to the summary.

**Conditions**

- Switching views does nothing while no category has been chosen and the view is Summary. The filter control is shown only in the detailed view of a category that has filter fields.

**Evidence** [return_tabs.js L87–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L87-L100) `<module>`; [return_tabs.js L139–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L139-L155) `<module>`; [return_tabs.js L175–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L175-L192) `<module>`; [return_tabs.js L244–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L244-L271) `<module>`; [return_tabs.js L399–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L399-L408) `<module>`; [filter_group.js L119–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L119-L126) `<module>`; [gstr_1.js L448–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L448-L460) `<module>`

---

<a id="i-gstr1-277"></a>

### I-GSTR1-277 · Filters carried into a category that has no filter fields

`report` · trigger `client` · applies to GSTR-1 · confidence medium

When the chosen category changes and the new category has filter fields, the browser clears the existing filters. When the new category has no filter fields, the clearing step is skipped: earlier filters are still read and applied to the new category's rows while the filter control is hidden, and the pending category-changed marker makes the next filter change skip its refresh.

**Open questions**

- This follows from reading the code and was not run; whether the split HSN categories are meant to inherit filters is not stated.

**Evidence** [return_tabs.js L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L20-L33) `<module>`; [return_tabs.js L124–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L124-L131) `<module>`; [return_tabs.js L139–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L139-L169) `<module>`; [return_tabs.js L194–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L194-L197) `<module>`; [gstr_1.js L448–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L448-L539) `<module>`

---

<a id="i-gstr1-278"></a>

### I-GSTR1-278 · Present summary rows as a collapsible tree

`report` · trigger `client` · applies to GSTR-1 · confidence high

A summary table is drawn as a tree. Rows at depth zero are bold in every column and are not clickable; in other rows the description is a link that opens the category, and its trimmed text is used as the category name. The footer offers Collapse All and Expand All, showing one at a time and starting with Collapse All. Detailed views are flat and hide both buttons.

**Evidence** [return_tabs.js L139–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L139-L141) `<module>`; [return_tabs.js L343–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L343-L362) `<module>`; [return_tabs.js L385–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L385-L440) `<module>`; [return_tabs.js L482–499](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L482-L499) `<module>`; [gstr_1.js L851–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L851-L865) `<module>`

---

<a id="i-gstr1-279"></a>

### I-GSTR1-279 · Title each return tab and show data age

`report` · trigger `client` · applies to GSTR-1 · confidence high

The books tab is titled Summary of Books, the reconcile tab as books against filed or unfiled data, and the errors tab Error Summary with a request to fix the errors and upload again. When a tab's data carries a `creation` time, the footer shows how long ago it was created, replacing any earlier caption; the reconcile and errors tabs show no such caption. An empty table says there is no data, except that the reconcile tab says no differences were found.

**Evidence** [return_tabs.js L202–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L202-L202) `<module>`; [return_tabs.js L442–459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L442-L459) `<module>`; [gstr_1.js L1370–1370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1370-L1370) `<module>`; [gstr_1.js L1928–1935](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1928-L1935) `<module>`; [gstr_1.js L1951–1951](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1951-L1951) `<module>`; [gstr_1.js L1980–1990](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1980-L1990) `<module>`; [gstr_1.js L2029–2030](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2029-L2030) `<module>`

---

<a id="i-gstr1-280"></a>

### I-GSTR1-280 · GST Return Log form fields and list presentation

`data-model` · trigger `client` · applies to GST Return Log · India-specific · confidence high

The GST Return Log cannot be created from the ordinary new-record screen (it is flagged `in_create`) and opens as a list by default, showing return period, GSTIN and return type as list columns. Its filing summary holds filing status (free text with no option list), return period, company, return type, filing preference, the Is Nil Return checkbox (`is_nil`, off by default), filing date (a date), acknowledgement number and GSTIN; all are read-only. The action table (`actions`, rows of GSTR Action) is read-only. A hidden read-only long-text field (`section_summary`) caches totals for the return export tool and is not copied with the record.

**Evidence** [gst_return_log.json L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L5-L6) `<module>`; [gst_return_log.json L45–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L45-L95) `<module>`; [gst_return_log.json L197–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L197-L210) `<module>`; [gst_return_log.json L227–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L227-L252) `<module>`; [gst_return_log.js L30–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.js#L30-L33) `<module>`

---

<a id="i-gstr1-281"></a>

### I-GSTR1-281 · Mark which overview rows count toward totals

`calculation` · trigger `called-by:SummarizeGSTR1.get_subcategory_summary` · applies to GST Return Log · India-specific · confidence high

Each local subtype summary row starts with two contribution flags. `consider_in_total_taxable_value` is false for the three HSN subtypes, documents issued and operator collection, and true otherwise. `consider_in_total_tax` is false for those same subtypes and also for registered reverse charge and operator payment, and true otherwise.

**Evidence** [generate_gstr_1.py L208–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L208-L232) `SummarizeGSTR1.default_subcategory_summary`; [gstr1.py L367–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L367-L379) `<module>`

---

<a id="i-gstr1-282"></a>

### I-GSTR1-282 · A change in an earlier month of a quarter invalidates only that month

`state` · trigger `called-by:restrict_gstr_1_transaction_for` · applies to GST Return Log · India-specific · confidence medium

A transaction change clears the latest-data flag only on the GSTR1 log named after the month and year of its posting date. A Quarterly return for a closing month reads books from the two months before as well, but that closing month's log is not cleared by a change dated in one of those earlier months, so its cached books can still be treated as current.

**Open questions**

- This follows from reading the code and was not run; no other invalidation of the closing month's log was found among the callers searched.

**Evidence** [gst_return_log.py L308–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L311) `update_is_not_latest_gstr1_data`; [gstr_1.py L499–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L499-L513) `get_gstr_1_from_and_to_date`; [generate_gstr_1.py L719–724](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L719-L724) `GenerateGSTR1.get_books_gstr1_data`

---

<a id="i-gstr1-284"></a>

### I-GSTR1-284 · Warn an open form that books changed

`integration` · trigger `client` · applies to GSTR-1, GST Return Log · India-specific · confidence high

When a stale-books event arrives, the open form converts its period to a month name and year and ignores it unless registration, month and year match the form. If no orange notice is already shown it states that books changed after the computation and makes Generate the primary action. The server sends the event with the posting month’s period after clearing the latest flag, whether or not that log exists.

**Conditions**

- `company_gstin`, `month_or_quarter` and `year` must all match.

**Edge cases**

- A form open on a quarter-closing month does not react to a change posted in an earlier month of that quarter, because the month names differ.

**Evidence** [gstr_1.js L125–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L125-L147) `<module>`; [gst_return_log.py L308–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L318) `update_is_not_latest_gstr1_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-285"></a>

### I-GSTR1-285 · Tolerate or fail on a missing attachment row

`state` · trigger `called-by:get_file_doc` · applies to GSTR-1, GST Return Log · India-specific · confidence high

The attachment is located only by log type, log name and field. A missing File row clears the framework message and yields nothing: reading then returns no data and leaves the pointer in place, and removal still clears the pointer and deletes nothing. Only a missing physical file makes reading clear the pointer. Updating a populated field expects the File to exist and has no fallback.

**Conditions**

- Applies to a populated or empty attachment field of a GST Return Log.

**Edge cases**

- An update of a field whose File row is gone fails when saving on the empty result.

**Evidence** [gst_return_log.py L321–334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L321-L334) `get_file_doc`; [gst_return_log.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L64-L72) `GSTReturnLog.get_json_for`; [gst_return_log.py L101–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L101-L114) `GSTReturnLog.update_json_for`; [gst_return_log.py L120–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L120-L124) `GSTReturnLog.remove_json_for`

---

<a id="i-gstr1-286"></a>

### I-GSTR1-286 · Date the ledger balance shown beside the return

`report` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_net_gst_liability` · applies to GSTR-1, GL Entry · India-specific · confidence high

The ledger balance covers the same window as the books: the named month, or the whole quarter for a Quarterly preference when the month is divisible by 3; without a preference it is the single month. Entries count by their own posting date, so a reversal dated outside the window does not offset the original. The page shows integrated, central, state and combined cess as credit minus debit above the data, formatting absent values as zero.

**Conditions**

- A positive figure means credits exceed debits on the Output account.
- The page passes its company, registration, month, year and preference.

**Evidence** [gstr_1.py L461–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L461-L492) `get_net_gst_liability`; [gstr_1.py L499–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L499-L513) `get_gstr_1_from_and_to_date`; [gstr_1.js L567–596](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L567-L596) `<module>`; [gstr_1.js L2741–2752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2741-L2752) `<module>`

---

<a id="i-gstr1-288"></a>

### I-GSTR1-288 · Default the page filing preference from the log

`defaulting` · trigger `client` · applies to GSTR-1, GST Return Log · India-specific · confidence high

When the page has month, year and registration it asks for the preference saved on that period’s log and sets the form field to it, or to Monthly when the server returns nothing. The lookup reads only the stored value, creating no log.

**Conditions**

- Any of `month_or_quarter`, `year` or `company_gstin` missing skips the lookup.

**Refused when**

- Missing GSTR-1 permission refuses the lookup.

**Evidence** [gstr_1.js L2678–2688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2678-L2688) `<module>`; [gstr_1.py L518–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L518-L529) `get_filing_preference_from_log`

---

<a id="i-gstr1-289"></a>

### I-GSTR1-289 · Add the auxiliary sheets of the books workbook

`report` · trigger `called-by:BooksExcel.export_data` · applies to GSTR-1 · India-specific · confidence high

After the invoices sheet, the books workbook adds one sheet each for nil-rated, exempt and non-GST supplies (sheet `exemp`), the HSN summary (`hsn`), advances received (`at`), advances adjusted (`atadj`) and documents issued (`docs`), in that order. A sheet is created only when its category has at least one row, and none has a totals row. Supplies through e-commerce operators get no sheet and are not on the invoices sheet either. The HSN sheet holds the business and consumer HSN rows together.

**Evidence** [gstr_1_export.py L941–954](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L941-L954) `BooksExcel.create_other_sheets`; [gstr1.py L243–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L243-L259) `SheetName`; [gstr1.py L298–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L320) `<module>`; [gstr_1_export.py L957–971](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L957-L971) `BooksExcel.get_document_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-290"></a>

### I-GSTR1-290 · Columns of the books nil and HSN sheets

`report` · trigger `called-by:BooksExcel.create_other_sheets` · applies to GSTR-1 · India-specific · confidence high

The nil and exempt sheet lists, in order: transaction type, document date, document number, customer name, document type, upload status, nil-rated amount, exempted amount, non-GST amount and document value; it has no customer GSTIN, place of supply or taxable value column. The HSN sheet lists HSN code, description, unit, tax rate, document type, upload status, quantity, total value, taxable value, IGST, CGST, SGST and CESS. In the HSN rows the document type is the HSN sub-category and the total value is the sum of the taxable value and the tax amounts of the grouped lines.

**Edge cases**

- The quantity column has no number format, so it shows the stored figure.

**Formula**

HSN total value = taxable value + IGST + CGST + SGST + CESS

**Evidence** [gstr_1_export.py L1232–1282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1232-L1282) `BooksExcel.get_nil_exempt_headers`; [gstr_1_export.py L1125–1165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1125-L1165) `BooksExcel.get_hsn_headers`; [gstr_1_export.py L1203–1230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1203-L1230) `BooksExcel.get_amount_headers`; [gstr_1_books_map.py L258–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L258-L274) `BooksDataMapper.process_data_for_hsn_summary`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `BooksDataMapper`

---

<a id="i-gstr1-291"></a>

### I-GSTR1-291 · Columns of the books advance and document sheets

`report` · trigger `called-by:BooksExcel.create_other_sheets` · applies to GSTR-1 · India-specific · confidence high

The advances received sheet lists advance date, payment entry number, customer, place of supply, upload status, taxable value, IGST, CGST, SGST and CESS. The advances adjusted sheet has the same layout with its first two columns titled as adjustment date and adjustment entry number. Neither sheet shows a tax rate or the invoice an advance was adjusted against. The documents-issued sheet lists document type, upload status, serial from, serial to, total count, draft count and cancelled count; it has no net-issued column.

**Edge cases**

- Adjustment amounts are stored negated by the books mapper and the workbook prints them with that sign.

**Evidence** [gstr_1_export.py L1069–1095](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1069-L1095) `BooksExcel.get_at_headers`; [gstr_1_export.py L1097–1123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1097-L1123) `BooksExcel.get_txp_headers`; [gstr_1_export.py L1167–1201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1167-L1201) `BooksExcel.get_doc_issue_headers`; [gstr_1_export.py L1203–1230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1203-L1230) `BooksExcel.get_amount_headers`; [gstr_1_books_map.py L346–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L346-L361) `BooksDataMapper.process_data_for_advances_received_or_adjusted`; [gstr_1_books_map.py L529–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L529-L538) `GSTR1BooksData.prepare_advances_received_or_adjusted_data`

---

<a id="i-gstr1-292"></a>

### I-GSTR1-292 · Books workbook shows stored detail rows unchanged

`report` · trigger `called-by:BooksExcel.__init__` · applies to GSTR-1 · India-specific · confidence high

The books workbook is built from the stored books snapshot only: nothing is recomputed from the ledger at download time. Only entries stored under a sub-category that belongs to a portal category are used, so the separately stored `aggregate_data` groups are ignored and the workbook shows the detail rows, unlike the government spreadsheet, which lays the aggregated groups over the detail ([I-GSTR1-194](/kb/rules/i-gstr1-2/#i-gstr1-194)). Besides the copy and filtering described in [I-GSTR1-200](/kb/rules/i-gstr1-2/#i-gstr1-200), no value is transformed: dates are written as the stored values, amounts keep their stored signs, document ranges marked as excluded stay listed, and drafts are not added to the cancelled count.

**Edge cases**

- Flattening reads the item list of every `b2b`, `b2cl`, `exp`, `cdnr` and `cdnur` row, including placeholders that are filtered out afterwards.

**Evidence** [gstr_1_export.py L894–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L894-L897) `BooksExcel.__init__`; [gstr_1_export.py L899–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L899-L924) `BooksExcel.process_data`; [gstr_1_export.py L84–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L84-L104) `DataProcessor.process_data`; [gstr_1_export.py L136–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L136-L136) `DataProcessor.flatten_invoice_items_to_rows`; [gstr_1_export.py L48–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L48-L54) `<module>`; [gstr_1_export.py L197–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L197-L199) `GovExcel.process_data`; [gstr_1_json_map.py L46–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L46-L61) `get_category_wise_data`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `JsonKey`

---

<a id="i-gstr1-293"></a>

### I-GSTR1-293 · Exports depend on an existing period log and stored files

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_filed_as_excel, download_books_as_excel, download_reconcile_as_excel` · applies to GSTR-1 · India-specific · confidence high

All three workbook downloads open the GST Return Log named from GSTR1, the period and the company GSTIN, and read previously stored files; none of them generates missing data. The government spreadsheet reads the filed file when the log has a filed attachment and the books file otherwise, the books workbook reads the books file, and the reconciliation workbook reads both the reconciliation summary and the reconciliation detail. No friendly message is raised for missing data: the request fails with an unhandled lookup error when a required file is not stored, and with the framework's error when the log does not exist. If the file record exists but the file content is gone from disk, reading it clears that attachment field on the log before the download fails.

**Refused when**

- The period has no GST Return Log for the registration: the framework refuses to load the document.
- A required stored file is absent: the download fails with an unhandled missing-key error.

**Porting notes**

- A download request can therefore write to the log (clearing a stale file pointer). A re-implementation should report missing data explicitly.

**Evidence** [gstr_1_export.py L169–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L169-L180) `GovExcel.generate`; [gstr_1_export.py L894–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L894-L897) `BooksExcel.__init__`; [gstr_1_export.py L1299–1304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1299-L1304) `ReconcileExcel.__init__`; [gstr_1_export.py L2191–2197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2191-L2197) `download_filed_as_excel`; [gstr_1_export.py L2202–2206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2202-L2206) `download_books_as_excel`; [gstr_1_export.py L2211–2215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2211-L2215) `download_reconcile_as_excel`; [gst_return_log.py L47–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L47-L62) `GSTReturnLog.load_data`; [gst_return_log.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L64-L72) `GSTReturnLog.get_json_for`

---

<a id="i-gstr1-294"></a>

### I-GSTR1-294 · Selected sections that match nothing are dropped silently

`validation` · trigger `called-by:GovExcel.generate, get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Section names passed to the government downloads are not checked against a list. A name that matches no data key simply contributes nothing, so a selection made only of unknown or empty sections produces an export without data rows instead of a refusal. The JSON download filters the already converted portal payload by the names as sent, without the HSN expansion that the spreadsheet applies ([I-GSTR1-189](/kb/rules/i-gstr1-2/#i-gstr1-189)).

**Conditions**

- A non-empty selection was supplied.

**Edge cases**

- When none of the selected names maps to a template sheet, the spreadsheet keeps all the template sheets, unfilled, because sheet removal is skipped for an empty sheet list.

**Evidence** [gstr_1_export.py L2161–2168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2161-L2168) `_filter_data_by_sections`; [gstr_1_export.py L2298–2299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2298-L2299) `get_gstr_1_json`; [gstr_1_export.py L183–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L183-L188) `GovExcel.generate`; [gstr_1_export.py L234–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L234-L235) `GovExcel.build_excel`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-295"></a>

### I-GSTR1-295 · Section preference is stored unvalidated for the user

`permission` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.set_section_preference` · applies to GSTR-1 · India-specific · confidence medium

Saving the section preference needs only export permission on GSTR-1: no company or registration check is made and the section names are not validated. The value is a single default of the signed-in user under `gstr1_download_sections`, so it applies to every company and period and each save replaces the previous one. It does not itself filter any download; the download methods filter only by the selection sent with each request. Unlike the download methods, this method tries to parse an empty string as JSON instead of treating it as no selection.

**Refused when**

- The user lacks export permission on GSTR-1: the request is refused by the permission check.

**Open questions**

- What the framework's JSON parser does with an empty string is outside the sources read.

**Evidence** [gstr_1_export.py L2180–2186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2180-L2186) `set_section_preference`; [gstr_1_export.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L44-L45) `<module>`; [gstr_1_export.py L2195–2197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2195-L2197) `download_filed_as_excel`

---

<a id="i-gstr1-296"></a>

### I-GSTR1-296 · Load the stored reconciliation for export

`report` · trigger `called-by:download_reconcile_as_excel` · applies to GSTR-1 · India-specific · confidence high

The reconciliation workbook reads two stored files of the period log: the summary, used as it is, and the detail. The detail is first turned from keyed records into one list of rows per sub-category, then the rows of sub-categories that share a portal category are appended into one list, so all registered-recipient types share one sheet and the business and consumer HSN rows share another. Books and portal data are not compared again at download time, so the workbook reflects the last stored reconciliation.

**Evidence** [gstr_1_export.py L1294–1304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1294-L1304) `ReconcileExcel.__init__`; [gst_return_log.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L55-L60) `GSTReturnLog.load_data`; [generate_gstr_1.py L789–812](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L789-L812) `GenerateGSTR1.normalize_data`; [gstr_1_json_map.py L46–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L46-L61) `get_category_wise_data`; [gstr1.py L322–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L322-L343) `<module>`

---

<a id="i-gstr1-297"></a>

### I-GSTR1-297 · Source of the unpaired identity columns in reconciliation

`report` · trigger `called-by:ReconcileExcel.get_data` · applies to GSTR-1 · India-specific · confidence high

Columns that carry no `books_` or `gstr_1_` prefix (document type, date, number, customer GSTIN and name, shipping details, HSN code, description, unit, rate and match status) come from the reconciliation row itself. That row starts as a copy of the portal record, or of the books record when the portal has none. For categories that hold a list of records per key, the transaction type, document number, document date, customer GSTIN, customer name and reverse charge are blanked, so those cells are empty. The stored list of differing fields is not exported, so a mismatch in a field without a paired column, such as shipping details, shows only as the match status.

**Evidence** [generate_gstr_1.py L391–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L391-L408) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L478–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L478-L494) `ReconcileGSTR1.get_empty_row`; [generate_gstr_1.py L256–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L256-L264) `ReconcileGSTR1`; [generate_gstr_1.py L434–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L434-L447) `ReconcileGSTR1.get_reconciled_row`; [gstr_1_export.py L1577–1619](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1577-L1619) `ReconcileExcel.get_exp_headers`; [gstr_1_export.py L1931–1949](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1931-L1949) `ReconcileExcel.get_hsn_headers`

---

<a id="i-gstr1-298"></a>

### I-GSTR1-298 · Highlight differing paired cells in the reconciliation workbook

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

On each category sheet that has data, every books column and its portal column are compared row by row with a spreadsheet conditional format: a cell that is not blank and differs from its partner is shown in bold red. Both columns of a pair carry the rule, so when one side is blank only the filled cell is marked. The comparison is exact, with no tolerance, and is re-evaluated by the spreadsheet if a user edits a cell. Books columns are shaded green, portal columns blue and the two difference columns pink.

**Evidence** [exporter.py L310–347](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L310-L347) `Worksheet.apply_conditional_formatting`; [exporter.py L182–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L182-L183) `Worksheet.create`; [gstr_1_export.py L2062–2080](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2062-L2080) `ReconcileExcel.get_amount_field_columns`; [gstr_1_export.py L2028–2052](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2028-L2052) `ReconcileExcel.get_tax_difference_columns`

---

<a id="i-gstr1-299"></a>

### I-GSTR1-299 · Draft documents show as differing cancelled counts

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

The reconciliation compares documents issued after adding the books draft count to the books cancelled count, but the stored books object keeps the original figures. The documents sheet therefore prints the books cancelled count without drafts and has no draft column. When such a range is listed for another difference and has drafts, its cancelled cells can be highlighted as unequal although the reconciliation treated them as equal.

**Evidence** [generate_gstr_1.py L461–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L461-L471) `ReconcileGSTR1.comparable_books_values`; [generate_gstr_1.py L416–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L416-L454) `ReconcileGSTR1.get_reconciled_row`; [gstr_1_export.py L1869–1880](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1869-L1880) `ReconcileExcel.get_doc_issue_headers`

---

<a id="i-gstr1-300"></a>

### I-GSTR1-300 · Reconciliation styling persists in the running process

`automation` · trigger `called-by:ReconcileExcel.export_data` · applies to GSTR-1 · confidence medium

The reconciliation workbook passes a light grey data fill and a dark grey title fill to the shared workbook writer, which merges them into style tables held on the class instead of on the workbook. The fills (and the data row height of 15 passed by other exports) therefore remain for later exports made by the same server process, unless those override them.

**Porting notes**

- Keep export style defaults local to each workbook. This is a hazard visible in the code, not intended behaviour.

**Open questions**

- Not observed at run time; inferred from the class-level dictionaries.

**Evidence** [gstr_1_export.py L1291–1292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1291-L1292) `ReconcileExcel`; [gstr_1_export.py L1397–1398](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1397-L1398) `ReconcileExcel.create_sheet`; [gstr_1_export.py L887–887](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L887-L887) `BooksExcel`; [exporter.py L112–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L112-L124) `Worksheet`; [exporter.py L165–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L165-L171) `Worksheet.create`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-301"></a>

### I-GSTR1-301 · Keep quarterly side lists and metadata out of the upload payload

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

The portal payload is built only from books entries stored under a known sub-category. The quarterly lists `already_included_docs_for_quarterly` and `excluded_docs_for_quarterly`, the `rounding_difference` entry and the `creation` stamp have no sub-category mapping, so nothing in them is written to the JSON, whether or not a section filter is used.

**Evidence** [gstr_1_export.py L2293–2296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2293-L2296) `get_gstr_1_json`; [gstr_1_json_map.py L66–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L66-L75) `convert_to_gov_data_format`; [gstr_1_json_map.py L51–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L51-L61) `get_category_wise_data`; [gstr1.py L322–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L322-L343) `<module>`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`; [gstr_1_export.py L2251–2251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2251-L2251) `get_gstr_1_json`; [gst_return_log.py L75–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L75-L76) `GSTReturnLog.update_json_for`

---

<a id="i-gstr1-302"></a>

### I-GSTR1-302 · Portal error fields that readers do not keep

`integration` · trigger `called-by:convert_to_internal_data_format (error mode, GenerateGSTR1.process_upload_gstr1)` · applies to GSTR-1 · India-specific · confidence high

The upload error report can list only rows whose reader kept an error code or message. Registered invoices and notes, large consumer invoices and exports keep the errors sent on the group, not ones sent on an individual invoice. The issued-documents reader and the e-commerce operator reader have no error fields in their key tables, so rejected ranges and operator rows do not appear in the report.

**Evidence** [doc_issue.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L11-L17) `<module>`; [supecom.py L9–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L9-L17) `<module>`; [b2b.py L11–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L11-L28) `<module>`; [b2b.py L67–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L67-L74) `to_canonical.buyer`; [b2cl.py L12–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L12-L24) `<module>`; [b2cl.py L35–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L35-L41) `to_canonical.state`; [cdnr.py L18–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L18-L35) `<module>`; [cdnr.py L62–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L62-L69) `to_canonical.buyer`; [exports.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L13-L26) `<module>`; [exports.py L55–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L55-L59) `to_canonical`; [gstr_1_json_map.py L33–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L33-L43) `convert_to_internal_data_format`; [generate_gstr_1.py L925–927](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L925-L927) `FileGSTR1.process_upload_gstr1`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-303"></a>

### I-GSTR1-303 · Advance rows of one supply place share the first row header

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

When advance rows are written, all rows of one place of supply become items under a single header, taken from the first row met for that place. The differential percentage, the `flag` marker and the error fields of later rows are therefore lost. A delete marker on the first row applies to the whole place, including its other rates, while a delete marker on a later row is not sent and that row's amounts are sent as an ordinary item.

**Edge cases**

- The export marks only the first row of a stored list for deletion.

**Porting notes**

- Whether the portal expects the delete marker per place or per rate is not established by the code.

**Open questions**

- Is losing a later row's delete marker intended?

**Evidence** [advances.py L82–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L82-L94) `to_gov`; [advances.py L19–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L19-L46) `<module>`; [gstr_1_export.py L2273–2286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2273-L2286) `get_gstr_1_json`

---

<a id="i-gstr1-304"></a>

### I-GSTR1-304 · Convert a state code or place string in the general mapper

`calculation` · trigger `called-by:ITC04DataMapper value formatters` · applies to ITC-04 data mappings · India-specific · confidence high

The general place formatter receives a string. If the whole string is numeric it returns the number, a hyphen and the state name for that number; an unknown number yields the literal text None after the hyphen. Any other string is cut to the part before its first hyphen, which turns a stored place back into its state number.

**Evidence** [gstr_mapper_utils.py L110–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L110-L114) `GovDataMapper.map_place_of_supply`; [itc_04_json_map.py L85–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L85-L97) `FGReceived.__init__`

---

<a id="i-gstr1-305"></a>

### I-GSTR1-305 · Empty login code when no new code can be requested

`validation` · trigger `api:india_compliance.gst_india.utils.gstr_utils.authenticate_otp` · applies to GST Credential · India-specific · confidence high

If the login code passed to authentication is empty outside a background job, a new code is requested instead. When the portal answers with status 1, the user is asked for the code. When the reply gets past the common response checks (which already refuse a failed reply whose error code is not ignored) but its status is not 1, the request returns nothing, and the endpoint then passes that empty value into response processing, which fails with an unexplained programming error.

**Refused when**

- An empty code whose new request returns a reply that is neither refused nor of status 1 ends in an unhandled error rather than a user message.

**Evidence** [gstr_utils.py L48–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L48-L52) `authenticate_otp`; [taxpayer_base.py L140–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L140-L145) `TaxpayerAuthenticate.request_otp`; [taxpayer_base.py L148–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L148-L172) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L408–411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L411) `TaxpayerBaseAPI.process_response`; [taxpayer_base.py L451–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L452) `TaxpayerBaseAPI.handle_error_response`; [taxpayer_base.py L451–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L460) `TaxpayerBaseAPI.handle_error_response`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-306"></a>

### I-GSTR1-306 · Customer names are resolved once per section read and stored

`defaulting` · trigger `called-by:the registered invoice and registered note readers` · applies to GSTR-1 · India-specific · confidence high

Each read of the registered-invoice section or the registered-note section keeps its own cache of names by buyer GSTIN, so every GSTIN is looked up once per section. The name found at that moment, or `Unknown` when no Customer matches, is copied into each stored row. The lookup itself and its permission check are those of [I-GSTR1-044](/kb/rules/i-gstr1-1/#i-gstr1-044).

**Porting notes**

- The stored name is not refreshed when a Customer is created later; only converting the portal data again picks it up.

**Evidence** [_shared.py L111–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L111-L116) `customer_name`; [b2b.py L63–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L63-L74) `to_canonical`; [cdnr.py L58–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L58-L69) `to_canonical`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-307"></a>

### I-GSTR1-307 · Login code endpoints accept any allowed request method

`permission` · trigger `api:request_otp, generate_evc_otp` · applies to GST Credential · India-specific · confidence high

The endpoints that request a login code (`request_otp`) and an electronic verification code (`generate_evc_otp`) are exposed without a restriction on the HTTP method, although each call asks the portal to issue a code. Their access checks are those of [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121), and their behaviour is described in [I-GSTR1-122](/kb/rules/i-gstr1-2/#i-gstr1-122) and [I-GSTR1-124](/kb/rules/i-gstr1-2/#i-gstr1-124).

**Porting notes**

- Expose code-issuing operations as non-idempotent requests.

**Evidence** [gstr_utils.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L42) `request_otp`; [gstr_utils.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L55-L60) `generate_evc_otp`

---

<a id="i-gstr1-308"></a>

### I-GSTR1-308 · Send a token renewal and store the new session

`integration` · trigger `called-by:auto_refresh_authtoken` · applies to GST Credential · India-specific · confidence high

A renewal posts the action `REFRESHTOKEN` with the application key, username and current token to the authentication endpoint, the application key being encrypted with the session key. When the reply carries a new token, the token, the expiry and the session key in it are written to the matching Returns credential as described in [I-GSTR1-255](/kb/rules/i-gstr1-3/#i-gstr1-255). The expiry is now plus the smaller of the portal's value and 360 minutes.

**Evidence** [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [taxpayer_base.py L258–263](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L258-L263) `TaxpayerAuthenticate.encrypt_request`; [taxpayer_base.py L413–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L413-L417) `TaxpayerBaseAPI.decrypt_response`; [taxpayer_base.py L219–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L219-L250) `TaxpayerAuthenticate.decrypt_response`; [taxpayer_base.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L30-L30) `<module>`; [gstr_utils.py L86–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L86-L87) `auto_refresh_authtoken`

**Tests cited** `TestReturnsLogin.test_login_stays_active_through_the_day`

---

<a id="i-gstr1-309"></a>

### I-GSTR1-309 · Fetch, verify and merge the files of a queued download

`integration` · trigger `called-by:TaxpayerBaseAPI.get_files, IMSAPI.get_files` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Each file listed in the reply is downloaded in order. Its SHA-256 hash must equal the listed one; it is then unpacked from the compressed archive (the first member ending in .json), decrypted with the reply's key and parsed. The first result is the base and each later one is folded into it: objects merge recursively, lists are joined, two numbers under the same key are added, a null never replaces a value, and otherwise the later value wins.

**Refused when**

- A file whose hash differs is refused, and the user is told it may be corrupted or tampered with.

**Edge cases**

- A reply listing no files gives an empty result.

**Evidence** [taxpayer_base.py L78–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L78-L92) `FilesAPI.get_all`; [taxpayer_base.py L94–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L94-L105) `FilesAPI.process_response`; [taxpayer_base.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L107-L109) `FilesAPI.decrypt_data`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `merge_dicts`; [__init__.py L1215–1232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1215-L1232) `tar_gz_bytes_to_data`; [gstr_utils.py L153–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L153-L157) `_download_queued_request`

---

<a id="i-gstr1-310"></a>

### I-GSTR1-310 · File request for Invoice Management System downloads

`integration` · trigger `called-by:IMSAPI.download_files` · applies to GST Return Log, GSTR Import Log · India-specific · confidence medium

For an `IMS` download the file request sends only the GSTIN and token as parameters, with the period as a header. Only a `queued` reply is returned as it is. A no-documents reply is not recognised here and goes on to file fetching, which expects a key and a file list.

**Open questions**

- Can the portal answer an IMS file request with a no-documents code?

**Evidence** [taxpayer_returns.py L350–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L350-L351) `IMSAPI.download_files`; [taxpayer_returns.py L353–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L353-L364) `IMSAPI.get_files`; [taxpayer_base.py L78–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L78-L82) `FilesAPI.get_all`; [gstr_utils.py L149–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L149-L157) `_download_queued_request`

---

<a id="i-gstr1-311"></a>

### I-GSTR1-311 · A queued download that fails is polled again

`state` · trigger `called-by:_download_queued_request run as a background job` · applies to GST Return Log, GSTR Import Log · India-specific · confidence medium

The worker runs as a background job, and the framework rolls the transaction back when it raises. The deletion of the import log requested before re-raising is therefore undone, as is the clearing of the request token when saving fails, so the row is picked up again by the next poll. The error is logged. When the failure was a missing or refused login, a task run after the job still clears the stored token and session IP and commits.

**Refused when**

- A download failure is re-raised to the job runner after the deletion request.
- A job without an OTP whose login is missing or expired is refused as an invalid token.

**Edge cases**

- Database deadlock and lock-timeout errors are instead retried inside the job.

**Porting notes**

- Decide explicitly whether a failed download is dropped or retried; the code asks for the former but the transaction handling gives the latter.

**Open questions**

- Would any commit made during a failing download make the deletion persist? None was found in the API request path.

**Evidence** [gstr_utils.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L152-L161) `_download_queued_request`; [gstr_utils.py L181–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L181-L182) `_download_queued_request`; [background_jobs.py L381–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L381-L390) `_execute_job`; [background_jobs.py L339–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L339-L345) `_execute_job`; [background_jobs.py L396–403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L396-L403) `_execute_job`; [taxpayer_base.py L148–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L148-L152) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L298–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L298-L312) `TaxpayerAuthenticate.reset_auth_token`

---
