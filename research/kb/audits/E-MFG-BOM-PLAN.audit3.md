# E-MFG-BOM-PLAN audit 3

Sample: 30 rules, 0 dispositions, 4 functions.

## Counts

| Verdict | Count |
|---|---|
| faithful | 27 |
| incomplete | 2 |
| inaccurate | 1 |
| wrong-citation | 0 |

Severity: high 0, medium 1, low 2.

Functions checked: 4; behaviours found missing: 0.

## High-severity findings

None.

## Other findings

- E-MFG-BOM-PLAN-185 (inaccurate, medium): the edge case says a zero total cost makes the routine fail. The whole body is guarded by the total-cost test, so it silently does nothing.
- E-MFG-BOM-PLAN-062 (incomplete, low): the reserve_stock default is overridden by Stock Settings (rule 637).
- E-MFG-BOM-PLAN-139 (incomplete, low): header fields are copied only when set (rule 338).

## Pattern

No systematic field misreading seen. The one error is an edge case inferred about control flow without checking indentation. Function coverage was judged against all package rules, not only the listed ids.

## Limits

Nothing was executed. Framework behaviour (autoname handling of amendments, document hooks) was not verified beyond the cited frappe lines.
