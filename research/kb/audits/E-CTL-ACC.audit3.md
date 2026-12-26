# E-CTL-ACC audit 3 (26 December 2026)

Sample: 30 rules, 0 dispositions (the input list is empty), 4 functions. Source was read only; nothing was executed.

## Counts by verdict

| Verdict | Rules |
|---|---|
| faithful | 26 |
| incomplete | 4 |
| inaccurate | 0 |
| wrong-citation | 0 |

## Counts by severity

| Severity | Rules |
|---|---|
| high | 0 |
| medium | 1 |
| low | 3 |
| none | 26 |

## High-severity findings

None.

## Other findings

- E-CTL-ACC-505 (low, in-cited-lines): The skip at taxes_and_totals.py 694-695 is per item-wise detail, not per tax row. If an item tax template gives the Actual account a non-zero rate on some items (template entries override the map, stated in E-CTL-ACC-416), those details are still summed (697-698) and compared with the full base tax of the row (707-718), so the last counted detail is adjusted or a mismatch is raised. The rule says no difference is pushed and no mismatch is raised for that row, which holds only when every item records rate 0. The Not Applicable marker passing through _get_tax_rate (528-529) is stated in E-CTL-ACC-304.
- E-CTL-ACC-337 (medium, in-cited-lines): At taxes_and_totals.py 1259-1268 the skipped cases (linked non-POS return without self-outstanding, internal invoice) do not just stop: outstanding_amount is set to 0. Lines 1256-1257 also re-total paid amounts for every Sales Invoice before the test. The rule only says to skip, so an implementer could leave a stale outstanding. E-CTL-ACC-336 states both.
- E-CTL-ACC-059 (low, covered-by-other-rule by E-CTL-ACC-058): The comparison is reached only when Accounts Settings maintain_same_internal_transaction_rate is on, the document has is_internal_customer or is_internal_supplier, and the matching inter-company header reference is filled (accounts_controller.py 1141-1171). The rule lists trigger validate for all four types with neither setting nor gate; E-CTL-ACC-058 states them. The body at 1173-1224 is described correctly.
- E-CTL-ACC-475 (low, in-cited-lines): get_return_check_uom_factor (sales_and_purchase_return.py 486-487) returns 1 for a Delivery Note check keyed by item code alone (the item total, and rows without dn_detail), so that comparison is in the stock unit. The rule says every case other than invoices without update_stock uses the finer of row and stock unit. The two differ in rounding only when the row factor is below 1.

## Function completeness

One behaviour not captured: When a portion row has discount_type Amount, the scaled discount is rounded at the source row payment_amount precision (accounts_controller.py 3288-3294); E-CTL-ACC-154 states the scaling and the zero fallback but not this rounding. The other three functions have no uncaptured behaviour.

## Pattern

No field, operator, sign or account was found misread. The four incomplete rules are of one kind: a rule split off from its neighbour states its own step but not the condition or side effect around it (the gate for 059, the zeroing for 337, the per-item scope of the skip for 505, the Delivery Note unit exception for 475). Two of the four (059, 337) are fully stated by a sibling rule.

## Limits

- E-CTL-ACC-204: how the query library renders the point-of-sale condition could not be checked because the library is not in the source tree. The verdict assumes no parentheses are added around the AND term.
- E-CTL-ACC-505: the mixed-rate case was derived from reading the code; it was not run.
