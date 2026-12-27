# F-PERM-FLOW audit 3

Rules (30): faithful 27, incomplete 2, inaccurate 1, wrong-citation 0.
Severity: high 0, medium 2, low 1, none 27.
Dispositions: none sampled. Functions: 4 checked, 2 with missing behaviours.

## High-severity findings
None.

## Other findings
- F-PERM-FLOW-444 (inaccurate, medium): database reads use frappe.utils.cast (imported under the alias cast_fieldtype in database.py), not the deprecated function.
- F-PERM-FLOW-273 (incomplete, medium): enabled and non-Guest filter is only in F-PERM-FLOW-274.
- F-PERM-FLOW-157 (incomplete, low): composite index is only in F-PERM-FLOW-550.

## Pattern
An import alias can mislead caller attribution. Rules that stop at the cited function sometimes omit a filter applied by its helper.
