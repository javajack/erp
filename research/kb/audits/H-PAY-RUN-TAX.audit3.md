# H-PAY-RUN-TAX audit 3

Date: 2026-12-26. Line detail for every item is in H-PAY-RUN-TAX.audit3.jsonl.

## Counts

Rules sampled: 30.

| Verdict | Count | Severity |
|---|---|---|
| faithful | 29 | none |
| incomplete | 1 | low (H-PAY-RUN-TAX-600) |
| inaccurate | 0 | |
| wrong-citation | 0 | |

High severity: 0. Medium: 0. Low: 1.

Dispositions sampled: 0 (the input list is empty), so dispositions were not audited.

Listed functions: 4, with no missing behaviour found.

## High-severity findings

None.

## Patterns

- Trigger and applies_to can name one caller of shared logic. H-PAY-RUN-TAX-600 files the full-cycle assignment evaluation under the CTC report although salary slips use it; H-PAY-RUN-TAX-068 names one caller of the slab calculation (noted, not counted).
- Some rules cite code outside their topic (H-PAY-RUN-TAX-545 cites the bank-entry loan function). The behaviour is stated elsewhere, so it was not counted.
- 11 of the 30 sampled rules are single-field metadata rules and one more each is a naming and a report-access definition. These are simple to verify, so the clean result says less about the calculation and posting rules than the raw count suggests.

## Limits

Judged by reading the pinned source only; nothing was run. Framework behaviour behind declarative flags (mandatory, non-negative, series revert) was taken from the definitions and not traced into the framework.
