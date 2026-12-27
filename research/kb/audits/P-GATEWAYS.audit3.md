# P-GATEWAYS audit 3

## Counts

Rules sampled: 30.

| Verdict | high | medium | low | none | total |
|---|---|---|---|---|---|
| faithful | 0 | 0 | 0 | 27 | 27 |
| incomplete | 0 | 0 | 2 | 0 | 2 |
| inaccurate | 0 | 1 | 0 | 0 | 1 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |

Dispositions sampled: 0 (the input list is empty).

Functions checked: 4. Behaviours found: 30. Missing: 2, both in RazorpaySettings.create_order.

## High-severity findings

None.

## Other findings

- P-GATEWAYS-010 (inaccurate, medium): the PayPal Settings redirect_to field is declared but never read.
- P-GATEWAYS-102 (incomplete, low): omits that a custom address replaces redirect_to on success (rule 101 states it).
- P-GATEWAYS-139 (incomplete, low): omits the consumer key and secret used to build the connector.
- RazorpaySettings.create_order: no rule says the order call ignores sandbox keys, or that its log stores the amount in paise.

## Pattern

Too few errors for a firm pattern. The one inaccuracy takes a field's description text as behaviour without checking that code reads the field.
