---
title: "Competitor parity: payroll, HR, manufacturing and accounting features"
description: "What documented competing products offer in payroll, HR, manufacturing and everyday accounting, and whether our specifications cover it."
sidebar:
  order: 6
---

[module: payroll and HR] Employment and payroll. [module: assets and projects] Registers and project work. [core] Use the [layer map](/product/layer-map/) for shared financial effects.

## How to read this page

This page lists features that earlier research documents in competing products, and compares each with our specifications. It covers the areas that the earlier comparison of the finance core did not: payroll and HR, manufacturing, bill-wise details, interest, cheques, cost centres, multi-currency, budgets, banking and reports.

The original comparison rests on four earlier research files: HR and payroll products, competitor teardown, user pain points, and payroll and labour law. [review S5-72] The review checked the current salary forms separately. The pain points file records difficulties rather than features, so it adds no rows. The backticked numbers are claim ids in those research files. Many claims have medium or low confidence and come from vendor pages, not from using the product.

Verdicts:

| Verdict | Meaning |
|---|---|
| Covered | A requirement or page section states the behaviour. It does not mean the behaviour is built, or that it is in the first release |
| Partly | Something is specified; the cell says what is missing |
| Not covered | No requirement or section was found |
| Deliberately different | We specify another behaviour on purpose; the cell cites where |

The payroll computation requirements are largely priority P2 in the [payroll statutory pack](/compliance/payroll-statutory/), and the [payroll and HR module](/modules/payroll-and-hr/) starts with records and register booking, adding verified computation by component and state [review S5-73]. The pack pages under compliance, and a few platform and AI pages, are cited where they hold the coverage.

Importance:

| Rating | Payroll and HR | Manufacturing and accounting |
|---|---|---|
| Table stakes | Documented in 10 or more products | Documented in at least three of TallyPrime, BUSY, Marg, Zoho Books and Vyapar |
| Differentiator | Documented in 3 to 9 products | Documented in two or more products, but not table stakes |
| Niche | Documented in 1 or 2 products | Documented in one product |

Table stakes (judgement) marks a statutory item that an Indian employer cannot do without, although the research names it in fewer products. The counts are of public evidence in this research, not of market use. A product missing from a row may still have the feature.

## Summary

| Area | Features | Covered | Partly | Not covered | Deliberately different |
|---|---|---|---|---|---|
| Payroll and HR: people and lifecycle | 26 | 14 | 6 | 6 | 0 |
| Payroll and HR: time and leave | 25 | 16 | 4 | 5 | 0 |
| Payroll and HR: pay calculation and close | 28 | 18 | 9 | 0 | 1 |
| Payroll and HR: statutory processing [review S5-76] | 27 | 9 | 14 | 3 | 1 |
| Payroll and HR: books and platform | 15 | 8 | 5 | 1 | 1 |
| Manufacturing | 1 | 1 | 0 | 0 | 0 |
| Bill-wise details and receivables | 7 | 6 | 1 | 0 | 0 |
| Interest calculation | 3 | 2 | 0 | 0 | 1 |
| Cheques and post-dated cheques | 3 | 2 | 1 | 0 | 0 |
| Cost centres and job costing | 4 | 4 | 0 | 0 | 0 |
| Multi-currency | 4 | 3 | 1 | 0 | 0 |
| Budgets and forecasts | 3 | 2 | 1 | 0 | 0 |
| Banking | 12 | 11 | 0 | 1 | 0 |
| Reports | 13 | 10 | 2 | 1 | 0 |
| Total [review S5-76] | 171 | 106 | 44 | 17 | 4 |

Of the 61 gaps [review S5-76] (partly or not covered), 4 are table stakes, 4 are table stakes by judgement, 12 are differentiators and 41 are niche.

[review S5-73] The original list ranked legal need first and then the effect on daily work. One further table stakes gap, the export formats, is small and appears further down.

1. Provident fund calculation and return file: table stakes; the pack describes coverage and a split month. Verify file layout and remaining computation cases [review S5-75].
2. ESI calculation and monthly files: table stakes; check remaining calculations and file layouts against the dated pack [review S5-75].
3. Professional tax by state and its statements: table stakes; no slabs, statements or forms specified.
4. Quarterly salary TDS return: table stakes by judgement; no annexures, file layout or validation.
5. Annual salary certificate: table stakes by judgement; only named in the statutory pack.
6. Statutory identifiers on the employee: table stakes by judgement; memberships are named but not listed or validated.
7. [review S5-73] Supplementary runs are now specified. Test concurrent retries of a bonus with a regular run. Apply the incremental entitlement once and reconcile cumulative tax, contributions and net payable.
8. Employee self-service: differentiator; access rules exist but no surface is specified.
9. Sandwich leave rule: differentiator; the specification says there is none.
10. Consolidated statements have a calculation model. Verify detailed output layouts [review S5-75].

The everyday accounting areas are in much better shape than payroll statutory outputs. Their gaps are mainly consolidated statements, export formats and small items such as a funds flow statement.

## Payroll and HR: people and lifecycle

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Employee record | Keka `14-004`; Zoho Payroll `14-047`; factoHR `14-119`; Spine HR `14-131`; TallyPrime `14-141`; BUSY `14-155` | Party with role employee, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| Configurable hiring to exit workflows | Keka `14-006` | HR-R-301 to HR-R-303, HR-R-310 to HR-R-314, HR-R-320 to HR-R-323, HR-R-240 to HR-R-245, HR-R-250 to HR-R-253, HR-R-260 to HR-R-265, [HR part 4](/domain-specs/hr-4/); approvals DOC-06, [Documents](/core/documents/) | Covered | Niche |
| Onboarding checklist | Keka `14-006`; greytHR `14-016`; factoHR `14-120` | HR-R-240, HR-R-241, [HR part 3](/domain-specs/hr-3/) | Covered | Differentiator |
| Preboarding: offer rollout, checks and documents before joining | Keka `14-007` | Offers HR-R-320 to HR-R-322 and documents HR-R-351, [HR part 4](/domain-specs/hr-4/). Missing: a pre-joining flow that the candidate completes | Partly | Niche |
| Offer and appointment letters | Keka `14-007`; RazorpayX Payroll `14-077`; Marg HrXpert `14-147` | HR-R-320 to HR-R-323, [HR part 4](/domain-specs/hr-4/) | Covered | Differentiator |
| Promotion letters | Marg HrXpert `14-147` | Promotion records HR-R-251. Missing: the letter (its print layout was not specified, see [HR part 3](/domain-specs/hr-3/)) | Partly | Niche |
| Background checks | Keka `14-007` | None in [HR part 4](/domain-specs/hr-4/) | Not covered | Niche |
| Candidate portal before joining | Keka `14-008` | Web application HR-R-310 only. Missing: a signed-in area for offered candidates | Not covered | Niche |
| Employee document collection and management | Keka `14-004`; greytHR `14-028` | HR-R-351, [HR part 4](/domain-specs/hr-4/) | Covered | Niche |
| Probation periods by category and confirmation workflow with reviewer tasks | greytHR `14-029` `14-028` | The specification records that probation and confirmation have no rules ([HR part 3](/domain-specs/hr-3/), open questions) | Not covered | Niche |
| Leave limits during probation | Kredily `14-114` | Waiting days after joining HR-R-035. Missing: a limit tied to probation status | Partly | Niche |
| Transfer, promotion and designation history | Keka `14-006`; Marg HrXpert `14-147`; Zoho Payroll `14-034` | HR-R-251 to HR-R-253, [HR part 3](/domain-specs/hr-3/) | Covered | Differentiator |
| Exit workflow and clearance | Keka `14-006`; greytHR `14-016` | HR-R-243, HR-R-260, [HR part 3](/domain-specs/hr-3/) | Covered | Niche |
| Cancelling an approved exit, with a notification | Keka `14-009` | Separation checklist can be cancelled (HR-R-240). Missing: a named exit-cancelled state and event | Partly | Niche |
| Rehire of a former employee | Zoho Payroll `14-049` | The specification records that rehire has no rules ([HR part 3](/domain-specs/hr-3/), open questions) | Not covered | Niche |
| Full and final settlement statement | greytHR `14-013`; RazorpayX Payroll `14-077`; Pocket HRMS `14-108`; Saral PayPack `14-125` | HR-R-260 to HR-R-265; [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| Exit amounts split into payable and receivable | Zoho Payroll `14-048` | HR-R-262 and the settlement of open items, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Niche |
| Several legal entities, with registrations per company | Keka `14-002`; HROne `14-099`; Frappe HR `14-162` | MOD-PAY-R-020, PST-01, [Payroll statutory pack](/compliance/payroll-statutory/) | Covered | Differentiator |
| Multi-branch operation | BUSY `14-152` | Branch and establishment on records and events, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Niche |
| Pay groups with separate runs or schedules | Keka `14-003`; Zoho Payroll `14-044` | Run filters by frequency, branch, department, designation and grade, PAY-R-201, PAY-R-204. Missing: a named, saved pay group with its own calendar | Partly | Niche |
| Custom employee fields | Zoho Payroll `14-047` | Custom fields, [Configuration model](/core/configuration-model/) | Covered | Niche |
| PAN, UAN, PF, ESI and PRAN identifiers and PF KYC view | greytHR `14-026`; Zoho Payroll `14-047`; RazorpayX Payroll `14-082`; TallyPrime `14-141`; Frappe HR `14-159` | [Payroll and HR module](/modules/payroll-and-hr/) adds statutory memberships to the party. PAN and PF account come from India setup, listed in [Payroll part 5](/domain-specs/payroll-5/). Missing: named UAN, ESI and PRAN fields, their validation and a KYC view | Partly | Table stakes (judgement) |
| Aadhaar number field | TallyPrime `14-141` | No Aadhaar field in the payroll or HR requirements | Not covered | Niche |
| Report of employees with missing identifiers | TallyPrime `14-142`; Frappe HR `14-159` | No requirement | Not covered | Niche |
| Bank account and IFSC (MICR where India applies), with correction before paying again | Zoho Payroll `14-054`; Frappe HR `14-181` | HR-R-232, PAY-R-364; reversal of a failed line J106, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Niche |
| Performance appraisal and hiring (users ask for more of it) | Keka `14-195` | HR-R-301 to HR-R-303, HR-R-310 to HR-R-314, HR-R-320 to HR-R-323, HR-R-330 to HR-R-333, [HR part 4](/domain-specs/hr-4/) | Covered | Niche |

## Payroll and HR: time and leave

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Attendance and time tracking | Keka `14-011`; greytHR `14-015`; Zoho Payroll `14-064`; Zoho People `14-072`; RazorpayX Payroll `14-077`; Darwinbox `14-098`; HROne `14-099`; Pocket HRMS `14-104`; Kredily `14-113`; factoHR `14-116`; sumHR `14-123`; Saral PayPack `14-125`; Spine HR `14-132`; TallyPrime `14-133`; Marg HrXpert `14-148`; BUSY `14-153`; Frappe HR `14-171` | HR-R-110 to HR-R-115, HR-R-120 to HR-R-126, HR-R-130 to HR-R-136, [HR part 2](/domain-specs/hr-2/) | Covered | Table stakes |
| Shifts that vary by role, site and team, and rotating shifts | Keka `14-005`; greytHR `14-015`; Darwinbox `14-098`; sumHR `14-123`; Marg HrXpert `14-148`; Frappe HR `14-171` | HR-R-101 to HR-R-106 | Covered | Differentiator |
| Roster management | Zoho People `14-072`; Marg HrXpert `14-148` | HR-R-106 to HR-R-108 | Covered | Niche |
| Weekly off rules and working-hour calculation | greytHR `14-015`; HROne `14-102`; Frappe HR `14-171` | HR-R-001 to HR-R-004, HR-R-122, HR-R-123 | Covered | Differentiator |
| Timesheets | Zoho People `14-072` | AST-R-146 to AST-R-155, [Assets and projects](/modules/assets-and-projects/); hourly pay PAY-R-108 | Covered | Niche |
| Biometric device input, including sync from several sites | Pocket HRMS `14-104`; Kredily `14-113`; sumHR `14-123`; Marg HrXpert `14-146`; Frappe HR `14-177` | Punches from a device account, HR-R-110, HR-R-111 | Covered | Differentiator |
| Mobile access for staff (attendance, leave, payslips, approvals) | Zoho Payroll `14-038`; Pocket HRMS `14-104` `14-110` | A mobile punch setting in [HR part 2](/domain-specs/hr-2/); web and mobile apps in [API design](/ai/api-design/). Missing: the list of employee tasks on a phone | Partly | Niche |
| GPS tagging and geofencing | HROne `14-099`; Kredily `14-113`; Pocket HRMS `14-103`; factoHR `14-116`; sumHR `14-123` | Coordinates and radius check, HR-R-115 | Covered | Differentiator |
| Selfie and face checks | HROne `14-099`; Kredily `14-113`; factoHR `14-116` | No requirement | Not covered | Differentiator |
| Automatic clock-in | Kredily `14-113` | No requirement | Not covered | Niche |
| Offline attendance capture | HROne `14-099` | Offline work is specified for counter billing and capture, not punches | Not covered | Niche |
| Attendance import from a spreadsheet | Marg HrXpert `14-148` | Bulk marking HR-R-133. Missing: a file import with mapping and an error list | Partly | Niche |
| Correction of missed or wrong punches | Zoho Payroll `14-064`; Zoho People `14-073`; Pocket HRMS `14-109` | HR-R-134 to HR-R-136 | Covered | Differentiator |
| Attendance and loss of pay feeding payroll, on an aligned cycle | Keka `14-011`; Zoho Payroll `14-050` `14-065`; RazorpayX Payroll `14-080`; HROne `14-102`; Spine HR `14-132`; Marg HrXpert `14-148` | PAY-R-115 to PAY-R-119, PAY-R-207, PAY-R-250 | Covered | Differentiator |
| Leave applications, balances and self-service requests | Keka `14-011`; greytHR `14-014`; Zoho Payroll `14-063` `14-070`; Zoho People `14-075`; RazorpayX Payroll `14-077`; Darwinbox `14-098`; HROne `14-101`; Pocket HRMS `14-103`; Kredily `14-114`; factoHR `14-118`; sumHR `14-123`; Saral PayPack `14-125`; Spine HR `14-132`; TallyPrime `14-143`; BUSY `14-153`; Frappe HR `14-169`; Odoo India `14-185` | HR-R-010 to HR-R-048, HR-R-050 to HR-R-053, [HR](/domain-specs/hr/) | Covered | Table stakes |
| Accrual, grants and year-end processing | greytHR `14-014`; Pocket HRMS `14-105`; Frappe HR `14-178` | HR-R-013 to HR-R-029, HR-R-047 | Covered | Differentiator |
| Carry-forward with cap and expiry | greytHR `14-014`; Zoho Payroll `14-063`; HROne `14-101`; Pocket HRMS `14-105`; Kredily `14-114`; Frappe HR `14-169` | HR-R-023, HR-R-024, HR-R-048 | Covered | Differentiator |
| Leave encashment, through salary or a separate payment | greytHR `14-014`; Zoho Payroll `14-063`; HROne `14-101`; Pocket HRMS `14-105`; Kredily `14-114`; TallyPrime `14-143`; Frappe HR `14-173` | HR-R-060 to HR-R-065 | Covered | Differentiator |
| Sandwich leave rule | Zoho People `14-075`; Kredily `14-114`; factoHR `14-118`; Odoo India `14-185` | No sandwich rule: holidays are included or excluded by leave type, and which rules decide sandwich leave is an open question ([HR](/domain-specs/hr/)) | Not covered | Differentiator |
| Automatic reversal of sandwich absences | Zoho People `14-075` | Follows from the missing sandwich rule | Not covered | Niche |
| Optional holidays | Odoo India `14-185` | HR-R-035 | Covered | Niche |
| Compensatory leave for holiday work | HROne `14-102`; factoHR `14-118`; Frappe HR `14-178` | HR-R-044, HR-R-045 | Covered | Differentiator |
| Holiday lists by location or individual | Zoho Payroll `14-062`; factoHR `14-118`; Frappe HR `14-172` | Calendar assignment to a company or employee, HR-R-001 to HR-R-003. Missing: assignment by location | Partly | Differentiator |
| Overtime, paid through salary | HROne `14-102`; Marg HrXpert `14-148`; Frappe HR `14-179` | HR-R-140 to HR-R-144, PAY-R-220 to PAY-R-223. The specification notes that no weekly test or statutory minimum rate is enforced ([HR part 2](/domain-specs/hr-2/)) | Partly | Differentiator |
| Choice of working days, holidays counted or not, and loss of pay | greytHR `14-020`; Zoho Payroll `14-050` `14-052`; RazorpayX Payroll `14-090`; Kredily `14-114`; Frappe HR `14-170` `14-183` | PAY-R-113 to PAY-R-119 | Covered | Differentiator |

## Payroll and HR: pay calculation and close

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Payroll processing | Keka `14-003`; greytHR `14-016`; Zoho Payroll `14-071`; RazorpayX Payroll `14-076`; Darwinbox `14-098`; HROne `14-099`; Kredily `14-115`; factoHR `14-119`; sumHR `14-123`; Saral PayPack `14-128`; Spine HR `14-129`; Marg HrXpert `14-148`; BUSY `14-152`; TallyPrime `06-085`; Zoho Books `06-009`; ProfitBooks `06-048` | PAY-R-101 to PAY-R-108, PAY-R-110 to PAY-R-119, PAY-R-130 to PAY-R-138, PAY-R-140 to PAY-R-146, PAY-R-150 to PAY-R-153, PAY-R-160 to PAY-R-163, PAY-R-201 to PAY-R-222; [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Table stakes |
| Multiple salary structures by group | RazorpayX Payroll `14-087` | PAY-R-010 to PAY-R-012, PAY-R-015 to PAY-R-022 | Covered | Niche |
| Annual cost to company with monthly components | Zoho Payroll `14-068` | PAY-R-018 to PAY-R-020, PAY-R-363 | Covered | Niche |
| Warning when components do not add up to cost to company | Zoho Payroll `14-069` | PAY-R-019 requires the achieved figure to be shown. Missing: a check of an assignment against its agreed annual figure | Partly | Niche |
| Predefined components, formulas and employer contribution components | Zoho Payroll `14-068`; BUSY `14-149` `14-151`; Frappe HR `14-165` | PAY-R-001 to PAY-R-006, PAY-R-130 to PAY-R-135 | Covered | Differentiator |
| Monthly, daily and production-based salary modes | BUSY `14-154` | Daily frequency (PAY-R-201) and hourly timesheet pay (PAY-R-108). Missing: pay by quantity produced | Partly | Niche |
| Proration by payment days | Frappe HR `14-168` | PAY-R-137, PAY-R-138 | Covered | Niche |
| Variable, performance and one-off pay | RazorpayX Payroll `14-089`; Frappe HR `14-175` | PAY-R-030 to PAY-R-032, PAY-R-343 | Covered | Niche |
| Salary revision and designation history | Zoho Payroll `14-034`; factoHR `14-117` | Dated assignments PAY-R-015, PAY-R-016; promotion HR-R-251 | Covered | Niche |
| Arrears from backdated revisions | greytHR `14-013`; Zoho Payroll `14-053`; factoHR `14-117`; Spine HR `14-129`; Frappe HR `14-167` `14-180` | PAY-R-240 to PAY-R-242 | Covered | Differentiator |
| Arrears processed in batches | greytHR `14-019` | PAY-R-240 is one record per employee. Missing: a batch run with per-employee detail | Partly | Niche |
| Loans with instalments deducted from salary | greytHR `14-013` `14-027`; Zoho Payroll `14-059`; Pocket HRMS `14-106`; Spine HR `14-129` | PAY-R-145, PAY-R-146, PAY-R-355 assume a lending module; [Payroll and HR module](/modules/payroll-and-hr/) uses the core loan record. Confirm the remaining rescheduling workflow [review S5-73] | Partly | Differentiator |
| Pausing a loan instalment | Zoho Payroll `14-059` | An on or off setting per employee or advance, [Payroll and HR module](/modules/payroll-and-hr/). Missing: skip a chosen month and reschedule | Partly | Niche |
| Salary advances and their recovery | Spine HR `14-129`; Zoho Books `06-141` | HR-R-201 to HR-R-207 | Covered | Niche |
| Expense reimbursement through the current or a later pay run | greytHR `14-013`; Zoho Payroll `14-036` `14-067`; RazorpayX Payroll `14-076`; sumHR `14-123`; Saral PayPack `14-125`; Xero (US) `06-295`; Business Central `06-333` | HR-R-210 to HR-R-219; claims in the register, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| Flexible benefit plan with live tax effect | greytHR `14-013`; RazorpayX Payroll `14-087` `14-091` | PAY-R-340 to PAY-R-342, PAY-R-436 to PAY-R-439 | Covered | Niche |
| Bonus | greytHR `14-018`; Zoho Payroll `14-071`; Pocket HRMS `14-108`; Frappe HR `14-175` | Incentive and retention bonus PAY-R-343, PAY-R-344; statutory limits from the pack and PST-10. Missing: the statutory bonus calculation | Partly | Differentiator |
| Gratuity | Pocket HRMS `14-108`; TallyPrime `06-375` | PAY-R-350 to PAY-R-352; MOD-PAY-R-015 | Covered | Niche |
| Supplementary and off-cycle runs, including differences while the regular run stays locked | greytHR `14-023`; Zoho Payroll `14-071`; RazorpayX Payroll `14-076` | Later changes use arrears and corrections (PAY-R-240, PAY-R-250). The module keeps one live regular slip per employee and period and allows a typed off-cycle or supplementary slip for the same period alongside it ([Payroll and HR module](/modules/payroll-and-hr/), adoption of PAY-R-104) [decision SWEEP-PAY-1] | Covered | Differentiator |
| Approval workflows with several approvers or criteria | Zoho Payroll `14-043`; RazorpayX Payroll `14-088`; Darwinbox `14-097`; Pocket HRMS `14-110` | DOC-06 decision tables, [Documents](/core/documents/) | Covered | Differentiator |
| Hold or skip pay and resume later | Zoho Payroll `14-055`; RazorpayX Payroll `14-078` | PAY-R-230 to PAY-R-232 | Covered | Niche |
| Payroll and record locking | greytHR `14-022`; Zoho Payroll `14-045` | Posted slips are never recalculated, MOD-PAY-R-013 | Deliberately different | Niche |
| Selective payslip release | greytHR `14-022` | Bulk email of chosen slips, PAY-R-163. Missing: a release state that controls what the employee can see | Partly | Niche |
| Payslips | greytHR `14-013`; Zoho Payroll `14-037`; RazorpayX Payroll `14-092`; Darwinbox `14-097`; Pocket HRMS `14-106`; Kredily `14-112`; Saral PayPack `14-125`; Spine HR `14-129`; TallyPrime `14-144`; BUSY `14-153`; Frappe HR `14-167` | PAY-R-101 to PAY-R-108, PAY-R-110 to PAY-R-119, PAY-R-130 to PAY-R-138, PAY-R-140 to PAY-R-146, PAY-R-150 to PAY-R-153, PAY-R-160 to PAY-R-163; delivery PAY-R-163 | Covered | Table stakes |
| Bank transfer, NEFT and bank payment file | greytHR `14-013`; Zoho Payroll `14-035`; RazorpayX Payroll `14-094`; Kredily `14-111` `14-112` | Payment proposal [Payroll and HR module](/modules/payroll-and-hr/); bulk file and bank API, [Purchases and payables](/workflows/purchases-and-payables/); PAY-R-364 | Covered | Differentiator |
| Offline cheque recording for salary | Zoho Payroll `14-035` | PAY-R-219 and the cheque registers BNK-08 | Covered | Niche |
| Payment advice report | TallyPrime `14-144` | Bank remittance and transfer reports, PAY-R-364. Missing: a signed advice layout for the bank | Partly | Niche |
| Payroll for more than one country | Darwinbox `14-098` | Slips in another currency (PAY-R-203); rule packs per country, [Pack architecture](/compliance/pack-architecture/). Missing: payroll rules for countries other than India | Partly | Niche |

## Payroll and HR: statutory processing

Covered in this table means a requirement states the behaviour. Where only a P2 pack requirement names a calculation or file, the verdict is Partly.

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| PF calculation for employee and employer, with EPS detail | Keka `14-001`; greytHR `14-024`; Zoho Payroll `14-033`; RazorpayX Payroll `14-079`; Pocket HRMS `14-106`; Kredily `14-112`; Saral PayPack `14-127`; Spine HR `14-130`; TallyPrime `14-133`; Frappe HR `14-159`; Odoo India `14-184` | PST-06, [Payroll statutory pack](/compliance/payroll-statutory/). Check the pack’s dated wage bases and remaining calculations separately [review S5-75]. [Payroll part 5](/domain-specs/payroll-5/) notes the source rules have none | Partly | Table stakes |
| PF return file (ECR), including arrear returns | Keka `14-001` `03-136`; greytHR `03-135`; Saral PayPack `14-127`; TallyPrime `14-134` `03-139`; Frappe HR `14-159` | PST-11 and the table in [Payroll statutory pack](/compliance/payroll-statutory/). Missing: file layout, arrear return and checks before export | Partly | Table stakes (judgement) |
| Non-contribution days in the PF return | TallyPrime `14-134` | No requirement | Not covered | Niche |
| PF report export | Odoo India `14-184` | Component totals and register PAY-R-361. Missing: a PF report by month | Partly | Niche |
| Voluntary PF as percentage or fixed amount | Zoho Payroll `14-061` | A component can carry it (PAY-R-005). Missing: the statutory rules for voluntary contributions | Partly | Niche |
| Stopping payroll close on a PF mismatch | RazorpayX Payroll `14-084` | Zero-difference reconciliation and challan match, MOD-PAY-R-007, PST-01. A PF mismatch found before the run posts is to be a check at level ask for a reason, not a refusal; the entity may raise it. An override is recorded and shown on the exception list [decision SWEEP-PLT-4]. Missing: that check before the run posts | Partly | Niche |
| ESI calculation | Keka `14-001`; greytHR `14-017`; RazorpayX Payroll `14-079`; Pocket HRMS `14-107`; Kredily `14-112`; Saral PayPack `14-126`; Spine HR `14-130`; TallyPrime `14-133`; Frappe HR `14-157`; Odoo India `14-186` | PST-07, [Payroll statutory pack](/compliance/payroll-statutory/). Verify detailed calculations and effective coverage against the pack [review S5-75] | Partly | Table stakes |
| ESI coverage kept to the end of the contribution period | RazorpayX Payroll `14-086` | PST-07 names contribution and benefit periods | Covered | Niche |
| ESI monthly statement, register, upload file and half-yearly form | greytHR `14-017`; Saral PayPack `14-126`; TallyPrime `14-135`; Frappe HR `14-161`; Odoo India `14-186` `14-187` | PST-11. Missing: layouts | Partly | Differentiator |
| Several ESI codes | Saral PayPack `14-126` | Liability per registration, PST-01 | Covered | Niche |
| Professional tax by state | Keka `14-011`; greytHR `14-024`; Zoho Payroll `14-053`; RazorpayX Payroll `14-079`; Pocket HRMS `14-107`; Kredily `14-112`; factoHR `14-121`; Saral PayPack `14-127`; Spine HR `14-130`; TallyPrime `14-136`; Frappe HR `14-156` | PST-09. Missing: slab rules per state; several states are unverified, [Payroll statutory pack](/compliance/payroll-statutory/) | Partly | Table stakes |
| PT statements and return forms | Zoho Payroll `14-053`; factoHR `14-121`; TallyPrime `14-136` | PST-09, PST-11. Missing: state statements and forms | Partly | Differentiator |
| Labour welfare fund calculation and report | greytHR `14-024`; Pocket HRMS `14-107`; Saral PayPack `14-127`; Frappe HR `14-158`; Odoo India `14-186` | PST-09. Missing: state rules and the report | Partly | Differentiator |
| State rules chosen from the employment state | Frappe HR `14-176` | Location selects the law, [Payroll and HR module](/modules/payroll-and-hr/) and [Payroll statutory pack](/compliance/payroll-statutory/) | Covered | Niche |
| Wage definition classification and add-back guidance | greytHR `14-031`; Zoho Payroll `14-051` | PST-05 | Covered | Niche |
| Salary TDS | Keka `14-011`; greytHR `14-024`; Zoho Payroll `14-060`; RazorpayX Payroll `14-079`; Pocket HRMS `14-107`; Kredily `14-112`; Spine HR `14-130` | PAY-R-301 to PAY-R-312, PAY-R-424 to PAY-R-447; MOD-PAY-R-011 | Covered | Table stakes (judgement) |
| Tax regime per employee | Zoho Payroll `14-057`; TallyPrime `14-133` `14-140`; Frappe HR `14-160` | PST-08; slabs in the pack, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| Comparing the two tax regimes | Frappe HR `14-160` | No requirement | Not covered | Niche |
| Investment declarations and proof workflow | Zoho Payroll `14-038` `14-058`; Pocket HRMS `14-107`; RazorpayX Payroll `14-081` | PAY-R-320 to PAY-R-324, PAY-R-330 to PAY-R-331 | Covered | Differentiator |
| TDS challan record | Zoho Payroll `14-053`; Odoo India `14-186` | Statutory settlement J107, [Payroll and HR module](/modules/payroll-and-hr/); PST-01 | Covered | Niche |
| Check of challans against TRACES before filing | Frappe HR `14-164` | Tax-credit statement reconciliation in [Reporting](/workflows/reporting/). Missing: a salary challan check before the return | Partly | Niche |
| Quarterly salary TDS return (24Q, now Form 138) and FVU validation | greytHR `14-018`; RazorpayX Payroll `14-081`; Saral PayPack `14-127`; TallyPrime `14-137`; Frappe HR `14-163`; Zoho Payroll `14-060`; Odoo India `14-186` | A quarterly statement in [Payroll statutory pack](/compliance/payroll-statutory/); WHT-07, PST-11. Missing: salary annexures, file layout and validation | Partly | Table stakes (judgement) |
| Annual salary certificate (Form 16, now Form 130) | greytHR `14-018`; RazorpayX Payroll `14-081`; TallyPrime `14-138`; Zoho Payroll `14-038` `14-053` | Annual certificate named in [Payroll statutory pack](/compliance/payroll-statutory/). Missing: contents, parts, signer and issue | Partly | Table stakes (judgement) |
| Perquisite statement (legacy Form 12BA, current routes below [review S5-72]) | Zoho Payroll `14-060`; TallyPrime `14-139` | Perquisite valuation is a pack parameter, [Payroll and HR module](/modules/payroll-and-hr/). Missing: the statement | Partly | Niche |
| Clearing earlier validation when a return is regenerated | Frappe HR `14-163` | No requirement | Not covered | Niche |
| Vendor filing of returns or portal payment as a service | greytHR `14-024`; RazorpayX Payroll `14-079` `03-137` | Dues and files only. Professional filing services are out of [scope](/start/scope-and-non-goals/) [review S5-76] | Deliberately different | Niche |
| Automatic updates for rule changes | Keka `14-002`; greytHR `14-024`; Pocket HRMS `14-107` | Dated rule packs, MOD-PAY-R-012, [Pack architecture](/compliance/pack-architecture/) | Covered | Differentiator |

## Payroll and HR: books and platform

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Payroll journal into the books, on a cash or accrual basis | greytHR `14-013` `14-030`; Zoho Payroll `14-039` `14-046` `03-134`; Zoho Books `06-142`; Darwinbox `14-096`; Frappe HR `14-166` | One register event, J104 and J105, [Payroll and HR module](/modules/payroll-and-hr/); cash-basis view DIM-05 | Covered | Differentiator |
| Mapping of expense and liability accounts | Zoho Payroll `14-046` | Component accounts by role, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Niche |
| Bank settlement entry for net pay | Frappe HR `14-166` | J106, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Niche |
| Salary cost by cost centre, including percentage split | Darwinbox `14-096`; Frappe HR `14-174` | PAY-R-213, DIM-02 | Covered | Niche |
| Payroll variance report | Darwinbox `14-096` | Report engine has variance columns, [Reporting](/workflows/reporting/). Missing: a period-on-period payroll variance by employee | Partly | Niche |
| Export to Tally, Excel, SAP or Oracle | greytHR `14-030`; HROne `14-100`; sumHR `14-124` | Tally two-way exchange INT-08 and spreadsheet output, [Integrations](/platform/integrations/). Missing: SAP and Oracle connectors | Partly | Differentiator |
| Transfer with the vendor’s own people, books or payroll products | Zoho Payroll `14-039` `14-050` | One system with one employee record, MOD-PAY-R-008 | Deliberately different | Niche |
| File pickup over SFTP | greytHR `14-021` | No requirement | Not covered | Niche |
| Audit trail and role-based access | Keka `14-002`; RazorpayX Payroll `14-088`; greytHR `14-245` | MOD-PAY-R-016, PAY-R-360, REP-09 and posted-record rules in [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| Employee self-service: profile, payslips, tax to date, loans | Zoho Payroll `14-034`; Pocket HRMS `14-106`; Spine HR `14-131` | Own-record access (PAY-R-162, PAY-R-360) and claim and leave requests. Missing: a self-service surface with tax to date and loan balance | Partly | Differentiator |
| AI assistant for salary, tax and claim questions | Zoho Payroll `14-036` `14-066`; Darwinbox `14-097`; Kredily `14-115` | payroll.slip.explain and MCP operations, [Payroll and HR module](/modules/payroll-and-hr/) | Covered | Differentiator |
| MCP connector to outside assistants | Keka `14-243`; greytHR `14-244` | MCP operations in [Payroll and HR module](/modules/payroll-and-hr/); [MCP server](/ai/mcp-server/) | Covered | Niche |
| Slack or WhatsApp for payslips, leave and notices | RazorpayX Payroll `14-092`; Pocket HRMS `14-109` | WhatsApp and email delivery INT-10 names invoices and reminders; payslips go by email (PAY-R-163). Missing: payslips and leave over chat tools | Partly | Niche |
| API with paging and limits, webhooks and retries | Keka `14-010` `14-009`; Zoho People `14-074`; Zoho Payroll `14-041` `14-042`; Frappe HR `14-177` | [API design](/ai/api-design/) | Covered | Differentiator |
| Integrations marketplace | Keka `14-012` | Extensions in [Configuration model](/core/configuration-model/). Missing: a marketplace | Partly | Niche |

## Manufacturing

The research holds almost nothing about manufacturing features of competing products. This table is not a comparison of manufacturing capability.

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| A manufacturing plan or edition (contents and terms not verified) | Vyapar `06-268` | [Manufacturing module](/modules/manufacturing/), MFG-R-001 to MFG-R-114. Coverage is at module level only, because the claim names no function | Covered | Niche |

## Bill-wise details and receivables

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Bill-wise outstanding for receivables and payables | BUSY `06-031` `06-266`; TallyPrime `06-084`; Marg Books `06-027`; Marg ERP `06-103`; Vyapar `06-124`; Zoho Books `06-343` | OPN-01, RPT-R-270; [Open items](/core/open-items/), [Books and registers](/reports/books-and-registers/) | Covered | Table stakes |
| Receipts and payments against bills, partial, advance or on account | myBillBook `06-345`; ERPNext `06-340` | OPN-02, OPN-04, [Open items](/core/open-items/) | Covered | Differentiator |
| Ageing, with filters, grouping and monthly buckets | TallyPrime `06-084`; Zoho Books `06-383` `06-384`; RealBooks `06-044`; Giddh `06-163`; ERPNext `06-339`; ProfitBooks `06-167`; Refrens `06-170` | RPT-R-273, RPT-R-274, OPN-05. Monthly buckets are set as user-defined buckets. RPT-R-271 keeps unallocated money visible, which users ask about (`07-044`) | Covered | Differentiator |
| Payment reminders and reminder letters | TallyPrime `06-084`; BUSY `06-030`; Marg ERP `06-107`; Marg Books `06-326`; Vyapar `06-121`; ProfitBooks `06-047`; Giddh `06-348`; Khatabook `06-156`; Zoho Books `06-012` | SAL-07, reminder notices in [Open items](/core/open-items/) | Covered | Table stakes |
| Ledger and statement sharing with the customer | BUSY `06-266` `06-328` | RPT-R-260, RPT-R-262; [Books and registers](/reports/books-and-registers/) | Covered | Niche |
| Small-enterprise status and payable ageing for MSME bills | TallyPrime `06-314` `06-320`; BUSY `06-265` `06-115`; Zoho Books `06-099` | RPT-R-290 to RPT-R-292, [Books and registers](/reports/books-and-registers/) | Covered | Differentiator |
| Spotting customers who pay short or late | Zoho Books `06-369` | Collections worklist OPN-05 and behaviour-adjusted cash forecast, [Budgets](/workflows/budgets-and-forecasts/). Missing: a flag for habitual short payment | Partly | Niche |

## Interest calculation

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Overdue interest on receivables | TallyPrime `06-084`; Marg ERP `06-103` | RPT-R-280, OPN-06; rate by bill, party or group, on bills or running balance, [Books and registers](/reports/books-and-registers/) | Covered | Differentiator |
| Automatic posting of calculated interest | BUSY `06-114` | The report posts nothing; a charge is a debit note with tax decided by the tax engine, RPT-R-281, [Sales and receivables](/workflows/sales-and-receivables/) | Deliberately different | Niche |
| Interest as a plan feature, method not stated | RealBooks `06-040` | Overdue interest RPT-R-280, loan and deposit accruals in [Loans and capital](/workflows/loans-and-capital/) | Covered | Niche |

## Cheques and post-dated cheques

No claim documents cheque printing in any product. See the last section.

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Post-dated cheques | BUSY `06-030`; Marg Books `06-028`; Marg ERP `06-103` | BNK-08, postings J074 and J075, [Banking and cash](/workflows/banking-and-cash/) | Covered | Differentiator |
| Cheque as a payment mode on receipts | myBillBook `06-346` | Received and cleared postings J071 to J073, BNK-08 | Covered | Niche |
| Change history for instrument number, instrument date, bank date and UPI reference | TallyPrime `06-074` | Bank clearance is its own audited record, [Ledger kernel](/core/ledger-kernel/); corrections to posted vouchers keep history. Missing: a named report of instrument changes | Partly | Niche |

## Cost centres and job costing

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Cost centres on accounts and transactions | BUSY `06-150`; RealBooks `06-044`; ERPNext `06-198` `06-338` | DIM-01, DIM-02; required-by-account rules, [Dimensions and books](/core/dimensions-and-books/) | Covered | Differentiator |
| Automatic allocation of income and expense across cost centres | TallyPrime `06-090` | Derivation, split and allocation rules, DIM-02, DIM-03 | Covered | Niche |
| Job costing: project revenue and direct and indirect cost | TallyPrime `06-388`; ProfitBooks `06-167` | Project dimension DIM-01; AST-R requirements and [Assets and projects](/modules/assets-and-projects/) | Covered | Differentiator |
| Project budgets, task assignment and client billing | Zoho Books `06-324` | Project costing and billing, [Assets and projects](/modules/assets-and-projects/) | Covered | Niche |

## Multi-currency

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Foreign-currency quotations, orders, bills and payments | TallyPrime `06-082`; BUSY `06-031`; Marg ERP `06-025`; Zoho Books `06-014`; ProfitBooks `06-048`; Giddh `06-161`; Swipe `06-293`; Vyapar `06-121` | DIM-06, currency rules in [Dimensions and books](/core/dimensions-and-books/) | Covered | Table stakes |
| Exchange rate automation | Business Central `06-333` | Rate table and external provider, [Dimensions and books](/core/dimensions-and-books/) | Covered | Niche |
| Multi-currency accounting, revaluation and settlement in general ledger products | ERPNext `06-198`; Odoo India `06-192`; Xero (US) `06-295` | DIM-06, revaluation run and realised differences, [Dimensions and books](/core/dimensions-and-books/), [Open items](/core/open-items/) | Covered | Differentiator |
| Consolidation across currencies, fiscal years, charts and part ownership | Business Central `06-337` | Group, ownership and translation rates in [Organisation model](/core/organisation-model/) and [Dimensions and books](/core/dimensions-and-books/). [Consolidation](/multi-entity/consolidation/) covers interim closes, group chart and ownership. Check statement layouts against [Financial statements](/reports/financial-statements/) [review S5-75] | Partly | Niche |

## Budgets and forecasts

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Budgets with variance against actuals | TallyPrime `06-089`; Zoho Books `06-015`; Odoo India `06-192`; ERPNext `06-198`; Business Central `06-334` | BUD-01, BUD-02, [Budgets](/workflows/budgets-and-forecasts/) | Covered | Differentiator |
| Suggested budgets | Xero (US) `06-295` | Copy of last year with a change, seasonality and driver lines, [Budgets](/workflows/budgets-and-forecasts/). Missing: suggestions made by the system | Partly | Niche |
| Cash flow forecast | Zoho Books `06-015`; Xero (US) `06-060`; Business Central `06-334` | BNK-09, BUD-04 | Covered | Differentiator |

## Banking

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Bank reconciliation | Zoho Books `06-012`; BUSY `06-114`; Marg ERP `06-103` `06-108`; Marg Books `06-028`; Vyapar `06-124`; RealBooks `06-044`; Business Central `06-335` | BNK-02, BNK-04, [Banking and cash](/workflows/banking-and-cash/) | Covered | Table stakes |
| Statement import from spreadsheet or CSV | Zoho Books `06-012`; BUSY `06-114`; Marg ERP `06-108`; ProfitBooks `06-167` | BNK-01 and the import rules in [Banking and cash](/workflows/banking-and-cash/) | Covered | Table stakes |
| Entries read from PDF or scanned statements | TallyPrime `06-094`; Vyapar TaxOne `06-223` | BNK-01 parses PDF statements | Covered | Differentiator |
| Direct bank connections and feeds | Zoho Books `06-012` `06-367`; TallyPrime `06-073` `06-261`; Marg ERP `06-104` `06-108`; Marg Books `06-341` | BNK-01, [Integrations](/platform/integrations/) | Covered | Table stakes |
| Suggested matches and vouchers created from bank lines | TallyPrime `06-073` `06-087`; Zoho Books `06-367`; Xero (US) `06-188` | BNK-02, proposed entries, [Banking and cash](/workflows/banking-and-cash/) | Covered | Differentiator |
| Bank rules that categorise lines | Zoho Books `06-323`; ProfitBooks `06-167` `06-273`; Xero (US) `06-188` | BNK-03 | Covered | Differentiator |
| Suggested category, party and account learnt from past entries | Zoho Books `06-145` | Rules suggested from repeated treatment and party suggestion, [Banking and cash](/workflows/banking-and-cash/), [Open items](/core/open-items/) | Covered | Niche |
| Sending payments from the books | TallyPrime `06-088`; Zoho Books `06-132`; RealBooks `06-159`; ERPNext `06-340` | Payment initiation and release, BNK-01, [Purchases and payables](/workflows/purchases-and-payables/) | Covered | Differentiator |
| Contra between cash and banks | TallyPrime `06-387`; RealBooks `06-044` | Own-account transfers, [Banking and cash](/workflows/banking-and-cash/) | Covered | Differentiator |
| Payment QR and links on invoices, matched to receipts | TallyPrime `06-083` `06-321`; Vyapar `06-151`; Khatabook `06-156`; myBillBook `06-346`; Swipe `06-179`; Zoho Books `06-012` `06-237` | SAL-04, INT-06 | Covered | Table stakes |
| Cash, UPI or mixed settlement on a bill | Vyapar `06-123` | Tender clearing and counter tenders, [Banking and cash](/workflows/banking-and-cash/), [Point of sale](/modules/point-of-sale/) | Covered | Niche |
| QR printed on a ledger (purpose not stated in the claim) | BUSY `06-115` | Payment links are specified for invoices and notices only | Not covered | Niche |

## Reports

GST and tax return reports are outside this page.

| Feature | Products that have it | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Trial balance, profit and loss and balance sheet | TallyPrime `06-385` `06-386`; BUSY `06-036` `06-389`; Vyapar `06-124` `06-126`; Marg Books `06-027`; RealBooks `06-044` | REP-01, RPT-R-011, [Financial statements](/reports/financial-statements/) | Covered | Table stakes |
| Cash flow statement | TallyPrime `06-386`; BUSY `06-248`; Vyapar `06-124`; Zoho Books `06-365` | RPT-R-114 to RPT-R-116, [Statements, other entities](/reports/financial-statements-2/) | Covered | Table stakes |
| Funds flow statement | BUSY `06-248` | No report definition or requirement | Not covered | Niche |
| Schedule III statements | TallyPrime `06-228`; BUSY `06-247`; Zoho Books `06-100` | RPT-R-014, RPT-R-017, [Financial statements](/reports/financial-statements/) | Covered | Table stakes |
| Branch reports and location filters | BUSY `06-032` `06-112`; Zoho Books `06-100` `06-382`; Marg Books `06-342` | REP-04 | Covered | Table stakes |
| Group or consolidated reports | TallyPrime `06-091`; BUSY `06-112`; ERPNext `06-198`; Business Central `06-337` | A consolidated family in [Reporting](/workflows/reporting/) and an elimination layer. [Consolidation](/multi-entity/consolidation/) specifies eliminations and statements. Detailed [statement layouts](/reports/financial-statements/) need comparison [review S5-75] | Partly | Differentiator |
| Scheduled and emailed reports | Zoho Books `06-232` `06-391` | REP-07 | Covered | Niche |
| Export to Excel, PDF, CSV and other formats | Marg ERP `06-025`; BUSY `06-328`; Zoho Books `06-234` | Screen, PDF, spreadsheet and JSON, [Reporting](/workflows/reporting/). CSV delivery specified below. Check individual report coverage and type round trips [review S5-76] | Partly | Table stakes |
| Reports in a browser or on a phone | TallyPrime `06-358`; Vyapar `06-124`; Zoho Books `06-097` | Web app and REP-08 | Covered | Table stakes |
| Broad library of built-in reports | Zoho Books `06-365` | Report families and definitions, [Reporting](/workflows/reporting/) | Covered | Niche |
| Questions about the books in plain language | Zoho Books `06-144`; Marg ERP `06-242`; Refrens `06-174` | REP-06 | Covered | Differentiator |
| Anomaly detection | Zoho Books `06-016` | Built-in agents detect anomalies, [AI principles](/ai/principles/) | Covered | Niche |
| Audit trail or edit log report | Zoho Books `06-096` `06-359`; TallyPrime `06-313`; BUSY `06-115`; Marg ERP `06-104`; Marg Books `06-027`; Vyapar `06-254` | REP-09 | Covered | Table stakes |

## Gaps to close first

1. Proposed: Specify provident fund and pension calculation per employee and month (PST-06) and the ECR file, including arrear returns and checks before export.
2. Proposed: Specify the state insurance calculation with coverage periods, and the monthly statement, upload file and half-yearly return for each registration.
3. Proposed: Ship professional tax rules for each verified state with certainty labels, and produce the statement and return for each state registration.
4. [review S5-72] For covered salary reporting under the rules effective 1 April 2026, use quarterly Form 138 and the applicable Form 130 certificate (`S-RSF-009`, `S-RSF-010`). Keep old forms for corrections of old periods (`S-RSF-011`). Tie employee, quarter, annexures, challans and year totals to the register. A mismatch asks for a reason. Invalidate utility validation whenever the packet changes. Warn on failed checks before export.
5. Proposed: Specify Form 130 (and Form 16 for earlier years) with its parts, signer, issue record and employee download, and the perquisite statement. [review S5-72] Under rule 204(2) report perquisites or profits in lieu in Form 130 columns where salary paid or payable for the tax year is at most ₹1,50,000 and Form 123 above it. Use the rule 15 salary basis (`S-RSF-008`). Test the boundary and one rupee above.
6. [review S5-74] Scope UAN, fund, insurance and pension identifiers by membership and validity. List missing values privately at warn with correction tasks. Default to no Aadhaar collection. Prefer a verification reference where authorised. Mask identifiers in views, exports and model inputs. Restrict employee self-service to own released records and log access.
7. Adopted on 27 December 2026 under the [flexibility principle](/product/flexibility-principle/) [decision SWEEP-PAY-1]: Allow a typed off-cycle or supplementary run that pays a bonus, withheld pay or a difference without reopening posted slips, and keeps tax and contribution totals correct.
8. Proposed: Give each employee a phone and web view of payslips, tax to date, declarations, loan balance, leave and attendance, and name the tasks allowed there.
9. Proposed: Add an effective-dated leave policy option that counts holidays and weekly offs between leave days, and reverses the count when attendance is corrected.
10. Proposed: Test consolidated layouts against elimination journals, dated ownership and interim closes [review S5-75].
11. Proposed: Specify the labour welfare fund rules, periods and report for each verified state.
12. [review S5-73] Use the core staff loan schedule and let a user skip or reschedule one instalment with a recorded reason.
13. Proposed: Add the statutory bonus calculation with eligibility and calculation ceilings read from the pack.
14. Proposed: Add probation periods by employee category, a confirmation workflow with reviewer tasks, and rehire of a former employee linked to the earlier record.
15. Proposed: Define saved pay groups with their own calendar and a batch run for arrears.
16. [review S5-76] Add CSV export as a resumable job with one snapshot, UTF-8 headers, numbered chunks, row counts, hashes, totals and one download manifest (`07-063`). Recheck permissions at delivery and apply spreadsheet text protections.
17. Proposed: Define overtime by week as well as by day, with minimum rates read from the pack.

## What the research does not tell us

- Manufacturing. The files hold no documented feature for bills of material, work orders, job work, production planning or production costing in any competing product. One claim names a Vyapar manufacturing plan with unverified terms (`06-268`). Whether our manufacturing module matches Indian products is unknown and needs its own research.
- Cheque printing. No claim documents cheque printing or cheque layouts in any product. Our specification only names cheque print as a way to release a payment ([purchases and payables](/workflows/purchases-and-payables/)) and has no layout requirement. It should be researched before it is judged.
- Interest calculation. Apart from overdue interest and automatic posting in BUSY (`06-114`), the methods are not documented. Marg's method is unverified (`06-103`).
- The payroll research compared 18 products from public pages. An empty cell there means unverified, not absent. No product was bought or tested, and products were not weighted by number of users.
- Some evidence conflicts. For BUSY, one claim says there is no built-in leave management (`14-150`) and another lists attendance and leave records (`14-153`). This page counts the second for record keeping only.
- Depth is unknown. A claim that a product lists a feature does not say how well it works, which plan includes it, or whether a filing it produces is accepted.
- Features announced but not shipped were left out, for example the BUSY items marked as coming soon (`06-246`).
- Coverage of recruitment, appraisal and training in competing products is thin, so their absence from the tables says little.
- State professional tax and welfare fund rules are unverified for several states, so a product claim of support does not show that its rules are correct.
- The verdicts rest on a search of our pages by feature and requirement. A behaviour stated in different words elsewhere could have been missed, and the statutory forms and file formats should be checked against current official sources before build.

## Open questions from review

[review S5-76] Which identifier verification routes and retention purposes are authorised per establishment? Confirm current payroll upload layouts, arrears examples, state forms and coverage with accepted fixtures. Contribution examples for the September 2026 ceiling change are published by EPFO (`S-LIT-036`) [review L2-078]. Which consolidated statement templates cover all elimination disclosures?
