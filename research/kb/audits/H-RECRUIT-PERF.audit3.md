# H-RECRUIT-PERF audit (round 3), 27 December 2026

Rules judged: 30. Dispositions sampled: 0. Functions checked: 4.

## Counts

| Verdict | Count |
|---|---|
| faithful | 28 |
| incomplete | 2 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 1 |
| none | 28 |

## High-severity findings

None.

## Medium and low findings

- H-RECRUIT-PERF-239 (incomplete, low): The redraw triggers and empty-preview cases are right (refresh call is job_offer.js 95). The cited print_utils.js 21-30 also sends the chosen letter head, or asks for no letter head when the field is empty, and discards the answer of an older preview request. The rule omits both; H-RECRUIT-PERF-162 states them for the appointment letter only.
- H-RECRUIT-PERF-416 (incomplete, medium): payroll/utils.py 212-218: when CTC does not rise between the two trial bases, after bisection the code returns the lower trial base only if the bisected CTC equals the CTC at the upper trial base within 0.01; otherwise it attempts a second straight-line solve using half the bisected base and the bisected base, and returns that when within tolerance. The statement omits this second solve and leaves the flat condition as "may". Bisection also stops early once the interval is 0.01 wide or less (line 248). The kept current base (job_offer.py 342-346) is stated by H-RECRUIT-PERF-415.

## Completeness check

- JobOpening.validate_current_vacancies: 5 behaviours, 0 missing. Closed skip, plan lookup, vacancy default, head-count comparison and refusal are captured by H-RECRUIT-PERF-428/429.
- StaffingPlan.validate_with_subsidiary_plans: 5 behaviours, 0 missing. Direct-subsidiary sums over overlapping submitted plans and both limits are captured by H-RECRUIT-PERF-449/466. The dedicated error class is not named.
- get_approvers: 9 behaviours, 0 missing. All behaviours are captured; the access check at line 112 is stated by H-RECRUIT-PERF-320 (not in the listed ids). Side observation: H-RECRUIT-PERF-318 (not sampled) says the employee approver is offered first, but line 125 returns a set, so no order holds, as H-RECRUIT-PERF-319 says.
- Appraisal.set_goal_score: 6 behaviours, 0 missing. Per-area average, rounding, goal score, total score and the update-mode writes are captured by H-RECRUIT-PERF-299/300.

## Patterns and limits

Very high accuracy; data-model, permission and client rules match field by field. The two gaps are compressed control flow (solver fallbacks) and side details of a shared preview helper. The dispositions sample in the input is empty, so none were judged. All checks are static.
