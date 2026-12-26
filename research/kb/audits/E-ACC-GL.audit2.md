# E-ACC-GL · Independent audit 2

26 December 2026

Reviewed 20 rules across 75 cited ranges, no dispositions and three complete functions. The review used static source inspection only. ERPNext `3eb2a9435466`, Frappe `1e59ebb81219` and HRMS `e1cfb4c16c63` match the local source lock.

## Rule verdicts

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 7 | 7 |
| incomplete | 2 | 11 | 0 | 0 | 13 |
| inaccurate | 0 | 0 | 0 | 0 | 0 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 2 | 11 | 0 | 7 | 20 |

The disposition sample was empty, giving zero agree and zero disagree verdicts.

Each verdict concerns the sampled record and its citations. A companion rule can supply an omitted step elsewhere in the package. Both high-severity findings have such coverage. Severity reflects the consequence of implementing the sampled record in isolation. The function check uses only the assigned rule IDs, including their conditions, settings and edge cases.

## High-severity findings

### E-ACC-GL-001 · General ledger record

**Incomplete · high**

The identity fields, flags and linked-document exclusion match gl_entry.json 56–112, 147–267 and 293–296 and gl_entry.py 25. The cited schema also binds four pairs of monetary fields to different currencies and specifies two rate precisions at 114–145, 269–291 and 352–368. Lines 380–408 define role rights, search fields and sorting. A ledger based on this record alone would lack the amounts needed to distinguish company, account, transaction and reporting balances. Rules 002 and 003 cover those omissions separately.

#### Corrected statement

Keep standalone, non-submittable entries with posting, transaction and due dates, fiscal year, account, company, dynamic party and voucher links, opposing text, subtype, read-only voucher detail, cost center, project, finance book and non-copying remarks. Store separate debit and credit amounts in the company default, account, transaction and company reporting currencies. Both transaction and reporting rates have precision 9. Opening and advance offer No before Yes. Cancellation defaults off. The schema imposes no required or conditional fields. Exclude entries from linked-document discovery. Accounts User and Accounts Manager can read, report, export, print and email. Auditor can read, report and export. None of these grants allow creation, editing or deletion. Search by voucher number, account, posting date and opposing voucher, with newest creation first.

### E-ACC-GL-337 · Adjust the capped monthly allocation

**Incomplete · high**

The fraction and multiplication at deferred_revenue.py 231–237 are correct. The cited nonfinal branch at 203–229 also rounds the effective service months, rounds each net share at its own field precision, caps it against previous bookings and reuses the base share for company currency. The formula starts with capped shares without defining them. Using whole months or capping after scaling can change recognized income or expense. Rule 106 describes this earlier calculation. Lines 466–476 select it for Months.

#### Corrected statement

For a nonfinal Months period, count calendar months touched, including both endpoints. Multiply by elapsed service days divided by elapsed days from the first day of the starting month to the last day of the ending month. Round that product to one decimal using the configured rounding method. Divide base net by this count, round at base net precision and, if prior base bookings plus that share exceed base net, use the unrounded remainder. Reuse the base share when account currency equals company currency. Otherwise repeat with invoice net, its precision and prior account-currency bookings. There is no zero-divisor guard. If either booking boundary is incomplete, multiply both capped shares by the one-decimal rounded ratio of elapsed booking days to elapsed days between their outer calendar month boundaries. Both ratios exclude the extra inclusive day. Leave full-month shares intact and do no further product rounding here.

## Whole-function coverage

The JSONL notes enumerate each behavior in source order. A gap can span more than one numbered operation.

| Function | Assigned rules by suffix | Behaviors | Gaps |
|---|---|---:|---:|
| `PaymentLedgerEntry.validate_dimensions_for_pl_and_bs` | 039, 040 | 12 | 0 |
| `get_fiscal_year` | 176 | 18 | 3 |
| `book_deferred_income_or_expense._book_deferred_revenue_or_expense` | 104, 105, 106, 109, 110, 111, 112 | 27 | 3 |

### get_fiscal_year

- 66–75 and 86–88. Rule 176 omits the default Date label, absent date, year and company, positional restricted results and disabled truncation by default. The wrapper passes company and message options through. Company scopes the underlying lookup at 115 and 158–166.
- 77–82. Invalid JSON in either string argument aborts before lookup. Even a valid legacy override cannot rescue malformed raise_on_missing text because that text is decoded first.
- 90–93. Rule 176 warns that truncation expects positions but leaves the failure implicit. Named mappings have no numeric key zero, so truncation raises KeyError for a restricted mapping or a nonempty unrestricted result even with as_dict false. See 117–130, 167 and Frappe types/frappedict.py 14–24.

### _book_deferred_revenue_or_expense

- 447–451. The first call defaults the previous date to absent. Each pass explicitly supplies both the enclosing cutoff and the prior cursor to get_booking_dates and uses its returned final marker. Rule 110 discusses a history requery but omits this initial default and the source of the marker.
- 463–480. Both inclusive counts are computed before the basis test, including monthly and final passes. The monthly call receives the dates as well as both counts, although its calculation does not consume the counts.
- 466–480. Final periods still go through the selected calculator with the final marker. Both return the residual in account-then-base order. Rules 105 and 106 specify only nonfinal allocation. Rule 108 outside the assigned set describes the residual at 238–250 and 263–276.

## Recurring patterns

- **Broad citations hide dependencies.** Rules 002 and 003 supply the currency and access details missing from 001. Rule 106 defines the shares used by 337. Rule 292 explains why payment totals can change between aggregation and comparison in 291. Cross-references at the point of use would clarify which steps an implementer still needs.
- **Trigger descriptions can miss a second route.** Rule 240 lists a rename path but initial naming uses the same helper. In 062, invoices group entries before the later GL processing step, where merging is explicitly disabled. In 268 the two ledger controllers pass different arguments.
- **Conditions need concrete values.** Rule 124 leaves the eligible transaction types implicit. Rule 289 omits the mapping between monitor switches and reports. Rule 361 describes storage by provider even though the branch depends on a specific URL marker.
- **Evidence from tests is narrower than the claim.** The order cancellation test cited by 220 and 268 checks ordinary payment references and order deletion. It does not directly inspect advance rows or confirm which recalculation handler ran. The implementation provides the evidence for those effects.
