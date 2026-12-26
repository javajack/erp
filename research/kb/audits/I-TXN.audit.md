# I-TXN audit of GST on transactions

26 December 2026 · Round 1

I reviewed 64 sampled rules across 170 cited ranges and checked six whole functions against their assigned rule IDs. The input contains no dispositions. All checks were static. I used the pinned India Compliance source at `e5fa881547471e1e668e6c1298310ec408e62948` and the local ERPNext and Frappe sources for delegated behavior. No source was imported or executed.

## Verdicts

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 45 | 45 |
| incomplete | 9 | 6 | 0 | 0 | 15 |
| inaccurate | 2 | 1 | 1 | 0 | 4 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 11 | 7 | 1 | 45 | 64 |

Disposition verdicts were 0 agree and 0 disagree. Severity applies to rules only. I evaluated each sampled record on its own, including its explicit dependencies. Some companion rules document triggers missing from the sampled records. High severity means the omission or error can change stock value, tax treatment or compliance if implemented as written.

## Recurring errors

- **Triggers omit later checks.** I-TXN-041 and I-TXN-043 stop at initial validation. After an address supplies a GSTIN, the same document can change scope. I-TXN-145 and I-TXN-146 identify ledger preparation but leave out the earlier valuation pass.
- **A condition can change which calculation runs.** I-TXN-095 omits the reverse-charge branch. I-TXN-240 assumes tax rows exist. I-TXN-251 confuses two populated fields with two applicable amounts.
- **Helper behavior depends on the caller.** I-TXN-254 assumes a postal validator receives the full address. I-TXN-230 omits the regional settings that decide whether a computed amount rounds to whole units.
- **Most monetary formulas checked out.** The receipt offset, advance proration, line rounding and signed reverse-charge checks matched their cited arithmetic. The larger risks concerned when calculations run and which fields reach them.

## High-severity findings

Line references below use the listed source paths or the named helper files. Corrections describe the pinned implementation. They do not assess statutory compliance.

### I-TXN-041 · Identify automatic scope exceptions (incomplete)

`india_compliance/gst_india/overrides/transaction.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

transaction.py 2056–2066 and constants/__init__.py 95–98 support both exclusions in priority order. The before_validate trigger misses reclassification after address population at 1811–1815, mapping at 1961–1966 and the submitted scope comparison at 2160–2177. A previously missing equal GSTIN can change the result. I-TXN-049 and I-TXN-121 describe parts of the wider flow.

**Corrected rule**

For registered Indian sales and purchase invoices, classify an opening marked Yes first, then exclude a nonempty company GSTIN equal to the mapped party GSTIN before considering returns or user choices. Apply this test before validation, again during active validation and on mapping with a source. Recompute for the submitted scope guard without rewriting the classification there.

### I-TXN-043 · Control automatic tax insertion (incomplete)

`india_compliance/gst_india/overrides/transaction.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

transaction.py 2037–2053 and 2080–2087 implement the stated ownership and field handling. The trigger misses calls during active validation after new-document address refresh at 1811–1815 and on mapping with a source at 1961–1966. The mapped or newly populated document can now require different flags.

**Corrected rule**

On documents supporting the reason, apply the derived scope flag and reason before validation, again during active validation and after mapping with a source. For a nonopening exclusion set dont_auto_add_taxes and out_of_scope_skips_taxes only if suppression was off, then zero supported reverse-charge and export-payment fields regardless of ownership. Otherwise consume the marker and release only suppression owned by this logic.

### I-TXN-063 · Exclude online service provider buyers (incomplete)

`india_compliance/gst_india/overrides/transaction.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

transaction.py 772–782, utils/__init__.py 457–458 and constants/__init__.py 1457 support the pattern and error. Billing GSTIN presence alone does not select this check. transaction.py 1853–1865 selects sales and Payment Entry (customer payments with taxes per payment_entry.py 76–86), and 2160–2202 rechecks affected submitted sales when addresses or place of supply change. I-TXN-122 describes that separate trigger.

**Corrected rule**

During active sales validation and customer Payment Entry validation with taxes, and on the applicable submitted sales address or place-of-supply recheck, skip absent or nonmatching billing GSTINs. Reject the full OIDAR pattern of 99, two digits, three uppercase letters, five digits, OS and one uppercase letter or digit. Identify the document type and GSTIN.

### I-TXN-086 · Explicitly remove inapplicable taxes (incomplete)

`india_compliance/gst_india/overrides/transaction.py` · `india_compliance/gst_india/utils/__init__.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

transaction.py 865, 908–941 uses the non-sales branch for every remaining type, including movements and subcontracting even when 943–949 selects a sales template. The rule only specifies purchases. The unpaid export condition also depends on the exact overseas predicate at 1183–1184 and utils/__init__.py 580–591, 608–609.

**Corrected rule**

After Payment Entry exits, clear supported reverse-charge and export-payment flags for a flagged exclusion except Opening Entry or Same GSTIN. Return a blank template and no taxes for that exclusion, equal nonempty mapped GSTINs unless allowed, or an unpaid export. The latter covers SEZ at any destination and Overseas only at 96-Other Countries in sales mode. For every non-sales type, including movements and subcontracting, also clear taxes for Registered Composition or missing mapped party GSTIN without reverse charge. The equality exception covers Asset Movement and nonreturn Material Transfer or Material Issue stock entries. Otherwise proceed to template selection.

### I-TXN-095 · Balance sales refunds (incomplete)

`india_compliance/gst_india/overrides/transaction.py`

**Finding**

transaction.py 1145–1160 and 1174–1180 confirm the sum and final precision. The condition omits the mutually exclusive dispatch at 1874–1877. Sales under reverse charge go through a different balance test. Lines 1162–1174 also require refund signs to pass before balancing. I-TXN-094 states the branch restriction separately.

**Corrected rule**

Only on sales taking the non-reverse-charge validation branch, sum numeric discounted base amounts for recognized GST types, including refunds passing the sign check on tax_amount. Ordinary refunds must be nonpositive and returns nonnegative. Even a zero refund activates the test. Reject a nonzero net rounded at the discounted base tax field precision. Without refund rows impose no such balance.

### I-TXN-128 · Sequence purchase validation (incomplete)

`india_compliance/gst_india/overrides/purchase_invoice.py`

**Finding**

purchase_invoice.py 68–88 calls setters as well as checks. utils/itc_claim.py 37–48 clears or defaults the claim period before validation. utils/e_invoice.py 627–668 sets status and can reject an invalid applicable self-invoice number before the final warning-only call. A warning alone would allow an invalid self-invoice.

**Corrected rule**

Stop on explicit false from shared validation. Check import HSNs, set ineligibility, classification, customs and ISD flags and issue ISD notices. Check reverse charge, supplier bill and inward match. Clear the claim period for exclusions or fill it if absent and validate. Set reconciliation and pending quantities, then run e-invoice checks. Mark disabled or inapplicable cases Not Applicable and eligible submissions without an IRN Pending. For a cancelled document the status helper marks Pending Cancellation only with an IRN and then exits. Applicable reverse-charge self-invoices face strict numbering here. If reached, the final check for reverse charge without supplier GSTIN only warns.

### I-TXN-145 · Mark restricted rows (incomplete)

`india_compliance/gst_india/overrides/ineligible_itc.py`

**Finding**

ineligible_itc.py 87–111, 348–354 and 486–487 support the flags, PoS tests and stock setting. The trigger omits valuation. Lines 42–64 run the same selection before setting costs, independently of the GL pass at 66–85. Line 88 resets the marker even without typed taxes. I-TXN-144 identifies both entry points.

**Corrected rule**

Run selection before both valuation and GL preparation. Clear the document flag, map typed taxes to the last account per type and stop on an empty map. Use stored PoS restriction on invoices, recompute on receipts and ignore PoS on customs entries. Recalculate restricted or explicitly ineligible rows. Nonzero totals flag the document and mark cached stock codes under perpetual inventory. Skipped item flags are not cleared.

### I-TXN-146 · Accumulate restricted input by head (incomplete)

`india_compliance/gst_india/overrides/ineligible_itc.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

ineligible_itc.py 298–326 and constants/__init__.py 15–29 support the arithmetic. The GL-only trigger misses the same calculation at 42–64 via 87–105, which supplies the amount used for valuation before posting. The same helper is used during landed cost preparation at 458–460.

**Corrected rule**

In both valuation and GL selection, convert each ordinary CGST, SGST, IGST and both cess amounts to an absolute number. Accumulate nonzero values by mapped account, including a missing key, and store the map and total even if empty or zero. Omit reverse-charge and refund types.

### I-TXN-230 · Calculate movement taxes (incomplete)

`india_compliance/gst_india/utils/taxes_controller.py`

**Finding**

taxes_controller.py 187–204 and 260–272 implement the formula, but the settings field omits the round-off switch and currency exception. ERPNext taxes_and_totals.py 1487–1492, hooks.py 380–381 and transaction.py 785–809 start with no heads and add configured GST accounts only for India, with rounding enabled and no nonzero conversion rate other than one. bill_of_entry.py 131–141 also invokes this calculation. I-TXN-111 records those gates separately.

**Corrected rule**

Use the numeric Actual amount unchanged. Otherwise sum each numeric item rate, default zero, times quantity for quantity charges or taxable value divided by 100 for other charges. Round the row to whole units with ties to even only for configured Indian GST heads when round_off_gst_values is enabled and the conversion rate is absent or numerically zero or one. Accumulate signed rows without a deduction switch, set each base total to all taxable values plus running taxes and store the mapped tax sum. Bill of Entry totals also use this calculation.

### I-TXN-251 · Compute portal line value and rate (inaccurate)

`india_compliance/gst_india/utils/transaction_data.py` · `india_compliance/gst_india/constants/__init__.py`

**Finding**

transaction_data.py 300–318 assigns the full magnitude to exactly one portion and zero to the other, then calls the calculation on every row. The condition reads as requiring both portions. Both fields exist. No line needs two nonzero portions. Lines 362–388, 639–653 and constants/__init__.py 15–23 confirm the component formula and rate refusal.

**Corrected rule**

For every output row, including grouped, wholly taxable, wholly nontaxable and zero rows, store the five progressive amounts and copy their rates. Sum the separately three-place-rounded CGST, SGST and IGST rates and reject a sum outside the permitted set. Store the rate and the absolute rounded sum of both value fields plus all five individually rounded amounts. Cess does not enter the combined rate.

### I-TXN-254 · Normalize and require upload addresses (inaccurate)

`india_compliance/gst_india/utils/transaction_data.py`

**Finding**

transaction_data.py 404–420 fetches gst_state_number but omits state. Frappe model/document.py 4217–4219 returns only requested keys and types/frappedict.py 22 yields null for an absent attribute. utils/__init__.py 473–485 thus stops after Indian format validation. The claimed prefix rejection cannot run on this projection.

**Corrected rule**

Set pincode 999999 for state number 97 and force state number 96 with that pincode outside India. Require title, first line, city, pincode and state number in order, then the stored GSTIN only when requested. Report the first missing field and address. For India require six digits starting with a nonzero digit. The cached fields omit the state name needed for prefix validation, and foreign addresses skip postal checks.

## Function coverage

Each JSONL function record lists the behaviors in source order. Each missing entry describes a gap in the assigned rules. One entry can cover several related operations.

| Function | Assigned rules | Behaviors | Gaps |
|---|---|---:|---:|
| `update_taxable_values` | I-TXN-096, I-TXN-097 | 19 | 2 |
| `GSTTransactionData.__init__` | I-TXN-235 | 8 | 1 |
| `adjust_allocations_for_taxes_in_payment_reconciliation` | I-TXN-175 | 12 | 3 |
| `get_subcontracting_receipt_references` | I-TXN-220 | 12 | 3 |
| `GSTTransactionData.get_address_details` | I-TXN-253, I-TXN-254, I-TXN-255 | 17 | 4 |
| `update_gst_settings` | I-TXN-025 | 14 | 1 |
| Total | | 82 | 14 |

Two details are particularly relevant to reproducing amounts. A qualifying row with a missing or nonnumeric reference can select the final tax row through integer conversion. Reconciliation computes the taxable proportion before multiplying each allocation, which matters near rounding boundaries. The function records give the line numbers and remaining gaps.
