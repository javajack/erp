---
title: "Payroll"
description: "Salary structures, pay slips, pay runs, income tax, benefits, gratuity, arrears and payroll accounting."
sidebar:
  order: 70
---

&lt;!-- parts:start -->
:::note[This specification has 6 parts]
1. [Payroll](/domain-specs/payroll/): 20 requirements, PAY-R-001 to PAY-R-032
2. [Payroll (part 2): salary slip calculation](/domain-specs/payroll-2/): 42 requirements, PAY-R-101 to PAY-R-163
3. [Payroll (part 3): pay runs, accounting, payment, overtime and corrections](/domain-specs/payroll-3/): 32 requirements, PAY-R-201 to PAY-R-252
4. [Payroll (part 4): income tax, benefits, gratuity and reports](/domain-specs/payroll-4/): 33 requirements, PAY-R-301 to PAY-R-364
5. [Payroll (part 5): settings, India, defects, open questions and traceability](/domain-specs/payroll-5/)
6. [Payroll (part 6: further requirements for payroll runs, income tax, benefits, gratuity and reports)](/domain-specs/payroll-6/): 47 requirements, PAY-R-401 to PAY-R-447

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

This is part 1 of 5 of the payroll specification. It defines the records and terms, their lifecycles, and the requirements for components, structures, assignments and additional pay.

| Part | File | Covers | Requirement ids |
|---|---|---|---|
| 1 | payroll.md | Records, lifecycles, components, structures, assignments, additional pay | PAY-R-001 to PAY-R-032 |
| 2 | payroll-2.md | Salary slip calculation | PAY-R-101 to PAY-R-163 |
| 3 | payroll-3.md | Pay runs, accounting, payment, overtime, withholding, arrears, corrections | PAY-R-201 to PAY-R-252 |
| 4 | payroll-4.md | Income tax, declarations, housing relief, benefits, incentives, gratuity, reports | PAY-R-301 to PAY-R-364 |
| 5 | payroll-5.md | Settings, architecture-neutral requirements, India, competitors, defects, open questions, traceability | none |

## Scope

In scope: how pay is defined, computed, posted to the accounts and paid; income tax on salary; statutory gaps for India; gratuity; payroll reports. Leave, attendance, expense claims and employee advances are specified on the HR page; this page states only how payroll consumes them. Rates and tax tables are data the employer keeps.

Terms used throughout:

| Term | Meaning |
|---|---|
| Component | A named earning, deduction or employer contribution |
| Structure | A reusable set of component rows for a pay frequency |
| Assignment | A structure given to one employee from a date, with base and variable amounts |
| Slip | The computed pay of one employee for one period |
| Pay run | A batch that creates, submits, accounts for and pays slips |
| Additional pay | A one-off or recurring extra earning or deduction for one employee |
| Payment days | The days of a period for which the employee is paid |

## Concepts and records

| Record | Represents | Key data | ERPNext name | Rules |
|---|---|---|---|---|
| Component | Pay item | Type, abbreviation, flags, formula, accounts | Salary Component | [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019) |
| Structure | Template of rows | Frequency, rows, benefits | Salary Structure | [H-PAY-SLIP-049](/kb/rules/h-pay-slip-1/#h-pay-slip-049) |
| Assignment | Employee's structure | Effective date, base, variable, slab, cost centres | Salary Structure Assignment | [H-PAY-SLIP-054](/kb/rules/h-pay-slip-1/#h-pay-slip-054) |
| Additional pay | Extra earning or deduction | Component, amount, dates, overwrite flag | Additional Salary | [H-PAY-SLIP-003](/kb/rules/h-pay-slip-1/#h-pay-slip-003) |
| Slip | Pay for a period | Days, rows, totals, tax, status | Salary Slip | [H-PAY-SLIP-222](/kb/rules/h-pay-slip-2/#h-pay-slip-222) |
| Pay run | Batch of slips | Period, employees, accounts, status | Payroll Entry | [H-PAY-RUN-TAX-431](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-431) |
| Withholding | Held-back pay | Cycles, released flags | Salary Withholding | [H-PAY-SLIP-058](/kb/rules/h-pay-slip-1/#h-pay-slip-058) |
| Arrear | Back pay after a structure change | Start date, structure, difference rows | Arrear | [H-PAY-SLIP-006](/kb/rules/h-pay-slip-1/#h-pay-slip-006) |
| Unpaid-leave reversal | Correction of past unpaid days | Slip, days, rows | Payroll Correction | [H-PAY-SLIP-010](/kb/rules/h-pay-slip-1/#h-pay-slip-010) |
| Overtime slip | Overtime hours to pay | Attendance rows, type | Overtime Slip | [H-PAY-RUN-TAX-593](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-593) |
| Payroll period | Tax year | Company, start, end | Payroll Period | [H-PAY-RUN-TAX-459](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-459) |
| Tax slab | Tax bands | Effective date, bands, charges | Income Tax Slab | [H-PAY-RUN-TAX-406](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-406) |
| Exemption declaration and proof | Employee's tax savings | Subcategories, amounts, rent | Employee Tax Exemption Declaration; Employee Tax Exemption Proof Submission | [H-PAY-RUN-TAX-326](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-326), [H-PAY-RUN-TAX-343](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-343) |
| Other income | Income from elsewhere | Period, amount | Employee Other Income | [H-PAY-RUN-TAX-312](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-312) |
| Benefit application, claim, ledger | Flexible benefits | Components, amounts, balances | Employee Benefit Application; Employee Benefit Claim; Employee Benefit Ledger | [H-PAY-RUN-TAX-247](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-247), [H-PAY-RUN-TAX-265](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-265), [H-PAY-RUN-TAX-282](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-282) |
| Incentive and retention bonus | One-off rewards | Amount, date, component | Employee Incentive; Retention Bonus | [H-PAY-RUN-TAX-301](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-301), [H-PAY-RUN-TAX-488](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-488) |
| Gratuity and its rule | End-of-service award | Service, bands, earnings | Gratuity; Gratuity Rule | [H-PAY-RUN-TAX-370](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-370), [H-PAY-RUN-TAX-393](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-393) |
| Payroll settings | Company-wide switches | See part 5 | Payroll Settings | [H-PAY-RUN-TAX-468](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-468) |
| Journal | Accounting entry | Debits, credits | Journal Entry | [H-PAY-RUN-TAX-146](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-146) |

How they relate ([H-PAY-SLIP-054](/kb/rules/h-pay-slip-1/#h-pay-slip-054), [H-PAY-SLIP-174](/kb/rules/h-pay-slip-2/#h-pay-slip-174), [H-PAY-SLIP-388](/kb/rules/h-pay-slip-4/#h-pay-slip-388), [H-PAY-RUN-TAX-119](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-119), [H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147)):

~~~mermaid
erDiagram
  COMPONENT ||--o{ STRUCTURE : "rows in"
  STRUCTURE ||--o{ ASSIGNMENT : "given by"
  EMPLOYEE ||--o{ ASSIGNMENT : has
  EMPLOYEE ||--o{ ADDITIONAL_PAY : receives
  ASSIGNMENT ||--o{ SLIP : drives
  PAY_RUN ||--o{ SLIP : creates
  ADDITIONAL_PAY }o--o{ SLIP : "applied to"
  PAY_RUN ||--o{ JOURNAL : posts
  TAX_SLAB ||--o{ ASSIGNMENT : "used by"
~~~

## Lifecycles

### Submit-and-cancel records

Structure, assignment, additional pay, arrear, correction, benefit application, benefit claim, incentive, retention bonus, declaration, proof, tax slab and overtime slip use the same three states.

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Submitted --> Cancelled: cancel
  Draft --> [*]: delete
~~~

| Record | Submit: checks and effects | Cancel: effects |
|---|---|---|
| Structure | Component checks (PAY-R-011) ([H-PAY-SLIP-147](/kb/rules/h-pay-slip-2/#h-pay-slip-147)) | Framework cancel; no further effect specified |
| Assignment | Validation order in PAY-R-016 ([H-PAY-SLIP-174](/kb/rules/h-pay-slip-2/#h-pay-slip-174)) | Framework cancel |
| Additional pay | PAY-R-031; referral bonus Paid ([H-PAY-SLIP-065](/kb/rules/h-pay-slip-1/#h-pay-slip-065), [H-PAY-SLIP-076](/kb/rules/h-pay-slip-1/#h-pay-slip-076)) | Referral Unpaid ([H-PAY-SLIP-076](/kb/rules/h-pay-slip-1/#h-pay-slip-076)) |
| Arrear | Creates additional pay and accruals ([H-PAY-SLIP-095](/kb/rules/h-pay-slip-1/#h-pay-slip-095), [H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096)) | Refused while generated pay is submitted; deletes ledger rows ([H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387)) |
| Correction | Same pattern ([H-PAY-SLIP-106](/kb/rules/h-pay-slip-1/#h-pay-slip-106), [H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107)) | Same ([H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387)) |
| Benefit claim | Creates additional pay ([H-PAY-RUN-TAX-025](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-025)) | Not specified by these rules |
| Incentive | Creates additional pay ([H-PAY-RUN-TAX-036](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-036)) | Created pay is not cancelled by it ([H-PAY-RUN-TAX-036](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-036)) |
| Retention bonus | Creates or raises additional pay ([H-PAY-RUN-TAX-040](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-040), [H-PAY-RUN-TAX-041](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-041)) | Lowers or cancels it ([H-PAY-RUN-TAX-042](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-042)) |
| Declaration, proof | Checks in PAY-R-321, PAY-R-322 ([H-PAY-RUN-TAX-046](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-046), [H-PAY-RUN-TAX-047](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-047)) | Cancelled records do not block a new one ([H-PAY-RUN-TAX-047](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-047)) |
| Tax slab | Used only when enabled and effective ([H-PAY-SLIP-310](/kb/rules/h-pay-slip-3/#h-pay-slip-310)) | Disabled flag may change after submission ([H-PAY-RUN-TAX-412](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-412)) |
| Overtime slip | Creates additional pay ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)) | Not specified by these rules |

### Salary slip

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Draft --> Withheld: matches a withholding cycle
  Withheld --> Submitted: payment journal submitted
  Submitted --> Withheld: that journal cancelled
  Submitted --> Cancelled: cancel
  Withheld --> Cancelled: cancel
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Draft to Submitted | User or pay run | Net pay not negative ([H-PAY-SLIP-252](/kb/rules/h-pay-slip-3/#h-pay-slip-252)) | Timesheets linked, loan repayments raised ([H-PAY-SLIP-252](/kb/rules/h-pay-slip-3/#h-pay-slip-252), [H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)) |
| Draft to Withheld | Validation | Exact unreleased cycle match ([H-PAY-SLIP-222](/kb/rules/h-pay-slip-2/#h-pay-slip-222)) | Status Withheld ([H-PAY-RUN-TAX-548](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-548)) |
| Withheld to Submitted and back | Release journal submit or cancel | Cycle carries the journal ([H-PAY-SLIP-213](/kb/rules/h-pay-slip-2/#h-pay-slip-213)) | Direct status write ([H-PAY-SLIP-214](/kb/rules/h-pay-slip-2/#h-pay-slip-214)) |
| To Cancelled | User or run cancel | No submitted document still links ([H-PAY-SLIP-256](/kb/rules/h-pay-slip-3/#h-pay-slip-256)) | Timesheets unlinked, gratuity or encashment Unpaid, ledger rows deleted, loan entries cancelled ([H-PAY-SLIP-256](/kb/rules/h-pay-slip-3/#h-pay-slip-256)) |

### Pay run

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Submitted --> Queued: large batch
  Queued --> Submitted: batch done
  Queued --> Failed: batch error
  Failed --> Submitted: retry succeeds
  Submitted --> Cancelled: cancel
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Draft to Submitted | Submit | PAY-R-208 ([H-PAY-RUN-TAX-116](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-116)) | Slip creation starts ([H-PAY-RUN-TAX-117](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-117)) |
| To Queued | More than 30 items or forced | Write permission ([H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118)) | Background job ([H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118)) |
| To Submitted | Creation or submission finished | None ([H-PAY-RUN-TAX-120](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-120), [H-PAY-RUN-TAX-124](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-124)) | Flags set, error cleared |
| To Failed | Error outside one slip | None ([H-PAY-RUN-TAX-126](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-126)) | Rolled back; error stored |
| To Cancelled | Cancel | PAY-R-211 ([H-PAY-RUN-TAX-127](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-127)) | Slips deleted, journals cancelled, flags cleared ([H-PAY-RUN-TAX-128](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-128), [H-PAY-RUN-TAX-129](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-129), [H-PAY-RUN-TAX-130](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-130)) |

### Salary withholding

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Withheld: submit
  Withheld --> Released: all cycles released
  Released --> Withheld: release journal cancelled
  Draft --> Cancelled: discard
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| To Withheld | Submit | PAY-R-230 ([H-PAY-SLIP-206](/kb/rules/h-pay-slip-2/#h-pay-slip-206)) | Slips of exact periods held ([H-PAY-SLIP-222](/kb/rules/h-pay-slip-2/#h-pay-slip-222)) |
| To Released | Journal submitted | All cycles released ([H-PAY-SLIP-208](/kb/rules/h-pay-slip-2/#h-pay-slip-208)) | Slips Submitted ([H-PAY-SLIP-214](/kb/rules/h-pay-slip-2/#h-pay-slip-214)) |
| Back to Withheld | Journal cancelled | None ([H-PAY-SLIP-215](/kb/rules/h-pay-slip-2/#h-pay-slip-215)) | Cycle and link cleared |
| To Cancelled | Discard persists Cancelled; cancelling a submitted record leaves the stored status ([H-PAY-SLIP-208](/kb/rules/h-pay-slip-2/#h-pay-slip-208)) | None | None |

### Gratuity

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Unpaid: submit
  Unpaid --> Paid: paid in full
  Paid --> Unpaid: payment or slip cancelled
  Unpaid --> Cancelled: cancel
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Draft to Unpaid | Submit | PAY-R-351 ([H-PAY-RUN-TAX-085](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-085)) | Additional pay or ledger posting ([H-PAY-RUN-TAX-095](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-095), [H-PAY-RUN-TAX-097](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-097)) |
| Unpaid to Paid | Slip submitted, or payments reach the amount | No excess ([H-PAY-RUN-TAX-098](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-098)) | Status Paid ([H-PAY-RUN-TAX-094](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-094), [H-PAY-RUN-TAX-096](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-096)) |
| Paid to Unpaid | Slip cancelled or payment reversed | None | Status Unpaid ([H-PAY-RUN-TAX-096](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-096), [H-PAY-RUN-TAX-098](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-098)) |
| To Cancelled | Cancel or discard | Accounting reversal rules ([H-PAY-RUN-TAX-617](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-617)) | Status Cancelled ([H-PAY-RUN-TAX-099](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-099)) |

## Requirements

### Pay components

### PAY-R-001 Component record

The system must keep a named master for each pay item with a unique name, an abbreviation and a type of Earning, Deduction or Employer contribution ([H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019)). A component can be disabled ([H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019)).

| Flag | Default | Meaning | Rules |
|---|---|---|---|
| Taxable | on | Earning counts as taxable income | [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019) |
| Depends on payment days | on | Prorate by days paid | [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019) |
| Not included in total | off | Left out of gross and deduction totals | [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019) |
| Not included in accounts | off | Offered only when excluded from totals; a row excluded from totals but included in accounts is still posted | [H-PAY-SLIP-022](/kb/rules/h-pay-slip-1/#h-pay-slip-022), [H-PAY-SLIP-372](/kb/rules/h-pay-slip-3/#h-pay-slip-372) |
| Full tax on the pay date | off | Tax the whole extra amount in that period | [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019) |
| Statistical | off | Value for formulas only, never paid | [H-PAY-SLIP-020](/kb/rules/h-pay-slip-1/#h-pay-slip-020), [H-PAY-SLIP-283](/kb/rules/h-pay-slip-3/#h-pay-slip-283) |
| Flexible benefit (with yearly maximum) | off | Employee-selectable allowance | [H-PAY-SLIP-020](/kb/rules/h-pay-slip-1/#h-pay-slip-020) |
| Variable on taxable salary | off | Amount comes from the income tax calculation | [H-PAY-SLIP-020](/kb/rules/h-pay-slip-1/#h-pay-slip-020) |
| Formula mode | off | Use the formula, not the fixed amount | [H-PAY-SLIP-021](/kb/rules/h-pay-slip-1/#h-pay-slip-021) |
| Round to whole number | off | Round the row | [H-PAY-SLIP-021](/kb/rules/h-pay-slip-1/#h-pay-slip-021) |
| Exempt from income tax; income tax component | off | Deduction reduces taxable income; deduction is income tax | [H-PAY-SLIP-021](/kb/rules/h-pay-slip-1/#h-pay-slip-021) |
| Remove if zero | on | Drop a zero row | [H-PAY-SLIP-022](/kb/rules/h-pay-slip-1/#h-pay-slip-022) |
| Arrear eligible | off | Included in arrear and correction calculations | [H-PAY-SLIP-022](/kb/rules/h-pay-slip-1/#h-pay-slip-022) |
| Accrual; payout method; final cycle payout | off; blank; off | Benefit accrual behaviour | [H-PAY-SLIP-022](/kb/rules/h-pay-slip-1/#h-pay-slip-022) |

Each component holds, per company, an expense or liability account and, for employer contributions, a second liability account ([H-PAY-SLIP-024](/kb/rules/h-pay-slip-1/#h-pay-slip-024)).

### PAY-R-002 Abbreviation

A missing abbreviation must be generated from the upper-cased initials of the name. It is trimmed, and when already used gets an underscore and the next free number ([H-PAY-SLIP-129](/kb/rules/h-pay-slip-2/#h-pay-slip-129)). Caches built from abbreviations and tax components must be invalidated when a component changes ([H-PAY-SLIP-130](/kb/rules/h-pay-slip-2/#h-pay-slip-130), [H-PAY-SLIP-112](/kb/rules/h-pay-slip-1/#h-pay-slip-112), [H-PAY-SLIP-306](/kb/rules/h-pay-slip-3/#h-pay-slip-306)).

### PAY-R-003 Component checks

- An accrual component must be an Earning ([H-PAY-SLIP-132](/kb/rules/h-pay-slip-2/#h-pay-slip-132)).
- A flexible benefit must have accrual on exactly for "accrue and pay at period end" and "accrue each cycle, pay on claim", and off for any other or missing method ([H-PAY-SLIP-133](/kb/rules/h-pay-slip-2/#h-pay-slip-133)).
- A component cannot be both variable on taxable salary and arrear eligible ([H-PAY-SLIP-134](/kb/rules/h-pay-slip-2/#h-pay-slip-134)).
- A non-statistical component without an account per row gets a warning, not a refusal ([H-PAY-SLIP-131](/kb/rules/h-pay-slip-2/#h-pay-slip-131)).

### PAY-R-004 Switch dependencies

Changing one switch must apply these cascades ([H-PAY-SLIP-139](/kb/rules/h-pay-slip-2/#h-pay-slip-139), [H-PAY-SLIP-140](/kb/rules/h-pay-slip-2/#h-pay-slip-140)). Design decision: enforce them on the server, because the source applies them only in the browser form.

| Change | Effect |
|---|---|
| Set type to Earning | Taxable on, variable tax off ([H-PAY-SLIP-139](/kb/rules/h-pay-slip-2/#h-pay-slip-139)) |
| Set type to Deduction | Taxable, flexible benefit and accrual off ([H-PAY-SLIP-139](/kb/rules/h-pay-slip-2/#h-pay-slip-139)) |
| Include in totals again | Account exclusion off ([H-PAY-SLIP-139](/kb/rules/h-pay-slip-2/#h-pay-slip-139)) |
| Enable arrear eligibility | Payment-day dependence on ([H-PAY-SLIP-139](/kb/rules/h-pay-slip-2/#h-pay-slip-139)) |
| Enable flexible benefit or variable tax | Clear formula and condition; formula mode, statistical, both exclusions and payment-day dependence off; flexible also sets amount 0 ([H-PAY-SLIP-140](/kb/rules/h-pay-slip-2/#h-pay-slip-140)) |
| Choose an accrual payout method | Accrual on; any other method sets it off ([H-PAY-SLIP-140](/kb/rules/h-pay-slip-2/#h-pay-slip-140)) |
| Change variable tax | Arrear eligibility off ([H-PAY-SLIP-140](/kb/rules/h-pay-slip-2/#h-pay-slip-140)) |
| Disable flexible benefit | Payout method blank ([H-PAY-SLIP-140](/kb/rules/h-pay-slip-2/#h-pay-slip-140)) |

### PAY-R-005 Formulas and conditions

The system must let a component or structure row carry a condition and a formula that see component abbreviations, assignment fields, employee fields, slip fields, base and variable ([H-PAY-SLIP-114](/kb/rules/h-pay-slip-1/#h-pay-slip-114), [H-PAY-SLIP-280](/kb/rules/h-pay-slip-3/#h-pay-slip-280), [H-PAY-SLIP-385](/kb/rules/h-pay-slip-4/#h-pay-slip-385)).

- Functions offered: integer and float conversion, round, a framework rounding, date construction and parsing, first and last day of month, ceiling, floor, minimum, maximum ([H-PAY-SLIP-111](/kb/rules/h-pay-slip-1/#h-pay-slip-111), [H-PAY-SLIP-117](/kb/rules/h-pay-slip-1/#h-pay-slip-117)).
- Expressions must be normalised (trimmed, lines joined by one space) for evaluation, while the author's line breaks are stored ([H-PAY-SLIP-110](/kb/rules/h-pay-slip-1/#h-pay-slip-110), [H-PAY-SLIP-128](/kb/rules/h-pay-slip-2/#h-pay-slip-128), [H-PAY-SLIP-143](/kb/rules/h-pay-slip-2/#h-pay-slip-143), [H-PAY-SLIP-144](/kb/rules/h-pay-slip-2/#h-pay-slip-144)).
- Architecture-neutral requirement: expression evaluation must be sandboxed: one expression only, no assignment or anonymous functions, no access to internal or unsafe attributes, no built-ins beyond the offered list, and the text normalised (Unicode NFKC) before the check ([H-PAY-SLIP-115](/kb/rules/h-pay-slip-1/#h-pay-slip-115), [H-PAY-SLIP-116](/kb/rules/h-pay-slip-1/#h-pay-slip-116), [H-PAY-SLIP-117](/kb/rules/h-pay-slip-1/#h-pay-slip-117)).
- A failure must name the parent record, row and cause, with a hint for an unknown name or a syntax error ([H-PAY-SLIP-118](/kb/rules/h-pay-slip-1/#h-pay-slip-118), [H-PAY-SLIP-282](/kb/rules/h-pay-slip-3/#h-pay-slip-282), [H-PAY-SLIP-195](/kb/rules/h-pay-slip-2/#h-pay-slip-195)).

### PAY-R-006 Pushing a component change into structures

The system must be able to copy a component's formula or condition into the first matching row of each selected non-cancelled structure, submitted ones included, without revalidating or resubmitting them. It must require write permission per structure, record a version entry and clear the structure cache ([H-PAY-SLIP-136](/kb/rules/h-pay-slip-2/#h-pay-slip-136), [H-PAY-SLIP-137](/kb/rules/h-pay-slip-2/#h-pay-slip-137), [H-PAY-SLIP-386](/kb/rules/h-pay-slip-4/#h-pay-slip-386)). A formula push also copies the formula-mode flag and clears the formula when that flag is off ([H-PAY-SLIP-137](/kb/rules/h-pay-slip-2/#h-pay-slip-137)). The user must see and confirm the target list ([H-PAY-SLIP-142](/kb/rules/h-pay-slip-2/#h-pay-slip-142)). Design decision: revalidate each target structure, because the source writes the text without evaluating it ([H-PAY-SLIP-137](/kb/rules/h-pay-slip-2/#h-pay-slip-137)).

### Salary structures

### PAY-R-010 Structure record

A structure must belong to a company and currency, be submittable, have an active flag (default Yes), a pay frequency of Monthly (default), Fortnightly, Bimonthly, Weekly or Daily, optionally be hourly with a wage component and hourly rate, and hold earning, deduction and employer contribution rows, benefit rows, a yearly benefit maximum, a leave encashment rate per day, and payment mode and account ([H-PAY-SLIP-049](/kb/rules/h-pay-slip-1/#h-pay-slip-049), [H-PAY-SLIP-050](/kb/rules/h-pay-slip-1/#h-pay-slip-050), [H-PAY-SLIP-051](/kb/rules/h-pay-slip-1/#h-pay-slip-051)).

- Component rows must be refreshed from the master before validation: payment-day, variable tax, taxable and flexible flags are overwritten; formula mode, formula and amount are copied only when both amount and formula are empty or zero ([H-PAY-SLIP-145](/kb/rules/h-pay-slip-2/#h-pay-slip-145)).
- The component picker offers enabled components of the right type that have no account row or one for the company ([H-PAY-SLIP-397](/kb/rules/h-pay-slip-4/#h-pay-slip-397)).
- The payment account picker offers only bank or cash leaf accounts of the company ([H-PAY-SLIP-166](/kb/rules/h-pay-slip-2/#h-pay-slip-166)).

### PAY-R-011 Structure checks

| Refusal or warning | Condition | Rules |
|---|---|---|
| Duplicate component | Repeated in one table and any of the repeats has no condition. Conditions are not proved exclusive | [H-PAY-SLIP-147](/kb/rules/h-pay-slip-2/#h-pay-slip-147) |
| Variable tax row with value | Non-zero amount or any formula | [H-PAY-SLIP-148](/kb/rules/h-pay-slip-2/#h-pay-slip-148) |
| Double proration | See PAY-R-138 in part 2 | [H-PAY-SLIP-149](/kb/rules/h-pay-slip-2/#h-pay-slip-149) |
| Negative hourly net | Hourly structure, net below 0 | [H-PAY-SLIP-146](/kb/rules/h-pay-slip-2/#h-pay-slip-146) |
| Duplicate benefit | Component listed twice | [H-PAY-SLIP-162](/kb/rules/h-pay-slip-2/#h-pay-slip-162) |
| Benefit above component maximum | Only positive maximums; equality allowed | [H-PAY-SLIP-163](/kb/rules/h-pay-slip-2/#h-pay-slip-163) |
| Benefits above structure maximum | Sum exceeds a non-zero maximum; equality allowed | [H-PAY-SLIP-164](/kb/rules/h-pay-slip-2/#h-pay-slip-164) |
| Warning: hourly wage replaces row | First earning equal to the wage component | [H-PAY-SLIP-150](/kb/rules/h-pay-slip-2/#h-pay-slip-150) |
| Warning: unused formula | Formula text while formula mode is off | [H-PAY-SLIP-151](/kb/rules/h-pay-slip-2/#h-pay-slip-151) |

An hourly structure requires a wage component and rate, and a non-hourly one requires a frequency; the source enforces this only in the form ([H-PAY-SLIP-166](/kb/rules/h-pay-slip-2/#h-pay-slip-166)). Design decision: enforce it on the server.

### PAY-R-012 Slip preview from a structure

A submitted structure or assignment must offer a printed preview slip for a chosen employee, computed by the slip rules in preview mode ([H-PAY-SLIP-169](/kb/rules/h-pay-slip-2/#h-pay-slip-169), [H-PAY-SLIP-199](/kb/rules/h-pay-slip-2/#h-pay-slip-199), [H-PAY-SLIP-157](/kb/rules/h-pay-slip-2/#h-pay-slip-157), [H-PAY-SLIP-158](/kb/rules/h-pay-slip-2/#h-pay-slip-158)).

- Building the preview slip must be refused without read access on the employee; external callers also need read access on the structure and, unless strict user permissions are on, create access on the slip ([H-PAY-SLIP-157](/kb/rules/h-pay-slip-2/#h-pay-slip-157)).

### Salary structure assignments

### PAY-R-015 Assignment record

An assignment must record employee, structure, company, currency, effective date, base, variable, optional income tax slab, payroll payable account, cost centre allocation, benefit rows and yearly maximum, leave encashment rate per day, and opening taxable earnings and tax deducted to date. It is submittable; cost centres and openings can change after submission ([H-PAY-SLIP-054](/kb/rules/h-pay-slip-1/#h-pay-slip-054), [H-PAY-SLIP-055](/kb/rules/h-pay-slip-1/#h-pay-slip-055), [H-PAY-SLIP-056](/kb/rules/h-pay-slip-1/#h-pay-slip-056), [H-PAY-SLIP-057](/kb/rules/h-pay-slip-1/#h-pay-slip-057)).

Empty fields must default as follows: structure and base from the employee grade; currency from the structure; benefit maximum and encashment rate from the structure; company and grade from the employee ([H-PAY-SLIP-054](/kb/rules/h-pay-slip-1/#h-pay-slip-054), [H-PAY-SLIP-055](/kb/rules/h-pay-slip-1/#h-pay-slip-055), [H-PAY-SLIP-056](/kb/rules/h-pay-slip-1/#h-pay-slip-056), [H-PAY-SLIP-057](/kb/rules/h-pay-slip-1/#h-pay-slip-057), [H-PAY-SLIP-393](/kb/rules/h-pay-slip-4/#h-pay-slip-393)). Benefit rows are copied from the structure only by the form, not by server creation ([H-PAY-SLIP-201](/kb/rules/h-pay-slip-2/#h-pay-slip-201), [H-PAY-SLIP-393](/kb/rules/h-pay-slip-4/#h-pay-slip-393)).

### PAY-R-016 Assignment validation

The system must check, in this order: dates, promotion, company, tax slab; then resolve the payable account, check benefit limits, default cost centres, check allocations, warn about openings and calculate annual values ([H-PAY-SLIP-174](/kb/rules/h-pay-slip-2/#h-pay-slip-174)).

| Check | Rule | Rules |
|---|---|---|
| One per date | No other submitted assignment for the employee on the same effective date, whatever the company or structure | [H-PAY-SLIP-175](/kb/rules/h-pay-slip-2/#h-pay-slip-175) |
| Service dates | Not before joining; not after relief except in a data migration. Boundaries included | [H-PAY-SLIP-176](/kb/rules/h-pay-slip-2/#h-pay-slip-176) |
| Promotion | A linked promotion must be submitted and belong to the employee, and no other draft or submitted assignment may use it (locking read) | [H-PAY-SLIP-177](/kb/rules/h-pay-slip-2/#h-pay-slip-177), [H-PAY-SLIP-178](/kb/rules/h-pay-slip-2/#h-pay-slip-178) |
| Company | The structure's company equals the assignment's | [H-PAY-SLIP-179](/kb/rules/h-pay-slip-2/#h-pay-slip-179) |
| Tax slab | Required when the structure has a variable tax deduction with no formula and zero amount; any slab must use the assignment currency | [H-PAY-SLIP-180](/kb/rules/h-pay-slip-2/#h-pay-slip-180), [H-PAY-SLIP-181](/kb/rules/h-pay-slip-2/#h-pay-slip-181) |
| Payable account | Explicit, else company default, else the account named Payroll Payable in the company currency | [H-PAY-SLIP-182](/kb/rules/h-pay-slip-2/#h-pay-slip-182) |
| Cost centres | Default 100 percent to the employee's payroll cost centre, else the department's. Each must belong to the company; a non-empty list must total exactly 100 | [H-PAY-SLIP-183](/kb/rules/h-pay-slip-2/#h-pay-slip-183), [H-PAY-SLIP-184](/kb/rules/h-pay-slip-2/#h-pay-slip-184) |
| Payable currency (bulk and standalone paths) | An explicit or company default account must exist, and its currency equals the payroll or company currency | [H-PAY-SLIP-155](/kb/rules/h-pay-slip-2/#h-pay-slip-155) |
| Benefit limits | No repeated benefit; each amount within a positive component maximum and the sum within a non-zero overall maximum | [H-PAY-SLIP-162](/kb/rules/h-pay-slip-2/#h-pay-slip-162), [H-PAY-SLIP-163](/kb/rules/h-pay-slip-2/#h-pay-slip-163), [H-PAY-SLIP-164](/kb/rules/h-pay-slip-2/#h-pay-slip-164) |

An edit after submission rechecks the cost centres ([H-PAY-SLIP-174](/kb/rules/h-pay-slip-2/#h-pay-slip-174)).

### PAY-R-017 Opening tax balances

When the structure needs a tax slab, the effective date falls after the start of the containing payroll period (or no period contains it) and both opening figures are empty, the system must warn that taxable earnings and tax deducted to date should be entered ([H-PAY-SLIP-185](/kb/rules/h-pay-slip-2/#h-pay-slip-185), [H-PAY-SLIP-186](/kb/rules/h-pay-slip-2/#h-pay-slip-186)). Openings are used in tax only when the assignment starts on or after the payroll period start ([H-PAY-SLIP-312](/kb/rules/h-pay-slip-3/#h-pay-slip-312)).

### PAY-R-018 Annual gross and cost to company

On save the system must evaluate the structure for one full cycle and derive both figures ([H-PAY-SLIP-187](/kb/rules/h-pay-slip-2/#h-pay-slip-187), [H-PAY-SLIP-189](/kb/rules/h-pay-slip-2/#h-pay-slip-189), [H-PAY-SLIP-192](/kb/rules/h-pay-slip-2/#h-pay-slip-192), [H-PAY-SLIP-193](/kb/rules/h-pay-slip-2/#h-pay-slip-193), [H-PAY-SLIP-194](/kb/rules/h-pay-slip-2/#h-pay-slip-194)).

1. Cycle: Monthly (or blank) the calendar month of the effective date; Bimonthly days 1 to 15 when effective by day 15, else 16 to month end; Weekly, Fortnightly, Daily start on the effective date and last 7, 14 and 1 days ([H-PAY-SLIP-193](/kb/rules/h-pay-slip-2/#h-pay-slip-193)).
2. Working and payment days = calendar days of the cycle; no leave, absence or holiday ([H-PAY-SLIP-192](/kb/rules/h-pay-slip-2/#h-pay-slip-192)).
3. Each row: a false condition gives 0; else the formula result rounded to row precision in formula mode when a formula is given, else the fixed amount unrounded. No proration ([H-PAY-SLIP-194](/kb/rules/h-pay-slip-2/#h-pay-slip-194)).
4. Gross pay for formulas = sum of earnings that are neither statistical nor excluded from totals; then deductions, employer contributions and the regional hook are evaluated ([H-PAY-SLIP-187](/kb/rules/h-pay-slip-2/#h-pay-slip-187), [H-PAY-SLIP-190](/kb/rules/h-pay-slip-2/#h-pay-slip-190), [H-PAY-SLIP-191](/kb/rules/h-pay-slip-2/#h-pay-slip-191)).
5. Periods per year: Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365, otherwise 12 ([H-PAY-SLIP-189](/kb/rules/h-pay-slip-2/#h-pay-slip-189)).
6. annual gross = round(gross × periods). cost to company = round((gross + non-statistical excluded earnings + non-statistical employer contributions) × periods), each at its field precision ([H-PAY-SLIP-189](/kb/rules/h-pay-slip-2/#h-pay-slip-189)).

Both are 0 when base or structure is empty ([H-PAY-SLIP-189](/kb/rules/h-pay-slip-2/#h-pay-slip-189)). A submitted assignment does not recompute them when openings or cost centres are edited ([H-PAY-SLIP-174](/kb/rules/h-pay-slip-2/#h-pay-slip-174)). The cost field is restricted: HR roles write, Employee reads ([H-PAY-SLIP-369](/kb/rules/h-pay-slip-3/#h-pay-slip-369)).

### PAY-R-019 Solving base from a target cost

For offers and promotions the system must find the base that gives a target yearly cost ([H-PAY-SLIP-119](/kb/rules/h-pay-slip-1/#h-pay-slip-119), [H-PAY-SLIP-120](/kb/rules/h-pay-slip-1/#h-pay-slip-120), [H-PAY-SLIP-121](/kb/rules/h-pay-slip-1/#h-pay-slip-121), [H-PAY-SLIP-122](/kb/rules/h-pay-slip-2/#h-pay-slip-122), [H-PAY-SLIP-399](/kb/rules/h-pay-slip-4/#h-pay-slip-399)).

1. A target at or below 0 gives base 0 and cost 0. scale = target ÷ periods per year ([H-PAY-SLIP-119](/kb/rules/h-pay-slip-1/#h-pay-slip-119), [H-PAY-SLIP-123](/kb/rules/h-pay-slip-2/#h-pay-slip-123)).
2. Evaluate at half scale and at scale (base rounded to 2 places). If cost rises, try the linear estimate: base = round(low + (target − low cost) ÷ slope, 2), rejecting a negative candidate or non-positive slope, and accept it only within the tolerance 0.01 ([H-PAY-SLIP-119](/kb/rules/h-pay-slip-1/#h-pay-slip-119), [H-PAY-SLIP-121](/kb/rules/h-pay-slip-1/#h-pay-slip-121)).
3. Otherwise bisect, starting with lower bound 0 and upper bound = scale (1 when scale is 0): double the upper bound up to 20 times until cost reaches the target (if never, return the last bound), then halve up to 60 times until the base interval is at most 0.01, returning the upper bound rounded to 2 places ([H-PAY-SLIP-122](/kb/rules/h-pay-slip-2/#h-pay-slip-122), [H-PAY-SLIP-399](/kb/rules/h-pay-slip-4/#h-pay-slip-399)).
4. When cost did not rise between the probes, bisect first; if the result differs from the full-scale cost by at most 0.01 return the half-scale base, else try interpolation and, if that fails, return the bisected base ([H-PAY-SLIP-120](/kb/rules/h-pay-slip-1/#h-pay-slip-120)).

The returned cost can differ from the target; the caller must show the achieved figure ([H-PAY-SLIP-399](/kb/rules/h-pay-slip-4/#h-pay-slip-399)).

### PAY-R-020 Cost break-up for offers and promotions

The system must list, per cycle and per year: each non-statistical earning with a non-zero full-cycle amount, Gross Pay, each such employer contribution not omitted by the region, total cost, and take-home. Deductions are not listed ([H-PAY-SLIP-124](/kb/rules/h-pay-slip-2/#h-pay-slip-124)).

- Gross Pay = annual gross ÷ periods; cost = total cost ÷ periods; take-home = Gross Pay − included non-zero, non-statistical deductions; yearly = per cycle × periods ([H-PAY-SLIP-400](/kb/rules/h-pay-slip-4/#h-pay-slip-400)).
- With no qualifying earning or contribution the list is empty ([H-PAY-SLIP-124](/kb/rules/h-pay-slip-2/#h-pay-slip-124)).

### PAY-R-021 Current structure and currency

The structure of an employee on a date is that of the latest submitted assignment effective by that date ([H-PAY-SLIP-196](/kb/rules/h-pay-slip-2/#h-pay-slip-196)). The currency lookup uses the newest submitted assignment with no date cut-off and refuses when there is none or the caller cannot read the employee ([H-PAY-SLIP-398](/kb/rules/h-pay-slip-4/#h-pay-slip-398)). Design decision: take the currency of the assignment effective on the date in question, because a future assignment would otherwise win.

### PAY-R-022 Bulk assignment from a structure

The system must assign a structure to many employees: list Active employees the caller may see by company, grade, department, designation, name and branch; run inline up to 20 and in the background above; skip those already assigned that structure on that date; isolate each employee so one failure does not roll back others; publish progress ([H-PAY-SLIP-152](/kb/rules/h-pay-slip-2/#h-pay-slip-152), [H-PAY-SLIP-153](/kb/rules/h-pay-slip-2/#h-pay-slip-153), [H-PAY-SLIP-154](/kb/rules/h-pay-slip-2/#h-pay-slip-154)). The bulk assignment screen is in PAY-R-205 in part 3.

### Additional pay

### PAY-R-030 Additional pay record

The system must record one-off or recurring extra earnings and deductions for an employee: component, amount, currency, company, whether it overwrites the structure amount (default yes), whether to deduct full tax in that period (default no), a pay date for one-off or a from and to date for recurring, an optional source reference, and a disabled flag, shown for recurring records and usable after submission. It is submittable ([H-PAY-SLIP-003](/kb/rules/h-pay-slip-1/#h-pay-slip-003), [H-PAY-SLIP-004](/kb/rules/h-pay-slip-1/#h-pay-slip-004), [H-PAY-SLIP-005](/kb/rules/h-pay-slip-1/#h-pay-slip-005)). System Manager, HR User and HR Manager create and submit; only System Manager cancels ([H-PAY-SLIP-002](/kb/rules/h-pay-slip-1/#h-pay-slip-002)).

The dates of the other mode are cleared before validation ([H-PAY-SLIP-064](/kb/rules/h-pay-slip-1/#h-pay-slip-064)).

### PAY-R-031 Additional pay validation

Checks run on draft save and on submission, stopping at the first failure ([H-PAY-SLIP-065](/kb/rules/h-pay-slip-1/#h-pay-slip-065)).

| Order and check | Refusal or effect | Rules |
|---|---|---|
| 1. Employee not inactive | Refuse | [H-PAY-SLIP-065](/kb/rules/h-pay-slip-1/#h-pay-slip-065) |
| 2. Dates | To not before from; recurring needs both; one-off needs a pay date; all within joining and relief, boundaries included | [H-PAY-SLIP-069](/kb/rules/h-pay-slip-1/#h-pay-slip-069), [H-PAY-SLIP-070](/kb/rules/h-pay-slip-1/#h-pay-slip-070) |
| 3. Assignment | A submitted assignment effective by the pay date or from date must exist | [H-PAY-SLIP-066](/kb/rules/h-pay-slip-1/#h-pay-slip-066) |
| (effect) | If the component is not a row of that structure, the overwrite flag is switched off with a notice | [H-PAY-SLIP-067](/kb/rules/h-pay-slip-1/#h-pay-slip-067) |
| 4. Recurring overlap | No other submitted, enabled recurring item for the employee and component with an overlapping or touching range; also checked when a submitted item is re-enabled | [H-PAY-SLIP-068](/kb/rules/h-pay-slip-1/#h-pay-slip-068) |
| 5. Referral | Referral eligible for bonus, component not a deduction, referral Accepted | [H-PAY-SLIP-071](/kb/rules/h-pay-slip-1/#h-pay-slip-071) |
| 6. Competing overwrite | Only when this record overwrites: no other enabled submitted overwrite for the employee and component covering this pay date | [H-PAY-SLIP-072](/kb/rules/h-pay-slip-1/#h-pay-slip-072) |
| 7. Variable tax | A variable tax component must overwrite (and warns); since a component outside the structure cannot overwrite, it cannot be recorded | [H-PAY-SLIP-073](/kb/rules/h-pay-slip-1/#h-pay-slip-073) |
| 8. Accrual component | Warn that the payment is a benefit payout | [H-PAY-SLIP-074](/kb/rules/h-pay-slip-1/#h-pay-slip-074) |
| 9. Amount | Not negative; zero allowed | [H-PAY-SLIP-065](/kb/rules/h-pay-slip-1/#h-pay-slip-065) |
| 10. Employee advance | amount ≤ round(round(paid − claimed) − round(sum of the individually rounded amounts of other submitted schedules for the advance)) | [H-PAY-SLIP-075](/kb/rules/h-pay-slip-1/#h-pay-slip-075) |

### PAY-R-032 Effects of additional pay

A referral's bonus status is set to Paid on submission and Unpaid on cancellation, before any slip pays it ([H-PAY-SLIP-076](/kb/rules/h-pay-slip-1/#h-pay-slip-076)). Payment happens through the slip rules of PAY-R-140. An inclusive daily allocation of a ranged amount (amount ÷ range days × overlapping days) exists but slip selection does not use it ([H-PAY-SLIP-077](/kb/rules/h-pay-slip-1/#h-pay-slip-077)).
