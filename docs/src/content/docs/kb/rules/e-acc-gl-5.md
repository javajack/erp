---
title: "E-ACC-GL: rules 486 to 491"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-486"></a>

### E-ACC-GL-486 · Cumulative expense advance exchange differences

`calculation` · trigger `on_submit via ExpenseClaim.create_exchange_gain_loss_je` · applies to Expense Claim, Journal Entry · confidence high

On Expense Claim submission HRMS can supply an employee exchange journal after updating claimed advances. For each eligible advance, add its rounded difference to a running balance. Whenever that balance is nonzero, write it to the advance row and add the entire running balance to the claim total. Only a nonzero total causes the claim to store that total and the company exchange account and request a journal. Credit the employee payable for a positive total or debit it for a negative total, with the opposite offset, then announce the linked journal.

**Conditions**

- Submission rejects draft approval. Without advances there is no calculation. Each participating row requires a truthy exchange rate, base allocation and claim base advance total.
- Only a nonzero running balance updates a row. Only a nonzero final total creates a journal.

**Settings**

- Company `exchange_gain_loss_account` supplies the offset.

**Refused when**

- A claim still in draft approval cannot be submitted and needs an approval or rejection decision.

**Edge cases**

- The journal uses today, the claim and detail 1 on both sides, the claim cost center, empty dimensions and no explicit project. A zero running balance does not clear an earlier stored row value.

**Formula**

Row difference = round(base allocation − allocation × advance rate, claim `total_exchange_gain_loss` precision). Claim total = sum of successive running balances over eligible rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party if the first side is debit or otherwise offset | offset if reverse side is credit or otherwise party | absolute exchange difference in company currency with account sides initialized to zero | Linked generated journals are eligible for cancellation under E-ACC-GL-206. |

**Evidence** [utils.py L2724–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2751) `create_gain_loss_journal`; [expense_claim.py L195–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L195-L203) `ExpenseClaim.on_submit`; [expense_claim.py L421–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L421-L474) `ExpenseClaim.create_exchange_gain_loss_je`

**Tests cited** `TestExpenseClaim.test_advance_claim_multicurrency_gain_loss`, `TestExpenseClaim.test_no_exchange_gain_loss_when_advance_exchange_rate_missing`

---

<a id="e-acc-gl-487"></a>

### E-ACC-GL-487 · Resolve applicable user permission values

`permission` · trigger `called-by:build_qb_match_conditions via build_match_conditions` · applies to all transactions · confidence high

The structured permission lookup uses the supplied user or session user. Return no restrictions for an ignored document type, missing user, Administrator, Guest or empty permission set. Otherwise consider the document’s own name first and then metadata links, excluding ignored fields. For each option keep values unrestricted by applicability or applicable to this document type. For the name field with a reference type, use that reference for restricted entries. Only populated value lists enter the single returned mapping, and no populated options means an empty list.

**Conditions**

- Use structured mode. A flag matching the queried type disables user permission processing. Descendant expansion requires an existing nested-set type and visible descendants.

**Steps**

1. Use cached permissions when present. Otherwise collect User Permission records for the user by allowed type and include each direct value even when its type no longer exists.
2. Unless `hide_descendants` is set, expand an existing tree type with names strictly inside the selected left and right bounds, in descending left order without permission filtering. Retain applicability and clear default status for descendants. A failed descendant fetch supplies no extra values.
3. Cache the completed collection. The engine excludes the placeholder selection option from metadata links and replaces an earlier populated list when the same option produces another nonempty list.

**Edge cases**

- The permission loader catches database SQL errors and returns what it has accumulated. A tree node with no interior positions adds nothing.

**Evidence** [utils.py L2914–2921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2921) `build_qb_match_conditions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L294–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L294-L318) `Engine.get_query`; [query.py L1650–1657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1650-L1657) `Engine.get_doctype_link_fields`; [query.py L1851–1888](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1851-L1888) `Engine.build_match_conditions`; [meta.py L183–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L183-L184) `Meta.get_link_fields`; [permissions.py L349–352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L349-L352) `get_user_permissions`; [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`; [database.py L1484–1492](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1484-L1492) `Database.get_descendants`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

---

<a id="e-acc-gl-488"></a>

### E-ACC-GL-488 · Subscription checks during refresh saves

`validation` · trigger `validate during refresh_subscription_status` · applies to Subscription · confidence high

Saving an existing subscription after a payment refresh still runs subscription validation. Check trial dates, then require at most one distinct billing interval and count across the named plans. Check the end date and calendar-month conditions before filling a missing cost center from the company. A party also requires every retrieved plan currency to equal its default billing currency, falling back to the company default. Validation itself only invokes another status calculation for new documents.

**Conditions**

- A subscription was loaded and is being saved. Trial checks depend on a start. The first-cycle end test needs plans and billing data. Calendar checks require `follow_calendar_months`. Currency validation requires a party.

**Refused when**

- If both trial dates exist and the end precedes the start, require chronological trial dates.
- If a trial starts without an end, request both dates.
- If trial start is after subscription start, require an earlier or equal trial start.
- If the plan lookup returns several distinct interval and count pairs, require one common cycle.
- If a specified end is on or before the first cycle end, require an end strictly after that calculated date.
- Calendar alignment without an end date requires one.
- Calendar alignment with a nonmonthly interval requires a monthly plan.
- If any retrieved plan uses another currency, identify the affected plans and required billing currency.

**Edge cases**

- An end-only trial passes the trial checks. An empty billing result skips the cycle-end test, but calendar alignment with an end date still indexes the first billing row.

**Formula**

First cycle ends at the subscription start plus the interval count in days, weeks, months or years, less one day. A week contributes 7 days.

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [subscription.py L330–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L330-L341) `Subscription.validate`; [subscription.py L373–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L373-L385) `Subscription.validate_trial_period`; [subscription.py L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L201-L207) `Subscription.validate_plans_billing_cycle`; [subscription.py L209–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L209-L224) `Subscription.get_billing_cycle_and_interval`; [subscription.py L226–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L226-L251) `Subscription.get_billing_cycle_data`; [subscription.py L387–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L387-L400) `Subscription.validate_end_date`; [subscription.py L402–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L402-L412) `Subscription.validate_to_follow_calendar_months`; [subscription.py L343–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L343-L371) `Subscription.validate_party_billing_currency`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

**Tests cited** `TestSubscription.test_create_subscription_trial_with_wrong_dates`, `TestSubscription.test_validate_end_date_with_no_plans_does_not_crash`

---

<a id="e-acc-gl-489"></a>

### E-ACC-GL-489 · Replace payment rows in a background repost

`automation` · trigger `on_submit, client retry, api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.execute_repost_payment_ledger (POST), api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.start_payment_ledger_repost` · applies to Repost Payment Ledger, Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

Submitting Repost Payment Ledger queues an asynchronous job and announces background processing. The form also offers a retry for a submitted Queued or Failed request. The worker ignores a missing name, checks submit permission and processes only those same submitted states. For each child load the voucher, build the GL map for payments and journals or fetch GL entries for invoices. A complete voucher pair with a nonempty map replaces both payment ledgers by source pair through [E-ACC-GL-264](/kb/rules/e-acc-gl-3/#e-acc-gl-264). Success clears the error log and marks the request Completed.

**Conditions**

- The enqueue endpoint and named worker both require submit permission. The form and worker require submitted Queued or Failed requests. The enqueue endpoint has no independent status test.
- An empty map or missing pair skips replacement inside the voucher helper. No company or delinking filter limits the deletions.

**Refused when**

- Without submit permission, enqueue or worker access is denied before processing.
- An exception during the voucher loop or completion writes rolls back the batch. The worker records the contextual traceback when available and marks the request Failed.

**Edge cases**

- The job name uses `payment_ledger_repost_` followed by the request name. The client tells the user that background reposting has begun immediately after sending the request. A successful empty loop also marks the request Completed.

**Evidence** [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [repost_payment_ledger.py L23–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L23-L53) `start_payment_ledger_repost`; [repost_payment_ledger.py L117–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L117-L119) `RepostPaymentLedger.on_submit`; [repost_payment_ledger.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L122-L135) `execute_repost_payment_ledger`; [repost_payment_ledger.js L33–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.js#L33-L54) `<module>`

---

<a id="e-acc-gl-490"></a>

### E-ACC-GL-490 · Invoice selection for payment reconciliation

`report` · trigger `client, api:PaymentReconciliation.get_unreconciled_entries, called-by:PaymentReconciliation.reconcile, fetch_and_allocate, process_payment_reconciliation.reconcile` · applies to Payment Reconciliation, Process Payment Reconciliation · confidence high

The unreconciled-entry request validates payment and invoice limits, fetches payments including qualifying returns and then queries invoices under [E-ACC-GL-227](/kb/rules/e-acc-gl-2/#e-acc-gl-227) and [E-ACC-GL-274](/kb/rules/e-acc-gl-3/#e-acc-gl-274). Use the chosen receivable or payable account plus any default advance account, company, invoice dates, amount bounds, dimensions and invoice number search. A nonempty explicit voucher list disables the invoice limit both in the query and after it. Remove Customer or Supplier return numbers from positive results before taking any remaining limit. Sort the survivors by ascending posting date, using today for missing dates, then replace invoice rows.

**Conditions**

- Each truthy limit must convert to a nonnegative integer. Falsy limits are skipped. The payment lookup needs company, party type, party and receivable or payable account.
- The form offers retrieval when an account exists, also retrieves after applying a party route if an account exists, and triggers retrieval when invoice or payment search text changes. Scheduled allocation can call the two lookups separately with explicit invoice pairs.

**Steps**

1. The browser clears allocations before requesting results. The combined server request checks payment limit before invoice limit and stores converted values.
2. Use inclusive invoice posting dates, optional cost center, nonzero invoice amount bounds and the invoice name pattern. Remove returns by number alone using the original return selection, even if no negative payment survived for that return.
3. Copy source type, number, posting date and currency to each invoice row, converting the invoice and outstanding amounts numerically. The form refreshes when both lists have rows.

**Refused when**

- A limit that converts below zero is rejected with a request for a nonnegative integer for that field.
- If integer conversion fails, the same field-specific nonnegative integer requirement is reported.
- Missing company, party type, party or account stops retrieval and prompts for the first missing selection.
- If neither list has rows, the client reports no unreconciled results for the party and account.
- If only the invoice list is empty, the client reports no outstanding invoices for the party.
- If only the payment list is empty, the client reports no unreconciled payments for the party.

**Evidence** [utils.py L1412–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1412-L1423) `get_outstanding_invoices`; [utils.py L2660–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2660-L2682) `QueryPaymentLedger.query_for_outstanding`; [payment_reconciliation.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L135-L139) `PaymentReconciliation.get_unreconciled_entries`; [payment_reconciliation.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L141-L150) `PaymentReconciliation.validate_limits`; [payment_reconciliation.py L152–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L159) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L656-L659) `PaymentReconciliation.check_mandatory_to_fetch`; [payment_reconciliation.py L384–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L424) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L426–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L426-L437) `PaymentReconciliation.add_invoice_entries`; [payment_reconciliation.py L619–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L619-L623) `PaymentReconciliation.reconcile`; [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`; [process_payment_reconciliation.py L342–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L342-L354) `fetch_and_allocate`; [process_payment_reconciliation.py L409–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L409-L429) `reconcile`; [payment_reconciliation.js L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L97-L102) `<module>`; [payment_reconciliation.js L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L155-L162) `<module>`; [payment_reconciliation.js L227–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L227-L233) `<module>`; [payment_reconciliation.js L242–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L242-L260) `<module>`

**Tests cited** `TestPaymentReconciliation.test_payment_reconciliation_limits_validation`, `TestPaymentReconciliation.test_filter_invoice_limit`

---

<a id="e-acc-gl-491"></a>

### E-ACC-GL-491 · Payment Entry filters reaching the invoice query

`integration` · trigger `client:Payment Entry get_outstanding_documents, api:erpnext.accounts.doctype.payment_entry.payment_entry.get_outstanding_reference_documents, India Compliance override` · applies to Payment Entry, Payment Ledger Entry · confidence high

The Payment Entry reference lookup queries positive ledger balances when invoice retrieval is requested or neither invoice nor order retrieval was selected. It returns immediately for Member and returns an empty list for a supplier on hold for all transactions or payments until the release date, including an indefinite hold. Send one party account, optional company, amount bounds and voucher constraints to [E-ACC-GL-227](/kb/rules/e-acc-gl-2/#e-acc-gl-227). A complete voucher pair replaces any supplied list. Filter returned candidates by readable voucher types and permission-visible names, retaining input order.

**Conditions**

- The public method parses string arguments as JSON and requires Payment Entry creation and access to any supplied company. With both party fields present require party read access. A matching ignored link checks the type alone.
- Only a hold with no release date or a release date strictly after today blocks retrieval. Order-only requests skip the invoice query.

**Steps**

1. The form clears references, stops without a party and displays a prompt for the first missing company, party type, party or payment type. That prompt alone does not abort the outer routine. Start with the source account for receipts or destination otherwise, then overlay user filters.
2. With separate advance booking resolve the ordinary and advance accounts under [E-ACC-GL-139](/kb/rules/e-acc-gl-2/#e-acc-gl-139). Replace an account matching the advance slot with the ordinary account. Apply company to both ledger sides, and supplied cost center, active dimensions and inclusive posting and due bounds to the source side.
3. The invoice caller passes no row limit. It requests payment-term splitting before the final voucher access filter. The India Compliance override calls the same public lookup first.

**Refused when**

- Without creation permission on Payment Entry the public lookup denies access.
- Lack of access to the supplied company prevents the lookup.
- Insufficient read permission for the party or required party type stops retrieval.

**Edge cases**

- An ignored direct link must target the party type. For an ignored dynamic link, its resolved choices must contain the party type or DocType. An unreadable result type is silently skipped.

**Evidence** [utils.py L1412–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1412-L1423) `get_outstanding_invoices`; [utils.py L2594–2620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2594-L2620) `QueryPaymentLedger.query_for_outstanding`; [payment_entry.py L2510–2520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2510-L2520) `get_outstanding_reference_documents`; [payment_entry.py L2523–2539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2523-L2539) `filter_readable_vouchers`; [payment_entry.py L2542–2637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2542-L2637) `_get_outstanding_reference_documents`; [queries.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L77-L93) `has_ignored_field`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`; [accounting_dimension.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L354) `get_dimensions`; [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [payment_entry.js L1013–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1013-L1055) `<module>`; [payment_entry.js L1237–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1237-L1244) `<module>`; [hooks.py L669–670](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L669-L670) `<module>`; [payment_entry.py L26–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L26-L45) `get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_outstanding_invoices_listed_after_supplier_release_date`, `TestPaymentEntry.test_outstanding_documents_filtered_by_voucher`, `TestPaymentEntry.test_outstanding_invoices_api`

---
