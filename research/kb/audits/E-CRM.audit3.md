# E-CRM audit 3

Rules (30): faithful 25, incomplete 4, inaccurate 1, wrong-citation 0.
Severity: high 0, medium 1, low 4, none 25.
Dispositions: none sampled. Functions: 4 checked, none with missing behaviours.

## High-severity findings
None.

## Other findings
- E-CRM-410 (medium, not covered): conversion rate fallbacks in the pipeline report.
- E-CRM-081 (low, inaccurate): form base amount uses the previous rate after a currency change.
- E-CRM-112, E-CRM-268 (low): behaviour of a called helper is only in another rule.
- E-CRM-333 (low): defaults set in the cited lines are only in E-CRM-334.

## Pattern
Omissions sit in helpers called from the cited lines. Asynchronous form code is described as if it ran in sequence.
