# F-MODEL audit 3

Rules (30): faithful 25, incomplete 4, inaccurate 1, wrong-citation 0.
Severity: high 0, medium 1, low 4, none 25.
Dispositions: none sampled. Functions: 4 checked, 1 with a minor missing behaviour.

## High-severity findings
None.

## Other findings
- F-MODEL-346 (medium): client guards can stop the mapped document from opening.
- F-MODEL-056 (low): like / not like on numeric columns compare as text.
- F-MODEL-212 (low, inaccurate): the private-link claim in the title is unsupported.
- F-MODEL-255 (low): virtual field not computed when sanitize is off and the value is None.
- F-MODEL-449 (low): alias parsing gaps in the DatabaseQuery list path.

## Pattern
Omissions are exceptions inside a branch. One title repeats a source docstring that the code's callers do not bear out.
