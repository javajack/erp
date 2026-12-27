# H-HR-RPT audit (round 3)

## Counts
Rules sampled: 30. Dispositions sampled: 0. Functions checked: 4.

| Verdict | Count | high | medium | low |
|---|---|---|---|---|
| faithful | 27 | - | - | - |
| incomplete | 1 | 0 | 0 | 1 |
| inaccurate | 2 | 0 | 1 | 1 |
| wrong-citation | 0 | 0 | 0 | 0 |

Function completeness: 1 minor missing behaviour (upload_document: number trimming and clearing of number and expiry on re-upload); none in the other three.

## High-severity findings
None.

## Other findings
- H-HR-RPT-061 (medium): the movement query is ordered by the framework default (creation descending), so the oldest movement wins; the rule says there is no ordering.
- H-HR-RPT-116 (low): calls all parameter records the chart categories, which contradicts H-HR-RPT-117.
- H-HR-RPT-144 (low): omits the employee and leave type restriction.

## Pattern
No systematic field misreading. The one medium error comes from treating a get_all call without order_by as unordered; other rules making "no ordering" claims are worth checking against the document type's default sort.
