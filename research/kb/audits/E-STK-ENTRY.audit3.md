# E-STK-ENTRY audit 3 (26 December 2026)

Sample: 30 rules, 0 dispositions, 4 functions.

## Counts

| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 3 |
| inaccurate | 1 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 3 |
| none | 26 |

Dispositions: the input sample was empty, so none were judged.

Functions: all four listed functions are fully captured by their cited rules (no missing behaviour). Callees were judged only as far as the listed function's own behaviour needed.

## High-severity findings

None.

## Medium finding

E-STK-ENTRY-115: the rule describes the purpose method alone. The framework's fetch-from on purpose runs before validation and overwrites a populated purpose from the selected type on new and draft saves.

## Patterns

- The three low findings are omissions or ambiguity inside cited lines: field attributes (read-only, hidden) listed unevenly in form-definition rules (293, 404), and one compressed sentence about pool keys (255).
- The medium finding comes from judging a method without the framework step that runs before it. Rules about fields that declare fetch-from may be worth a separate check.

## Limits

- Judged by reading code only; nothing was executed, and the pinned commit was not re-verified.
- Claims that point to other rules (for example the zero-row and shortfall edge cases in 275) were checked against those rules' text, not by re-auditing those rules.
