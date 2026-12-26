# E-MFG-WO audit 3

Sample: 30 rules, 0 dispositions, 4 functions.

## Counts

| Verdict | Count |
|---|---|
| faithful | 23 |
| incomplete | 5 |
| inaccurate | 2 |
| wrong-citation | 0 |

Severity: high 0, medium 4, low 3.

Functions checked: 4; behaviours found missing: 0.

## High-severity findings

None.

## Medium findings

- E-MFG-WO-466: a return entry is still built when everything was consumed; it can be empty.
- E-MFG-WO-373: over-transferred request lines are excluded, not netted.
- E-MFG-WO-469: the running reduction of the returned and free quantities is missing.
- E-MFG-WO-186: unit conversion of earlier operations under semi-finished tracking is missing (rule 183).

## Low findings

E-MFG-WO-128 (loop termination), E-MFG-WO-357 (source warehouse override and stock refresh), E-MFG-WO-326 (status forced to Open).

## Pattern

Rules summarise the main path and drop per-line filters and running totals inside loops (373, 469), and read an emptiness test without checking what the called function returns (466).

## Limits

Nothing was executed. Framework behaviour was not verified. Function coverage was judged against all package rules.
