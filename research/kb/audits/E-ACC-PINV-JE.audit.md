# E-ACC-PINV-JE audit

26 December 2026 · ERPNext version 16 · 3eb2a9435466b6b12667f37d0ef8318ba4f0ca35

## Results

Reviewed 70 rules and six functions by reading the pinned files. The input contained no dispositions, so both agree and disagree counts are zero. No ERPNext code was run or imported.

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 40 | 40 |
| incomplete | 4 | 24 | 0 | 0 | 28 |
| inaccurate | 2 | 0 | 0 | 0 | 2 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 6 | 24 | 0 | 40 | 70 |

An incomplete verdict applies to the sampled record. Another record sometimes supplies the missing detail. For example, 103–104 cover periodic account selection, 289 covers overdue status, and 348 covers return serial handling. The function comparison uses only the IDs listed for that function.

## Patterns

- **An account named on a row can be mistaken for a posting.** Rule 257 turns an expense reference into a credit. Rule 251 gives one debit and credit direction even though released quantities reverse it.
- **A calculation can change after the first assignment.** Periodic adjustments start with two rounded inputs (102). A reused withholding row can convert back at a different rate (322). Debit note mapping can clear serial and batch values after copying them (346).
- **Helper calls conceal restrictions.** Examples include the permitted accounts in the quick journal dialog (189), the date used for each cancellation check (367) and the permission and lookup failures behind the opening account default (036).
- **Broad metadata citations cover more than the named fields.** The listed field types generally match. The frequent omissions are conditional controls, required conversion data and role grants. The schema findings concern declarations. The controller class declarations alone do not enforce those settings.

## Function coverage

Each count includes checks, choices, calculations, defaults, postings and state changes. Related steps with a single outcome are grouped. The JSONL notes list covered actions and the missing arrays identify uncovered actions, including material effects of delegated calls. A missing action here can have a rule elsewhere in the package.

| Function | Found | Missing from supplied IDs |
|---|---:|---:|
| PurchaseInvoice.validate | 58 | 34 |
| OpeningInvoiceCreationTool.get_invoice_dict | 37 | 4 |
| PurchaseInvoice.make_write_off_gl_entry | 17 | 7 |
| PurchaseInvoice.validate_supplier_invoice | 10 | 1 |
| JournalEntry.validate_orders | 12 | 0 |
| OpeningInvoiceCreationTool.validate_mandatory_invoice_fields | 11 | 2 |

The largest gap is PurchaseInvoice.validate. Rule 194 gives the order of calls. Several detailed rules for receipt quantities, expense accounts and write-offs fall outside the IDs supplied for that method. JournalEntry.validate_orders was fully covered by the supplied pair.

## High-severity findings

### E-ACC-PINV-JE-102 · Periodic adjustment

**Incomplete · High**

The rule omits the perpetual inventory prohibition, required difference account and account selection branches at journal_entry.py 230–239, 266–296 (also covered by 103–104). accounts/utils.py 2045–2079 rounds both inputs before the difference. Skipping this step can change amounts or create a row where the code skips it. stock/utils.py 72–96 applies no warehouse restriction to an empty list.

**Corrected statement**

Reject a company using perpetual inventory. Require a periodic difference account. Outside Periodic Accounting Entry select no accounts. Otherwise select all company Stock asset leaves when requested or require the chosen stock asset account. Clear rows after selection. For posting date or today get company-currency ledger balance and the sum of active company stock differences through that date. Restrict to mapped leaf warehouses only for multiple stock accounts with a nonempty match. Round each to journal row account-debit precision, then round stock less ledger to difference precision. Alert and skip zero. Debit stock and credit the difference account for positive gaps, reverse for negative, using absolute account-currency values.

### E-ACC-PINV-JE-251 · Indirect provision reversal

**Incomplete · High**

purchase_invoice.py 1576–1604 and purchase_receipt.py 2172–2215, 2236–2243 use signed quantities. The ledger summary shows only the positive allocation direction. Releases are negative at 2495–2505, so a positive receipt rate restores the provision. Both rows take invoice item center and project, omitted from the rule. The scaling formulas are in purchase_receipt.py 2248–2277 and rule 252, outside the cited 644–648 group.

**Corrected statement**

For eligible order-only lines consume available receipt rows forward or release them in reverse order for negative quantity. Scale consumption by posted open value over replayed open value and release by posted over replayed reversal. For a linked original with nonzero quantity use its reversed amount times the returned fraction capped at one over the negated allocated value. Ratios are zero if either operand rounds nonpositive at nine places. Otherwise round ratios to nine places. Discard products rounding to zero at nine decimals. Multiply the unrounded signed product by receipt rate and conversion rate. Post its negative as provisional credit and receipt expense debit. Positive value reduces the provision by debiting it and crediting expense. Negative value restores provisional credit and expense debit. Use invoice date, detail and cost center, item project if set, and explicit receipt detail for expense selection.

### E-ACC-PINV-JE-257 · Return variance

**Inaccurate · High**

The credit in ledger_effects is unsupported. purchase_invoice.py 1756–1774 appends one signed variance debit. Item expense is its against field. The separate warehouse posting at 1326–1343 can itself debit item expense. buying_controller.py 2257–2259, 2276–2278 supports the quantity formula.

**Corrected statement**

For a stock-updating return without transit value and with an internal supplier or no original, use rounded accepted ledger value as warehouse debit and add separately rounded rejected value for comparison. Expected value is base net plus tax and landed cost. With sales incoming rate replace base net by both stock quantities rounded separately then valued at incoming rate divided by conversion factor. If the two totals differ after rounding to base net amount precision, append only a variance debit for expected less combined actual before final comparison rounding. Divide by invoice rate for transaction amount. Use item expense as the against field, supplied currency, row center and row or header project.

### E-ACC-PINV-JE-322 · Journal withholding row

**Incomplete · High**

tax_withholding_entry.py 1460–1497 computes a fresh dated rate even for a reused row but writes the rate only on append. Lines 1374–1399, 1500–1515 and journal_entry.py 1027–1038 then recompute base from account currency using the stored rate. The final base credit may differ. The party adjustment can reduce supplier credit instead of debiting a party (1420–1453). setup/utils.py 136–137 can return zero when fetching is disabled.

**Corrected statement**

For an eligible single-party debit or credit note with withholding enabled and a category, first undo prior marked movements when the account map is nonempty. For each nonzero mapped amount, round tax at party precision then divide by the newly fetched dated rate and round again. Reuse the first marked account match without replacing its rate, currency or center, or append a marked row with those defaults and header or company center. Set base credit to rounded tax and account credit to the rounded quotient and zero debits. Remove all other marked rows, increase customer debit or reduce supplier credit, reversing the adjustment sign on the opposite side, then recompute base movements from rounded account amounts at stored rates, totals and counterparties. A zero lookup rate has no division guard.

### E-ACC-PINV-JE-346 · Return header

**Inaccurate · High**

sales_and_purchase_return.py 1171–1180 maps serial and batch initially but invokes item processing. Lines 1071–1127 can clear both or replace serial lists. Lines 919–923 condition discount reversal on the target. purchase_invoice.py 2416–2420 uses the ordinary return path.

**Corrected statement**

For a submitted source map rows with accepted or rejected quantity, BOM and zero-valuation permission. Serial and batch values are provisional. Clear them for bundles without legacy mode or with no serial and either no batch or a serialized item, enabling legacy fields for unbundled numbers. For tracked legacy items replace accepted and rejected serial lists with nonempty differences after prior submitted returns. Set return and original link, suppress pricing, clear warehouse, advances, automatic allocation and terms and schedule, select debit note heading, copy withholding choices, negate Actual taxes and both payments, negate source discount only when target discount is populated, then recalculate.

### E-ACC-PINV-JE-367 · Full ledger reversal

**Incomplete · High**

general_ledger.py 755–775 checks accounting period on the original map but freeze and closure on the effective reversal date, with any opening row triggering the opening check. Lines 804–846 and accounts/utils.py 2163–2201, 2237–2256, 2300–2316 distinguish payment and GL updates and include advance entries. The rule omits these distinctions and the immutable setting at accounts/utils.py 2944–2945. The period uses general_ledger.py 160–191, while the freeze and closing checks use 857–899. Mutable delinking also changes matching advance events to Cancel (accounts/utils.py 2424–2443).

**Corrected statement**

Lock active invoice rows or use the supplied journal map. For nonempty input default the reversal date to today when Accounts Settings enables immutable ledger. First reverse signed receivable and payable payment amounts including applicable advances, forwarding the outstanding flag. Delink matching originals and change matching original advance events to Cancel in mutable mode or keep immutable counterentries linked at reversal date. Check the first original date against active closed periods for the voucher type, allowing the exempt role. Use reversal date or first original date for freezing and closing. Outside advance adjustment, on or before the freeze date require the authorized role and exclude Administrator. Any opening row conflicts with any submitted company closing voucher. Otherwise reject dates through the last submitted close. In mutable mode cancel active originals by all names or by voucher if any name is absent. Copy without identity, swap all three currency pairs, replace remarks, apply the effective date and mark reversals cancelled only in mutable mode. Insert only nonzero base or account movements with GL outstanding updates enabled.
