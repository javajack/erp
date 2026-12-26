# Audit 3, package E-ACC-PAY (26 December 2026)

Sample: 30 rules, 0 dispositions (the input holds none), 4 functions.

## Rules by verdict

| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 2 |
| inaccurate | 2 |
| wrong-citation | 0 |

## Rules by severity

| Severity | Count |
|---|---|
| high | 1 |
| medium | 2 |
| low | 1 |
| none | 26 |

Non-faithful: E-ACC-PAY-425 (inaccurate, high), E-ACC-PAY-555 (inaccurate, medium), E-ACC-PAY-562 (incomplete, medium), E-ACC-PAY-451 (incomplete, low).

## High-severity findings

### E-ACC-PAY-425: Outstanding suggestion (inaccurate)

The amount-filling branch is wrong. In payment_entry.js 1093-1113 the outer 'if' is the party test (Receive+Customer, Pay+Supplier or Pay+Employee); inside it only a positive net fills an empty paid_amount. The negative-net branch that fills received_amount is the ELSE of that party test (line 1104), so it runs for every OTHER combination (for example Pay to a Customer or Receive from a Supplier), never for Customer receipts or Supplier/Employee payments. The conditions field repeats the error. Row copying, exchange rate, order exclusion and the final allocation call match.

Corrected statement: For Customer with Receive, or Supplier or Employee with Pay, a positive net fills an empty paid_amount and a negative net fills nothing. For every other direction and party combination, a negative net fills an empty received_amount with its absolute size and a positive net fills nothing. Allocation then runs with paid_amount for Receive and received_amount otherwise.

## Function completeness

All four functions are covered. One minor omission, in get_early_payment_discount_loss: no rule states the cost center of the tax loss rows.

## Patterns

No field is systematically misread. The sample is too small for a firm pattern, but the errors share a theme of control flow or behaviour just outside the lines in view:
- 425 attached an else branch to the inner test instead of the outer party test.
- 555 assumed cancellation reverses everything in the rebuilt map without following the early return for rows already posted.
- 562 took button conditions from the lines next to each button and missed the enclosing document-state blocks.

## Limits

Findings come from reading the code only; nothing was executed. The immutable-ledger consequence in E-ACC-PAY-555 is traced through the code and has not been reproduced.
