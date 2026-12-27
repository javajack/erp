# Audit 3: E-ACC-RPT-OTHER

## Counts

Rules sampled: 30.

| Verdict | Count |
|---|---|
| faithful | 28 |
| incomplete | 2 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 1 |
| medium | 1 |
| low | 0 |
| none | 28 |

Dispositions sampled: 0. Functions checked: 4, with 1 missing behaviour in total (GrossProfitGenerator.prepare_invoice_query).

## High-severity findings

### E-ACC-RPT-OTHER-186 (incomplete, in-cited-lines)

order_billing_as_on.py 113-123 (cited): the order-line query counts only invoices with update_stock = 0, only the listed order lines, and only invoice lines with an empty delivery or receipt row link; it also sums qty and qty_then. The rule gives one description for both queries and states none of these. Following it would count billing already linked to a row, or made by stock-updating invoices, as order-level billing and overstate billed amounts. Rule 233 states these conditions.

Corrected statement: Both queries read lines of submitted invoices, count a return only when its billing flag is 1, and sum line amount in total and up to the as-on date, grouped by a link. The order-line query takes only the examined order lines, only invoices that do not update stock and only lines with no delivery or receipt row link, and also sums quantity in total and up to the date. The row query takes lines linked to the given delivery or receipt rows and is skipped when there are none.

## Patterns

Both incomplete rules summarise a query and leave out some of its filtering or rounding, although the cited lines contain it. In both, neighbouring rules (233, 178, 179) hold part of the missing detail. No field was found to be systematically misread.

## Method

Static reading of the pinned source only. Nothing was executed or imported.
