# E-MFG-REST, audit 3

## Counts

Rules judged: 30

| Verdict | Count |
|---|---|
| faithful | 29 |
| incomplete | 1 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 0 |
| low | 1 |

Dispositions judged: 0 (the sample holds none).
Functions checked: 4, with no missing behaviour.

## High-severity findings

None.

## Pattern

No systematic error. The single finding (E-MFG-REST-287) is an edge-case sentence that holds only for some values of the material type filter.

## Limits

Read from source only; nothing was run, so behaviour that depends on the database or on framework internals was judged from the code. Input file read: rules, dispositions and functions only.
