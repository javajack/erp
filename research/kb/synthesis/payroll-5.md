---
title: "Payroll (part 5): settings, India, defects, open questions and traceability"
description: "Settings, ordering and concurrency requirements, India statutory gaps, competing products, behaviour not to copy without a decision, open questions and test hints."
sidebar:
  order: 12
---

This is part 5 of 5 of the payroll specification. Part 1 (payroll.md) lists the parts and defines the records and terms used here.

## Settings

Payroll settings are one company-independent record; System Manager maintains it and HR Manager may read and write (H-PAY-RUN-TAX-468, H-PAY-RUN-TAX-469).

| Setting | Values | Default | Effect | Rules |
|---|---|---|---|---|
| Payroll based on | Leave, Attendance | Leave | How unpaid days are found | H-PAY-RUN-TAX-470, H-PAY-SLIP-236 |
| Unmarked attendance counts as | Present, Absent | Present | Days without a record, attendance basis | H-PAY-RUN-TAX-478, H-PAY-SLIP-237 |
| Include holidays in working days | on, off | off | Keeps all calendar days | H-PAY-RUN-TAX-472, H-PAY-SLIP-235 |
| Count marked attendance on holidays | on, off | off | Only with holidays included | H-PAY-RUN-TAX-481, H-PAY-SLIP-234 |
| Paid fraction of a half day | number, not negative | 0.5 (empty or 0 becomes 0.5) | Half-day pay | H-PAY-RUN-TAX-474, H-PAY-RUN-TAX-078 |
| Maximum timesheet hours | number | none | Warning only | H-PAY-RUN-TAX-471, H-PAY-SLIP-221 |
| Disable rounded total | on, off | off | Hides the rounded total | H-PAY-RUN-TAX-473, H-PAY-RUN-TAX-079 |
| Show leave balances on slip | on, off | off | Leave snapshot | H-PAY-RUN-TAX-479, H-PAY-SLIP-351 |
| Email slips to employees | on, off | on | Sends on submission or after a run | H-PAY-RUN-TAX-475, H-PAY-RUN-TAX-627 |
| Encrypt slip attachments; password policy | on, off; text | off; none | Policy required when both email and encryption are on | H-PAY-RUN-TAX-476, H-PAY-RUN-TAX-477, H-PAY-RUN-TAX-078 |
| Sender, sender address, sender copy, email template | records | none | Email source and content | H-PAY-RUN-TAX-482, H-PAY-RUN-TAX-483, H-PAY-RUN-TAX-484, H-PAY-RUN-TAX-486 |
| Book accounting per employee | on, off | off | Payable and payment lines per employee | H-PAY-RUN-TAX-480, H-PAY-RUN-TAX-138 |
| Create overtime slips | on, off | off | Overtime stage in runs | H-PAY-RUN-TAX-485, H-PAY-RUN-TAX-160 |
| Benefit application mandatory | on, off | off | No fall back to assignment amounts | H-PAY-RUN-TAX-487, H-PAY-RUN-TAX-019 |

Other settings that change payroll results:

| Setting | Default | Effect | Rules |
|---|---|---|---|
| Currency precision (system) | 2 when unset | Overtime and correction rounding | H-PAY-RUN-TAX-596, H-PAY-SLIP-102 |
| Rounding method (system) | legacy banker's rounding | Money rounding | H-REST-025 |
| Force queueing of large runs | off | Runs in background | H-PAY-RUN-TAX-118 |
| Allow stale exchange rates; stale days | on; 1 | Rate lookup | H-PAY-RUN-TAX-597 |
| Pegged currency rates; exchange service disabled | off; off | Rate fallback | H-PAY-RUN-TAX-598 |
| Company default payable account | none | Assignment and loan payable | H-PAY-SLIP-182, H-PAY-SLIP-270 |
| [India] Company basic, house rent and arrears components | none | Housing relief | H-REST-007, H-REST-012 |
| Slab allow exemption, standard amount, relief limit, marginal limit | off, 0, 0, 0 | Tax calculation | H-PAY-RUN-TAX-409, H-PAY-RUN-TAX-413, H-PAY-RUN-TAX-417, H-PAY-RUN-TAX-540 |
| Component switches | see PAY-R-001 | Row behaviour | H-PAY-SLIP-019 |
| Gratuity rule fields | see PAY-R-350 | Gratuity | H-PAY-RUN-TAX-399, H-PAY-RUN-TAX-400 |

## Architecture-neutral requirements

- Architecture-neutral requirement: ordering. A slip is computed as days, then structure and additional pay, then loans, benefits, tax and totals, as given in part 2; arrear recalculation and submission always recompute from current data, so a later change alters the result (H-PAY-SLIP-093, H-PAY-SLIP-220).
- Architecture-neutral requirement: atomicity. Slip creation in a run is all or nothing (H-PAY-RUN-TAX-119). Slip submission isolates each slip, and any error outside one slip rolls back submissions and journals together (H-PAY-RUN-TAX-123, H-PAY-RUN-TAX-126, H-PAY-RUN-TAX-627). Bulk assignment isolates each employee (H-PAY-RUN-TAX-003). Design decision: a journal and its slip links must succeed or fail together, including large journals (H-PAY-RUN-TAX-624).
- Architecture-neutral requirement: idempotency. Creating slips skips employees who already have one (H-PAY-RUN-TAX-119). Submitting skips slips already linked to a salary journal (H-PAY-RUN-TAX-121). Design decision: payment drafting and contribution posting must also be idempotent, keyed on the slips covered, because the source has no guard (H-PAY-RUN-TAX-622, H-PAY-RUN-TAX-145).
- Architecture-neutral requirement: concurrency. A background job must not be started twice for one run; the source has no lock on creation (H-PAY-RUN-TAX-618). Submission locks slips already submitted by hand (H-PAY-RUN-TAX-123); queued cancellation locks the run (H-PAY-RUN-TAX-515). Promotion use is checked with a locking read (H-PAY-SLIP-178).
- Architecture-neutral requirement: back-dating. A structure change in the past is paid through arrears, which only pay increases (H-PAY-SLIP-092); unpaid days are reversed through corrections (H-PAY-SLIP-099); both pay through additional pay records on a chosen date and never edit a submitted slip (H-PAY-SLIP-095, H-PAY-SLIP-106).
- Architecture-neutral requirement: reversal. Cancelling a run cancels its submitted journals and deletes its slips (H-PAY-RUN-TAX-128, H-PAY-RUN-TAX-129). Design decision: keep cancelled slips rather than delete them, so the history survives (H-PAY-RUN-TAX-128).
- Architecture-neutral requirement: audit trail. Pay runs and gratuity take part in audit trails (H-PAY-RUN-TAX-536). Direct status writes that bypass record history must not be used (H-PAY-SLIP-214).

## India

Implemented by the rules, all [India]: annual housing relief on declarations and proofs (H-REST-012, H-REST-022); marginal tax relief (H-PAY-RUN-TAX-069); gratuity seed rule with 5 years and 15/26 (H-PAY-RUN-TAX-542); employee fields for tax identifier, provident fund account and bank codes, and a deduction type selector for provident fund and professional tax (H-REST-006); tax identifier and bank code columns in reports (H-PAY-RUN-TAX-214, H-PAY-RUN-TAX-219). The setup installs these when a company's country is India (H-REST-005).

### Gaps the new system must close

The research itself marks parts of state professional tax and labour welfare fund data as unverified, for example Meghalaya rates (claim 03-264); confirm every rate against the current official source.

None of the following has a calculation in the rules. Each needs a specification from primary sources before build; the figures are research statements, not requirements.

| Area | What research says | Claims |
|---|---|---|
| Labour codes and wage definition | All four codes in force from 21 November 2025; allowances beyond half of remuneration are added back to wages | claim 03-001, claim 03-015, claim 03-016, claim 03-017 |
| Payment timing and deductions | Monthly wages by the seventh of the next month; exit wages within two working days, subject to other government limits; deductions capped at half of wages | claim 03-026, claim 03-027, claim 03-028 |
| Payslip and registers | Wage slip in a prescribed form on or before payment; registers kept five years | claim 03-215, claim 03-216 |
| Overtime | Twice the wage rate for covered workers; central rule rounds part hours and uses a divisor of 26 | claim 03-029, claim 03-213, claim 03-214 |
| Provident fund | Applies at 20 employees; ceiling rose to 25,000 a month from 17 September 2026; employer share split between pension and fund; return is a fixed field file | claim 03-047, claim 03-073, claim 03-076, claim 03-058, claim 03-061 |
| Provident fund changeover | One September 2026 return with separate periods up to the 16th and from the 17th | claim 03-078, claim 03-079 |
| Employee State Insurance | Coverage ceiling 21,000; employer 3.25%, employee 0.75%, each rounded up to rupees | claim 03-081, claim 03-082, claim 03-083 |
| Professional tax | State rates and filing calendars differ; annual cap 2,500 per person per authority; e.g. Maharashtra and Karnataka February amounts | claim 03-153, claim 03-259, claim 03-164 |
| Labour welfare fund | State specific rates, periods and employer shares | claim 03-181, claim 03-291, claim 03-295, claim 03-304 |
| Salary TDS | Withheld at average rate on estimated annual salary; other-employer income and adjustments within the year; two regimes with different bands, standard deduction 75,000 or 50,000; 4% cess; surcharge | claim 03-122, claim 03-123, claim 03-124, claim 03-103, claim 03-104, claim 03-110, claim 03-145, claim 03-218, claim 03-146 |
| Rebate and regime choice | Rebate with relief above 12 lakh; an employee can opt out of the default regime | claim 03-108, claim 03-109, claim 03-217 |
| Housing relief | 50% applies to a list of eight cities; salary includes qualifying dearness allowance; landlord details above 100,000 annual rent. The rules use a metro tick box and basic only | claim 03-114, claim 03-115, claim 03-116 |
| Perquisites and exit items | Accommodation, car and loan perquisites; leave encashment exemption; arrears relief | claim 03-117, claim 03-118, claim 03-120, claim 03-219, claim 03-220 |
| TDS returns and certificates | New form numbers 130, 124, 123, 138; deposit within seven days (March by 30 April); interest on default | claim 03-126, claim 03-127, claim 03-130, claim 03-131, claim 03-132, claim 03-222 |
| Gratuity | Five years except death, disablement or fixed term; 15 days divided by 26 per completed year, part year counted only when strictly over six months (the rules round 7.5 to 8 by ties-to-even); payment within 30 days with interest | claim 03-031, claim 03-032, claim 03-033, claim 03-034 |
| Gratuity coverage and limits | Ten or more employees test; historic cap rise to 20 lakh | claim 03-037, claim 03-094 |
| Bonus | Applicability at 20 persons with 30 working days; minimum 8.33% or 100; eight month payment period; set-on and set-off | claim 03-043, claim 03-044, claim 03-046, claim 03-210 |
| Retrenchment pay | Notice and 15 days average pay per year | claim 03-041, claim 03-042 |
| Dues interest and penalties | 12% simple interest on late dues; penalties for underpayment and default | claim 03-072, claim 03-030, claim 03-194, claim 03-195 |

## What competing products do and user pain points

Research only; not requirements.

- Statutory outputs are standard: provident fund return files, insurance lists, Form 16 and 24Q checks, professional tax statements (claim 14-001, claim 14-017, claim 14-018, claim 14-121, claim 14-134, claim 14-137).
- Close controls: locking with selective release, supplementary runs while the regular run stays locked, approval queues and permissions on locked records (claim 14-022, claim 14-023, claim 14-043, claim 14-045, claim 14-056).
- Payment controls: a mismatch of even one rupee in provident fund blocks finalisation (claim 14-084); bank detail edits before re-initiation (claim 14-054); withheld salary paid later (claim 14-055).
- Accounting export: journal vouchers to accounting packages (claim 14-021, claim 14-030, claim 14-039, claim 14-046).
- Pay design: wage classification that adds allowances above half back (claim 14-031, claim 14-051); multiple structures and flexible benefits with live tax (claim 14-087, claim 14-091); regime comparison for employees (claim 14-160).
- Arrears in batches and backdated revisions (claim 14-019, claim 14-117).
- Friction reported: batch runs for larger staff lists (claim 14-197); tighter module integration (claim 14-205); over-wide API user roles expose data (claim 14-245).

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Duplicate slips are only compared within one run | Same employee and period can be paid twice | H-PAY-SLIP-225 |
| Timesheet double-pay guard tests a status nothing produces | Guard never fires | H-PAY-SLIP-226 |
| Gross re-prorates arrear, correction and claim rows | Gross can differ from the rows | H-PAY-SLIP-274 |
| Working days truncated to a whole number while payment days are not | Ratio can exceed 1 | H-PAY-SLIP-292 |
| Year-to-date includes later slips, excludes a slip ending on the last day, depends on user access | Wrong totals | H-PAY-SLIP-348 |
| Flexible cap not applied once nothing remains | Over-accrual | H-PAY-SLIP-302, H-PAY-SLIP-303 |
| Claim preview adds the current cycle even if already recorded | Double count | H-PAY-RUN-TAX-020 |
| No role may create benefit ledger rows | Arrear and correction submission fail for ordinary users | H-PAY-SLIP-096, H-PAY-SLIP-107 |
| Claim remark on the ledger shows the word None | Lost reference | H-PAY-RUN-TAX-535 |
| Form totals differ from saved totals | Users see different figures | H-PAY-SLIP-344, H-PAY-SLIP-346 |
| Daily slips fail when exempt formula deductions need projecting | Crash | H-PAY-SLIP-334 |
| Stored status of a cancelled withholding stays | Misleading | H-PAY-SLIP-208 |
| Month-end withholding start yields extra rows | Longer than requested | H-PAY-SLIP-209 |
| A second withheld payment draft overwrites the link | First release does nothing | H-PAY-RUN-TAX-155 |
| Payment drafting has no duplicate guard | Double payment | H-PAY-RUN-TAX-622 |
| Run methods do not check run state | Jobs can be queued twice | H-PAY-RUN-TAX-618, H-PAY-RUN-TAX-619 |
| Journals can fail to balance; rounding differences are not adjusted | Run cannot close | H-PAY-RUN-TAX-139, H-PAY-RUN-TAX-154, H-PAY-RUN-TAX-623 |
| Large journals queued while slips are already linked | Slips look booked when not | H-PAY-RUN-TAX-624 |
| Contributions re-read if no salary journal was made | Double booking | H-PAY-RUN-TAX-145 |
| Only one loan repayment per employee is deducted | Overpayment | H-PAY-RUN-TAX-152 |
| Attendance check double-counts holidays, ignores employment window | Hides gaps | H-PAY-RUN-TAX-113 |
| Release updates the withheld flag in every run | Wrong history | H-PAY-SLIP-214 |
| Currency lookup takes a future assignment | Wrong currency | H-PAY-SLIP-398 |
| Fiscal lookup and period dates fail or give blank ends for some inputs | Errors, empty date | H-PAY-RUN-TAX-559, H-PAY-RUN-TAX-158, H-PAY-RUN-TAX-561 |
| Slab company, currency and state not checked; bands may be negative | Wrong tax | H-PAY-SLIP-310, H-PAY-RUN-TAX-066 |
| Tax report deducts non-taxable earnings twice, applies standard relief regardless of slab, mixes currencies, can miss mid-year joiners | Report disagrees with slips | H-PAY-RUN-TAX-635, H-PAY-RUN-TAX-206, H-PAY-RUN-TAX-634, H-PAY-RUN-TAX-633 |
| Cost report uses 24 and 6 periods for fortnightly and bimonthly | Assignment uses 26 and 24 | H-PAY-RUN-TAX-186, H-PAY-SLIP-189 |
| Cancelling gratuity paid through payroll writes reversal entries that never existed | Wrong ledger | H-PAY-RUN-TAX-617 |
| Gratuity setup writes the service method to a wrong field name | Seed ignores its own choice | H-PAY-RUN-TAX-083, H-PAY-RUN-TAX-542 |
| Register and payment reports add different currencies together | Meaningless totals | H-PAY-RUN-TAX-217, H-PAY-RUN-TAX-637 |

## Open questions

1. Is a component with payout method "Allow claim" or no method, listed as a benefit, meant to accrue? Structure accrual behaviour needs a decision (H-PAY-SLIP-133, H-PAY-RUN-TAX-589).
2. A test expects proof amounts above the category maximum to be refused, but the calculation caps them. Which is intended (H-PAY-RUN-TAX-049)?
3. The retention bonus writes a field its record does not have. Should it keep the link (H-PAY-RUN-TAX-041)?
4. Gratuity grants no submit or cancel right to HR roles. Who submits (H-PAY-RUN-TAX-371)?
5. Does a submitted additional pay record block cancelling its claim or gratuity (H-PAY-RUN-TAX-025, H-PAY-RUN-TAX-617)?
6. Which currency does the gratuity supplement take (H-PAY-RUN-TAX-095)?
7. Are the cost report multipliers a defect (H-PAY-RUN-TAX-186)?
8. How does the lending module allocate arrears, charges and interest (H-PAY-SLIP-267, H-PAY-SLIP-271)?
9. Do real installations grant create on the benefit ledger (H-PAY-SLIP-255)?
10. Which cities count as metro for housing relief, and who sets the tick (claim 03-115, H-REST-017)?
11. Should the statutory gratuity rounding replace the ties-to-even rounding (claim 03-033, H-PAY-RUN-TAX-087)?

## Not covered

- Leave, attendance, expense claims, employee advances and overtime type setup belong to the HR page; only their use by payroll is stated here.
- The lending engine itself (loan schedules, interest, demands) is outside these packages.
- Not every rule is cited one by one: many rules are field definitions, browser form behaviour or role grants that add nothing beyond the requirements above. They were read but are not restated.
- Research claims marked other than confirmed or high-confidence unaudited (including claims confirmed from an alternative source) were not used. Research on the statutory areas was not turned into calculations.
- Facts were taken only from the claim files; of the two research reports only the closing sections (conflicts, unknowns, derived requirements) were skimmed.

## Traceability

Test hints name scenarios from the upstream test suite where a cited rule records one; they are prompts for acceptance tests, not proof of the requirement.

| Requirement | Rules | Test hint |
|---|---|---|
| PAY-R-001 | H-PAY-SLIP-019, H-PAY-SLIP-022, H-PAY-SLIP-372, H-PAY-SLIP-020, H-PAY-SLIP-283, H-PAY-SLIP-021, H-PAY-SLIP-024 | Upstream scenarios: release withheld salaries; run payroll for cycle; bank entry without payment account |
| PAY-R-002 | H-PAY-SLIP-129, H-PAY-SLIP-130, H-PAY-SLIP-112, H-PAY-SLIP-306 | Upstream scenarios: variable tax component |
| PAY-R-003 | H-PAY-SLIP-132, H-PAY-SLIP-133, H-PAY-SLIP-134, H-PAY-SLIP-131 | No upstream test; check: Accrual category; Benefit accrual consistency |
| PAY-R-004 | H-PAY-SLIP-139, H-PAY-SLIP-140 | No upstream test; check: Component switches; Formula reset |
| PAY-R-005 | H-PAY-SLIP-114, H-PAY-SLIP-280, H-PAY-SLIP-385, H-PAY-SLIP-111, H-PAY-SLIP-117, H-PAY-SLIP-110, H-PAY-SLIP-128, H-PAY-SLIP-143, H-PAY-SLIP-144, H-PAY-SLIP-115, H-PAY-SLIP-116, H-PAY-SLIP-118, H-PAY-SLIP-282, H-PAY-SLIP-195 | Upstream scenarios: get evaluated components resolves salary slip fields; get evaluated components resolves uncovered slip fields; get evaluated components resolves salary slip custom field |
| PAY-R-006 | H-PAY-SLIP-136, H-PAY-SLIP-137, H-PAY-SLIP-386, H-PAY-SLIP-142 | Upstream scenarios: update salary structures |
| PAY-R-010 | H-PAY-SLIP-049, H-PAY-SLIP-050, H-PAY-SLIP-051, H-PAY-SLIP-145, H-PAY-SLIP-397, H-PAY-SLIP-166 | Upstream scenarios: multi currency salary structure; missing values set on employer contributions |
| PAY-R-011 | H-PAY-SLIP-147, H-PAY-SLIP-148, H-PAY-SLIP-149, H-PAY-SLIP-146, H-PAY-SLIP-162, H-PAY-SLIP-163, H-PAY-SLIP-164, H-PAY-SLIP-150, H-PAY-SLIP-151, H-PAY-SLIP-166 | Upstream scenarios: repeated component without condition is blocked; repeated component with conditions is allowed; component amount dependent on another payment days based component |
| PAY-R-012 | H-PAY-SLIP-169, H-PAY-SLIP-199, H-PAY-SLIP-157, H-PAY-SLIP-158 | Upstream scenarios: amount totals |
| PAY-R-015 | H-PAY-SLIP-054, H-PAY-SLIP-055, H-PAY-SLIP-056, H-PAY-SLIP-057, H-PAY-SLIP-393, H-PAY-SLIP-201 | Upstream scenarios: employee grade defaults; salary structures assignment |
| PAY-R-016 | H-PAY-SLIP-174, H-PAY-SLIP-175, H-PAY-SLIP-176, H-PAY-SLIP-177, H-PAY-SLIP-178, H-PAY-SLIP-179, H-PAY-SLIP-180, H-PAY-SLIP-181, H-PAY-SLIP-182, H-PAY-SLIP-183, H-PAY-SLIP-184, H-PAY-SLIP-155 | No upstream test; check: Assignment workflow; Effective date uniqueness |
| PAY-R-017 | H-PAY-SLIP-185, H-PAY-SLIP-186, H-PAY-SLIP-312 | Upstream scenarios: salary slip generation against opening entries in ssa; opening balances excluded from tax calculation |
| PAY-R-018 | H-PAY-SLIP-187, H-PAY-SLIP-189, H-PAY-SLIP-192, H-PAY-SLIP-193, H-PAY-SLIP-194, H-PAY-SLIP-190, H-PAY-SLIP-191, H-PAY-SLIP-174, H-PAY-SLIP-369 | Upstream scenarios: salary structure deduction based on gross pay; get evaluated components does not mutate cached structure; get evaluated components excludes timesheet wage |
| PAY-R-019 | H-PAY-SLIP-119, H-PAY-SLIP-120, H-PAY-SLIP-121, H-PAY-SLIP-122, H-PAY-SLIP-399, H-PAY-SLIP-123 | Upstream scenarios: base independent structure does not divide by zero; unreachable revised ctc is adjusted; unreachable ctc snaps to the achievable figure |
| PAY-R-020 | H-PAY-SLIP-124, H-PAY-SLIP-400 | Upstream scenarios: breakup reads top to bottom; zero components are left out; breakup excludes deductions |
| PAY-R-021 | H-PAY-SLIP-196, H-PAY-SLIP-398 | Upstream scenarios: employee currency ignores draft and cancelled assignments |
| PAY-R-022 | H-PAY-SLIP-152, H-PAY-SLIP-153, H-PAY-SLIP-154 | Upstream scenarios: salary structures assignment; assign salary structure respects employee user permissions |
| PAY-R-030 | H-PAY-SLIP-003, H-PAY-SLIP-004, H-PAY-SLIP-005, H-PAY-SLIP-002, H-PAY-SLIP-064 | No upstream test; check: Additional Salary fields including naming_series; Additional Salary fields including company |
| PAY-R-031 | H-PAY-SLIP-065, H-PAY-SLIP-069, H-PAY-SLIP-070, H-PAY-SLIP-066, H-PAY-SLIP-067, H-PAY-SLIP-068, H-PAY-SLIP-071, H-PAY-SLIP-072, H-PAY-SLIP-073, H-PAY-SLIP-074, H-PAY-SLIP-075 | Upstream scenarios: zero overwrite sets structure amount to zero; disabled recurring additional salary; validate duplicate or overlapping additional salary |
| PAY-R-032 | H-PAY-SLIP-076, H-PAY-SLIP-077 | No upstream test; check: Referral settlement; Inclusive daily allocation |
| PAY-R-101 | H-PAY-SLIP-227 | Upstream scenarios: payroll frequency |
| PAY-R-102 | H-PAY-SLIP-220 | Upstream scenarios: employee status inactive; year to date computation; component wise year to date computation |
| PAY-R-103 | H-PAY-SLIP-224, H-PAY-SLIP-220 | Upstream scenarios: employee status inactive; year to date computation; component wise year to date computation |
| PAY-R-104 | H-PAY-SLIP-225, H-PAY-SLIP-226 | No upstream test; check: Duplicate regular slip; Duplicate timesheet |
| PAY-R-105 | H-PAY-SLIP-230, H-PAY-SLIP-231, H-PAY-SLIP-218 | Upstream scenarios: payroll frequency; payment days for mid joinee including holidays; lwp calculation based on relieving date |
| PAY-R-106 | H-PAY-SLIP-219 | No upstream test; check: Period attachment |
| PAY-R-107 | H-PAY-SLIP-388, H-PAY-SLIP-228, H-PAY-SLIP-357, H-PAY-SLIP-342, H-PAY-SLIP-159, H-PAY-SLIP-157, H-PAY-SLIP-396 | Upstream scenarios: salary slip from timesheet; employer contributions reset on reload; payment days in salary slip based on timesheet |
| PAY-R-108 | H-PAY-SLIP-229, H-PAY-SLIP-232, H-PAY-SLIP-233, H-PAY-SLIP-260, H-PAY-SLIP-261, H-PAY-SLIP-221 | Upstream scenarios: salary slip from timesheet |
| PAY-R-110 | H-PAY-SLIP-218 | Upstream scenarios: payment days for mid joinee including holidays; lwp calculation based on relieving date |
| PAY-R-111 | H-PAY-SLIP-244, H-PAY-SLIP-245, H-PAY-SLIP-246 | Upstream scenarios: holidays resolved from holiday list assigned during slip period; salary slip with half day holiday |
| PAY-R-112 | H-PAY-SLIP-234 | Upstream scenarios: consider marked attendance on holidays; consider marked attendance on holidays with half day on holiday |
| PAY-R-113 | H-PAY-SLIP-235 | Upstream scenarios: salary slip with holidays included; salary slip with holidays excluded; salary slip with half day holiday |
| PAY-R-114 | H-PAY-SLIP-243 | Upstream scenarios: payment days for mid joinee including holidays; payment days for mid joinee excluding holidays; salary slip with half day holiday |
| PAY-R-115 | H-PAY-SLIP-236, H-PAY-SLIP-247, H-PAY-SLIP-403, H-PAY-SLIP-248, H-PAY-SLIP-234 | Upstream scenarios: payment days based on attendance; payment days based on leave application; partially paid leave lwp is consistent across payroll based on |
| PAY-R-116 | H-PAY-SLIP-249, H-PAY-SLIP-251 | Upstream scenarios: payment days based on attendance; partially paid leave lwp is consistent across payroll based on; absent on half day holiday |
| PAY-R-117 | H-PAY-SLIP-237, H-PAY-SLIP-240, H-PAY-SLIP-239, H-PAY-SLIP-241, H-PAY-SLIP-242 | Upstream scenarios: payment days based on attendance; payment days considering half days unmarked as absent; payment days considering half days unmarked as present |
| PAY-R-118 | H-PAY-SLIP-237 | Upstream scenarios: payment days based on attendance; payment days considering half days unmarked as absent; payment days considering half days unmarked as present |
| PAY-R-119 | H-PAY-SLIP-236, H-PAY-SLIP-392, H-PAY-SLIP-343, H-PAY-SLIP-390 | Upstream scenarios: payment days based on attendance; payment days based on leave application; partially paid leave lwp is consistent across payroll based on |
| PAY-R-130 | H-PAY-SLIP-280, H-PAY-SLIP-112, H-PAY-SLIP-113, H-PAY-SLIP-114, H-PAY-SLIP-285 | Upstream scenarios: component amount dependent on another payment days based component; component default amount against statistical component; ctc in statistical component formula |
| PAY-R-131 | H-PAY-SLIP-281, H-PAY-SLIP-282 | Upstream scenarios: component condition based on leave without pay; component amount dependent on another payment days based component; safe eval for salary slip |
| PAY-R-132 | H-PAY-SLIP-273, H-PAY-SLIP-279 | Upstream scenarios: multi currency salary slip; employer contributions populated on slip; employer contribution not in taxable ctc |
| PAY-R-133 | H-PAY-SLIP-283, H-PAY-SLIP-284 | Upstream scenarios: do not show statistical component in slip; statistical component based on payment days; component default amount against statistical component |
| PAY-R-134 | H-PAY-SLIP-285, H-PAY-SLIP-289 | Upstream scenarios: default amount; zero value component; salary component for payment days zero |
| PAY-R-135 | H-PAY-SLIP-287, H-PAY-SLIP-288, H-PAY-SLIP-289, H-PAY-SLIP-286 | Upstream scenarios: non recurring additional salary; overwrite salary structure amount; zero overwrite sets structure amount to zero |
| PAY-R-136 | H-PAY-SLIP-290 | Upstream scenarios: overwrite salary structure amount; zero overwrite sets structure amount to zero; default amount |
| PAY-R-137 | H-PAY-SLIP-292, H-PAY-SLIP-364, H-PAY-SLIP-290, H-PAY-SLIP-293, H-PAY-SLIP-291, H-PAY-SLIP-274 | Upstream scenarios: payment days in salary slip based on timesheet; component amount dependent on another payment days based component; default amount |
| PAY-R-138 | H-PAY-SLIP-149 | Upstream scenarios: component amount dependent on another payment days based component |
| PAY-R-140 | H-PAY-SLIP-295, H-PAY-SLIP-078, H-PAY-SLIP-079 | Upstream scenarios: overwrite salary structure amount; zero overwrite sets structure amount to zero; zero overwrite removes zero valued component |
| PAY-R-141 | H-PAY-SLIP-296 | Upstream scenarios: zero overwrite of accrual component records no payout |
| PAY-R-142 | H-PAY-SLIP-297, H-PAY-SLIP-298 | No upstream test; check: Benefit source; Select accruing benefits |
| PAY-R-143 | H-PAY-SLIP-300, H-PAY-SLIP-299, H-PAY-SLIP-304 | Upstream scenarios: payroll correction; employee benefits accruals in salary slip |
| PAY-R-144 | H-PAY-SLIP-302, H-PAY-SLIP-303, H-PAY-SLIP-301, H-PAY-SLIP-304 | Upstream scenarios: employee benefits accruals in salary slip; payroll correction |
| PAY-R-145 | H-PAY-SLIP-265, H-PAY-SLIP-266, H-PAY-SLIP-267, H-PAY-SLIP-268, H-PAY-SLIP-275, H-PAY-SLIP-269 | Upstream scenarios: multi currency salary slip; employer contributions excluded from totals; amount totals |
| PAY-R-146 | H-PAY-SLIP-271, H-PAY-SLIP-270, H-PAY-SLIP-366, H-PAY-SLIP-365, H-PAY-SLIP-371 | Upstream scenarios: loan repayment from salary; loan repayment value date for future payroll; loan repayment from salary with employee tagging |
| PAY-R-150 | H-PAY-SLIP-274, H-PAY-SLIP-275, H-PAY-SLIP-273, H-PAY-SLIP-276, H-PAY-SLIP-294, H-PAY-SLIP-252 | Upstream scenarios: employer contributions excluded from totals; amount totals; multi currency salary slip |
| PAY-R-151 | H-PAY-SLIP-277, H-PAY-SLIP-278, H-PAY-SLIP-363 | Upstream scenarios: multi currency salary slip |
| PAY-R-152 | H-PAY-SLIP-347, H-PAY-SLIP-348, H-PAY-SLIP-349, H-PAY-SLIP-350 | Upstream scenarios: year to date computation; component wise year to date computation |
| PAY-R-153 | H-PAY-SLIP-351 | No upstream test; check: Leave snapshot |
| PAY-R-160 | H-PAY-SLIP-252, H-PAY-SLIP-253, H-PAY-SLIP-254, H-PAY-SLIP-255, H-PAY-SLIP-223, H-PAY-SLIP-341, H-PAY-SLIP-340, H-PAY-SLIP-271 | Upstream scenarios: salary slip from timesheet; email salary slip; email salary slip with email template |
| PAY-R-161 | H-PAY-SLIP-256, H-PAY-SLIP-254, H-PAY-SLIP-341, H-PAY-SLIP-259, H-PAY-SLIP-257, H-PAY-SLIP-352 | Upstream scenarios: cancel salary slip deletes unsent email; cancel salary slip keeps sent email; status on discard |
| PAY-R-162 | H-PAY-SLIP-217, H-PAY-SLIP-362, H-PAY-SLIP-030, H-PAY-SLIP-258 | Upstream scenarios: employee salary slip read permission |
| PAY-R-163 | H-PAY-SLIP-253, H-PAY-SLIP-337, H-PAY-SLIP-338, H-PAY-SLIP-339, H-PAY-SLIP-391, H-PAY-SLIP-264 | Upstream scenarios: email salary slip; email salary slip with email template; pdf password uses system date format |
| PAY-R-201 | H-PAY-RUN-TAX-431, H-PAY-RUN-TAX-432, H-PAY-RUN-TAX-433, H-PAY-RUN-TAX-441, H-PAY-RUN-TAX-442, H-PAY-RUN-TAX-434, H-PAY-RUN-TAX-435, H-PAY-RUN-TAX-436, H-PAY-RUN-TAX-445, H-PAY-RUN-TAX-457, H-PAY-RUN-TAX-451, H-PAY-RUN-TAX-452, H-PAY-RUN-TAX-453, H-PAY-RUN-TAX-444, H-PAY-RUN-TAX-446, H-PAY-RUN-TAX-450, H-PAY-RUN-TAX-439, H-PAY-RUN-TAX-440, H-PAY-RUN-TAX-443, H-PAY-RUN-TAX-437, H-PAY-RUN-TAX-438, H-PAY-RUN-TAX-455, H-PAY-RUN-TAX-456, H-PAY-RUN-TAX-448, H-PAY-RUN-TAX-449, H-PAY-RUN-TAX-458, H-PAY-RUN-TAX-103, H-PAY-RUN-TAX-170, H-PAY-RUN-TAX-430 | Upstream scenarios: payroll entry status |
| PAY-R-202 | H-PAY-RUN-TAX-156, H-PAY-RUN-TAX-157, H-PAY-RUN-TAX-158, H-PAY-RUN-TAX-170, H-PAY-RUN-TAX-560, H-PAY-RUN-TAX-562, H-PAY-RUN-TAX-559, H-PAY-RUN-TAX-561 | Upstream scenarios: get end date |
| PAY-R-203 | H-PAY-RUN-TAX-171, H-PAY-RUN-TAX-597, H-PAY-RUN-TAX-598, H-PAY-RUN-TAX-599 | No upstream test; check: Run exchange rate; Select a stored payroll exchange rate |
| PAY-R-204 | H-PAY-RUN-TAX-620, H-PAY-RUN-TAX-105, H-PAY-RUN-TAX-106, H-PAY-RUN-TAX-107, H-PAY-RUN-TAX-621, H-PAY-RUN-TAX-110, H-PAY-RUN-TAX-630, H-PAY-RUN-TAX-629, H-PAY-RUN-TAX-169 | Upstream scenarios: employee query searches only permitted employee fields; set match conditions maps permission doctype to employee field; validate attendance |
| PAY-R-205 | H-PAY-RUN-TAX-001, H-PAY-RUN-TAX-005, H-PAY-RUN-TAX-006, H-PAY-RUN-TAX-513, H-PAY-RUN-TAX-002, H-PAY-RUN-TAX-003, H-PAY-RUN-TAX-004, H-PAY-RUN-TAX-514 | Upstream scenarios: get employees; bulk assign structure respects employee user permissions; bulk assign structure |
| PAY-R-206 | H-PAY-RUN-TAX-166, H-PAY-RUN-TAX-168, H-PAY-RUN-TAX-165 | No upstream test; check: Run workflow actions; Submitted run actions |
| PAY-R-207 | H-PAY-RUN-TAX-112, H-PAY-RUN-TAX-113, H-PAY-RUN-TAX-167 | Upstream scenarios: validate attendance; validate attendance with holiday list assignment |
| PAY-R-208 | H-PAY-RUN-TAX-116, H-PAY-RUN-TAX-114, H-PAY-RUN-TAX-115, H-PAY-RUN-TAX-117 | Upstream scenarios: validate attendance; validate attendance with holiday list assignment; payroll entry |
| PAY-R-209 | H-PAY-RUN-TAX-119, H-PAY-RUN-TAX-118, H-PAY-RUN-TAX-618, H-PAY-RUN-TAX-605, H-PAY-RUN-TAX-120 | Upstream scenarios: payroll entry; salary slip operation queueing; salary slip operation failure |
| PAY-R-210 | H-PAY-RUN-TAX-121, H-PAY-RUN-TAX-619, H-PAY-RUN-TAX-123, H-PAY-RUN-TAX-124, H-PAY-RUN-TAX-627, H-PAY-RUN-TAX-125, H-PAY-RUN-TAX-172, H-PAY-RUN-TAX-126, H-PAY-RUN-TAX-102, H-PAY-SLIP-271, H-PAY-RUN-TAX-133 | Upstream scenarios: accrual for manually submitted salary slips; accrual for partially manually submitted salary slips; salary slip operation queueing |
| PAY-R-211 | H-PAY-RUN-TAX-127, H-PAY-RUN-TAX-515, H-PAY-RUN-TAX-128, H-PAY-RUN-TAX-129, H-PAY-RUN-TAX-130, H-PAY-RUN-TAX-147 | Upstream scenarios: payroll entry cancellation; payroll entry cancellation with hr manager; payroll entry cancellation against cancelled journal entry |
| PAY-R-212 | H-PAY-RUN-TAX-132, H-PAY-RUN-TAX-133, H-PAY-RUN-TAX-138 | Upstream scenarios: component exclusion from accounting entries; payroll accrual journal entry with employee tagging; payroll accrual journal entry without employee tagging |
| PAY-R-213 | H-PAY-RUN-TAX-134, H-PAY-RUN-TAX-135 | Upstream scenarios: payroll entry with employee cost center; employee cost center breakup; advance deduction in accrual journal entry |
| PAY-R-214 | H-PAY-RUN-TAX-138, H-PAY-RUN-TAX-139, H-PAY-RUN-TAX-136, H-PAY-RUN-TAX-141, H-PAY-RUN-TAX-142, H-PAY-RUN-TAX-146, H-PAY-RUN-TAX-147, H-PAY-RUN-TAX-624, H-PAY-RUN-TAX-132, H-PAY-RUN-TAX-623 | Upstream scenarios: payroll accrual journal entry with employee tagging; payroll accrual journal entry without employee tagging; employer contribution journal entry |
| PAY-R-215 | H-PAY-RUN-TAX-137, H-PAY-RUN-TAX-140, H-PAY-RUN-TAX-138, H-PAY-RUN-TAX-146, H-PAY-RUN-TAX-626, H-PAY-RUN-TAX-136 | Upstream scenarios: payroll accrual journal entry with employee tagging; employee wise bank entry with cost centers; payroll accrual journal entry without employee tagging |
| PAY-R-216 | H-PAY-RUN-TAX-144, H-PAY-RUN-TAX-145, H-PAY-RUN-TAX-143 | Upstream scenarios: employer contribution journal entry; employer contribution journal entry with employee tagging; employer contribution jv balances with cost center split rounding |
| PAY-R-217 | H-PAY-RUN-TAX-148, H-PAY-RUN-TAX-168, H-PAY-RUN-TAX-173 | No upstream test; check: Check existing payments; Submitted run actions |
| PAY-R-218 | H-PAY-RUN-TAX-150, H-PAY-RUN-TAX-151, H-PAY-RUN-TAX-152, H-PAY-RUN-TAX-622 | Upstream scenarios: component exclusion from accounting entries; employee wise bank entry with cost centers; skip bank entry for employees with zero amount |
| PAY-R-219 | H-PAY-RUN-TAX-153, H-PAY-RUN-TAX-154, H-PAY-RUN-TAX-625, H-PAY-RUN-TAX-623 | Upstream scenarios: multi currency payroll entry; loan repayment from salary; employee wise bank entry with cost centers |
| PAY-R-220 | H-PAY-RUN-TAX-101, H-PAY-RUN-TAX-160 | No upstream test; check: Overtime stage; Overtime eligibility |
| PAY-R-221 | H-PAY-RUN-TAX-161, H-PAY-RUN-TAX-162, H-PAY-RUN-TAX-163, H-PAY-RUN-TAX-159, H-PAY-RUN-TAX-164 | No upstream test; check: Dispatch overtime creation; Dispatch overtime submission |
| PAY-R-222 | H-PAY-RUN-TAX-593, H-PAY-RUN-TAX-594 | No upstream test; check: Build overtime details for payroll; Validate overtime before saving and submitting |
| PAY-R-223 | H-PAY-RUN-TAX-595, H-PAY-RUN-TAX-596 | No upstream test; check: Overtime hourly rate; Submit the overtime supplement |
| PAY-R-230 | H-PAY-SLIP-058, H-PAY-SLIP-060, H-PAY-SLIP-061, H-PAY-SLIP-063, H-PAY-SLIP-206, H-PAY-SLIP-211, H-PAY-SLIP-216, H-PAY-SLIP-059, H-PAY-SLIP-209, H-PAY-SLIP-210, H-PAY-SLIP-207 | Upstream scenarios: set withholding cycles and to date |
| PAY-R-231 | H-PAY-SLIP-222, H-PAY-RUN-TAX-548, H-PAY-RUN-TAX-630, H-PAY-RUN-TAX-133, H-PAY-RUN-TAX-150 | Upstream scenarios: salary withholding; component exclusion from accounting entries |
| PAY-R-232 | H-PAY-SLIP-212, H-PAY-SLIP-372, H-PAY-RUN-TAX-155, H-PAY-SLIP-213, H-PAY-SLIP-214, H-PAY-SLIP-215, H-PAY-SLIP-208, H-PAY-RUN-TAX-517 | Upstream scenarios: release withheld salaries; run payroll for cycle; bank entry without payment account |
| PAY-R-240 | H-PAY-SLIP-006, H-PAY-SLIP-008, H-PAY-SLIP-009, H-PAY-SLIP-007, H-PAY-SLIP-082, H-PAY-SLIP-083, H-PAY-SLIP-084, H-PAY-SLIP-085, H-PAY-SLIP-089, H-PAY-SLIP-092 | Upstream scenarios: arrear calculation |
| PAY-R-241 | H-PAY-SLIP-085, H-PAY-SLIP-086, H-PAY-SLIP-087, H-PAY-SLIP-088, H-PAY-SLIP-089, H-PAY-SLIP-090, H-PAY-SLIP-390, H-PAY-SLIP-091, H-PAY-SLIP-092, H-PAY-SLIP-093 | Upstream scenarios: arrear calculation |
| PAY-R-242 | H-PAY-SLIP-094, H-PAY-SLIP-095, H-PAY-SLIP-096, H-PAY-SLIP-387 | Upstream scenarios: arrear calculation |
| PAY-R-250 | H-PAY-SLIP-010, H-PAY-SLIP-012, H-PAY-SLIP-013, H-PAY-SLIP-014, H-PAY-SLIP-101, H-PAY-SLIP-108, H-PAY-SLIP-109, H-PAY-SLIP-011 | No upstream test; check: Payroll Correction identity; Payroll Correction fields including amended_from |
| PAY-R-251 | H-PAY-SLIP-098, H-PAY-SLIP-099, H-PAY-SLIP-102, H-PAY-SLIP-103, H-PAY-SLIP-104 | Upstream scenarios: payroll correction; payroll correction with zero payment days |
| PAY-R-252 | H-PAY-SLIP-105, H-PAY-SLIP-106, H-PAY-SLIP-107, H-PAY-SLIP-387, H-PAY-SLIP-390 | Upstream scenarios: payroll correction; arrear calculation |
| PAY-R-301 | H-PAY-RUN-TAX-459, H-PAY-RUN-TAX-461, H-PAY-RUN-TAX-462, H-PAY-RUN-TAX-463, H-PAY-RUN-TAX-071, H-PAY-RUN-TAX-072, H-PAY-RUN-TAX-073, H-PAY-RUN-TAX-077, H-PAY-RUN-TAX-460 | No upstream test; check: Payroll Period lifecycle; Payroll Period · company |
| PAY-R-302 | H-PAY-RUN-TAX-406, H-PAY-RUN-TAX-408, H-PAY-RUN-TAX-411, H-PAY-RUN-TAX-062, H-PAY-RUN-TAX-414, H-PAY-RUN-TAX-416, H-PAY-RUN-TAX-409, H-PAY-RUN-TAX-413, H-PAY-RUN-TAX-417, H-PAY-RUN-TAX-064, H-PAY-RUN-TAX-412, H-PAY-RUN-TAX-501, H-PAY-RUN-TAX-502, H-PAY-RUN-TAX-503, H-PAY-RUN-TAX-504, H-PAY-RUN-TAX-419, H-PAY-RUN-TAX-420, H-PAY-RUN-TAX-421, H-PAY-RUN-TAX-422, H-PAY-RUN-TAX-540, H-PAY-RUN-TAX-407, H-PAY-RUN-TAX-063 | Upstream scenarios: zero tax below relief limit; tax calculated above relief limit |
| PAY-R-303 | H-PAY-SLIP-305, H-PAY-SLIP-306 | Upstream scenarios: variable tax component |
| PAY-R-304 | H-PAY-SLIP-272, H-PAY-RUN-TAX-075, H-PAY-RUN-TAX-076 | Upstream scenarios: tax period for mid month payroll period; tax in relieving month when tax depends on payment days |
| PAY-R-305 | H-PAY-SLIP-311, H-PAY-SLIP-313, H-PAY-SLIP-312, H-PAY-SLIP-314 | Upstream scenarios: tax for payroll period; income tax unchanged on submit with exempted additional deduction; salary slip generation against opening entries in ssa |
| PAY-R-306 | H-PAY-SLIP-315, H-PAY-SLIP-318, H-PAY-SLIP-317, H-PAY-SLIP-316 | Upstream scenarios: tax for payroll period; tax for recurring additional salary; consistent future earnings irrespective of payment days |
| PAY-R-307 | H-PAY-SLIP-320, H-PAY-SLIP-319, H-PAY-SLIP-321, H-PAY-SLIP-322 | Upstream scenarios: income tax breakup fields; income tax breakup when tax added via additional salary; tax for payroll period |
| PAY-R-308 | H-PAY-RUN-TAX-064, H-PAY-RUN-TAX-065, H-PAY-RUN-TAX-066, H-PAY-SLIP-324, H-PAY-RUN-TAX-069, H-PAY-SLIP-326, H-PAY-RUN-TAX-070, H-PAY-SLIP-327, H-PAY-RUN-TAX-068, H-PAY-RUN-TAX-067, H-PAY-SLIP-325 | Upstream scenarios: zero tax below relief limit; tax calculated above relief limit; shared boundaries do not tax the boundary twice |
| PAY-R-309 | H-PAY-SLIP-310, H-PAY-SLIP-307, H-PAY-SLIP-309 | Upstream scenarios: zero overwrite of tax component is kept; overwrite tax component; income tax breakup when tax added via additional salary |
| PAY-R-310 | H-PAY-SLIP-328, H-PAY-SLIP-329, H-PAY-SLIP-389 | Upstream scenarios: variable tax with zero remaining sub periods; tax in joining month when tax depends on payment days |
| PAY-R-311 | H-PAY-SLIP-308, H-PAY-SLIP-323, H-PAY-SLIP-328 | Upstream scenarios: zero overwrite of tax component is kept; overwrite tax component; income tax breakup when tax added via additional salary |
| PAY-R-312 | H-PAY-SLIP-330, H-PAY-SLIP-335, H-PAY-SLIP-336, H-PAY-SLIP-331, H-PAY-SLIP-332, H-PAY-SLIP-333, H-PAY-SLIP-334 | Upstream scenarios: income tax breakup fields; income tax breakup when tax added via additional salary; employer contribution not in taxable ctc |
| PAY-R-320 | H-PAY-RUN-TAX-321, H-PAY-RUN-TAX-323, H-PAY-RUN-TAX-324, H-PAY-RUN-TAX-366, H-PAY-RUN-TAX-367, H-PAY-RUN-TAX-368, H-PAY-RUN-TAX-045 | No upstream test; check: Employee Tax Exemption Category lifecycle; Employee Tax Exemption Category · max amount |
| PAY-R-321 | H-PAY-RUN-TAX-326, H-PAY-RUN-TAX-328, H-PAY-RUN-TAX-331, H-PAY-RUN-TAX-334, H-PAY-RUN-TAX-339, H-PAY-RUN-TAX-340, H-PAY-RUN-TAX-341, H-PAY-RUN-TAX-342, H-PAY-RUN-TAX-327, H-PAY-RUN-TAX-008, H-PAY-RUN-TAX-046, H-PAY-RUN-TAX-047, H-PAY-RUN-TAX-048 | Upstream scenarios: duplicate category in declaration; duplicate category in proof submission; duplicate entry for payroll period |
| PAY-R-322 | H-PAY-RUN-TAX-343, H-PAY-RUN-TAX-348, H-PAY-RUN-TAX-349, H-PAY-RUN-TAX-354, H-PAY-RUN-TAX-358, H-PAY-RUN-TAX-361, H-PAY-RUN-TAX-362, H-PAY-RUN-TAX-363, H-PAY-RUN-TAX-344, H-PAY-RUN-TAX-059, H-PAY-RUN-TAX-061, H-PAY-RUN-TAX-048, H-PAY-RUN-TAX-046, H-PAY-RUN-TAX-047 | Upstream scenarios: india hra exemption; duplicate category in declaration; duplicate category in proof submission |
| PAY-R-323 | H-PAY-RUN-TAX-049 | Upstream scenarios: exemption amount; india hra exemption; exemption amount lesser than category max |
| PAY-R-324 | H-PAY-RUN-TAX-314, H-PAY-RUN-TAX-315, H-PAY-RUN-TAX-316, H-PAY-RUN-TAX-317, H-PAY-RUN-TAX-318, H-PAY-RUN-TAX-313 | No upstream test; check: Employee Other Income · employee; Employee Other Income · payroll period |
| PAY-R-330 | H-REST-012, H-REST-013, H-REST-014, H-REST-018, H-REST-015, H-REST-016, H-PAY-RUN-TAX-053, H-REST-017, H-PAY-RUN-TAX-055, H-REST-024, H-REST-025, H-REST-007, H-REST-008, H-REST-128 | Upstream scenarios: india hra exemption; india hra exemption with multiple assignments; india hra exemption submitted by employee |
| PAY-R-331 | H-REST-019, H-REST-020, H-REST-021, H-REST-022, H-REST-194, H-REST-024, H-REST-193, H-REST-195 | Upstream scenarios: india hra exemption; duplicate entry for payroll period; duplicate category in declaration |
| PAY-R-340 | H-PAY-RUN-TAX-247, H-PAY-RUN-TAX-257, H-PAY-RUN-TAX-249, H-PAY-RUN-TAX-253, H-PAY-RUN-TAX-254, H-PAY-RUN-TAX-251, H-PAY-RUN-TAX-264, H-PAY-RUN-TAX-262, H-PAY-RUN-TAX-263, H-PAY-RUN-TAX-011, H-PAY-RUN-TAX-012, H-PAY-RUN-TAX-015, H-PAY-RUN-TAX-009, H-PAY-RUN-TAX-010, H-PAY-RUN-TAX-013, H-PAY-RUN-TAX-014, H-PAY-RUN-TAX-248, H-PAY-RUN-TAX-017, H-PAY-RUN-TAX-019, H-PAY-RUN-TAX-487 | No upstream test; check: Employee Benefit Application lifecycle; Employee Benefit Application · employee benefits |
| PAY-R-341 | H-PAY-RUN-TAX-265, H-PAY-RUN-TAX-270, H-PAY-RUN-TAX-272, H-PAY-RUN-TAX-267, H-PAY-RUN-TAX-271, H-PAY-RUN-TAX-274, H-PAY-RUN-TAX-277, H-PAY-RUN-TAX-278, H-PAY-RUN-TAX-019, H-PAY-RUN-TAX-018, H-PAY-RUN-TAX-023, H-PAY-RUN-TAX-020, H-PAY-RUN-TAX-031, H-PAY-RUN-TAX-032, H-PAY-RUN-TAX-033, H-PAY-RUN-TAX-022, H-PAY-RUN-TAX-024, H-PAY-RUN-TAX-025, H-PAY-RUN-TAX-266 | Upstream scenarios: employee benefits accruals in salary slip |
| PAY-R-342 | H-PAY-RUN-TAX-282, H-PAY-RUN-TAX-287, H-PAY-RUN-TAX-288, H-PAY-RUN-TAX-289, H-PAY-RUN-TAX-292, H-PAY-RUN-TAX-294, H-PAY-RUN-TAX-295, H-PAY-RUN-TAX-297, H-PAY-RUN-TAX-027, H-PAY-RUN-TAX-028, H-PAY-RUN-TAX-029, H-PAY-RUN-TAX-030, H-PAY-RUN-TAX-283 | Upstream scenarios: employee benefits accruals in salary slip |
| PAY-R-343 | H-PAY-RUN-TAX-303, H-PAY-RUN-TAX-304, H-PAY-RUN-TAX-305, H-PAY-RUN-TAX-309, H-PAY-RUN-TAX-311, H-PAY-RUN-TAX-008, H-PAY-RUN-TAX-035, H-PAY-RUN-TAX-036, H-PAY-RUN-TAX-302 | No upstream test; check: Employee Incentive · employee; Employee Incentive · incentive amount |
| PAY-R-344 | H-PAY-RUN-TAX-490, H-PAY-RUN-TAX-491, H-PAY-RUN-TAX-492, H-PAY-RUN-TAX-493, H-PAY-RUN-TAX-498, H-PAY-RUN-TAX-499, H-PAY-RUN-TAX-039, H-PAY-RUN-TAX-040, H-PAY-RUN-TAX-041, H-PAY-RUN-TAX-042, H-PAY-RUN-TAX-044, H-PAY-RUN-TAX-489 | No upstream test; check: Retention Bonus · company; Retention Bonus · employee |
| PAY-R-350 | H-PAY-RUN-TAX-396, H-PAY-RUN-TAX-397, H-PAY-RUN-TAX-398, H-PAY-RUN-TAX-399, H-PAY-RUN-TAX-400, H-PAY-RUN-TAX-401, H-PAY-RUN-TAX-403, H-PAY-RUN-TAX-404, H-PAY-RUN-TAX-405, H-PAY-RUN-TAX-394, H-PAY-RUN-TAX-081, H-PAY-RUN-TAX-082, H-PAY-RUN-TAX-395 | No upstream test; check: Gratuity Rule · calculate gratuity amount based on; Gratuity Rule · applicable earnings component |
| PAY-R-351 | H-PAY-RUN-TAX-374, H-PAY-RUN-TAX-376, H-PAY-RUN-TAX-378, H-PAY-RUN-TAX-386, H-PAY-RUN-TAX-388, H-PAY-RUN-TAX-389, H-PAY-RUN-TAX-390, H-PAY-RUN-TAX-371, H-PAY-RUN-TAX-085, H-PAY-RUN-TAX-086, H-PAY-RUN-TAX-087, H-PAY-RUN-TAX-088, H-PAY-RUN-TAX-089, H-PAY-RUN-TAX-090, H-PAY-RUN-TAX-091, H-PAY-RUN-TAX-092, H-PAY-RUN-TAX-093 | Upstream scenarios: gratuity based on current slab via additional salary; gratuity based on all previous slabs via payment entry; gratuity amount consistent irrespective of payment days |
| PAY-R-352 | H-PAY-RUN-TAX-095, H-PAY-RUN-TAX-096, H-PAY-RUN-TAX-097, H-PAY-RUN-TAX-094, H-PAY-RUN-TAX-098, H-PAY-RUN-TAX-099, H-PAY-RUN-TAX-617, H-PAY-RUN-TAX-542, H-REST-010, H-REST-011 | Upstream scenarios: gratuity based on current slab via additional salary; gratuity based on all previous slabs via payment entry; settle gratuity via fnf statement |
| PAY-R-355 | H-REST-198, H-REST-199, H-REST-097, H-REST-098, H-REST-099 | No upstream test; check: Match salary and loan company currencies; Limit salary deductions to term loans |
| PAY-R-360 | H-PAY-RUN-TAX-636, H-PAY-RUN-TAX-505, H-PAY-RUN-TAX-506, H-PAY-RUN-TAX-507, H-PAY-RUN-TAX-508, H-PAY-RUN-TAX-509, H-PAY-RUN-TAX-510, H-PAY-RUN-TAX-511, H-PAY-RUN-TAX-512 | No upstream test; check: Report rows are filtered by user permissions after the query; Accrued Earnings Report access |
| PAY-R-361 | H-PAY-RUN-TAX-221, H-PAY-RUN-TAX-639, H-PAY-RUN-TAX-224, H-PAY-RUN-TAX-222, H-PAY-RUN-TAX-223, H-PAY-RUN-TAX-227, H-PAY-RUN-TAX-642, H-PAY-RUN-TAX-577 | Upstream scenarios: employer contributions hidden by default; employer contributions shown with filter; component shared across parentfields |
| PAY-R-362 | H-PAY-RUN-TAX-196, H-PAY-RUN-TAX-197, H-PAY-RUN-TAX-198, H-PAY-RUN-TAX-199, H-PAY-RUN-TAX-632, H-PAY-RUN-TAX-633, H-PAY-RUN-TAX-200, H-PAY-RUN-TAX-201, H-PAY-RUN-TAX-202, H-PAY-RUN-TAX-204, H-PAY-RUN-TAX-205, H-PAY-RUN-TAX-206, H-PAY-RUN-TAX-211, H-PAY-RUN-TAX-566 | Upstream scenarios: employee joined after payroll period is excluded; employee relieved before payroll period is excluded; get report for all employees |
| PAY-R-363 | H-PAY-RUN-TAX-183, H-PAY-RUN-TAX-184, H-PAY-RUN-TAX-185, H-PAY-RUN-TAX-186, H-PAY-RUN-TAX-189, H-PAY-RUN-TAX-190, H-PAY-RUN-TAX-191, H-PAY-RUN-TAX-192 | Upstream scenarios: report needs read access to the employee; ctc validation; ctc summary cards |
| PAY-R-364 | H-PAY-RUN-TAX-174, H-PAY-RUN-TAX-175, H-PAY-RUN-TAX-176, H-PAY-RUN-TAX-178, H-PAY-RUN-TAX-179, H-PAY-RUN-TAX-180, H-PAY-RUN-TAX-213, H-PAY-RUN-TAX-214, H-REST-200, H-PAY-RUN-TAX-215, H-PAY-RUN-TAX-216, H-PAY-RUN-TAX-217, H-REST-202, H-PAY-RUN-TAX-218, H-PAY-RUN-TAX-219, H-REST-201, H-REST-159 | Upstream scenarios: report shows only permitted payroll; report; report shows only permitted salary slips |
