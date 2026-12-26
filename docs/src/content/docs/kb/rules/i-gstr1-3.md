---
title: "I-GSTR1: rules 241 to 275"
description: "Rule catalogue for GSTR-1: data, sections, books mapping, filing and logs, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [GSTR-1: data, sections, books mapping, filing and logs](/kb/india-gst/i-gstr1/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr1-241"></a>

### I-GSTR1-241 · Confirm drafts before upload

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

After the pending-action check inspect issued ranges for any draft count greater than zero. If present require confirmation of draft exclusion. Otherwise upload immediately. Any nonempty server message collection on the response leads directly to the proceed action, otherwise start upload polling.

**Conditions**

- Cancellation of the confirmation or blocking pending-action check skips upload. A missing range list counts as no drafts.

**Refused when**

- A positive draft count pauses upload and warns the user that drafts will be omitted.

**Evidence** [gstr_1.js L2360–2389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2360-L2389) `<module>`

**Audit** round 1: faithful

---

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

**Audit** round 1: faithful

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

Request status with the captured filters and action. Normal delays in milliseconds are 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000. An immediate resume replaces the initial delay with zero. On IP recurse while the current retry index is less than the array length. A missing status code returns before controls are reenabled.

**Conditions**

- Retries start at zero. The final listed index still recurses to an out-of-range delay.

**Edge cases**

- At that extra index the timer receives an undefined delay and even IP then falls through to ordinary handling.

**Evidence** [gstr_1.js L2333–2344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2333-L2344) `<module>`; [gstr_1.js L2461–2503](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2461-L2503) `<module>`

**Audit** round 1: incomplete

---

<a id="i-gstr1-246"></a>

### I-GSTR1-246 · Complete polled actions

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Upload P immediately proceeds to filing preparation. Upload PE shows and activates the errors tab. Otherwise continue by reenabling controls, raising ER with the portal report message, reloading data after reset or handling proceed and relabelling its notification as upload. Show a success, partial, failure or pending alert only on the matching return route, GSTIN, month and year.

**Conditions**

- A successful upload exits before reenabling. The route check applies only to the final alert.

**Refused when**

- ER interrupts completion and shows the returned error explanation.

**Evidence** [gstr_1.js L2475–2509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2475-L2509) `<module>`; [gstr_1.js L2554–2576](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2554-L2576) `<module>`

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

The return helper saves first and submits on request. Journal submission maps ordinary nonzero rows to GL accounts with company and account sides rounded at their field precisions. Transaction currency defaults to company currency at rate one, or the first foreign currency and rate on a multi-currency entry. Use the rounded account amount when currencies match and otherwise divide the rounded company amount by the transaction rate. After checks and processing, post a nonempty batch with multiple rows through payment-ledger handling and general ledger saving.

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

**Formula**

Transaction amount = rounded account amount for matching currency, otherwise rounded base amount divided by transaction exchange rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Each validated debit line account. | Each validated credit line account. | Journal amounts at field precision in company and account currencies, with transaction conversion as specified. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L1254–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1273) `JournalEntry.make_gl_entries`; [general_ledger.py L30–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L68) `make_gl_entries`

---

<a id="i-gstr1-250"></a>

### I-GSTR1-250 · Reverse the linked journal independently

`posting` · trigger `on_cancel` · applies to Journal Entry, GSTR-1 · India-specific · confidence high

Cancelling the Journal Entry sends its nonempty GL mapping to reversal. Invoke payment-ledger cancellation and the accounting period, freeze and period closing checks. For full cancellation in a mutable ledger mark originals cancelled, by voucher if row names are unavailable. Reverse each nonzero company or account movement by swapping debit and credit in company, account and transaction currencies. Mutable reversals are marked cancelled and keep the source date by default. Immutable reversals remain active and default to cancellation day without marking originals cancelled.

**Conditions**

- This applies to cancellation of a submitted Journal Entry, not to changing return status. The normal call supplies neither partial cancellation nor a replacement date.

**Steps**

1. Start cancellation handling and enforce the accounting restrictions.
2. Mark originals cancelled when required by the ledger mode.
3. Exchange each currency's debit and credit and apply the appropriate reversal date and markers.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes dates and cancellation markers.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The former credit account. | The former debit account. | Original amount on each currency basis. | The cancellation itself makes the opposite posting. |

**Evidence** [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Audit** round 1: incomplete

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

### I-GSTR1-254 · Recheck token validity at renewal

`state` · trigger `called-by:auto_refresh_authtoken` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Immediately before renewal skip a missing token, missing expiry or expiry at or before the current time. On failed authorisation clear token and session IP only on the Returns credential matching registration, username and the old token. Clear GST Settings cache and commit the reset outside tests.

**Conditions**

- A newly replaced token does not match the reset filter. An expiry equal to now can pass scheduler selection but fail the renewal check.

**Evidence** [gstr_utils.py L63–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L63-L97) `auto_refresh_authtoken`; [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [taxpayer_base.py L282–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L282-L292) `TaxpayerAuthenticate.get_auth_token`; [taxpayer_base.py L294–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L294-L312) `TaxpayerAuthenticate.reset_auth_token`

**Audit** round 1: incomplete

---

<a id="i-gstr1-255"></a>

### I-GSTR1-255 · Persist login response fields

`state` · trigger `api:india_compliance.gst_india.utils.gstr_utils.authenticate_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

When processing a token response update the available token, session expiry and decoded session key on the API object. Store supplied values on the matching registration, username and Returns credential, encoding the session key for storage. Clear cached GST Settings after the write.

**Conditions**

- Only truthy supplied response fields participate. An empty update causes no database write.

**Formula**

Session expiry = current time plus the smaller of integer portal expiry and 360 minutes.

**Evidence** [gstr_utils.py L45–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L45-L52) `authenticate_otp`; [taxpayer_base.py L219–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L219-L252) `TaxpayerAuthenticate.decrypt_response`; [taxpayer_base.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L30-L30) `<module>`; [taxpayer_base.py L408–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L417) `TaxpayerBaseAPI.process_response`

**Audit** round 1: incomplete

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

**Evidence** [gstr_utils.py L38–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L60) `request_otp`; [taxpayer_base.py L338–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L338-L353) `TaxpayerBaseAPI.setup`; [taxpayer_base.py L355–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L355-L391) `TaxpayerBaseAPI._request`; [taxpayer_base.py L408–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L432) `TaxpayerBaseAPI.decrypt_response`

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

**Audit** round 1: faithful

---

<a id="i-gstr1-266"></a>

### I-GSTR1-266 · Nil supply field correspondence

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The nil supply conversion table applies the following field correspondences in order. It maps `sply_ty` to `document_type`, `expt_amt` to `exempted_amount`, `nil_amt` to `nil_rated_amount`, `ngsup_amt` to `non_gst_amount`. The reverse projection swaps the direction and preserves table order.

**Conditions**

- A projection retains only supplied keys in this table, including explicitly supplied blanks. Section-specific header handling and derived fields are separate.

**Evidence** [nil_rated.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L11-L16) `<module>`; [gstr1.py L47–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L106) `<module>`; [gstr1.py L109–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L180) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`

**Tests cited** `TestNilRated.test_convert_to_internal_data_format`, `TestNilRated.test_convert_to_gov_data_format`, `TestKeyTables.test_every_category_table_is_reversible`

**Audit** round 1: faithful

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

The summary reader maps `sec_nm` and then `typ` to `description`, so the latter wins when both exist. It maps `ttl_rec` to `no_of_records`, `ttl_val` to `total_document_value` and `ttl_tax` to `total_taxable_value`. The fields `ttl_igst`, `ttl_cgst`, `ttl_sgst` and `ttl_cess` populate `total_igst_amount`, `total_cgst_amount`, `total_sgst_amount` and `total_cess_amount` respectively. It maps `act_val` and `act_tax` to `actual_document_value` and `actual_taxable_value`. The four fields `act_igst`, `act_sgst`, `act_cgst` and `act_cess` become `actual_igst`, `actual_sgst`, `actual_cgst` and `actual_cess` respectively.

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

### I-GSTR1-270 · Resolve the portal summary’s classification codes

`integration` · trigger `called-by:to_canonical` · applies to GSTR-1 · India-specific · confidence high

For registered sales the codes `B2B_4A`, `B2B_4B` and `B2B_6C` denote regular, reverse-charge and deemed exports respectively. The codes `B2B_SEZWP` and `B2B_SEZWOP` distinguish payment from nonpayment in a special economic zone. The corresponding amended codes use `B2BA` in place of `B2B`. For amendments of the other main sections translate `ATA`, `B2CLA`, `B2CSA`, `TXPDA`, `EXPA`, `CDNRA`, `CDNURA` and `SUPECOMA` to the amended advances, large consumer, other consumer, adjusted advance, export, registered note, unregistered note and operator categories respectively. Within an operator breakdown, `SUPECOM_14A` means collection and `SUPECOM_14B` means payment, with `SUPECOMA_14A` and `SUPECOMA_14B` also accepted for the amended parent. Paid and unpaid exports use `EXPWP` and `EXPWOP` for either parent.

**Conditions**

- The parent determines whether to mark the breakdown as amended. Apply the presence requirements in [I-GSTR1-089](/kb/rules/i-gstr1-1/#i-gstr1-089).

**Evidence** [summary.py L132–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L132-L146) `read_row`; [summary.py L49–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L49-L119) `<module>`; [summary.py L149–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L149-L171) `to_canonical`; [gstr1.py L6–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L6-L44) `<module>`

**Tests cited** `TestSummary.test_an_amended_ecommerce_section_names_its_subsections`, `TestSummary.test_a_summary_without_subsections_falls_back_to_our_own`

**Audit** round 1: incomplete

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

---

<a id="i-gstr1-274"></a>

### I-GSTR1-274 · Display supporting schedules in the return

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Legacy and split HSN detail display code, description, unit, quantity, rate, taxable amount and the four tax components. Operator detail substitutes type, operator registration and name for the commodity columns and omits rate. Serial schedules show nature, first and last numbers and total, draft and cancelled counts. Both advance schedules show supply location, rate, taxable amount and four taxes. In books they also start with date, linked number and customer name.

**Conditions**

- These layouts apply to the matching detail section. Separate status fields depend on the tab.

**Evidence** [gstr_1.js L1067–1169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1067-L1169) `<module>`; [gstr_1.js L1171–1231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1171-L1231) `<module>`; [gstr_1.js L1235–1284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1235-L1284) `<module>`; [gstr_1.js L1336–1368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1368) `<module>`; [gstr_1.js L1554–1583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1583) `<module>`; [gstr_1.js L1505–1551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1505-L1551) `<module>`

**Audit** round 1: incomplete

---

<a id="i-gstr1-275"></a>

### I-GSTR1-275 · Preserve nil invoice identity in the books view

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For each nil books row show the transaction type, date, linked invoice number, buyer registration and name, document type, three separate treatment amounts and document value. The filing layout instead shows the treatment amounts and total taxable value against the description without the individual invoice identifiers.

**Conditions**

- The chosen tab determines the layout for the nil section.

**Evidence** [gstr_1.js L1440–1503](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1440-L1503) `<module>`; [gstr_1.js L1336–1368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1368) `<module>`; [gstr_1.js L1827–1862](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1827-L1862) `<module>`

---
