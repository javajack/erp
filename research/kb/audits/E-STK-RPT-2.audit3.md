# Audit 3: E-STK-RPT-2 (27 December 2026)

## Counts

Rules sampled: 30

| Verdict | high | medium | low | none | total |
|---|---|---|---|---|---|
| faithful | 0 | 0 | 0 | 25 | 25 |
| incomplete | 0 | 2 | 2 | 0 | 4 |
| inaccurate | 0 | 0 | 1 | 0 | 1 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |

Gap scope of the incomplete rules: 4 in-cited-lines, 0 covered-by-other-rule, 0 not-covered.

Dispositions sampled: 0 (the input list is empty).

Functions checked: 4. Three behaviours are captured by no rule: row order in the warehouse wise balance report, and two value treatments in FIFOSlots._consume_fifo_slots (see the jsonl).

## High-severity findings

None.

## Medium findings

- E-STK-RPT-2-285: Two behaviours in the cited lines are omitted. When neither a difference account is given nor the company has stock_adjustment_account, any non-group account of type Stock Adjustment of the company is used (valuation_adjustment.py:344-347). Each item row carries quantity, valuation rate, batch and serial numbers, sets allow_zero_valuation_rate when the rate is empty, and sets use_serial_batch_fields when it has a batch or serials (350-360).
- E-STK-RPT-2-083: Before the sign test, a Stock Reconciliation entry that is not an adjustment entry has its movement quantity rewritten from the recorded balance (stock_ageing.py:502, inside the cited range). The rule starts at the receipt/issue test. Rule 084 states the rewrite.

## Pattern

The omissions are fallbacks, side conditions and preparatory steps that sit inside the cited lines. The one false statement assumes a called helper passes a column list through unchanged, when it filters it.
