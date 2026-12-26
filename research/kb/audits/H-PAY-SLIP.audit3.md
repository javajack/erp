# H-PAY-SLIP audit, round 3

Date: 2026-12-26. Code reading only; nothing from sources was executed.

## Counts

Rules sampled: 30

| Verdict | Count | Severity |
| --- | --- | --- |
| faithful | 29 | none |
| incomplete | 1 (H-PAY-SLIP-283, gap in cited lines) | medium |
| inaccurate | 0 | - |
| wrong-citation | 0 | - |

Dispositions sampled: 0 (the input list is empty).

Functions checked for completeness: 4. Three have no missing behaviour; one (PayrollCorrection.create_benefit_ledger_entry) has one.

## High-severity findings

None among the sampled rules.

## Incomplete rule

H-PAY-SLIP-283 (medium): Stated scaling, divisor and condition behaviour is correct (salary_slip.py 1316-1327). Omitted from the cited lines 1328-1351: what accrual staging does (appends an accrued_benefits row with component and amount, and a benefit ledger item with is_accrual 1, transaction type Accrual, flexible_benefit 0 and a fixed remark), and that it needs the row to be an accrual component. The three staging requirements listed (earning, non-null evaluation, staging attribute) are all met by a statistical non-accrual earning, which is not staged. Also unsaid: for a row without day dependence a nonzero result still reaches the actual context through the evaluator (1414-1415). No other rule states the staging of structure accruals.

## Completeness gap

PayrollCorrection.create_benefit_ledger_entry: the ledger insert does not bypass permissions, and the shipped Employee Benefit Ledger definition grants create to no role. This is not part of the sampled rule verdicts, and no severity scale was asked for function gaps, but it is worth a follow-up: if it holds on a real site, submission of a correction with accrual rows fails for every user but Administrator. The same plain insert is used by salary slip submission (employee_benefit_ledger.py line 73) and, by a text match only, by arrear.py near line 442; those two paths were not audited here. Check on a running site before relying on it.

## Patterns

- No field or operator is systematically misread in this sample.
- The one gap is compression: a rule names a step ("accrual staging") without saying what it writes.
- Data-model rules cite line ranges that overlap their neighbours, so a few fields inside a rule's range are stated only by the next or previous rule (026/027, 032/033, 051/050, 054/055). These were marked faithful; a stricter reading would mark four rules incomplete for citation overlap.
