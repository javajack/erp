# E-BUY, audit 3

## Counts

Rules judged: 30

| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 3 |
| inaccurate | 1 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 0 |
| low | 4 |

Dispositions judged: 0 (the sample holds none).
Functions checked: 4, with no missing behaviour.

## High-severity findings

None.

## Pattern

All findings are small gaps around conditions: a field assignment left out (E-BUY-078), a display condition that sits in a called helper (E-BUY-202), record-level permission filtering stated only in a cross-cutting rule (E-BUY-293), and a closing summary sentence that generalises past the branch it describes (E-BUY-228). No field is systematically misread.

## Limits

Read from source only; nothing was run, so form scripts and database behaviour were judged from the code.
