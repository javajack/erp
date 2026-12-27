# Audit 3: E-ACC-RPT-CORE-2

## Counts
Rules (30): faithful 29, incomplete 1, inaccurate 0, wrong-citation 0.
Severity: high 0, medium 1, low 0, none 29.
Dispositions: none sampled.
Functions (4): 1 uncaptured behaviour, minor (dimension values written back into filters).

## High-severity findings
None.

## Other findings
- E-ACC-RPT-CORE-2-107 (incomplete, medium): Line 193, inside the citation, first replaces the payment ledger balances with the result of fold_reconciled_allocations, which re-keys reconciled rows to the unallocated GL row and sums them, before the two sets are differenced. The statement says the balances are only pooled and then compared, so an implementer would report false differences for reconciled payments. Rule E-ACC-RPT-CORE-2-106 describes the fold itself.

## Pattern
No systematic misreading. The one gap is a call inside a cited range whose effect is described only in a neighbouring rule.
