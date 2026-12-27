# E-SUPPORT-ETC, audit round 3

## Sampled rules (30)

| Verdict | Count |
| --- | --- |
| faithful | 28 |
| incomplete | 2 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
| --- | --- |
| high | 0 |
| medium | 1 (E-SUPPORT-ETC-264) |
| low | 1 (E-SUPPORT-ETC-332) |
| none | 28 |

The sample held no dispositions.

## High-severity findings

None.

## Other findings

- E-SUPPORT-ETC-264 (medium): the framework helper is available under sources/frappe and reads its arguments as field names, so the agreement date order is definitely not checked. The rule leaves this conditional.
- E-SUPPORT-ETC-332 (low): company filter, read permission and slot boundaries are omitted; E-SUPPORT-ETC-333 states them.

## Function completeness (4)

- MaintenanceSchedule.on_submit, Issue.split_issue and check_priorities: nothing missing.
- make_maintenance_visit (schedule): three behaviours not captured: same-named field copying by the mapper, the permission checks, and mapping into a passed target_doc. The warranty-claim counterpart (E-SUPPORT-ETC-367) records all three, so the schedule path is less complete than the claim path.

## Pattern

No field is systematically misread. The gaps come from framework behaviour: one rule treats a framework helper as unreadable although its source is in the repository, and mapper behaviour is recorded for one mapping function but not the other. Most of the sample is field, naming and permission rules, which are low-risk, so this result says less about the logic rules than the count of 30 suggests.
