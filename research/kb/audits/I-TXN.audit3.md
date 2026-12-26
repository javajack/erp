# I-TXN independent audit, round 3

Audit date: 26 December 2026. Source read only, nothing executed.

## Counts

Rules (30): faithful 27, incomplete 3, inaccurate 0, wrong-citation 0.
Severity: high 0, medium 1 (I-TXN-269), low 2 (I-TXN-106, I-TXN-109), none 27.
Gap scope of the 3 incomplete: in-cited-lines 1, covered-by-other-rule 2, not-covered 0.

Dispositions: the sample contains none (population 0), so none were checked.

Functions (4): 27 behaviours listed; one minor uncaptured item, in IneligibleITC.reverse_stock_adjustment_entry. The other three functions are fully captured.

## High-severity findings

None.

## Medium finding

I-TXN-269: the rule lists accounting period and freeze date checks before a ledger reversal, but the cited lines also run the Period Closing Voucher check (erpnext/accounts/general_ledger.py 775, 887-899), which blocks cancellation of a voucher dated in a closed period.

## Patterns

- The two trigger errors (I-TXN-106, I-TXN-109) are the same one: calculations reached on validate are not marked as also running on submitted child-item updates (before_update_after_submit).
- In lists of guards, one item from a consecutive run of calls can drop out (I-TXN-269). This is a single case.

## Notes not affecting verdicts

- I-TXN-053 and I-TXN-020: the called-by lists leave out some callers.
- I-TXN-059 and I-TXN-299: applies_to is broader or narrower than the code path; the conditions or the trigger make the intended scope readable.

## Limits of checking

All 30 rules had their cited ranges opened. Framework internals reached through calls (for example background queueing, template rendering, portal API clients) were not traced beyond what each verdict needed. The I-TXN- cross-references inside rule statements were checked only where a verdict depended on them.
