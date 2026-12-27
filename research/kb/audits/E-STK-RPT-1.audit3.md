# Audit 3: E-STK-RPT-1 (27 December 2026)

## Counts

Rules sampled: 30

| Verdict | high | medium | low | none | total |
|---|---|---|---|---|---|
| faithful | 0 | 0 | 0 | 24 | 24 |
| incomplete | 0 | 2 | 4 | 0 | 6 |
| inaccurate | 0 | 0 | 0 | 0 | 0 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |

Gap scope of the incomplete rules: 5 in-cited-lines, 1 covered-by-other-rule, 0 not-covered.

Dispositions sampled: 0 (the input list is empty).

Functions checked: 4. One behaviour is captured by no rule: in DelayedItemReport.filter_transactions_data a missing order date is replaced by today.

## High-severity findings

None.

## Medium findings

- E-STK-RPT-1-069: The bundle query applies warehouse type only when no warehouse filter is set, and only if that type has at least one non-group warehouse (batch_wise_balance_history.py:212-220); otherwise the type does not restrict anything. The rule says warehouse and warehouse type both apply to the ledger row.
- E-STK-RPT-1-135: The cited item_prices.py:26 takes the result "or 2", so a currency precision of 0 (configured, or implied by a number format without decimals) is replaced by 2. The rule omits this. Rule 134 mentions it, but the line is inside this rule's own citation.

## Pattern

The omissions are mostly fallbacks and guards inside otherwise correct statements: "or 2", "if warehouses", "not from_date", a None date passed to a helper, and a generic filter loop.
