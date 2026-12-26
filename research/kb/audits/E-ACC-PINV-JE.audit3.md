# Audit 3: E-ACC-PINV-JE (26 December 2026)

## Counts

Rules sampled: 30.

| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 2 |
| inaccurate | 2 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 3 |
| none | 26 |

Dispositions sampled: 0 (the input list was empty).

Functions checked: 4. Behaviours missed: 1 (InvoiceDiscounting.make_gl_entries does not record in any rule that each ledger row carries the opposite account in its counterpart field). The other three functions are fully covered.

## High-severity findings

None in this sample.

## Other findings

- E-ACC-PINV-JE-515 (inaccurate, medium): the collapse condition reads inverted.
- E-ACC-PINV-JE-722 (inaccurate, low): "stock entry" where the code reads the Stock Ledger Entry.
- E-ACC-PINV-JE-699 (incomplete, low): the two Buying Settings it depends on are not named.
- E-ACC-PINV-JE-050 (incomplete, low): the accounting-dimension setup in the cited lines is omitted.

## Patterns

1. collapsible_depends_on is systematically misdescribed. The framework collapses a section when the expression is false (layout.js 512-515), but the rules say "Apply the collapse condition to this section when X", which an implementer will read as "collapse when X". Only 515 was in the sample. A text search of the rule file finds the same phrase in 431, 491, 495, 499, 506, 519, 522, 543, 579 and 596; check all of them. For payment_schedule_section (rule 522) the field metadata does not set collapsible, so the condition may have no effect at all. Those rules were not audited individually.
2. Several behaviours are split into very narrow rules that cite a wider range than they describe (708, 616, 378, 199). They were counted faithful because sibling rules state the rest, but the rules do not point to those siblings.
