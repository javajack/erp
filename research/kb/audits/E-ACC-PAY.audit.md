# E-ACC-PAY | Independent audit

26 December 2026 · Round 1 · ERPNext `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`

## Results

Of 70 sampled rules, **40 were faithful** and **30 need correction**. The 11 high-severity findings concern amounts, posting, reversal or validation. The sample includes a separate monetary sample, so these counts should not be extrapolated to all 493 rules.

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 40 | 40 |
| incomplete | 11 | 14 | 1 | 0 | 26 |
| inaccurate | 0 | 1 | 3 | 0 | 4 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 11 | 15 | 4 | 40 | 70 |

**Dispositions** · 1 agree, 0 disagree. The gateway adapter only guards an optional import and forwards the call.

**Function coverage** · Each count groups related fields written together. The JSONL lists every behaviour with line numbers and marks gaps against only the supplied rule IDs. Some of these details may be covered elsewhere in the package.

| Function | Assigned rule numbers | Found | Missing |
|---|---|---:|---:|
| `set_pending_discount_loss` | 390 | 10 | 0 |
| `get_bank_account_query` | 224 | 10 | 2 |
| `make_payment_request` | 193, 194, 195, 196, 197, 198, 199, 200, 201, 202 | 63 | 11 |
| `create_unreconcile_doc_for_selection` | 113, 114 | 11 | 1 |
| `make_journal_entry` | 061, 062 | 12 | 2 |
| `PaymentEntry.set_exchange_gain_loss` | 303, 304 | 9 | 0 |
| **Total** | | **115** | **16** |

## Recurring errors

- **A later write changes the result.** Applying schedules replaces the request total (200). Immutable cancellation resets the ledger link flag and date (471, 472). Dimension copying can overwrite a default cost center (147).
- **Conditions disappear at helper boundaries.** Withholding depends on applicability and override checks (405). Reallocation depends on a paid amount change (343). Permission filtering depends on strict mode (143).
- **Precision changes the result before the final calculation.** The allocation edit rounds the input and each exchange product (129). Term discounts round a converted allocation before capping the benefit (290).
- **Similar identifiers are easy to confuse.** A subscription mismatch shows a child row name (172), and the form toggles the gateway account field (230).

## High-severity findings

### E-ACC-PAY-129 · Edited difference

**Incomplete · High**  
Cited ranges include `payment_reconciliation.py` 480–489.

480–489 select the first pair correctly, but the formula merely names the helper. Lines 439–473 gate the difference by currency and rates, round twice and reverse subtraction for Payable against Payment Entry or Journal Entry. Lines 668–755 resolve rates by type.

**Corrected rule**

Build a name-keyed rate map from both lists using invoice conversion rates, matching journal party account rates and Payment Entry source rates for Receive or target rates otherwise. Replace the first target rate and only replace the first payment rate for sales or purchase invoices. Return zero unless the party account is foreign and the target rate is truthy and differs from the payment rate, defaulting an absent payment rate key to one. Round the edited amount at allocation precision, multiply by each rate and round each product at difference precision. Subtract target from payment except for Payable targeting Payment Entry or Journal Entry, where subtraction reverses.

### E-ACC-PAY-200 · Request metadata

**Incomplete · High**  
Cited ranges include `payment_request.py` 846–867, `payment_request.py` 878–906.

846–867 explicitly assign request direction, party identity, bank, party account currency and the computed grand total. Applying references at 883–884 invokes 997–1003 and replaces the total, potentially undoing the deductions at 787–811. The rule omits this monetary effect.

**Corrected rule**

On a new request set gateway and channel details, direction, source identity, company and currency, party type, ID, name, bank, account currency, computed total and payment mode. Use recipient or owner, a subject based on the supplied name, gateway message or fallback and phone or null. For selections append schedules absent from the prior rows and replace the total with the sum of all reference amounts. Set the subscription flag, copy plan quantities, cost center, project and enabled accounting dimensions.

### E-ACC-PAY-290 · Consume actual deductions

**Incomplete · High**  
Cited ranges include `payment_entry.py` 1102–1123, `payment_entry.py` 928–930.

928–930 and 1102–1123 match the consumption loop, but the transaction cap calls 1136–1144, which rounds a cross-currency division before the minimum. Eligibility at 1065–1099 also excludes exchange and Dunning deductions and reverses Pay signs.

**Corrected rule**

Outside cancellation use nonnegative deduction balances after reversing Pay signs, excluding exchange and Dunning rows. For a matching term with a discount, no prior discounted amount and reference date (or posting date) through the discount deadline, use a fixed benefit or a percentage of grand total and cap by allocation, dividing by the reference rate and rounding at total allocated precision if currencies differ. From the company default discount account, company round-off account or source tax heads consume up to the remaining positive benefit times conversion rate. Reduce each base budget, add consumption divided by rate, round at term discounted precision, reduce the shared term benefit, persist and mark calculated.

### E-ACC-PAY-316 · Party posting identity

**Incomplete · High**  
Cited ranges include `payment_entry.py` 1592–1636, `general_ledger.py` 728–846, `general_ledger.py` 401–441, `payment_entry.py` 1546–1590, `payment_entry.py` 1546–1548.

Payment Entry 1550–1590 sets the opposite account, falls back to the sales invoice center and pre-switches only two negative invoice combinations. The ledger description leaves these cases unspecified. general_ledger.py 401–441 and 742–846 also condition final sides, dates, cancellation flags and whether to post.

**Corrected rule**

Return immediately without a party account. Receive starts on credit against paid-to, others on debit against paid-from. Use the payment center or a sales invoice center if absent. For negative sales or purchase invoices pre-switch only Receivable Pay or Payable Receive. Use signed allocation, rounded base and either allocation in matching transaction currency or base divided by transaction rate. Store the target rate. Carry advance links, replacing them with the reference for advance types. Target self for advances or separate booking, otherwise the reference. Normalize negative sides and optionally net. On reversal create reversing payment ledger entries, check period, freeze and closing restrictions, and swap all three pairs. Post only rows with base or account activity. Mutable cancellation marks originals and reversals cancelled, limiting partial cancellation by reference detail. Immutable reversals stay active on the supplied date or today.

### E-ACC-PAY-343 · Negative reallocation and leftovers

**Incomplete · High**  
Cited ranges include `payment_entry.py` 2260–2292.

2260–2292 run only on reallocation after a paid amount change (2124–2130, 2210–2236). Applying this on initial allocation would prioritize existing links incorrectly. The unlinked pass reads term-specific remainders without decrementing them.

**Corrected rule**

Return if there are no references. If allocation is disabled, set every allocation to zero and return. With allocation enabled, use this priority pass only when paid amount changed. For complete linked negative rows with a nonzero negative pool negate the least of pool, original term magnitude and request balance. Round pool and request reductions at paid precision, add magnitude to the term remainder unrounded, then allocate complete unlinked rows from those per-term remainders, reducing only the signed pools. Initial allocation uses row balances before assigning open requests.

### E-ACC-PAY-405 · Withholding basis

**Incomplete · High**  
Cited ranges include `payment_entry.py` 204, `tax_withholding_entry.py` 354, `tax_withholding_entry.py` 1231–1283.

Payment Entry 204 dispatches validation. Tax Withholding Entry 1168–1196 and 1225–1229 clear prior tax values and skip calculation without apply_tds, on opening entries or without a category. Unconditional threshold handling at 1277–1283 applies only inside this calculation. Lines 378–402 and 417–432 also distinguish overrides, zero basis and subsequent adjustments.

**Corrected rule**

On validation clear old withholding tax values. Clear entries and skip unless apply_tds is enabled, opening is not Yes and a category exists. For that category add unallocated and advance allocations, multiply by source for Receive or target otherwise, default one, and round at withholding amount precision. Use unit tax-row rate, a crossed threshold and zero unused threshold. Skip automatic entry generation when entries are overridden. During automatic generation skip a zero basis, otherwise supply one current over-withheld item with blank taxable identity and date for further adjustments. Reapply payment taxes when recalculating.

### E-ACC-PAY-455 · Concurrent changes

**Incomplete · High**  
Cited ranges include `payment_reconciliation.py` 593–594, `utils.py` 531–533, `utils.py` 585–654.

utils.py 591–654 support the concurrency checks, but the cited loop at 531–533 also calls 657–662. It rejects negative allocations and allocations exceeding unadjusted after rounding. The header comparison is the no-child branch only.

**Corrected rule**

Default false unreconciled to unadjusted. Check submitted journal identity, line, account, party type and party, accepting a null, blank or sales or purchase order reference. For a submitted same-party payment check a specified child by identity, blank, order or Employee Advance type and exact original allocation. Only without a child compare rounded header unallocated and original balance. On failure require refetch. Then reject a negative allocation or one exceeding unadjusted after rounding both at supplied precision or System Settings currency precision.

### E-ACC-PAY-461 · Clear journal references

**Incomplete · High**  
Cited ranges include `unreconcile_payment.py` 96–114, `utils.py` 1060–1099.

The journal update and absence of an update status filter match utils.py 1067–1099. But 1060–1064 also unlink Payment Entries, update ledgers and remove advance references. Unreconcile Payment 96–114 handles exchange journals, outstanding, schedules and the unlinked flag. The Payment Entry path at utils.py 1134–1269 can restore a request-backed advance instead of reopening the request.

**Corrected rule**

On submission first check for a legacy return exchange cancellation. For each allocation unlink the selected voucher from the target. If matching journal children below cancelled status exist, clear both link pairs for matching references and optional parent without a status filter, stamp user and time and announce the journals. For payment rows with a request, advance identity and nonzero allocation, restore the amount on the matching advance row or create one. Reverse request balances only for rows outside that transfer. Zero removed allocations, recompute payment totals, reverse affected advance postings and stop on unlink failure. Update ledgers and advance links, cancel related exchange journals, refresh party outstanding including schedules and mark the allocation unlinked.

### E-ACC-PAY-471 · Payment ledger signs

**Incomplete · High**  
Cited ranges include `payment_entry.py` 1532–1544, `general_ledger.py` 51–61, `utils.py` 2163–2236.

utils.py 2163–2235 build the map as described, but 2305–2316 override its cancellation flag and posting date for immutable ledgers before submission. The ledger effect omits this distinction. Mutable matching at 2445–2468 adds detail identity only for partial cancellation.

**Corrected rule**

For batch-company Receivable accounts use debit less credit and for Payable use credit less debit in both currencies. Default target type and number independently to the source. Copy company, party, account and currency, dates, voucher detail, project, center, book, remarks and dimensions. On cancellation negate both nets and initially mark delinked. For mutable ledgers delink originals matching company, account type and account, party identity and both voucher identities, including detail for partial cancellation. For immutable ledgers submit the reversal linked with the supplied reversal date or today.

### E-ACC-PAY-472 · Advance event rows

**Incomplete · High**  
Cited ranges include `payment_entry.py` 1532–1544, `utils.py` 2237–2287.

utils.py 2190–2206 and 2237–2287 use directional nets that reverse on cancellation for eligible receivable or payable rows. The reversal field stops at the initial delinked flag. At 2305–2316 immutable reversals remain linked and use the reversal date. Mutable cancellation also changes the matched original event to Cancel at 2428–2443.

**Corrected rule**

For an eligible receivable or payable line with an advance number, emit the advance before the ordinary row. Carry company, voucher and detail, target the advance and use the signed account net, negated on cancellation. Submit requires both effective target fields to match the source, otherwise use Adjustment. Employee Advance also takes the signed base net and available transaction rate. Initialize delinked from cancellation. On mutable cancellation delink originals matching both voucher pairs and event and change their event to Cancel. On immutable cancellation keep the reversing entry linked and use the supplied date or today.

### E-ACC-PAY-491 · Cumulative allocation rounding

**Incomplete · High**  
Cited ranges include `payment_entry.py` 1532–1544, `general_ledger.py` 195–207, `general_ledger.py` 210–245, `general_ledger.py` 248–255, `general_ledger.py` 257–280.

general_ledger.py 210–245 passes unallocated rows through, validates the main center budget except on repost, and assigns the entire round-off row to the first child. Neither validation nor that destination follows from excluding round-off from splitting. A false precision, including zero, defaults at 214–218. Lines 284–306 select the effective record and child order.

**Corrected rule**

For each payment row use the latest submitted allocation effective by the first row’s posting date for that company and the row’s main center, breaking date ties by newest creation. Process children in index order. Keep rows without allocation. Unless reposting, call the main-center budget check with expense as rounded debit less rounded credit. Move the whole round-off account row to the first child. Otherwise split each side independently by the rounded product of the original field and cumulative percentage divided by 100 less the prior rounded result (initially zero), rounding the difference again. Use a truthy supplied precision or company-currency debit precision for base and account values and transaction debit precision when transaction currency exists.

## Scope and method

Static review covered all 124 source citations, including repeated ranges, plus surrounding branches, callers and relevant helpers. The local Frappe date helper was read to verify missing-date handling. No application code was imported or run, and no web sources were used.

Verdicts assess the described operation, including trigger, conditions, steps, formula, settings, errors and ledger effects. A helper’s checks or final writes count when they change that operation’s result. Separate stages are assessed within their own scope. Function coverage includes direct calls and their material effects. Counts group a single mapping or error with its related fields. High severity indicates a change to money, tax, posting or compliance. Medium covers conditional edge cases, and low covers wording or presentation. Faithful rules have no severity.
