# I-REST audit (round 3), 27 December 2026

## Counts
- Rules judged: 30. faithful 28, incomplete 2, inaccurate 0, wrong-citation 0.
- Severity: high 0, medium 0, low 2, none 28.
- Dispositions sampled: 0 (none in the input).
- Functions checked: 4, missing behaviours: 0.

## High-severity findings
None.

## Low findings
- I-REST-051: does not say a missing text value normalises to empty text in the change comparison.
- I-REST-216: omits the recalculation on address change in its own cited lines (stated in I-REST-217).

## Pattern
No systematic misreading. Both gaps are implicit effects: a helper's null handling and a side effect in a form handler.

## Limits
Static reading only. TDS statutory rates were checked against the repository data file, not against law.
