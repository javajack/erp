# I-CONST-SETUP audit (round 3), 27 December 2026

Rules judged: 30. Dispositions sampled: 0. Functions checked: 4.

## Counts

| Verdict | Count |
|---|---|
| faithful | 29 |
| incomplete | 1 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 0 |
| none | 29 |

## High-severity findings

None.

## Medium and low findings

- I-CONST-SETUP-025 (incomplete, medium): Lines 362 and 364 pass the decorator document type (GST Inward Supply unless overridden, set at line 348) into both checks. The statement never says which type is checked; for All it refers to I-CONST-SETUP-022, whose own default is GST Inward Supply, so a method decorated with another type (for example GST Return Log) could be checked against the wrong one. I-CONST-SETUP-024 states the override default but not that the wrapper uses it.

## Completeness check

- validate_pincode: 6 behaviours, 0 missing. Country and presence guard, format check, unmapped-state exit, range test and both errors are captured by I-CONST-SETUP-035/036; the range list matches the constant.
- validate_gst_category: 4 behaviours, 0 missing. No-registration categories, the Unregistered refusal and the format match are captured by I-CONST-SETUP-032/033.
- create_import_log: 6 behaviours, 0 missing. Lookup, load or new, delay, field replacement, save and scheduler restart are captured by I-CONST-SETUP-111/112.
- validate_gstin: 5 behaviours, 0 missing. Blank return, normalisation, length, check digit, collector format and return are captured by I-CONST-SETUP-027/029 (028 and 030 for detail).

## Patterns and limits

Field-definition and data-model rules are accurate. The single gap is a parameter passed through to a delegated check. The dispositions sample in the input is empty, so none were judged. All checks are static; the open question on I-CONST-SETUP-505 about the form engine was not resolved.
