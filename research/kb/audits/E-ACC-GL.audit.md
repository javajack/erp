# E-ACC-GL independent audit

26 December 2026 · General ledger, payment ledger, party and deferred accounting

**14 high-severity findings among 70 sampled rules.** The most consequential gaps concern which records can be changed, which amounts reach the ledger and which tax inputs determine the result. The six function checks found 17 behaviours missing from the designated rules, including 13 in deferred recognition.

## Rule verdicts

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 40 | 40 |
| incomplete | 10 | 13 | 1 | 0 | 24 |
| inaccurate | 4 | 2 | 0 | 0 | 6 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 14 | 15 | 1 | 40 | 70 |

The sample contained no dispositions (0 agree, 0 disagree). Function checks are counted separately.

## How the errors affect implementation

- **Journal cleanup can reach the wrong records.** Rules 206 and 207 describe the reference pairs but leave out the system-generated restriction in the shared lookup. The deletion path also depends on an Accounts Settings switch.
- **The trigger can change the result.** Rules 270, 271 and 273 include orders in the invoice schedule path. Orders take the advance branch and return. Rule 046 omits the account types that bypass the GL balance update.
- **A helper’s return value can hide a posting failure.** Rule 308 reports zero on a rate lookup failure. The calling GL validator stops the posting when it gets that zero.
- **Tax selection depends on data prepared before the lookup.** Rules 128, 129 and 163 leave out details of GST flag clearing, location, registration, supplier defaults or address matching. A missing template can still leave changed GST fields.
- **Several ranges skip the step that changes the outcome.** Rule 322 jumps across the sales discounting suffix. Rule 163 jumps across address enrichment. Rule 270 leaves a gap at the database write.

## High-severity findings

### E-ACC-GL-046 · GL reference balance (incomplete)

gl_entry.py 346–377 supports the raw arithmetic. The cited caller at 100–125 skips exchange gain/loss journals and receivable or payable accounts, limits reference types and requires a number, an affirmative update flag and no depreciation reversal. Ignoring those gates can recompute payment-ledger balances from GL. Lines 378–405 further adjust journal references.

**Corrected rule**

On a regular GL update outside reposts and period closing, skip exchange gain/loss journals and receivable or payable accounts. Require a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees reference, update_outstanding set to Yes and no reverse depreciation flag. Sum account-currency debits less credits for that reference and account, also accepting the sales invoice debit account. Exclude Invoice Discounting, constrain party only with both fields, include cancelled rows, default to zero and negate for purchases. For a journal, require a nonzero unreferenced balance on that account and party scope, add it and invert the sum if that balance was negative. Reject a negative result outside cancellation.

### E-ACC-GL-093 · Find deferred sales (incomplete)

deferred_revenue.py 106–132 supports the selection and notification, but the on_submit trigger omits the Income gate at process_deferred_accounting.py 67–72. Expense takes the purchase path. Lines 62–73 of deferred_revenue.py build the company and account restrictions.

**Corrected rule**

Only an Income process submission selects sales invoices. Apply the supplied company and deferred revenue account filters when present. Select distinct parents with a submitted, enabled, positive-amount item whose service interval overlaps the inclusive bounds, defaulting to one month before today through yesterday. Book each selected invoice through the upper bound and notify system managers if the error flag is set.

### E-ACC-GL-128 · Indian tax suppression (incomplete)

ERPNext restricts the address hook to transaction types that exclude Payment Entry (party.py 38–51, 345–354). India Compliance hooks.py 378–379 and 404–406 route to transaction.py 812–813. The exclusions at 905–941 depend on the two reasons in constants/__init__.py 95–98 and the exceptions in gst_india/utils/__init__.py 580–591, 608–609 and 1537–1564. The manual branch clears two specific flags at transaction.py 2080–2087.

**Corrected rule**

Use the India address override for the listed sales and purchase types. The shared GST helper requires a company GSTIN or an Indian company not classified as Unregistered. Payment Entry exits before template selection. For other documents, clear the template and tax rows when any exclusion applies. A manual out-of-scope flag qualifies unless the reason is Opening Entry or Same GSTIN. In this case also zero the reverse-charge and export-with-GST flags wherever defined. Equal populated GSTINs qualify except on Asset Movement and nonreturn Material Transfer or Material Issue Stock Entries. Sales without export tax payment qualify for SEZ, or for Overseas with place of supply 96-Other Countries. Other transaction types qualify for Registered Composition or when both reverse charge and party GSTIN are absent.

### E-ACC-GL-129 · Indian template selection (incomplete)

The India hook at party.py 345–354, India Compliance hooks.py 378–379 and 404–406 and transaction.py 812–813 forces place-of-supply refresh. Cited transaction.py 844–904 also gates registration, fills missing-address GST details and defaults reverse charge. Lines 628–643 define interstate supply. Lines 943–972 and 1036–1070 apply different disabled checks to category and fallback matches. A template miss can still return changed party details. ERPNext accounts_controller.py 3933–3957 checks select permission before copying tax rows.

**Corrected rule**

Require a company GSTIN or an Indian company whose category is not Unregistered. With no mapped party address, merge available party GST category and GSTIN. Recompute place of supply for the regional hook and fetch the supplier’s reverse-charge flag for nonsales only if the key is absent. After exclusions use the sales template family for sales, subcontracting or custom-address types, purchase otherwise. Prefer company plus populated category without a disabled filter. Failing that require place and company GSTIN, then match an enabled India-default category by interstate and reverse-charge flags (SEZ counts as interstate, otherwise compare place and source state codes) and an enabled company template. Require select permission to load rows for either template. Return template and rows on success, retaining prepared GST details even on a miss.

### E-ACC-GL-163 · Tax rule arguments (incomplete)

party.py 872–901 and 911–923 describe the named inputs correctly, but lines 902–909 also merge any available address data. tax_rule.py 165–204 selects either the supplied pair or both defaults and rejects invalid names. Lines 234–255 use the added fields in matching and ranking.

**Corrected rule**

Build company and normalized party keys with populated category and groups, fetching a missing group for a named supplier. If either address is supplied, use that pair as given and reject truthy non-string names. Otherwise obtain default billing and shipping addresses. Add each available address’s city, county, state, postal code and country. Use Sales for Customer, Lead, Prospect and CRM Deal, replacing the latter three keys with a null customer. Use Purchase otherwise. Include a truthy shopping-cart input as an integer and request the template for the posting date.

### E-ACC-GL-186 · Balance sum (inaccurate)

accounts/utils.py 325–343 rounds each side as stated, but 281–284 forces company sides for a group in company currency even when account currency was requested. Lines 238–248 can return zero before the selector test, contrary to the unconditional no-value claim.

**Corrected rule**

After request fallbacks and fiscal-year handling, aggregate only with an account, account type or complete party pair. A missing fiscal year for a nonfuture date returns zero even earlier. Normally use account amounts unless disabled, but force company amounts for a group whose currency matches its company. On the filtered rows sum individually rounded debits less individually rounded credits at currency precision, converting a null result to zero. Falling through the selector gate returns no value.

### E-ACC-GL-206 · Cancel exchange journals (incomplete)

accounts/utils.py 872–894 describes the pair test, but 922–946 restricts both the child and parent to submitted status and the parent to system-generated Exchange Gain Or Loss. Manual journals would otherwise be cancelled. unreconcile_payment.py 96–102 also calls this on submission with a second pair.

**Corrected rule**

For sales or purchase invoices, payments or journals, cancel only system-generated Exchange Gain Or Loss journals whose parent and matching account row both have status 1. On cancellation process all such links. When a complete second reference is supplied, including during unreconciliation, require exactly two account rows containing both pairs. Ignore unsupported parents.

### E-ACC-GL-207 · Delete exchange journals (incomplete)

accounts/utils.py 897–919 and 922–946 restrict deletion to system-generated Exchange Gain Or Loss parents and matching children both at status 2. accounts_controller.py 604–620 blocks cancelled transactions under immutable accounting and calls this helper on trash only with delete_linked_ledger_entries enabled. The rule omits those deletion limits.

**Corrected rule**

On trash, reject deletion of cancelled transactions under an immutable ledger. Only when Accounts Settings enables delete_linked_ledger_entries, look up system-generated Exchange Gain Or Loss journals for sales or purchase invoices, payments or journals. Require both the matching child and journal to have status 2. Delete all matches unless both extra identifiers are given, then require exactly two rows containing both pairs.

### E-ACC-GL-216 · Cancel removed advance postings (inaccurate)

accounts/utils.py 1237–1255 restores each captured amount for a cancellation call, but payment_entry.py 429–435 checks the sum of remaining allocations. The rule calls these outstanding amounts. Only Customer Receive with a negative sum fails that check. Lines 1417–1425 also delete zero allocations from storage on existing payments. Lines 1672–1700 restrict actual reversal rows to separate advances for four reference types.

**Corrected rule**

Reload and recalculate each payment. Temporarily restore each removed allocation, request partial reversal for that child and clear it again. Only separately booked sales invoice, purchase invoice, journal or payment references generate these reversal rows. Remove unallocated references and delete persisted zero allocations. Reject a Customer receipt if the remaining allocated total is negative. Wrap processing errors in an unlink error directing manual cancellation.

### E-ACC-GL-253 · Stock and GL comparison (incomplete)

accounts/utils.py 2045–2079 permits an omitted company. stock/utils.py 75–96 adds the company predicate only for a truthy company. With no warehouse restriction this can sum stock across companies. The helper also supports group expansion and an item filter, neither supplied by this caller.

**Corrected rule**

Default to today. Fetch the company-side GL balance with the account read check bypassed and no company argument. Select matching nongroup warehouses only when the company has more than one leaf Stock account. Sum live stock differences through the date, defaulting to zero, restricting only by nonempty warehouses and a supplied company. Omitting both can include all companies. Round both balances at Journal Entry Account debit-in-account-currency precision and return the warehouse list too.

### E-ACC-GL-270 · Propagate payment residual (inaccurate)

accounts/utils.py 2346–2355 selects only the first result, saves the prior amount and rounds account-currency outstanding at document precision. Lines 2358–2365 write it before 2367–2372. The rule skips the balance write and includes orders even though 2327–2333 returns early for advances. The advance registrations are in ERPNext hooks.py 633–634. See accounts/utils.py 62 and 2324–2342 for the eligible types and filters.

**Corrected rule**

Require a voucher type and number. Advance targets update total advance paid and return. For Sales Invoice, Purchase Invoice or Fees require both party fields and filter by account when supplied. Stop on an empty query result. Retain the old balance, round the first row’s account-currency residual at the document’s outstanding precision and write it to the document and database even if unchanged. Optionally synchronize terms, call dunning review with the prior amount, persist status and notify.

### E-ACC-GL-271 · Schedule synchronization target (inaccurate)

accounts/utils.py 2375–2395 supports the conversion and signed difference but line 2395 sorts on due date and row index, reversing both for a negative difference. Omitting this changes which terms are settled or restored. Sales and purchase orders are incorrectly included in applies_to. They exit the stated caller at 2327–2330. ERPNext hooks.py 633–634 identifies the two advance types.

**Corrected rule**

For schedule synchronization load the document if needed and require a submitted nonreturn with terms. Use the numeric rate or one and divide outstanding by it when party and document currencies differ. Round term outstanding total minus this target at invoice outstanding precision. Process by ascending due date and index for a nonnegative difference, descending for a negative one. The outstanding updater handles advances separately.

### E-ACC-GL-308 · Provider and exchange cache (incomplete)

setup/utils.py 136–146 stops when exchange settings are disabled and gates pegging. Lines 146–210 confirm cache and provider checks. gl_entry.py 296–306 chooses transaction date before posting date and requests company default to reporting currency. At 307–316 a zero result blocks GL validation. The rule stops at the helper’s zero return.

**Corrected rule**

With a reporting currency use transaction date or posting date and convert company default currency to reporting currency. After stored lookups, disabled exchange settings return zero. Try enabled peg rates before the dated directed cache. On a falsy miss require a system user, fetch using configured peg bases, parameters, result path and currency_exchange_request_timeout or 10 seconds. Reject provider booleans and nonpositive or nonfinite rates. Cache for 21600 seconds, revalidate, apply enabled destination and inverse source ratios. Propagate permission errors. Other provider failures log, prompt and return zero. GL rejects a missing or zero rate and otherwise multiplies both company sides by the rate.

### E-ACC-GL-320 · Separate advance account directions (incomplete)

payment_entry.py 1702–1720 and 1742–1791 support the directions and residual transaction side. Lines 1732–1740 also compute and persist a missing reconciliation date. accounts/utils.py 849–869 makes it company-dependent, affecting the posting period. Lines 559–561 and 1242–1247 are apply and unlink calls. payment_entry.py 1237–1276 determines the base amount and exchange difference.

**Corrected rule**

For a separate advance use the reference’s reconcile_effect_on. If missing, calculate it and persist it on the child. Default to the payment date, use today for Reconciliation Date and the later of reference and payment dates for Oldest Of Invoice Or Advance. Credit sales invoices and debit purchase invoices. For a journal credit only for Customer receipts and debit otherwise. For a Payment Entry use the party account and credit only Receivable Pay references. Use the reference account for invoices and journals. Round the allocation converted at the receipt source or payment target rate to base paid precision. For targets outside the advance registry record the difference from the rounded reference-rate equivalent, defaulting a missing reference rate to one. Use the allocation in account currency. For transaction currency reuse it if currencies match, otherwise divide base by the transaction rate. Post the opposite party side against this payment with the same date, party, detail, cost center and advance identifiers. Clear the prior base and account sides but retain its transaction side. Reverse only the removed reference on unlink.

## Function coverage

| Function | Found | Covered | Missing |
|---|---:|---:|---:|
| `add_ac` | 14 | 13 | 1 |
| `book_deferred_income_or_expense` | 44 | 31 | 13 |
| `toggle_debit_credit_if_negative` | 9 | 8 | 1 |
| `get_stock_accounts` | 10 | 9 | 1 |
| `get_voucherwise_gl_entries` | 8 | 7 | 1 |
| `make_gl_entries.post` | 15 | 15 | 0 |
| Total | 100 | 83 | 17 |

Each check, default, calculation, routing choice or state change counts once. Repeated assignments with the same purpose on two lines of a posting are grouped. The JSONL lists covered behaviours in each function note and gaps in its missing-behaviours array. Coverage is relative to the supplied rule IDs. A separate rule elsewhere in the package may cover a gap.

### `add_ac`

`erpnext/accounts/utils.py`

- 454 Force the document type to Account before deriving tree fields, overriding any supplied type.

### `book_deferred_income_or_expense`

`erpnext/accounts/deferred_revenue.py`

- 434, 447–451 Resolve start, end and final marker per pass using the requested cutoff and an initially empty prior cursor. With no cutoff the date helper uses yesterday (135–137).
- 452–453 Stop this item before account lookup or calculation when either booking boundary is missing.
- 455 Resolve a single currency from the item’s expense account first, falling back to income even for a sales item. Use it for calculation and either posting route.
- 456–457 Use the sales invoice customer as the direct posting counterparty.
- 457 Use the invoice project for sales.
- 458 On sales credit item income and debit deferred revenue.
- 459–460 Use the supplier as the purchase counterparty.
- 460 Use the item project for purchases.
- 461 On purchases credit deferred expense and debit item expense.
- 466–480 Pass the final-period flag to either calculator. Both round the difference between net and prior bookings at the corresponding item precision for the last period, reusing base in company currency (238–250, 263–276).
- 467–476 The monthly call also prorates a nonfinal partial month after capping, multiplying both shares by the period date difference divided by the difference between the enclosing month boundaries, rounding that ratio to one decimal without adding a day (231–237). Rule 106 ends at the cap.
- 493–522 Supply the actual item and process identifier on both routes so entries keep their source detail and process link. Only direct GL receives the counterparty text.
- 528 With no posting date this comparison uses today (frappe/utils/data.py 119–127), although the booking window defaults to yesterday.

### `toggle_debit_credit_if_negative`

`erpnext/accounts/general_ledger.py`

- 438–441 Write both normalized fields back on every row even without a sign change or netting, materializing missing sides as zero, and return the same mutated batch.

### `get_stock_accounts`

`erpnext/accounts/utils.py`

- 2011, 2021–2025, 2031–2039 All three lookups bypass user list permissions via the unrestricted query API (frappe/database/database.py 846–847 and frappe/__init__.py 1407–1428).

### `get_voucherwise_gl_entries`

`erpnext/accounts/utils.py`

- 1969–1974 The unrestricted GL query bypasses user list permissions, independently of its unlimited row count (frappe/__init__.py 1407–1428).

## Scope and evidence

I compared 70 of 326 rules with 147 cited ranges in the local source trees. I read the surrounding control flow and the helpers that determine the stated result, including Frappe, HRMS and India Compliance where referenced. The audit used static source inspection only. No application code was imported or executed.

Each verdict considers the trigger, scope, conditions, steps, arithmetic, settings, errors, ledger effects and edge cases together. A separate stage outside the cited operation matters when it changes the rule’s applicability or result. A matching range can still support an incomplete rule. No verdict was inferred from a test name.

| Local source | Revision |
|---|---|
| ERPNext | `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35` |
| Frappe | `1e59ebb8121933131de8bea83d58e8e6c80ac43b` |
| HRMS | `e1cfb4c16c6370ef857a32c7898effe4c5387c2d` |
| India Compliance | `e5fa881547471e1e668e6c1298310ec408e62948` |
