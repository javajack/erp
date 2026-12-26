# E-ACC-BUDGET: audit round 3

Audited against the pinned source in sources/erpnext/ by reading the code; nothing was executed or imported.

## Rules judged: 30

| Verdict | Count |
|---|---|
| faithful | 28 |
| incomplete | 1 |
| inaccurate | 1 |
| wrong-citation | 0 |

| Severity (non-faithful) | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 1 |

## Dispositions: 0

The input sample holds no dispositions.

## Functions checked: 4

Behaviours found 25, missing from the cited rules 1.

- `DataCollector._parse_account_filter` (erpnext/accounts/doctype/financial_report_template/financial_report_engine.py): 6 found, 0 missing
- `DunningType.validate_income_account` (erpnext/accounts/doctype/dunning_type/dunning_type.py): 6 found, 0 missing
- `FinancialQueryBuilder._apply_standard_filters` (erpnext/accounts/doctype/financial_report_template/financial_report_engine.py): 7 found, 0 missing
- `get_actual_expense` (erpnext/accounts/doctype/budget/budget.py): 6 found, 1 missing
  - When budget_against_doctype is not supplied it is derived from budget_against_field by unscrubbing the field name (lines 828-829). Minor: both current production paths supply it.

## High-severity findings

None.

## Other findings

- E-ACC-BUDGET-190 (incomplete, medium): Cited lines payment_entry.py 1614-1634 set what each receivable credit is applied against: the Sales Invoice normally, but the Payment Entry itself when book_advance_payments_in_separate_party_account is on (or the reference is an advance order doctype). The rule omits this, which decides whether invoice outstanding falls. Lines 1896-1917 also post every non-zero deduction, not only negative ones. The cited get_paid_dunning_amounts lines are not used by the statement (E-ACC-BUDGET-172 states them).
- E-ACC-BUDGET-243 (inaccurate, low): subscription.js 65-97 reload when r.exec is falsy (!r.exec), which includes the property being absent; the statement says "is false", which an implementer could read as reload only on an explicit false.

## Patterns

- Errors are few. Both are about a detail inside the cited lines: 190 compresses a long posting path and drops the against-voucher linkage; 243 rephrases a falsy test as "false".
- Data-model rules in the sample matched their JSON ranges.
- The sample had no dispositions, so none were judged.
