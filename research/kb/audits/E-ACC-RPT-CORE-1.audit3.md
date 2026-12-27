# Audit 3: E-ACC-RPT-CORE-1

## Counts
Rules (30): faithful 27, incomplete 2, inaccurate 1, wrong-citation 0.
Severity: high 0, medium 1, low 2, none 27.
Dispositions: none sampled.
Functions (4): 5 uncaptured behaviours, all minor (ordering, write-back, row fields).

## High-severity findings
None.

## Other findings
- E-ACC-RPT-CORE-1-074 (incomplete, medium): Lines 631-634 (inside the citation): when the report date is before today, both the schedule paid and discounted amounts are replaced by 0, so term paid is 0 and outstanding equals invoiced at this step, whatever currency was chosen. The statement and formula present schedule paid and discount as always used. Rule E-ACC-RPT-CORE-1-075 states the override (and the later subtraction at 650-651), but 074 read alone is wrong for back-dated reports. The currency selection (615-629) is correct.
- E-ACC-RPT-CORE-1-010 (incomplete, low): Presents itself as the filter list but omits based_on_payment_terms, show_future_payments, show_gl_balance and for_revaluation_journals (js 127-146), and the party type change handler at 72-78 (clears party, shows customer group only for Customer), which is inside the cited lines. Rule 012 states all of these.
- E-ACC-RPT-CORE-1-278 (inaccurate, low): Calls the sort key 'the account name'. The default key is `name` (the record ID, line 599), not the `account_name` field; on numbered charts the ID begins with the number, which is what the digit test at 603 relies on. Sorting by account_name would not detect numbering. The tree view caller passes key `value`. The comparison logic itself is right.

## Pattern
No systematic field misreading. The weak spot is splitting one function over several rules, so a single rule read alone states a default as unconditional (074 and 075) or reads as a complete list when it is not (010 and 012).
